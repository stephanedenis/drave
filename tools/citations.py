#!/usr/bin/env python3
"""citations.py — le contrôle de citation : ce que la réponse affirme est-il dans les extraits ?

POURQUOI. Un RAG peut citer [1] et **inventer** un nom, un chiffre, une date absents du passage.
Le 3 B a refusé plusieurs fois plutôt que d'inventer, mais **rien ne le contraint**. Ce module
vérifie, après coup, que les **noms propres** et les **nombres** de la réponse se retrouvent dans
les passages fournis. Ce n'est pas une preuve de vérité (un nom présent peut être mal attribué) :
c'est un **détecteur de fabrication**.

LE DISPOSITIF. Les noms = suites de mots capitalisés (`Immanuel Kant`, `Victor Hugo`) ; les nombres
= suites de chiffres (avec espaces, points, virgules) ; la comparaison est normalisée (casse,
accents, espaces). Un nom est **absent** s'il n'apparaît pas dans le texte des passages.

CE QUI N'EST PAS MESURÉ. La **mauvaise attribution** (le nom est dans l'extrait mais attribué au
mauvais auteur) ; les paraphrases (un nom écrit autrement) ; les noms d'un seul mot trop courts.

USAGE.
  python3 tools/citations.py --reponse "..." --passage "..."   (répétable)
  python3 -c "from tools.citations import verifier; ..."
"""

import re
import sys

PLI = str.maketrans("àâäéèêëîïôöùûüçñœæ", "aaaeeeeiioouuucnoe")
NOM = re.compile(r"\b[A-ZÀ-Ý][a-zà-ÿ'’-]+(?:\s+[A-ZÀ-Ý][a-zà-ÿ'’-]+)+")
NOMBRE = re.compile(r"\d[\d  .,]*\d|\d")
MOT = re.compile(r"[a-zà-ÿ0-9']+")


def norm(s):
    return " ".join(s.lower().translate(PLI).split())


def verifier(reponse, passages, question=""):
    """(noms_absents, nombres_absents) — normalisés ; les nombres < 2 chiffres sont ignorés.

    Un nom d'un seul mot est ignoré (trop souvent un début de phrase) ; le titre de la
    **question** est accepté (le citer n'est pas fabriquer), et les nombres de la question aussi.
    """
    texte = norm(" ".join(passages) + " " + (question or ""))
    mots_passage = set(MOT.findall(texte))
    noms, nombres = [], []
    for m in NOM.finditer(reponse):
        nom = m.group(0).strip()
        if len(nom) < 3:
            continue
        n = norm(nom)
        # présent si la suite exacte est dans le texte, ou si tous ses mots y sont
        if n in texte or all(x in mots_passage for x in n.split()):
            continue
        noms.append(nom)
    for m in NOMBRE.finditer(reponse):
        n = re.sub(r"[^0-9]", "", m.group(0))
        if len(n) < 2:
            continue
        if n in re.sub(r"[^0-9]", "", texte):
            continue
        nombres.append(m.group(0).strip())
    return noms, nombres


def principal() -> int:
    import argparse
    a = argparse.ArgumentParser()
    a.add_argument("--reponse", required=True)
    a.add_argument("--passage", action="append", required=True)
    args = a.parse_args()
    noms, nombres = verifier(args.reponse, args.passage)
    if not noms and not nombres:
        print("✅ tous les noms et nombres de la réponse sont dans les passages")
        return 0
    if noms:
        print("⚠ noms absents des passages :", ", ".join(noms))
    if nombres:
        print("⚠ nombres absents des passages :", ", ".join(nombres))
    return 1


if __name__ == "__main__":
    sys.exit(principal())
