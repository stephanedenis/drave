#!/usr/bin/env python3
"""generer_consignes_couverture.py — N4.11 : split par donnée (mots tenus) à règles couvertes.

Construit un corpus d'entraînement **déterministe** (graine 0) où les **8 règles**
sont toutes couvertes à l'entraînement, sur les **49 mots vus** de
`data/consignes_train.jsonl` (formes minuscule et MAJUSCULE, soit 98 formes par règle,
784 paires), et des jeux d'évaluation sur les **10 mots tenus** de
`data/consignes_val.jsonl` (aucun de ces mots n'apparaît dans le train).

Règles couvertes (libellés et transformations alignés sur les données existantes :
`data/consignes_train.jsonl`, `work/n4-sft-142m/consignes_inedites.jsonl`,
`tools/generer_consignes_analogie.py`) :

- `repete`      : « Répète : m » → `m`
- `maj`         : « Mets en majuscules : m » → `m.upper()`
- `min`         : « Mets en minuscules : M » → `M.lower()`
- `deux`        : « Écris deux fois : m » → `m m`
- `parentheses` : « Mets entre parenthèses : m » → `(m)`
- `guillemets`  : « Mets entre guillemets : m » → `« m »`
- `crochets`    : « Mets entre crochets : m » → `[m]`
- `trois_fois`  : « Écris trois fois : m » → `m m m`

Jeux d'évaluation (mots tenus, canonique = convention des jeux existants : `min` reçoit
le mot en MAJUSCULES, `maj` le mot en minuscules, les 6 autres règles le mot en
minuscules) :

- 8 fichiers `eval_tenus_<regle>.jsonl` (10 paires chacun, 80 au total) ;
- `eval_tenus_canonique.jsonl` (les 80, concaténation dans l'ordre canonique) ;
- `eval_tenus_deux_casses.jsonl` (8 règles × 10 mots × 2 casses = 160 paires) ;
- `eval_vus_canonique.jsonl` (8 règles × 49 mots vus = 392 paires, témoin positif).

Contrôles négatifs (mêmes entrées que le jeu canonique tenu, sauf mention) :

- `controle_aleatoire.jsonl` : attendu décalé d'un cran après mélange `Random(0)` (aucun
  item ne conserve son attendu ; l'entrée `q` est inchangée) ;
- `controle_sans_regle.jsonl` : préfixe de règle remplacé par « Fais ceci », jamais vu ;
- `controle_permute.jsonl` : préfixe de règle remplacé par la règle suivante du cycle des
  8 règles, attendu inchangé ;
- `controle_inversion_casse.jsonl` : préfixes `Mets en majuscules` et `Mets en minuscules`
  échangés (20 paires), attendu inchangé.

Usage :
    python3 tools/generer_consignes_couverture.py --sortie-dir work/n4-couverture
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
from typing import Callable

RACINE = pathlib.Path(__file__).resolve().parents[1]
DATA_TRAIN_DEFAUT = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL_DEFAUT = RACINE / "data" / "consignes_val.jsonl"

# (regle, libelle, transformation) — ordre canonique.
REGLES: list[tuple[str, str, Callable[[str], str]]] = [
    ("repete", "Répète", lambda m: m),
    ("maj", "Mets en majuscules", lambda m: m.upper()),
    ("min", "Mets en minuscules", lambda m: m.lower()),
    ("deux", "Écris deux fois", lambda m: f"{m} {m}"),
    ("parentheses", "Mets entre parenthèses", lambda m: f"({m})"),
    ("guillemets", "Mets entre guillemets", lambda m: f"« {m} »"),
    ("crochets", "Mets entre crochets", lambda m: f"[{m}]"),
    ("trois_fois", "Écris trois fois", lambda m: " ".join([m] * 3)),
]
REGLES_PAR_NOM = {r[0]: r for r in REGLES}
LIBELLES = {r[0]: r[1] for r in REGLES}
TRANSFOS = {r[0]: r[2] for r in REGLES}
PREFIXE_SANS_REGLE = "Fais ceci"


def mots_uniques(chemin: pathlib.Path) -> list[str]:
    """Mots uniques en minuscules (triés) présents dans un JSONL q/r."""
    mots: set[str] = set()
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        if not ligne.strip():
            continue
        p = json.loads(ligne)
        mot = p["q"].split(" : ", 1)[1]
        mots.add(mot.lower())
    return sorted(mots)


def formes_train(mot: str) -> tuple[str, str]:
    """Les deux formes vues dans le corpus d'analogie : minuscule et MAJUSCULE."""
    return (mot, mot.upper())


def forme_canonique(regle: str, mot: str) -> str:
    """Convention des jeux existants : `min` reçoit la forme MAJUSCULE, le reste minuscule."""
    return mot.upper() if regle == "min" else mot


def generer_train(data_train: pathlib.Path, graine: int = 0) -> list[dict]:
    """8 règles × 49 mots vus × 2 casses = 784 paires, mélangées avec Random(graine)."""
    mots = mots_uniques(data_train)
    exemples: list[dict] = []
    for regle, libelle, transfo in REGLES:
        for mot in mots:
            for forme in formes_train(mot):
                exemples.append({
                    "q": f"{libelle} : {forme}",
                    "r": transfo(forme),
                    "regle": regle,
                })
    random.Random(graine).shuffle(exemples)
    return exemples


def generer_eval(data_train: pathlib.Path, data_val: pathlib.Path,
                 deux_casses: bool = False) -> list[dict]:
    """Évaluation sur les mots tenus (10 mots × 8 règles = 80, ou 160 si deux casses)."""
    mots = mots_uniques(data_val)
    exemples: list[dict] = []
    for regle, libelle, transfo in REGLES:
        for mot in mots:
            formes = (mot, mot.upper()) if deux_casses else (forme_canonique(regle, mot),)
            for forme in formes:
                exemples.append({
                    "q": f"{libelle} : {forme}",
                    "r": transfo(forme),
                    "regle": regle,
                    "mot": mot,
                })
    return exemples


def generer_eval_vus(data_train: pathlib.Path) -> list[dict]:
    """Témoin positif : 8 règles × 49 mots vus en forme canonique = 392 paires."""
    mots = mots_uniques(data_train)
    exemples: list[dict] = []
    for regle, libelle, transfo in REGLES:
        for mot in mots:
            forme = forme_canonique(regle, mot)
            exemples.append({
                "q": f"{libelle} : {forme}",
                "r": transfo(forme),
                "regle": regle,
                "mot": mot,
            })
    return exemples


def _formes_et_libelles(eval_items: list[dict]) -> list[tuple[str, str, str, str]]:
    """Extrait (libelle, forme, attendu, regle) de chaque item d'évaluation."""
    sortie = []
    for e in eval_items:
        libelle, forme = e["q"].split(" : ", 1)
        sortie.append((libelle, forme, e["r"], e["regle"]))
    return sortie


def generer_controle_aleatoire(eval_items: list[dict], graine: int = 0) -> list[dict]:
    """Attendu apparié au hasard (décalage d'un cran après mélange) : aucun attendu conservé."""
    n = len(eval_items)
    cibles = [e["r"] for e in eval_items]
    random.Random(graine).shuffle(cibles)
    decalage = next(
        (d for d in range(1, n)
         if all(cibles[(i + d) % n] != eval_items[i]["r"] for i in range(n))),
        None,
    )
    if decalage is None:
        raise AssertionError("aucun décalage sans attendu conservé")
    sortie: list[dict] = []
    for i, e in enumerate(eval_items):
        sortie.append({
            "q": e["q"],
            "r": cibles[(i + decalage) % n],
            "regle": e["regle"],
            "controle": "aleatoire",
        })
    return sortie


def generer_controle_sans_regle(eval_items: list[dict]) -> list[dict]:
    """Retire le préfixe de règle (remplacé par un préfixe jamais vu), attendu inchangé."""
    sortie: list[dict] = []
    for libelle, forme, attendu, regle in _formes_et_libelles(eval_items):
        if libelle == PREFIXE_SANS_REGLE:
            raise AssertionError("préfixe de contrôle déjà présent")
        sortie.append({
            "q": f"{PREFIXE_SANS_REGLE} : {forme}",
            "r": attendu,
            "regle": "sans_regle",
            "regle_origine": regle,
            "controle": "sans_regle",
        })
    return sortie


def _libelle_permute(libelle: str, decalage: int = 1) -> str:
    libelles = [r[1] for r in REGLES]
    if libelle not in libelles:
        raise KeyError(libelle)
    return libelles[(libelles.index(libelle) + decalage) % len(libelles)]


def generer_controle_permute(eval_items: list[dict], decalage: int = 1) -> list[dict]:
    """Remplace le préfixe par la règle suivante du cycle (attendu d'origine inchangé)."""
    sortie: list[dict] = []
    for libelle, forme, attendu, regle in _formes_et_libelles(eval_items):
        permute = _libelle_permute(libelle, decalage)
        sortie.append({
            "q": f"{permute} : {forme}",
            "r": attendu,
            "regle": regle,
            "regle_prefixe": permute,
            "controle": "permute",
        })
    return sortie


def generer_controle_inversion_casse(eval_items: list[dict]) -> list[dict]:
    """Échange les préfixes `Mets en majuscules` et `Mets en minuscules`, attendu inchangé."""
    echange = {"Mets en majuscules": "Mets en minuscules",
               "Mets en minuscules": "Mets en majuscules"}
    sortie: list[dict] = []
    for libelle, forme, attendu, regle in _formes_et_libelles(eval_items):
        if libelle not in echange:
            continue
        sortie.append({
            "q": f"{echange[libelle]} : {forme}",
            "r": attendu,
            "regle": regle,
            "regle_prefixe": echange[libelle],
            "controle": "inversion_casse",
        })
    return sortie


def verifier_fuite(exemples_train: list[dict], mots_tenus: list[str]) -> dict:
    """Compte les occurrences (sous-chaîne insensible à la casse) des mots tenus dans le train."""
    par_mot = {m: 0 for m in mots_tenus}
    for e in exemples_train:
        texte = (e["q"] + " " + e["r"]).casefold()
        for mot in mots_tenus:
            if mot.casefold() in texte:
                par_mot[mot] += 1
    return {
        "mots_tenus": list(mots_tenus),
        "occurrences_train": sum(par_mot.values()),
        "occurrences_par_mot": {k: v for k, v in par_mot.items() if v},
        "fuite": sum(par_mot.values()) != 0,
    }


def ecrire_jsonl(exemples: list[dict], sortie: pathlib.Path) -> None:
    sortie.parent.mkdir(parents=True, exist_ok=True)
    contenu = "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in exemples)
    sortie.write_text(contenu, encoding="utf-8")


def sha256(chemin: pathlib.Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def generer_tout(sortie_dir: pathlib.Path, data_train: pathlib.Path = DATA_TRAIN_DEFAUT,
                 data_val: pathlib.Path = DATA_VAL_DEFAUT, graine: int = 0) -> dict:
    sortie_dir.mkdir(parents=True, exist_ok=True)
    mots_vus = mots_uniques(data_train)
    mots_tenus = mots_uniques(data_val)
    communs = sorted(set(mots_vus) & set(mots_tenus))
    if communs:
        raise AssertionError(f"mots présents dans train et val : {communs}")

    train = generer_train(data_train, graine)
    fuite_avant = verifier_fuite(train, mots_tenus)
    if fuite_avant["fuite"]:
        raise AssertionError(f"fuite de mots tenus dans le train : {fuite_avant}")

    eval_tenus = generer_eval(data_train, data_val, deux_casses=False)
    eval_tenus_2c = generer_eval(data_train, data_val, deux_casses=True)
    eval_vus = generer_eval_vus(data_train)
    controle_aleatoire = generer_controle_aleatoire(eval_tenus, graine)
    controle_sans_regle = generer_controle_sans_regle(eval_tenus)
    controle_permute = generer_controle_permute(eval_tenus, 1)
    controle_inversion = generer_controle_inversion_casse(eval_tenus)

    fichiers: dict[str, list[dict]] = {
        "corpus_train_couverture.jsonl": train,
        "eval_tenus_canonique.jsonl": eval_tenus,
        "eval_tenus_deux_casses.jsonl": eval_tenus_2c,
        "eval_vus_canonique.jsonl": eval_vus,
        "controle_aleatoire.jsonl": controle_aleatoire,
        "controle_sans_regle.jsonl": controle_sans_regle,
        "controle_permute.jsonl": controle_permute,
        "controle_inversion_casse.jsonl": controle_inversion,
    }
    for regle in LIBELLES:
        fichiers[f"eval_tenus_{regle}.jsonl"] = [
            e for e in eval_tenus if e["regle"] == regle
        ]
    for nom, exemples in fichiers.items():
        ecrire_jsonl(exemples, sortie_dir / nom)

    manifeste = {
        "graine": graine,
        "data_train": str(data_train),
        "data_val": str(data_val),
        "mots_vus": len(mots_vus),
        "mots_tenus": len(mots_tenus),
        "liste_mots_tenus": mots_tenus,
        "regles": [
            {"regle": r, "libelle": LIBELLES[r], "train": sum(1 for e in train if e["regle"] == r)}
            for r in LIBELLES
        ],
        "comptes": {nom: len(ex) for nom, ex in fichiers.items()},
        "fuite_train": {
            "occurrences_mots_tenus": fuite_avant["occurrences_train"],
            "par_mot": fuite_avant["occurrences_par_mot"],
            "fuite": fuite_avant["fuite"],
        },
        "sha256": {nom: sha256(sortie_dir / nom) for nom in fichiers},
    }
    (sortie_dir / "split_couverture.json").write_text(
        json.dumps(manifeste, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    return manifeste


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sortie-dir", default=str(RACINE / "work" / "n4-couverture"),
                    help="dossier de sortie (corpus, jeux, manifeste)")
    ap.add_argument("--data-train", default=str(DATA_TRAIN_DEFAUT))
    ap.add_argument("--data-val", default=str(DATA_VAL_DEFAUT))
    ap.add_argument("--graine", type=int, default=0)
    a = ap.parse_args()
    manifeste = generer_tout(pathlib.Path(a.sortie_dir), pathlib.Path(a.data_train),
                             pathlib.Path(a.data_val), a.graine)
    print(json.dumps(manifeste, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
