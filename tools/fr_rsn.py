#!/usr/bin/env python3
"""fr_rsn.py — le modèle linguistique fr-RSN en logique floue, pour CPU.

POURQUOI. Un modèle de langue n'est pas forcément un n-gramme ni un réseau : ici, le
modèle **analyse des documents complets** du français vers une RSN documentaire, puis
**réalise la RSN en français** (`fr → RSN → fr`). La métrique principale est donc
l'**aller-retour** sur documents entiers, complété par la fidélité de structure,
la fidélité de style et le miroir RSN (ré-analyse de la sortie).

TROIS COUCHES SÉPARÉES.
  1. **structure** (universelle, indépendante de la langue) : lignes, espaces, blocs
     (titre, paragraphe, vers, dialogue, liste, tableau, code, citation), typés par
     des **degrés flous** (fonctions d'appartenance trapézoïdales, conjonction par
     produit, alternative par max, défuzzification par maximum).
  2. **style** (universel pour l'essentiel) : degrés flous de style (vers, dialogue,
     technique, prose dense, exclamatif, interrogatif, narration) calculés à partir
     de la mise en page, de la ponctuation et du rythme ; traits typographiques
     réversibles (apostrophe, guillemets, tiret, unité d'indentation) pour la
     réalisation.
  3. **linguistique française** (pack `fr`) : tokens, POS par l'heuristique du bloc
     langue (`tools/bloc_linguistique.py`), mots de contenu, degrés V14 du lexique
     consolidé (`calibration_v14.py`), couverture, `inconnu`, confiance et statut Ł3
     (τ_haut = 0,01 mesuré). Le corps RSN v0 exact (comptes d'atomes, ordre, niveaux,
     produit de premiers, SHA-256) est encodé et vérifié par `tools/rsn_codec.py` ;
     la RSN v0 n'est pas modifiée : structure, style et unités de réalisation vivent
     dans l'**annotation**, donc hors du hash et du produit.

RÉALISATION `RSN → fr`.
  - `complet` : toutes les couches → texte identique à la source (test de non-perte) ;
  - `sans_style` : traits typographiques et indentation remis aux valeurs neutres ;
  - `sans_structure` : tokens réalisés en une seule ligne, sans mise en page ;
  - `semantique` : **sans formes lexicales** ; chaque (atome, POS) du corps RSN est
    réalisé par la forme la plus fréquente d'une **table de réalisation** apprise sur
    un document d'entraînement hors banc (`germinal/fr.txt`). Ce mode teste ce que le
    squelette sémantique + structure + style permettent de retrouver.

CONTRÔLES NÉGATIFS. Copie source (plafond trivial), sortie vide, blocs mélangés,
ablations style/structure, table sémantique, sonde de style avec étiquettes permutées,
et portabilité des couches universelles sur un document anglais (sans pack français).

CPU seulement : aucune dépendance neuronale, aucun réseau, aucune graine aléatoire
dans le modèle ; le banc est déterministe (les temps mesurés varient seuls).

USAGE.
  python3 tools/fr_rsn.py --analyser TEXTE.txt --sortie DOC.rsn.json
  python3 tools/fr_rsn.py --realiser DOC.rsn.json --mode complet
  python3 tools/fr_rsn.py --realiser DOC.rsn.json --mode semantique --table TABLE.json
  python3 tools/fr_rsn.py --mesurer --json reports/fr-rsn.json --work work/fr-rsn
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import lzma
import math
import pathlib
import random
import re
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import rsn_codec  # noqa: E402
from tools.llm.mesure import chrf  # noqa: E402

VERSION_MODELE = "fr-rsn/1"
ATOMES = [s for s, _ in rsn_codec.ATOMES]
IDX_ATOME = {a: i for i, a in enumerate(ATOMES)}
TAU_VRAI = 0.01                    # seuil Ł3 mesuré (flou-calibration, N6.2c)
GRAND = 1e9                        # borne haute des trapèzes à plateau ouvert
SEUIL_COUVERTURE = 0.90            # garde documentée de calibration_v14

# Documents complets du banc (genres et structures différents) et document
# d'entraînement de la table de réalisation, tenu hors banc.
DOCS_BANC = (
    ("udhr_fr", "data/udhr/_fra.txt", "juridique / prose dense"),
    ("alice_fr", "data/livres_paralleles/alice-au-pays-des-merveilles/fr.txt",
     "roman / vers / dialogue"),
    ("romeo_fr", "data/livres_paralleles/romeo-et-juliette/fr.txt",
     "théâtre / dialogue"),
    ("format_rsn_md", "docs/implantation/format-rsn.md",
     "technique / Markdown structuré"),
)
DOC_ENTRAINEMENT = "data/livres_paralleles/germinal/fr.txt"
DOCS_PORTABILITE = (
    ("alice_en", "data/livres_paralleles/alice-au-pays-des-merveilles/en.txt"),
    ("romeo_en", "data/livres_paralleles/romeo-et-juliette/en.txt"),
)
DOCS_BANC_EN = (
    ("udhr_en", "data/udhr/_eng.txt", "juridique / prose dense"),
    ("alice_en", "data/livres_paralleles/alice-au-pays-des-merveilles/en.txt",
     "roman / vers / dialogue"),
    ("romeo_en", "data/livres_paralleles/romeo-et-juliette/en.txt",
     "théâtre / dialogue"),
)
DOC_ENTRAINEMENT_EN = "data/livres_paralleles/germinal/en.txt"

TYPES_BLOCS = ("code", "tableau", "liste", "titre", "citation", "vers", "dialogue",
               "paragraphe")
DIMENSIONS_STYLE = ("vers", "dialogue", "technique", "prose_dense", "exclamatif",
                    "interrogatif", "narration")
MODES_REALISATION = ("complet", "sans_style", "sans_structure", "semantique",
                     "semantique_nu")
EXTENSIONS_LEX_EN = ("aucune", "morphologie", "morphologie+modele")
EXTENSION_LEX_EN_DEFAUT = "morphologie"
EXTENSIONS_LEX_FR = ("aucune", "morphologie")
EXTENSION_LEX_FR_DEFAUT = "aucune"

# Tokenisation identique à celle de `bloc_linguistique.Heuristique._mots` (regex
# générique Unicode : élisions françaises, mots, nombres, URL, emoji, ponctuation).
MOTIF_JETON = re.compile(
    r"\b[ldmtsnLDMTNS]['’](?=\w)|\w+(?:['’\-]\w+)*|\d+(?:[.,]\d+)*|https?://\S+"
    r"|[\U0001F300-\U0001FAFF]|[^\w\s]"
)
STOPWORDS_FR = set(
    "a au aux avec c ce ces cet cette combien comme comment d dans de des dont du "
    "elle elles en est et il ils j l la le les leur leurs m mais moins n ne on ou où "
    "par pas plus pour pourquoi qu quand que quel quelle quelles quels qui quoi s sa "
    "se ses si son sont sur t tous tout toute toutes un une y à".split()
)


class RefusFrRSN(ValueError):
    """Refus nommé du modèle fr-RSN."""

    def __init__(self, code: str, message: str = ""):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}" if message else code)


# --------------------------------------------------------------------------- flou


def clip01(x: float) -> float:
    return max(0.0, min(1.0, float(x)))


def appartenance(x: float, a: float, b: float, c: float, d: float) -> float:
    """Trapèze flou : 0 avant `a`, monte jusqu'à `b`, plateau 1 sur `[b, c]`,
    redescend jusqu'à `d`, 0 après. `b == a` ou `d == c` sont permis."""
    if x < a or x > d:
        return 0.0
    if x <= b:
        return clip01((x - a) / (b - a)) if b > a else 1.0
    if x <= c:
        return 1.0
    return clip01((d - x) / (d - c)) if d > c else 0.0


def tn_produit(a: float, b: float) -> float:
    """T-norme du produit (conjonction floue)."""
    return clip01(a * b)


def tc_max(a: float, b: float) -> float:
    """T-conorme du maximum (alternative floue)."""
    return max(clip01(a), clip01(b))


def defuzzifier_max(degres: dict, ordre: tuple[str, ...]) -> str:
    """Défuzzification par maximum, avec départage selon l'ordre déclaré."""
    return max(ordre, key=lambda k: (round(float(degres.get(k, 0.0)), 6), -ordre.index(k)))


# --------------------------------------------------------------------------- couches universelles


def decouper_jetons(texte: str) -> list[tuple[int, int, str, str]]:
    """Découpe un texte en (debut, fin, forme, type) sans toucher aux espaces."""
    sortie = []
    for m in MOTIF_JETON.finditer(texte):
        t = m.group()
        if t.startswith(("http://", "https://")):
            typ = "url"
        elif t[0].isdigit():
            typ = "nombre"
        elif re.fullmatch(r"[^\w\s]", t):
            typ = "ponctuation"
        elif len(t) == 1 and ord(t) >= 0x1F300:
            typ = "emoji"
        else:
            typ = "mot"
        sortie.append((m.start(), m.end(), t, typ))
    return sortie


def parser_document(texte: str) -> tuple[list[dict], list[dict]]:
    """Découpe un document en lignes et jetons bruts, en conservant tous les espaces.

    Retourne `(jetons, lignes)`. Les jetons portent leur forme brute, leur type et
    leur ligne ; les lignes portent leurs indices de jetons, leurs `espaces`
    (n+1 espaces entre/autour des jetons), leur terminaison `fin` et leur
    indentation brute. Aucune dépendance à la langue ni au lexique.
    """
    if not isinstance(texte, str):
        raise RefusFrRSN("FR_RSN_TEXTE", f"texte attendu, reçu {type(texte).__name__}")
    if texte == "":
        brutes = []
    else:
        brutes = texte.splitlines(keepends=True)
        if not brutes:
            brutes = [texte]
    jetons: list[dict] = []
    lignes: list[dict] = []
    for li, lb in enumerate(brutes):
        if lb.endswith("\r\n"):
            content, fin = lb[:-2], "\r\n"
        elif lb.endswith("\n") or lb.endswith("\r"):
            content, fin = lb[:-1], lb[-1]
        else:
            content, fin = lb, ""
        tm = decouper_jetons(content)
        indices: list[int] = []
        espaces: list[str] = []
        prev = 0
        for d, f, raw, typ in tm:
            espaces.append(content[prev:d])
            idx = len(jetons)
            indices.append(idx)
            jetons.append({
                "brut": raw, "type": typ, "ligne": li, "debut": d, "fin": f,
                "forme": raw, "orient": None, "style_typ": None,
                "style_apos": False, "pos": None, "atome": None,
            })
            prev = f
        espaces.append(content[prev:])
        lead = content[:len(content) - len(content.lstrip())]
        lignes.append({
            "indice": li, "jetons": indices, "espaces": espaces, "fin": fin,
            "indent": 0, "_content": content, "_lead": lead,
        })
    return jetons, lignes


def _features_ligne(ligne: dict, jetons: list[dict]) -> dict:
    content = ligne["_content"]
    stripped = content.strip()
    toks = [jetons[k] for k in ligne["jetons"]]
    fin_ponct = False
    for ch in reversed(stripped):
        if ch in ".!?…":
            fin_ponct = True
            break
        if ch in "»\"”')]}":
            continue
        break
    md_list_brut = bool(re.match(r"^\s*(?:[-*+•▪◦‣]\s+|\d+[.)]\s+)", content))
    # Dialogue : tiret cadratin/demi-cadratin, double tiret Gutenberg (--Oh!), ou
    # marque de locuteur (NAME.--). Le simple tiret de liste Markdown (- item) n'est
    # pas un tiret de dialogue.
    dash = (
        bool(re.match(r"^\s*(?:--|[—–])\s*\S", content))
        or bool(re.search(r"\.--|\.\s*[—–]", content))
        or bool(re.match(r"^\s*[A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ .'’-]{1,30}\.\s*--", content))
    )
    speaker = (
        bool(re.match(r"^\s*[A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ .'’-]{2,30}\.--", content))
        or bool(re.match(r"^\s*[A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ .'’-]{2,30}\s*:\s", content))
        or bool(re.match(r"^\s*[A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ .'’-]{2,30}\.\s*$", content))
    )
    quote = any(t["brut"] in ('"', "«", "»", "“", "”") for t in toks)
    md_title = bool(re.match(r"^\s*#{1,6}\s+\S", content))
    md_list = md_list_brut
    md_table = content.count("|") >= 2
    md_code = bool(re.match(r"^\s*```", content))
    md_quote = bool(re.match(r"^\s*>\s?", content))
    letters = [c for c in stripped if c.isalpha()]
    maj = sum(1 for c in letters if c.isupper()) / max(1, len(letters))
    return {
        "li": ligne["indice"], "len": len(stripped), "fin_ponct": fin_ponct,
        "dash": dash, "speaker": speaker, "quote": quote, "md_title": md_title,
        "md_list": md_list, "md_table": md_table, "md_code": md_code,
        "md_quote": md_quote, "maj": maj, "lead_len": len(ligne["_lead"]),
        "n_tokens": len(toks), "stripped": stripped,
    }


def _construire_blocs(jetons: list[dict], lignes: list[dict]) -> list[dict]:
    """Découpe le document en blocs (lignes non vides séparées par des lignes vides)
    et calcule les degrés flous des huit types de blocs."""
    lf = [_features_ligne(l, jetons) for l in lignes]
    groupes: list[list[int]] = []
    cur: list[int] = []
    for li, l in enumerate(lignes):
        vide = (not l["jetons"]) and (l["_content"].strip() == "")
        if vide:
            if cur:
                groupes.append(cur)
                cur = []
        else:
            cur.append(li)
    if cur:
        groupes.append(cur)

    # Un document sans lignes vides dont chaque ligne est un paragraphe complet
    # (cas d'un texte d'articles) est découpé ligne par ligne.
    groupes2: list[list[int]] = []
    for g in groupes:
        feats = [lf[i] for i in g]
        nl = len(g)
        meanlen = sum(f["len"] for f in feats) / max(1, nl)
        if nl > 1 and meanlen > 120 and all(f["fin_ponct"] for f in feats):
            for i in g:
                groupes2.append([i])
        else:
            groupes2.append(g)

    blocs = []
    for bi, g in enumerate(groupes2):
        feats = [lf[i] for i in g]
        nl = len(feats)
        ntok = sum(f["n_tokens"] for f in feats)
        lens = [f["len"] for f in feats]
        mean_len = sum(lens) / nl
        var = sum((x - mean_len) ** 2 for x in lens) / nl
        cv = math.sqrt(var) / mean_len if mean_len > 0 else 0.0
        pf = sum(1 for f in feats if f["fin_ponct"]) / nl
        pd = sum(1 for f in feats if f["dash"]) / nl
        pq = sum(1 for f in feats if f["quote"]) / nl
        pmt = sum(1 for f in feats if f["md_title"]) / nl
        pml = sum(1 for f in feats if f["md_list"]) / nl
        pmtb = sum(1 for f in feats if f["md_table"]) / nl
        pmc = sum(1 for f in feats if f["md_code"]) / nl
        pmq = sum(1 for f in feats if f["md_quote"]) / nl
        plead = sum(1 for f in feats if f["lead_len"] > 0) / nl
        prof_indent_min = min(f["lead_len"] for f in feats) if feats else 0
        maj = sum(f["maj"] for f in feats) / nl
        d: dict[str, float] = {}

        # code : clôture fencée, ou lignes toutes indentées et denses en symboles
        fence = any(f["md_code"] for f in feats)
        code_fence = 1.0 if fence and (sum(1 for f in feats if f["md_code"]) >= 2
                                       or (feats and feats[0]["md_code"])) else 0.0
        sym = sum(1 for f in feats for c in f["stripped"]
                  if c in "{}[]()=;:<>/\\|_`*#") / max(1, sum(f["len"] for f in feats))
        dense_sym = tn_produit(appartenance(prof_indent_min, 3, 4, GRAND, GRAND),
                               tn_produit(appartenance(sym, 0.12, 0.25, GRAND, GRAND),
                                          appartenance(mean_len, 0, 10, 80, 110)))
        d["code"] = max(code_fence, dense_sym)

        # titre : markdown explicite, ligne unique courte en majuscules sans dialogue,
        # numéral de chapitre d'une lettre, titre de section numéroté, couverture Gutenberg ;
        # les marqueurs `*** START/END ... ***` ne sont pas des titres.
        mark_titre = 1.0 if pmt > 0 else 0.0
        texte_bloc = "\n".join(f["stripped"] for f in feats).strip()
        marqueur_gutenberg = bool(re.match(r"^\*{2,}\s*(?:START|END)\b", texte_bloc, re.I))
        couverture_gutenberg = bool(re.match(r"^The Project Gutenberg eBook of\b", texte_bloc))
        titre_section = bool(re.match(
            r"^(?:section|chapter|chapitre|part|partie|livre|acte|scene|scène)\s+"
            r"[0-9ivxlcdm]+[\.:]?\s+\S", texte_bloc, re.I))
        court = appartenance(mean_len, 0, 1, 60, 95)
        une = appartenance(nl, 0, 1, 2, 3.5)
        maj_m = appartenance(maj, 0.50, 0.80, 1.0, 1.0)
        sans_dialogue = 0.0 if (pd > 0 or pml > 0 or pmtb > 0) else 1.0
        d["titre"] = max(mark_titre,
                         1.0 if (couverture_gutenberg or (nl <= 2 and titre_section)) else 0.0,
                         tn_produit(une, tn_produit(court, tn_produit(maj_m, sans_dialogue))))
        if marqueur_gutenberg:
            d["titre"] = 0.0

        # marqueurs explicites universels (markdown / mise en page)
        d["liste"] = appartenance(pml, 0.15, 0.40, 1.0, 1.0)
        # Liste à item unique multi-lignes (puce sur la première ligne, continuations
        # indentées) : la proportion de lignes marquées est faible mais le bloc est une liste.
        if feats and feats[0]["md_list"] and (nl == 1 or all(f["lead_len"] > 0 for f in feats[1:])):
            d["liste"] = 1.0
        d["tableau"] = appartenance(pmtb, 0.15, 0.50, 1.0, 1.0)
        d["citation"] = appartenance(pmq, 0.15, 0.50, 1.0, 1.0)

        # vers : lignes courtes, régulières, sans ponctuation finale, plusieurs lignes
        score_court = appartenance(mean_len, 0, 10, 45, 65)
        regular = 1.0 - appartenance(cv, 0.20, 0.45, 2.5, 4.0)
        sans_ponct_fin = 1.0 - appartenance(pf, 0.15, 0.50, 1.0, 1.0)
        plusieurs = appartenance(nl, 1, 2, GRAND, GRAND)
        no_md = max(0.0, 1.0 - max(pmt, pml, pmtb, pmq, pmc))
        d["vers"] = tn_produit(
            plusieurs, tn_produit(score_court, tn_produit(regular,
                                                         tn_produit(sans_ponct_fin, no_md))))

        # dialogue : marqueur de réplique (tiret ou locuteur.--) ou citations sur
        # lignes courtes ; les blocs markdown en sont exclus.
        has_speaker = (
            any(f["speaker"] and "--" in f["stripped"] for f in feats)
            or bool(feats and feats[0]["speaker"] and nl >= 2)
        )
        r_speaker = 1.0 if has_speaker else 0.0
        r_dash = 1.0 if (feats and feats[0]["dash"]) else appartenance(pd, 0.15, 0.40, 1.0, 1.0)
        quote_court = tn_produit(appartenance(pq, 0.35, 0.60, 1.0, 1.0),
                                 appartenance(mean_len, 20, 35, 75, 110))
        d["dialogue"] = tc_max(r_speaker, r_dash) * no_md

        # paragraphe : complément flou des types spécifiques, bonus prose longue
        autres = max(d["code"], d["titre"], d["liste"], d["tableau"], d["citation"],
                     d["vers"], d["dialogue"])
        prose_bonus = appartenance(mean_len, 25, 45, GRAND, GRAND)
        d["paragraphe"] = max(0.0, min(1.0, (1.0 - autres) * max(0.5, prose_bonus)))
        if autres >= 0.95:
            d["paragraphe"] = min(d["paragraphe"], 0.05)

        type_ = defuzzifier_max(d, TYPES_BLOCS)
        blocs.append({
            "id": bi, "debut": g[0], "fin": g[-1] + 1, "type": type_,
            "degres": {k: round(v, 4) for k, v in d.items()},
            "n_lignes": nl, "n_jetons": ntok,
        })
    return blocs


def _traits_typographiques(jetons: list[dict], lignes: list[dict]) -> dict:
    """Traits de style réversibles : apostrophe, guillemets, tiret, indentation."""
    n_apos_curly = sum(t["brut"].count("’") for t in jetons)
    n_apos_straight = sum(t["brut"].count("'") for t in jetons)
    apostrophe = "’" if n_apos_curly > n_apos_straight and n_apos_curly > 0 else "'"

    c_g = sum(1 for t in jetons if t["brut"] in ("«", "»"))
    c_c = sum(1 for t in jetons if t["brut"] in ("“", "”"))
    c_s = sum(1 for t in jetons if t["brut"] == '"')
    fam = max((("g", c_g), ("c", c_c), ("s", c_s)), key=lambda kv: (kv[1], -ord(kv[0])))
    if fam[1] == 0:
        guillemets = {"ouvrant": '"', "fermant": '"'}
    elif fam[0] == "g":
        guillemets = {"ouvrant": "«", "fermant": "»"}
    elif fam[0] == "c":
        guillemets = {"ouvrant": "“", "fermant": "”"}
    else:
        guillemets = {"ouvrant": '"', "fermant": '"'}

    cnt_dash = {g: sum(1 for t in jetons
                       if t["type"] == "ponctuation" and t["brut"] == g)
                for g in ("—", "–", "-")}
    best_dash = max(cnt_dash, key=lambda k: (cnt_dash[k], -ord(k)))
    tiret = best_dash if cnt_dash[best_dash] > 0 else "-"

    cand = collections.Counter(
        l["_lead"] for l in lignes
        if l["_lead"] and l["_lead"].strip() == "" and len(l["_lead"]) <= 8
        and l["jetons"]
    )
    unite = ""
    if cand:
        meilleur = sorted(cand.items(), key=lambda kv: (-kv[1], kv[0]))[0]
        if meilleur[1] >= 2:
            unite = meilleur[0]
    return {"apostrophe": apostrophe, "guillemets": guillemets, "tiret": tiret,
            "indentation_unite": unite}


def _style_depuis(texte: str, jetons: list[dict], lignes: list[dict],
                  blocs: list[dict]) -> tuple[dict, dict]:
    """Degrés flous de style du document et traits de mesure bruts."""
    nonblank = [l for l in lignes if l["jetons"]]
    total_lignes = sum(b["n_lignes"] for b in blocs)

    def moy(cle: str) -> float:
        if total_lignes <= 0:
            return 0.0
        return sum(b["degres"][cle] * b["n_lignes"] for b in blocs) / total_lignes

    vers = moy("vers")
    dialogue = moy("dialogue")
    parag = moy("paragraphe")
    tech_lignes = 0.0
    for b in blocs:
        d = b["degres"]
        m = max(d["code"], d["tableau"], d["liste"], d["citation"], d["titre"])
        tech_lignes += b["n_lignes"] * m
    tech_part = tech_lignes / total_lignes if total_lignes else 0.0
    technique = appartenance(tech_part, 0.05, 0.30, GRAND, GRAND)

    lens = [len(l["_content"].strip()) for l in nonblank]
    med = sorted(lens)[len(lens) // 2] if lens else 0
    mean = sum(lens) / len(lens) if lens else 0.0
    prose_dense = tn_produit(parag, appartenance(med, 45, 90, GRAND, GRAND))
    nchar = max(1, len(texte))
    exc = texte.count("!") * 1000.0 / nchar
    inter = texte.count("?") * 1000.0 / nchar
    exclamatif = appartenance(exc, 0.0, 3.0, GRAND, GRAND)
    interrogatif = appartenance(inter, 0.0, 2.0, GRAND, GRAND)
    narration = tn_produit(parag, max(0.0, 1.0 - max(dialogue, vers, technique)))

    degres = {
        "vers": round(vers, 4), "dialogue": round(dialogue, 4),
        "technique": round(technique, 4), "prose_dense": round(prose_dense, 4),
        "exclamatif": round(exclamatif, 4), "interrogatif": round(interrogatif, 4),
        "narration": round(narration, 4),
    }
    traits = _traits_typographiques(jetons, lignes)
    features = {
        "lignes": len(lignes), "lignes_non_vides": len(nonblank),
        "blocs": len(blocs), "jetons": len(jetons),
        "longueur_ligne_mediane": med, "longueur_ligne_moyenne": round(mean, 2),
        "densite_exclamation_pm": round(exc, 3),
        "densite_interrogation_pm": round(inter, 3),
        "part_lignes_structurelles": round(tech_part, 4),
    }
    return {"degres": degres, "traits": traits}, features


def canonicaliser_typographie(jetons: list[dict], lignes: list[dict], traits: dict) -> None:
    """Rend la typographie majoritaire réversible via les traits, en laissant les
    variantes rares intactes (exceptions littérales) pour que le complet soit exact."""
    unite = traits["indentation_unite"]
    for l in lignes:
        gap0 = l["espaces"][0] if l["espaces"] else ""
        indent = 0
        if (unite and gap0 and gap0.strip() == ""
                and len(gap0) % len(unite) == 0
                and gap0 == unite * (len(gap0) // len(unite))):
            indent = len(gap0) // len(unite)
            l["espaces"][0] = ""
        l["indent"] = indent

    apos = traits["apostrophe"]
    autre_apos = "'" if apos == "’" else "’"
    gui = traits["guillemets"]
    famille_g = "g" if gui["ouvrant"] == "«" else ("c" if gui["ouvrant"] == "“" else "s")
    tiret = traits["tiret"]
    etat_quote = {"open": True}
    for t in jetons:
        brut = t["brut"]
        typ = t["type"]
        if typ == "ponctuation" and brut in ("«", "»", "“", "”", '"'):
            if brut in ("«", "»"):
                fam = "g"
            elif brut in ("“", "”"):
                fam = "c"
            else:
                fam = "s"
            if fam == famille_g:
                t["forme"] = '"'
                t["style_typ"] = "guillemets"
                if brut in ("«", "“"):
                    t["orient"] = "o"
                elif brut in ("»", "”"):
                    t["orient"] = "f"
                else:
                    t["orient"] = "o" if etat_quote["open"] else "f"
                    etat_quote["open"] = not etat_quote["open"]
        elif typ == "ponctuation" and brut in ("—", "–", "-"):
            if brut == tiret:
                t["forme"] = "-"
                t["style_typ"] = "tiret"
                t["orient"] = "dash"
        elif typ == "mot":
            if apos in brut and autre_apos not in brut:
                if apos == "’":
                    t["forme"] = brut.replace("’", "'")
                t["style_apos"] = True


def preparer_document(texte: str) -> dict:
    """Couches universelles complètes : parse, blocs, style, canonisation."""
    jetons, lignes = parser_document(texte)
    blocs = _construire_blocs(jetons, lignes)
    style, features = _style_depuis(texte, jetons, lignes, blocs)
    canonicaliser_typographie(jetons, lignes, style["traits"])
    return {"jetons": jetons, "lignes": lignes, "blocs": blocs,
            "style": style, "features": features}


def _structure_rsn(lignes: list[dict], blocs: list[dict]) -> dict:
    return {
        "version": 0,
        "lignes": [
            {"jetons": list(l["jetons"]), "espaces": list(l["espaces"]),
             "fin": l["fin"], "indent": l["indent"]}
            for l in lignes
        ],
        "blocs": [
            {"id": b["id"], "debut": b["debut"], "fin": b["fin"],
             "type": b["type"], "degres": dict(b["degres"])}
            for b in blocs
        ],
    }


def analyser_structure_style(texte: str) -> dict:
    """Couches universelles seules (aucun lexique, aucune donnée française).

    Rend `{structure, style, features}` : c'est l'API portable pour une autre langue.
    """
    ctx = preparer_document(texte)
    return {
        "structure": _structure_rsn(ctx["lignes"], ctx["blocs"]),
        "style": ctx["style"],
        "features": ctx["features"],
    }


# --------------------------------------------------------------------------- pack français


_INSTRUMENT = None
_HEUR = None


def _heuristique():
    global _HEUR
    if _HEUR is None:
        import tools.bloc_linguistique as bl
        _HEUR = bl.Heuristique()
    return _HEUR


def _instrument():
    global _INSTRUMENT
    if _INSTRUMENT is None:
        from tools import calibration_v14 as calib
        inst = calib.charger_instrument()
        _INSTRUMENT = {
            "calib": calib,
            "degres": inst["degres_par_mot"],
            "meta": inst["meta"],
            "sha256": inst["sha256_calcule"],
            "mots": len(inst["lexique"]),
            "ybar": inst["ybar"],
        }
    return _INSTRUMENT


def _pos_fr(raw: str) -> str:
    return _heuristique()._pos("fr", raw)[0]


def _concentration(vec) -> float:
    s = float(sum(vec))
    if s <= 0.0:
        return 0.0
    p = [x / s for x in vec if x > 0.0]
    h = -sum(x * math.log(x) for x in p)
    return max(0.0, min(1.0, 1.0 - h / math.log(len(ATOMES))))


def verifier_extension_lex_fr(mode: str) -> str:
    if mode not in EXTENSIONS_LEX_FR:
        raise RefusFrRSN("FR_RSN_EXTENSION", f"extension lexicale française inconnue : {mode!r}")
    return mode


def _info_contenu_fr(jetons: list[dict], degres_lex: dict,
                     extension_lexicale_fr: str = EXTENSION_LEX_FR_DEFAUT) -> dict:
    """Calcule l'annotation floue standard et pose `pos`/`atome` sur chaque jeton."""
    mode = verifier_extension_lex_fr(extension_lexicale_fr)
    lexfr = None
    if mode != "aucune":
        from tools import fr_rsn_lex_fr as _lexfr
        lexfr = _lexfr
    k = len(ATOMES)
    degsum = [0.0] * k
    nb = nb_connus = 0
    ext_morph = 0
    confs: list[float] = []
    hors: list[str] = []
    for t in jetons:
        raw = t["brut"]
        typ = t["type"]
        if typ == "ponctuation":
            t["pos"] = "PONCT"
        elif typ in ("url", "emoji"):
            t["pos"] = "SYM"
        else:
            t["pos"] = _pos_fr(raw)
        atome = "·"
        vec = None
        if typ == "mot":
            low = raw.lower()
            if not low.endswith(("’", "'")):
                norm = low.replace("’", "'")
                if len(norm) >= 2 and norm not in STOPWORDS_FR and not _est_ferme(t["pos"], raw):
                    nb += 1
                    vec = degres_lex.get(low) or degres_lex.get(norm)
                    if vec is None:
                        vec = degres_lex.get(low.rstrip("’'")) or None
                    if vec is None and lexfr is not None:
                        resolu = lexfr.resoudre_morphologie_fr(norm, degres_lex, pos=t["pos"])
                        if resolu is not None:
                            vec = resolu[0]
                            ext_morph += 1
                    if vec is None:
                        hors.append(low)
                    else:
                        nb_connus += 1
                        for i, x in enumerate(vec):
                            degsum[i] += x
                        confs.append(_concentration(vec))
                        atome = ATOMES[max(range(k), key=lambda i: (vec[i], -i))]
        t["atome"] = atome
    if nb_connus > 0:
        tot = sum(degsum)
        degres_bruts = {a: (degsum[i] / tot if tot > 0 else 0.0)
                        for i, a in enumerate(ATOMES)}
    else:
        degres_bruts = {a: 0.0 for a in ATOMES}
    couverture = nb_connus / nb if nb else 0.0
    inconnu = 1.0 - couverture if nb else 1.0
    confiance = (sum(confs) / nb) if nb else None
    statut = {}
    for a in ATOMES:
        v = degres_bruts[a]
        if nb > 0 and v >= TAU_VRAI:
            statut[a] = "vrai"
        elif v > 0 or nb == 0 or nb_connus < nb:
            statut[a] = "inconnu"
        else:
            statut[a] = "faux"
    info = {
        "degres": {a: round(v, 6) for a, v in degres_bruts.items()},
        "confiance": round(confiance, 4) if confiance is not None else None,
        "inconnu": round(inconnu, 4), "couverture": round(couverture, 4),
        "statut_l3": statut,
        "contenus": nb, "connus": nb_connus, "hors": hors,
    }
    if mode != "aucune":
        info["extension"] = {"mode": mode, "lexique": nb_connus - ext_morph,
                             "morphologie": ext_morph}
    return info


_FERMES: dict[str, set[str]] = {}


def _vocabulaire_ferme(langue: str = "fr") -> set[str]:
    """Mots grammaticaux fermés d'une langue (repris de `bloc_linguistique`)."""
    if langue not in _FERMES:
        try:
            from tools.bloc_linguistique import POS_FERME
            mots = set()
            for classes in POS_FERME.get(langue, {}).values():
                mots.update(w.lower() for w in classes)
            _FERMES[langue] = mots
        except Exception:
            _FERMES[langue] = set(STOPWORDS_FR) if langue == "fr" else set()
    return _FERMES[langue]


def _est_ferme(pos: str, raw: str) -> bool:
    """Vrai pour un mot grammatical fermé (déterminant, préposition, pronom, conjonction,
    auxiliaire, ou mot de la liste fermée française)."""
    low = raw.lower().strip("’'")
    if pos in ("DET", "PREP", "PRON", "CONJ", "AUX"):
        return True
    return low in _vocabulaire_ferme("fr")


_MOTS_PLURIELS = {
    "les", "des", "ces", "mes", "tes", "ses", "nos", "vos", "leurs", "plusieurs",
    "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "aux",
    "quelques", "certains", "certaines", "divers", "diverses",
}
_DET_FEMININ = {"la", "une", "cette", "ma", "ta", "sa"}
_DET_MASCULIN = {"le", "un", "ce", "cet", "mon", "ton", "son", "du", "au"}
_SUFFIXES_FEMININS = ("e", "tion", "sion", "té", "tés", "ité", "ités", "ance", "ence",
                      "esse", "ette", "elle", "ine", "ure", "ude", "ade", "ie", "ée",
                      "ées", "euse", "euses", "trice", "trices")
_SUFFIXES_PARTICIPE = ("é", "ée", "és", "ées", "i", "ie", "is", "it", "u", "ue", "us",
                       "ues", "ert", "erte")


def _traits_morpho(jetons: list[dict], i: int) -> dict:
    """Traits morphologiques abstraits d'un mot (nombre/genre pour NOM/ADJ, mode verbal).

    Heuristique déclarée, calculée sur la surface et le contexte gauche immédiat ; elle
    sert uniquement à choisir une forme dans la table de réalisation, jamais à stocker
    la forme elle-même.
    """
    t = jetons[i]
    if t.get("type") != "mot" or not t.get("pos"):
        return {}
    pos = t["pos"]
    raw = t["brut"]
    low = raw.lower()
    if low.endswith(("’", "'")):
        return {}
    norm = low.replace("’", "'")
    if pos in ("NOUN", "ADJ"):
        # contexte gauche : le dernier mot non ponctuation avant i
        prev = ""
        for j in range(i - 1, max(-1, i - 4), -1):
            tj = jetons[j]
            if tj.get("type") == "ponctuation":
                continue
            prev = tj["brut"].lower().replace("’", "'")
            break
        if prev in _MOTS_PLURIELS:
            n = "p"
        elif norm.endswith(("s", "x", "z")) and len(norm) >= 2:
            n = "p"
        else:
            n = "s"
        if prev in _DET_FEMININ or norm.endswith(_SUFFIXES_FEMININS):
            g = "f"
        elif prev in _DET_MASCULIN:
            g = "m"
        else:
            g = "m"
        return {"n": n, "g": g}
    if pos == "VERB":
        if norm.endswith(("er", "ir", "re", "oir")):
            mode = "inf"
        elif norm.endswith(_SUFFIXES_PARTICIPE):
            mode = "part"
        elif norm.endswith("ant"):
            mode = "ppres"
        elif norm.endswith(("ais", "ait", "aient", "ions", "iez")):
            mode = "imp"
        elif norm.endswith(("ai", "as", "a", "ons", "ez", "ent", "es", "e", "s", "t", "d")):
            mode = "pres"
        else:
            mode = "autre"
        return {"m": mode}
    return {}


def _chaine_traits(tr: dict) -> str:
    return ";".join(f"{k}={tr[k]}" for k in sorted(tr))


def _morphosyntaxe_et_ponctuation(jetons: list[dict]) -> tuple[dict, dict]:
    """Couches universelles/linguistiques sans formes de contenu : ponctuation exacte
    (avec marques typographiques) et morphosyntaxe (mots fermés + traits abstraits)."""
    ponct, ferme, traits = [], [], []
    for i, t in enumerate(jetons):
        typ = t["type"]
        if typ == "ponctuation":
            rec = {"i": i, "f": t["forme"]}
            if t["style_typ"] == "guillemets":
                rec["st"] = "g"
                rec["or"] = t["orient"]
            elif t["style_typ"] == "tiret":
                rec["st"] = "t"
            ponct.append(rec)
            continue
        if typ != "mot":
            continue
        if _est_ferme(t["pos"], t["brut"]):
            rec = {"i": i, "f": t["forme"]}
            if t["style_apos"]:
                rec["a"] = 1
            ferme.append(rec)
        else:
            tr = _traits_morpho(jetons, i)
            if tr:
                rec = {"i": i}
                rec.update(tr)
                traits.append(rec)
    return ({"version": 0, "jetons": ponct},
            {"version": 0, "ferme": ferme, "traits": traits})


def _unite_depuis_record(rec: dict, type_: str = "ponctuation") -> dict:
    u = {"forme": rec.get("f", ""), "type": type_, "pos": "PONCT" if type_ == "ponctuation" else "",
         "atome": "·"}
    st = rec.get("st")
    if st == "g":
        u["style_typ"] = "guillemets"
        u["orient"] = rec.get("or")
    elif st == "t":
        u["style_typ"] = "tiret"
    if rec.get("a"):
        u["style_apos"] = True
    return u


def analyser_fr_detaille(texte: str, langue: str = "fr",
                         extension_lexicale_fr: str = EXTENSION_LEX_FR_DEFAUT) -> tuple[dict, dict]:
    """Analyse un document français complet → (document RSN, contexte interne)."""
    if langue not in ("fr", "fra"):
        raise RefusFrRSN("FR_RSN_LANGUE", f"pack français seulement, reçu {langue!r}")
    mode_fr = verifier_extension_lex_fr(extension_lexicale_fr)
    inst = _instrument()
    ctx = preparer_document(texte)
    jetons = ctx["jetons"]
    info = _info_contenu_fr(jetons, inst["degres"], mode_fr)

    atomes_counts = collections.Counter()
    ordre: list[str] = []
    niveaux: list[str] = []
    unites: list[dict] = []
    for t in jetons:
        atome = t["atome"]
        ordre.append(atome)
        if atome != "·":
            atomes_counts[atome] += 1
        niveaux.append(t["pos"])
        u = {"forme": t["forme"], "type": t["type"], "pos": t["pos"], "atome": atome}
        if t["style_typ"] == "guillemets":
            u["style_typ"] = "guillemets"
            u["orient"] = t["orient"]
        elif t["style_typ"] == "tiret":
            u["style_typ"] = "tiret"
        if t["style_apos"]:
            u["style_apos"] = True
        unites.append(u)

    corps = {
        "atomes": dict(atomes_counts),
        "ordre": "".join(ordre),
        "niveaux": niveaux,
    }
    ponctuation, morphosyntaxe = _morphosyntaxe_et_ponctuation(jetons)
    annotation = {
        "degres": info["degres"],
        "confiance": info["confiance"],
        "inconnu": info["inconnu"],
        "couverture": info["couverture"],
        "langue": "fra",
        "statut_l3": info["statut_l3"],
        "modele": VERSION_MODELE,
        "structure": _structure_rsn(ctx["lignes"], ctx["blocs"]),
        "style": ctx["style"],
        "ponctuation": ponctuation,
        "morphosyntaxe": morphosyntaxe,
        "linguistique": {"version": 0, "unites": unites},
    }
    if mode_fr != "aucune":
        annotation["extension_lexicale_fr"] = info["extension"]
    doc = rsn_codec.encoder(corps, annotation)
    refus = rsn_codec.verifier(doc)
    if refus:
        raise RefusFrRSN("FR_RSN_DOC", "document RSN invalide : " + ",".join(refus))
    ctx["info"] = info
    return doc, ctx


def analyser_fr(texte: str, langue: str = "fr",
                extension_lexicale_fr: str = EXTENSION_LEX_FR_DEFAUT) -> dict:
    """Analyse un document français complet → document RSN v0 étendu."""
    doc, _ = analyser_fr_detaille(texte, langue, extension_lexicale_fr=extension_lexicale_fr)
    return doc


# --------------------------------------------------------------------------- réalisation


def _traits_neutres() -> dict:
    return {"apostrophe": "'", "guillemets": {"ouvrant": '"', "fermant": '"'},
            "tiret": "-", "indentation_unite": ""}


def _traits_effectifs(ann: dict, mode: str) -> dict:
    if mode == "sans_style":
        return _traits_neutres()
    style = ann.get("style")
    traits = style.get("traits") if isinstance(style, dict) else None
    if not isinstance(traits, dict):
        return _traits_neutres()
    base = _traits_neutres()
    base.update(traits)
    gui = base.get("guillemets")
    if not isinstance(gui, dict) or "ouvrant" not in gui or "fermant" not in gui:
        base["guillemets"] = {"ouvrant": '"', "fermant": '"'}
    return base


def _rendre_forme(u: dict, traits: dict) -> str:
    if not isinstance(u, dict) or not isinstance(u.get("forme"), str):
        raise RefusFrRSN("FR_RSN_LINGUISTIQUE", "unité sans forme textuelle")
    f = u["forme"]
    st = u.get("style_typ")
    if st == "guillemets":
        orient = u.get("orient")
        if orient == "o":
            return traits["guillemets"]["ouvrant"]
        if orient == "f":
            return traits["guillemets"]["fermant"]
        raise RefusFrRSN("FR_RSN_LINGUISTIQUE", "guillemet sans orientation")
    if st == "tiret":
        return traits["tiret"]
    if u.get("style_apos"):
        return f.replace("'", traits["apostrophe"])
    return f


def _normaliser_table(table) -> dict:
    if table is None or not isinstance(table, dict):
        raise RefusFrRSN("FR_RSN_TABLE", "table de réalisation attendue (objet)")
    out = {}
    for k, v in table.items():
        if isinstance(k, (tuple, list)) and len(k) in (2, 3):
            cle = tuple(str(x) for x in k)
        elif isinstance(k, str) and "|" in k:
            parts = k.split("|")
            if len(parts) not in (2, 3):
                raise RefusFrRSN("FR_RSN_TABLE", f"clé de table invalide : {k!r}")
            cle = tuple(parts)
        else:
            raise RefusFrRSN("FR_RSN_TABLE", f"clé de table invalide : {k!r}")
        if len(cle) == 2:
            cle = (cle[0], cle[1], "")
        if not isinstance(v, str) or not v:
            raise RefusFrRSN("FR_RSN_TABLE", f"forme invalide pour {cle!r}")
        out[cle] = v
    return out


def _forme_table(atom: str, pos: str, table: dict, traits: str = "") -> str:
    cles = []
    if traits:
        cles.append((atom, pos, traits))
    cles.extend(((atom, pos, ""), (atom, "NOUN", ""), ("·", pos, ""), ("·", "NOUN", "")))
    for cle in cles:
        if cle in table:
            return table[cle]
    # compatibilité avec une table ancienne à clés (atome, POS)
    for cle in ((atom, pos), (atom, "NOUN"), ("·", pos), ("·", "NOUN")):
        if cle in table:
            return table[cle]
    for k in sorted(table):
        if k[0] == atom:
            return table[k]
    return "?"


def realiser_fr(doc: dict, mode: str = "complet", table=None) -> str:
    """Réalise un document RSN fr-RSN en français (`RSN → fr`)."""
    if mode not in MODES_REALISATION:
        raise RefusFrRSN("FR_RSN_MODE", f"mode inconnu : {mode!r}")
    if not isinstance(doc, dict):
        raise RefusFrRSN("FR_RSN_DOC", "document RSN attendu")
    refus = rsn_codec.verifier(doc)
    if refus:
        raise RefusFrRSN("FR_RSN_DOC", ",".join(refus))
    ann = doc.get("annotation")
    if not isinstance(ann, dict):
        raise RefusFrRSN("FR_RSN_DOC", "annotation absente")
    corps = doc["corps"]
    ordre, niveaux = corps["ordre"], corps["niveaux"]
    traits = _traits_effectifs(ann, mode)
    unite = traits.get("indentation_unite", "")

    if mode in ("semantique", "semantique_nu"):
        struct = ann.get("structure")
        if not isinstance(struct, dict) or not isinstance(struct.get("lignes"), list):
            raise RefusFrRSN("FR_RSN_STRUCTURE", "structure absente pour le mode sémantique")
        table_n = _normaliser_table(table) if table is not None else None
        if table_n is None:
            raise RefusFrRSN("FR_RSN_TABLE", "table absente pour le mode sémantique")
        if mode == "semantique_nu":
            out = []
            vus = set()
            for l in struct["lignes"]:
                if not isinstance(l, dict):
                    raise RefusFrRSN("FR_RSN_STRUCTURE", "ligne invalide")
                idxs = l.get("jetons", [])
                espaces = l.get("espaces", [])
                fin = l.get("fin", "")
                indent = int(l.get("indent", 0) or 0)
                if (not isinstance(idxs, list) or not isinstance(espaces, list)
                        or len(espaces) != len(idxs) + 1):
                    raise RefusFrRSN("FR_RSN_STRUCTURE", "ligne malformée")
                s = (unite * indent) if (unite and indent > 0) else ""
                if not idxs:
                    s += espaces[0] if espaces else ""
                else:
                    formes = []
                    for idx in idxs:
                        if not isinstance(idx, int) or idx < 0 or idx >= len(ordre):
                            raise RefusFrRSN("FR_RSN_CORPS", f"indice de jeton hors corps : {idx!r}")
                        if idx in vus:
                            raise RefusFrRSN("FR_RSN_CORPS", f"jeton référencé deux fois : {idx}")
                        vus.add(idx)
                        formes.append(_forme_table(ordre[idx], niveaux[idx], table_n))
                    s += " ".join(formes)
                out.append(s + fin)
            if vus != set(range(len(ordre))):
                raise RefusFrRSN("FR_RSN_CORPS", "jetons non référencés par la structure")
            return "".join(out)
        ponct_map: dict[int, dict] = {}
        ferme_map: dict[int, dict] = {}
        traits_map: dict[int, str] = {}
        if mode == "semantique":
            lay_p = ann.get("ponctuation")
            if isinstance(lay_p, dict) and isinstance(lay_p.get("jetons"), list):
                for rec in lay_p["jetons"]:
                    if isinstance(rec, dict) and isinstance(rec.get("i"), int):
                        ponct_map[rec["i"]] = rec
            lay_m = ann.get("morphosyntaxe")
            if isinstance(lay_m, dict):
                if isinstance(lay_m.get("ferme"), list):
                    for rec in lay_m["ferme"]:
                        if isinstance(rec, dict) and isinstance(rec.get("i"), int):
                            ferme_map[rec["i"]] = rec
                if isinstance(lay_m.get("traits"), list):
                    for rec in lay_m["traits"]:
                        if isinstance(rec, dict) and isinstance(rec.get("i"), int):
                            tr = {k: v for k, v in rec.items() if k != "i" and isinstance(v, str)}
                            if tr:
                                traits_map[rec["i"]] = _chaine_traits(tr)
        vus = set()
        out = []
        for l in struct["lignes"]:
            if not isinstance(l, dict):
                raise RefusFrRSN("FR_RSN_STRUCTURE", "ligne invalide")
            idxs = l.get("jetons", [])
            espaces = l.get("espaces", [])
            fin = l.get("fin", "")
            indent = int(l.get("indent", 0) or 0)
            if (not isinstance(idxs, list) or not isinstance(espaces, list)
                    or len(espaces) != len(idxs) + 1):
                raise RefusFrRSN("FR_RSN_STRUCTURE", "ligne malformée")
            s = (unite * indent) if (unite and indent > 0) else ""
            dernier = ""
            for k, idx in enumerate(idxs):
                if not isinstance(idx, int) or idx < 0 or idx >= len(ordre):
                    raise RefusFrRSN("FR_RSN_CORPS", f"indice de jeton hors corps : {idx!r}")
                if idx in vus:
                    raise RefusFrRSN("FR_RSN_CORPS", f"jeton référencé deux fois : {idx}")
                vus.add(idx)
                if mode == "semantique" and idx in ponct_map:
                    forme = _rendre_forme(_unite_depuis_record(ponct_map[idx]), traits)
                elif mode == "semantique" and idx in ferme_map:
                    rec = ferme_map[idx]
                    forme = rec.get("f", "")
                    if not isinstance(forme, str) or not forme:
                        raise RefusFrRSN("FR_RSN_MORPHOSYNTAXE", f"mot fermé invalide : {rec!r}")
                    if rec.get("a"):
                        forme = forme.replace("'", traits["apostrophe"])
                else:
                    forme = _forme_table(ordre[idx], niveaux[idx], table_n,
                                         traits_map.get(idx, "") if mode == "semantique" else "")
                gap = espaces[k]
                if k > 0 and gap == "" and dernier.isalnum() and forme[:1].isalnum():
                    gap = " "
                s += gap + forme
                if forme:
                    dernier = forme[-1]
            s += espaces[len(idxs)] + fin
            out.append(s)
        if vus != set(range(len(ordre))):
            manquants = sorted(set(range(len(ordre))) - vus)[:8]
            raise RefusFrRSN("FR_RSN_CORPS", f"jetons non référencés par la structure : {manquants}")
        return "".join(out)

    ling = ann.get("linguistique")
    unites = ling.get("unites") if isinstance(ling, dict) else None
    if not isinstance(unites, list):
        raise RefusFrRSN("FR_RSN_LINGUISTIQUE", "unités de réalisation absentes")
    if len(unites) != len(ordre) or len(ordre) != len(niveaux):
        raise RefusFrRSN("FR_RSN_CORPS", "longueurs corps/unités incohérentes")

    if mode == "sans_structure":
        return " ".join(_rendre_forme(u, traits) for u in unites)

    struct = ann.get("structure")
    if not isinstance(struct, dict) or not isinstance(struct.get("lignes"), list):
        raise RefusFrRSN("FR_RSN_STRUCTURE", "structure absente")
    vus = set()
    out = []
    for l in struct["lignes"]:
        if not isinstance(l, dict):
            raise RefusFrRSN("FR_RSN_STRUCTURE", "ligne invalide")
        idxs = l.get("jetons", [])
        espaces = l.get("espaces", [])
        fin = l.get("fin", "")
        indent = int(l.get("indent", 0) or 0)
        if (not isinstance(idxs, list) or not isinstance(espaces, list)
                or len(espaces) != len(idxs) + 1):
            raise RefusFrRSN("FR_RSN_STRUCTURE", "ligne malformée")
        s = (unite * indent) if (unite and indent > 0) else ""
        for k, idx in enumerate(idxs):
            if not isinstance(idx, int) or idx < 0 or idx >= len(unites):
                raise RefusFrRSN("FR_RSN_CORPS", f"indice de jeton invalide : {idx!r}")
            if idx in vus:
                raise RefusFrRSN("FR_RSN_CORPS", f"jeton référencé deux fois : {idx}")
            vus.add(idx)
            s += espaces[k] + _rendre_forme(unites[idx], traits)
        s += espaces[len(idxs)] + fin
        out.append(s)
    if vus != set(range(len(unites))):
        manquants = sorted(set(range(len(unites))) - vus)[:8]
        raise RefusFrRSN("FR_RSN_CORPS", f"jetons non référencés par la structure : {manquants}")
    return "".join(out)


# --------------------------------------------------------------------------- table de réalisation


def _auto_tokenisable(raw: str) -> bool:
    tm = decouper_jetons(raw)
    return len(tm) == 1 and tm[0][0] == 0 and tm[0][1] == len(raw) and tm[0][2] == raw


def construire_table_realisation(texte: str,
                                 extension_lexicale_fr: str = EXTENSION_LEX_FR_DEFAUT) -> dict:
    """Table de réalisation `(atome, POS[, traits]) → forme` apprise sur un texte hors banc.

    Ne retient que des formes auto-tokenisables dont le POS recalculé est stable ;
    les clés à traits (`n=p;g=f` pour les noms/adjectifs, `m=pres` pour les verbes) sont
    des précisions, avec repli sur `(atome, POS)`. Complète les clés de base manquantes
    avec des mots du lexique V14 (même atome, même POS).
    """
    mode_fr = verifier_extension_lex_fr(extension_lexicale_fr)
    inst = _instrument()
    degres_lex = inst["degres"]
    jetons, _ = parser_document(texte)
    _info_contenu_fr(jetons, degres_lex, mode_fr)
    traits_par_idx = {}
    for i, t in enumerate(jetons):
        if t["type"] == "mot" and not _est_ferme(t["pos"], t["brut"]):
            tr = _traits_morpho(jetons, i)
            if tr:
                traits_par_idx[i] = _chaine_traits(tr)
    cnt: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
    for i, t in enumerate(jetons):
        raw, typ = t["brut"], t["type"]
        if not _auto_tokenisable(raw):
            continue
        pos = t["pos"] if t["pos"] else ("PONCT" if typ == "ponctuation" else "SYM")
        # POS de contrôle recalculé pour les mots (stabilité de la table)
        if typ == "mot" and _pos_fr(raw) != pos:
            continue
        if typ == "ponctuation" and pos != "PONCT":
            continue
        atom = t["atome"] or "·"
        cnt[(atom, pos)][raw] += 1
        feats = traits_par_idx.get(i)
        if feats:
            cnt[(atom, pos, feats)][raw] += 1
    table = {}
    for k, c in cnt.items():
        best = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        table[k] = best
    # Complément déterministe depuis le lexique V14 pour les clés de base manquantes.
    par_cle: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
    for mot in sorted(degres_lex):
        if not mot.isalpha() or len(mot) < 2 or not _auto_tokenisable(mot):
            continue
        vec = degres_lex[mot]
        atom = ATOMES[max(range(len(ATOMES)), key=lambda i: (vec[i], -i))]
        par_cle[(atom, _pos_fr(mot))].append(mot)
    for k in sorted(par_cle):
        if k not in table and par_cle[k]:
            table[k] = par_cle[k][0]
    return dict(sorted(table.items()))


def table_serialisable(table: dict) -> dict:
    out = {}
    for k, v in sorted(table.items(), key=lambda kv: tuple(str(x) for x in kv[0])):
        cle = f"{k[0]}|{k[1]}" + (f"|{k[2]}" if len(k) > 2 and k[2] else "")
        out[cle] = v
    return out


def charger_table(chemin) -> dict:
    p = pathlib.Path(chemin)
    if not p.exists():
        raise RefusFrRSN("FR_RSN_TABLE", f"table introuvable : {p}")
    try:
        obj = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise RefusFrRSN("FR_RSN_TABLE", f"table illisible : {e}") from e
    if isinstance(obj, dict) and "table" in obj and isinstance(obj["table"], dict):
        obj = obj["table"]
    return _normaliser_table(obj)


# --------------------------------------------------------------------------- pack anglais

_INSTRUMENT_EN = None
STOPWORDS_EN = set(
    "a an the and or but nor for so yet of to in on at by with from as into over under "
    "between through during without since above below near behind across along beside "
    "beyond despite except inside toward towards until upon within is are was were be "
    "been being have has had do does did not no never this that these those i you he "
    "she it we they me him her us them my your his its our their who whom which what "
    "where when why how all any both each few more most other some such only own same "
    "than too very can could may might must shall should will would".split()
)


def _instrument_en() -> dict:
    """Lexique V14 anglais du décomposeur Panini (7 542 mots), normalisé en distributions."""
    global _INSTRUMENT_EN
    if _INSTRUMENT_EN is None:
        import contextlib
        import io
        try:
            from tools.rsn_atomes import charger_decomposeur
            with contextlib.redirect_stdout(io.StringIO()):
                decomp, graphe = charger_decomposeur()
        except Exception as e:
            raise RefusFrRSN("FR_RSN_LEXIQUE_EN", f"décomposeur Panini indisponible : {e}") from e
        brut = getattr(decomp, "lexicon_en", None)
        if not isinstance(brut, dict):
            brut = getattr(getattr(decomp, "v14_projector", None), "lexicon_en", None)
        if not isinstance(brut, dict) or not brut:
            raise RefusFrRSN("FR_RSN_LEXIQUE_EN", "lexicon_en absent du décomposeur Panini")
        degres: dict[str, tuple[float, ...]] = {}
        for mot, vec in brut.items():
            if not isinstance(mot, str) or not mot or not isinstance(vec, dict):
                continue
            vals = [0.0] * len(ATOMES)
            for a, v in vec.items():
                if a in IDX_ATOME:
                    try:
                        vals[IDX_ATOME[a]] = max(0.0, float(v))
                    except (TypeError, ValueError):
                        pass
            s = sum(vals)
            if s > 0:
                degres[mot.lower()] = tuple(x / s for x in vals)
        _INSTRUMENT_EN = {
            "degres": degres, "mots": len(degres), "graphe": str(graphe),
            "source": "Panini V14 lexicon_en (7 542 mots, décomposeur Panini/Nipada)",
        }
    return _INSTRUMENT_EN


def _est_ferme_en(pos: str, raw: str) -> bool:
    low = raw.lower().strip("’'")
    if pos in ("DET", "PREP", "PRON", "CONJ", "AUX"):
        return True
    if low in STOPWORDS_EN:
        return True
    return low in _vocabulaire_ferme("en")


def verifier_extension_lex_en(mode: str) -> str:
    if mode not in EXTENSIONS_LEX_EN:
        raise RefusFrRSN("FR_RSN_EXTENSION", f"extension lexicale anglaise inconnue : {mode!r}")
    return mode


def _info_contenu_en(jetons: list[dict], extension_lexicale: str = EXTENSION_LEX_EN_DEFAUT) -> dict:
    mode = verifier_extension_lex_en(extension_lexicale)
    inst = _instrument_en()
    degres_lex = inst["degres"]
    k = len(ATOMES)
    degsum = [0.0] * k
    nb = nb_connus = 0
    ext_morph = ext_modele = 0
    lexen = None
    modele_ridge = None
    if mode != "aucune":
        from tools import fr_rsn_lex_en as _lexen
        lexen = _lexen
        if mode == "morphologie+modele":
            modele_ridge = _lexen.modele_lexique_en()
    confs: list[float] = []
    hors: list[str] = []
    for t in jetons:
        raw = t["brut"]
        typ = t["type"]
        if typ == "ponctuation":
            t["pos"] = "PONCT"
        elif typ in ("url", "emoji"):
            t["pos"] = "SYM"
        else:
            t["pos"] = _heuristique()._pos("en", raw)[0]
        atome = "·"
        if typ == "mot":
            low = raw.lower().strip("’'")
            if len(low) >= 2 and not _est_ferme_en(t["pos"], raw):
                nb += 1
                vec = degres_lex.get(low)
                if vec is None and lexen is not None:
                    resolu = lexen.resoudre_morphologie(low, degres_lex, pos=t["pos"])
                    if resolu is not None:
                        vec = resolu[0]
                        ext_morph += 1
                    elif modele_ridge is not None:
                        pred = lexen.predire_ridge(modele_ridge, low)
                        if sum(pred) > 0:
                            vec = pred
                            ext_modele += 1
                if vec is None:
                    hors.append(low)
                else:
                    nb_connus += 1
                    for i, x in enumerate(vec):
                        degsum[i] += x
                    confs.append(_concentration(vec))
                    atome = ATOMES[max(range(k), key=lambda i: (vec[i], -i))]
        t["atome"] = atome
    if nb_connus > 0:
        tot = sum(degsum)
        degres_bruts = {a: (degsum[i] / tot if tot > 0 else 0.0)
                        for i, a in enumerate(ATOMES)}
    else:
        degres_bruts = {a: 0.0 for a in ATOMES}
    couverture = nb_connus / nb if nb else 0.0
    inconnu = 1.0 - couverture if nb else 1.0
    confiance = (sum(confs) / nb) if nb else None
    statut = {}
    for a in ATOMES:
        v = degres_bruts[a]
        if nb > 0 and v >= TAU_VRAI:
            statut[a] = "vrai"
        elif v > 0 or nb == 0 or nb_connus < nb:
            statut[a] = "inconnu"
        else:
            statut[a] = "faux"
    info = {
        "degres": {a: round(v, 6) for a, v in degres_bruts.items()},
        "confiance": round(confiance, 4) if confiance is not None else None,
        "inconnu": round(inconnu, 4), "couverture": round(couverture, 4),
        "statut_l3": statut, "contenus": nb, "connus": nb_connus, "hors": hors,
    }
    if mode != "aucune":
        info["extension"] = {
            "mode": mode, "lexique": nb_connus - ext_morph - ext_modele,
            "morphologie": ext_morph, "modele": ext_modele,
        }
    return info


def _traits_morpho_en(jetons: list[dict], i: int) -> dict:
    t = jetons[i]
    if t.get("type") != "mot" or not t.get("pos"):
        return {}
    pos = t["pos"]
    norm = t["brut"].lower().strip("’'")
    if pos in ("NOUN", "ADJ"):
        prev = ""
        for j in range(i - 1, max(-1, i - 4), -1):
            if jetons[j].get("type") == "ponctuation":
                continue
            prev = jetons[j]["brut"].lower().strip("’'")
            break
        pluriels = {"these", "those", "many", "some", "all", "both", "several", "few",
                    "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
                    "their", "our", "your", "his", "her", "its"}
        if prev in pluriels or (norm.endswith("s") and not norm.endswith(("ss", "us", "is"))):
            n = "p"
        else:
            n = "s"
        return {"n": n}
    if pos == "VERB":
        if norm.endswith("ing"):
            m = "ing"
        elif norm.endswith("ed"):
            m = "past"
        elif norm.endswith(("s", "es")):
            m = "pres3"
        elif norm.endswith(("e", "en", "y")):
            m = "pres"
        else:
            m = "autre"
        return {"m": m}
    return {}


def _morphosyntaxe_et_ponctuation_en(jetons: list[dict]) -> tuple[dict, dict]:
    ponct, ferme, traits = [], [], []
    for i, t in enumerate(jetons):
        typ = t["type"]
        if typ == "ponctuation":
            rec = {"i": i, "f": t["forme"]}
            if t["style_typ"] == "guillemets":
                rec["st"] = "g"; rec["or"] = t["orient"]
            elif t["style_typ"] == "tiret":
                rec["st"] = "t"
            ponct.append(rec)
            continue
        if typ != "mot":
            continue
        if _est_ferme_en(t["pos"], t["brut"]):
            rec = {"i": i, "f": t["forme"]}
            if t["style_apos"]:
                rec["a"] = 1
            ferme.append(rec)
        else:
            tr = _traits_morpho_en(jetons, i)
            if tr:
                rec = {"i": i}; rec.update(tr); traits.append(rec)
    return ({"version": 0, "jetons": ponct},
            {"version": 0, "ferme": ferme, "traits": traits})


def analyser_en_detaille(texte: str, extension_lexicale: str = EXTENSION_LEX_EN_DEFAUT) -> tuple[dict, dict]:
    """Analyse un document anglais complet avec le même moteur universel → (RSN, contexte)."""
    mode = verifier_extension_lex_en(extension_lexicale)
    ctx = preparer_document(texte)
    jetons = ctx["jetons"]
    info = _info_contenu_en(jetons, mode)
    atomes_counts = collections.Counter()
    ordre: list[str] = []
    niveaux: list[str] = []
    unites: list[dict] = []
    for t in jetons:
        atome = t["atome"]
        ordre.append(atome)
        if atome != "·":
            atomes_counts[atome] += 1
        niveaux.append(t["pos"])
        u = {"forme": t["forme"], "type": t["type"], "pos": t["pos"], "atome": atome}
        if t["style_typ"] == "guillemets":
            u["style_typ"] = "guillemets"; u["orient"] = t["orient"]
        elif t["style_typ"] == "tiret":
            u["style_typ"] = "tiret"
        if t["style_apos"]:
            u["style_apos"] = True
        unites.append(u)
    corps = {"atomes": dict(atomes_counts), "ordre": "".join(ordre), "niveaux": niveaux}
    ponctuation, morphosyntaxe = _morphosyntaxe_et_ponctuation_en(jetons)
    annotation = {
        "degres": info["degres"], "confiance": info["confiance"],
        "inconnu": info["inconnu"], "couverture": info["couverture"],
        "langue": "eng", "statut_l3": info["statut_l3"], "modele": VERSION_MODELE,
        "structure": _structure_rsn(ctx["lignes"], ctx["blocs"]),
        "style": ctx["style"], "ponctuation": ponctuation,
        "morphosyntaxe": morphosyntaxe, "linguistique": {"version": 0, "unites": unites},
    }
    if mode != "aucune":
        annotation["extension_lexicale"] = info["extension"]
    doc = rsn_codec.encoder(corps, annotation)
    refus = rsn_codec.verifier(doc)
    if refus:
        raise RefusFrRSN("FR_RSN_DOC", "document RSN invalide : " + ",".join(refus))
    ctx["info"] = info
    return doc, ctx


def analyser_en(texte: str, extension_lexicale: str = EXTENSION_LEX_EN_DEFAUT) -> dict:
    doc, _ = analyser_en_detaille(texte, extension_lexicale=extension_lexicale)
    return doc


def construire_table_realisation_en(texte: str, extension_lexicale: str = EXTENSION_LEX_EN_DEFAUT) -> dict:
    """Table de réalisation anglaise `(atome, POS[, traits]) → forme`, hors banc."""
    mode = verifier_extension_lex_en(extension_lexicale)
    jetons, _ = parser_document(texte)
    _info_contenu_en(jetons, mode)
    traits_par_idx = {}
    for i, t in enumerate(jetons):
        if t["type"] == "mot" and not _est_ferme_en(t["pos"], t["brut"]):
            tr = _traits_morpho_en(jetons, i)
            if tr:
                traits_par_idx[i] = _chaine_traits(tr)
    cnt: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
    for i, t in enumerate(jetons):
        raw, typ = t["brut"], t["type"]
        if not _auto_tokenisable(raw):
            continue
        pos = t["pos"] if t["pos"] else ("PONCT" if typ == "ponctuation" else "SYM")
        if typ == "mot" and _heuristique()._pos("en", raw)[0] != pos:
            continue
        if typ == "ponctuation" and pos != "PONCT":
            continue
        atom = t["atome"] or "·"
        cnt[(atom, pos)][raw] += 1
        feats = traits_par_idx.get(i)
        if feats:
            cnt[(atom, pos, feats)][raw] += 1
    table = {}
    for k, c in cnt.items():
        table[k] = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
    degres_lex = _instrument_en()["degres"]
    par_cle: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
    for mot in sorted(degres_lex):
        if not mot.isalpha() or len(mot) < 2 or not _auto_tokenisable(mot):
            continue
        vec = degres_lex[mot]
        atom = ATOMES[max(range(len(ATOMES)), key=lambda i: (vec[i], -i))]
        par_cle[(atom, _heuristique()._pos("en", mot)[0])].append(mot)
    for k in sorted(par_cle):
        if k not in table and par_cle[k]:
            table[k] = par_cle[k][0]
    return dict(sorted(table.items()))


def mesurer_en(work: pathlib.Path | None = None, extension_lexicale: str = EXTENSION_LEX_EN_DEFAUT) -> dict:
    """Banc fr-rsn/1 avec le pack anglais sur les documents complets anglais."""
    mode_ext = verifier_extension_lex_en(extension_lexicale)
    chemin_train = RACINE / DOC_ENTRAINEMENT_EN
    if not chemin_train.exists():
        raise RefusFrRSN("FR_RSN_TRAIN", f"document d'entraînement anglais introuvable : {chemin_train}")
    texte_train = chemin_train.read_text(encoding="utf-8")
    inst = _instrument_en()
    t0 = time.perf_counter()
    table = construire_table_realisation_en(texte_train, extension_lexicale=mode_ext)
    t_table = time.perf_counter() - t0
    if work is not None:
        work.mkdir(parents=True, exist_ok=True)
        _ecrire_json_strict(work / "table-realisation-en.json",
                            {"schema": "fr-rsn.table-realisation", "version": 2,
                             "langue": "eng", "table": table_serialisable(table)})
    docs_res = []
    chunks_style: list[tuple[str, str]] = []
    for doc_id, rel, genre in DOCS_BANC_EN:
        chemin = RACINE / rel
        if not chemin.exists():
            raise RefusFrRSN("FR_RSN_CORPUS", f"document anglais introuvable : {chemin}")
        texte = chemin.read_text(encoding="utf-8")
        st = _stats_texte(texte)
        t0 = time.perf_counter()
        doc, ctx = analyser_en_detaille(texte, extension_lexicale=mode_ext)
        dt_analyse = time.perf_counter() - t0
        brut = json.dumps(doc, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False).encode("utf-8")
        t0 = time.perf_counter()
        blob = encoder_compact(doc)
        dt_enc = time.perf_counter() - t0
        doc_dec = decoder_compact(blob)
        verif = rsn_codec.verifier(doc)
        if work is not None:
            _ecrire_json_strict(work / f"{doc_id}.rsn.json", doc)
            (work / f"{doc_id}.frrsn").write_bytes(blob)
        m_complet = mesurer_rejeu(texte, realiser_fr(doc, "complet"), doc,
                                  analyser_en(realiser_fr(doc, "complet"), extension_lexicale=mode_ext))
        m_complet["determinisme_rsn"] = (analyser_en(realiser_fr(doc, "complet"), extension_lexicale=mode_ext) == doc)
        ablations = {}
        for mode in ("sans_style", "sans_structure"):
            o = realiser_fr(doc, mode)
            d_o = analyser_en(o, extension_lexicale=mode_ext)
            ablations[mode] = mesurer_rejeu(texte, o, doc, d_o)
        for mode in ("semantique", "semantique_nu"):
            o = realiser_fr(doc, mode, table=table)
            d_o = analyser_en(o, extension_lexicale=mode_ext)
            ablations[mode] = mesurer_rejeu(texte, o, doc, d_o)
        texte_mel = _blocs_melanges(texte, graine=20261221)
        doc_mel, _ = analyser_en_detaille(texte_mel, extension_lexicale=mode_ext)
        out_mel = realiser_fr(doc_mel, "complet")
        mel_orig = mesurer_rejeu(texte, out_mel, doc, doc_mel)
        mel = {
            "auto_identique": out_mel == texte_mel,
            "rsn_valide": rsn_codec.verifier(doc_mel) == [],
            "hash_different_original": doc_mel.get("sha256") != doc.get("sha256"),
            "chrf_vs_original": mel_orig["chrf"],
            "lignes_exactes_vs_original": mel_orig["lignes_exactes"],
            "structure_lignes_identique_vs_original": mel_orig["structure_lignes_identique"],
            "accord_atomes_vs_original": mel_orig["accord_atomes"],
        }
        blocs = ctx["blocs"]
        types = collections.Counter(b["type"] for b in blocs)
        docs_res.append({
            "id": doc_id, "chemin": rel, "genre": genre, "source": st,
            "rsn": {
                "octets": len(brut), "ratio_json_source": round(len(brut) / max(1, st["octets"]), 3),
                "octets_compact": len(blob), "ratio_compact_source": round(len(blob) / max(1, st["octets"]), 4),
                "sha256_canonique": hashlib.sha256(brut).hexdigest(),
                "refus": verif, "jetons_corps": len(doc["corps"]["ordre"]),
                "atomes": doc["corps"]["atomes"], "blocs": len(blocs),
                "blocs_types": dict(sorted(types.items())),
                "couverture": doc["annotation"]["couverture"],
                "inconnu": doc["annotation"]["inconnu"],
                "confiance": doc["annotation"]["confiance"],
                "statut_l3": {k: sum(1 for v in doc["annotation"]["statut_l3"].values() if v == k)
                              for k in ("vrai", "inconnu", "faux")},
                "style_degres": doc["annotation"]["style"]["degres"],
                "style_traits": doc["annotation"]["style"]["traits"],
                "couches": {
                    "ponctuation": len(doc["annotation"]["ponctuation"]["jetons"]),
                    "ferme": len(doc["annotation"]["morphosyntaxe"]["ferme"]),
                    "traits": len(doc["annotation"]["morphosyntaxe"]["traits"]),
                },
                "features": ctx["features"],
                **({"extension_lexicale": doc["annotation"].get("extension_lexicale")}
                   if mode_ext != "aucune" else {}),
            },
            "codec": {"decode_identique": doc_dec == doc,
                      "determinisme": encoder_compact(doc) == blob,
                      "duree_encodage_ms": round(dt_enc * 1000, 3)},
            "cout_ms": {"analyse": round(dt_analyse * 1000, 3)},
            "rejeu": {"complet": m_complet, "ablations": ablations,
                      "controles": {"blocs_melanges": mel}},
        })
        for ch in _chunks_document(texte, 8):
            chunks_style.append((doc_id, ch))

    def moyenne(vals):
        vals = [v for v in vals if isinstance(v, (int, float))]
        return round(sum(vals) / len(vals), 4) if vals else None

    agr = {
        "documents": len(docs_res),
        "rsn_valides": sum(1 for d in docs_res if d["rsn"]["refus"] == []),
        "decode_compact_identique": sum(1 for d in docs_res if d["codec"]["decode_identique"]),
        "complet_exact": sum(1 for d in docs_res if d["rejeu"]["complet"]["texte_exact"]),
        "chrf_complet_macro": moyenne([d["rejeu"]["complet"]["chrf"] for d in docs_res]),
        "chrf_sans_style_macro": moyenne([d["rejeu"]["ablations"]["sans_style"]["chrf"] for d in docs_res]),
        "chrf_sans_structure_macro": moyenne([d["rejeu"]["ablations"]["sans_structure"]["chrf"] for d in docs_res]),
        "chrf_semantique_macro": moyenne([d["rejeu"]["ablations"]["semantique"]["chrf"] for d in docs_res]),
        "chrf_semantique_nu_macro": moyenne([d["rejeu"]["ablations"]["semantique_nu"]["chrf"] for d in docs_res]),
        "structure_lignes_complet": sum(1 for d in docs_res if d["rejeu"]["complet"]["structure_lignes_identique"]),
        "structure_lignes_semantique": sum(1 for d in docs_res if d["rejeu"]["ablations"]["semantique"]["structure_lignes_identique"]),
        "miroir_hash_complet": sum(1 for d in docs_res if d["rejeu"]["complet"]["hash_identique"]),
        "miroir_hash_semantique": sum(1 for d in docs_res if d["rejeu"]["ablations"]["semantique"]["hash_identique"]),
        "temps_analyse_total_ms": round(sum(d["cout_ms"]["analyse"] for d in docs_res), 3),
    }
    probe = sonde_style(chunks_style)
    lignes_train = {l.strip() for l in texte_train.splitlines() if len(l.strip()) >= 40}
    chevauchements = {}
    for doc_id, rel, _ in DOCS_BANC_EN:
        ls = {l.strip() for l in (RACINE / rel).read_text(encoding="utf-8").splitlines()
              if len(l.strip()) >= 40}
        chevauchements[doc_id] = len(ls & lignes_train)
    return {
        "schema": "drave.fr-rsn-en", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "modele": VERSION_MODELE, "langue": "eng", "pack": "en",
        "dispositif": {
            "principe": "même moteur universel structure/style + pack anglais (POS en, lexique V14 "
                        "anglais Panini, morphosyntaxe/traits en) ; fr → RSN → fr sur documents complets.",
            "commande": "python3 tools/fr_rsn.py --mesurer-en --json reports/fr-rsn-en.json --work work/fr-rsn-en",
            "lexique_en": {"source": inst["source"], "mots": inst["mots"], "graphe": inst["graphe"]},
            "entrainement_table": {
                "chemin": DOC_ENTRAINEMENT_EN,
                "octets": len(texte_train.encode("utf-8")),
                "sha256": _sha256_texte(texte_train),
                "duree_ms": round(t_table * 1000, 3), "entrees": len(table),
                "chevauchement_lignes_longues_avec_banc": chevauchements,
            },
            "table_realisation": table_serialisable(table),
            **({"extension_lexicale": mode_ext} if mode_ext != "aucune" else {}),
        },
        "documents": docs_res, "agregat": agr, "sonde_style": probe,
        "limites": [
            "Pack anglais : POS heuristique `_pos('en')`, lexique V14 Panini de 7 542 mots (couverture partielle) ; "
            "aucun lexique français n'est utilisé.",
            "Trois documents anglais (UDHR, Alice, Roméo), un par genre ; pas de gold humain structure/style.",
            "Le mode complet reste réversible par construction ; le mode sémantique lit ponctuation et "
            "morphosyntaxe fermée anglaises en annotation, sans formes de mots de contenu.",
            "Le lexique V14 anglais est externe au dépôt (Panini) et chargé une fois ; le modèle ne l'embarque pas.",
        ],
    }


# --------------------------------------------------------------------------- codec compact RSN

MAGIE_COMPACT = b"FRRSNC1"       # 7 octets
VERSION_COMPACT = 1              # 1 octet
ENTETE_COMPACT = len(MAGIE_COMPACT) + 1 + 32   # magie + version + sha256 du JSON canonique


def encoder_compact(doc: dict, preset: int = 6) -> bytes:
    """Encode un document RSN fr-RSN en conteneur compact autonome.

    Format : `MAGIE (7) || version (1) || sha256(JSON canonique) (32) || LZMA(JSON)`.
    Le JSON canonique est `sort_keys=True, separators=(",", ":"), allow_nan=False` ;
    LZMA est déterministe (preset 6 par défaut). Le document est vérifié par
    `rsn_codec.verifier` avant encodage.
    """
    if not isinstance(doc, dict):
        raise RefusFrRSN("FR_RSN_DOC", "document RSN attendu")
    refus = rsn_codec.verifier(doc)
    if refus:
        raise RefusFrRSN("FR_RSN_DOC", ",".join(refus))
    try:
        brut = json.dumps(doc, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False).encode("utf-8")
    except (TypeError, ValueError) as e:
        raise RefusFrRSN("FR_RSN_JSON", f"JSON impossible : {e}") from e
    empreinte = hashlib.sha256(brut).digest()
    charge = lzma.compress(brut, preset=preset)
    return MAGIE_COMPACT + bytes([VERSION_COMPACT]) + empreinte + charge


def decoder_compact(blob: bytes) -> dict:
    """Décode un conteneur compact fr-RSN, vérifie empreinte, JSON et RSN ; refuse sinon."""
    if not isinstance(blob, (bytes, bytearray)):
        raise RefusFrRSN("FR_RSN_COMPACT_MAGIC", "conteneur compact attendu (octets)")
    blob = bytes(blob)
    if len(blob) < ENTETE_COMPACT or not blob.startswith(MAGIE_COMPACT):
        raise RefusFrRSN("FR_RSN_COMPACT_MAGIC", "magie fr-RSN absente ou conteneur tronqué")
    version = blob[len(MAGIE_COMPACT)]
    if version != VERSION_COMPACT:
        raise RefusFrRSN("FR_RSN_COMPACT_VERSION", f"version compacte inconnue : {version}")
    empreinte = blob[len(MAGIE_COMPACT) + 1:ENTETE_COMPACT]
    charge = blob[ENTETE_COMPACT:]
    try:
        brut = lzma.decompress(charge)
    except lzma.LZMAError as e:
        raise RefusFrRSN("FR_RSN_COMPACT_LZMA", f"flux LZMA illisible : {e}") from e
    if hashlib.sha256(brut).digest() != empreinte:
        raise RefusFrRSN("FR_RSN_COMPACT_SHA256", "empreinte du JSON canonique différente")

    def _refuse(x):
        raise RefusFrRSN("FR_RSN_COMPACT_JSON", f"constante JSON non standard : {x!r}")

    try:
        doc = json.loads(brut.decode("utf-8"), parse_constant=_refuse)
    except RefusFrRSN:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        raise RefusFrRSN("FR_RSN_COMPACT_JSON", f"JSON illisible : {e}") from e
    if not isinstance(doc, dict):
        raise RefusFrRSN("FR_RSN_COMPACT_JSON", "document JSON non objet")
    refus = rsn_codec.verifier(doc)
    if refus:
        raise RefusFrRSN("FR_RSN_DOC", ",".join(refus))
    return doc


def mesurer_codec(work: pathlib.Path | None = None) -> dict:
    """Banc du codec compact sur les 4 documents du banc fr-RSN."""
    docs_res = []
    for doc_id, rel, genre in DOCS_BANC:
        chemin = pathlib.Path(rel)
        if not chemin.is_absolute():
            chemin = RACINE / chemin
        texte = chemin.read_text(encoding="utf-8")
        doc, _ = analyser_fr_detaille(texte)
        brut = json.dumps(doc, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False).encode("utf-8")
        t0 = time.perf_counter()
        blob = encoder_compact(doc)
        t_enc = time.perf_counter() - t0
        t0 = time.perf_counter()
        doc2 = decoder_compact(blob)
        t_dec = time.perf_counter() - t0
        blob2 = encoder_compact(doc)
        corruption = {}
        for nom, modif in (
            ("magie", lambda b: b"X" + b[1:]),
            ("version", lambda b: b[:len(MAGIE_COMPACT)] + bytes([99]) + b[len(MAGIE_COMPACT) + 1:]),
            ("empreinte", lambda b: b[:ENTETE_COMPACT - 1] + bytes([b[ENTETE_COMPACT - 1] ^ 1]) + b[ENTETE_COMPACT:]),
            ("charge", lambda b: b[:-1] + bytes([b[-1] ^ 1])),
            ("tronque", lambda b: b[:ENTETE_COMPACT - 5]),
        ):
            try:
                decoder_compact(modif(blob))
                corruption[nom] = "accepté!"
            except RefusFrRSN as e:
                corruption[nom] = e.code
        # JSON valide mais RSN invalide, avec empreinte recalculée
        faux = b'{"format":"RSN","version":0}'
        faux_blob = (MAGIE_COMPACT + bytes([VERSION_COMPACT])
                     + hashlib.sha256(faux).digest() + lzma.compress(faux, preset=6))
        try:
            decoder_compact(faux_blob)
            corruption["rsn_invalide"] = "accepté!"
        except RefusFrRSN as e:
            corruption["rsn_invalide"] = e.code
        if work is not None:
            work.mkdir(parents=True, exist_ok=True)
            (work / f"{doc_id}.frrsn").write_bytes(blob)
        docs_res.append({
            "id": doc_id, "chemin": rel, "genre": genre,
            "octets_source": len(texte.encode("utf-8")),
            "octets_json_compact": len(brut),
            "octets_compact": len(blob),
            "ratio_compact_json": round(len(blob) / max(1, len(brut)), 4),
            "ratio_compact_source": round(len(blob) / max(1, len(texte.encode("utf-8"))), 4),
            "reduction_vs_json": round(len(brut) / max(1, len(blob)), 2),
            "sha256_source": _sha256_texte(texte),
            "sha256_json_compact": hashlib.sha256(brut).hexdigest(),
            "sha256_compact": hashlib.sha256(blob).hexdigest(),
            "decode_identique": doc2 == doc,
            "rsn_valide": rsn_codec.verifier(doc2) == [],
            "determinisme_octets": blob == blob2,
            "duree_encodage_ms": round(t_enc * 1000, 3),
            "duree_decodage_ms": round(t_dec * 1000, 3),
            "refus_corruption": corruption,
        })
    total_src = sum(d["octets_source"] for d in docs_res)
    total_json = sum(d["octets_json_compact"] for d in docs_res)
    total_cmp = sum(d["octets_compact"] for d in docs_res)
    return {
        "schema": "drave.fr-rsn-compact", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "modele": VERSION_MODELE,
        "format": {
            "magie": MAGIE_COMPACT.decode("ascii"), "version": VERSION_COMPACT,
            "entete_octets": ENTETE_COMPACT, "compression": "LZMA preset 6 (stdlib)",
            "checksum": "sha256 du JSON canonique (integrite, pas signature)",
            "json_canonique": "sort_keys=True, separators=(',', ':'), allow_nan=False",
        },
        "documents": docs_res,
        "agregat": {
            "documents": len(docs_res),
            "decode_identique": sum(1 for d in docs_res if d["decode_identique"]),
            "rsn_valides": sum(1 for d in docs_res if d["rsn_valide"]),
            "determinisme_octets": sum(1 for d in docs_res if d["determinisme_octets"]),
            "octets_source": total_src,
            "octets_json_compact": total_json,
            "octets_compact": total_cmp,
            "ratio_compact_source": round(total_cmp / max(1, total_src), 4),
            "ratio_compact_json": round(total_cmp / max(1, total_json), 4),
            "reduction_vs_json": round(total_json / max(1, total_cmp), 2),
            "duree_encodage_total_ms": round(sum(d["duree_encodage_ms"] for d in docs_res), 3),
            "duree_decodage_total_ms": round(sum(d["duree_decodage_ms"] for d in docs_res), 3),
        },
        "limites": [
            "Conteneur de stockage/transport, pas un codec sémantique : le JSON canonique reste la forme analysable.",
            "Le sha256 est une intégrité, pas une signature : un attaquant qui réécrit le JSON et l'empreinte peut fabriquer un autre conteneur cohérent.",
            "LZMA preset 6 est un choix (taille/latence) ; la latence CPU est mesurée sur ce banc, pas sur un téléphone.",
            "Quatre documents français seulement ; le codec ne réduit pas la charge d'analyse."
        ],
    }


# --------------------------------------------------------------------------- métriques et banc


def _sha256_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def _lignes_avec_fin(texte: str) -> list[str]:
    return texte.splitlines(keepends=True) if texte else []


def signature_structure(doc: dict):
    if not isinstance(doc, dict):
        return None
    ann = doc.get("annotation") or {}
    struct = ann.get("structure") if isinstance(ann, dict) else None
    if not isinstance(struct, dict):
        return None
    lignes = struct.get("lignes") or []
    blocs = struct.get("blocs") or []
    try:
        sig_lignes = tuple(
            (len(l.get("jetons", [])), l.get("fin", ""), int(l.get("indent", 0) or 0))
            for l in lignes
        )
        sig_blocs = tuple((b.get("debut"), b.get("fin"), b.get("type")) for b in blocs)
    except Exception:
        return None
    return {"lignes": sig_lignes, "blocs": sig_blocs}


def _ecart_degres(a: dict, b: dict) -> float | None:
    if not isinstance(a, dict) or not isinstance(b, dict):
        return None
    cles = sorted(set(a) | set(b))
    if not cles:
        return 0.0
    vals = []
    for k in cles:
        va, vb = a.get(k, 0.0), b.get(k, 0.0)
        if not isinstance(va, (int, float)) or not isinstance(vb, (int, float)):
            return None
        vals.append(abs(float(va) - float(vb)))
    return round(max(vals), 6)


def _style_de(doc: dict) -> tuple[dict, dict]:
    ann = doc.get("annotation") if isinstance(doc, dict) else None
    style = ann.get("style") if isinstance(ann, dict) else None
    if not isinstance(style, dict):
        return {}, {}
    return style.get("degres") or {}, style.get("traits") or {}


def comparer_rsn(doc_ref: dict, doc_out: dict) -> dict:
    """Miroir RSN : la sortie ré-analysée garde-t-elle le corps et l'annotation ?"""
    if not isinstance(doc_ref, dict) or not isinstance(doc_out, dict):
        return {"refus": ["FR_RSN_DOC"]}
    refus = rsn_codec.verifier(doc_out)
    cr = doc_ref.get("corps") or {}
    co = doc_out.get("corps") or {}
    or_, oo = cr.get("ordre", ""), co.get("ordre", "")
    nr, no = cr.get("niveaux", []), co.get("niveaux", [])
    if len(or_) == len(oo) and oo:
        accord_atomes = sum(1 for a, b in zip(or_, oo) if a == b) / len(or_)
    elif len(or_) == len(oo) == 0:
        accord_atomes = 1.0
    else:
        accord_atomes = 0.0
    if len(nr) == len(no) and no:
        accord_pos = sum(1 for a, b in zip(nr, no) if a == b) / len(nr)
    elif len(nr) == len(no) == 0:
        accord_pos = 1.0
    else:
        accord_pos = 0.0
    ar = doc_ref.get("annotation") or {}
    ao = doc_out.get("annotation") or {}
    deg_ecart = _ecart_degres(ar.get("degres"), ao.get("degres"))
    sig_r = signature_structure(doc_ref)
    sig_o = signature_structure(doc_out)
    lignes_ok = bool(sig_r and sig_o and sig_r["lignes"] == sig_o["lignes"])
    blocs_ok = bool(sig_r and sig_o and sig_r["blocs"] == sig_o["blocs"])
    style_r, traits_r = _style_de(doc_ref)
    style_o, traits_o = _style_de(doc_out)
    return {
        "refus": refus,
        "hash_identique": doc_ref.get("sha256") == doc_out.get("sha256"),
        "corps_identique": (
            cr.get("atomes") == co.get("atomes") and or_ == oo and nr == no
        ),
        "accord_atomes": round(accord_atomes, 6),
        "accord_pos": round(accord_pos, 6),
        "degres_ecart_max": deg_ecart,
        "couverture_recon": ao.get("couverture"),
        "inconnu_recon": ao.get("inconnu"),
        "statut_vrai_recon": sum(1 for v in (ao.get("statut_l3") or {}).values() if v == "vrai"),
        "structure_lignes_identique": lignes_ok,
        "blocs_signature_identique": blocs_ok,
        "structure_signature_identique": bool(lignes_ok and blocs_ok),
        "style_ecart_max": _ecart_degres(style_r, style_o),
        "traits_style_identiques": traits_r == traits_o,
    }


def _lignes_exactes(a: str, b: str) -> float:
    la, lb = _lignes_avec_fin(a), _lignes_avec_fin(b)
    if not la and not lb:
        return 1.0
    n = max(len(la), len(lb))
    return sum(1 for i in range(min(len(la), len(lb))) if la[i] == lb[i]) / n


def mesurer_rejeu(texte_ref: str, texte_out: str, doc_ref: dict, doc_out: dict) -> dict:
    """Métriques surface + structure + style + miroir RSN pour un aller-retour."""
    m = {
        "octets_sortie": len(texte_out.encode("utf-8")),
        "chrf": round(chrf(texte_out, texte_ref), 4),
        "texte_exact": texte_out == texte_ref,
        "lignes_exactes": round(_lignes_exactes(texte_ref, texte_out), 6),
    }
    m.update(comparer_rsn(doc_ref, doc_out))
    return m


def _stats_texte(texte: str) -> dict:
    lignes = _lignes_avec_fin(texte)
    return {
        "octets": len(texte.encode("utf-8")),
        "caracteres": len(texte),
        "lignes": len(lignes),
        "jetons": len(decouper_jetons(texte)),
        "sha256": _sha256_texte(texte),
    }


def melanger_lignes_texte(texte: str, graine: int = 20261221) -> str:
    """Contrôle négatif : mélange déterministe des lignes du document source."""
    lignes = _lignes_avec_fin(texte)
    rng = random.Random(graine)
    rng.shuffle(lignes)
    return "".join(lignes)


def _blocs_melanges(texte: str, graine: int = 20261221) -> str:
    """Mélange déterministe des paquets de lignes non vides (contrôle d'ordre)."""
    lignes = _lignes_avec_fin(texte)
    if not lignes:
        return texte
    if not any(lb.strip() == "" for lb in lignes):
        # Document sans ligne vide (ex. suite d'articles) : chaque ligne est un bloc.
        paquets = [lb for lb in lignes if lb.strip() != ""]
        rng = random.Random(graine)
        rng.shuffle(paquets)
        return "".join(paquets)
    paquets: list[list[str]] = []
    vides: list[str] = []
    cur: list[str] = []
    for lb in lignes:
        if lb.strip() == "":
            if cur:
                paquets.append(cur)
                cur = []
            vides.append(lb)
        else:
            cur.append(lb)
    if cur:
        paquets.append(cur)
    rng = random.Random(graine)
    rng.shuffle(paquets)
    out = []
    for i, p in enumerate(paquets):
        out.extend(p)
        if i < len(paquets) - 1 and vides:
            out.append(vides[i % len(vides)])
    return "".join(out)


def _style_vecteur(texte: str) -> tuple[list[float], dict]:
    uni = analyser_structure_style(texte)
    deg = uni["style"]["degres"]
    return [float(deg.get(k, 0.0)) for k in DIMENSIONS_STYLE], uni


def _centroide(vecteurs: list[list[float]]) -> list[float]:
    if not vecteurs:
        return [0.0] * len(DIMENSIONS_STYLE)
    return [sum(v[i] for v in vecteurs) / len(vecteurs) for i in range(len(DIMENSIONS_STYLE))]


def _predire(vec: list[float], centroides: dict) -> str:
    return min(centroides, key=lambda lab: (
        sum((vec[i] - centroides[lab][i]) ** 2 for i in range(len(vec))),
        lab,
    ))


def sonde_style(chunks: list[tuple[str, str]], permutations: int = 200,
                graine: int = 20261221) -> dict:
    """Sonde fermée : les degrés de style universels séparent-ils les documents ?

    `chunks` = liste [(document_id, texte_du_chunk)]. Validation croisée
    **leave-one-out** : le centroïde de chaque document est recalculé sans le chunk
    testé. Contrôle : les étiquettes d'entraînement de tous les chunks sont
    permutées `permutations` fois ; `p = (1 + #{nul ≥ observé}) / (1 + tirages)`.
    """
    par_chunk = []
    for nom, texte in chunks:
        vec, uni = _style_vecteur(texte)
        par_chunk.append({"doc": nom, "vec": vec, "style": uni["style"]["degres"]})
    labels = sorted({c["doc"] for c in par_chunk})

    def justesse_loo(etiquettes: list[str] | None = None) -> float:
        ok = 0
        for i, c in enumerate(par_chunk):
            autres = [j for j in range(len(par_chunk)) if j != i]
            cents = {}
            for lab in labels:
                vs = [par_chunk[j]["vec"] for j in autres
                      if (etiquettes[j] if etiquettes is not None else par_chunk[j]["doc"]) == lab]
                cents[lab] = _centroide(vs) if vs else [0.0] * len(DIMENSIONS_STYLE)
            if _predire(c["vec"], cents) == c["doc"]:
                ok += 1
        return ok / len(par_chunk) if par_chunk else 0.0

    acc = justesse_loo()
    rng = random.Random(graine)
    labels_vrais = [c["doc"] for c in par_chunk]
    nulls = []
    for _ in range(permutations):
        perm = labels_vrais[:]
        rng.shuffle(perm)
        nulls.append(justesse_loo(perm))
    moyenne = sum(nulls) / len(nulls) if nulls else 0.0
    sd = (math.sqrt(sum((x - moyenne) ** 2 for x in nulls) / len(nulls))
          if nulls else 0.0)
    p = (1 + sum(1 for x in nulls if x >= acc)) / (1 + len(nulls))
    return {
        "methode": "leave-one-out par chunk (centroïde recalculé sans le chunk testé)",
        "chunks": len(par_chunk), "classes": labels,
        "justesse": round(acc, 4), "nul_moyen": round(moyenne, 4),
        "nul_sd": round(sd, 4), "nul_max": round(max(nulls), 4) if nulls else None,
        "p": round(p, 4), "permutations": permutations,
        "chance": round(1.0 / max(1, len(labels)), 4),
    }

def _chunks_document(texte: str, n_chunks: int = 6) -> list[str]:
    lignes = _lignes_avec_fin(texte)
    if not lignes:
        return [""] * n_chunks
    bornes = [round(i * len(lignes) / n_chunks) for i in range(n_chunks + 1)]
    out = []
    for i in range(n_chunks):
        out.append("".join(lignes[bornes[i]:bornes[i + 1]]))
    return out


def _ecrire_json_strict(chemin: pathlib.Path, objet) -> str:
    texte = json.dumps(objet, ensure_ascii=False, indent=1, allow_nan=False) + "\n"

    def _refuse(x):
        raise ValueError(f"constante JSON non standard : {x!r}")

    json.loads(texte, parse_constant=_refuse)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")
    return texte


def mesurer(work: pathlib.Path | None = None, docs=None, doc_entrainement=None,
            extension_lexicale_fr: str = EXTENSION_LEX_FR_DEFAUT) -> dict:
    """Banc complet fr-RSN : documents, ablations, contrôles, sonde et portabilité."""
    mode_fr = verifier_extension_lex_fr(extension_lexicale_fr)
    docs = list(docs or DOCS_BANC)
    chemin_train = pathlib.Path(doc_entrainement or (RACINE / DOC_ENTRAINEMENT))
    if not chemin_train.is_absolute():
        chemin_train = RACINE / chemin_train
    if not chemin_train.exists():
        raise RefusFrRSN("FR_RSN_TRAIN", f"document d'entraînement introuvable : {chemin_train}")
    texte_train = chemin_train.read_text(encoding="utf-8")
    t0 = time.perf_counter()
    table = construire_table_realisation(texte_train, extension_lexicale_fr=mode_fr)
    t_table = time.perf_counter() - t0
    inst = _instrument()
    if work is not None:
        work.mkdir(parents=True, exist_ok=True)
        _ecrire_json_strict(work / "table-realisation.json",
                            {"schema": "fr-rsn.table-realisation", "version": 1,
                             "table": table_serialisable(table)})

    docs_res = []
    style_chunks: list[tuple[str, str]] = []
    for doc_id, rel, genre in docs:
        chemin = pathlib.Path(rel)
        if not chemin.is_absolute():
            chemin = RACINE / chemin
        if not chemin.exists():
            raise RefusFrRSN("FR_RSN_CORPUS", f"document du banc introuvable : {chemin}")
        texte = chemin.read_text(encoding="utf-8")
        st = _stats_texte(texte)
        t0 = time.perf_counter()
        doc, ctx = analyser_fr_detaille(texte, extension_lexicale_fr=mode_fr)
        dt_analyse = time.perf_counter() - t0
        t_rsn = len(json.dumps(doc, ensure_ascii=False, sort_keys=True,
                               separators=(",", ":")).encode("utf-8"))
        verif = rsn_codec.verifier(doc)
        if work is not None:
            _ecrire_json_strict(work / f"{doc_id}.rsn.json", doc)
        # réalisation complète et miroir
        t0 = time.perf_counter()
        out = realiser_fr(doc, "complet")
        dt_real = time.perf_counter() - t0
        doc_out = analyser_fr(out, extension_lexicale_fr=mode_fr)
        m_complet = mesurer_rejeu(texte, out, doc, doc_out)
        m_complet["determinisme_rsn"] = (doc_out == doc)
        # ablations
        ablations = {}
        for mode in ("sans_style", "sans_structure"):
            t0 = time.perf_counter()
            o = realiser_fr(doc, mode)
            dt = time.perf_counter() - t0
            d_o = analyser_fr(o, extension_lexicale_fr=mode_fr)
            mm = mesurer_rejeu(texte, o, doc, d_o)
            mm["duree_ms"] = round(dt * 1000, 3)
            ablations[mode] = mm
        # modes sémantiques : sans formes de contenu
        for mode_sem in ("semantique", "semantique_nu"):
            t0 = time.perf_counter()
            o_sem = realiser_fr(doc, mode_sem, table=table)
            dt_sem = time.perf_counter() - t0
            d_sem = analyser_fr(o_sem, extension_lexicale_fr=mode_fr)
            m_sem = mesurer_rejeu(texte, o_sem, doc, d_sem)
            m_sem["duree_ms"] = round(dt_sem * 1000, 3)
            ablations[mode_sem] = m_sem
        # contrôles
        copie = {"chrf": 100.0, "texte_exact": True, "lignes_exactes": 1.0,
                 "structure_signature_identique": True, "role": "plafond trivial (identité)"}
        vide = {"chrf": 0.0, "texte_exact": False, "lignes_exactes": 0.0,
                "structure_signature_identique": False, "role": "sortie vide"}
        texte_mel = _blocs_melanges(texte, graine=20261221)
        doc_mel = analyser_fr(texte_mel, extension_lexicale_fr=mode_fr)
        out_mel = realiser_fr(doc_mel, "complet")
        mel = {
            "auto_identique": out_mel == texte_mel,
            "rsn_valide": rsn_codec.verifier(doc_mel) == [],
            "hash_different_original": doc_mel.get("sha256") != doc.get("sha256"),
        }
        mel_orig = mesurer_rejeu(texte, out_mel, doc, doc_mel)
        mel.update({
            "chrf_vs_original": mel_orig["chrf"],
            "lignes_exactes_vs_original": mel_orig["lignes_exactes"],
            "structure_lignes_identique_vs_original": mel_orig["structure_lignes_identique"],
            "blocs_signature_identique_vs_original": mel_orig["blocs_signature_identique"],
            "accord_atomes_vs_original": mel_orig["accord_atomes"],
        })
        # distribution des blocs
        blocs = ctx["blocs"]
        types = collections.Counter(b["type"] for b in blocs)
        lignes_types = collections.Counter()
        for b in blocs:
            lignes_types[b["type"]] += b["n_lignes"]
        deg_style = doc["annotation"]["style"]["degres"]
        traits = doc["annotation"]["style"]["traits"]
        doc_res = {
            "id": doc_id, "chemin": rel, "genre": genre, "source": st,
            "rsn": {
                "octets": t_rsn, "ratio_rsn_source": round(t_rsn / max(1, st["octets"]), 3),
                "sha256_canonique": _sha256_texte(json.dumps(
                    doc, ensure_ascii=False, sort_keys=True, separators=(",", ":"))),
                "refus": verif, "jetons_corps": len(doc["corps"]["ordre"]),
                "atomes": doc["corps"]["atomes"], "blocs": len(blocs),
                "blocs_types": dict(sorted(types.items())),
                "lignes_par_type": {k: int(v) for k, v in sorted(lignes_types.items())},
                "couverture": doc["annotation"]["couverture"],
                "inconnu": doc["annotation"]["inconnu"],
                "confiance": doc["annotation"]["confiance"],
                "statut_l3": {
                    k: sum(1 for v in doc["annotation"]["statut_l3"].values() if v == k)
                    for k in ("vrai", "inconnu", "faux")
                },
                "style_degres": deg_style, "style_traits": traits,
                "couches": {
                    "ponctuation": len((doc["annotation"].get("ponctuation") or {}).get("jetons", [])),
                    "ferme": len((doc["annotation"].get("morphosyntaxe") or {}).get("ferme", [])),
                    "traits": len((doc["annotation"].get("morphosyntaxe") or {}).get("traits", [])),
                },
                "features": ctx["features"],
                **({"extension_lexicale_fr": doc["annotation"].get("extension_lexicale_fr")}
                   if mode_fr != "aucune" else {}),
            },
            "cout_ms": {"analyse": round(dt_analyse * 1000, 3),
                         "realisation_complet": round(dt_real * 1000, 3)},
            "rejeu": {"complet": m_complet, "ablations": ablations,
                      "controles": {"copie_source": copie, "sortie_vide": vide,
                                    "blocs_melanges": mel}},
        }
        docs_res.append(doc_res)
        for i, ch in enumerate(_chunks_document(texte, 8)):
            style_chunks.append((doc_id, ch))

    # agrégats macro
    def moyenne(vals):
        vals = [v for v in vals if isinstance(v, (int, float))]
        return round(sum(vals) / len(vals), 4) if vals else None

    agr = {
        "chrf_complet_macro": moyenne([d["rejeu"]["complet"]["chrf"] for d in docs_res]),
        "chrf_sans_style_macro": moyenne([d["rejeu"]["ablations"]["sans_style"]["chrf"] for d in docs_res]),
        "chrf_sans_structure_macro": moyenne([d["rejeu"]["ablations"]["sans_structure"]["chrf"] for d in docs_res]),
        "chrf_semantique_macro": moyenne([d["rejeu"]["ablations"]["semantique"]["chrf"] for d in docs_res]),
        "chrf_semantique_nu_macro": moyenne([d["rejeu"]["ablations"]["semantique_nu"]["chrf"] for d in docs_res]),
        "texte_exact_complet": sum(1 for d in docs_res if d["rejeu"]["complet"]["texte_exact"]),
        "documents": len(docs_res),
        "rsn_valides": sum(1 for d in docs_res if d["rsn"]["refus"] == []),
        "structure_lignes_complet": sum(
            1 for d in docs_res if d["rejeu"]["complet"]["structure_lignes_identique"]),
        "structure_lignes_sans_style": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["sans_style"]["structure_lignes_identique"]),
        "structure_lignes_sans_structure": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["sans_structure"]["structure_lignes_identique"]),
        "structure_lignes_semantique": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["semantique"]["structure_lignes_identique"]),
        "structure_lignes_semantique_nu": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["semantique_nu"]["structure_lignes_identique"]),
        "blocs_signature_complet": sum(
            1 for d in docs_res if d["rejeu"]["complet"]["blocs_signature_identique"]),
        "blocs_signature_semantique": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["semantique"]["blocs_signature_identique"]),
        "blocs_signature_semantique_nu": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["semantique_nu"]["blocs_signature_identique"]),
        "miroir_hash_semantique": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["semantique"]["hash_identique"]),
        "miroir_hash_semantique_nu": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["semantique_nu"]["hash_identique"]),
        "structure_signature_complet": sum(
            1 for d in docs_res if d["rejeu"]["complet"]["structure_signature_identique"]),
        "miroir_hash_complet": sum(
            1 for d in docs_res if d["rejeu"]["complet"]["hash_identique"]),
        "miroir_hash_sans_style": sum(
            1 for d in docs_res if d["rejeu"]["ablations"]["sans_style"]["hash_identique"]),
        "temps_analyse_total_ms": round(sum(d["cout_ms"]["analyse"] for d in docs_res), 3),
        "temps_realisation_total_ms": round(sum(d["cout_ms"]["realisation_complet"] for d in docs_res), 3),
    }

    # sonde de style universelle
    style_probe = sonde_style(style_chunks)
    style_probe["degres_moyens_par_doc"] = {}
    for doc_id, _, _ in docs:
        cs = [c for c in style_chunks if c[0] == doc_id]
        vecs = []
        for _, txt in cs:
            v, _ = _style_vecteur(txt)
            vecs.append(v)
        if vecs:
            style_probe["degres_moyens_par_doc"][doc_id] = {
                k: round(sum(v[i] for v in vecs) / len(vecs), 4)
                for i, k in enumerate(DIMENSIONS_STYLE)
            }

    # portabilité des couches universelles (sans pack français)
    portabilite = {}
    for nom, rel in DOCS_PORTABILITE:
        p = RACINE / rel
        if not p.exists():
            portabilite[nom] = {"absent": True, "chemin": rel}
            continue
        t = p.read_text(encoding="utf-8")
        t0 = time.perf_counter()
        u = analyser_structure_style(t)
        dt = time.perf_counter() - t0
        bt = collections.Counter(b["type"] for b in u["structure"]["blocs"])
        portabilite[nom] = {
            "chemin": rel, "octets": len(t.encode("utf-8")),
            "lignes": u["features"]["lignes"], "jetons": u["features"]["jetons"],
            "blocs": u["features"]["blocs"], "blocs_types": dict(sorted(bt.items())),
            "style_degres": u["style"]["degres"], "style_traits": u["style"]["traits"],
            "duree_ms": round(dt * 1000, 3),
            "note": "couches structure+style seules, aucun lexique ni POS français",
        }

    # contrôle de non-fuite table ↔ banc (lignes longues exactes)
    lignes_train = {l.strip() for l in texte_train.splitlines() if len(l.strip()) >= 40}
    chevauchements = {}
    for doc_id, rel, _ in docs:
        p = pathlib.Path(rel)
        if not p.is_absolute():
            p = RACINE / p
        ls = {l.strip() for l in p.read_text(encoding="utf-8").splitlines()
              if len(l.strip()) >= 40}
        chevauchements[doc_id] = len(ls & lignes_train)

    res = {
        "schema": "drave.fr-rsn", "version": 2,
        "date": __import__("datetime").date.today().isoformat(),
        "modele": VERSION_MODELE,
        "dispositif": {
            "principe": "fr → RSN (structure+style universels, linguistique française floue) → fr ; "
                        "métrique d'aller-retour + miroir RSN ; CPU seulement, déterministe.",
            "commande": "python3 tools/fr_rsn.py --mesurer --json reports/fr-rsn.json --work work/fr-rsn",
            "lexique": {"meta": "reports/lexique-v14-30k.meta.json",
                        "sha256": inst["sha256"], "mots": inst["mots"],
                        "atomes": 14},
            "entrainement_table": {
                "chemin": str(chemin_train.relative_to(RACINE)) if chemin_train.is_relative_to(RACINE) else str(chemin_train),
                "octets": len(texte_train.encode("utf-8")),
                "sha256": _sha256_texte(texte_train),
                "duree_ms": round(t_table * 1000, 3),
                "entrees": len(table),
                "chevauchement_lignes_longues_avec_banc": chevauchements,
            },
            "table_realisation": table_serialisable(table),
            "parametres": {
                "tau_vrai": TAU_VRAI, "seuil_couverture": SEUIL_COUVERTURE,
                "types_blocs": list(TYPES_BLOCS),
                "dimensions_style": list(DIMENSIONS_STYLE),
                "flou": {"intersection": "produit (t-norme)", "alternative": "max (t-conorme)",
                         "defuzzification": "maximum avec ordre de départage",
                         "appartenance": "trapèze [a,b,c,d]"},
                "table": "forme la plus fréquente par (atome, POS), formes auto-tokenisables ; "
                         "complément par mots du lexique V14 ; hors banc (germinal/fr.txt).",
                "tokenisation": "regex Unicode identique à bloc_linguistique.Heuristique._mots",
                "pos": "bloc_linguistique.Heuristique._pos (fr)",
            },
            "cpu": {"coeurs": __import__("os").cpu_count(), "cpu_only": True},
        },
        "documents": docs_res,
        "agregat": agr,
        "sonde_style": style_probe,
        "portabilite": portabilite,
        "limites": [
            "Quatre documents français, un par genre : les chiffres décrivent ce banc, pas le français entier.",
            "Le mode complet est réversible par construction (formes lexicales dans l'annotation) : "
            "c'est un test de non-perte des couches, pas une compréhension sémantique.",
            "Le mode semantique lit structure, style, ponctuation et morphosyntaxe fermée (déterminants, "
            "prépositions, pronoms, conjonctions, auxiliaires) mais aucune forme de mot de contenu : "
            "les mots de contenu viennent de la table (atome, POS, traits) ; semantique_nu ne lit ni "
            "ponctuation ni morphosyntaxe (squelette atome|POS seul).",
            "La sonde de style est fermée sur 4 documents et 8 chunks par document ; les chunks "
            "viennent des mêmes documents que l'entraînement.",
            "La couverture lexicale V14 reste partielle (mots hors lexique → inconnu) et la "
            "structure/style sont des heuristiques floues, sans gold humain.",
            "La portabilité est mesurée sur les couches universelles seulement (structure/style), "
            "pas sur un pack linguistique non français.",
        ],
    }
    return res


# --------------------------------------------------------------------------- CLI


def _main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Modèle linguistique fr-RSN en logique floue (CPU)")
    ap.add_argument("--analyser", metavar="TEXTE", help="analyser un document français → RSN")
    ap.add_argument("--realiser", metavar="DOC", help="réaliser un document RSN → français")
    ap.add_argument("--mode", choices=MODES_REALISATION, default="complet")
    ap.add_argument("--table", help="table de réalisation JSON (mode sémantique)")
    ap.add_argument("--sortie", help="fichier de sortie (analyser/realiser)")
    ap.add_argument("--langue", default="fr")
    ap.add_argument("--construire-table", metavar="TEXTE",
                    help="construire une table de réalisation (atome|POS → forme) depuis un texte")
    ap.add_argument("--compacter", metavar="DOC", help="encoder un document RSN en conteneur compact")
    ap.add_argument("--decompacter", metavar="BLOB", help="décoder un conteneur compact en document RSN")
    ap.add_argument("--mesurer-codec", action="store_true", help="mesurer le codec compact sur le banc")
    ap.add_argument("--analyser-en", metavar="TEXTE", help="analyser un document anglais → RSN (pack en)")
    ap.add_argument("--construire-table-en", metavar="TEXTE", help="table de réalisation anglaise")
    ap.add_argument("--mesurer-en", action="store_true", help="banc anglais (pack en)")
    ap.add_argument("--extension-lex-en", choices=EXTENSIONS_LEX_EN, default=EXTENSION_LEX_EN_DEFAUT,
                    help="extension lexicale anglaise (défaut : morphologie ; aucune pour désactiver)")
    ap.add_argument("--extension-lex-fr", choices=EXTENSIONS_LEX_FR, default=EXTENSION_LEX_FR_DEFAUT,
                    help="extension morphologique française opt-in (défaut : aucune)")
    ap.add_argument("--mesurer-lex-en", action="store_true",
                    help="banc F4 de l'extension lexicale anglaise (morphologie + ridge)")
    ap.add_argument("--mesurer", action="store_true", help="lancer le banc complet")
    ap.add_argument("--json", default=str(RACINE / "reports/fr-rsn.json"))
    ap.add_argument("--work", help="répertoire de travail (documents RSN complets)")
    a = ap.parse_args(argv)

    try:
        if a.analyser:
            texte = pathlib.Path(a.analyser).read_text(encoding="utf-8")
            doc = analyser_fr(texte, langue=a.langue, extension_lexicale_fr=a.extension_lex_fr)
            sortie = json.dumps(doc, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            if a.sortie:
                pathlib.Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(a.sortie).write_text(sortie + "\n", encoding="utf-8")
            else:
                print(sortie)
            return 0
        if a.realiser:
            doc = json.loads(pathlib.Path(a.realiser).read_text(encoding="utf-8"))
            table = charger_table(a.table) if a.table else None
            texte = realiser_fr(doc, mode=a.mode, table=table)
            if a.sortie:
                pathlib.Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(a.sortie).write_text(texte, encoding="utf-8")
            else:
                sys.stdout.write(texte)
            return 0
        if a.analyser_en:
            texte = pathlib.Path(a.analyser_en).read_text(encoding="utf-8")
            doc = analyser_en(texte, extension_lexicale=a.extension_lex_en)
            sortie = json.dumps(doc, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            if a.sortie:
                pathlib.Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(a.sortie).write_text(sortie + "\n", encoding="utf-8")
            else:
                print(sortie)
            return 0
        if a.construire_table_en:
            p = pathlib.Path(a.construire_table_en)
            texte = p.read_text(encoding="utf-8")
            table = construire_table_realisation_en(texte, extension_lexicale=a.extension_lex_en)
            obj = {"schema": "fr-rsn.table-realisation", "version": 2, "langue": "eng",
                   "source": str(p), "sha256_source": _sha256_texte(texte),
                   "entrees": len(table), "table": table_serialisable(table)}
            if a.extension_lex_en != "aucune":
                obj["extension_lexicale"] = a.extension_lex_en
            texte_json = json.dumps(obj, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
            if a.sortie:
                pathlib.Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(a.sortie).write_text(texte_json, encoding="utf-8")
            else:
                sys.stdout.write(texte_json)
            return 0
        if a.construire_table:
            p = pathlib.Path(a.construire_table)
            texte = p.read_text(encoding="utf-8")
            table = construire_table_realisation(texte, extension_lexicale_fr=a.extension_lex_fr)
            obj = {"schema": "fr-rsn.table-realisation", "version": 1,
                   "source": str(p), "sha256_source": _sha256_texte(texte),
                   "entrees": len(table), "table": table_serialisable(table)}
            texte_json = json.dumps(obj, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
            if a.sortie:
                pathlib.Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(a.sortie).write_text(texte_json, encoding="utf-8")
            else:
                sys.stdout.write(texte_json)
            return 0
        if a.compacter:
            doc = json.loads(pathlib.Path(a.compacter).read_text(encoding="utf-8"))
            blob = encoder_compact(doc)
            if a.sortie:
                pathlib.Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(a.sortie).write_bytes(blob)
            else:
                sys.stdout.write(json.dumps({
                    "octets_compact": len(blob), "sha256_compact": hashlib.sha256(blob).hexdigest(),
                    "format": "FRRSNC1",
                }, ensure_ascii=False) + "\n")
            return 0
        if a.decompacter:
            doc = decoder_compact(pathlib.Path(a.decompacter).read_bytes())
            texte = json.dumps(doc, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            if a.sortie:
                pathlib.Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(a.sortie).write_text(texte + "\n", encoding="utf-8")
            else:
                sys.stdout.write(texte + "\n")
            return 0
        if a.mesurer_codec:
            work = pathlib.Path(a.work) if a.work else None
            res = mesurer_codec(work=work)
            chemin = pathlib.Path(a.json)
            _ecrire_json_strict(chemin, res)
            print(f"codec compact · {res['agregat']}")
            print(f"JSON strict : {chemin}")
            return 0
        if a.mesurer_en:
            work = pathlib.Path(a.work) if a.work else None
            res = mesurer_en(work=work, extension_lexicale=a.extension_lex_en)
            chemin = pathlib.Path(a.json)
            _ecrire_json_strict(chemin, res)
            print(f"fr-RSN pack en · {res['agregat']}")
            print(f"JSON strict : {chemin}")
            return 0
        if a.mesurer_lex_en:
            from tools import fr_rsn_lex_en
            work = pathlib.Path(a.work) if a.work else None
            res = fr_rsn_lex_en.mesurer(work=work)
            chemin = pathlib.Path(a.json)
            _ecrire_json_strict(chemin, res)
            print(f"fr-RSN lexique en · {res['agregat']}")
            print(f"JSON strict : {chemin}")
            return 0
        if a.mesurer:
            work = pathlib.Path(a.work) if a.work else None
            res = mesurer(work=work, extension_lexicale_fr=a.extension_lex_fr)
            chemin = pathlib.Path(a.json)
            _ecrire_json_strict(chemin, res)
            print(f"fr-RSN · {res['agregat']}")
            print("| document | chrF complet | chrF sans style | chrF sans structure | chrF sémantique |")
            print("|---|---:|---:|---:|---:|")
            for d in res["documents"]:
                r = d["rejeu"]
                print(f"| {d['id']} | {r['complet']['chrf']} | "
                      f"{r['ablations']['sans_style']['chrf']} | "
                      f"{r['ablations']['sans_structure']['chrf']} | "
                      f"{r['ablations']['semantique']['chrf']} |")
            print(f"\nJSON strict : {chemin}")
            return 0
        ap.print_help()
        return 0
    except RefusFrRSN as e:
        print(f"REFUS fr-RSN : {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(_main())
