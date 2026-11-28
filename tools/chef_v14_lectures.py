#!/usr/bin/env python3
"""chef_v14_lectures.py — N6.3b2 : quelle LECTURE de l'état porte les atomes ?

POURQUOI. Le chef `v14` (N6.3b) est négatif : la moyenne des états (`z`) fait MRR 0,0169,
sous le lexique (0,0219) et à peine au-dessus du hasard (0,0164). La question est alors :
est-ce le **chef** qui est mauvais, ou la **lecture** ? Ce banc compare quatre lectures du
MÊME état, dans le MÊME passage avant, sur les MÊMES paires :

  - `moyenne`  : la moyenne sur toutes les positions (le `z` du protocole sémantique) ;
  - `derniere` : l'état de la dernière position (la lecture « séquence ») ;
  - `mots`     : la moyenne des états aux **fins de mots** (une lecture par token approchée) ;
  - `max`      : le max par dimension (un pooling qui garde les activations fortes).

Le chef est un ridge ACP 20 + λ 10, le découpage 1 600/400 est celui de N6.3b, la cible est la
signature V14 anglaise de la paire. La référence est le lexique sur les mêmes 400 paires.

CONTRÔLES. Permutation de l'appariement d'entraînement (100) pour chaque lecture ; hasard du
retrieval ; et l'écart au lexique. Coût : une passe avant du natif par phrase (~35 min pour 2 000).

SORTIE. `reports/chef-v14-lectures.json` et un tableau.

USAGE.
  python3 tools/chef_v14_lectures.py --paires 2000 --test 400 --permutations 100
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import chef_ridge, corr_centree, mrr  # noqa: E402
from tools.v14_francais import construire_lexique, mots_fr, predire  # noqa: E402

SEPARATEURS = b" .,;:!?\n\t-'\"()"


def lectures(x: np.ndarray, ids: list[int]) -> dict:
    idx = [i - 1 for i in range(1, len(ids))
           if ids[i] in SEPARATEURS and ids[i - 1] not in SEPARATEURS]
    return {"moyenne": x.mean(0),
            "derniere": x[-1],
            "mots": x[idx].mean(0) if idx else x[-1],
            "max": x.max(0)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--paires", type=int, default=2000)
    ap.add_argument("--test", type=int, default=400)
    ap.add_argument("--composantes", type=int, default=20)
    ap.add_argument("--lam", type=float, default=10.0)
    ap.add_argument("--permutations", type=int, default=100)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
    ap.add_argument("--json", default=str(RACINE / "reports/chef-v14-lectures.json"))
    a = ap.parse_args()

    from tools.ecart_natif_nipada import Natif
    from tools.sonde_atomes import charger_decomposeur, signature_v14
    natif = Natif(pathlib.Path(a.drvm))
    decomp = charger_decomposeur()

    d = json.load(open(a.source, encoding="utf-8"))
    random.Random(a.graine).shuffle(d)
    d = d[:a.paires]
    docs, Y, Z = [], [], {k: [] for k in ("moyenne", "derniere", "mots", "max")}
    for k, p in enumerate(d):
        fr, en = p.get("fr", ""), p.get("en", "")
        if not fr or not en:
            continue
        ids = list(fr[:192].encode("utf-8"))
        x = natif.etats(ids)
        lec = lectures(x, ids)
        for nom in Z:
            Z[nom].append(lec[nom])
        docs.append(mots_fr(fr))
        Y.append(signature_v14(decomp, en))
        if len(docs) % 200 == 0:
            print(f"[lectures] {len(docs)} paires", file=sys.stderr, flush=True)
    Y = np.array(Y)
    idx = list(range(len(docs)))
    random.Random(a.graine).shuffle(idx)
    test, train = idx[:a.test], idx[a.test:]

    # référence : le lexique
    vocab = sorted({w for i in train for w in docs[i]})
    vi = {w: j for j, w in enumerate(vocab)}
    Ybar, L = construire_lexique(docs, Y, vi, train)
    P_lex = np.array([predire(docs[i], Ybar, L, vi) for i in test])
    ref = {"corr_centree": round(corr_centree(P_lex, Y[test]), 4), "mrr": round(mrr(P_lex, Y[test]), 4)}

    rng = np.random.default_rng(a.graine)
    resultats = {}
    for nom in ("moyenne", "derniere", "mots", "max"):
        Z[nom] = np.array(Z[nom])
        P, part = chef_ridge(Z[nom][train], Y[train], Z[nom][test], a.composantes, a.lam)
        corr, m = corr_centree(P, Y[test]), mrr(P, Y[test])
        nul = []
        for _ in range(a.permutations):
            perm = rng.permutation(np.array(train))
            Pp, _ = chef_ridge(Z[nom][train], Y[perm], Z[nom][test], a.composantes, a.lam)
            nul.append(mrr(Pp, Y[test]))
        p = (1 + sum(1 for v in nul if v >= m)) / (1 + len(nul))
        resultats[nom] = {"corr_centree": round(corr, 4), "mrr": round(m, 4), "p": round(p, 4),
                          "nul_moyen": round(float(np.mean(nul)), 4),
                          "nul_ecart": round(float(np.std(nul)), 4),
                          "variance_acp": round(part, 4),
                          "bat_le_lexique": bool(m > ref["mrr"]),
                          "significatif": bool(p <= 0.05)}
        print(f"[lectures] {nom} : corr {corr:+.3f} · MRR {m:.4f} · p {p:.3f}", file=sys.stderr, flush=True)

    hasard = sum(1 / k for k in range(1, len(test) + 1)) / len(test)
    res = {"schema": "drave.chef-v14-lectures", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"paires": len(docs), "train": len(train), "test": len(test),
                           "source": a.source, "cible": "v14 anglaise (décomposeur à graphe)",
                           "chef": f"ACP {a.composantes} + ridge {a.lam}", "permutations": a.permutations},
           "resultat": resultats, "lexique": ref, "mrr_hasard": round(hasard, 4)}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| lecture | corr. centrée | MRR | p | > lexique ? |")
    print("|---|---:|---:|---:|:---:|")
    for nom, r in resultats.items():
        print(f"| `{nom}` | {r['corr_centree']:+.4f} | {r['mrr']:.4f} | {r['p']:.3f} | "
              f"{'oui' if r['bat_le_lexique'] else 'non'} |")
    print(f"| **lexique** | {ref['corr_centree']:+.4f} | {ref['mrr']:.4f} | — | — |")
    print(f"| hasard | 0 | {hasard:.4f} | — | — |")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
