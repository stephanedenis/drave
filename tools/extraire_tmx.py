#!/usr/bin/env python3
"""extraire_tmx.py — un corpus parallèle FR/EN propre, extrait du TMX OpenSubtitles.

POURQUOI. Le lexique V14 français appris sur 1 000 paires (N6.3a) plafonne à 57 % de couverture.
Le TMX complet fait 6,2 Go décompressés, mais il est **bruité** : les premières paires montrent des
sous-titres où le champ `fr` contient de l'anglais. Extraire plus sans filtrer, c'est apprendre du
bruit.

LE FILTRE (par paire) :
  - les deux textes font entre 3 et 40 mots ;
  - le texte français contient au moins **2 mots vides français** (le, la, de, que…) ;
  - le texte anglais contient au moins **2 mots vides anglais** (the, of, to…) ;
  - le recouvrement de caractères (3-grammes) entre les deux textes est **< 0,6** (pas une copie) ;
  - le rapport de longueur est dans **[0,4 ; 2,5]**.

SORTIE. Un JSON `[{en, fr}, …]` (ou JSONL) — le format attendu par `v14_francais.py`.

USAGE.
  python3 tools/extraire_tmx.py --paires 2000 --sortie work/nuit-27-11/paires-2k.json
  python3 tools/extraire_tmx.py --paires 20000 --sortie work/nuit-27-11/paires-20k.json
"""
from __future__ import annotations

import argparse
import gzip
import html
import json
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
VIDES_FR = set("le la les de des du un une et est que qui dans pour pas sur au aux en il elle ils elles nous vous ce cette ces son sa ses leur avec ne se plus ou".split())
VIDES_EN = set("the a an of to and in is that it for on with as was are be this you not have from at or by".split())
RE_TU = re.compile(r"<tu>(.*?)</tu>", re.S)
RE_TUV = re.compile(r'<tuv xml:lang="(en|fr)"><seg>(.*?)</seg></tuv>', re.S)


def mots(t: str) -> int:
    return len(re.findall(r"\b\w+\b", t))


def trigrammes(t: str) -> set[str]:
    t = re.sub(r"\s+", " ", t.lower())
    return {t[i:i + 3] for i in range(len(t) - 2)}


def jaccard(a: str, b: str) -> float:
    A, B = trigrammes(a), trigrammes(b)
    return len(A & B) / max(len(A | B), 1)


def garder(en: str, fr: str) -> bool:
    ne, nf = mots(en), mots(fr)
    if not (3 <= ne <= 40 and 3 <= nf <= 40):
        return False
    if len(set(re.findall(r"\w+", fr.lower())) & VIDES_FR) < 2:
        return False
    if len(set(re.findall(r"\w+", en.lower())) & VIDES_EN) < 2:
        return False
    if jaccard(en, fr) >= 0.6:
        return False
    r = nf / max(ne, 1)
    return 0.4 <= r <= 2.5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tmx", default=str(RACINE / "data/opensubtitles/en-fr.tmx.gz"))
    ap.add_argument("--paires", type=int, default=20000)
    ap.add_argument("--sortie", default=str(RACINE / "work/nuit-27-11/paires.json"))
    a = ap.parse_args()

    gardees = []
    vues = 0
    with gzip.open(a.tmx, "rt", encoding="utf-8", errors="ignore") as f:
        tampon = ""
        for ligne in f:
            tampon += ligne
            if "</tu>" not in ligne:
                if len(tampon) > 4_000_000:  # garde-fou mémoire
                    tampon = tampon[-100_000:]
                continue
            blocs = RE_TU.findall(tampon)
            tampon = tampon.split("</tu>")[-1]
            for bloc in blocs:
                d = {lang: html.unescape(seg.strip()) for lang, seg in RE_TUV.findall(bloc)}
                if "en" not in d or "fr" not in d:
                    continue
                vues += 1
                if garder(d["en"], d["fr"]):
                    gardees.append({"en": d["en"], "fr": d["fr"]})
                if len(gardees) >= a.paires:
                    break
            if len(gardees) >= a.paires:
                break
            if vues % 100_000 == 0:
                print(f"[tmx] {vues} paires vues, {len(gardees)} gardées", file=sys.stderr, flush=True)
    p = pathlib.Path(a.sortie)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(gardees, ensure_ascii=False), encoding="utf-8")
    print(f"{len(gardees)} paires gardées sur {vues} vues ({100*len(gardees)/max(vues,1):.1f} %) → {p}")


if __name__ == "__main__":
    main()
