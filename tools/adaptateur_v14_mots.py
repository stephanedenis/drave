#!/usr/bin/env python3
"""adaptateur_v14_mots.py — N6.6f pièce n°2 : fins-de-mots natif → 14 degrés V14.

POURQUOI. Le décomposeur Panini tokenise en **mots** (`rsn_atomes.surface` →
`MultiLevelDecomposer.decompose`, tokens = mots minuscules privés de `.` et `,`, filtrés
par `isalpha()`), tandis que le natif est un modèle d'**octets** (`ecart_natif_nipada.Natif`,
384 dimensions, fenêtre 1024). `etats_mots.py` approxime les fins de mots par les octets de
`SEPARATEURS` ; ce banc mesure le désalignement réel et fournit l'adaptateur manquant :

  - `spans_mots(texte)` : bornes de mots **en octets** (demi-ouvertes `[debut, fin)`),
    découpées sur les runs de lettres Unicode (clitiques séparés : `d’opinion` → `d`,
    `opinion`), sans normaliser le texte (les offsets restent ceux des octets d'origine) ;
  - `etats_fins_de_mots(texte, natif)` : une passe avant `Natif.etats(ids)` puis l'état
    natif au **dernier octet** de chaque mot (`index_etat = fin - 1`) ;
  - `aligner_tokens(...)` : appariement ordonné (SequenceMatcher) des fins de mots avec
    les tokens du décomposeur ; mesure tokens des deux côtés, appariés, manquants/en trop,
    taux de désalignement, couverture des caractères/lettres/octets ;
  - comparaison avec l'approximation `SEPARATEURS` (même règle exacte que `etats_mots.py`) ;
  - projection lexicale V14 (artefact `reports/lexique-v14-30k.npz` + `.meta.json`) sur
    les mots de l'adaptateur, et statut honnête de la projection **état natif → 14 degrés**
    (aucune tête 384→14 ni calibration sérialisée dans cette pièce : pièce restante).

REFUS NOMMÉS (`RefusAdaptateur.code`) : `DECOMPOSEUR_ABSENT` (source Panini ou graphe
absent), `DRVM_ABSENT`, `TEXTE_INVALIDE`, `TEXTE_TROP_LONG` (au-delà de la fenêtre du
natif, pas de découpage silencieux), `SURFACE_INCOHERENCE`, `LEXIQUE_ABSENT`.

SORTIES. `reports/adaptateur-v14-mots.json` (strict), `work/adaptateur-v14/` (états et
spans npz + copie de la mesure), la fiche `reports/rapport-adaptateur-v14-mots.md`.

USAGE.
  python3 tools/adaptateur_v14_mots.py \
      --json reports/adaptateur-v14-mots.json --work work/adaptateur-v14
"""
from __future__ import annotations

import argparse
import datetime
import difflib
import hashlib
import json
import pathlib
import random
import re
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.etats_mots import SEPARATEURS  # noqa: E402  (approximation à comparer)
from tools.lexique_v14 import ATOMES, charger as charger_lexique_artefact  # noqa: E402
from tools.v14_francais import mots_fr  # noqa: E402

GRAPHE_REL = pathlib.Path("nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json")
# Runs de lettres Unicode (accents précomposés + marques combinantes), sans chiffres,
# sans apostrophe ni trait d'union : les clitiques sont des mots distincts.
MOT_RE = re.compile(r"[^\W\d_](?:[^\W\d_]|[\u0300-\u036f])*", re.UNICODE)
MARQUEURS = " .,;:!?\n\t-'\"()"  # doit rester identique à etats_mots.SEPARATEURS
if MARQUEURS.encode("ascii") != SEPARATEURS:  # garde-fou si etats_mots.py change
    raise ImportError("SEPARATEURS modifié dans etats_mots.py : adapter la comparaison")


class RefusAdaptateur(RuntimeError):
    """Refus nommé de l'adaptateur."""

    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def _sha256_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def _prefixes_octets(texte: str) -> list[int]:
    """Table des offsets en octets UTF-8 pour chaque frontière de caractère."""
    pref = [0]
    for ch in texte:
        pref.append(pref[-1] + len(ch.encode("utf-8")))
    return pref


def spans_mots(texte: str) -> list[dict]:
    """Bornes de mots en octets : `[debut, fin)` demi-ouvert + dernier octet du mot.

    Aucune normalisation n'est appliquée avant le calcul des offsets : le texte reste
    tel quel, les bornes sont des positions dans `texte.encode("utf-8")`.
    """
    if not isinstance(texte, str):
        raise RefusAdaptateur("TEXTE_INVALIDE", f"texte attendu (str), reçu {type(texte).__name__}")
    pref = _prefixes_octets(texte)
    tokens = []
    for m in MOT_RE.finditer(texte):
        a, b = m.span()
        mot = texte[a:b]
        debut, fin = pref[a], pref[b]
        tokens.append({
            "mot": mot,
            "mot_norm": mot.lower(),
            "span_octets": [debut, fin],
            "index_etat": fin - 1,
        })
    return tokens


def tokens_separateurs(texte: str) -> dict:
    """Reproduit exactement la règle de `etats_mots.py` (indices des fins de mots).

    `idx = [i-1 si ids[i] in SEPARATEURS et ids[i-1] not in SEPARATEURS]`, repli sur
    `[len(ids)-1]` si aucun indice. On reconstruit les runs d'octets correspondants pour
    comparer les tokens et la couverture. Limite mesurée : si le texte ne finit pas par
    un séparateur et contient déjà un séparateur, le dernier mot est **omis** (comme
    dans `etats_mots.py`) — `omise_finale=True`.
    """
    if not isinstance(texte, str):
        raise RefusAdaptateur("TEXTE_INVALIDE", f"texte attendu (str), reçu {type(texte).__name__}")
    ids = list(texte.encode("utf-8"))
    if not ids:
        return {"tokens": [], "indices": [], "omise_finale": False}
    brut = [i - 1 for i in range(1, len(ids))
            if ids[i] in SEPARATEURS and ids[i - 1] not in SEPARATEURS]
    omise_finale = bool(brut) and ids[-1] not in SEPARATEURS
    idx = list(brut)
    if not idx:
        idx = [len(ids) - 1]
    tokens = []
    for end_idx in idx:
        start = end_idx
        while start > 0 and ids[start - 1] not in SEPARATEURS:
            start -= 1
        end = end_idx + 1
        brut_span = bytes(ids[start:end])
        try:
            mot = brut_span.decode("utf-8")
        except UnicodeDecodeError:
            mot = brut_span.decode("utf-8", errors="replace")
        tokens.append({
            "mot": mot,
            "mot_norm": mot.lower(),
            "span_octets": [start, end],
            "index_etat": end_idx,
        })
    return {"tokens": tokens, "indices": idx, "omise_finale": omise_finale}


def charger_decomposeur(racine_panini=None, graphe=None):
    """Charge le décomposeur avec refus nommé `DECOMPOSEUR_ABSENT`."""
    if racine_panini is not None:
        candidats = [pathlib.Path(racine_panini)]
    else:
        candidats = [RACINE.parent / "Panini-Research",
                     RACINE.parent / "Panini" / "research"]
    base = None
    for c in candidats:
        c = pathlib.Path(c)
        if (c / "src").exists():
            base = c.resolve()
            break
    if base is None:
        raise RefusAdaptateur(
            "DECOMPOSEUR_ABSENT",
            "source Panini introuvable (attendu : <panini>/src/nipada) dans "
            + ", ".join(str(c) for c in candidats))
    chemin_graphe = pathlib.Path(graphe) if graphe is not None else base / GRAPHE_REL
    if not chemin_graphe.exists():
        raise RefusAdaptateur("DECOMPOSEUR_ABSENT", f"graphe du décomposeur absent : {chemin_graphe}")
    src = str(base / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    try:
        from nipada.compute.multilevel_decomposer import MultiLevelDecomposer
        decomp = MultiLevelDecomposer(str(chemin_graphe))
    except Exception as e:  # import ou chargement du graphe
        raise RefusAdaptateur(
            "DECOMPOSEUR_ABSENT",
            f"chargement du décomposeur impossible : {type(e).__name__}: {e}") from e
    # Même contournement déclaré que rsn_atomes.charger_decomposeur (boucle MWE infinie).
    decomp.v14_projector.mwe_lexicon = {}
    decomp._adaptateur_racine = str(base)  # métadonnée de traçabilité, non utilisée par le décomposeur
    decomp._adaptateur_graphe = str(chemin_graphe)
    return decomp


def charger_natif(chemin) -> object:
    """Charge `Natif` depuis un `.drvm`, refus nommé `DRVM_ABSENT`."""
    p = pathlib.Path(chemin)
    if not p.exists():
        raise RefusAdaptateur("DRVM_ABSENT", f"modèle natif absent : {p}")
    from tools.ecart_natif_nipada import Natif
    return Natif(p)


def charger_lexique(meta_chemin):
    """Charge l'artefact lexique V14 (vérifie sha256/forme via lexique_v14.charger)."""
    p = pathlib.Path(meta_chemin)
    if not p.exists():
        raise RefusAdaptateur("LEXIQUE_ABSENT", f"métadonnées du lexique absentes : {p}")
    try:
        lex, ybar = charger_lexique_artefact(p, avec_ybar=True)
    except Exception as e:
        raise RefusAdaptateur("LEXIQUE_INVALIDE", f"{type(e).__name__}: {e}") from e
    return lex, np.asarray(ybar, dtype=np.float64)


def etats_fins_de_mots(texte: str, natif) -> tuple[list[dict], np.ndarray]:
    """Une passe avant natif ; états aux derniers octets des mots."""
    tokens = spans_mots(texte)
    ids = list(texte.encode("utf-8"))
    d_model = int(getattr(natif, "cfg", {}).get("d_model", 0)) or 0
    if not ids:
        return tokens, np.zeros((0, d_model), dtype=np.float64)
    window = int(getattr(natif, "cfg", {}).get("window", 0)) or len(ids)
    if len(ids) > window:
        raise RefusAdaptateur(
            "TEXTE_TROP_LONG",
            f"{len(ids)} octets > fenêtre du natif {window} (pas de découpage silencieux)")
    x = natif.etats(ids)
    if len(x) != len(ids):
        raise RefusAdaptateur(
            "NATIF_SORTIE_INVALIDE", f"sortie natif {len(x)} lignes pour {len(ids)} octets")
    idx = [t["index_etat"] for t in tokens]
    etats = x[idx].astype(np.float64, copy=True) if idx else np.zeros((0, x.shape[1]), dtype=np.float64)
    return tokens, etats


def aligner_tokens(tokens_natifs: list[dict], tokens_decomp: list[str]) -> dict:
    """Appariement ordonné exact (normalisé minuscules) natif ↔ décomposeur."""
    norm_natif = [t["mot_norm"] for t in tokens_natifs]
    norm_decomp = [str(t).lower() for t in tokens_decomp]
    sm = difflib.SequenceMatcher(None, norm_natif, norm_decomp, autojunk=False)
    paires, en_trop, manquants = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                paires.append({
                    "natif": i1 + k,
                    "decomp": j1 + k,
                    "mot": norm_natif[i1 + k],
                    "span_octets": tokens_natifs[i1 + k]["span_octets"],
                    "index_etat": tokens_natifs[i1 + k]["index_etat"],
                })
        else:
            for i in range(i1, i2):
                t = tokens_natifs[i]
                en_trop.append({
                    "natif": i, "mot": t["mot"], "mot_norm": t["mot_norm"],
                    "span_octets": t["span_octets"], "index_etat": t["index_etat"],
                })
            for j in range(j1, j2):
                manquants.append({"decomp": j, "mot": tokens_decomp[j]})
    return {
        "apparies": len(paires),
        "paires": paires,
        "en_trop_natif": en_trop,
        "manquants_decomp": manquants,
    }


def metriques_alignement(texte: str, tokens_natifs: list[dict], tokens_decomp: list[str]) -> dict:
    """Compte les tokens, l'appariement, le désalignement et la couverture."""
    al = aligner_tokens(tokens_natifs, tokens_decomp)
    n_natif = len(tokens_natifs)
    n_decomp = len(tokens_decomp)
    apparies = al["apparies"]
    manquants = n_decomp - apparies
    en_trop = n_natif - apparies
    denom = n_natif + n_decomp
    taux_desalignement = (manquants + en_trop) / denom if denom else 0.0

    octets = texte.encode("utf-8")
    valides = True
    for t in tokens_natifs:
        d, f = t["span_octets"]
        if not (0 <= d <= f <= len(octets)):
            valides = False
            break
        try:
            if octets[d:f].decode("utf-8") != t["mot"]:
                valides = False
                break
        except UnicodeDecodeError:
            valides = False
            break
    spans_tries = all(tokens_natifs[i]["span_octets"][1] <= tokens_natifs[i + 1]["span_octets"][0]
                      for i in range(len(tokens_natifs) - 1))

    matched_natifs = {p["natif"] for p in al["paires"]}
    chars_mot_total = sum(len(t["mot"]) for t in tokens_natifs)
    chars_mot_apparies = sum(len(tokens_natifs[i]["mot"]) for i in matched_natifs)
    octets_mot_total = sum(t["span_octets"][1] - t["span_octets"][0] for t in tokens_natifs)
    octets_mot_apparies = sum(tokens_natifs[i]["span_octets"][1] - tokens_natifs[i]["span_octets"][0]
                              for i in matched_natifs)
    lettres_texte = sum(1 for ch in texte if ch.isalpha())
    lettres_appariees = sum(sum(1 for ch in tokens_natifs[i]["mot"] if ch.isalpha())
                            for i in matched_natifs)
    return {
        "n_natif": n_natif,
        "n_decomp": n_decomp,
        "apparies": apparies,
        "manquants_decomp": manquants,
        "en_trop_natif": en_trop,
        "taux_desalignement": round(float(taux_desalignement), 6),
        "couverture_caracteres": round(chars_mot_apparies / len(texte), 6) if texte else 0.0,
        "couverture_lettres": round(lettres_appariees / lettres_texte, 6) if lettres_texte else 0.0,
        "couverture_octets": round(octets_mot_apparies / len(octets), 6) if octets else 0.0,
        "part_caracteres_dans_mots_natifs": round(chars_mot_total / len(texte), 6) if texte else 0.0,
        "part_octets_dans_mots_natifs": round(octets_mot_total / len(octets), 6) if octets else 0.0,
        "spans_valides": valides,
        "spans_ordonnes": spans_tries,
        "exemples_manquants_decomp": al["manquants_decomp"][:10],
        "exemples_en_trop_natif": al["en_trop_natif"][:10],
    }


def _resultat_lexique_article(texte: str, tokens_adapter: list[dict],
                               apparies_natifs: set[int], lex: dict, ybar: np.ndarray) -> dict:
    """Couverture et projection lexicale V14 sur les mots de l'adaptateur."""
    somme = np.zeros(len(ATOMES), dtype=np.float64)
    n_tokens = len(tokens_adapter)
    n_couverts = 0
    chars_tot = 0
    chars_couverts = 0
    n_apparies = 0
    n_apparies_couverts = 0
    index_atome = {a: i for i, a in enumerate(ATOMES)}
    for i, t in enumerate(tokens_adapter):
        mot = t["mot_norm"]
        chars_tot += len(t["mot"])
        if mot in lex:
            n_couverts += 1
            chars_couverts += len(t["mot"])
            if i in apparies_natifs:
                n_apparies_couverts += 1
            for sym, val in lex[mot].items():
                if sym in index_atome:
                    somme[index_atome[sym]] += float(val)
        if i in apparies_natifs:
            n_apparies += 1
    p = ybar + (somme / n_couverts if n_couverts else 0.0)
    p = np.clip(p, 0.0, None)
    s = float(p.sum())
    p = p / s if s > 0 else p
    doc = mots_fr(texte)
    n_mf = len(doc)
    n_mf_couverts = sum(1 for w in doc if w in lex)
    return {
        "mots_adaptateur": n_tokens,
        "mots_couverts_lexique": n_couverts,
        "couverture_tokens": round(n_couverts / n_tokens, 6) if n_tokens else 0.0,
        "couverture_caracteres_mots": round(chars_couverts / chars_tot, 6) if chars_tot else 0.0,
        "part_texte_en_mots_couverts": round(chars_couverts / len(texte), 6) if texte else 0.0,
        "mots_fr": n_mf,
        "mots_fr_couverts": n_mf_couverts,
        "couverture_mots_fr": round(n_mf_couverts / n_mf, 6) if n_mf else 0.0,
        "apparies_natif_decomp": n_apparies,
        "apparies_natif_lexique": n_apparies_couverts,
        "projection_lexique_14": {a: round(float(v), 6) for a, v in zip(ATOMES, p)},
    }


def mesurer_article(identifiant: str, texte: str, decomp, natif=None,
                    lex: dict | None = None, ybar: np.ndarray | None = None,
                    source: str = "") -> dict:
    """Mesure un article : deux tokenisations natives face aux tokens du décomposeur."""
    tokens_adapter = spans_mots(texte)
    sep_info = tokens_separateurs(texte)
    tokens_sep = sep_info["tokens"]
    r = decomp.decompose(texte)
    tokens_decomp = list(r.tokens)
    # vérifie que l'on mesure bien les tokens de l'instrument `surface`
    from tools.rsn_atomes import surface
    surf = surface(decomp, texte)
    if int(surf["jetons"]) != len(tokens_decomp):
        raise RefusAdaptateur(
            "SURFACE_INCOHERENCE",
            f"surface jetons={surf['jetons']} != decompose tokens={len(tokens_decomp)}")
    m_adapter = metriques_alignement(texte, tokens_adapter, tokens_decomp)
    m_sep = metriques_alignement(texte, tokens_sep, tokens_decomp)
    m_sep["omise_finale"] = bool(sep_info["omise_finale"])
    al = aligner_tokens(tokens_adapter, tokens_decomp)
    apparies_natifs = {p["natif"] for p in al["paires"]}
    out = {
        "id": identifiant,
        "source": source,
        "sha256_texte": _sha256_texte(texte),
        "caracteres": len(texte),
        "octets": len(texte.encode("utf-8")),
        "decomposeur": {
            "tokens": len(tokens_decomp),
            "surface_jetons": int(surf["jetons"]),
            "surface_contenus": int(surf["contenus"]),
            "surface_inconnus": int(surf["inconnus"]),
            "surface_confiances_moyenne": (round(float(np.mean(surf["confiances"])), 6)
                                           if surf["confiances"] else 0.0),
        },
        "tokens_decomp": tokens_decomp,
        "tokens_adapter": [
            {"mot": t["mot"], "mot_norm": t["mot_norm"],
             "span_octets": t["span_octets"], "index_etat": t["index_etat"]}
            for t in tokens_adapter
        ],
        "adapter": m_adapter,
        "separateurs": m_sep,
        "comparaison": {
            "delta_tokens_natif": m_adapter["n_natif"] - m_sep["n_natif"],
            "delta_apparies": m_adapter["apparies"] - m_sep["apparies"],
            "delta_manquants_decomp": m_adapter["manquants_decomp"] - m_sep["manquants_decomp"],
            "delta_en_trop_natif": m_adapter["en_trop_natif"] - m_sep["en_trop_natif"],
            "delta_taux_desalignement": round(
                m_adapter["taux_desalignement"] - m_sep["taux_desalignement"], 6),
            "delta_couverture_caracteres": round(
                m_adapter["couverture_caracteres"] - m_sep["couverture_caracteres"], 6),
        },
    }
    if natif is not None:
        tokens_etats, etats = etats_fins_de_mots(texte, natif)
        if len(tokens_etats) != len(tokens_adapter):
            raise RefusAdaptateur(
                "NATIF_SORTIE_INVALIDE",
                f"{len(tokens_etats)} états pour {len(tokens_adapter)} mots")
        out["etats_natifs"] = {
            "forme": list(etats.shape),
            "dimension": int(etats.shape[1]) if etats.ndim == 2 else 0,
            "finies": bool(np.isfinite(etats).all()) if etats.size else True,
            "sha256": hashlib.sha256(np.ascontiguousarray(etats).tobytes()).hexdigest(),
        }
        out["_etats"] = etats  # retiré avant JSON par le main / les tests
    if lex is not None and ybar is not None:
        out["lexique"] = _resultat_lexique_article(
            texte, tokens_adapter, apparies_natifs, lex, ybar)
    return out


def _sans_etats(obj):
    """Copie JSON-sérialisable sans les matrices `_etats`."""
    if isinstance(obj, dict):
        return {k: _sans_etats(v) for k, v in obj.items() if k != "_etats"}
    if isinstance(obj, list):
        return [_sans_etats(v) for v in obj]
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating,)):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    return obj


def charger_articles_dudh(chemin=None, n=3) -> list[dict]:
    """Premières lignes non vides de data/udhr/_fra.txt (articles 1 à 3 vérifiés)."""
    p = pathlib.Path(chemin) if chemin is not None else RACINE / "data/udhr/_fra.txt"
    if not p.exists():
        raise RefusAdaptateur("CORPUS_ABSENT", f"corpus DUDH absent : {p}")
    textes = [l.rstrip("\n") for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(textes) < n:
        raise RefusAdaptateur("CORPUS_INCOMPLET", f"{len(textes)} lignes dans {p}, {n} demandées")
    return [{"id": f"DUDH_fr_art_{i + 1}", "source": f"{p.relative_to(RACINE)} (ligne non vide {i + 1})",
             "texte": textes[i]} for i in range(n)]


def controles_negatifs(decomp, natif, lex, ybar) -> dict:
    """Contrôles exigés : vide, mélangé, UTF-8 multi-octets, refus nommé, déterminisme."""
    # 1. texte vide
    vide = mesurer_article("vide", "", decomp, natif, lex, ybar, source="contrôle")
    tokens_vide, etats_vide = etats_fins_de_mots("", natif)
    c_vide = {
        "ok": (vide["adapter"]["n_natif"] == 0 and vide["adapter"]["n_decomp"] == 0
               and tokens_vide == [] and etats_vide.shape[0] == 0),
        "tokens_adapter": len(tokens_vide),
        "tokens_decomp": vide["adapter"]["n_decomp"],
        "forme_etats": list(etats_vide.shape),
        "taux_desalignement": vide["adapter"]["taux_desalignement"],
    }
    # 2. UTF-8 multi-octets : les offsets doivent être en octets, pas en caractères
    texte_utf8 = "é à café"
    toks_utf8 = spans_mots(texte_utf8)
    octets_utf8 = texte_utf8.encode("utf-8")
    decode = [octets_utf8[t["span_octets"][0]:t["span_octets"][1]].decode("utf-8") for t in toks_utf8]
    c_utf8 = {
        "ok": (decode == ["é", "à", "café"]
               and toks_utf8[0]["span_octets"] == [0, 2] and toks_utf8[0]["index_etat"] == 1
               and toks_utf8[1]["span_octets"] == [3, 5] and toks_utf8[1]["index_etat"] == 4
               and toks_utf8[2]["span_octets"] == [6, 11] and toks_utf8[2]["index_etat"] == 10
               and len(texte_utf8) == 8 and len(octets_utf8) == 11),
        "texte": texte_utf8,
        "caracteres": len(texte_utf8),
        "octets": len(octets_utf8),
        "spans_octets": [t["span_octets"] for t in toks_utf8],
        "indices_etats": [t["index_etat"] for t in toks_utf8],
        "verifie_octets_pas_caracteres": True,
    }
    # 3. texte mélangé (caractères mélangés, graine fixe) : spans valides, rejeu identique
    source_mel = "Tous les êtres humains naissent libres, café."
    chars = list(source_mel)
    random.Random(42).shuffle(chars)
    texte_melange = "".join(chars)
    tok_mel1 = spans_mots(texte_melange)
    tok_mel2 = spans_mots(texte_melange)
    res_mel = mesurer_article("melange", texte_melange, decomp, natif, lex, ybar, source="contrôle")
    c_melange = {
        "ok": (tok_mel1 == tok_mel2 and res_mel["adapter"]["spans_valides"]
               and res_mel["adapter"]["spans_ordonnes"]
               and res_mel["etats_natifs"]["finies"]),
        "texte": texte_melange,
        "sha256_texte": _sha256_texte(texte_melange),
        "tokens_adapter": len(tok_mel1),
        "tokens_decomp": res_mel["adapter"]["n_decomp"],
        "taux_desalignement": res_mel["adapter"]["taux_desalignement"],
        "spans_valides": res_mel["adapter"]["spans_valides"],
        "rejeu_tokens_identique": tok_mel1 == tok_mel2,
    }
    # 4. refus nommé si décomposeur absent
    absent = RACINE / "work/adaptateur-v14" / "__panini_absent__"
    try:
        charger_decomposeur(racine_panini=absent)
        refus = {"code": None, "message": "aucun refus (inattendu)"}
        refus_ok = False
    except RefusAdaptateur as e:
        refus = {"code": e.code, "message": e.message}
        refus_ok = e.code == "DECOMPOSEUR_ABSENT"
    c_decomp_absent = {
        "ok": refus_ok,
        "refus": refus["code"],
        "message": refus["message"],
        "chemin_test": str(absent.relative_to(RACINE)),
    }
    # 5. déterminisme : rejeu d'un texte court multi-octets, états comparés bit à bit
    texte_det = "Été à Noël, déjà !"
    r1 = mesurer_article("det", texte_det, decomp, natif, lex, ybar, source="contrôle")
    r2 = mesurer_article("det", texte_det, decomp, natif, lex, ybar, source="contrôle")
    memes_etats = bool(np.array_equal(r1["_etats"], r2["_etats"]))
    det_ok = (r1["etats_natifs"]["sha256"] == r2["etats_natifs"]["sha256"]
              and memes_etats
              and r1["etats_natifs"]["forme"] == r2["etats_natifs"]["forme"]
              and _sans_etats(r1) == _sans_etats(r2))
    c_determinisme = {
        "ok": bool(det_ok),
        "rejeu_identique": bool(det_ok),
        "texte": texte_det,
        "sha256_texte": _sha256_texte(texte_det),
        "sha256_etats_run1": r1["etats_natifs"]["sha256"],
        "sha256_etats_run2": r2["etats_natifs"]["sha256"],
        "sha256_json_run1": hashlib.sha256(
            json.dumps(_sans_etats(r1), ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest(),
        "sha256_json_run2": hashlib.sha256(
            json.dumps(_sans_etats(r2), ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest(),
    }
    return {
        "texte_vide": c_vide,
        "utf8_multi_octets": c_utf8,
        "texte_melange": c_melange,
        "decomposeur_absent": c_decomp_absent,
        "determinisme": c_determinisme,
    }


def executer_mesure(drvm=None, meta_lexique=None, articles_chemin=None,
                    racine_panini=None, graphe=None, n_articles=3) -> dict:
    """Dispositif complet : 3 articles DUDH français + contrôles + lexique."""
    if drvm is None:
        drvm = RACINE / "work/n2ac/mix1024-60k.drvm"
    if meta_lexique is None:
        meta_lexique = RACINE / "reports/lexique-v14-30k.meta.json"
    decomp = charger_decomposeur(racine_panini=racine_panini, graphe=graphe)
    natif = charger_natif(drvm)
    lex, ybar = charger_lexique(meta_lexique)
    meta = json.loads(pathlib.Path(meta_lexique).read_text(encoding="utf-8"))
    articles = charger_articles_dudh(articles_chemin, n=n_articles)
    resultats = []
    npz_arrays = {"X": [], "spans": [], "indices": [], "article": [],
                  "mots": [], "apparie": [], "lexique_couvert": [], "Y_lexique": []}
    for k, art in enumerate(articles, start=1):
        res = mesurer_article(art["id"], art["texte"], decomp, natif, lex, ybar, source=art["source"])
        al = aligner_tokens(spans_mots(art["texte"]), res["tokens_decomp"])
        apparies = {p["natif"] for p in al["paires"]}
        X = res.pop("_etats")
        Ylex = np.zeros((len(res["tokens_adapter"]), len(ATOMES)), dtype=np.float32)
        for i, t in enumerate(res["tokens_adapter"]):
            if t["mot_norm"] in lex:
                for sym, val in lex[t["mot_norm"]].items():
                    if sym in ATOMES:
                        Ylex[i, ATOMES.index(sym)] = float(val)
        npz_arrays["X"].append(X)
        npz_arrays["spans"].append(np.asarray([t["span_octets"] for t in res["tokens_adapter"]], dtype=np.int32))
        npz_arrays["indices"].append(np.asarray([t["index_etat"] for t in res["tokens_adapter"]], dtype=np.int32))
        npz_arrays["article"].append(np.full(len(res["tokens_adapter"]), k, dtype=np.int16))
        npz_arrays["mots"].append(np.asarray([t["mot"] for t in res["tokens_adapter"]], dtype=str))
        npz_arrays["apparie"].append(np.asarray([i in apparies for i in range(len(res["tokens_adapter"]))], dtype=bool))
        npz_arrays["lexique_couvert"].append(np.asarray([t["mot_norm"] in lex for t in res["tokens_adapter"]], dtype=bool))
        npz_arrays["Y_lexique"].append(Ylex)
        resultats.append(res)
    controles = controles_negatifs(decomp, natif, lex, ybar)
    # déterminisme : rejeu du plus court article (art. 3, 81 octets), états + JSON comparés
    idx_rejeu = len(articles) - 1
    art_rej = articles[idx_rejeu]
    res_rej = resultats[idx_rejeu]
    r2 = mesurer_article(art_rej["id"], art_rej["texte"], decomp, natif, lex, ybar,
                         source=art_rej["source"])
    X1 = npz_arrays["X"][idx_rejeu]
    X2 = r2.pop("_etats")
    memes = bool(np.array_equal(X1, X2) and _sans_etats(res_rej) == _sans_etats(r2))
    sha1 = hashlib.sha256(X1.tobytes()).hexdigest()
    sha2 = hashlib.sha256(X2.tobytes()).hexdigest()
    determinisme_global = {
        "ok": bool(memes and sha1 == sha2),
        "articles_rejoues": [art_rej["id"]],
        "rejeu_identique": bool(memes),
        "sha256_etats_run1": sha1,
        "sha256_etats_run2": sha2,
        "note": "rejeu de l'article 3 (81 octets) ; les 3 articles ne sont pas repassés deux fois (coût CPU)",
    }
    total_apparies_lex = sum(r["lexique"]["apparies_natif_lexique"] for r in resultats)
    total_mots_adapt = sum(r["lexique"]["mots_adaptateur"] for r in resultats)
    total_mots_couverts = sum(r["lexique"]["mots_couverts_lexique"] for r in resultats)
    resultat = {
        "schema": "drave.adaptateur-v14-mots",
        "version": 1,
        "date": datetime.date.today().isoformat(),
        "ligne_roadmap": "N6.6f (pièce n°2 — adaptateur fins-de-mots natif → 14 degrés)",
        "statut": "adaptateur_mesure_non_integre",
        "non_integration": (
            "Pièce mesurée, non intégrée : l'instrument reste le décomposeur Panini ; "
            "aucune prétention que le chef bat le lexique."),
        "dispositif": {
            "outil": "tools/adaptateur_v14_mots.py",
            "modele_natif": {
                "chemin": str(pathlib.Path(drvm)),
                "octets_fichier": pathlib.Path(drvm).stat().st_size if pathlib.Path(drvm).exists() else None,
                "cfg": {k: (v.tolist() if isinstance(v, np.ndarray) else v)
                        for k, v in dict(natif.cfg).items()},
            },
            "decomposeur": {
                "racine": getattr(decomp, "_adaptateur_racine", None),
                "graphe": getattr(decomp, "_adaptateur_graphe", None),
                "mwe_desactivees": True,
                "tokenisation": "text.lower().replace('.','').replace(',','').split() puis isalpha()",
            },
            "lexique": {
                "meta": str(pathlib.Path(meta_lexique)),
                "npz": meta.get("npz"),
                "sha256": meta.get("sha256"),
                "mots": meta.get("mots"),
                "atomes": meta.get("atomes"),
            },
            "articles": [{"id": a["id"], "source": a["source"],
                          "caracteres": len(a["texte"]),
                          "octets": len(a["texte"].encode("utf-8")),
                          "sha256_texte": _sha256_texte(a["texte"])} for a in articles],
            "definitions": {
                "span_octets": "demi-ouvert [debut, fin) dans texte.encode('utf-8')",
                "index_etat": "dernier octet du mot = fin - 1 (état natif x[index_etat])",
                "taux_desalignement": "(manquants_decomp + en_trop_natif) / (n_natif + n_decomp)",
                "manquants_decomp": "tokens du décomposeur sans fin de mot appariée",
                "en_trop_natif": "fins de mots natives sans token du décomposeur",
                "couverture_caracteres": "caractères des mots appariés / caractères du texte",
                "couverture_lettres": "lettres des mots appariés / lettres du texte",
                "couverture_octets": "octets des mots appariés / octets du texte",
                "separateurs": "approximation exacte de tools/etats_mots.py:SEPARATEURS",
            },
        },
        "articles": resultats,
        "controles_negatifs": controles,
        "determinisme": determinisme_global,
        "projection_natif_vers_14": {
            "statut": "indisponible",
            "code": "CHECKPOINT_CALIBRATION_ABSENTS",
            "detail": (
                "Aucune tête apprise sérialisée 384→14 (poids, scaler/ACP, vocabulaire) ni "
                "calibration (inconnu/couverture/confiance/statut_l3) n'est fournie dans cette "
                "pièce. L'adaptateur fournit les paires alignées (état natif fin de mot, vecteur "
                "lexique) et les états natifs, mais la projection directe état natif → 14 degrés "
                "reste la pièce checkpoint/calibration."),
            "etats_natifs_dim": int(npz_arrays["X"][0].shape[1]) if npz_arrays["X"] else None,
            "paires_alignees_couvertes_total": int(total_apparies_lex),
            "mots_adaptateur_total": int(total_mots_adapt),
            "mots_adaptateur_couverts_lexique_total": int(total_mots_couverts),
            "paires_alignees_couvertes_par_article": {
                r["id"]: r["lexique"]["apparies_natif_lexique"] for r in resultats},
            "projection_lexique_sur_mots": "disponible (couverture et vecteurs par article, champ lexique)",
        },
        "limites": [
            "Fenêtre native 1024 octets : au-delà refus TEXTE_TROP_LONG, pas de découpage.",
            "3 articles DUDH français (art. 1–3, data/udhr/_fra.txt) : pas de corpus large.",
            "Le décomposeur filtre isalpha() : les tokens à apostrophe (d’opinion, d’origine) sont absents de ses tokens.",
            "La projection état natif → 14 degrés exige un checkpoint entraîné et une calibration, hors de cette pièce.",
            "SEPARATEURS est reproduit à l'identique (même règle que etats_mots.py), y compris son omission du dernier mot sans séparateur final.",
            "Les états natifs sont mesurés sur le modèle mix1024-60k.drvm présent ; un autre .drvm reste rechargeable via --drvm.",
        ],
        "reproduction": (
            "python3 tools/adaptateur_v14_mots.py --json reports/adaptateur-v14-mots.json "
            "--work work/adaptateur-v14"),
        "_npz_arrays": npz_arrays,
    }
    return resultat


def sauver_sorties(resultat: dict, json_path, work_dir) -> dict:
    """Écrit le JSON strict, le work/ (npz + copie) et rend les chemins/tailles."""
    json_path = pathlib.Path(json_path)
    work_dir = pathlib.Path(work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    arrays = resultat.pop("_npz_arrays")
    X = np.vstack(arrays["X"]) if arrays["X"] else np.zeros((0, 0), dtype=np.float64)
    spans = np.vstack(arrays["spans"]) if arrays["spans"] else np.zeros((0, 2), dtype=np.int32)
    indices = np.concatenate(arrays["indices"]) if arrays["indices"] else np.zeros((0,), dtype=np.int32)
    article = np.concatenate(arrays["article"]) if arrays["article"] else np.zeros((0,), dtype=np.int16)
    mots = np.concatenate(arrays["mots"]) if arrays["mots"] else np.zeros((0,), dtype=str)
    apparie = np.concatenate(arrays["apparie"]) if arrays["apparie"] else np.zeros((0,), dtype=bool)
    lex_couvert = np.concatenate(arrays["lexique_couvert"]) if arrays["lexique_couvert"] else np.zeros((0,), dtype=bool)
    Ylex = np.vstack(arrays["Y_lexique"]) if arrays["Y_lexique"] else np.zeros((0, len(ATOMES)), dtype=np.float32)
    npz_path = work_dir / "etats-fins-mots-dudh.npz"
    np.savez(npz_path, X=X, spans_octets=spans, indices_etats=indices, article=article,
             mots=mots, apparie_decomp=apparie, lexique_couvert=lex_couvert, Y_lexique=Ylex)
    resultat["sorties_work"] = {
        "npz": str(npz_path.relative_to(RACINE)) if npz_path.is_relative_to(RACINE) else str(npz_path),
        "npz_formes": {"X": list(X.shape), "spans_octets": list(spans.shape),
                       "Y_lexique": list(Ylex.shape)},
        "sha256_X": hashlib.sha256(np.ascontiguousarray(X).tobytes()).hexdigest(),
    }
    resultat = _sans_etats(resultat)
    texte_json = json.dumps(resultat, ensure_ascii=False, sort_keys=True, indent=1, allow_nan=False)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(texte_json + "\n", encoding="utf-8")
    # copie dans work (traçabilité)
    (work_dir / "mesure-copie.json").write_text(texte_json + "\n", encoding="utf-8")
    return {"json": str(json_path), "npz": str(npz_path), "sha256_json": hashlib.sha256(
        (texte_json + "\n").encode("utf-8")).hexdigest()}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Adaptateur fins-de-mots natif → 14 degrés V14 (N6.6f)")
    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
    ap.add_argument("--meta-lexique", default=str(RACINE / "reports/lexique-v14-30k.meta.json"))
    ap.add_argument("--articles", default=str(RACINE / "data/udhr/_fra.txt"))
    ap.add_argument("--n-articles", type=int, default=3)
    ap.add_argument("--panini", default=None, help="racine Panini alternative (test du refus nommé)")
    ap.add_argument("--graphe", default=None)
    ap.add_argument("--json", default=str(RACINE / "reports/adaptateur-v14-mots.json"))
    ap.add_argument("--work", default=str(RACINE / "work/adaptateur-v14"))
    a = ap.parse_args(argv)
    try:
        res = executer_mesure(drvm=a.drvm, meta_lexique=a.meta_lexique,
                              articles_chemin=a.articles, racine_panini=a.panini,
                              graphe=a.graphe, n_articles=a.n_articles)
        infos = sauver_sorties(res, a.json, a.work)
    except RefusAdaptateur as e:
        print(json.dumps({"refus": e.code, "message": e.message}, ensure_ascii=False),
              file=sys.stderr)
        return 3
    print(json.dumps({"ok": True, "json": infos["json"], "npz": infos["npz"],
                      "sha256_json": infos["sha256_json"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
