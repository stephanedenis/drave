#!/usr/bin/env python3
"""chef_v14_folds.py — N6.3b2 (validation) : le résultat `mots` tient-il sur 5 folds ?

POURQUOI. N6.3b2 a montré, sur UN découpage (1 600/400), que la lecture `mots` est la seule
significative (MRR 0,0190, p 0,040) et que `z` est la pire (0,0169, p 0,317). La fiche nomme sa
limite : « 400 tests, un seul split ». Ce banc refait l'évaluation en **5 folds** (validation
croisée), sur les mêmes 2 000 paires et les mêmes quatre lectures, et **sauve les états** pour que
la vérification soit rejouable sans recalculer les passes avant.

CE QUI EST MESURÉ. Par fold : le MRR et la corrélation centrée des quatre lectures et du lexique ;
l'agrégat (moyenne ± écart-type) ; et la comparaison appariée `mots` contre le lexique.

SORTIE. `reports/chef-v14-folds.json` + `work/nuit-27-11/etats-2k.npz` (les états, réutilisables).

USAGE.
  python3 tools/chef_v14_folds.py --paires 2000 --folds 5
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import chef_ridge, corr_centree, mrr
from tools.chef_v14_lectures import lectures
from tools.v14_francais import construire_lexique, mots_fr, predire

NOMS = ("moyenne", "derniere", "mots", "max")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--paires", type=int, default=2000)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--composantes", type=int, default=20)
    ap.add_argument("--lam", type=float, default=10.0)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
    ap.add_argument("--etats", default=str(RACINE / "work/nuit-27-11/etats-2k.npz"))
    ap.add_argument("--json", default=str(RACINE / "reports/chef-v14-folds.json"))
    a = ap.parse_args()

    p_etats = pathlib.Path(a.etats)
    p_docs = p_etats.with_suffix(".docs.json")
    if p_etats.exists() and p_docs.exists():
        d = np.load(p_etats)
        Z = {n: d[f"Z_{n}"] for n in NOMS}
        Y = d["Y"]
        docs = json.load(open(p_docs, encoding="utf-8"))
        print(f"[folds] états chargés : {p_etats}", file=sys.stderr, flush=True)
    else:
        from tools.ecart_natif_nipada import Natif
        from tools.sonde_atomes import charger_decomposeur, signature_v14
        natif = Natif(pathlib.Path(a.drvm))
        decomp = charger_decomposeur()
        raw = json.load(open(a.source, encoding="utf-8"))
        random.Random(a.graine).shuffle(raw)
        raw = raw[:a.paires]
        docs, Y, Z = [], [], {n: [] for n in NOMS}
        for k, p in enumerate(raw):
            fr, en = p.get("fr", ""), p.get("en", "")
            if not fr or not en:
                continue
            ids = list(fr[:192].encode("utf-8"))
            lec = lectures(natif.etats(ids), ids)
            for n in NOMS:
                Z[n].append(lec[n])
            docs.append(mots_fr(fr))
            Y.append(signature_v14(decomp, en))
            if len(docs) % 200 == 0:
                print(f"[folds] {len(docs)} paires", file=sys.stderr, flush=True)
        Y = np.array(Y)
        Z = {n: np.array(Z[n]) for n in NOMS}   # les listes doivent devenir des tableaux
        p_etats.parent.mkdir(parents=True, exist_ok=True)
        np.savez(p_etats, Y=Y, **{f"Z_{n}": np.array(Z[n]) for n in NOMS})
        json.dump(docs, open(p_docs, "w", encoding="utf-8"), ensure_ascii=False)
        print(f"[folds] états sauvés : {p_etats}", file=sys.stderr, flush=True)

    idx = list(range(len(docs)))
    random.Random(a.graine).shuffle(idx)
    taille = len(idx) // a.folds
    splits = [(idx[:f * taille] + idx[(f + 1) * taille:], idx[f * taille:(f + 1) * taille])
              for f in range(a.folds)]
    par_fold = []
    for f, (train, test) in enumerate(splits):
        vocab = sorted({w for i in train for w in docs[i]})
        vi = {w: j for j, w in enumerate(vocab)}
        Ybar, L = construire_lexique(docs, Y, vi, train)
        P_lex = np.array([predire(docs[i], Ybar, L, vi) for i in test])
        ligne = {"fold": f, "n_test": len(test),
                 "lexique": {"corr": round(corr_centree(P_lex, Y[test]), 4), "mrr": round(mrr(P_lex, Y[test]), 4)},
                 "lectures": {}}
        for n in NOMS:
            P, _ = chef_ridge(Z[n][train], Y[train], Z[n][test], a.composantes, a.lam)
            ligne["lectures"][n] = {"corr": round(corr_centree(P, Y[test]), 4), "mrr": round(mrr(P, Y[test]), 4)}
        par_fold.append(ligne)
        print(f"[folds] fold {f} : " + " · ".join(f"{n} {ligne['lectures'][n]['mrr']:.4f}" for n in NOMS)
              + f" · lexique {ligne['lexique']['mrr']:.4f}", file=sys.stderr, flush=True)

    agregat = {}
    for n in NOMS:
        m = [l["lectures"][n]["mrr"] for l in par_fold]
        c = [l["lectures"][n]["corr"] for l in par_fold]
        agregat[n] = {"mrr_moyen": round(float(np.mean(m)), 4), "mrr_ecart": round(float(np.std(m)), 4),
                       "corr_moyenne": round(float(np.mean(c)), 4), "mrr_par_fold": m}
    lex = [l["lexique"]["mrr"] for l in par_fold]
    agregat["lexique"] = {"mrr_moyen": round(float(np.mean(lex)), 4), "mrr_ecart": round(float(np.std(lex)), 4),
                           "mrr_par_fold": lex}
    diff = [par_fold[i]["lexique"]["mrr"] - par_fold[i]["lectures"]["mots"]["mrr"] for i in range(len(par_fold))]
    res = {"schema": "drave.chef-v14-folds", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"paires": len(docs), "folds": a.folds, "chef": f"ACP {a.composantes} + ridge {a.lam}",
                           "etats": str(p_etats)}, "par_fold": par_fold, "agregat": agregat,
           "comparaison": {"lexique_moins_mots_moyen": round(float(np.mean(diff)), 4),
                            "ecart": round(float(np.std(diff)), 4), "par_fold": diff}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| lecture | MRR moyen | écart | corr. moyenne |")
    print("|---|---:|---:|---:|")
    for n in NOMS:
        a_ = agregat[n]
        print(f"| `{n}` | {a_['mrr_moyen']:.4f} | {a_['mrr_ecart']:.4f} | {a_['corr_moyenne']:+.4f} |")
    a_ = agregat["lexique"]
    print(f"| **lexique** | {a_['mrr_moyen']:.4f} | {a_['mrr_ecart']:.4f} | — |")
    print(f"\nlexique − mots : {res['comparaison']['lexique_moins_mots_moyen']:+.4f} "
          f"± {res['comparaison']['ecart']:.4f} (5 folds)")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
