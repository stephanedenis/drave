#!/usr/bin/env python3
"""r21_analyse.py — où le lecteur se trompe : la réponse fausse est-elle le fait voisin, ou un autre ?

POURQUOI. `r21_gist.py` mesure le taux de réponses justes ; il ne dit pas **quel** code le modèle a
choisi quand il se trompe. Le dispositif a cinq distracteurs par document, dont deux
**quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la maison »). Ce
script classe chaque réponse fausse : le code du voisin, celui de l'ancien, un des trois codes
lointains, un code absent, ou rien.

CE QUE ÇA MONTRE. Si les échecs tombaient au hasard sur les cinq distracteurs, chaque catégorie
serait à ~20 %. S'ils se concentrent sur le distracteur **le plus proche de la question**, c'est un
effet de **récence**, pas d'entité — et c'est un résultat sur la lecture, pas sur le code.

USAGE.
  python3 tools/r21_analyse.py --resultat reports/r21-gist.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.r21_gist import construire_document, paragraphes  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--resultat", default=str(RACINE / "reports/r21-gist.json"))
    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
    ap.add_argument("--documents", type=int, default=30)
    ap.add_argument("--sections", type=int, default=12)
    ap.add_argument("--graine", type=int, default=20261203)
    ap.add_argument("--json", default=str(RACINE / "reports/r21-analyse.json"))
    a = ap.parse_args()

    rng = random.Random(a.graine)
    paras = paragraphes(pathlib.Path(a.corpus))
    docs = [construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
    by_id = {d["id"]: d for d in docs}
    res = json.load(open(a.resultat, encoding="utf-8"))

    sortie = {"schema": "drave.r21-analyse", "version": 1, "date": "2026-12-04",
              "resultat": a.resultat, "bras": {}}
    for bras, lignes in res["details"].items():
        cat = {"correct": 0, "voisin": 0, "ancien": 0, "lointain": 0, "autre": 0, "aucun": 0}
        for x in lignes:
            d = by_id[x["id"]]
            if x["correct"]:
                cat["correct"] += 1
                continue
            codes = x["codes_vus"]
            if not codes:
                cat["aucun"] += 1
            elif d["distracteurs"][3] in codes:
                cat["voisin"] += 1
            elif d["distracteurs"][4] in codes:
                cat["ancien"] += 1
            elif any(c in codes for c in d["distracteurs"][:3]):
                cat["lointain"] += 1
            else:
                cat["autre"] += 1
        n = len(lignes)
        echecs = n - cat["correct"]
        sortie["bras"][bras] = {"n": n, **cat,
                                "part_echecs_sur_voisin_ou_ancien":
                                    round((cat["voisin"] + cat["ancien"]) / echecs, 4) if echecs else None}

    p = pathlib.Path(a.json)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    print("| bras | justes | voisin | ancien | lointain | autre | aucun | échecs sur quasi-appariement |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for bras, c in sortie["bras"].items():
        part = c["part_echecs_sur_voisin_ou_ancien"]
        print(f"| {bras} | {c['correct']} | {c['voisin']} | {c['ancien']} | {c['lointain']} | "
              f"{c['autre']} | {c['aucun']} | {'—' if part is None else f'{part:.1%}'} |")
    print(f"\nJSON : {a.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
