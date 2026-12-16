"""sondes.py — les sondes déterministes du programme I (neutralité et informativité).

Une sonde est un **petit classifieur** sans dépendance : un Naïve Bayes multinomial à lissage
de Laplace sur des comptages de mots. Elle répond à deux questions distinctes :

- **sonde de format** : le corps permet-il de prédire le format de surface ? Elle doit
  **échouer** (taux de hasard) — sinon le format fuit dans le corps ;
- **sonde de classe** : le corps permet-il de prédire la classe du sens ? Elle doit
  **réussir** — sinon le corps a détruit le sens.

Le corpus est découpé **par document** : un document n'est jamais dans le train et dans le test,
et ses trois formats restent ensemble, pour que la sonde de format ne mesure pas la mémorisation
d'un document.
"""
from __future__ import annotations

import math
import re
import unicodedata
from typing import Callable, Iterable

_MOT = re.compile(r"[a-z0-9_]+")


def mots_texte(texte: str) -> list[str]:
    """Tonalise simplement : minuscules, accents retirés, mots alphanumériques."""
    t = unicodedata.normalize("NFKD", str(texte))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return _MOT.findall(t)


def features_texte(texte: str) -> dict[str, int]:
    """Comptages de mots : la caractéristique la plus simple d'un corps."""
    out: dict[str, int] = {}
    for m in mots_texte(texte):
        out[m] = out.get(m, 0) + 1
    return out


def aplatir(valeur) -> str:
    """Aplatit un corps JSON en une chaîne de texte (pour la sonde)."""
    if isinstance(valeur, dict):
        return " ".join(f"{k} {aplatir(v)}" for k, v in sorted(valeur.items()))
    if isinstance(valeur, (list, tuple)):
        return " ".join(aplatir(v) for v in valeur)
    return str(valeur)


def naive_bayes(train: list[tuple[dict[str, int], str]],
                test: list[tuple[dict[str, int], str]]) -> tuple[list[str], float]:
    """Naïve Bayes multinomial (Laplace α = 1), déterministe, sans dépendance."""
    classes = sorted({c for _, c in train})
    if not classes:
        return [], 0.0
    docs_par_classe = {c: 0 for c in classes}
    mots_par_classe: dict[str, dict[str, int]] = {c: {} for c in classes}
    vocab: set[str] = set()
    for feats, c in train:
        docs_par_classe[c] += 1
        for w, n in feats.items():
            vocab.add(w)
            mots_par_classe[c][w] = mots_par_classe[c].get(w, 0) + n
    total_docs = sum(docs_par_classe.values())
    V = max(1, len(vocab))
    previsions: list[str] = []
    justes = 0
    for feats, attendu in test:
        meilleur, score_max = classes[0], -math.inf
        for c in classes:
            score = math.log((docs_par_classe[c] + 1) / (total_docs + len(classes)))
            total_c = sum(mots_par_classe[c].values()) + V
            for w, n in feats.items():
                if w not in vocab:
                    continue
                compte = mots_par_classe[c].get(w, 0)
                score += n * math.log((compte + 1) / total_c)
            if score > score_max:
                meilleur, score_max = c, score
        previsions.append(meilleur)
        justes += int(meilleur == attendu)
    return previsions, (justes / len(test) if test else 0.0)


def sonde(exemples_train: Iterable[tuple[object, str]],
          exemples_test: Iterable[tuple[object, str]],
          features: Callable[[object], dict[str, int]]) -> dict:
    """Applique le Naïve Bayes à des exemples `(objet, classe)` avec une fonction de features."""
    train = [(features(obj), cls) for obj, cls in exemples_train]
    test = [(features(obj), cls) for obj, cls in exemples_test]
    previsions, exactitude = naive_bayes(train, test)
    return {
        "n_train": len(train),
        "n_test": len(test),
        "classes": sorted({c for _, c in train}),
        "exactitude": round(exactitude, 4),
        "hasard": round(1.0 / max(1, len({c for _, c in train})), 4),
        "previsions": previsions,
    }
