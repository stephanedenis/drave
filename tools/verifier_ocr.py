#!/usr/bin/env python3
"""verifier_ocr.py — refait l'OCR d'un document de la campagne et compare sa signature.

POURQUOI. Le 2026-11-29, un OCR de test lancé pendant la campagne a partagé le dossier
temporaire des pages (`work/ocr-tmp`) : les deux processus pouvaient océriser les pages de
l'autre. Le défaut est corrigé (un dossier par processus), mais les documents dont le
traitement a chevauché la fenêtre doivent être **vérifiés**, pas supposés sains. Ce script
refait l'OCR — dossier privé —, re-signe le texte et compare le sha256 du texte à celui que la
campagne a écrit. Identique : le document n'a pas été pollué. Différent : il est nommé et, avec
`--corriger`, le RSN est réécrit et la correction consignée.

LE DISPOSITIF. `work/dossier-vivant/ocr-index.jsonl` (les lignes) ; `tools/ocr_scans.ocr_pdf`
(le même OCR, 150 dpi, fra+eng) ; le même détecteur de langue ; les mêmes signataires (le
lexique pour le français, le décomposeur pour l'anglais) ; `sha256` du texte.

USAGE.
  python3 tools/verifier_ocr.py --lignes 19-27
  python3 tools/verifier_ocr.py --lignes 19-27 --corriger
  python3 tools/verifier_ocr.py --id 5ed8bf62c18e6cd8
"""

import argparse
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import tools.ocr_scans as O  # noqa: E402
from tools.v14_francais import STOP  # noqa: E402
from tools.drave_quotidien import signer_fr, signer_en  # noqa: E402
from tools.rsn_codec import encoder, verifier  # noqa: E402
from tools.lexique_v14 import charger  # noqa: E402
from tools.rsn_atomes import charger_decomposeur  # noqa: E402

SORTIE = RACINE / "work/dossier-vivant/verification-ocr.json"


def lignes_index():
    out = []
    for l in open(O.OCR_INDEX, encoding="utf-8"):
        try:
            out.append(json.loads(l))
        except Exception:
            pass
    return out


def signer(texte, pages, lex, ybar, decomp):
    mots = texte[:4000].lower().split()
    fr = sum(1 for m in mots if m in STOP)
    en = sum(1 for m in mots if m in O.EN)
    lg = "fra" if fr >= en else "eng"
    c = signer_fr(texte[:20000], lex, ybar, langue=lg) if lg == "fra" else signer_en(texte[:20000], decomp)
    doc = encoder(c["body"], c["annotation"])
    return lg, c, doc


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--lignes", default=None, help="plage 1-based, « 19-27 »")
    a.add_argument("--id", action="append", default=[])
    a.add_argument("--corriger", action="store_true")
    a.add_argument("--pages-max", type=int, default=40)
    args = a.parse_args()

    idx = lignes_index()
    choix = []
    if args.lignes:
        d, f = args.lignes.split("-") if "-" in args.lignes else (args.lignes, args.lignes)
        choix = [x for i, x in enumerate(idx, 1) if int(d) <= i <= int(f)]
    if args.id:
        choix += [x for x in idx if x.get("id") in set(args.id)]
    choix = [x for x in choix if not x.get("erreur")]
    if not choix:
        print("aucun document de succès dans la sélection", file=sys.stderr)
        return 2

    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    decomp, _ = charger_decomposeur()

    chemins = {s["id"]: s["path"] for s in O.scans()}
    corrections = []
    resultats = []
    for k, x in enumerate(choix, 1):
        t = time.perf_counter()
        chemin = chemins.get(x["id"])
        if chemin is None:
            print(f"[{k}/{len(choix)}] {x['id']} : source absente", file=sys.stderr)
            continue
        texte, n = O.ocr_pdf(chemin, args.pages_max)
        if len(texte) < 50:
            print(f"[{k}/{len(choix)}] {x['id']} : OCR vide (la campagne avait un texte)", file=sys.stderr)
            resultats.append({"id": x["id"], "verdict": "ocr-vide", "relpath": x["relpath"]})
            continue
        lg, c, doc = signer(texte, n, lex, ybar, decomp)
        ms = round((time.perf_counter() - t) * 1000)
        meme = c["hash"] == x.get("hash")
        verdict = "identique" if meme else "different"
        resultats.append({"id": x["id"], "verdict": verdict, "langue": lg, "pages": n,
                          "hash_campagne": x.get("hash"), "hash_refait": c["hash"],
                          "couverture_campagne": x.get("couverture"),
                          "couverture_refaite": doc["annotation"]["couverture"],
                          "ms": ms, "relpath": x["relpath"]})
        print(f"[{k}/{len(choix)}] {x['id']} · {verdict} · {lg} · {n} p · {ms} ms · {x['relpath'][:55]}",
              flush=True)
        if not meme and args.corriger:
            (O.RSN / (x["id"] + ".rsn.json")).write_text(
                json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
            corrections.append({"id": x["id"], "relpath": x["relpath"],
                                "hash_avant": x.get("hash"), "hash_apres": c["hash"],
                                "langue": lg, "pages": n,
                                "couverture_avant": x.get("couverture"),
                                "couverture_apres": doc["annotation"]["couverture"]})
    SORTIE.write_text(json.dumps({"verifies": resultats, "corrections": corrections},
                                 ensure_ascii=False, indent=1), encoding="utf-8")
    identiques = sum(1 for r in resultats if r["verdict"] == "identique")
    differents = sum(1 for r in resultats if r["verdict"] == "different")
    print(f"fin : {identiques} identiques, {differents} différents, {len(corrections)} corrigés · "
          f"{SORTIE.relative_to(RACINE)}")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
