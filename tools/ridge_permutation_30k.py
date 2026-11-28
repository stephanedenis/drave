#!/usr/bin/env python3
"""ridge_permutation_30k.py — le contrôle par permutation du ridge sur le jeu 30 k caché.

POURQUOI. N6.3e3 a contrôlé le ridge sur les 2 000 paires dont les états étaient sauvés ; le
chiffre de l'instrument (N6.3e) est sur 30 000. Ce script refait le contrôle sur le jeu caché
(`work/lexique-v14/`) : le ridge λ=1 observé, puis 30 permutations de l'appariement
d'entraînement, sur le même découpage 80/20 que les folds.

SORTIE. `reports/ridge-permutation-30k.json` et un tableau.

USAGE.
  python3 tools/ridge_permutation_30k.py --permutations 30
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import corr_centree, mrr
from tools.ridge_permutation import matrice, ridge


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=str(RACINE / "work/lexique-v14"))
    ap.add_argument("--test", type=int, default=6000)
    ap.add_argument("--lam", type=float, default=1.0)
    ap.add_argument("--permutations", type=int, default=30)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/ridge-permutation-30k.json"))
    a = ap.parse_args()
    cache = pathlib.Path(a.cache)
    Y = np.load(cache / "cibles.npy").astype(np.float64)
    docs = json.load(open(cache / "docs.json", encoding="utf-8"))
    idx = list(range(len(Y)))
    random.Random(a.graine).shuffle(idx)
    test, train = idx[:a.test], idx[a.test:]
    vocab = sorted({w for i in train for w in docs[i]})
    vi = {w: j for j, w in enumerate(vocab)}
    Xtr, Xte = matrice(docs, train, vi), matrice(docs, test, vi)
    P = ridge(Xtr, Y[train], Xte, lam=a.lam)
    obs = {"corr": round(corr_centree(P, Y[test]), 4), "mrr": round(mrr(P, Y[test]), 5)}
    rng = np.random.default_rng(a.graine)
    nul = []
    for k in range(a.permutations):
        perm = rng.permutation(np.array(train))
        Pp = ridge(Xtr, Y[perm], Xte, lam=a.lam)
        nul.append(round(mrr(Pp, Y[test]), 5))
        if (k + 1) % 5 == 0:
            print(f"[ridge30k] {k+1}/{a.permutations}", file=sys.stderr, flush=True)
    p = (1 + sum(1 for v in nul if v >= obs["mrr"])) / (1 + len(nul))
    hasard = 1.0 / len(test)
    res = {"schema": "drave.ridge-permutation-30k", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"paires": len(Y), "train": len(train), "test": len(test),
                           "lam": a.lam, "permutations": a.permutations,
                           "methode": "ridge sparse (lsqr) sur les comptes de mots"},
           "observe": obs, "nul": {"moyen": round(float(np.mean(nul)), 5),
                                    "ecart": round(float(np.std(nul)), 5),
                                    "max": round(float(np.max(nul)), 5)},
           "p": round(p, 4), "hasard": round(hasard, 6),
           "controles": {"significatif": bool(p <= 0.05), "au_dessus_du_hasard": bool(obs["mrr"] > hasard)},
           "nul_par_permutation": nul}
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n| mesure | valeur |")
    print(f"|---|---:|")
    print(f"| ridge observé | corr {obs['corr']:+.4f} · MRR {obs['mrr']:.5f} |")
    print(f"| nul ({a.permutations}) | {np.mean(nul):.5f} ± {np.std(nul):.5f} |")
    print(f"| hasard | {hasard:.6f} |")
    print(f"| **p** | **{p:.3f}** |")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
