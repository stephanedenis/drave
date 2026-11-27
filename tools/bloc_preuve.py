#!/usr/bin/env python3
"""bloc_preuve.py — le monde mathématique comme BLOC : un contrat typé, un refus, un rejeu.

POURQUOI. Le vocabulaire des trois mondes (`docs/theorie/trois-mondes.md`) dit qu'un bloc est
défini par sa **signature typée**, son **contrat**, sa **trace** et son **coût** — pas par sa
technologie. Le vérificateur CIC existe (`tools/verificateur_cic.py`, 42/42) ; il manquait le
**bloc** : une entrée typée, une sortie typée, un **refus** explicite, un **rejeu** identique.

LE CONTRAT.
  entrée  : {preuve_hex, type_hex, empreinte}            (le type `preuve`)
  sortie  : {verdict: "accepte" | "rejette" | "refus", code, ms}
  refus   : champ manquant, hex invalide, type ouvert ou mal formé, empreinte fausse ;

CE QUI EST MESURÉ.
  1. les **42** entrées du corpus d'or → 42/42 accords ;
  2. les **36** preuves altérées (un octet retourné) → **36/36 rejetées** ;
  3. une entrée **malformée** → refus nommé ;
  4. le **rejeu** : deux appels sur la même entrée rendent le même verdict (bit-exact) ;
  5. le **coût** par preuve.

SORTIE. `reports/bloc-preuve.json` et un tableau.

USAGE.
  python3 tools/bloc_preuve.py --autotest
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.verificateur_cic import (  # noqa: E402
    DecodeError, Kernel, charger_corpus, construire_environnement, decode_exact,
    empreinte, est_clos, indices_hors_portee,
)

CORPUS = RACINE / "tools/tests/cic/corpus_dor_cic_v1.json"


def charger():
    defs_hex, consts_hex, brut, sha = charger_corpus(CORPUS)
    defs, consts, bilan = construire_environnement(defs_hex, consts_hex)
    return {"noyau": Kernel(defs, consts), "sha": sha, "bilan": bilan,
            "entrees": json.loads(brut)["entrees"]}


def juger(entree: dict, noyau: Kernel) -> dict:
    """Le contrat du bloc. Une entrée invalide est REFUSÉE, pas devinée."""
    t0 = time.perf_counter()
    for cle in ("preuve_hex", "type_hex", "empreinte"):
        if not isinstance(entree.get(cle), str) or not entree[cle]:
            return {"verdict": "refus", "code": "PREUVE_ENTREE", "ms": 0.0}
    try:
        preuve = decode_exact(entree["preuve_hex"])
        typ = decode_exact(entree["type_hex"])
    except (DecodeError, ValueError):
        return {"verdict": "refus", "code": "PREUVE_DECODE", "ms": 0.0}
    if not est_clos(preuve):
        return {"verdict": "refus", "code": "PREUVE_OUVERTE", "ms": 0.0}
    if indices_hors_portee(typ):
        return {"verdict": "refus", "code": "PREUVE_TYPE_OUVERT", "ms": 0.0}
    if noyau.type_bien_forme(typ) is None:
        return {"verdict": "refus", "code": "PREUVE_TYPE_MAL_FORME", "ms": 0.0}
    if empreinte(entree["preuve_hex"], entree["type_hex"]) != entree["empreinte"]:
        return {"verdict": "refus", "code": "PREUVE_EMPREINTE", "ms": 0.0}
    verdict = "accepte" if noyau.verify(preuve, typ) else "rejette"
    return {"verdict": verdict, "code": "OK", "ms": round((time.perf_counter() - t0) * 1000, 3)}


def alterer(hexa: str) -> str:
    """Un octet retourné — la preuve change, le verdict doit basculer."""
    brut = bytearray.fromhex(hexa)
    brut[0] ^= 0x01
    return brut.hex()


def autotest() -> int:
    env = charger()
    noyau = env["noyau"]
    accords = 0
    rejets = 0
    alt = 0
    rejeu = 0
    lignes = []
    for e in env["entrees"]:
        r1 = juger(e, noyau)
        r2 = juger(e, noyau)
        ok = r1["verdict"] == e["verdict"]
        accords += ok
        rejeu += (r1["verdict"] == r2["verdict"] and r1["code"] == r2["code"])
        if e["verdict"] == "accepte":
            a = dict(e)
            a["preuve_hex"] = alterer(e["preuve_hex"])
            ra = juger(a, noyau)
            alt += (ra["verdict"] != "accepte")
        lignes.append({"nom": e["nom"], "attendu": e["verdict"], "obtenu": r1["verdict"],
                       "code": r1["code"], "ms": r1["ms"], "rejeu": r1["verdict"] == r2["verdict"]})
    mal = juger({"preuve_hex": "zz", "type_hex": "", "empreinte": ""}, noyau)
    refus_nomme = mal["verdict"] == "refus" and mal["code"] == "PREUVE_ENTREE"
    cout_moyen = sum(l["ms"] for l in lignes) / len(lignes)
    ok = (accords == 42 and alt == 36 and rejeu == 42 and refus_nomme)
    res = {"schema": "drave.bloc-preuve", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "corpus": {"chemin": str(CORPUS.relative_to(RACINE)), "sha256": env["sha"],
                       "entrees": len(env["entrees"]), "defs": env["bilan"]["defs"],
                       "consts": env["bilan"]["consts"]},
           "contrat": {"entree": ["preuve_hex", "type_hex", "empreinte"],
                        "sortie": ["verdict", "code", "ms"],
                        "refus": ["PREUVE_ENTREE", "PREUVE_DECODE", "PREUVE_OUVERTE",
                                   "PREUVE_TYPE_OUVERT", "PREUVE_TYPE_MAL_FORME", "PREUVE_EMPREINTE"]},
           "mesures": {"accords": accords, "preuves_alterees_rejetees": alt,
                        "rejeux_identiques": rejeu, "refus_malforme": refus_nomme,
                        "cout_moyen_ms": round(cout_moyen, 3)},
           "controles": {"tous_les_controles": ok},
           "entrees": lignes}
    p = RACINE / "reports/bloc-preuve.json"
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  accords 42/42 : {accords == 42} ({accords}) · preuves altérées rejetées : {alt}/36 · "
          f"rejeux identiques : {rejeu}/42 · refus malformé : {refus_nomme} · coût {cout_moyen:.3f} ms")
    print(f"  {'✅' if ok else '❌'} bloc preuve · JSON : reports/bloc-preuve.json")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--autotest", action="store_true")
    a = ap.parse_args()
    if a.autotest:
        sys.exit(autotest())
    print("usage : python3 tools/bloc_preuve.py --autotest")


if __name__ == "__main__":
    main()
