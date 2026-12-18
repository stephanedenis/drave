#!/usr/bin/env python3
"""gold_reference.py — T-5 : gold de référence interlingua **non humain** + protocole humain.

Ce module ne fabrique **jamais** de gold humain. Il assemble un gold de **référence**
reproductible et traçable (`humain=false`, `revue_humaine="absente"`) à partir des sources
déterministes existantes :

- C3 `corpus_interlingua` : `corpus_semantique` (documents/formats/classes),
  `exemples_actions_stratifies` (actions stratifiées) et `traces_interaction` (dialogue) ;
- C3d `corpus_reel_interlingua` si les sources locales sont disponibles (documents réels
  avec provenance `{source, ligne, offset, mots}`).

Le module porte aussi le **protocole T15/B13** (double annotation, adjudication, désaccords
conservés, split tenu à l'écart, provenance, embargo/version, critères de remplacement) et
un échantillon minimal prêt à annoter (`echantillon_annotation_humaine(n=30)`).

API : `gold_reference()`, `echantillon_annotation_humaine(n=30)`, `valider_gold(g)`,
`mesurer()`. CLI : `python3 -m tools.interactions.gold_reference --mesure [JSON]`.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import pathlib
import sys
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import corpus_interlingua as CI  # noqa: E402
from tools.interactions import corpus_reel_interlingua as CR  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.sondes import aplatir, features_texte, sonde  # noqa: E402

SCHEMA = "drave.gold.interlingua.reference"
SCHEMA_ECHANTILLON = "drave.gold.interlingua.echantillon_annotation"
VERSION = 1
TACHES = ("classe_document", "action_stratifiee", "dialogue")
SPLITS = ("train", "dev", "test")
REVUE_HUMAINE = "absente"
SEED_DEFAUT = 0
N_SEM_DEFAUT = 60
N_TRACES_DEFAUT = 30
N_REEL_DEFAUT = 90
N_ECHANTILLON_DEFAUT = 30
RAPPORT_DEFAUT = "reports/interlingua-gold-reference.json"

LICENCE = ("usage interne Drave (recherche/reproductibilité) ; gold de référence non humain ; "
           "redistribution externe à établir avant tout partage")
USAGE = ("évaluation reproductible et support du protocole d'annotation ; "
         "NE PAS présenter comme gold humain T15/B13")

# Refus nommés (codes stables).
GOLD_HUMAIN_NON_FOURNI = "GOLD_HUMAIN_NON_FOURNI"
GOLD_INVALIDE = "GOLD_INVALIDE"
GOLD_VIDE = "GOLD_VIDE"
GOLD_SCHEMA_INVALIDE = "GOLD_SCHEMA_INVALIDE"
GOLD_REVUE_HUMAINE_NON_FOURNIE = "GOLD_REVUE_HUMAINE_NON_FOURNIE"
GOLD_PROVENANCE_MANQUANTE = "GOLD_PROVENANCE_MANQUANTE"
GOLD_TACHE_INCONNUE = "GOLD_TACHE_INCONNUE"
GOLD_SPLIT_INVALIDE = "GOLD_SPLIT_INVALIDE"
GOLD_ENTREE_MANQUANTE = "GOLD_ENTREE_MANQUANTE"
GOLD_CIBLE_MANQUANTE = "GOLD_CIBLE_MANQUANTE"
GOLD_FUITE = "GOLD_FUITE"

CHAMPS_ITEM = ("schema", "version", "humain", "source", "provenance", "tache",
               "entree", "cible", "split", "licence", "usage", "revue_humaine")

UNITES_ANNOTATION = {
    "classe_document": "un document rendu dans un format (surface texte)",
    "action_stratifiee": "une surface d'action (commande-console, requete-http, evenement-ui)",
    "dialogue": "une trace d'interaction rejouable (evenements + format)",
}

CONSIGNES = {
    "classe_document": ("Attribuer la classe sémantique du document (libellé parmi les classes "
                        "de la source). Ne pas utiliser la cible de référence avant codage."),
    "action_stratifiee": ("Identifier la capacité, l'action canonique {domaine, verbe, cible} "
                          "et les paramètres depuis la surface."),
    "dialogue": ("Identifier la famille/issue de la trace (statut final, confirmation, refus, "
                 "actes) sans rejouer le code avant décision indépendante."),
}

PROTOCOLE_HUMAIN = {
    "titre": "Protocole T15/B13 — gold de pensée/action humain (à constituer)",
    "version": 1,
    "statut": "protocole seulement : aucune annotation humaine n'est fournie ; le gold livré est non humain",
    "taches": {
        "classe_document": {
            "definition": "classer un document rendu dans un format selon sa classe sémantique",
            "unite": UNITES_ANNOTATION["classe_document"],
        },
        "action_stratifiee": {
            "definition": "extraire capacité, action canonique et paramètres d'une surface d'action",
            "unite": UNITES_ANNOTATION["action_stratifiee"],
        },
        "dialogue": {
            "definition": "déterminer l'issue et les paramètres de pensée d'une trace de dialogue",
            "unite": UNITES_ANNOTATION["dialogue"],
        },
        "t15_b13_pensee": {
            "definition": ("tâches de pensée/action T15/B13 visées par le futur gold humain ; "
                           "toujours absent aujourd'hui — les tâches ci-dessus sont des "
                           "substituts de référence non humains"),
            "unite": "un item de pensée/action (document, action ou trace) accompagné de sa provenance",
        },
    },
    "double_codage": {
        "annotateurs": 2,
        "independance": "codage séparé, sans voir le codage de l'autre ni la cible de référence",
        "couverture": "100 % des items de l'échantillon et du corpus humain",
        "accord_attendu": {"accord_brut_min": 0.85, "kappa_cohen_min": 0.70},
        "metrique": "accord brut + kappa de Cohen par tâche (macro/micro consignés)",
    },
    "adjudication": {
        "principe": "un troisième annotateur (ou consensus documenté) tranche chaque désaccord",
        "delai": "avant gel de version",
        "trace": "décision, règle appliquée et identifiant adjudicateur conservés",
        "non_resolu": "conservé comme désaccord non résolu, jamais supprimé",
    },
    "desaccords_conserves": {
        "regle": "tous les désaccords restent dans le journal d'annotation",
        "champs": ["annotateur_1", "annotateur_2", "adjudication", "desaccord"],
        "rapport": "taux de désaccord et détail par tâche publiés",
    },
    "split_tenu_a_l_ecart": {
        "split": "test",
        "regle": ("le split test est gelé par empreinte, jamais utilisé pour le développement "
                  "du prompt, du modèle ou des règles, et reste hors annotation exploratoire"),
        "echantillon_minimal": "échantillon tiré des splits test puis dev (traçable)",
    },
    "provenance": {
        "champs": ["source", "document_id/trace_id", "ligne/offset si réel", "version",
                   "date", "annotateur pseudonyme", "licence", "empreinte"],
        "pii": "aucune donnée personnelle ; pseudonymisation des annotateurs",
    },
    "embargo_version": {
        "versionnage": "version incrémentale + changelog + empreinte SHA-256",
        "embargo": "échantillon et codages sous embargo jusqu'à publication/validation",
        "conservation": "codages bruts archivés à part, lecture seule",
    },
    "criteres_remplacement": {
        "remplace_le_gold_de_reference_quand": [
            "au moins 200 items double-codés couvrant les 3 tâches et le split test gelé",
            "accord brut >= 0.85 et kappa >= 0.70 par tâche après adjudication",
            "100 % des désaccords adjudiqués ou explicitement marqués non résolus",
            "provenance complète et licence compatible pour chaque item",
            "rapport humain publié et version gelée par empreinte",
        ],
        "jamais_remplace": "le gold de référence non humain reste archivé et étiqueté humain=false",
    },
    "echantillon_minimal": {
        "n": N_ECHANTILLON_DEFAUT,
        "repartition": "10 items par tâche (test en priorité, équilibre des sources)",
        "formats": ["JSON", "JSONL"],
        "fonction": "echantillon_annotation_humaine(n=30)",
    },
}

LIMITES = [
    "gold non humain : aucune validation humaine, aucune annotation humaine (T15/B13 toujours absent)",
    "corpus synthétique C3 + corpus réel C3d borné (lecture locale limitée, 3 classes, 6 formats)",
    "gold dérivé mécaniquement des registres/sondes existants : circularité possible sur actions",
    "pas de tâche de pensée libre T15/B13 : substituts document/action/dialogue seulement",
    "dérive possible si les sources C3/C3d ou les formats changent sans versionner le gold",
    "traces de dialogue issues d'actions canoniques du registre, pas de langage libre",
]

CE_QUI_POURRAIT_ETRE_FAUX = [
    "un accord élevé des sondes sur le gold de référence ne prouve pas une qualité humaine",
    "la sonde Naïve Bayes mesure la séparabilité lexicale, pas la pensée ni la sémantique profonde",
    "les classes réelles sont thématiques et bornées : généralisation hors corpus non établie",
    "les labels permutés cycliquement ne testent qu'un type de désaccord ; un contrôle aléatoire reste à faire",
    "l'échantillon de 30 items n'est pas une garantie statistique pour le futur gold humain",
]


# --------------------------------------------------------------------------- helpers

def _split_fold5(fold: int) -> str:
    """5 folds C3 : fold 0 -> test, fold 1 -> dev, folds 2..4 -> train."""
    if fold == 0:
        return "test"
    if fold == 1:
        return "dev"
    return "train"


def _split_fold3(fold: int) -> str:
    """3 folds C3d : fold 0 -> test, fold 1 -> dev, fold 2 -> train."""
    if fold == 0:
        return "test"
    if fold == 1:
        return "dev"
    return "train"


def _item(*, source: str, provenance: dict, tache: str, entree: Any, cible: Any,
          split: str, id_: str, groupe: str) -> dict:
    return {
        "schema": SCHEMA,
        "version": VERSION,
        "humain": False,
        "source": source,
        "provenance": provenance,
        "tache": tache,
        "entree": entree,
        "cible": cible,
        "split": split,
        "licence": LICENCE,
        "usage": USAGE,
        "revue_humaine": REVUE_HUMAINE,
        "id": id_,
        "groupe": groupe,
    }


def _vider(valeur: Any) -> bool:
    if valeur is None:
        return True
    if isinstance(valeur, (str, list, dict, tuple)) and len(valeur) == 0:
        return True
    return False


# --------------------------------------------------------------------------- construction

def _items_classe_document_synthetique(seed: int = SEED_DEFAUT,
                                       n: int = N_SEM_DEFAUT) -> list[dict]:
    cs = CI.corpus_semantique(n, seed)
    items = []
    for doc in cs["documents"]:
        split = _split_fold5(doc["fold"])
        for fid in cs["formats"]:
            items.append(_item(
                source="corpus_interlingua.corpus_semantique",
                provenance={
                    "module": "tools/interactions/corpus_interlingua.py",
                    "fonction": "corpus_semantique",
                    "seed": seed,
                    "document_id": doc["id"],
                    "fold": doc["fold"],
                    "format": fid,
                    "deterministe": True,
                },
                tache="classe_document",
                entree={"format": fid, "surface": doc["surfaces"][fid]},
                cible={"type": "document", "classe": doc["classe"]},
                split=split,
                id_=f"classe_document-synth-{doc['id']}-{fid}",
                groupe=f"c3:{doc['id']}",
            ))
    return items


def _items_classe_document_reel(seed: int = SEED_DEFAUT,
                                n: int = N_REEL_DEFAUT) -> tuple[list[dict], dict]:
    info = {"disponible": False, "module": "tools/interactions/corpus_reel_interlingua.py",
            "fonction": "corpus_reel", "seed": seed, "n_demande": n}
    if not CR.sources_disponibles():
        info["raison"] = "sources locales absentes"
        return [], info
    try:
        cr = CR.corpus_reel(n, seed)
    except CR.SourcesIndisponibles as exc:  # pragma: no cover - dépend des sources locales
        info["raison"] = str(exc)
        return [], info
    items = []
    for doc in cr["documents"]:
        split = _split_fold3(doc["fold"])
        p = doc["provenance"]
        for fid in cr["formats"]:
            items.append(_item(
                source="corpus_reel_interlingua.corpus_reel",
                provenance={
                    "module": "tools/interactions/corpus_reel_interlingua.py",
                    "fonction": "corpus_reel",
                    "seed": seed,
                    "document_id": doc["id"],
                    "fold": doc["fold"],
                    "format": fid,
                    "source": p["source"],
                    "ligne": p["ligne"],
                    "offset": p["offset"],
                    "mots": p["mots"],
                    "deterministe": True,
                },
                tache="classe_document",
                entree={"format": fid, "surface": doc["surfaces"][fid]},
                cible={"type": "document", "classe": doc["classe"]},
                split=split,
                id_=f"classe_document-reel-{doc['id']}-{fid}",
                groupe=f"c3d:{doc['id']}",
            ))
    info.update({
        "disponible": True,
        "n_documents": cr["n_docs"],
        "classes": list(CR.CLASSES),
        "folds": cr["folds"],
        "sources": {c: [f["source"] for f in v.get("fichiers", [])]
                    for c, v in cr.get("sources", {}).items()},
    })
    return items, info


def _items_action_stratifiee() -> list[dict]:
    eas = CI.exemples_actions_stratifies()
    items = []
    for e in eas["exemples"]:
        items.append(_item(
            source="corpus_interlingua.exemples_actions_stratifies",
            provenance={
                "module": "tools/interactions/corpus_interlingua.py",
                "fonction": "exemples_actions_stratifies",
                "exemple_id": e["id"],
                "index_action": e["index_action"],
                "variante": e["variante"],
                "format": e["format"],
                "deterministe": True,
            },
            tache="action_stratifiee",
            entree={"format": e["format"], "surface": e["surface"]},
            cible={
                "capacite": e["capacite"],
                "action": copy.deepcopy(e["action"]),
                "params": copy.deepcopy(e["params"]),
            },
            split=e["split"],
            id_=f"action_stratifiee-{e['id']}",
            groupe=f"c3-action:{e['index_action']}:{e['variante']}:{e['format']}",
        ))
    return items


def _items_dialogue(n: int = N_TRACES_DEFAUT) -> list[dict]:
    ti = CI.traces_interaction(n)
    compteur: dict[str, int] = {}
    items = []
    for trace in ti["traces"]:
        fam = trace["famille"]
        k = compteur.get(fam, 0)
        compteur[fam] = k + 1
        # Stratifié par famille : 1 test, 1 dev, le reste en train (traces équilibrées).
        split = "test" if k == 0 else ("dev" if k == 1 else "train")
        items.append(_item(
            source="corpus_interlingua.traces_interaction",
            provenance={
                "module": "tools/interactions/corpus_interlingua.py",
                "fonction": "traces_interaction",
                "trace_id": trace["id"],
                "famille": fam,
                "format": trace["format"],
                "n_evenements": len(trace["evenements"]),
                "rejeu_identique": trace["rejeu_identique"],
                "deterministe": True,
            },
            tache="dialogue",
            entree={
                "format": trace["format"],
                "evenements": copy.deepcopy(trace["evenements"]),
            },
            cible={
                "famille": fam,
                "statut_final": trace["statut_final"],
                "ok_final": trace["ok_final"],
                "confirmation_requise": trace["confirmation_requise"],
                "refus_final": trace["refus_final"],
                "actes": list(trace["actes"]),
            },
            split=split,
            id_=f"dialogue-{trace['id']}",
            groupe=f"c3-trace:{trace['id']}",
        ))
    return items


def _tailles(items: list[dict]) -> dict:
    par_tache_split = {
        t: {s: sum(1 for it in items if it["tache"] == t and it["split"] == s)
            for s in SPLITS}
        for t in TACHES
    }
    par_tache = {
        t: {"total": sum(par_tache_split[t].values()),
            "par_split": par_tache_split[t]}
        for t in TACHES
    }
    par_source: dict[str, int] = {}
    for it in items:
        par_source[it["source"]] = par_source.get(it["source"], 0) + 1
    return {
        "items": len(items),
        "par_tache": par_tache,
        "par_tache_split": par_tache_split,
        "par_split": {s: sum(1 for it in items if it["split"] == s) for s in SPLITS},
        "par_source": par_source,
    }


def gold_reference(inclure_reel: bool = True) -> dict:
    """Construit le gold de référence **non humain** (déterministe, traçable)."""
    items = _items_classe_document_synthetique()
    items += _items_action_stratifiee()
    items += _items_dialogue()
    reel_info: dict[str, Any] = {"disponible": False}
    if inclure_reel:
        items_reel, reel_info = _items_classe_document_reel()
        items += items_reel
    ordre_tache = {t: i for i, t in enumerate(TACHES)}
    ordre_split = {s: i for i, s in enumerate(SPLITS)}
    items.sort(key=lambda it: (ordre_tache[it["tache"]], ordre_split[it["split"]],
                               it["source"], it["id"]))
    tailles = _tailles(items)
    return {
        "schema": SCHEMA,
        "version": VERSION,
        "humain": False,
        "source": {
            "modules": ["tools/interactions/corpus_interlingua.py",
                        "tools/interactions/corpus_reel_interlingua.py"],
            "fonctions": ["corpus_semantique", "exemples_actions_stratifies",
                          "traces_interaction", "corpus_reel"],
            "reel_disponible": bool(reel_info.get("disponible")),
        },
        "provenance": {
            "deterministe": True,
            "seeds": {"corpus_semantique": SEED_DEFAUT, "corpus_reel": SEED_DEFAUT},
            "sources": {
                "c3_synthetique": {
                    "module": "tools/interactions/corpus_interlingua.py",
                    "fonction": "corpus_semantique",
                    "n_documents": N_SEM_DEFAUT,
                    "seed": SEED_DEFAUT,
                    "formats": 6,
                },
                "c3_actions": {
                    "module": "tools/interactions/corpus_interlingua.py",
                    "fonction": "exemples_actions_stratifies",
                    "exemples": 84,
                },
                "c3_dialogue": {
                    "module": "tools/interactions/corpus_interlingua.py",
                    "fonction": "traces_interaction",
                    "n_traces": N_TRACES_DEFAUT,
                },
                "c3d_reel": reel_info,
            },
            "etiquetage": "gold de référence non humain dérivé mécaniquement des sources",
        },
        "tache": list(TACHES),
        "taches": list(TACHES),
        "licence": LICENCE,
        "usage": USAGE,
        "revue_humaine": REVUE_HUMAINE,
        "protocole": copy.deepcopy(PROTOCOLE_HUMAIN),
        "limites": list(LIMITES),
        "ce_qui_pourrait_etre_faux": list(CE_QUI_POURRAIT_ETRE_FAUX),
        "tailles": tailles,
        "items": items,
    }


# --------------------------------------------------------------------------- validation

def _fuite_depuis_items(items: list[dict]) -> dict:
    """Calcule les collisions d'identifiants/groupes entre splits (par tâche)."""
    paires = [("train", "test"), ("train", "dev"), ("dev", "test")]
    fuites = {f"{a}_{b}": 0 for a, b in paires}
    vus: dict[tuple[str, str, str], str] = {}
    details: list[dict] = []
    for i, it in enumerate(items):
        tache = str(it.get("tache", "?"))
        id_ = str(it.get("id", f"idx-{i}"))
        groupe = str(it.get("groupe", id_))
        split = str(it.get("split", "?"))
        for genre, val in (("id", id_), ("groupe", groupe)):
            cle = (tache, genre, val)
            if cle in vus and vus[cle] != split:
                a, b = vus[cle], split
                for pa, pb in paires:
                    if {a, b} == {pa, pb}:
                        fuites[f"{pa}_{pb}"] += 1
                details.append({"tache": tache, "genre": genre, "valeur": val,
                                "splits": sorted([a, b])})
            else:
                vus[cle] = split
    total = sum(fuites.values())
    return {"train_test": fuites["train_test"], "train_dev": fuites["train_dev"],
            "dev_test": fuites["dev_test"], "total": total,
            "train_test_zero": fuites["train_test"] == 0,
            "details": details[:20]}


def valider_gold(g: Any) -> dict:
    """Valide un gold de référence non humain ; lève un `Refus` nommé sinon."""
    if not isinstance(g, dict):
        raise Refus(GOLD_INVALIDE, "le gold doit être un objet JSON")
    if "humain" not in g or g.get("humain") is not False:
        raise Refus(GOLD_HUMAIN_NON_FOURNI,
                    "humain=true interdit : aucun gold humain T15/B13 n'est fourni")
    if g.get("schema") != SCHEMA:
        raise Refus(GOLD_SCHEMA_INVALIDE,
                    f"schéma attendu {SCHEMA!r}, reçu {g.get('schema')!r}")
    if g.get("version") != VERSION:
        raise Refus(GOLD_SCHEMA_INVALIDE,
                    f"version attendue {VERSION}, reçue {g.get('version')!r}")
    if g.get("revue_humaine") != REVUE_HUMAINE:
        raise Refus(GOLD_REVUE_HUMAINE_NON_FOURNIE,
                    f"revue_humaine doit rester {REVUE_HUMAINE!r}, reçu {g.get('revue_humaine')!r}")
    if _vider(g.get("source")) or not isinstance(g.get("provenance"), dict) or not g["provenance"]:
        raise Refus(GOLD_PROVENANCE_MANQUANTE, "source/provenance de tête manquante")
    items = g.get("items")
    if not isinstance(items, list) or len(items) == 0:
        raise Refus(GOLD_VIDE, "gold vide ou champ items invalide")
    for i, it in enumerate(items):
        if not isinstance(it, dict):
            raise Refus(GOLD_INVALIDE, f"item {i} n'est pas un objet")
        manquants = [c for c in CHAMPS_ITEM if c not in it]
        if manquants:
            raise Refus(GOLD_INVALIDE, f"item {i} : champs manquants {manquants}")
        if it.get("humain") is not False:
            raise Refus(GOLD_HUMAIN_NON_FOURNI,
                        f"item {i} : humain={it.get('humain')!r} interdit")
        if it.get("revue_humaine") != REVUE_HUMAINE:
            raise Refus(GOLD_REVUE_HUMAINE_NON_FOURNIE,
                        f"item {i} : revue_humaine={it.get('revue_humaine')!r}")
        if not isinstance(it.get("provenance"), dict) or not it["provenance"]:
            raise Refus(GOLD_PROVENANCE_MANQUANTE, f"item {i} : provenance vide ou absente")
        if _vider(it.get("source")):
            raise Refus(GOLD_PROVENANCE_MANQUANTE, f"item {i} : source vide")
        if it.get("tache") not in TACHES:
            raise Refus(GOLD_TACHE_INCONNUE, f"item {i} : tâche inconnue {it.get('tache')!r}")
        if it.get("split") not in SPLITS:
            raise Refus(GOLD_SPLIT_INVALIDE, f"item {i} : split invalide {it.get('split')!r}")
        if _vider(it.get("entree")):
            raise Refus(GOLD_ENTREE_MANQUANTE, f"item {i} : entrée vide")
        if _vider(it.get("cible")):
            raise Refus(GOLD_CIBLE_MANQUANTE, f"item {i} : cible vide")
        if _vider(it.get("licence")) or _vider(it.get("usage")):
            raise Refus(GOLD_INVALIDE, f"item {i} : licence/usage manquants")
    fuite = _fuite_depuis_items(items)
    if fuite["total"] > 0:
        raise Refus(GOLD_FUITE,
                    f"fuite entre splits détectée : {fuite['details'][:3]}")
    return {
        "ok": True,
        "schema": SCHEMA,
        "version": VERSION,
        "humain": False,
        "revue_humaine": REVUE_HUMAINE,
        "n": len(items),
        "tailles": _tailles(items),
        "fuite": fuite,
        "fuite_train_test": fuite["train_test"],
        "fuite_train_test_zero": fuite["train_test"] == 0,
    }


# --------------------------------------------------------------------------- échantillon humain

def echantillon_annotation_humaine(n: int = N_ECHANTILLON_DEFAUT) -> dict:
    """Échantillon minimal prêt à annoter (JSON + JSONL), **sans** annotation humaine."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise Refus(GOLD_INVALIDE, "n doit être un entier >= 1")
    gold = gold_reference()
    items = gold["items"]
    if n > len(items):
        raise Refus(GOLD_INVALIDE, f"n={n} dépasse {len(items)} items")
    base, reste = divmod(n, len(TACHES))
    quotas = {t: base + (1 if i < reste else 0) for i, t in enumerate(TACHES)}
    ordre_split = {"test": 0, "dev": 1, "train": 2}
    selection: list[dict] = []
    for tache in TACHES:
        candidats = [it for it in items if it["tache"] == tache]
        par_source: dict[str, list[dict]] = {}
        for it in candidats:
            par_source.setdefault(it["source"], []).append(it)
        for source in par_source:
            par_source[source].sort(key=lambda x: (ordre_split[x["split"]], x["id"]))
        sources = sorted(par_source)
        pris: list[dict] = []
        while len(pris) < quotas[tache]:
            progres = False
            for source in sources:
                if len(pris) >= quotas[tache]:
                    break
                if par_source[source]:
                    pris.append(par_source[source].pop(0))
                    progres = True
            if not progres:
                break
        selection.extend(pris)
    selection.sort(key=lambda x: (TACHES.index(x["tache"]), ordre_split[x["split"]], x["id"]))
    sample_items = []
    for i, it in enumerate(selection):
        sample_items.append({
            "id": f"ann-{i:03d}",
            "item_gold_id": it["id"],
            "tache": it["tache"],
            "unite_annotation": UNITES_ANNOTATION[it["tache"]],
            "consigne": CONSIGNES[it["tache"]],
            "entree": copy.deepcopy(it["entree"]),
            "cible_reference": copy.deepcopy(it["cible"]),
            "cible_reference_non_humaine": True,
            "split_source": it["split"],
            "source": it["source"],
            "provenance": copy.deepcopy(it["provenance"]),
            "annotation": {"annotateur_1": None, "annotateur_2": None,
                           "adjudication": None, "desaccord": None},
            "humain": False,
            "revue_humaine": REVUE_HUMAINE,
            "licence": LICENCE,
            "usage": USAGE,
        })
    jsonl = "\n".join(json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False)
                      for x in sample_items) + "\n"
    return {
        "schema": SCHEMA_ECHANTILLON,
        "version": VERSION,
        "humain": False,
        "revue_humaine": REVUE_HUMAINE,
        "licence": LICENCE,
        "usage": USAGE,
        "n": len(sample_items),
        "repartition": {t: sum(1 for x in sample_items if x["tache"] == t)
                        for t in TACHES},
        "protocole": copy.deepcopy(PROTOCOLE_HUMAIN),
        "items": sample_items,
        "jsonl": jsonl,
    }


# --------------------------------------------------------------------------- mesure / contrôles

def _refus_code(fn) -> dict:
    try:
        fn()
    except Refus as exc:
        return {"refuse": True, "code": exc.code, "message": exc.message}
    except Exception as exc:  # noqa: BLE001
        return {"refuse": True, "code": type(exc).__name__, "message": str(exc)}
    return {"refuse": False, "code": None, "message": None}


def _probe_tache(items: list[dict], tache: str) -> dict:
    """Sonde Naïve Bayes sur le split train/test de la tâche, par source."""
    def label(it: dict) -> str:
        cible = it["cible"]
        if tache == "classe_document":
            return str(cible["classe"])
        if tache == "action_stratifiee":
            return str(cible["capacite"])
        return str(cible["famille"])

    def features(it: dict) -> dict:
        if tache == "action_stratifiee":
            return features_texte(it["entree"]["surface"])
        return features_texte(aplatir(it["entree"]))

    par_source: dict[str, dict] = {}
    sources = sorted({it["source"] for it in items if it["tache"] == tache})
    poids_total = 0
    ref_moy = perm_max = 0.0
    for source in sources:
        sel = [it for it in items if it["tache"] == tache and it["source"] == source]
        train = [(features(it), label(it)) for it in sel if it["split"] == "train"]
        test = [(features(it), label(it)) for it in sel if it["split"] == "test"]
        if not train or not test:
            continue
        s_ref = sonde(train, test, lambda f: f)
        classes = sorted({y for _, y in train})
        tourne = {classes[i]: classes[(i + 1) % len(classes)]
                  for i in range(len(classes))}
        s_perm = sonde([(f, tourne[y]) for f, y in train], test, lambda f: f)
        chute = round(s_ref["exactitude"] - s_perm["exactitude"], 4)
        par_source[source] = {
            "n_train": len(train), "n_test": len(test),
            "reference": s_ref["exactitude"], "permutees": s_perm["exactitude"],
            "chute": chute, "classes": classes,
        }
        poids_total += len(test)
        ref_moy += s_ref["exactitude"] * len(test)
        perm_max = max(perm_max, s_perm["exactitude"])
    if poids_total:
        ref_moy = round(ref_moy / poids_total, 4)
        perm_moy = round(sum(v["permutees"] * v["n_test"] for v in par_source.values())
                         / poids_total, 4)
    else:
        ref_moy = perm_moy = 0.0
    return {
        "tache": tache,
        "par_source": par_source,
        "reference": ref_moy,
        "permutees": perm_moy,
        "permutees_max": perm_max,
        "chute": round(ref_moy - perm_moy, 4),
    }


def _json_strict_ok(valeur: Any) -> tuple[bool, str | None]:
    def _rejette(const: str):
        raise ValueError(f"constante interdite : {const}")

    def _fini(v: Any, chemin: str = "racine") -> None:
        if isinstance(v, float) and not math.isfinite(v):
            raise ValueError(f"flottant non fini dans {chemin}")
        if isinstance(v, dict):
            for k, x in v.items():
                _fini(x, f"{chemin}.{k}")
        elif isinstance(v, list):
            for i, x in enumerate(v):
                _fini(x, f"{chemin}[{i}]")

    try:
        texte = json.dumps(valeur, ensure_ascii=False, sort_keys=True, allow_nan=False)
        relu = json.loads(texte, parse_constant=_rejette)
        _fini(relu)
        json.dumps(relu, allow_nan=False)
        return True, None
    except Exception as exc:  # noqa: BLE001
        return False, str(exc)


def mesurer() -> dict:
    """Mesure JSON strict : tailles, protocole, contrôles négatifs, limites, échantillon."""
    t0 = time.perf_counter()
    gold = gold_reference()
    val = valider_gold(gold)
    items = gold["items"]

    # 1. humain=true refusé (tête et item).
    g_humain = copy.deepcopy(gold)
    g_humain["humain"] = True
    g_humain_item = copy.deepcopy(gold)
    g_humain_item["items"][0]["humain"] = True
    # 2. gold vide / invalide / schéma invalide.
    g_vide = copy.deepcopy(gold)
    g_vide["items"] = []
    g_invalide = copy.deepcopy(gold)
    g_invalide["schema"] = "schema-inexistant"
    # 3. provenance manquante.
    g_sans_prov = copy.deepcopy(gold)
    g_sans_prov["items"][0]["provenance"] = {}
    # 4. fuite train/test fabriquée.
    g_fuite = copy.deepcopy(gold)
    train = next(it for it in g_fuite["items"] if it["split"] == "train")
    test = next(it for it in g_fuite["items"]
                if it["split"] == "test" and it["tache"] == train["tache"])
    test["id"] = train["id"]
    test["groupe"] = train["groupe"]
    # 5. revue humaine affirmée.
    g_revue = copy.deepcopy(gold)
    g_revue["revue_humaine"] = "faite"

    codes = {
        "humain_true": _refus_code(lambda: valider_gold(g_humain)),
        "humain_item_true": _refus_code(lambda: valider_gold(g_humain_item)),
        "gold_vide": _refus_code(lambda: valider_gold(g_vide)),
        "gold_invalide": _refus_code(lambda: valider_gold(g_invalide)),
        "provenance_manquante": _refus_code(lambda: valider_gold(g_sans_prov)),
        "fuite_train_test": _refus_code(lambda: valider_gold(g_fuite)),
        "revue_humaine_affirmee": _refus_code(lambda: valider_gold(g_revue)),
    }

    # 6. labels permutés : chute mesurée par tâche/source.
    probes = {t: _probe_tache(items, t) for t in TACHES}

    # 7. déterminisme deux appels.
    gold2 = gold_reference()
    det = gold == gold2
    empreinte = hashlib.sha256(
        json.dumps(gold, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                   allow_nan=False).encode("utf-8")).hexdigest()
    empreinte2 = hashlib.sha256(
        json.dumps(gold2, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                   allow_nan=False).encode("utf-8")).hexdigest()

    # 8. échantillon + JSONL strict.
    sample = echantillon_annotation_humaine(N_ECHANTILLON_DEFAUT)
    jsonl_ok = True
    try:
        lignes = [l for l in sample["jsonl"].splitlines() if l.strip()]
        if len(lignes) != sample["n"]:
            jsonl_ok = False
        for ligne in lignes:
            obj = json.loads(ligne, parse_constant=lambda c: (_ for _ in ()).throw(
                ValueError(f"constante interdite : {c}")))
            if obj.get("humain") is not False or obj.get("revue_humaine") != REVUE_HUMAINE:
                jsonl_ok = False
    except Exception:  # noqa: BLE001
        jsonl_ok = False

    # 9. fuite du gold réellement construit.
    fuite = val["fuite"]
    revue_ok = (gold["revue_humaine"] == REVUE_HUMAINE
                and all(it["revue_humaine"] == REVUE_HUMAINE for it in items)
                and all(it["humain"] is False for it in items))

    controles = {
        "humain_true_refuse": codes["humain_true"]["refuse"] is True
        and codes["humain_true"]["code"] == GOLD_HUMAIN_NON_FOURNI,
        "humain_item_true_refuse": codes["humain_item_true"]["refuse"] is True
        and codes["humain_item_true"]["code"] == GOLD_HUMAIN_NON_FOURNI,
        "fuite_train_test_zero": fuite["train_test"] == 0 and fuite["total"] == 0,
        "gold_vide_refuse": codes["gold_vide"]["refuse"] is True
        and codes["gold_vide"]["code"] == GOLD_VIDE,
        "gold_invalide_refuse": codes["gold_invalide"]["refuse"] is True
        and codes["gold_invalide"]["code"] == GOLD_SCHEMA_INVALIDE,
        "provenance_manquante_refusee": codes["provenance_manquante"]["refuse"] is True
        and codes["provenance_manquante"]["code"] == GOLD_PROVENANCE_MANQUANTE,
        "fuite_refusee": codes["fuite_train_test"]["refuse"] is True
        and codes["fuite_train_test"]["code"] == GOLD_FUITE,
        "revue_humaine_affirmee_refusee": codes["revue_humaine_affirmee"]["refuse"] is True
        and codes["revue_humaine_affirmee"]["code"] == GOLD_REVUE_HUMAINE_NON_FOURNIE,
        "labels_permutes_chutent": all(
            p["chute"] >= 0.20 and p["permutees_max"] <= 0.60 for p in probes.values()),
        "determinisme_deux_appels": bool(det and empreinte == empreinte2),
        "json_strict": _json_strict_ok(gold)[0] and _json_strict_ok(sample)[0]
        and _json_strict_ok(codes)[0] and _json_strict_ok(probes)[0],
        "echantillon_valide": sample["n"] == N_ECHANTILLON_DEFAUT and jsonl_ok
        and sample["humain"] is False,
        "revue_humaine_absente": revue_ok,
        "gold_valide": val["ok"] is True,
    }

    resultat = {
        "schema": SCHEMA,
        "version": VERSION,
        "humain": False,
        "revue_humaine": REVUE_HUMAINE,
        "licence": LICENCE,
        "usage": USAGE,
        "source": gold["source"],
        "provenance": gold["provenance"],
        "chiffres": {
            "items": len(items),
            "par_tache": gold["tailles"]["par_tache"],
            "par_split": gold["tailles"]["par_split"],
            "par_source": gold["tailles"]["par_source"],
            "echantillon": sample["n"],
            "echantillon_repartition": sample["repartition"],
        },
        "tailles": gold["tailles"],
        "protocole": gold["protocole"],
        "controles": controles,
        "controles_tous_verts": all(controles.values()),
        "codes_refus": codes,
        "fuite": fuite,
        "labels_permutes": probes,
        "determinisme": {"deux_appels_identiques": bool(det),
                         "empreinte": empreinte, "empreinte_2": empreinte2},
        "echantillon": {
            "schema": sample["schema"], "n": sample["n"],
            "repartition": sample["repartition"],
            "humain": False, "revue_humaine": REVUE_HUMAINE,
            "items": sample["items"],
            "jsonl": sample["jsonl"],
        },
        "limites": list(LIMITES),
        "ce_qui_pourrait_etre_faux": list(CE_QUI_POURRAIT_ETRE_FAUX),
        "temps_s": round(time.perf_counter() - t0, 3),
        "gold_sha256": empreinte,
    }
    return resultat


# --------------------------------------------------------------------------- CLI

def _json_strict(valeur: Any) -> str:
    return json.dumps(valeur, ensure_ascii=False, indent=1, allow_nan=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T-5 — gold de référence interlingua non humain")
    ap.add_argument("--mesure", nargs="?", const=RAPPORT_DEFAUT, default=None,
                    help="mesure et écrit le JSON strict (défaut : " + RAPPORT_DEFAUT + ")")
    ap.add_argument("--echantillon", metavar="JSON", default=None,
                    help="écrit l'échantillon d'annotation humaine (JSON) au chemin donné")
    ap.add_argument("--n", type=int, default=N_ECHANTILLON_DEFAUT,
                    help="taille de l'échantillon (défaut 30)")
    a = ap.parse_args(argv)
    if a.mesure is None and a.echantillon is None:
        ap.print_help()
        return 0
    if a.echantillon is not None:
        sample = echantillon_annotation_humaine(a.n)
        p = pathlib.Path(a.echantillon)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(_json_strict(sample), encoding="utf-8")
        print(f"échantillon {sample['n']} items écrit : {p}")
    if a.mesure is not None:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(_json_strict(m), encoding="utf-8")
        print(json.dumps({
            "ok": bool(m["controles_tous_verts"]),
            "rapport": str(p),
            "items": m["chiffres"]["items"],
            "par_tache": m["chiffres"]["par_tache"],
            "controles": m["controles"],
            "temps_s": m["temps_s"],
        }, ensure_ascii=False, indent=1))
        return 0 if m["controles_tous_verts"] else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
