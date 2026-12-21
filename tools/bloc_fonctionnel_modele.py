#!/usr/bin/env python3
"""bloc_fonctionnel_modele.py — intégration P0 au modèle complet (`Native::open`).

Construit une variante DRVM du modèle `drave-n0` (`work/n2h/base-propre.drvm`) où
le bloc `b0` porte un `bloc_fonctionnel` dont la pile dense (`ffn_up` ReLU +
`ffn_down` identité, poids `bf.b0.*` copiés des tenseurs `blocks.0.ffn.up/down`)
remplace son FFN routé. La référence Python applique la même substitution dans
`NativeModel` ; le binaire Rust `--drvm-forward-hex` donne les logits du modèle
complet avec `Native::open` + `Native::ffn` branchés sur le bloc fonctionnel.

CLI :
  python3 tools/bloc_fonctionnel_modele.py --comparer [--json resultat.json]
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import struct
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import drvm  # noqa: E402
from tools.bloc_fonctionnel_exec import BINAIRE, lancer  # noqa: E402

SOURCE = RACINE / "work/n2h/base-propre.drvm"
SORTIE_VARIANTE = RACINE / "work/bloc-fonctionnel-moteur/base-propre-bf-modele.drvm"


def _sha_fichier(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def construire_variante(source: str | Path = SOURCE,
                        sortie: str | Path = SORTIE_VARIANTE,
                        bloc: str = "b0", profil: str = "matriciel",
                        tolerance: float = 1e-4) -> dict[str, Any]:
    """Copie le DRVM source, ajoute `bloc_fonctionnel` au bloc `b0` et ses 4 tenseurs
    `bf.b0.ffn_{up,down}.{weight,bias}` (copies exactes des poids FFN up/down)."""
    source = Path(source)
    sortie = Path(sortie)
    with drvm.read_drvm(source) as d:
        manifest = copy.deepcopy(d.manifest)
        specs = []
        bruts: dict[str, bytes] = {}
        formes: dict[str, tuple[int, ...]] = {}
        for nom, t in d.tensors.items():
            data = bytes(d.tensor(nom))
            bruts[nom] = data
            formes[nom] = tuple(int(x) for x in t["shape"])
            specs.append(drvm.TensorSpec(
                name=nom, data=data, dtype=t.get("dtype", "f32"),
                shape=tuple(int(x) for x in t["shape"]), bloc=t.get("bloc", ""),
                quant=t.get("quant"), sparsity=float(t.get("sparsity", 0.0) or 0.0)))
        arch = manifest["model"]["architecture"]
        d_model = int(arch["d_model"])
    idx = int(bloc[1:]) if bloc.startswith("b") else 0
    b = next((x for x in manifest["graph"]["blocks"] if x.get("id") == bloc), None)
    if b is None:
        raise ValueError(f"bloc absent : {bloc}")
    if "bloc_fonctionnel" in b:
        raise ValueError(f"bloc {bloc} porte déjà bloc_fonctionnel")
    b["bloc_fonctionnel"] = {
        "surface": {"entree": "surface", "sortie": "rsn"},
        "profils": ["matriciel", "natif"],
        "profil_actif": profil,
        "couches": [{"nom": "ffn_up", "activation": "relu"},
                    {"nom": "ffn_down", "activation": "identite"}],
        "surface_exposee": ["surface_entree", "surface_sortie"],
        "trace": {"surface": True, "interne": False},
        "tolerance": float(tolerance),
    }
    ajoutes = []
    for nom_court, prefixe in (("ffn_up", f"blocks.{idx}.ffn.up"),
                               ("ffn_down", f"blocks.{idx}.ffn.down")):
        for suf in ("weight", "bias"):
            src = f"{prefixe}.{suf}"
            if src not in bruts:
                raise ValueError(f"tenseur source absent : {src}")
            t = drvm.TensorSpec(
                name=f"bf.{bloc}.{nom_court}.{suf}", data=bruts[src], dtype="f32",
                shape=formes[src], bloc=bloc)
            specs.append(t)
            ajoutes.append(t.name)
    sha = drvm.write_drvm(sortie, manifest, specs)
    return {"chemin": str(sortie), "sha256": sha, "source": str(source),
            "source_sha256": _sha_fichier(source), "bloc": bloc, "profil": profil,
            "tolerance": float(tolerance), "dimensions": [d_model, int(arch["expert_hidden"]) * int(arch["n_experts"]), d_model],
            "tenseurs_ajoutes": ajoutes, "fichier_octets": sortie.stat().st_size}


def _charger_modele(source: str | Path = SOURCE):
    import torch
    from tools.native_model import NativeConfig, NativeModel
    source = Path(source)
    with drvm.read_drvm(source) as d:
        arch = d.manifest["model"]["architecture"]
        cfg = NativeConfig(**{k: (tuple(v) if k == "early_blocks" else v)
                              for k, v in arch.items()
                              if k in NativeConfig.__annotations__})
        model = NativeModel(cfg)
        state = {}
        manquants = []
        for nom, p in model.named_parameters():
            if nom not in d.tensors:
                manquants.append(nom)
                continue
            t = d.tensors[nom]
            raw = bytes(d.tensor(nom))
            vals = torch.frombuffer(bytearray(raw), dtype=torch.float32).clone()
            vals = vals.reshape(tuple(int(x) for x in t["shape"]))
            if tuple(vals.shape) != tuple(p.shape):
                raise ValueError(f"shape {nom} : DRVM {tuple(vals.shape)} != modèle {tuple(p.shape)}")
            state[nom] = vals
        model.load_state_dict(state, strict=False)
    return model, cfg, {"parametres_charges": len(state), "manquants": manquants}


def reference_logits(source: str | Path, prompt: str,
                     dense_bloc: int | None = 0) -> list[float]:
    """Référence Python : modèle normal, ou FFN du bloc `dense_bloc` remplacé par
    `down(relu(up(x)))` (même fonction que le bloc fonctionnel dense)."""
    import torch
    import torch.nn.functional as F
    model, cfg, _ = _charger_modele(source)
    model.eval()
    if dense_bloc is not None:
        ffn = model.blocks[dense_bloc].ffn
        def forward_dense(x, ffn=ffn):
            return ffn.down(F.relu(ffn.up(x)))
        ffn.forward = forward_dense
    ids = torch.tensor([[b for b in prompt.encode("utf-8")]], dtype=torch.long)
    with torch.no_grad():
        logits = model(ids)["logits"][0, -1].cpu().tolist()
    return [float(v) for v in logits]


def rust_logits(binaire: str | Path, modele: str | Path, prompt: str) -> list[float]:
    rc, out, err = lancer(binaire, ["--drvm-forward-hex", str(modele), prompt])
    if rc != 0:
        raise RuntimeError(f"Rust --drvm-forward-hex code {rc} : {err.strip()}")
    hexs = "".join(out.split())
    if len(hexs) % 8 != 0:
        raise ValueError(f"sortie hex attendue multiple de 8 : {len(hexs)}")
    vals = []
    for i in range(0, len(hexs), 8):
        v = struct.unpack("<f", struct.pack("<I", int(hexs[i:i + 8], 16)))[0]
        vals.append(float(v))
    return vals


def comparer_modele_complet(source: str | Path = SOURCE,
                            binaire: str | Path = BINAIRE,
                            sortie: str | Path = SORTIE_VARIANTE,
                            prompt: str = "Le chat dort. La cle est bleue.") -> dict[str, Any]:
    if not Path(binaire).exists():
        raise FileNotFoundError(f"binaire Rust absent : {binaire}")
    if not Path(source).exists():
        raise FileNotFoundError(f"DRVM source absent : {source}")
    variante = construire_variante(source=source, sortie=sortie)
    base_rust = rust_logits(binaire, source, prompt)
    base_py = reference_logits(source, prompt, dense_bloc=None)
    var_rust = rust_logits(binaire, variante["chemin"], prompt)
    var_py = reference_logits(source, prompt, dense_bloc=0)
    def ecart(a, b):
        return max((abs(x - y) for x, y in zip(a, b)), default=0.0), \
               sum(abs(x - y) for x, y in zip(a, b)) / max(1, len(a))
    base_max, base_moy = ecart(base_rust, base_py)
    var_max, var_moy = ecart(var_rust, var_py)
    delta_max, delta_moy = ecart(var_rust, base_rust)
    resultat = {
        "schema": "drave.bloc-fonctionnel-modele-complet", "version": 1,
        "ok": bool(var_max <= max(1e-3, base_max * 2 + 1e-5) and len(var_rust) == 256),
        "binaire": str(binaire), "source": str(source),
        "source_sha256": variante["source_sha256"],
        "variante": variante["chemin"], "variante_sha256": variante["sha256"],
        "variante_octets": variante["fichier_octets"],
        "bloc": "b0", "profil_actif": variante["profil"],
        "dimensions_ffn": variante["dimensions"],
        "tenseurs_ajoutes": variante["tenseurs_ajoutes"],
        "prompt": prompt, "prompt_octets": len(prompt.encode("utf-8")),
        "logits_n": len(var_rust),
        "ecart_base_rust_python_max": base_max,
        "ecart_base_rust_python_moyen": base_moy,
        "ecart_variante_rust_python_max": var_max,
        "ecart_variante_rust_python_moyen": var_moy,
        "ecart_variante_vs_base_rust_max": delta_max,
        "ecart_variante_vs_base_rust_moyen": delta_moy,
        "extrait_base_rust": base_rust[:4],
        "extrait_variante_rust": var_rust[:4],
        "extrait_variante_python": var_py[:4],
    }
    return resultat


def corpus_modele_complet(source: str | Path = SOURCE,
                          binaire: str | Path = BINAIRE,
                          sortie: str | Path = SORTIE_VARIANTE,
                          prompts: list[str] | None = None) -> dict[str, Any]:
    """A/B modèle complet sur plusieurs prompts (Rust Native vs Python dense)."""
    import torch
    import torch.nn.functional as F
    if prompts is None:
        prompts = [
            "Le chat dort. La cle est bleue.",
            "La France est un pays.",
            "Drave observe les flux.",
            "a",
            "0123456789",
            "éàü",
        ]
    variante = construire_variante(source=source, sortie=sortie)
    model, cfg, _ = _charger_modele(source)
    model.eval()
    ffn = model.blocks[0].ffn
    def forward_dense(x, ffn=ffn):
        return ffn.down(F.relu(ffn.up(x)))
    ffn.forward = forward_dense
    details = []
    for prompt in prompts:
        ids = torch.tensor([[b for b in prompt.encode("utf-8")]], dtype=torch.long)
        with torch.no_grad():
            py = [float(v) for v in model(ids)["logits"][0, -1].cpu().tolist()]
        rust = rust_logits(binaire, variante["chemin"], prompt)
        base_rust = rust_logits(binaire, source, prompt)
        ecart = max(abs(a - b) for a, b in zip(rust, py))
        base_py = reference_logits(source, prompt, dense_bloc=None)
        ecart_base = max(abs(a - b) for a, b in zip(base_rust, base_py))
        details.append({
            "prompt": prompt, "octets": len(prompt.encode("utf-8")),
            "ecart_variante_rust_python_max": ecart,
            "ecart_base_rust_python_max": ecart_base,
            "extrait_rust": rust[:2], "extrait_python": py[:2],
        })
    max_var = max(d["ecart_variante_rust_python_max"] for d in details)
    max_base = max(d["ecart_base_rust_python_max"] for d in details)
    return {
        "schema": "drave.bloc-fonctionnel-modele-complet-corpus", "version": 1,
        "ok": bool(max_var <= max(1e-3, max_base * 2 + 1e-5)),
        "source": str(source), "source_sha256": variante["source_sha256"],
        "variante": variante["chemin"], "variante_sha256": variante["sha256"],
        "n_prompts": len(details),
        "ecart_variante_max": max_var, "ecart_base_max": max_base,
        "details": details,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Intégration P0 au modèle complet")
    ap.add_argument("--comparer", action="store_true")
    ap.add_argument("--corpus", action="store_true")
    ap.add_argument("--source", type=Path, default=SOURCE)
    ap.add_argument("--binaire", type=Path, default=BINAIRE)
    ap.add_argument("--sortie", type=Path, default=SORTIE_VARIANTE)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    if not a.comparer and not a.corpus:
        ap.print_help()
        return 2
    if a.corpus:
        r = corpus_modele_complet(source=a.source, binaire=a.binaire, sortie=a.sortie)
    else:
        r = comparer_modele_complet(source=a.source, binaire=a.binaire,
                                    sortie=a.sortie)
    js = json.dumps(r, ensure_ascii=False, indent=1, allow_nan=False)
    json.loads(js, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    if a.json:
        a.json.parent.mkdir(parents=True, exist_ok=True)
        a.json.write_text(js + "\n", encoding="utf-8")
    print(js)
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
