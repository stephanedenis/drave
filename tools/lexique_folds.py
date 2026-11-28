#!/usr/bin/env python3
"""lexique_folds.py — la consolidation du lexique V14 : 5 folds, λ du ridge, comparaison.

POURQUOI. Le lexique était évalué sur UN découpage (28 000/2 000) et le ridge avec λ = 1 non réglé.
La consolidation : 5 folds sur le jeu caché (`work/lexique-v14/`), le centroïde et le ridge
(λ ∈ {0,1, 1, 10}), et la moyenne ± écart-type — le chiffre honnête de l'instrument.

SORTIE. `reports/lexique-folds.json` et un tableau.

USAGE.
  python3 tools/lexique_folds.py --folds 5
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import corr_centree, mrr
from tools.ridge_permutation import matrice, ridge
from tools.v14_francais import construire_lexique, predire


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=str(RACINE / "work/lexique-v14"))
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--lambdas", default="0.1,1,10")
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/lexique-folds.json"))
    a = ap.parse_args()
    cache = pathlib.Path(a.cache)
    Y = np.load(cache / "cibles.npy").astype(np.float64)
    docs = json.load(open(cache / "docs.json", encoding="utf-8"))
    if len(docs) != len(Y):
        sys.exit(f"désalignement : {len(docs)} docs vs {len(Y)} cibles")
    lambdas = [float(x) for x in a.lambdas.split(",")]
    idx = list(range(len(Y)))
    random.Random(a.graine).shuffle(idx)
    taille = len(idx) // a.folds
    splits = [(idx[:f * taille] + idx[(f + 1) * taille:], idx[f * taille:(f + 1) * taille])
              for f in range(a.folds)]
    res = {"centroide": {"mrr": [], "corr": []}}
    for lam in lambdas:
        res[f"ridge_l{lam}"] = {"mrr": [], "corr": []}
    for f, (train, test) in enumerate(splits):
        vocab = sorted({w for i in train for w in docs[i]})
        vi = {w: j for j, w in enumerate(vocab)}
        Ybar, L = construire_lexique(docs, Y, vi, train)
        P = np.array([predire(docs[i], Ybar, L, vi) for i in test])
        res["centroide"]["mrr"].append(round(mrr(P, Y[test]), 5))
        res["centroide"]["corr"].append(round(corr_centree(P, Y[test]), 4))
        Xtr, Xte = matrice(docs, train, vi), matrice(docs, test, vi)
        for lam in lambdas:
            P = ridge(Xtr, Y[train], Xte, lam=lam)
            res[f"ridge_l{lam}"]["mrr"].append(round(mrr(P, Y[test]), 5))
            res[f"ridge_l{lam}"]["corr"].append(round(corr_centree(P, Y[test]), 4))
        print(f"[folds] fold {f} : " + " · ".join(f"{k} {res[k]['mrr'][-1]:.4f}" for k in res),
              file=sys.stderr, flush=True)
    agregat = {k: {"mrr_moyen": round(float(np.mean(v["mrr"])), 5),
                    "mrr_ecart": round(float(np.std(v["mrr"])), 5),
                    "corr_moyenne": round(float(np.mean(v["corr"])), 4),
                    "mrr_par_fold": v["mrr"]} for k, v in res.items()}
    meilleur = max(agregat, key=lambda k: agregat[k]["mrr_moyen"])
    sortie = {"schema": "drave.lexique-folds", "version": 1,
              "date": __import__("datetime").date.today().isoformat(),
              "dispositif": {"paires": len(Y), "folds": a.folds, "lambdas": lambdas,
                              "graine": a.graine, "cache": str(cache.relative_to(RACINE))},
              "agregat": agregat, "meilleur": meilleur}
    pathlib.Path(a.json).write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| méthode | MRR moyen | écart | corr. moyenne |")
    print("|---|---:|---:|---:|")
    for k, v in agregat.items():
        print(f"| {k} | {v['mrr_moyen']:.5f} | {v['mrr_ecart']:.5f} | {v['corr_moyenne']:+.4f} |")
    print(f"\nmeilleur : {meilleur}\nJSON : {a.json}")


if __name__ == "__main__":
    main()
