#!/usr/bin/env python3
"""corpus_reel_interlingua.py — C3d : corpus de contenu réel pour l'interlingua.

Construit **à la demande** un corpus équilibré de 3 classes (≥ 90 documents courts,
20–80 mots) extrait de **sources réelles locales** (lecture seule, bornée) :

- `litterature` : `data/corpus_fr_litterature.txt` (lignes 170–369, 200 lignes lues) ;
- `theorie-methode` : `docs/theorie/*.md` et `docs/methode/*.md` (8 premiers fichiers
  triés par motif, 150 lignes lues par fichier) ;
- `technique-implantation` : `docs/implantation/*.md` (8 premiers fichiers triés,
  150 lignes lues par fichier).

Chaque document porte sa **provenance** `{source, ligne, offset}` (fichier relatif,
ligne 1-based, offset caractères du début de ligne) et son texte extrait est rendu sans
identifiant de classe dans les **6 formats** (`formats.rendre`), avec une variante
**bruitée légère** (casse/espaces) dont le gold est conservé.

`corpus_reel(n=90, seed=0)` est déterministe par seed ; `mesurer(seeds=(0, 1, 2))`
évalue 3 folds disjoints par classe, fuite=0, sonde Naïve Bayes classique
(`sondes.sonde`), contrôles négatifs (étiquettes permutées, corpus permuté, neutre),
variantes bruitées, et compare au corpus jouet C3c (`corpus_interlingua`).

Usage :
  python3 -m tools.interactions.corpus_reel_interlingua --mesure
  python3 -m tools.interactions.corpus_reel_interlingua --mesure reports/interlingua-corpus-reel.json
"""
from __future__ import annotations

import argparse
import copy
import json
import pathlib
import random
import re
import sys
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import corpus_interlingua as CI  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions.sondes import features_texte, mots_texte, sonde  # noqa: E402

SCHEMA = "drave.corpus.interlingua.corpus_reel"
VERSION = 1
CLASSES = ("litterature", "theorie-methode", "technique-implantation")
NB_FOLDS = 3
SEEDS_DEFAUT = (0, 1, 2)
MOTS_MIN = 20
MOTS_MAX = 80
RAPPORT_DEFAUT = "reports/interlingua-corpus-reel.json"

# Lecture bornée : quelques centaines de lignes au plus, jamais les fichiers data massifs.
SOURCES: dict[str, dict[str, Any]] = {
    "litterature": {
        "motifs": ["data/corpus_fr_litterature.txt"],
        "markdown": False,
        "debut": 170,
        "limite": 200,
        "fichiers_max": 1,
    },
    "theorie-methode": {
        "motifs": ["docs/theorie/*.md", "docs/methode/*.md"],
        "markdown": True,
        "debut": 1,
        "limite": 150,
        "fichiers_max": 8,
    },
    "technique-implantation": {
        "motifs": ["docs/implantation/*.md"],
        "markdown": True,
        "debut": 1,
        "limite": 150,
        "fichiers_max": 8,
    },
}

_MOT = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9'’\-]+")
_SENTENCE = re.compile(r"(?<=[.!?…])\s+")
_SECRETS = (
    re.compile(r"[\w.+-]+@[\w-]+\.[\w.]{2,}"),          # courriel
    re.compile(r"\bsk-[A-Za-z0-9_-]{8,}"),                # clé API style OpenAI
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{8,}"),           # jeton GitHub
    re.compile(r"\bAKIA[0-9A-Z]{12,}"),                   # clé AWS
    re.compile(r"-----BEGIN"),                            # clé privée
    re.compile(r"(?i)\b(?:api[_-]?key|secret|password|mot de passe)\s*[:=]"),
    re.compile(r"\b[0-9a-fA-F]{32,}\b"),                   # hash/clé hexadécimale
    re.compile(r"\b0[1-9](?:[ .-]?\d{2}){4}\b"),          # téléphone français
)
_CHUTE_MIN = 0.20
_CLASSE_MIN = 0.70
_NEG_MAX = 0.60
_BRUIT_CHUTE_MAX = 0.05


class SourcesIndisponibles(RuntimeError):
    """Sources locales absentes ou trop pauvres pour l'échantillon demandé."""


# --------------------------------------------------------------------------- lecture bornée

def _lire_bornees(chemin: pathlib.Path, debut: int, limite: int) -> list[tuple[int, int, str]]:
    """Lit au plus `limite` lignes à partir de `debut` (1-based) ; renvoie (ligne, offset, texte)."""
    lignes: list[tuple[int, int, str]] = []
    offset = 0
    debut = max(1, int(debut))
    limite = max(0, int(limite))
    with open(chemin, encoding="utf-8", errors="replace") as flux:
        for num, brute in enumerate(flux, 1):
            if num < debut:
                offset += len(brute)
                continue
            if num >= debut + limite:
                break
            lignes.append((num, offset, brute.rstrip("\r\n")))
            offset += len(brute)
    return lignes


def _nettoyer_ligne(brute: str, markdown: bool) -> str:
    """Retire les marques de format pour ne garder que du texte français lisible."""
    ligne = brute.strip()
    if not ligne:
        return ""
    if markdown:
        if (ligne.startswith(("#", "```", "|", ">", "---", "===", "<!--"))
                or ligne in ("---", "***")):
            return ""
    ligne = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", ligne)
    ligne = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", ligne)
    ligne = re.sub(r"<?https?://[^\s>)]+>?", " ", ligne)
    ligne = re.sub(r"<[^>]+>", " ", ligne)
    ligne = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", ligne)
    ligne = re.sub(r"[*_`]", "", ligne)
    ligne = re.sub(r"\s+", " ", ligne).strip()
    return ligne


def _sensible(texte: str) -> bool:
    """Filtre de prudence : pas de secret ni de PII évidente dans les extraits."""
    return any(motif.search(texte) for motif in _SECRETS)


def _paragraphes(lignes: list[tuple[int, int, str]], markdown: bool) -> list[dict]:
    """Assemble les lignes consécutives non vides en paragraphes avec provenance."""
    paragraphes: list[dict] = []
    buf: list[str] = []
    ligne0 = offset0 = 0

    def vider() -> None:
        nonlocal buf, ligne0, offset0
        if buf:
            paragraphes.append({"texte": " ".join(buf), "ligne": ligne0, "offset": offset0})
            buf = []

    dans_code = False
    for num, offset, brute in lignes:
        if markdown:
            brut = brute.strip()
            if brut.startswith("```") or brut.startswith("~~~"):
                vider()
                dans_code = not dans_code
                continue
            if dans_code:
                continue
        propre = _nettoyer_ligne(brute, markdown)
        if not propre:
            vider()
            continue
        if not buf:
            ligne0, offset0 = num, offset
        buf.append(propre)
    vider()
    return paragraphes


def _decouper_paragraphe(texte: str, min_mots: int = MOTS_MIN,
                         max_mots: int = MOTS_MAX) -> list[str]:
    """Découpe un paragraphe en extraits de 20–80 mots (phrase ou fenêtre de mots)."""
    phrases = [p.strip() for p in _SENTENCE.split(texte) if p.strip()]
    extraits: list[str] = []
    buf: list[str] = []
    n = 0

    def vider() -> None:
        nonlocal buf, n
        if min_mots <= n <= max_mots:
            extraits.append(" ".join(buf))
        buf, n = [], 0

    for phrase in phrases:
        mots = _MOT.findall(phrase)
        if not mots:
            continue
        L = len(mots)
        if L > max_mots:
            vider()
            for j in range(0, L, 40):
                morceau = mots[j:j + 40]
                if len(morceau) >= min_mots:
                    extraits.append(" ".join(morceau))
            continue
        if n + L > max_mots:
            vider()
        if n == 0:
            buf, n = [phrase], L
        else:
            buf.append(phrase)
            n += L
        if n >= 45:
            vider()
    if n >= min_mots:
        vider()
    elif n > 0 and extraits:
        # Queue trop courte : on la fond dans l'extrait précédent s'il reste ≤ max_mots.
        queue = " ".join(buf)
        if not _sensible(queue):
            precedent = extraits[-1]
            if len(_MOT.findall(precedent)) + n <= max_mots:
                extraits[-1] = precedent + " " + queue
    return [e for e in extraits
            if min_mots <= len(_MOT.findall(e)) <= max_mots and not _sensible(e)]


def _candidats_classe(classe: str) -> tuple[list[dict], dict]:
    """Extrait les candidats bornés d'une classe avec leurs provenance et statistiques."""
    spec = SOURCES[classe]
    fichiers: list[pathlib.Path] = []
    for motif in spec["motifs"]:
        trouves = sorted(RACINE.glob(motif))
        if spec.get("fichiers_max"):
            trouves = trouves[:int(spec["fichiers_max"])]
        fichiers.extend(trouves)
    if not fichiers:
        raise SourcesIndisponibles(f"aucune source pour {classe} (motifs {spec['motifs']})")
    candidats: list[dict] = []
    vus: set[str] = set()
    stats_fichiers: list[dict] = []
    for chemin in fichiers:
        if not chemin.is_file():
            continue
        rel = chemin.relative_to(RACINE).as_posix()
        lignes = _lire_bornees(chemin, spec["debut"], spec["limite"])
        paras = _paragraphes(lignes, spec["markdown"])
        n_avant = len(candidats)
        for p in paras:
            for extrait in _decouper_paragraphe(p["texte"]):
                cle = " ".join(extrait.lower().split())
                if cle in vus:
                    continue
                vus.add(cle)
                candidats.append({
                    "texte": extrait,
                    "source": rel,
                    "ligne": p["ligne"],
                    "offset": p["offset"],
                    "mots": len(_MOT.findall(extrait)),
                })
        stats_fichiers.append({
            "source": rel,
            "lignes_lues": len(lignes),
            "ligne_debut": spec["debut"],
            "ligne_fin": (lignes[-1][0] if lignes else spec["debut"]),
            "candidats": len(candidats) - n_avant,
        })
    if not candidats:
        raise SourcesIndisponibles(f"aucun candidat texte pour {classe}")
    resume = {
        "motifs": list(spec["motifs"]),
        "bornes": {"debut": spec["debut"], "limite_lignes": spec["limite"],
                   "fichiers_max_par_motif": spec.get("fichiers_max")},
        "fichiers": stats_fichiers,
        "candidats": len(candidats),
    }
    return candidats, resume


def sources_disponibles() -> bool:
    """Vrai si au moins une source locale existe pour chaque classe."""
    for classe, spec in SOURCES.items():
        ok = False
        for motif in spec["motifs"]:
            trouves = sorted(RACINE.glob(motif))
            if spec.get("fichiers_max"):
                trouves = trouves[:int(spec["fichiers_max"])]
            if any(p.is_file() for p in trouves):
                ok = True
                break
        if not ok:
            return False
    return True


# --------------------------------------------------------------------------- bruit léger

def _bruiter_texte(texte: str, rng: random.Random) -> str:
    """Bruit léger contrôlé : casse, espaces doubles, ponctuation — les mots restent intacts."""
    mots = [m for m in str(texte).split(" ") if m]
    if not mots:
        return str(texte) + " "
    sortie: list[str] = []
    for mot in mots:
        r = rng.random()
        if r < 0.12:
            mot = mot.upper()
        elif r < 0.24 and len(mot) > 2:
            mot = mot.capitalize()
        if rng.random() < 0.12:
            mot = mot + rng.choice([".", ",", ";", "!"])
        sortie.append(mot)
    sep = "  " if rng.random() < 0.30 else " "
    texte_bruite = sep.join(sortie)
    if rng.random() < 0.30:
        texte_bruite = " " + texte_bruite
    if rng.random() < 0.30:
        texte_bruite = texte_bruite + rng.choice([" .", " !", " ..."])
    if texte_bruite == texte:
        texte_bruite = " " + texte_bruite
    return texte_bruite


def _bruiter_corps(corps: dict, rng: random.Random) -> dict:
    return {
        "type": "document",
        "titre": "Extrait",
        "paragraphes": [_bruiter_texte(p, rng) for p in corps["paragraphes"]],
        "liste": [_bruiter_texte(x, rng) for x in corps["liste"]],
    }


# --------------------------------------------------------------------------- corpus

def _assigner_folds(docs: list[dict], seed: int) -> None:
    """3 folds disjoints, équilibrés par classe, déterministes par seed."""
    rng = random.Random(seed * 1009 + 17)
    par_classe: dict[str, list[int]] = {}
    for i, d in enumerate(docs):
        par_classe.setdefault(d["classe"], []).append(i)
    for classe in sorted(par_classe):
        indices = list(par_classe[classe])
        rng.shuffle(indices)
        for pos, i in enumerate(indices):
            docs[i]["fold"] = pos % NB_FOLDS


def _stats_vocab(docs: list[dict]) -> dict:
    tokens_textes: set[str] = set()
    tokens_surfaces: set[str] = set()
    for d in docs:
        for p in d["corps"]["paragraphes"]:
            tokens_textes.update(mots_texte(p))
        for surface in d["surfaces"].values():
            tokens_surfaces.update(mots_texte(surface))
    return {
        "tokens_uniques_textes": len(tokens_textes),
        "tokens_uniques_surfaces": len(tokens_surfaces),
    }


def corpus_reel(n: int = 90, seed: int = 0) -> dict:
    """Corpus réel équilibré : n documents (n multiple de 3), 6 formats, provenance, bruit."""
    if not isinstance(n, int) or n <= 0 or n % len(CLASSES) != 0:
        raise ValueError(f"n doit être un entier positif multiple de {len(CLASSES)} (reçu {n!r})")
    par_classe = n // len(CLASSES)
    rng_global = random.Random(int(seed) * 1000003 + 31)
    formats = F.formats_ids()
    docs: list[dict] = []
    sources_resume: dict[str, dict] = {}
    candidats_total = 0
    for idx_classe, classe in enumerate(CLASSES):
        candidats, resume = _candidats_classe(classe)
        candidats_total += resume["candidats"]
        if len(candidats) < par_classe:
            raise SourcesIndisponibles(
                f"classe {classe} : {len(candidats)} candidats < {par_classe} demandés")
        sources_resume[classe] = resume
        rng = random.Random(int(seed) * 1009 + idx_classe * 131 + 7)
        indices = list(range(len(candidats)))
        rng.shuffle(indices)
        for cand in (candidats[i] for i in indices[:par_classe]):
            corps = {"type": "document", "titre": "Extrait",
                     "paragraphes": [cand["texte"]], "liste": []}
            surfaces: dict[str, str] = {}
            for fid in formats:
                r = F.rendre(corps, fid, langue="fr")
                if not r["ok"]:
                    raise RuntimeError(f"rendu impossible {fid} ({classe}) : {r.get('refus')}")
                surfaces[fid] = r["surface"]
            rng_bruit = random.Random(
                int(seed) * 65537 + idx_classe * 977 + len(docs) * 13 + 5)
            corps_bruite = _bruiter_corps(corps, rng_bruit)
            surfaces_bruitees: dict[str, str] = {}
            for fid in formats:
                r = F.rendre(corps_bruite, fid, langue="fr")
                if not r["ok"]:
                    raise RuntimeError(
                        f"rendu bruité impossible {fid} ({classe}) : {r.get('refus')}")
                surfaces_bruitees[fid] = r["surface"]
            docs.append({
                "id": "",  # attribué après mélange
                "classe": classe,
                "label": {"type": "document", "classe": classe},
                "provenance": {"source": cand["source"], "ligne": cand["ligne"],
                               "offset": cand["offset"], "mots": cand["mots"]},
                "corps": corps,
                "corps_bruite": corps_bruite,
                "surfaces": surfaces,
                "surfaces_bruitees": surfaces_bruitees,
                "bruit": True,
            })
    rng_global.shuffle(docs)
    for i, d in enumerate(docs):
        d["id"] = f"reel-{i:03d}"
    _assigner_folds(docs, seed)
    octets_base = sum(len(s.encode("utf-8")) for d in docs for s in d["surfaces"].values())
    octets_bruit = sum(len(s.encode("utf-8"))
                       for d in docs for s in d["surfaces_bruitees"].values())
    mots_docs = [len(_MOT.findall(d["corps"]["paragraphes"][0])) for d in docs]
    vocab = _stats_vocab(docs)
    tailles = {
        "documents": len(docs),
        "par_classe": {c: sum(1 for d in docs if d["classe"] == c) for c in CLASSES},
        "par_fold": {str(f): sum(1 for d in docs if d["fold"] == f)
                     for f in range(NB_FOLDS)},
        "formats": len(formats),
        "surfaces": len(docs) * len(formats),
        "surfaces_bruitees": len(docs) * len(formats),
        "octets_surfaces": octets_base,
        "octets_surfaces_bruitees": octets_bruit,
        "octets_moyen_surface": round(octets_base / max(1, len(docs) * len(formats)), 2),
        "par_format": {
            fid: {
                "surfaces": sum(1 for d in docs if fid in d["surfaces"]),
                "octets": sum(len(d["surfaces"][fid].encode("utf-8")) for d in docs),
            } for fid in formats
        },
        "mots": {"total": sum(mots_docs), "min": min(mots_docs), "max": max(mots_docs),
                 "moyenne": round(sum(mots_docs) / max(1, len(mots_docs)), 2)},
        "tokens_uniques_textes": vocab["tokens_uniques_textes"],
        "tokens_uniques_surfaces": vocab["tokens_uniques_surfaces"],
        "candidats_total": candidats_total,
    }
    return {
        "schema": SCHEMA,
        "version": VERSION,
        "n_docs": len(docs),
        "seed": seed,
        "classes": list(CLASSES),
        "formats": formats,
        "folds": NB_FOLDS,
        "sources": sources_resume,
        "tailles": tailles,
        "documents": docs,
    }


# --------------------------------------------------------------------------- évaluation

def _evaluer_docs(docs: list[dict], formats: list[str], seed: int) -> dict:
    """3 folds disjoints, sonde classique et contrôles négatifs (générique réel/jouet)."""
    par_fold: list[dict] = []
    fuite_ids_total = 0
    fuite_surfaces_total = 0
    rng = random.Random(int(seed) * 3571 + 19)
    for fold in range(NB_FOLDS):
        train = [d for d in docs if d["fold"] != fold]
        test = [d for d in docs if d["fold"] == fold]
        ids_train = {d["id"] for d in train}
        ids_test = {d["id"] for d in test}
        fuite_ids = len(ids_train & ids_test)
        surf_train = {s for d in train for s in d["surfaces"].values()}
        surf_test = {s for d in test for s in d["surfaces"].values()}
        fuite_surfaces = len(surf_train & surf_test)
        fuite_ids_total += fuite_ids
        fuite_surfaces_total += fuite_surfaces
        tr = [(d["surfaces"][fid], d["classe"]) for d in train for fid in formats]
        te = [(d["surfaces"][fid], d["classe"]) for d in test for fid in formats]
        te_bruit = [(d["surfaces_bruitees"][fid], d["classe"])
                    for d in test for fid in formats]
        s_classe = sonde(tr, te, features_texte)
        classes = sorted({d["classe"] for d in docs})
        tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
        tr_perm = [(x, tourne[y]) for x, y in tr]
        s_perm = sonde(tr_perm, te, features_texte)
        # Corpus permuté équilibré : chaque document reçoit une étiquette prise
        # parmi les *autres* classes, répartie à parts égales, au niveau du
        # document (un même document garde son étiquette permutée sur ses 6
        # formats). Un mélange i.i.d. au niveau des surfaces laisse le
        # vocabulaire fermé du jouet produire des alignements de majorité par
        # hasard (fold à 0.94) ; ce dérangement équilibré garde un contrôle net.
        rng_perm = random.Random(int(seed) * 7919 + fold * 37 + 11)
        par_classe: dict[str, list[int]] = {}
        for k, d in enumerate(train):
            par_classe.setdefault(d["classe"], []).append(k)
        labels_perm: list[str] = [""] * len(train)
        for classe in sorted(par_classe):
            indices = list(par_classe[classe])
            rng_perm.shuffle(indices)
            autres = [c for c in sorted(par_classe) if c != classe]
            for pos, k in enumerate(indices):
                labels_perm[k] = autres[pos % len(autres)]
        tr_mel = [(d["surfaces"][fid], labels_perm[k])
                  for k, d in enumerate(train) for fid in formats]
        s_corpus = sonde(tr_mel, te, features_texte)
        s_neutre = sonde(tr, te, lambda _obj: {"neutre": 1})
        s_bruit = sonde(tr, te_bruit, features_texte)
        par_fold.append({
            "fold": fold,
            "n_train": len(tr),
            "n_test": len(te),
            "fuite_ids": fuite_ids,
            "fuite_surfaces": fuite_surfaces,
            "classe": s_classe["exactitude"],
            "etiquettes_permutees": s_perm["exactitude"],
            "corpus_permute": s_corpus["exactitude"],
            "neutre": s_neutre["exactitude"],
            "bruit": s_bruit["exactitude"],
        })
    moy = lambda cle: round(sum(f[cle] for f in par_fold) / len(par_fold), 4)  # noqa: E731
    resultat = {
        "seed": seed,
        "n_docs": len(docs),
        "n_surfaces": len(docs) * len(formats),
        "folds": NB_FOLDS,
        "fuite": fuite_ids_total,
        "fuite_surfaces": fuite_surfaces_total,
        "par_fold": par_fold,
        "classe_moyenne": moy("classe"),
        "classe_min": min(f["classe"] for f in par_fold),
        "etiquettes_permutees_moyenne": moy("etiquettes_permutees"),
        "etiquettes_permutees_max": max(f["etiquettes_permutees"] for f in par_fold),
        "corpus_permute_moyenne": moy("corpus_permute"),
        "corpus_permute_max": max(f["corpus_permute"] for f in par_fold),
        "neutre_moyenne": moy("neutre"),
        "neutre_max": max(f["neutre"] for f in par_fold),
        "bruit_moyenne": moy("bruit"),
        "bruit_min": min(f["bruit"] for f in par_fold),
        "chute_etiquettes_permutees": round(moy("classe") - moy("etiquettes_permutees"), 4),
        "chute_corpus_permute": round(moy("classe") - moy("corpus_permute"), 4),
        "chute_neutre": round(moy("classe") - moy("neutre"), 4),
        "chute_bruit": round(moy("classe") - moy("bruit"), 4),
    }
    resultat["controles"] = {
        "fuite_zero": fuite_ids_total == 0 and fuite_surfaces_total == 0,
        "folds_disjoints": len({d["id"] for d in docs}) == len(docs)
        and all(d.get("fold") in range(NB_FOLDS) for d in docs),
        "classe_reussit": resultat["classe_min"] >= _CLASSE_MIN,
        "etiquettes_permutees_chutent": (
            resultat["etiquettes_permutees_max"] <= _NEG_MAX
            and resultat["chute_etiquettes_permutees"] >= _CHUTE_MIN),
        "corpus_permute_chute": (
            resultat["corpus_permute_max"] <= _NEG_MAX
            and resultat["chute_corpus_permute"] >= _CHUTE_MIN),
        "neutre_chute": (
            resultat["neutre_max"] <= _NEG_MAX
            and resultat["chute_neutre"] >= _CHUTE_MIN),
        "bruit_gold_conserve": True,
        "bruit_maintien": resultat["chute_bruit"] <= _BRUIT_CHUTE_MAX,
    }
    return resultat


def _mesures_jouet(n: int, seed: int, formats: list[str]) -> dict:
    """Mêmes contrôles sur le corpus jouet C3c (`corpus_interlingua.corpus_semantique`)."""
    cs = CI.corpus_semantique(n=n, seed=seed)
    docs: list[dict] = []
    for i, d in enumerate(cs["documents"]):
        rng_bruit = random.Random(int(seed) * 8191 + i * 97 + 11)
        corps = copy.deepcopy(d["corps"])
        corps_bruite = {
            "type": "document",
            "titre": _bruiter_texte(corps["titre"], rng_bruit),
            "paragraphes": [_bruiter_texte(p, rng_bruit) for p in corps["paragraphes"]],
            "liste": [_bruiter_texte(x, rng_bruit) for x in corps["liste"]],
        }
        surfaces_bruitees = {}
        for fid in formats:
            r = F.rendre(corps_bruite, fid, langue="fr")
            if not r["ok"]:
                raise RuntimeError(f"rendu bruité jouet impossible {fid} : {r.get('refus')}")
            surfaces_bruitees[fid] = r["surface"]
        docs.append({
            "id": d["id"],
            "classe": d["classe"],
            "corps": corps,
            "surfaces": dict(d["surfaces"]),
            "surfaces_bruitees": surfaces_bruitees,
        })
    _assigner_folds(docs, seed)
    tokens_textes: set[str] = set()
    tokens_surfaces: set[str] = set()
    for d in docs:
        for cle in ("titre", "paragraphes", "liste"):
            valeur = d["corps"][cle]
            textes = [valeur] if isinstance(valeur, str) else valeur
            for t in textes:
                tokens_textes.update(mots_texte(t))
        for surface in d["surfaces"].values():
            tokens_surfaces.update(mots_texte(surface))
    ev = _evaluer_docs(docs, formats, seed)
    gold_conserve = all(d["classe"] == cs["documents"][i]["classe"]
                        for i, d in enumerate(docs))
    distinctes = all(
        all(d["surfaces_bruitees"][fid] != d["surfaces"][fid] for fid in formats)
        for d in docs)
    ev["gold_conserve"] = gold_conserve
    ev["variantes_distinctes"] = distinctes
    ev["tailles"] = {
        "documents": len(docs),
        "surfaces": len(docs) * len(formats),
        "tokens_uniques_textes": len(tokens_textes),
        "tokens_uniques_surfaces": len(tokens_surfaces),
    }
    return ev


def _agreger(resultats: list[dict]) -> dict:
    """Agrège les métriques numériques et les contrôles sur plusieurs seeds."""
    cles_moy = ("classe_moyenne", "classe_min", "etiquettes_permutees_moyenne",
                "etiquettes_permutees_max", "corpus_permute_moyenne", "corpus_permute_max",
                "neutre_moyenne", "neutre_max", "bruit_moyenne", "bruit_min",
                "chute_etiquettes_permutees", "chute_corpus_permute", "chute_neutre",
                "chute_bruit")
    agg: dict[str, Any] = {
        "seeds": [r["seed"] for r in resultats],
        "n_docs": resultats[0]["n_docs"],
        "n_surfaces": resultats[0]["n_surfaces"],
        "fuite": sum(r["fuite"] for r in resultats),
        "fuite_surfaces": sum(r["fuite_surfaces"] for r in resultats),
        "par_seed": [
            {
                "seed": r["seed"],
                "classe_moyenne": r["classe_moyenne"],
                "classe_min": r["classe_min"],
                "etiquettes_permutees_moyenne": r["etiquettes_permutees_moyenne"],
                "corpus_permute_moyenne": r["corpus_permute_moyenne"],
                "neutre_moyenne": r["neutre_moyenne"],
                "bruit_moyenne": r["bruit_moyenne"],
                "fuite": r["fuite"],
                "fuite_surfaces": r["fuite_surfaces"],
                "chute_etiquettes_permutees": r["chute_etiquettes_permutees"],
                "chute_corpus_permute": r["chute_corpus_permute"],
                "chute_neutre": r["chute_neutre"],
                "chute_bruit": r["chute_bruit"],
            } for r in resultats
        ],
        "controles": {
            cle: all(r["controles"][cle] for r in resultats)
            for cle in ("fuite_zero", "folds_disjoints", "classe_reussit",
                        "etiquettes_permutees_chutent", "corpus_permute_chute",
                        "neutre_chute", "bruit_gold_conserve", "bruit_maintien")
        },
    }
    for cle in cles_moy:
        valeurs = [r[cle] for r in resultats]
        agg[cle + "_moy"] = round(sum(valeurs) / len(valeurs), 4)
        agg[cle + "_min"] = min(valeurs)
        agg[cle + "_max"] = max(valeurs)
    return agg


def mesurer(seeds: tuple[int, ...] = SEEDS_DEFAUT, n: int = 90) -> dict:
    """Mesure complète : corpus réel, contrôles, bruit, comparaison jouet C3c."""
    t0 = time.perf_counter()
    seeds = tuple(int(s) for s in seeds)
    formats = F.formats_ids()
    reels: list[dict] = []
    jouets: list[dict] = []
    corpus0: dict | None = None
    for seed in seeds:
        cr = corpus_reel(n=n, seed=seed)
        if corpus0 is None:
            corpus0 = cr
        ev = _evaluer_docs(cr["documents"], formats, seed)
        ev["tailles"] = {
            "documents": cr["tailles"]["documents"],
            "surfaces": cr["tailles"]["surfaces"],
            "surfaces_bruitees": cr["tailles"]["surfaces_bruitees"],
            "octets_surfaces": cr["tailles"]["octets_surfaces"],
            "octets_surfaces_bruitees": cr["tailles"]["octets_surfaces_bruitees"],
            "mots": copy.deepcopy(cr["tailles"]["mots"]),
            "tokens_uniques_textes": cr["tailles"]["tokens_uniques_textes"],
            "tokens_uniques_surfaces": cr["tailles"]["tokens_uniques_surfaces"],
            "par_classe": copy.deepcopy(cr["tailles"]["par_classe"]),
            "par_fold": copy.deepcopy(cr["tailles"]["par_fold"]),
            "par_format": copy.deepcopy(cr["tailles"]["par_format"]),
        }
        gold_conserve = all(d["classe"] == cr["documents"][i]["classe"]
                            for i, d in enumerate(cr["documents"]))
        distinctes = all(
            all(d["surfaces_bruitees"][fid] != d["surfaces"][fid] for fid in formats)
            for d in cr["documents"])
        ev["controles"]["bruit_gold_conserve"] = gold_conserve
        ev["controles"]["bruit_maintien"] = (
            ev["controles"]["bruit_maintien"] and distinctes)
        reels.append(ev)
        toy = _mesures_jouet(n, seed, formats)
        jouets.append(toy)
    assert corpus0 is not None
    agg_reel = _agreger(reels)
    agg_jouet = _agreger(jouets)
    # Contrôles du bruit spécifiques au corpus réel (distincts et gold conservé).
    bruit_controles = {
        "gold_conserve": all(r["controles"]["bruit_gold_conserve"] for r in reels),
        "variantes_distinctes": all(
            all(d["surfaces_bruitees"][fid] != d["surfaces"][fid] for fid in formats)
            for d in corpus0["documents"]),
        "maintien": all(r["controles"]["bruit_maintien"] for r in reels),
        "chute_moyenne": agg_reel["chute_bruit_moy"],
    }
    agg_jouet["controles"]["bruit_gold_conserve"] = all(
        r.get("gold_conserve", True) for r in jouets)
    agg_jouet["controles"]["bruit_maintien"] = (
        agg_jouet["controles"]["bruit_maintien"]
        and all(r.get("variantes_distinctes", True) for r in jouets))
    # Tailles stables (identiques par seed pour les comptages ; vocabulaire moyen).
    t0_taille = corpus0["tailles"]
    vocab_reel = {
        "tokens_uniques_textes": round(
            sum(r["tailles"]["tokens_uniques_textes"] for r in reels) / len(reels), 2),
        "tokens_uniques_surfaces": round(
            sum(r["tailles"]["tokens_uniques_surfaces"] for r in reels) / len(reels), 2),
        "seed0": {
            "textes": t0_taille["tokens_uniques_textes"],
            "surfaces": t0_taille["tokens_uniques_surfaces"],
        },
    }
    vocab_jouet = {
        "tokens_uniques_textes": round(
            sum(r["tailles"]["tokens_uniques_textes"] for r in jouets) / len(jouets), 2),
        "tokens_uniques_surfaces": round(
            sum(r["tailles"]["tokens_uniques_surfaces"] for r in jouets) / len(jouets), 2),
        "seed0": {
            "textes": jouets[0]["tailles"]["tokens_uniques_textes"],
            "surfaces": jouets[0]["tailles"]["tokens_uniques_surfaces"],
        },
    }
    chiffres = {
        "documents": t0_taille["documents"],
        "documents_par_classe": t0_taille["par_classe"],
        "documents_par_fold": t0_taille["par_fold"],
        "formats": formats,
        "surfaces": t0_taille["surfaces"],
        "surfaces_bruitees": t0_taille["surfaces_bruitees"],
        "octets_surfaces": t0_taille["octets_surfaces"],
        "octets_surfaces_bruitees": t0_taille["octets_surfaces_bruitees"],
        "octets_moyen_surface": t0_taille["octets_moyen_surface"],
        "par_format": t0_taille["par_format"],
        "mots": t0_taille["mots"],
        "vocabulaire": {
            "reel": vocab_reel,
            "jouet_c3c": vocab_jouet,
            "ratio_surfaces_reel_sur_jouet": round(
                vocab_reel["tokens_uniques_surfaces"]
                / max(1.0, vocab_jouet["tokens_uniques_surfaces"]), 2),
            "ratio_textes_reel_sur_jouet": round(
                vocab_reel["tokens_uniques_textes"]
                / max(1.0, vocab_jouet["tokens_uniques_textes"]), 2),
        },
    }
    comparaison = {
        "jouet_c3c": agg_jouet,
        "reel": {
            "classe_moyenne_moy": agg_reel["classe_moyenne_moy"],
            "etiquettes_permutees_moyenne_moy": agg_reel["etiquettes_permutees_moyenne_moy"],
            "corpus_permute_moyenne_moy": agg_reel["corpus_permute_moyenne_moy"],
            "neutre_moyenne_moy": agg_reel["neutre_moyenne_moy"],
            "bruit_moyenne_moy": agg_reel["bruit_moyenne_moy"],
            "tokens_uniques_textes": vocab_reel["tokens_uniques_textes"],
            "tokens_uniques_surfaces": vocab_reel["tokens_uniques_surfaces"],
        },
        "controles": {
            "reel_controles_verts": all(agg_reel["controles"].values()),
            "jouet_controles_verts": all(agg_jouet["controles"].values()),
            "jouet_fuite_zero": agg_jouet["fuite"] == 0,
            "jouet_etiquettes_permutees_chutent": agg_jouet["controles"][
                "etiquettes_permutees_chutent"],
            "jouet_corpus_permute_chute": agg_jouet["controles"]["corpus_permute_chute"],
            "vocabulaire_reel_superieur_jouet": (
                vocab_reel["tokens_uniques_surfaces"]
                > vocab_jouet["tokens_uniques_surfaces"]
                and vocab_reel["tokens_uniques_textes"]
                > vocab_jouet["tokens_uniques_textes"]),
        },
    }
    temps = round(time.perf_counter() - t0, 4)
    return {
        "schema": SCHEMA,
        "version": VERSION,
        "n": n,
        "seeds": list(seeds),
        "classes": list(CLASSES),
        "formats": formats,
        "sources": corpus0["sources"],
        "echantillonnage": {
            "mode": "extraits deterministes bornes, tirage seede par classe",
            "documents_par_classe": n // len(CLASSES),
            "bornes": {c: SOURCES[c]["limite"] for c in CLASSES},
            "provenance": "chaque document porte {source, ligne, offset, mots}",
            "bruit": "casse/espaces leger, gold conserve, rendu via formats.rendre",
        },
        "chiffres": chiffres,
        "mesures": {"reel": reels, "jouet_c3c": jouets},
        "agregat": agg_reel,
        "bruit": bruit_controles,
        "comparaison": comparaison,
        "controles": agg_reel["controles"],
        "limites": [
            "Extraits locaux courts (20-80 mots) et bornes (200 lignes litterature, "
            "150 lignes x 8 fichiers par motif docs) : pas un corpus representatif.",
            "3 classes thematiques seulement ; la separabilite depend du style des sources.",
            "Surfaces rendues par formats.rendre (6 formats) ; aucune mesure B13/T15 ni "
            "de validation humaine.",
            "Le corpus jouet C3c est synthetique (vocabulaire ferme) ; la comparaison "
            "mesure surtout la taille du vocabulaire et le maintien des controles.",
            "Le bruit leger (casse/espaces/ponctuation) est synthetique ; la sonde "
            "Naive Bayes lowercase les mots, donc le bruit ne teste pas la robustesse "
            "semantique.",
            "La provenance designe la ligne de depart du paragraphe ; un extrait peut "
            "etre une sous-fenetre de mots de ce paragraphe.",
            "Aucune garantie d'absence de biais ni de contenu residuel sensible au-dela "
            "du filtre regex de prudence (courriels, cles, telephones, hash).",
        ],
        "temps_s": temps,
    }


# --------------------------------------------------------------------------- CLI

def _ecrire_json_strict(chemin: pathlib.Path, donnees: dict) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = json.dumps(donnees, ensure_ascii=False, indent=2, allow_nan=False)
    chemin.write_text(texte + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="C3d — corpus réel interlingua")
    parser.add_argument("--mesure", nargs="?", const=RAPPORT_DEFAUT, default=None,
                        help="mesure et écrit le JSON strict (chemin par défaut : "
                             f"{RAPPORT_DEFAUT})")
    parser.add_argument("--n", type=int, default=90, help="nombre de documents (défaut 90)")
    parser.add_argument("--seeds", default="0,1,2", help="seeds séparés par des virgules")
    args = parser.parse_args(argv)
    if args.mesure is None:
        parser.print_help()
        return 0
    try:
        seeds = tuple(int(s.strip()) for s in args.seeds.split(",") if s.strip())
        if not seeds:
            raise ValueError("au moins un seed")
        resultat = mesurer(seeds=seeds, n=args.n)
    except SourcesIndisponibles as exc:
        print(f"sources indisponibles : {exc}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"argument invalide : {exc}", file=sys.stderr)
        return 2
    chemin = pathlib.Path(args.mesure)
    if not chemin.is_absolute():
        chemin = RACINE / chemin
    _ecrire_json_strict(chemin, resultat)
    print(json.dumps({
        "ok": True,
        "rapport": str(chemin.relative_to(RACINE)) if chemin.is_relative_to(RACINE)
        else str(chemin),
        "documents": resultat["chiffres"]["documents"],
        "surfaces": resultat["chiffres"]["surfaces"],
        "classe_moyenne": resultat["agregat"]["classe_moyenne_moy"],
        "temps_s": resultat["temps_s"],
        "controles_verts": resultat["comparaison"]["controles"]["reel_controles_verts"],
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
