#!/usr/bin/env python3
"""traduction_rsn_commun.py — corpus, nettoyage, alignement et mesures pour la priorité T.

Priorité T / R53 (T0) : traduire des paragraphes du corpus Gutenberg multilingue via la RSN.
Ce module porte les briques **reproductibles** du banc T0 :

- inventaire des œuvres / langues / paires et de leurs défauts d'édition ;
- nettoyage Project Gutenberg / Wikisource / Projekt Gutenberg-DE et découpage en paragraphes ;
- détection des chapitres (titres) et alignement de Gale-Church au paragraphe, aidé par la
  similarité de n-grammes de caractères rares (TF-IDF, sans modèle ni réseau) ;
- validation de l'alignement sur des n-grammes **tenus à l'écart** (parité de hash) et sur les
  nombres, avec contrôle par mélange ;
- chrF identique à `tools/llm/mesure.py` (n=1..6, β=2) ;
- hachage et contrôle de fuite train/val/test (exact et quasi-doublon 5-grammes).

Aucun réseau, aucun téléchargement : les fichiers du corpus local sont lus tels quels.
"""
from __future__ import annotations

import hashlib
import html
import math
import random
import re
import unicodedata
import zlib
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import sparse

# ---------------------------------------------------------------------------
# Chemins et configuration des paires
# ---------------------------------------------------------------------------
RACINE = Path(__file__).resolve().parents[1]
CORPUS = RACINE / "data" / "livres_paralleles"
PANINI = RACINE.parent / "Panini" / "data" / "gutenberg_multilingual_verified"

#: Graine unique du banc T0 (splits, contrôles de mélange).
GRAINE = 20261221

#: Pondération de la similarité de contenu dans le DP (coût = prior + longueur - λ·similarité).
LAMBDA_CONTENU = 20.0
#: Un n-gramme est « rare » s'il apparaît dans au plus SEUIL_NGRAMMES paragraphes par langue.
SEUIL_NGRAMMES = 30
NS_NGRAMMES = (3, 4)

# ---------------------------------------------------------------------------
# Définition des paires du banc T0
# ---------------------------------------------------------------------------
PAIRES = [
    {
        "id": "alice-au-pays-des-merveilles_en-fr",
        "oeuvre": "alice-au-pays-des-merveilles",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [],
        "fichiers": {
            "src": CORPUS / "alice-au-pays-des-merveilles" / "en.txt",
            "tgt": CORPUS / "alice-au-pays-des-merveilles" / "fr.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "gutenberg"},
    },
    {
        "id": "bel-ami_en-fr",
        "oeuvre": "bel-ami",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "source EN = Standard Ebooks (Vizetelly 1889), FR = Wikisource ; "
            "en_wikisource_partiel.txt (51 672 mots) écarté comme doublon partiel",
        ],
        "fichiers": {
            "src": CORPUS / "bel-ami" / "en.txt",
            "tgt": CORPUS / "bel-ami" / "fr.txt",
        },
        "modes": {"src": "blank", "tgt": "wiki_fr"},
    },
    {
        "id": "crime-et-chatiment_en-es",
        "oeuvre": "crime-et-chatiment",
        "src": "en",
        "tgt": "es",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "parties 1–5 appariées chapitre à chapitre (31 unités) ; partie 6 (8 chapitres EN contre "
            "7 ES) alignée en bloc ; épilogue apparié en 2 unités ; découpage des chapitres différent",
        ],
        "plan": "crime",
        "fichiers": {
            "src": CORPUS / "crime-et-chatiment" / "en.txt",
            "tgt": CORPUS / "crime-et-chatiment" / "es.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "gutenberg"},
    },
    {
        "id": "germinal_en-fr",
        "oeuvre": "germinal",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "FR Wikisource : coupures de page fusionnées par heuristique, lettrines retirées par "
            "l'extraction Wikisource (mots initiaux manquants dans certaines lignes)",
        ],
        "fichiers": {
            "src": CORPUS / "germinal" / "en.txt",
            "tgt": CORPUS / "germinal" / "fr.txt",
        },
        "modes": {"src": "blank", "tgt": "wiki_fr"},
    },
    {
        "id": "la-mare-au-diable_en-fr",
        "oeuvre": "la-mare-au-diable",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "FR : « Avis au lecteur » (lignes 0–30) exclu ; texte à partir du chapitre I ; "
            "EN = 20 unités (16 chapitres + annexes)",
        ],
        "fichiers": {
            "src": CORPUS / "la-mare-au-diable" / "en.txt",
            "tgt": CORPUS / "la-mare-au-diable" / "fr.txt",
        },
        "modes": {"src": "blank", "tgt": "wiki_fr"},
        "coupes": {"tgt": (31, None)},
    },
    {
        "id": "le-pere-goriot_en-fr",
        "oeuvre": "le-pere-goriot",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "FR : titre/dédicace (lignes 0–5) et index/table finale de l'édition (lignes 2049+) exclus ; "
            "aucun titre de chapitre détecté dans les deux langues → blocs synthétiques de 20 paragraphes",
        ],
        "fichiers": {
            "src": CORPUS / "le-pere-goriot" / "en.txt",
            "tgt": CORPUS / "le-pere-goriot" / "fr.txt",
        },
        "modes": {"src": "blank", "tgt": "wiki_fr"},
        "coupes": {"tgt": (6, 2049)},
    },
    {
        "id": "le-rouge-et-le-noir_en-fr",
        "oeuvre": "le-rouge-et-le-noir",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "FR : pages éditeur (lignes 0–6) exclues ; EN = 75 chapitres, FR sans titres (alignement global)",
        ],
        "fichiers": {
            "src": CORPUS / "le-rouge-et-le-noir" / "en.txt",
            "tgt": CORPUS / "le-rouge-et-le-noir" / "fr.txt",
        },
        "modes": {"src": "blank", "tgt": "wiki_fr"},
        "coupes": {"tgt": (7, None)},
    },
    {
        "id": "madame-bovary_en-fr",
        "oeuvre": "madame-bovary",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "FR : notice biographique (lignes 0–74) et appareil critique/jugement (lignes 3385+) exclus ; "
            "corps du roman lignes 75–3384 (une lettrine « Nous » manquante au premier paragraphe)",
        ],
        "fichiers": {
            "src": CORPUS / "madame-bovary" / "en.txt",
            "tgt": CORPUS / "madame-bovary" / "fr.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "wiki_fr"},
        "coupes": {"tgt": (75, 3385)},
    },
    {
        "id": "monte-cristo_en-fr",
        "oeuvre": "monte-cristo",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "FR = tome I seulement (31 chapitres sur 117) ; EN limité aux chapitres 1–31 pour la paire",
        ],
        "fichiers": {
            "src": CORPUS / "monte-cristo" / "en.txt",
            "tgt": CORPUS / "monte-cristo" / "fr.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "gutenberg"},
        "limite_chapitres": {"src": 31},
    },
    {
        "id": "romeo-et-juliette_en-fr",
        "oeuvre": "romeo-et-juliette",
        "src": "en",
        "tgt": "fr",
        "genre": "theatre",
        "statut": "banc_v1",
        "reserves": [
            "théâtre versifié : l'unité est la réplique/bloc, pas le paragraphe de prose ; "
            "FR : préface et personnages (lignes 0–446) exclus, 71 blocs « [Note …] » exclus ; "
            "24 scènes alignées",
        ],
        "fichiers": {
            "src": CORPUS / "romeo-et-juliette" / "en.txt",
            "tgt": CORPUS / "romeo-et-juliette" / "fr.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "gutenberg"},
        "coupes": {"tgt": (447, None)},
        "exclure_blocs": {"tgt": [r"^\s*\[Note\b"]},
    },
    {
        "id": "tour-du-monde-80-jours_en-fr",
        "oeuvre": "tour-du-monde-80-jours",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [],
        "fichiers": {
            "src": CORPUS / "tour-du-monde-80-jours" / "en.txt",
            "tgt": CORPUS / "tour-du-monde-80-jours" / "fr.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "gutenberg"},
    },
    {
        "id": "trois-mousquetaires_en-fr",
        "oeuvre": "trois-mousquetaires",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "préfaces (EN auteur, FR lignes 0–22) exclues, récit à partir du chapitre I ; "
            "FR Wikisource sans titres (alignement global) et lettrines manquantes",
        ],
        "fichiers": {
            "src": CORPUS / "trois-mousquetaires" / "en.txt",
            "tgt": CORPUS / "trois-mousquetaires" / "fr.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "wiki_fr"},
        "coupes": {"tgt": (23, None)},
    },
    {
        "id": "vingt-mille-lieues_en-fr",
        "oeuvre": "vingt-mille-lieues",
        "src": "en",
        "tgt": "fr",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "édition anglaise abrégée (statut « abrégée » de l'inventaire ; ratio mots FR/EN 1,275) ; "
            "FR : lignes d'artefact 0–2 exclues ; paires 1:1 seulement (les 1:2/2:1 sont écartées)",
        ],
        "fichiers": {
            "src": CORPUS / "vingt-mille-lieues" / "en.txt",
            "tgt": CORPUS / "vingt-mille-lieues" / "fr.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "wiki_fr"},
        "coupes": {"tgt": (3, None)},
    },
    {
        "id": "frankenstein_en-de",
        "oeuvre": "frankenstein",
        "src": "en",
        "tgt": "de",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "source Panini vérifiée : EN Gutenberg #84, DE Projekt Gutenberg-DE (Heinz Widtmann, 1908) ; "
            "28 unités (4 lettres + 24 chapitres) appariées",
        ],
        "fichiers": {
            "src": PANINI / "frankenstein" / "frankenstein_en.txt",
            "tgt": PANINI / "frankenstein" / "frankenstein_de.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "blank"},
    },
    {
        "id": "metamorphosis_en-de",
        "oeuvre": "metamorphosis",
        "src": "en",
        "tgt": "de",
        "genre": "prose",
        "statut": "banc_v1",
        "reserves": [
            "source Panini vérifiée (EN Gutenberg #5200 trad. Wyllie ; DE Projekt Gutenberg-DE 1915) ; "
            "petit N (70 paires 1:1, 3 sections EN) ; front matter DE exclu jusqu'à « Als Gregor Samsa »",
        ],
        "fichiers": {
            "src": PANINI / "metamorphosis" / "metamorphosis_en.txt",
            "tgt": PANINI / "metamorphosis" / "metamorphosis_de.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "blank"},
        "demarrage": {"tgt": "Als Gregor Samsa"},
    },
    {
        "id": "pride_prejudice_en-de",
        "oeuvre": "pride_prejudice",
        "src": "en",
        "tgt": "de",
        "genre": "prose",
        "statut": "exploratoire",
        "reserves": [
            "traduction allemande libre de 1830 (Louise Marezoll, 3 volumes, 61 chapitres, numérotation "
            "recommencée par volume) ; alignement localement instable (échantillon : décalages ±1 "
            "paragraphe ; validation n-grammes tenus 0,124 contre contrôle 0,015) → hors plancher "
            "macro V1, conservé comme piste T2",
        ],
        "fichiers": {
            "src": PANINI / "pride_prejudice" / "pride_prejudice_en.txt",
            "tgt": PANINI / "pride_prejudice" / "pride_prejudice_de.txt",
        },
        "modes": {"src": "gutenberg", "tgt": "blank"},
    },
]

#: Paires documentées mais non utilisables en T0 (bloquées par le corpus).
PAIRES_BLOQUEES = [
    {
        "id": "dracula_en-fr",
        "oeuvre": "dracula",
        "src": "en",
        "tgt": "fr",
        "statut": "bloque",
        "raison": (
            "dracula_fr.txt de Panini vérifié est un autre texte anglais (« Vocations Explained », "
            "87 871 octets) et non la traduction française de Dracula (EN 870 683 octets)"
        ),
        "fichiers": {
            "src": PANINI / "dracula" / "dracula_en.txt",
            "tgt": PANINI / "dracula" / "dracula_fr.txt",
        },
    }
]

# ---------------------------------------------------------------------------
# chrF (copie exacte de tools/llm/mesure.py, n=1..6, β=2)
# ---------------------------------------------------------------------------
def chrf(hyp: str, ref: str, n_max: int = 6, beta: float = 2.0) -> float:
    """chrF : F-beta sur les n-grammes de caractères (n=1..6, β=2), échelle 0–100."""
    hyp = " ".join(hyp.split())
    ref = " ".join(ref.split())
    if not hyp or not ref:
        return 0.0
    prec, rec = [], []
    for n in range(1, n_max + 1):
        H = [hyp[i:i + n] for i in range(max(0, len(hyp) - n + 1))]
        R = [ref[i:i + n] for i in range(max(0, len(ref) - n + 1))]
        ch, cr = Counter(H), Counter(R)
        inter = sum((ch & cr).values())
        if not R:
            continue
        prec.append(inter / max(1, len(H)))
        rec.append(inter / max(1, len(R)))
    p = sum(prec) / len(prec)
    r = sum(rec) / len(rec)
    b2 = beta * beta
    return 100 * (1 + b2) * p * r / max(1e-9, b2 * p + r)


def ic_bootstrap(scores: list[float], n_tirages: int = 2000, graine: int = 0) -> tuple[float, float]:
    """IC 95 % de la moyenne par rééchantillonnage (déterministe)."""
    if len(scores) < 2:
        v = float(scores[0]) if scores else 0.0
        return (v, v)
    rng = np.random.default_rng(graine)
    x = np.asarray(scores, dtype=float)
    m = np.array([rng.choice(x, size=len(x), replace=True).mean() for _ in range(n_tirages)])
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


# ---------------------------------------------------------------------------
# Nettoyage et découpage en paragraphes
# ---------------------------------------------------------------------------
DEBUT_GUTENBERG = re.compile(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG[^\n]*\*\*\*")
FIN_GUTENBERG = re.compile(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG[^\n]*\*\*\*")
TERMINAL = re.compile(r"[.!?…»\"”')\]]\s*$")


def normaliser_bloc(s: str) -> str:
    s = html.unescape(s)
    s = s.replace("\u00ad", "").replace("\ufeff", "")
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"[\s\u00a0\u202f]+", " ", s)
    return s.strip()


def nettoyer_gutenberg(texte: str) -> str:
    t = texte.replace("\r\n", "\n").replace("\r", "\n").replace("\ufeff", "")
    m1 = DEBUT_GUTENBERG.search(t)
    m2 = FIN_GUTENBERG.search(t)
    if m1 and m2 and m2.start() > m1.end():
        t = t[m1.end():m2.start()]
    elif m1:
        t = t[m1.end():]
    return t


def blocs_blank(texte: str) -> list[str]:
    """Paragraphes séparés par des lignes vides ; lignes déroulées."""
    out = []
    for bloc in re.split(r"\n\s*\n", texte):
        lignes = [l.strip() for l in bloc.split("\n") if l.strip()]
        if lignes:
            out.append(normaliser_bloc(" ".join(lignes)))
    return [b for b in out if b]


def paras_wiki_fr(texte: str) -> list[str]:
    """Wikisource FR : lignes = paragraphes ou coupures de page ; on recolle les coupures.

    Une nouvelle ligne ouvre un paragraphe si la précédente se termine par une ponctuation
    terminale ; sinon c'est une continuation de page ou de mise en page, recollée avec espace.
    """
    texte = texte.replace("\r\n", "\n").replace("\r", "\n").replace("\ufeff", "")
    lignes = [normaliser_bloc(l) for l in texte.split("\n")]
    lignes = [l for l in lignes if l]
    paras: list[str] = []
    for ligne in lignes:
        if paras and not TERMINAL.search(paras[-1]):
            paras[-1] = normaliser_bloc(paras[-1] + " " + ligne)
        else:
            paras.append(ligne)
    return paras


def propre(bloc: str) -> bool:
    """Filtre les blocs non textuels et les paragraphes trop courts (<20 caractères)."""
    if len(bloc) < 20:
        return False
    return sum(1 for c in bloc if c.isalpha()) >= 3


def propres(paras: list[str]) -> list[str]:
    return [b for b in paras if propre(b)]


def charger_paras(cfg: dict, cote: str) -> list[str]:
    """Charge et nettoie un fichier d'une paire (src ou tgt)."""
    chemin = Path(cfg["fichiers"][cote])
    mode = cfg["modes"][cote]
    texte = chemin.read_text(encoding="utf-8-sig", errors="replace")
    texte = texte.replace("\r\n", "\n").replace("\r", "\n")
    if mode == "gutenberg":
        texte = nettoyer_gutenberg(texte)
        paras = blocs_blank(texte)
    elif mode == "blank":
        paras = blocs_blank(texte)
    elif mode == "wiki_fr":
        lignes = texte.split("\n")
        coupe = cfg.get("coupes", {}).get(cote)
        if coupe:
            a, b = coupe
            lignes = lignes[a:b]
        paras = paras_wiki_fr("\n".join(lignes))
    else:
        raise ValueError(f"mode inconnu : {mode!r}")
    marqueur = cfg.get("demarrage", {}).get(cote)
    if marqueur:
        for i, bloc in enumerate(paras):
            if marqueur in bloc:
                paras = paras[i:]
                break
    motifs = cfg.get("exclure_blocs", {}).get(cote)
    if motifs:
        regs = [re.compile(m) for m in motifs]
        paras = [b for b in paras if not any(r.search(b) for r in regs)]
    return paras


# ---------------------------------------------------------------------------
# Détection des titres de chapitre
# ---------------------------------------------------------------------------
CHAP_PATS = [
    re.compile(r"^(?:CHAPTER|CHAPITRE)\s+(?:[IVXLCDM]+|\d+(?:st|nd|rd|th|er)?|[A-Za-zÀ-ÿ]+)\b.{0,200}$", re.I),
    re.compile(r"^PART\s+(?:[IVXLCDM]+|\d+|ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN)\b.{0,200}$", re.I),
    re.compile(r"^(?:BOOK|LIVRE|PARTIE)\s+(?:[IVXLCDM]+|\d+|[A-Za-zÀ-ÿ]+)\b.{0,100}$", re.I),
    re.compile(r"^(?:ACTE|ACT)\s+(?:[IVXLCDM]+|\d+|[A-Za-zÀ-ÿ]+)\b.{0,80}$", re.I),
    re.compile(r"^(?:SC[EÈ]NE|SCENE)\s+(?:[IVXLCDM]+|\d+)\b.{0,80}$", re.I),
    re.compile(r"^Letter\s+\d+$"),
    re.compile(r"^\d+\.\s*(?:Brief|Kapitel|Cap\.)$"),
    re.compile(r"^[A-ZÄÖÜ][A-Za-zÄÖÜäöüß.\- ]*\s+(?:Capitel|Kapitel)\.?$"),
]
ROMAN_ONLY = re.compile(r"^[IVXLCDM]+\.?$")
PSEUDO_TITRES = {
    "CONTENTS", "TABLE", "TABLE DES MATIÈRES", "CHORUS", "PROLOGUE", "PERSONNAGES",
    "PREFACE", "AUTHOR’S PREFACE", "AUTHOR'S PREFACE", "EPILOGUE", "EPILOGUE.",
    "INTRODUCTION", "AVANT-PROPOS",
}


def reperer_chapitres(paras: list[str], genre: str = "fr", min_longueur: int = 800):
    """Repère les titres de corps de chapitre (filtre TOC par la longueur du bloc suivant)."""
    n = len(paras)
    cands = []
    for i, bloc in enumerate(paras):
        if len(bloc) > 240 or bloc in PSEUDO_TITRES:
            continue
        if any(p.match(bloc) for p in CHAP_PATS) or (genre in ("fr", "en") and ROMAN_ONLY.match(bloc)):
            cands.append(i)
    if not cands:
        return [], {"candidats": 0, "retenus": 0}
    retenus = []
    for k, i in enumerate(cands):
        fin = cands[k + 1] if k + 1 < len(cands) else n
        longueur = sum(len(paras[j]) for j in range(i, fin))
        if longueur >= min_longueur:
            retenus.append((i, paras[i]))
    return retenus, {"candidats": len(cands), "retenus": len(retenus)}


def _saute_titres_courts(lignes: list[str]) -> list[str]:
    """Saute les sous-titres courts non-dialogue juste après un titre de chapitre."""
    k = 0
    while k < len(lignes):
        b = lignes[k]
        if len(b) < 120 and not b.lstrip()[:1] in "—–«\"'“":
            k += 1
            continue
        break
    return lignes[k:]


def par_chapitres(paras: list[str], heads: list[tuple[int, str]], drop_propres: bool = True, limite: int | None = None):
    """Découpe en unités (numéro, titre, paragraphes) depuis la première tête retenue."""
    unites = []
    idxs = [i for i, _ in heads]
    total = len(heads) if limite is None else min(limite, len(heads))
    for k in range(total):
        i, titre = heads[k]
        if limite is not None and k == limite - 1 and limite < len(heads):
            fin = heads[limite][0]
        else:
            fin = idxs[k + 1] if k + 1 < len(idxs) else len(paras)
        corps = _saute_titres_courts(paras[i + 1:fin])
        if drop_propres:
            corps = propres(corps)
        unites.append((k + 1, titre, corps))
    front = len(propres(paras[:idxs[0]])) if idxs else 0
    return unites, front


# ---------------------------------------------------------------------------
# Préparation des unités d'alignement
# ---------------------------------------------------------------------------
def preparer_unites(cfg: dict):
    """Retourne (ps, pt, hs, ht, us, ut, info) — unités avant plan d'alignement."""
    ps = charger_paras(cfg, "src")
    pt = charger_paras(cfg, "tgt")
    hs, st_s = reperer_chapitres(ps, genre="fr" if cfg["src"] in ("fr", "es") else ("de" if cfg["src"] == "de" else "en"))
    ht, st_t = reperer_chapitres(pt, genre="fr" if cfg["tgt"] in ("fr", "es") else ("de" if cfg["tgt"] == "de" else "en"))
    lim_s = cfg.get("limite_chapitres", {}).get("src")
    lim_t = cfg.get("limite_chapitres", {}).get("tgt")
    us = par_chapitres(ps, hs, limite=lim_s)[0] if hs else [(1, "", propres(ps))]
    ut = par_chapitres(pt, ht, limite=lim_t)[0] if ht else [(1, "", propres(pt))]
    info = {
        "paragraphes_src_bruts": len(ps),
        "paragraphes_tgt_bruts": len(pt),
        "chapitres_src": len(hs),
        "chapitres_tgt": len(ht),
        "toc_src": st_s,
        "toc_tgt": st_t,
    }
    return ps, pt, hs, ht, us, ut, info


def preparer_blocs(cfg: dict):
    """Construit les blocs d'alignement et la correspondance paragraphe → unité.

    Retourne un dict :
      - ``blocs`` : liste de {uid, A, B, uids_A} dans l'ordre de lecture ;
      - ``mode`` : ``par_chapitre``, ``global`` ou ``crime_custom`` ;
      - ``info`` : compteurs et têtes détectées.
    """
    ps, pt, hs, ht, us, ut, info = preparer_unites(cfg)
    plan = cfg.get("plan")

    if plan == "crime":
        if len(us) != 41 or len(ut) != 40:
            raise RuntimeError(f"crime : unités inattendues {len(us)}/{len(ut)}")
        blocs = []
        for k in range(31):
            if us[k][2] or ut[k][2]:
                blocs.append({"uid": f"ch{k + 1}", "A": us[k][2], "B": ut[k][2], "uids_A": None})
        A6 = [b for k in range(31, 39) for b in us[k][2]]
        B6 = [b for k in range(31, 38) for b in ut[k][2]]
        if A6 or B6:
            blocs.append({"uid": "partie6", "A": A6, "B": B6, "uids_A": None})
        for j, ek in enumerate((39, 40)):
            A = us[ek][2]
            B = ut[ek - 1][2]
            if A or B:
                blocs.append({"uid": f"epilogue{j + 1}", "A": A, "B": B, "uids_A": None})
        return {"blocs": blocs, "mode": "crime_custom", "info": info}

    if hs and ht and len(us) == len(ut) and len(us) > 1:
        blocs = []
        for (num, titre, A), (_, _, B) in zip(us, ut):
            if A or B:
                blocs.append({"uid": f"ch{num}", "A": A, "B": B, "uids_A": None})
        return {"blocs": blocs, "mode": "par_chapitre", "info": info}

    # Global : on aplatit les unités côté source (ou cible) pour propager l'unité d'origine.
    A_parts: list[str] = []
    B_parts: list[str] = []
    uids_A: list[str] = []
    if hs:
        for num, _, corps in us:
            for b in corps:
                A_parts.append(b)
                uids_A.append(f"ch{num}")
    else:
        for idx, b in enumerate(us[0][2]):
            A_parts.append(b)
            uids_A.append(f"bloc-{idx // 20:03d}")
    if ht:
        for _, _, corps in ut:
            B_parts.extend(corps)
    else:
        B_parts.extend(ut[0][2])
    bloc = {"uid": "global", "A": A_parts, "B": B_parts, "uids_A": uids_A, "uids_par_paragraphe": True}
    return {"blocs": [bloc], "mode": "global", "info": info}


# ---------------------------------------------------------------------------
# Similarité de contenu : n-grammes de caractères rares (TF-IDF, lettres seules)
# ---------------------------------------------------------------------------
def _normaliser_texte(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s)


def _grams_para(paras: list[str], ns: tuple[int, ...] = NS_NGRAMMES) -> list[Counter]:
    out = []
    for p in paras:
        s = re.sub(r"[^a-z ]+", " ", _normaliser_texte(p))
        s = " " + re.sub(r"\s+", " ", s).strip() + " "
        c: Counter = Counter()
        for n in ns:
            for i in range(len(s) - n + 1):
                g = s[i:i + n]
                if " " in g:
                    continue
                c[g] += 1
        out.append(c)
    return out


class NgramsContenu:
    """N-grammes rares partagés, séparés en features de score et de validation (parité)."""

    def __init__(self, A: list[str], B: list[str], seuil: int = SEUIL_NGRAMMES, ns: tuple[int, ...] = NS_NGRAMMES):
        self.ns = ns
        self.ga = _grams_para(A, ns)
        self.gb = _grams_para(B, ns)
        dfa: Counter = Counter()
        dfb: Counter = Counter()
        for c in self.ga:
            for g in c:
                dfa[g] += 1
        for c in self.gb:
            for g in c:
                dfb[g] += 1
        garder = [g for g in set(dfa) & set(dfb) if dfa[g] <= seuil and dfb[g] <= seuil]
        self.score = set()
        self.valid = set()
        for g in garder:
            if zlib.crc32(("g" + g).encode()) % 2 == 0:
                self.score.add(g)
            else:
                self.valid.add(g)
        N = max(1, len(A) + len(B))
        self.idf = {g: math.log((N + 1) / (dfa[g] + dfb[g] + 1)) + 1 for g in garder}
        self.vocab_score = {g: i for i, g in enumerate(sorted(self.score))}
        self.va = [{g for g in c if g in self.valid} for c in self.ga]
        self.vb = [{g for g in c if g in self.valid} for c in self.gb]
        self.n_score = len(self.score)
        self.n_valid = len(self.valid)

    def build_sparse(self, gs: list[Counter], i0: int, i1: int):
        vocab = self.vocab_score
        rows, cols, vals = [], [], []
        for r in range(i0, i1):
            for g, v in gs[r].items():
                col = vocab.get(g)
                if col is not None:
                    rows.append(r - i0)
                    cols.append(col)
                    vals.append((1 + math.log(v)) * self.idf[g])
        n = i1 - i0
        if not vals or self.n_score == 0:
            return sparse.csr_matrix((n, max(1, self.n_score)), dtype=np.float32)
        M = sparse.csr_matrix((vals, (rows, cols)), shape=(n, self.n_score), dtype=np.float32)
        nrm = np.sqrt(np.asarray(M.multiply(M).sum(axis=1)).ravel()) + 1e-9
        return sparse.diags(1.0 / nrm, dtype=np.float32) @ M

    def matrice_contenu(self, i0: int, i1: int, j0: int, j1: int) -> np.ndarray:
        if i1 <= i0 or j1 <= j0 or self.n_score == 0:
            return np.zeros((max(0, i1 - i0), max(0, j1 - j0)), dtype=np.float32)
        MA = self.build_sparse(self.ga, i0, i1)
        MB = self.build_sparse(self.gb, j0, j1)
        return np.asarray((MA @ MB.T).toarray(), dtype=np.float32)


# ---------------------------------------------------------------------------
# DP de Gale-Church au paragraphe, avec score de contenu
# ---------------------------------------------------------------------------
PRIORITES = {
    (1, 1): 0.89,
    (1, 2): 0.089,
    (2, 1): 0.089,
    (1, 0): 0.0099,
    (0, 1): 0.0099,
    (2, 2): 0.011,
    (1, 3): 0.0025,
    (3, 1): 0.0025,
}
COUT_PRIORI = {p: -2.0 * math.log(v) for p, v in PRIORITES.items()}
CODES = [(1, 0), (1, 1), (1, 2), (1, 3), (2, 1), (3, 1), (2, 2)]  # 0..6 ; 7 = (0, 1)
CODE = {p: i for i, p in enumerate(CODES)}


def _cout_longueur(A, B, r: float):
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    out = np.zeros_like(B)
    mask = (A > 0) & (B > 0)
    if np.any(mask):
        z = B[mask] - r * A[mask]
        out[mask] = 0.5 * z * z / np.maximum(B[mask] + r * r * A[mask], 1e-9)
    return out


def aligner_contenu(A: list[str], B: list[str], S: np.ndarray, lam: float = LAMBDA_CONTENU):
    """Aligne deux listes de paragraphes ; perles (i0, i1, j0, j1), coût, ratio caractères."""
    n, m = len(A), len(B)
    if n == 0 and m == 0:
        return [], 0.0, 1.0
    if n == 0:
        return [(0, 0, j, j + 1) for j in range(m)], m * COUT_PRIORI[(0, 1)], 1.0
    if m == 0:
        return [(i, i + 1, 0, 0) for i in range(n)], n * COUT_PRIORI[(1, 0)], 1.0

    a = np.array([len(x) for x in A], dtype=float)
    b = np.array([len(x) for x in B], dtype=float)
    pa = np.concatenate([[0.0], np.cumsum(a)])
    pb = np.concatenate([[0.0], np.cumsum(b)])
    r = pb[m] / pa[n] if pa[n] > 0 else 1.0
    S = np.asarray(S, dtype=np.float32)

    INF = 1e18
    bp = np.zeros((n + 1, m + 1), dtype=np.uint8)
    dp0 = np.arange(m + 1) * COUT_PRIORI[(0, 1)]
    bp[0, 1:] = 7
    prev1, prev2, prev3 = dp0, None, None
    jj = np.arange(m + 1, dtype=float)

    def fenetre(vec, dj):
        P = np.concatenate([[0.0], np.cumsum(vec, dtype=float)])
        out = np.zeros(m + 1)
        out[dj:] = P[dj:] - P[:m + 1 - dj]
        return out

    def maj(base, choice, cand, code):
        msk = cand < base
        base[msk] = cand[msk]
        choice[msk] = code
        return base, choice

    for i in range(1, n + 1):
        base = np.full(m + 1, INF)
        choice = np.full(m + 1, 255, dtype=np.uint8)
        ai = pa[i] - pa[i - 1]
        s1 = S[i - 1]

        cand = prev1 + COUT_PRIORI[(1, 0)]
        base, choice = maj(base, choice, cand, CODE[(1, 0)])

        Bj = pb[1:] - pb[:-1]
        val = _cout_longueur(np.full(m, ai), Bj, r) + COUT_PRIORI[(1, 1)]
        cand = np.full(m + 1, INF)
        cand[1:] = prev1[:-1] + val - lam * fenetre(s1, 1)[1:]
        base, choice = maj(base, choice, cand, CODE[(1, 1)])

        if m >= 2:
            Bj = pb[2:] - pb[:-2]
            val = _cout_longueur(np.full(m - 1, ai), Bj, r) + COUT_PRIORI[(1, 2)]
            cand = np.full(m + 1, INF)
            cand[2:] = prev1[:-2] + val - lam * fenetre(s1, 2)[2:]
            base, choice = maj(base, choice, cand, CODE[(1, 2)])
        if m >= 3:
            Bj = pb[3:] - pb[:-3]
            val = _cout_longueur(np.full(m - 2, ai), Bj, r) + COUT_PRIORI[(1, 3)]
            cand = np.full(m + 1, INF)
            cand[3:] = prev1[:-3] + val - lam * fenetre(s1, 3)[3:]
            base, choice = maj(base, choice, cand, CODE[(1, 3)])
        if i >= 2:
            Ai = pa[i] - pa[i - 2]
            s12 = S[i - 1] + S[i - 2]
            Bj = pb[1:] - pb[:-1]
            val = _cout_longueur(np.full(m, Ai), Bj, r) + COUT_PRIORI[(2, 1)]
            cand = np.full(m + 1, INF)
            cand[1:] = prev2[:-1] + val - lam * fenetre(s12, 1)[1:]
            base, choice = maj(base, choice, cand, CODE[(2, 1)])
            if m >= 2:
                Bj = pb[2:] - pb[:-2]
                val = _cout_longueur(np.full(m - 1, Ai), Bj, r) + COUT_PRIORI[(2, 2)]
                cand = np.full(m + 1, INF)
                cand[2:] = prev2[:-2] + val - lam * fenetre(s12, 2)[2:]
                base, choice = maj(base, choice, cand, CODE[(2, 2)])
        if i >= 3:
            Ai = pa[i] - pa[i - 3]
            s123 = S[i - 1] + S[i - 2] + S[i - 3]
            Bj = pb[1:] - pb[:-1]
            val = _cout_longueur(np.full(m, Ai), Bj, r) + COUT_PRIORI[(3, 1)]
            cand = np.full(m + 1, INF)
            cand[1:] = prev3[:-1] + val - lam * fenetre(s123, 1)[1:]
            base, choice = maj(base, choice, cand, CODE[(3, 1)])

        c = COUT_PRIORI[(0, 1)]
        v = base - c * jj
        run = np.minimum.accumulate(v)
        dp = c * jj + run
        left = np.full(m + 1, INF)
        left[1:] = dp[:-1] + c
        bp[i] = np.where(base <= left, choice, np.uint8(7))
        prev3, prev2, prev1 = prev2, prev1, dp

    i, j = n, m
    perles = []
    while i > 0 or j > 0:
        code = int(bp[i, j])
        if code == 255:
            raise RuntimeError(f"retour arrière impossible en ({i}, {j})")
        if code == 7:
            di, dj = 0, 1
        else:
            di, dj = CODES[code]
        perles.append((i - di, i, j - dj, j))
        i -= di
        j -= dj
    perles.reverse()
    return perles, float(prev1[m]), r


# ---------------------------------------------------------------------------
# Validation de l'alignement (n-grammes tenus à l'écart + nombres)
# ---------------------------------------------------------------------------
def valider_grams_off(feat: NgramsContenu, perles, a0: int, b0: int):
    va, vb = feat.va, feat.vb
    hits0 = hits1 = occ = 0
    sb, tb = [], []
    for idx, (i0, i1, j0, j1) in enumerate(perles):
        s = set().union(*(va[a0 + k] for k in range(i0, i1))) if i1 > i0 else set()
        t = set().union(*(vb[b0 + k] for k in range(j0, j1))) if j1 > j0 else set()
        occ += len(s)
        hits0 += len(s & t)
        t1 = set(t)
        for k in (idx - 1, idx + 1):
            if 0 <= k < len(perles):
                k0, k1 = perles[k][2], perles[k][3]
                if k1 > k0:
                    t1 |= set().union(*(vb[b0 + q] for q in range(k0, k1)))
        hits1 += len(s & t1)
        sb.append(s)
        tb.append(t)
    rng = np.random.default_rng(0)
    ordre = list(range(len(tb)))
    rng.shuffle(ordre)
    ctrl = sum(len(sb[k] & tb[ordre[k]]) for k in range(len(sb)))
    return occ, hits0, hits1, ctrl


def valider_nombres(A: list[str], B: list[str], perles):
    occ = hits = 0
    for i0, i1, j0, j1 in perles:
        s = set(re.findall(r"\d+", " ".join(A[i0:i1])))
        t = set(re.findall(r"\d+", " ".join(B[j0:j1])))
        occ += len(s)
        hits += len(s & t)
    return occ, hits


# ---------------------------------------------------------------------------
# Alignement complet d'une paire
# ---------------------------------------------------------------------------
def aligner_paire_complete(cfg: dict, lam: float = LAMBDA_CONTENU, seuil: int = SEUIL_NGRAMMES):
    """Aligne tous les blocs d'une paire et retourne exemples 1:1 + statistiques."""
    prep = preparer_blocs(cfg)
    blocs = prep["blocs"]
    mode = prep["mode"]
    info = prep["info"]

    A_all: list[str] = []
    B_all: list[str] = []
    offsets = []
    for bloc in blocs:
        a0 = len(A_all)
        b0 = len(B_all)
        A_all.extend(bloc["A"])
        B_all.extend(bloc["B"])
        offsets.append((bloc, a0, len(A_all), b0, len(B_all)))

    feat = NgramsContenu(A_all, B_all, seuil=seuil)
    exemples = []
    stats = Counter()
    occ = h0 = h1 = ctrl = num_occ = num_h = 0
    for bloc, a0, a1, b0, b1 in offsets:
        A = A_all[a0:a1]
        B = B_all[b0:b1]
        if not A or not B:
            continue
        S = feat.matrice_contenu(a0, a1, b0, b1)
        perles, _, _ = aligner_contenu(A, B, S, lam=lam)
        o, v0, v1, c = valider_grams_off(feat, perles, a0, b0)
        occ += o
        h0 += v0
        h1 += v1
        ctrl += c
        no, nh = valider_nombres(A, B, perles)
        num_occ += no
        num_h += nh
        uids_a = bloc.get("uids_A")
        for i0, i1, j0, j1 in perles:
            sw = i1 - i0
            tw = j1 - j0
            stats["beads"] += 1
            if sw > 0 and tw > 0:
                if sw == 1 and tw == 1:
                    stats["paires_1_1"] += 1
                    uid = uids_a[i0] if (uids_a is not None and i0 < len(uids_a)) else bloc["uid"]
                    exemples.append({
                        "unite": str(uid),
                        "index_src": a0 + i0,
                        "index_tgt": b0 + j0,
                        "source": A[i0],
                        "target": B[j0],
                    })
                else:
                    stats["paires_multi"] += 1
                    stats["paras_src_multi"] += sw
                    stats["paras_tgt_multi"] += tw
            elif sw > 0 and tw == 0:
                stats["src_non_apparies"] += 1
                stats["paras_src_non_apparies"] += sw
            elif sw == 0 and tw > 0:
                stats["tgt_non_apparies"] += 1
                stats["paras_tgt_non_apparies"] += tw

    out_stats = {
        "mode": mode,
        "unites_detectees": len(blocs),
        "paragraphes_src": len(A_all),
        "paragraphes_tgt": len(B_all),
        "paragraphes_src_bruts": info["paragraphes_src_bruts"],
        "paragraphes_tgt_bruts": info["paragraphes_tgt_bruts"],
        "chapitres_src": info["chapitres_src"],
        "chapitres_tgt": info["chapitres_tgt"],
        "beads": int(stats["beads"]),
        "paires_1_1": int(stats["paires_1_1"]),
        "paires_multi": int(stats["paires_multi"]),
        "paras_src_multi": int(stats["paras_src_multi"]),
        "paras_tgt_multi": int(stats["paras_tgt_multi"]),
        "src_non_apparies": int(stats["src_non_apparies"]),
        "paras_src_non_apparies": int(stats["paras_src_non_apparies"]),
        "tgt_non_apparies": int(stats["tgt_non_apparies"]),
        "paras_tgt_non_apparies": int(stats["paras_tgt_non_apparies"]),
        "n_grams_score": feat.n_score,
        "n_grams_valid": feat.n_valid,
        "valid_occ": int(occ),
        "valid_r0": round(h0 / max(1, occ), 4),
        "valid_r1": round(h1 / max(1, occ), 4),
        "valid_ctrl": round(ctrl / max(1, occ), 4),
        "num_occ": int(num_occ),
        "num_r0": round(num_h / max(1, num_occ), 4),
    }
    return {"exemples": exemples, "stats": out_stats}


# ---------------------------------------------------------------------------
# Splits, hachage et contrôle de fuite
# ---------------------------------------------------------------------------
def hacher_texte(texte: str) -> str:
    return hashlib.sha256(" ".join(texte.split()).casefold().encode("utf-8")).hexdigest()


def hacher_fichier(chemin: Path) -> str:
    h = hashlib.sha256()
    with Path(chemin).open("rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def sha256_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def attribuer_splits(exemples: list[dict], pair_id: str, graine: int = GRAINE):
    """Split par unité (chapitre/bloc), 70/10/20, déterministe ; renvoie exemples annotés + infos."""
    unites = sorted({str(e["unite"]) for e in exemples})

    def cle(u):
        m = re.fullmatch(r"ch(\d+)", u)
        if m:
            return (0, int(m.group(1)), u)
        return (1, 0, u)

    unites.sort(key=cle)
    if len(unites) >= 3:
        rng = random.Random(int(hashlib.sha256(f"{graine}:{pair_id}".encode()).hexdigest()[:12], 16))
        rng.shuffle(unites)
        K = len(unites)
        n_test = max(1, int(round(0.2 * K)))
        n_val = max(1, int(round(0.1 * K)))
        if n_val + n_test >= K:
            n_val, n_test = 1, max(1, K - 2)
        n_train = K - n_val - n_test
        assign = {}
        for u in unites[:n_train]:
            assign[u] = "train"
        for u in unites[n_train:n_train + n_val]:
            assign[u] = "val"
        for u in unites[n_train + n_val:]:
            assign[u] = "test"
    else:
        # Repli pour moins de 3 unités : split déterministe par paragraphe (hash).
        assign = {}
        rng = random.Random(int(hashlib.sha256(f"{graine}:{pair_id}:fallback".encode()).hexdigest()[:12], 16))
        for u in unites:
            tirage = rng.random()
            assign[u] = "train" if tirage < 0.7 else ("val" if tirage < 0.8 else "test")
    for e in exemples:
        e["split"] = assign[str(e["unite"])]
    comptes = Counter(e["split"] for e in exemples)
    return exemples, {
        "unites": len(unites),
        "unites_par_split": dict(Counter(assign.values())),
        "train": comptes.get("train", 0),
        "val": comptes.get("val", 0),
        "test": comptes.get("test", 0),
    }


def _shingles(texte: str, k: int = 5):
    t = _normaliser_texte(texte)
    toks = re.findall(r"[a-z0-9]+", t)
    if len(toks) < k + 1:
        return None
    return {zlib.crc32(" ".join(toks[i:i + k]).encode()) for i in range(len(toks) - k + 1)}


def controler_fuite(exemples_par_paire: dict[str, list[dict]], jaccard_seuil: float = 0.8):
    """Retire du train les paragraphes identiques ou quasi identiques à val/test.

    Contrôle exact (hash du texte normalisé) sur source et cible, puis quasi-doublon
    5-grammes (Jaccard ≥ 0,8) par langue et par côté, avec index inversé limité.
    """
    # 1) doublons exacts
    par_hash: dict[str, set[str]] = defaultdict(set)
    for pid, exs in exemples_par_paire.items():
        for e in exs:
            hs = hacher_texte(e["source"])
            ht = hacher_texte(e["target"])
            par_hash[hs].add(e["split"])
            par_hash[ht].add(e["split"])
    retires_exact = 0
    retires_train_idx: dict[str, set[int]] = defaultdict(set)
    for pid, exs in exemples_par_paire.items():
        for idx, e in enumerate(exs):
            if e["split"] != "train":
                continue
            hs = hacher_texte(e["source"])
            ht = hacher_texte(e["target"])
            if ("val" in par_hash[hs] or "test" in par_hash[hs] or
                    "val" in par_hash[ht] or "test" in par_hash[ht]):
                retires_train_idx[pid].add(idx)
                retires_exact += 1

    # 2) quasi-doublons 5-grammes (train vs val/test), par langue et par côté
    # On travaille sur les exemples non encore retirés.
    def langue_du_champ(e, cote):
        return e.get("source_lang" if cote == "source" else "target_lang", cote)

    entrees = []  # (pid, idx, cote, langue, split, shingles)
    for pid, exs in exemples_par_paire.items():
        for idx, e in enumerate(exs):
            if e["split"] == "train" and idx in retires_train_idx.get(pid, set()):
                continue
            for cote in ("source", "target"):
                sh = _shingles(e[cote])
                if sh:
                    entrees.append((pid, idx, cote, langue_du_champ(e, cote), e["split"], sh))
    par_langue = defaultdict(list)
    for k, ent in enumerate(entrees):
        par_langue[ent[3]].append((k, ent))

    quasi_train: dict[str, set[int]] = defaultdict(set)
    paires_quasi = 0
    for langue, liste in par_langue.items():
        train = [(k, ent) for k, ent in liste if ent[4] == "train"]
        tenus = [(k, ent) for k, ent in liste if ent[4] in ("val", "test")]
        if not train or not tenus:
            continue
        index = defaultdict(list)
        for k, ent in train:
            for sh in ent[5]:
                index[sh].append(k)
        # df limité pour rester tractable
        index = {sh: ks for sh, ks in index.items() if 2 <= len(ks) <= 40}
        train_by_k = {k: ent for k, ent in train}
        for k, ent in tenus:
            sh_t = ent[5]
            candidats: Counter = Counter()
            for sh in sh_t:
                for kt in index.get(sh, ()):
                    candidats[kt] += 1
            if not candidats:
                continue
            for kt, inter in candidats.items():
                if inter < 0.5 * min(len(sh_t), len(train_by_k[kt][5])):
                    continue
                u = len(sh_t) + len(train_by_k[kt][5]) - inter
                jac = inter / max(1, u)
                if jac >= jaccard_seuil:
                    pid_t, idx_t = train_by_k[kt][0], train_by_k[kt][1]
                    if idx_t not in quasi_train[pid_t]:
                        quasi_train[pid_t].add(idx_t)
                        paires_quasi += 1

    for pid, idxs in quasi_train.items():
        retires_train_idx[pid].update(idxs)
    retires_quasi = sum(len(v) for v in quasi_train.values())

    # reconstruction sans les exemples de train retirés
    sortie = {}
    for pid, exs in exemples_par_paire.items():
        retires = retires_train_idx.get(pid, set())
        sortie[pid] = [e for i, e in enumerate(exs) if i not in retires]
    # taux de fuite résiduel (hash exact) sur train vs val/test
    restants = 0
    for pid, exs in sortie.items():
        hashes_val_test = set()
        for e in exs:
            if e["split"] in ("val", "test"):
                hashes_val_test.add(hacher_texte(e["source"]))
                hashes_val_test.add(hacher_texte(e["target"]))
        for e in exs:
            if e["split"] == "train":
                if hacher_texte(e["source"]) in hashes_val_test or hacher_texte(e["target"]) in hashes_val_test:
                    restants += 1
    stats = {
        "train_doublons_exacts_retires": retires_exact,
        "train_quasi_doublons_retires": retires_quasi,
        "paires_quasi_detectees": paires_quasi,
        "fuite_exacte_residuelle_train_vs_val_test": restants,
        "seuil_jaccard": jaccard_seuil,
        "shingle_k": 5,
    }
    return sortie, stats


# ---------------------------------------------------------------------------
# Inventaire du corpus
# ---------------------------------------------------------------------------
_NOTES_OEUVRE = {
    "monte-cristo": "FR = tome I (31/117 chapitres) ; EN 117 chapitres",
    "romeo-et-juliette": "FR précédé de 3 871 mots de préface (coupée) ; théâtre versifié",
    "crime-et-chatiment": "ES 40 unités contre EN 41 (partie 6 : 8 chapitres EN contre 7 ES) ; épilogue",
    "madame-bovary": "FR = corps du roman lignes 75–3384 (notice et appareil critique exclus)",
    "bel-ami": "en_wikisource_partiel.txt écarté (doublon partiel 51 672 mots)",
    "vingt-mille-lieues": "édition anglaise abrégée (ratio mots FR/EN 1,275)",
    "le-pere-goriot": "FR index/table final exclu (lignes 2049+)",
    "la-mare-au-diable": "FR « Avis au lecteur » (lignes 0–30) exclu",
    "trois-mousquetaires": "préfaces exclues ; FR Wikisource sans titres de chapitre",
    "le-rouge-et-le-noir": "FR pages éditeur exclues ; 75 chapitres EN contre aucun titre FR",
    "dracula": "FR bloquée : le fichier Panini est un autre texte anglais",
}


def _mots(texte: str) -> int:
    return len(re.findall(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*", texte))


def inventaire_corpus() -> dict:
    """Construit l'inventaire des œuvres, fichiers, langues, paires et défauts."""
    fichiers_vus: dict[str, dict] = {}

    def ajouter_fichier(oeuvre: str, langue: str, chemin: Path, statut: str, note: str = ""):
        chemin = Path(chemin)
        cle = str(chemin)
        if cle in fichiers_vus:
            fichiers_vus[cle]["statuts"].add(statut)
            return
        t = chemin.read_text(encoding="utf-8-sig", errors="replace")
        fichiers_vus[cle] = {
            "oeuvre": oeuvre,
            "langue": langue,
            "chemin": str(chemin.relative_to(RACINE)) if chemin.is_relative_to(RACINE) else str(chemin),
            "sha256": hacher_fichier(chemin),
            "octets": chemin.stat().st_size,
            "lignes": len(t.splitlines()),
            "mots": _mots(t),
            "statuts": {statut},
            "note": note,
        }

    # Les fichiers utilisés par les paires
    for cfg in PAIRES:
        for cote in ("src", "tgt"):
            ajouter_fichier(cfg["oeuvre"], cfg[cote], cfg["fichiers"][cote], cfg["statut"])
    # Paires bloquées
    for cfg in PAIRES_BLOQUEES:
        for cote in ("src", "tgt"):
            note = cfg["raison"] if cote == "tgt" else "source anglaise valide (870 683 octets)"
            ajouter_fichier(cfg["oeuvre"], cfg[cote], cfg["fichiers"][cote], "bloque", note)
    # Fichiers du corpus présents mais non retenus
    partiel = CORPUS / "bel-ami" / "en_wikisource_partiel.txt"
    if partiel.exists():
        ajouter_fichier("bel-ami", "en", partiel, "exclu", "doublon partiel de la traduction anglaise")
    # Doublons Panini des œuvres déjà dans livres_paralleles (alice, tour du monde)
    for dossier_p, oeuvre in (
        ("alice_wonderland", "alice-au-pays-des-merveilles"),
        ("around_world_80_days", "tour-du-monde-80-jours"),
    ):
        base = PANINI / dossier_p
        for f in sorted(base.glob("*.txt")):
            langue = "fr" if f.stem.endswith("_fr") else "en"
            ajouter_fichier(oeuvre, langue, f, "doublon_panini", "copie vérifiée Panini")
    # Autres fichiers Panini documentés mais sans paire utilisable
    for dossier_p, oeuvre in (("dracula", "dracula"),):
        for f in sorted((PANINI / dossier_p).glob("*.txt")):
            if str(f) in fichiers_vus:
                continue
            langue = "fr" if f.stem.endswith("_fr") else "en"
            ajouter_fichier(oeuvre, langue, f, "bloque" if oeuvre == "dracula" else "documente")

    fichiers = sorted(fichiers_vus.values(), key=lambda x: (x["oeuvre"], x["langue"], x["chemin"]))
    for f in fichiers:
        f["statuts"] = sorted(f["statuts"])

    oeuvres = sorted({f["oeuvre"] for f in fichiers})
    langues_par_oeuvre = defaultdict(set)
    for f in fichiers:
        if "bloque" not in f["statuts"] and "exclu" not in f["statuts"]:
            langues_par_oeuvre[f["oeuvre"]].add(f["langue"])
    paires = []
    for cfg in PAIRES:
        paires.append({
            "id": cfg["id"],
            "oeuvre": cfg["oeuvre"],
            "src": cfg["src"],
            "tgt": cfg["tgt"],
            "genre": cfg["genre"],
            "statut": cfg["statut"],
            "reserves": cfg["reserves"],
            "fichiers": {
                "src": str(Path(cfg["fichiers"]["src"]).relative_to(RACINE))
                if Path(cfg["fichiers"]["src"]).is_relative_to(RACINE) else str(cfg["fichiers"]["src"]),
                "tgt": str(Path(cfg["fichiers"]["tgt"]).relative_to(RACINE))
                if Path(cfg["fichiers"]["tgt"]).is_relative_to(RACINE) else str(cfg["fichiers"]["tgt"]),
            },
        })
    for cfg in PAIRES_BLOQUEES:
        paires.append({
            "id": cfg["id"], "oeuvre": cfg["oeuvre"], "src": cfg["src"], "tgt": cfg["tgt"],
            "genre": "prose", "statut": "bloque", "raison": cfg["raison"], "reserves": [],
        })
    langues = sorted({f["langue"] for f in fichiers})
    return {
        "date": "2026-12-21",
        "langues_documentees": langues,
        "oeuvres": oeuvres,
        "notes_oeuvres": {k: v for k, v in sorted(_NOTES_OEUVRE.items()) if k in oeuvres},
        "fichiers": fichiers,
        "paires": paires,
        "paires_bloquees": [c["id"] for c in PAIRES_BLOQUEES],
        "versions_manquantes_ou_partielles": {
            "dracula": "FR bloquée (fichier erroné « Vocations Explained ») ; aucune paire en-fr utilisée",
            "monte-cristo": "FR tome I seulement (31/117 chapitres)",
            "crime-et-chatiment": "ES 40 unités contre EN 41 ; partie 6 : 8 chapitres EN contre 7 ES",
            "romeo-et-juliette": "FR précédé de 3 871 mots de préface (coupée) ; notes FR exclues",
            "madame-bovary": "appareil critique FR hors paire ; notice biographique exclue",
            "vingt-mille-lieues": "traduction anglaise abrégée",
            "bel-ami": "en_wikisource_partiel.txt écarté (doublon partiel)",
            "autres_langues": "pas de paires fr/de/es locales pour la majorité des œuvres ; "
                               "uniquement en-fr (12), en-es (1), en-de (3, Panini vérifié)",
        },
        "decision_langues_initiales": {
            "ordre": ["en->fr", "en->de", "en->es"],
            "raison": "12 paires en-fr locales d'abord ; 3 paires en-de (Panini vérifié) et 1 paire en-es "
                      "(Crime et Châtiment) ensuite ; aucune langue hors corpus n'est revendiquée",
        },
        "defauts_corpus": [
            "FR Wikisource : lignes coupées aux pages, recollées par heuristique (ponctuation terminale) ; "
            "lettrines retirées par l'extraction Wikisource (mots initiaux manquants dans certaines lignes)",
            "titres de chapitres absents des fichiers FR Wikisource (alignement global ou propagation EN)",
            "paires 1:1 seulement dans le banc : les perles 1:2 / 2:1 (découpes d'édition) sont écartées",
            "pride_prejudice_en-de : traduction allemande libre de 1830, alignement instable → exploratoire",
        ],
    }
