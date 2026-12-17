#!/usr/bin/env python3
"""generer_consignes_analogie.py — N4.9 : corpus d'analogie pour les consignes courtes.

Génère un JSONL déterministe (clés `q`, `r`, `regle`) à partir des **mots vus** dans
`data/consignes_train.jsonl` (49 mots uniques, en minuscules ; les 10 mots tenus de
`data/consignes_val.jsonl` sont exclus).

Règles générées (9 × 98 = 882 exemples) :

- règles **vues** dans `data/consignes_train.jsonl` (4) :
  - `repete`   : « Répète : m » → `m`
  - `maj`      : « Mets en majuscules : m » → `m.upper()`
  - `min`      : « Mets en minuscules : M » → `M.lower()`
  - `deux`     : « Écris deux fois : m » → `m m`
- règles **analogues**, jamais vues dans le train N4.9 (5) :
  - `parentheses` : « Mets entre parenthèses : m » → `(m)`
  - `guillemets`  : « Mets entre guillemets : m » → `« m »`
  - `accolades`   : « Mets entre accolades : m » → `{m}`
  - `quatre`      : « Écris quatre fois : m » → `m m m m`
  - `cinq`        : « Écris cinq fois : m » → `m m m m m`

Les règles d'évaluation N4.9 (`crochets`, `trois_fois`) ne sont **jamais** générées.
Chaque règle est déclinée sur les 98 formes des 49 mots vus : chaque mot en minuscules
**et** en majuscules (la casse d'entrée est conservée par `repete`, `deux`, `quatre`,
`cinq`, `parentheses`, `guillemets`, `accolades` ; `maj` et `min` transforment la casse).
Les exemples sont mélangés avec `random.Random(graine)` (graine 0 par défaut) : même
donnée + même graine ⇒ fichier identique octet pour octet.

Usage :
    python3 tools/generer_consignes_analogie.py --sortie work/n4-analogie/analogie.jsonl
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random

RACINE = pathlib.Path(__file__).resolve().parents[1]
DATA_DEFAUT = RACINE / "data" / "consignes_train.jsonl"

# (regle, libellé, transformation) — ordre canonique avant mélange.
REGLES: list[tuple[str, str, object]] = [
    ("repete", "Répète", lambda m: m),
    ("maj", "Mets en majuscules", lambda m: m.upper()),
    ("min", "Mets en minuscules", lambda m: m.lower()),
    ("deux", "Écris deux fois", lambda m: f"{m} {m}"),
    ("parentheses", "Mets entre parenthèses", lambda m: f"({m})"),
    ("guillemets", "Mets entre guillemets", lambda m: f"« {m} »"),
    ("accolades", "Mets entre accolades", lambda m: "{" + m + "}"),
    ("quatre", "Écris quatre fois", lambda m: " ".join([m] * 4)),
    ("cinq", "Écris cinq fois", lambda m: " ".join([m] * 5)),
]
# Règles d'évaluation (N4.9 inédites) : interdites dans le train.
REGLES_EVAL = ("crochets", "trois_fois")


def mots_vus(data: pathlib.Path) -> list[str]:
    """Mots uniques (minuscules, triés) présents dans le train source."""
    mots: set[str] = set()
    for ligne in data.read_text(encoding="utf-8").splitlines():
        if not ligne.strip():
            continue
        p = json.loads(ligne)
        mot = p["q"].split(" : ", 1)[1]
        mots.add(mot.lower())
    return sorted(mots)


def generer(data: pathlib.Path, graine: int = 0) -> list[dict]:
    """Construit les 882 paires d'analogie, mélangées de façon déterministe."""
    mots = mots_vus(data)
    exemples: list[dict] = []
    for regle, libelle, transfo in REGLES:
        if regle in REGLES_EVAL:
            raise AssertionError(f"règle d'évaluation interdite dans le train : {regle}")
        for mot in mots:
            for forme in (mot, mot.upper()):
                exemples.append({
                    "q": f"{libelle} : {forme}",
                    "r": str(transfo(forme)),
                    "regle": regle,
                })
    random.Random(graine).shuffle(exemples)
    return exemples


def ecrire(exemples: list[dict], sortie: pathlib.Path) -> None:
    sortie.parent.mkdir(parents=True, exist_ok=True)
    contenu = "".join(
        json.dumps(e, ensure_ascii=False) + "\n" for e in exemples
    )
    sortie.write_text(contenu, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sortie", required=True, help="chemin JSONL de sortie")
    ap.add_argument("--data", default=str(DATA_DEFAUT),
                    help="corpus source des mots vus (défaut : data/consignes_train.jsonl)")
    ap.add_argument("--graine", type=int, default=0, help="graine du mélange déterministe")
    a = ap.parse_args()
    exemples = generer(pathlib.Path(a.data), a.graine)
    ecrire(exemples, pathlib.Path(a.sortie))
    print(json.dumps({
        "sortie": a.sortie,
        "exemples": len(exemples),
        "mots": len(mots_vus(pathlib.Path(a.data))),
        "regles": [r[0] for r in REGLES],
        "graine": a.graine,
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
