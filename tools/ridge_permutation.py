#!/usr/bin/env python3
"""ridge_permutation.py — N6.3e3 : le contrôle par permutation du ridge du lexique.

POURQUOI. Le ridge (N6.3e) triple le retrieval du centroïde (MRR 0,0288 contre 0,0094 sur le
corpus 30 k), mais il n'a pas son **contrôle par permutation** — la limite nommée de la fiche.
Ce banc le fait sur les **2 000 paires** dont les cibles et les documents sont sauvés : le ridge
observé, puis 30 permutations de l'appariement d'entraînement (les cibles mélangées), et le p.

CE QUI EST MESURÉ. Le MRR et la corrélation centrée du ridge observé ; la distribution nulle
(30 permutations) ; le p unilatéral ; et le rapport au hasard du retrieval (1/n_test).

SORTIE. `reports/ridge-permutation.json` et un tableau.

USAGE.
  python3 tools/ridge_permutation.py --permutations 30
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import lsqr

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import corr_centree, mrr
from tools.v14_francais import mots_fr


def charger(source: str, paires: int, graine: int):
    raw = json.load(open(source, encoding="utf-8"))
    random.Random(graine).shuffle(raw)
    docs, frs = [], []
    for p in raw[:paires]:
        fr, en = p.get("fr", ""), p.get("en", "")
        if fr and en:
            docs.append(mots_fr(fr)); frs.append(fr)
    return docs


def matrice(docs, indices, vi):
    lignes, cols, vals = [], [], []
    for r, i in enumerate(indices):
        for w in docs[i]:
            j = vi.get(w)
            if j is not None:
                lignes.append(r); cols.append(j); vals.append(1.0)
    return csr_matrix((vals, (lignes, cols)), shape=(len(indices), len(vi)))


def ridge(Xtr, Ytr, Xte, lam=1.0):
    Ybar = Ytr.mean(0)
    B = np.zeros((Xtr.shape[1], 14))
    for k in range(14):
        B[:, k] = lsqr(Xtr, Ytr[:, k] - Ybar[k], damp=lam)[0]
    P = np.asarray(Xte @ B) + Ybar
    P = np.clip(P, 0, None)
    s = P.sum(1, keepdims=True); s[s == 0] = 1
    return P / s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--etats", default=str(RACINE / "work/nuit-27-11/etats-2k.npz"))
    ap.add_argument("--test", type=int, default=400)
    ap.add_argument("--permutations", type=int, default=30)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/ridge-permutation.json"))
    a = ap.parse_args()

    d = np.load(a.etats)
    Y = d["Y"]
    docs = charger(a.source, len(Y), a.graine)
    idx = list(range(len(docs)))
    random.Random(a.graine).shuffle(idx)
    test, train = idx[:a.test], idx[a.test:]
    vocab = sorted({w for i in train for w in docs[i]})
    vi = {w: j for j, w in enumerate(vocab)}
    Xtr, Xte = matrice(docs, train, vi), matrice(docs, test, vi)
    P = ridge(Xtr, Y[train], Xte)
    obs = {"corr": round(corr_centree(P, Y[test]), 4), "mrr": round(mrr(P, Y[test]), 4)}
    rng = np.random.default_rng(a.graine)
    nul = []
    for k in range(a.permutations):
        perm = rng.permutation(np.array(train))
        Pp = ridge(Xtr, Y[perm], Xte)
        nul.append(mrr(Pp, Y[test]))
        if (k + 1) % 10 == 0:
            print(f"[ridge] {k+1}/{a.permutations} permutations", file=sys.stderr, flush=True)
    p = (1 + sum(1 for v in nul if v >= obs["mrr"])) / (1 + len(nul))
    hasard = sum(1 / k for k in range(1, len(test) + 1)) / len(test)
    res = {"schema": "drave.ridge-permutation", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"paires": len(docs), "train": len(train), "test": len(test),
                           "methode": "ridge sparse (lsqr) sur les comptes de mots, λ=1",
                           "permutations": a.permutations},
           "observe": obs, "nul": {"moyen": round(float(np.mean(nul)), 4),
                                    "ecart": round(float(np.std(nul)), 4),
                                    "max": round(float(np.max(nul)), 4)},
           "p": round(p, 4), "mrr_hasard": round(hasard, 4),
           "controles": {"significatif": bool(p <= 0.05),
                          "au_dessus_du_hasard": bool(obs["mrr"] > hasard),
                          "nul_par_fold": [round(x, 4) for x in nul]}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n| mesure | valeur |")
    print(f"|---|---:|")
    print(f"| ridge observé | corr {obs['corr']:+.4f} · MRR {obs['mrr']:.4f} |")
    print(f"| nul ({a.permutations} permutations) | {np.mean(nul):.4f} ± {np.std(nul):.4f} |")
    print(f"| hasard | 0 · {hasard:.4f} |")
    print(f"| **p** | **{p:.3f}** |")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
