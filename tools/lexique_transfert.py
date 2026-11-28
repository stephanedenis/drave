#!/usr/bin/env python3
"""lexique_transfert.py — le lexique des sous-titres appliqué à Verne (un autre domaine).

POURQUOI. Le lexique V14 français est appris sur des sous-titres ; sa valeur hors domaine n'est pas
mesurée. Verne est aligné (`data/alignement/verne_fr_en.json`, 3 397 paires) : on applique le
lexique des sous-titres aux phrases françaises de Verne, on compare la signature prédite à la
signature anglaise de Verne, et on met en face **trois références** : la constante (le Ȳ des
sous-titres, sans lexique — le contrôle du décalage de domaine), le lexique **entraîné sur Verne**
(le plafond en domaine), et le hasard du retrieval.

SORTIE. `reports/lexique-transfert.json` et un tableau.

USAGE.
  python3 tools/lexique_transfert.py
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import corr_centree, mrr
from tools.lexique_v14 import ATOMES, charger
from tools.sonde_atomes import charger_decomposeur, signature_v14
from tools.v14_francais import construire_lexique, mots_fr, predire


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verne", default=str(RACINE / "data/alignement/verne_fr_en.json"))
    ap.add_argument("--meta", default=str(RACINE / "reports/lexique-v14-30k.meta.json"))
    ap.add_argument("--test", type=int, default=1000)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/lexique-transfert.json"))
    a = ap.parse_args()
    lex, ybar = charger(pathlib.Path(a.meta), avec_ybar=True)
    ybar = np.array(ybar, dtype=np.float64)
    d = json.load(open(a.verne, encoding="utf-8"))
    paires = [(p["fr"], p["en"]) for p in d["paires"] if p.get("fr") and p.get("en")]
    random.Random(a.graine).shuffle(paires)
    paires = paires[: a.test]
    decomp = charger_decomposeur()
    Y, docs = [], []
    for k, (fr, en) in enumerate(paires):
        Y.append(signature_v14(decomp, en)); docs.append(mots_fr(fr))
        if (k + 1) % 200 == 0:
            print(f"[verne] {k+1}/{len(paires)}", file=sys.stderr, flush=True)
    Y = np.array(Y)
    vi = {w: j for j, w in enumerate(lex)}
    def predire_art(doc):
        p = np.zeros(14); n = 0
        for w in doc:
            if w in lex:
                for sym, v in lex[w].items():
                    p[ATOMES.index(sym)] += v
                n += 1
        p = ybar + (p / n if n else 0.0)
        p = np.clip(p, 0, None); s = p.sum()
        return p / s if s > 0 else p
    P_art = np.array([predire_art(doc) for doc in docs])
    P_const = np.tile(ybar / ybar.sum(), (len(docs), 1))
    # le lexique entraîné sur Verne (70/30)
    n = len(docs)
    train, test = list(range(int(0.7 * n))), list(range(int(0.7 * n), n))
    vocab = sorted({w for i in train for w in docs[i]})
    vi2 = {w: j for j, w in enumerate(vocab)}
    Ybar_v, L = construire_lexique(docs, Y, vi2, train)
    P_dom = np.array([predire(docs[i], Ybar_v, L, vi2) for i in test])
    couv = [sum(1 for w in doc if w in lex) / max(len(doc), 1) for doc in docs]
    res = {"schema": "drave.lexique-transfert", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"paires_verne": len(docs), "test_domaine": len(test),
                           "lexique": "sous-titres 30 k (artefact v0)", "cible": "signature V14 anglaise de Verne"},
           "resultat": {
               "sous_titres_sur_verne": {"corr": round(corr_centree(P_art, Y), 4), "mrr": round(mrr(P_art, Y), 5)},
               "constante_ybar": {"corr": round(corr_centree(P_const, Y), 4), "mrr": round(mrr(P_const, Y), 5)},
               "verne_en_domaine": {"corr": round(corr_centree(P_dom, Y[test]), 4), "mrr": round(mrr(P_dom, Y[test]), 5)},
               "hasard": round(1.0 / len(docs), 5),
               "couverture_sous_titres": round(float(np.mean(couv)), 4)},
           "controles": {"le_transfert_bat_la_constante": bool(corr_centree(P_art, Y) > corr_centree(P_const, Y)),
                          "l_en_domaine_bat_le_transfert": bool(corr_centree(P_dom, Y[test]) > corr_centree(P_art[test], Y[test]))}}
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| lecture | corr. centrée | MRR |")
    print("|---|---:|---:|")
    for k in ("sous_titres_sur_verne", "constante_ybar", "verne_en_domaine"):
        v = res["resultat"][k]
        print(f"| {k} | {v['corr']:+.4f} | {v['mrr']:.5f} |")
    print(f"| hasard | 0 | {res['resultat']['hasard']:.5f} |")
    print(f"\ncouverture du lexique : {res['resultat']['couverture_sous_titres']:.3f} · {res['controles']}")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
