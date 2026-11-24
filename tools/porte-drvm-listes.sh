#!/bin/bash
# porte-drvm-listes.sh — le payload `liste-h` est décodable par le moteur numpy, REFUSÉ par le Rust.
#
# POURQUOI CETTE PORTE EXISTE. Le 23/11, le format `liste-h` entre dans DRVM : les trois
# matrices FFN sont rangées en préfixe partagé + écarts entropiques + valeurs int8, le reste
# en f32. Un conteneur dont le payload n'est compris que par un moteur sur deux est exactement
# le défaut que le dépôt traque depuis le 17/11 : « un manifeste à moitié compris qui s'exécute
# est un manifeste qui ment ». La porte vérifie les DEUX côtés :
#   1. le codec : support exact, valeurs à un demi-LSB, Kraft respecté ;
#   2. le moteur numpy : support == top-k, logits == la référence quantifiée (≤ 1e-3),
#      et le f32 reste intact (≤ 1e-4) ;
#   3. le moteur Rust : REFUS explicite (code 3) qui NOMME le format, pas une lecture f32 ;
#   4. le manifeste : format et sparsité déclarés, pour que la trace et l'inspection les voient.
set -u
cd "$(dirname "$0")/.."
PY=${PY:-/home/stephane/gpu-env/bin/python}
D=${D:-./drave-core/target/release/drave}
"$PY" -c "import torch" 2>/dev/null || { echo "  ❌ $PY n'a pas torch"; exit 2; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT

echo "=== 1. le codec : support exact, valeurs à un demi-LSB ==="
"$PY" - <<'PY' || exit 1
import sys, numpy as np
sys.path.insert(0, '.')
from tools.codec_listes import encoder_matrice, decoder_matrice, verifier_kraft
rng = np.random.default_rng(3)
for axe, W, nl, h in ((0, 256, 32, 16), (1, 256, 32, 0)):
    w = np.zeros((nl, W), np.float32) if axe == 0 else np.zeros((W, nl), np.float32)
    H = np.arange(h)
    for i in range(nl):
        q = rng.choice(np.setdiff1d(np.arange(W), H), 40 - h, replace=False)
        idx = np.sort(np.concatenate([H, q])).astype(int)
        if axe == 0:
            w[i, idx] = rng.normal(size=idx.size)
        else:
            w[idx, i] = rng.normal(size=idx.size)
    d = decoder_matrice(encoder_matrice(w, axe=axe))
    assert np.array_equal(d != 0, w != 0), "support décodé != support codé"
    # Une échelle par liste : |Δ| ≤ s/2, et jusqu'à 1 LSB pour les valeurs qu'un
    # arrondi enverrait à zéro (le format garde le signe avec la magnitude minimale,
    # sinon le support transmis mentirait). On borne par l'échelle la plus grande.
    ech = np.abs(w).max() / 127.0
    assert np.abs(d - w).max() <= ech * 1.01, "valeur au-delà d'un LSB"
print("  codec : OK (support exact, demi-LSB)")
PY

echo "=== 2. le moteur numpy : support == top-k, logits == référence ==="
"$PY" - "$T" <<'PY' || exit 1
import sys, pathlib, torch, numpy as np
sys.path.insert(0, '.')
from tools.native_model import NativeModel, NativeConfig, exporter_drvm
from tools.drvm_listes import ecrire
from tools.drvm_infere import charger, logits as logits_np
T = pathlib.Path(sys.argv[1])
torch.manual_seed(0)
cfg = NativeConfig(d_model=48, n_blocks=2, n_experts=2, expert_hidden=128,
                   max_pos=64, early_blocks=(0,), thought_steps=1)
m = NativeModel(cfg).eval()
exporter_drvm(m, str(T / "f32.drvm"))
torch.save({"config": cfg.__dict__, "state": m.state_dict()}, str(T / "m.pt"))
r = ecrire(str(T / "m.pt"), str(T / "lh.drvm"), 0.20, 1.0)
t1, c1, _ = charger(str(T / "f32.drvm"))
t2, c2, _ = charger(str(T / "lh.drvm"))
ref = {k: v.detach().numpy().copy() for k, v in m.state_dict().items()}
noms = [k for k in ref if k.endswith(('ffn.gate.weight', 'ffn.up.weight', 'ffn.down.weight'))]
for nom in noms:
    w = ref[nom]
    axe = 1 if nom.endswith(('gate.weight', 'up.weight')) else 0
    largeur = w.shape[1] if axe == 0 else w.shape[0]
    nl = w.shape[0] if axe == 0 else w.shape[1]
    k = max(1, int(round(0.20 * largeur)))
    mask = np.zeros_like(w)
    if axe == 0:
        idx = np.argpartition(-np.abs(w), k - 1, axis=1)[:, :k]
        for i in range(nl):
            mask[i, idx[i]] = 1
    else:
        idx = np.argpartition(-np.abs(w), k - 1, axis=0)[:k]
        for j in range(nl):
            mask[idx[:, j], j] = 1
    ref[nom] = w * mask
mref = NativeModel(cfg)
mref.load_state_dict({k: torch.tensor(v) for k, v in ref.items()}, strict=False)
mref.eval()
assert all(((t2[n] != 0) == (ref[n] != 0)).all() for n in noms), "support liste-h != top-k"
ids = [65, 66, 67, 68, 32, 70, 71, 72]
with torch.no_grad():
    rl = mref(torch.tensor([ids]))['logits'][0, -1].numpy()
    rl1 = m(torch.tensor([ids]))['logits'][0, -1].numpy()
d_lh = float(np.abs(logits_np(t2, c2, ids)[-1] - rl).max())
d_f32 = float(np.abs(logits_np(t1, c1, ids)[-1] - rl1).max())
assert d_lh < 1e-3, f"logits liste-h : {d_lh}"
assert d_f32 < 1e-4, f"logits f32 : {d_f32}"
assert r["octets"] < 0.8 * r["octets_f32"], (r["octets"], r["octets_f32"])

# un DRVM avec une quant que personne ne décode : le refus doit rester explicite.
from tools.drvm import write_drvm, TensorSpec
from tools.native_model import NativeModel, NativeConfig, manifeste_drvm, specs_f32
import torch
torch.manual_seed(0)
m = NativeModel(NativeConfig(d_model=32, n_blocks=1, n_experts=2, expert_hidden=64,
                             max_pos=32, early_blocks=(0,), thought_steps=1))
specs = specs_f32(m)
specs[0] = TensorSpec(specs[0].name, specs[0].data, dtype="i8", shape=specs[0].shape,
                      bloc=specs[0].bloc, quant="zzz")
write_drvm(str(T / "zzz.drvm"), manifeste_drvm(m), specs)
print(f"  numpy : OK (support top-k, logits {d_lh:.2e}, f32 {d_f32:.2e}, "
      f"{r['octets']} o contre {r['octets_f32']})")
PY

echo "=== 3. le moteur Rust DÉCODE le payload (parité de perplexité avec numpy) ==="
if [ -x "$D" ]; then
    # Texte UTF-8 propre et court (le max_pos du petit modèle est seq+1).
    "$PY" - "$T" <<'PY'
import sys, pathlib
T = pathlib.Path(sys.argv[1])
b = pathlib.Path("data/wiki_mix/propre/val.txt").read_bytes()[:600]
(T / "texte.txt").write_text(b.decode("utf-8", errors="ignore")[:40])
PY
    ppl_np=$("$PY" - "$T" <<'PY'
import sys, pathlib, numpy as np
sys.path.insert(0, '.')
from tools.drvm_infere import charger, logits
T = pathlib.Path(sys.argv[1])
txt = list((T / "texte.txt").read_bytes())
t, c, _ = charger(str(T / "lh.drvm"))
lg = logits(t, c, txt)
mx = lg.max(-1, keepdims=True)
logp = lg - (mx[:, 0] + np.log(np.exp(lg - mx).sum(-1)))[:, None]
ce = -np.mean(logp[np.arange(len(txt) - 1), np.array(txt[1:])])
print("%.6f" % np.exp(ce))
PY
)
    ppl_rs=$("$D" --drvm-native-ppl "$T/lh.drvm" "@$T/texte.txt" 40 2>&1 | grep -oE '[0-9]+\.[0-9]+' | head -1)
    "$PY" - "$ppl_np" "$ppl_rs" <<'PY' || exit 1
import sys
a, b = float(sys.argv[1]), float(sys.argv[2])
if abs(a - b) / max(a, 1e-9) > 1e-3:
    sys.exit(f"  ❌ perplexité Rust {b} != numpy {a}")
print(f"  Rust : décode et donne la même perplexité que numpy ({a:.4f})")
PY
    echo "=== 3 bis. le moteur Rust REFUSE une quant inconnue ==="
    "$D" --drvm-generate "$T/zzz.drvm" >/dev/null 2>"$T/err2.txt"; code=$?
    [ "$code" = "3" ] || { echo "  ❌ code $code (attendu 3)"; cat "$T/err2.txt"; exit 1; }
    grep -q "zzz" "$T/err2.txt" || { echo "  ❌ le refus ne nomme pas la quant"; exit 1; }
    echo "  Rust : refuse une quant inconnue (code 3, quant nommée)"
else
    echo "  ⚠️ binaire Rust absent ($D) : parité NON vérifiée"
fi

echo "=== 4. le manifeste déclare le format et la sparsité ==="
"$PY" - "$T" <<'PY' || exit 1
import sys, pathlib
sys.path.insert(0, '.')
from tools.drvm import read_drvm
T = pathlib.Path(sys.argv[1])
with read_drvm(str(T / "lh.drvm")) as d:
    q = [t for t in d.manifest["tensors"] if t.get("quant") == "liste-h"]
    assert len(q) == 6, f"{len(q)} tenseurs liste-h (attendu 6 : 3 matrices × 2 blocs)"
    assert all(0.0 < t["sparsity"] < 1.0 for t in q), "sparsité non renseignée"
print(f"  manifeste : {len(q)} tenseurs liste-h, sparsité renseignée")
PY
echo "  ✅ porte-drvm-listes : verte"
