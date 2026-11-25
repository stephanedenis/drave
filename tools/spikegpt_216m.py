#!/usr/bin/env python3
"""SpikeGPT-216M au banc : PPL, taux de spikes par couche, frame, ops.

Ce que l'outil mesure
---------------------
Le premier modèle de langage **préentraîné en spikes** (SpikeGPT-216M, checkpoint
`ridger/SpikeGPT-OpenWebText-216M`, Apache-2.0) est chargé sur CPU avec le code
de `ridgerchu/SpikeGPT` ; ses 36 neurones LIF (18 couches × attention/FFN,
`tau=2`, `v_threshold=1`, `v_reset=0`) sont instrumentés par des hooks.

Ce qui est relevé par jeton :
  · la PPL du modèle sur `data/wikitext2_test.txt` (hors domaine : OpenWebText) ;
  · le taux de spikes par couche (attention / FFN), le nombre de spikes actifs ;
  · le frame : le bitmap 768 bits par LIF (3 456 o) ou les indices actifs
    (10 bits chacun) ;
  · une projection des opérations : spikes actifs × fan-out 768, contre les
    MAC denses (216 M) — à ne pas confondre avec le ×20 du papier, qui est
    mesuré sur du matériel neuromorphique.

Le modèle et le code ne sont pas dans le dépôt : voir la fiche
`reports/rapport-spikegpt-216m.md` pour les commandes de téléchargement et le
venv (`work/spikegpt/venv`, torch CPU).

    work/spikegpt/venv/bin/python tools/spikegpt_216m.py
"""
import collections
import contextlib
import io
import json
import math
import os
import sys
import time
from types import SimpleNamespace

import numpy as np
import torch

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.path.join(RACINE, "work/spikegpt/code")
CKPT = os.path.join(RACINE, "work/spikegpt/SpikeGPT-216M")
TOK = os.path.join(CODE, "20B_tokenizer.json")
TEXTE = os.path.join(RACINE, "data/wikitext2_test.txt")

sys.path.insert(0, CODE)
os.environ["RWKV_JIT_ON"] = "0"
torch.set_num_threads(4)
from src.model_run import RWKV_RNN          # noqa: E402
from tokenizers import Tokenizer           # noqa: E402

N_TOK = 1024
args = SimpleNamespace(n_layer=18, n_embd=768, ctx_len=1024, vocab_size=50277,
                       head_qk=0, pre_ffn=0, grad_cp=0, my_pos_emb=0,
                       FLOAT_MODE="fp32", RUN_DEVICE="cpu", MODEL_NAME=CKPT)
t0 = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    model = RWKV_RNN(args)
t_load = time.time() - t0
tok = Tokenizer.from_file(TOK)
ids = tok.encode(open(TEXTE).read()[:8000]).ids[:N_TOK]
print(f"chargement {t_load:.1f} s · {len(ids)} jetons · {tok.decode(ids[:8])!r}")

out, state, mem1, mem2 = model.forward([ids[0]], None, None, None)
rec = []


def mk(i, k):
    def h(mod, inp, out):
        s = out.detach().to(torch.float32).numpy()
        rec.append((i, k, float(s.mean()), int((s > 0).sum())))
    return h


for i in range(18):
    mem1[i].register_forward_hook(mk(i, "att"))
    mem2[i].register_forward_hook(mk(i, "ffn"))

nll, nt = 0.0, 0
t0 = time.time()
for t in range(1, len(ids)):
    logits = out.float()
    lp = logits - torch.logsumexp(logits, dim=-1)
    nll += float(-lp[ids[t]])
    nt += 1
    if t < len(ids) - 1:
        out, state, mem1, mem2 = model.forward([ids[t]], state, mem1, mem2)
t_fwd = time.time() - t0
ppl = math.exp(nll / nt)
print(f"PPL {ppl:.3f} sur {nt} jetons · {t_fwd:.1f} s "
      f"({t_fwd / nt * 1000:.0f} ms/jeton) · {len(rec)} enregistrements")

st = collections.defaultdict(lambda: [0, 0.0, 0])
for i, k, r, c in rec:
    a = st[(i, k)]
    a[0] += c
    a[1] += r
    a[2] += 1
lignes = []
for i in range(18):
    for k in ("att", "ffn"):
        c, sr, n = st[(i, k)]
        lignes.append({"couche": i, "type": k, "taux": sr / n,
                       "spikes_par_pas": c / n, "canaux": 768})
total_par_pas = sum(l["spikes_par_pas"] for l in lignes)
taux_global = float(np.mean([l["taux"] for l in lignes]))
print(f"taux moyen {taux_global:.3f} · spikes/jeton {total_par_pas:.0f} "
      f"/ {36 * 768} canaux")

bitmap_octets = 36 * 768 / 8
indices_octets = total_par_pas * 10 / 8
ops_spikes = total_par_pas * 768
ops_denses = 216e6
res = {
    "modele": "SpikeGPT-216M (L18-D768, OpenWebText, checkpoint HF)",
    "n_jetons": len(ids), "ppl": ppl,
    "temps_forward_ms_par_jeton": t_fwd / nt * 1000,
    "echelle": {"n_layer": 18, "n_embd": 768, "vocab": 50277,
                "parametres": 216e6, "lif": 36},
    "taux_global": taux_global,
    "spikes_par_jeton": float(total_par_pas),
    "canaux_par_jeton": 36 * 768,
    "frame_bitmap_octets": bitmap_octets,
    "frame_indices_octets": indices_octets,
    "ops_spikes_fanout": float(ops_spikes),
    "ops_denses": ops_denses,
    "ratio_ops": float(ops_denses / ops_spikes) if ops_spikes else None,
    "couches": lignes,
}
with open(os.path.join(RACINE, "reports/spikegpt-216m.json"), "w") as f:
    json.dump(res, f, indent=1)
print(f"frame bitmap {bitmap_octets:.0f} o · indices {indices_octets:.0f} o · "
      f"ops spikes/denses ×{ops_denses / ops_spikes:.0f}")
