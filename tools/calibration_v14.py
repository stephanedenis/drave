#!/usr/bin/env python3
"""calibration_v14.py — la tête de calibration du port V14 (pièce n°3 de N6.6f/v14).

POURQUOI. Le lexique V14 français consolidé (`reports/lexique-v14-30k.npz`) produit des
degrés par mot, mais aucun outil ne rendait le **contrat d'annotation RSN** : `degres`
normalisés (somme 1, 14 atomes), `couverture`, `inconnu`, `confiance` et `statut_l3` au seuil
`TAU_VRAI = 0,01` de `tools/rsn_atomes.py`. Ce module est cette tête : il agrège des degrés
V14 par mot (mapping `{mot: {atome: float}}` ou matrice + mots), vérifie l'empreinte du
lexique, refuse les entrées non finies et écrit un JSON strict.

CE QUE LA TÊTE REND (conforme à `docs/implantation/format-rsn.md` § 5) :
  - `degres` : moyenne des distributions par mot des mots de contenu, normalisée (somme 1) ;
    si aucun mot n'a de degré, les 14 degrés restent à 0 (aucune distribution inventée) ;
  - `couverture` / `inconnu` : fraction des mots de contenu (proxy : jetons hors STOPWORDS_FR)
    connus / absents du lexique ; `couverture + inconnu = 1` ;
  - `inconnu_declare` : drapeau vrai si la couverture est sous `SEUIL_COUVERTURE` (0,90,
    seuil de garde documenté, paramétrable), ou s'il existe un mot hors lexique, ou un mot
    sans degré, ou aucun mot de contenu ;
  - `confiance` : moyenne sur les mots de contenu de la concentration normalisée
    `1 - H(p)/log(14)` de la distribution par mot (0 pour un mot inconnu ou sans degré ;
    `null` sans mot de contenu). C'est un proxy, pas une probabilité calibrée ;
  - `statut_l3` : par atome, `vrai` si degré (non arrondi) >= `TAU_VRAI`, sinon `inconnu`
    si degré > 0 ou `inconnu_declare`, sinon `faux` (l'absence n'est certifiée qu'à
    couverture complète).

INSTRUMENT. `charger_instrument()` charge `reports/lexique-v14-30k.meta.json` via
`tools/lexique_v14.charger` (qui vérifie format, version, sha256, forme) et construit les
degrés par mot `clip(Ȳ + ligne_du_lexique, 0) / somme` (la prédiction documentée du lexique :
`Ȳ + moyenne des vecteurs`). Les vecteurs du lexique sont centrés (négatifs possibles) ;
la conversion par mot les rend non négatifs et de somme 1.

ENTRÉES. `tools/calibration_v14.py --mesurer` mesure les 3 articles DUDH français (iso3
`fra`, articles 1, 2, 3) de `data/udhr/articles_propres.jsonl` et écrit
`reports/calibration-v14.json` + `work/calibration-v14/`. `--texte "..."` calibre un texte.
La fonction `calibrer_texte` accepte `degres_mots={mot: {atome: float}}` ou `matrice=...,
mots=[...]`.

REFUS NOMMÉS. `RefusCalibration.code` : `CALIB_NAN`, `CALIB_INF`, `CALIB_NEGATIF`,
`CALIB_ATOME`, `CALIB_VALEUR`, `CALIB_FORME`, `CALIB_MOTS_DOUBLONS`, `CALIB_ENTREE`,
`CALIB_LEX_SHA256` (empreinte du lexique altérée), `CALIB_LEXIQUE`, etc.

LIMITES HONNÊTES. Calibration sur le lexique/proxy, pas sur le chef ; pas de rôles ni de
tokenisation du décomposeur (tokenisation regex + liste d'arrêt comme proxy de mots de
contenu) ; la confiance n'est pas validée empiriquement ; aucune intégration au moteur.
Le checkpoint `reports/chef-v14-mlp-torch.npz` peut être testé via `matrice=..., mots=...`
mais n'est ni lu ni requis ici. On ne prétend pas battre le lexique.

USAGE.
  python3 tools/calibration_v14.py --mesurer
  python3 tools/calibration_v14.py --texte "Tous les êtres humains naissent libres..."
  python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json \
      --travail work/calibration-v14
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
import pathlib
import re
import shutil
import sys
import tempfile
import unicodedata

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.lexique_v14 import ATOMES as ATOMES_LEXIQUE  # noqa: E402
from tools.lexique_v14 import charger as charger_lexique_v14  # noqa: E402
from tools.rsn_atomes import (  # noqa: E402
    ATOMES as ATOMES_PRIMES,
    TAU_VRAI,
    melange_caracteres,
    melange_mots,
)

ATOMES = [s for s, _ in ATOMES_PRIMES]
assert ATOMES == list(ATOMES_LEXIQUE), "ordre des 14 atomes incohérent avec lexique_v14"
IDX = {a: i for i, a in enumerate(ATOMES)}
SEUIL_COUVERTURE = 0.90  # seuil de garde documenté (non mesuré), paramétrable
GRAINE_MELANGE = 0
CORPUS_DUDH = RACINE / "data/udhr/articles_propres.jsonl"
META_LEXIQUE = RACINE / "reports/lexique-v14-30k.meta.json"
JSON_DEFAUT = RACINE / "reports/calibration-v14.json"
TRAVAIL_DEFAUT = RACINE / "work/calibration-v14"
CHEF_CHECKPOINT = RACINE / "reports/chef-v14-mlp-torch.npz"

RE_MOT = re.compile(r"[^\W\d_]+", re.UNICODE)
# Proxy de mots de contenu : reprise de `tools/dhatu_v14_fr.py` (STOPWORDS), sans le
# décomposeur ni ses rôles. Il ne sert qu'à exclure les mots fonctionnels du dénominateur.
STOPWORDS_FR = frozenset("""
    le la les de des du un une et en a à au aux que qui quoi dont ou où pour par sur dans avec
    est sont ce cet cette ces il elle ils elles on se sa son ses leur leurs ne pas plus moins
    comme mais si tout tous toute toutes quel quelle quels quelles combien quand comment pourquoi
    l d c j m n s t y qu
""".split())


class RefusCalibration(ValueError):
    """Refus nommé : le code est dans `.code`, le message détaillé dans `.message`."""

    def __init__(self, code: str, message: str = ""):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}" if message else code)


# --------------------------------------------------------------------------- JSON strict


def canonique(objet) -> str:
    """JSON canonique pour les empreintes (clés triées, sans NaN/Infini)."""
    return json.dumps(objet, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False)


def sha_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha_fichier(chemin) -> str:
    return hashlib.sha256(pathlib.Path(chemin).read_bytes()).hexdigest()


def dumps_strict(objet) -> str:
    """JSON strict : indenté, UTF-8 lisible, `allow_nan=False` (aucun NaN/Infinity)."""
    return json.dumps(objet, ensure_ascii=False, indent=1, allow_nan=False)


def relire_strict(texte: str):
    """Relit un JSON en refusant les constantes non standard NaN/Infinity."""
    def _interdit(x):
        raise ValueError(f"JSON non strict : constante {x!r} refusée")
    return json.loads(texte, parse_constant=_interdit)


def ecrire_strict(chemin, objet) -> str:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = dumps_strict(objet) + "\n"
    chemin.write_text(texte, encoding="utf-8")
    return texte


# --------------------------------------------------------------------------- validation


def _nombre_fini(v, ou: str) -> float:
    if isinstance(v, bool) or not isinstance(v, (int, float, np.integer, np.floating)):
        raise RefusCalibration("CALIB_VALEUR", f"{ou} : valeur non numérique {v!r}")
    f = float(v)
    if math.isnan(f):
        raise RefusCalibration("CALIB_NAN", f"{ou} = NaN")
    if math.isinf(f):
        raise RefusCalibration("CALIB_INF", f"{ou} = {'+inf' if f > 0 else '-inf'}")
    if f < 0.0:
        raise RefusCalibration("CALIB_NEGATIF", f"{ou} = {f!r} < 0")
    return f


def _vecteur_mapping(d, mot: str) -> list[float]:
    if not isinstance(d, dict):
        raise RefusCalibration("CALIB_ENTREE", f"degrés du mot {mot!r} : objet attendu, reçu {type(d).__name__}")
    inconnus = sorted(set(d) - set(ATOMES))
    if inconnus:
        raise RefusCalibration("CALIB_ATOME", f"{mot!r} : atome(s) inconnu(s) {inconnus}")
    vec = [0.0] * len(ATOMES)
    for a, v in d.items():
        vec[IDX[a]] = _nombre_fini(v, f"{mot}/{a}")
    return vec


def _normaliser_vecteur(vec: list[float]) -> list[float]:
    s = float(sum(vec))
    if s <= 0.0:
        return [0.0] * len(vec)
    return [float(x) / s for x in vec]


def charger_degres(source, mots=None, normaliser: bool = True) -> dict[str, tuple[float, ...]]:
    """Charge des degrés V14 par mot depuis un mapping ou une matrice + mots.

    - mapping `{mot: {atome: float}}` : atomes absents = 0, atome inconnu refusé ;
    - matrice `(N, 14)` + `mots` (liste de N chaînes) : même représentation en sortie.
    Les valeurs sont finies, non négatives ; chaque vecteur est normalisé à somme 1 (un
    vecteur nul reste nul). Refus nommés : CALIB_NAN, CALIB_INF, etc.
    """
    if mots is None:
        if not isinstance(source, dict):
            raise RefusCalibration("CALIB_ENTREE",
                                   "mapping {mot: {atome: float}} attendu quand mots est absent "
                                   "(ou fournir matrice=... et mots=[...])")
        out: dict[str, tuple[float, ...]] = {}
        for mot, d in source.items():
            if not isinstance(mot, str) or not mot:
                raise RefusCalibration("CALIB_MOT", f"mot invalide : {mot!r}")
            vec = _vecteur_mapping(d, mot)
            out[mot] = tuple(_normaliser_vecteur(vec) if normaliser else vec)
        return out
    if isinstance(mots, (str, bytes)) or not hasattr(mots, "__len__"):
        raise RefusCalibration("CALIB_MOTS", "mots doit être une liste de chaînes")
    mots = list(mots)
    try:
        arr = np.asarray(source, dtype=float)
    except (TypeError, ValueError) as e:
        raise RefusCalibration("CALIB_ENTREE", f"matrice illisible : {e}") from e
    if arr.ndim != 2 or arr.shape[1] != len(ATOMES):
        raise RefusCalibration("CALIB_FORME",
                               f"matrice de forme {arr.shape} != (N, {len(ATOMES)})")
    if len(mots) != arr.shape[0]:
        raise RefusCalibration("CALIB_FORME",
                               f"{len(mots)} mots pour {arr.shape[0]} lignes de matrice")
    out = {}
    vus = set()
    for i, mot in enumerate(mots):
        if not isinstance(mot, str) or not mot:
            raise RefusCalibration("CALIB_MOT", f"mot {i} invalide : {mot!r}")
        if mot in vus:
            raise RefusCalibration("CALIB_MOTS_DOUBLONS", f"mot dupliqué dans mots : {mot!r}")
        vus.add(mot)
        row = arr[i]
        if np.isnan(row).any():
            j = int(np.where(np.isnan(row))[0][0])
            raise RefusCalibration("CALIB_NAN", f"{mot}/{ATOMES[j]} = NaN")
        if np.isinf(row).any():
            j = int(np.where(np.isinf(row))[0][0])
            raise RefusCalibration("CALIB_INF", f"{mot}/{ATOMES[j]} = {'+inf' if row[j] > 0 else '-inf'}")
        if (row < 0.0).any():
            j = int(np.where(row < 0.0)[0][0])
            raise RefusCalibration("CALIB_NEGATIF", f"{mot}/{ATOMES[j]} = {float(row[j])!r} < 0")
        vec = [float(x) for x in row]
        out[mot] = tuple(_normaliser_vecteur(vec) if normaliser else vec)
    return out


# --------------------------------------------------------------------------- instrument


def degres_depuis_lexique(lexique: dict, ybar) -> dict[str, tuple[float, ...]]:
    """Convertit les lignes centrées du lexique en degrés par mot non négatifs, somme 1.

    `p_mot = clip(Ȳ + ligne, 0) / somme` : c'est la prédiction documentée du lexique
    (`Ȳ + moyenne des vecteurs`). Les lignes du lexique étant centrées (négatives
    possibles), Ȳ est indispensable.
    """
    if not isinstance(ybar, (list, tuple)) or len(ybar) != len(ATOMES):
        raise RefusCalibration("CALIB_LEXIQUE", f"ybar doit avoir {len(ATOMES)} valeurs")
    y = [_nombre_fini(v, f"ybar[{i}]") for i, v in enumerate(ybar)]
    if sum(y) <= 0.0:
        raise RefusCalibration("CALIB_LEXIQUE", "ybar de somme nulle")
    out: dict[str, tuple[float, ...]] = {}
    for mot, d in lexique.items():
        if not isinstance(d, dict):
            raise RefusCalibration("CALIB_LEXIQUE", f"vecteur lexique invalide pour {mot!r}")
        vec = list(y)
        for a, v in d.items():
            if a not in IDX:
                raise RefusCalibration("CALIB_ATOME", f"lexique {mot!r} : atome inconnu {a!r}")
            f = float(v)
            if not math.isfinite(f):
                raise RefusCalibration("CALIB_LEXIQUE", f"lexique {mot!r}/{a} non fini : {f!r}")
            vec[IDX[a]] += f
        vec = [0.0 if x <= 0.0 else x for x in vec]
        out[mot] = tuple(_normaliser_vecteur(vec))
    return out


def charger_instrument(meta_chemin=None) -> dict:
    """Charge le lexique consolidé, vérifie son sha256 et construit les degrés par mot."""
    meta_chemin = pathlib.Path(meta_chemin or META_LEXIQUE)
    if not meta_chemin.exists():
        raise RefusCalibration("CALIB_LEXIQUE", f"méta du lexique introuvable : {meta_chemin}")
    try:
        meta = json.loads(meta_chemin.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise RefusCalibration("CALIB_LEXIQUE", f"méta illisible : {e}") from e
    npz = meta_chemin.parent / str(meta.get("npz", ""))
    if not meta.get("npz") or not npz.exists():
        raise RefusCalibration("CALIB_LEX_FICHIER", f"npz du lexique introuvable : {npz}")
    sha_attendu = meta.get("sha256")
    if not isinstance(sha_attendu, str) or len(sha_attendu) != 64:
        raise RefusCalibration("CALIB_LEX_SHA256", f"sha256 absent ou malformé : {sha_attendu!r}")
    sha_calcule = sha_fichier(npz)
    if sha_calcule != sha_attendu:
        raise RefusCalibration("CALIB_LEX_SHA256",
                               f"LEX_SHA256 : attendu {sha_attendu}, calculé {sha_calcule}")
    try:
        lexique, ybar = charger_lexique_v14(meta_chemin, avec_ybar=True)
    except ValueError as e:
        msg = str(e)
        code = "CALIB_LEX_SHA256" if "LEX_SHA256" in msg else "CALIB_LEXIQUE"
        raise RefusCalibration(code, msg) from e
    degres = degres_depuis_lexique(lexique, ybar)
    return {
        "meta": meta,
        "meta_chemin": str(meta_chemin),
        "npz_chemin": str(npz),
        "sha256_attendu": sha_attendu,
        "sha256_calcule": sha_calcule,
        "sha256_verifie": sha_calcule == sha_attendu,
        "lexique": lexique,
        "ybar": [float(x) for x in ybar],
        "degres_par_mot": degres,
    }


# --------------------------------------------------------------------------- tête de calibration


def tokeniser_texte(texte: str) -> list[str]:
    """Tokenisation minimale : NFC, lettres Unicode uniquement, minuscules.

    Les élisions sont coupées (« l'homme » → `l`, `homme`). Ce n'est pas la tokenisation
    du décomposeur (limite déclarée).
    """
    if not isinstance(texte, str):
        raise RefusCalibration("CALIB_TEXTE", f"texte doit être une chaîne, reçu {type(texte).__name__}")
    return [m.group(0).lower() for m in RE_MOT.finditer(unicodedata.normalize("NFC", texte))]


def est_mot_contenu(mot: str) -> bool:
    return len(mot) >= 2 and mot not in STOPWORDS_FR


def _entropie_normalisee(vec: tuple[float, ...] | list[float]) -> float:
    s = float(sum(vec))
    if s <= 0.0:
        return 0.0
    p = [x / s for x in vec if x > 0.0]
    e = -sum(x * math.log(x) for x in p)
    c = 1.0 - e / math.log(len(ATOMES))
    return max(0.0, min(1.0, c))


def _quantile(trie: list[float], q: float):
    if not trie:
        return None
    if len(trie) == 1:
        return float(trie[0])
    pos = (len(trie) - 1) * q
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    frac = pos - lo
    return float(trie[lo] * (1.0 - frac) + trie[hi] * frac)


def _stats(valeurs: list[float]) -> dict:
    if not valeurs:
        return {"n": 0, "min": None, "p25": None, "mediane": None, "p75": None,
                "max": None, "moyenne": None}
    trie = sorted(float(x) for x in valeurs)
    return {
        "n": len(trie),
        "min": round(trie[0], 4),
        "p25": round(_quantile(trie, 0.25), 4),
        "mediane": round(_quantile(trie, 0.50), 4),
        "p75": round(_quantile(trie, 0.75), 4),
        "max": round(trie[-1], 4),
        "moyenne": round(sum(trie) / len(trie), 4),
    }


def _arrondir_degres(raw: list[float]) -> dict[str, float]:
    """Arrondit à 6 décimales et ajuste le plus grand atome pour que la somme reste 1."""
    vals = [round(float(x), 6) for x in raw]
    vals = [0.0 if v == 0 else v for v in vals]
    s = sum(vals)
    if s > 0.0:
        imax = max(range(len(vals)), key=lambda i: vals[i])
        vals[imax] = round(vals[imax] + (1.0 - s), 6)
        if vals[imax] < 0.0:  # ne devrait pas arriver après normalisation
            vals[imax] = 0.0
    return {a: vals[i] for i, a in enumerate(ATOMES)}


def calibrer_texte(texte: str, instrument: dict, degres_mots=None, matrice=None, mots=None,
                   seuil_couverture: float = SEUIL_COUVERTURE, tau: float = TAU_VRAI,
                   langue: str = "fra", retour_confiances: bool = False) -> dict:
    """Calibre un texte : degrés normalisés, couverture, inconnu, confiance, statut Ł3.

    `instrument` vient de `charger_instrument()` (ou un dict `{lexique, degres_par_mot}`).
    Si `degres_mots`/`matrice+mots` est fourni, ces degrés par mot remplacent ceux du
    lexique pour l'agrégation ; la couverture reste mesurée contre le lexique.
    """
    if not isinstance(instrument, dict) or "lexique" not in instrument:
        raise RefusCalibration("CALIB_INSTRUMENT",
                               "instrument attendu : dict issu de charger_instrument()")
    if not isinstance(seuil_couverture, (int, float)) or isinstance(seuil_couverture, bool) \
            or not math.isfinite(float(seuil_couverture)) or not (0.0 <= float(seuil_couverture) <= 1.0):
        raise RefusCalibration("CALIB_SEUIL", f"seuil_couverture invalide : {seuil_couverture!r}")
    if not isinstance(tau, (int, float)) or isinstance(tau, bool) \
            or not math.isfinite(float(tau)) or float(tau) < 0.0:
        raise RefusCalibration("CALIB_TAU", f"tau invalide : {tau!r}")
    if (matrice is None) != (mots is None):
        raise RefusCalibration("CALIB_ENTREE", "matrice et mots doivent être fournis ensemble")
    if degres_mots is not None and (matrice is not None or mots is not None):
        raise RefusCalibration("CALIB_ENTREE", "fournir degres_mots OU matrice+mots, pas les deux")
    if matrice is not None:
        degres_mots = charger_degres(matrice, mots=mots)
    elif degres_mots is not None:
        if not isinstance(degres_mots, dict):
            raise RefusCalibration("CALIB_ENTREE",
                                   "degres_mots doit être un mapping {mot: {atome: float}} ; "
                                   "pour une matrice utiliser matrice=... et mots=[...]")
        degres_mots = charger_degres(degres_mots)
    else:
        degres_mots = instrument.get("degres_par_mot")
        if degres_mots is None:
            raise RefusCalibration("CALIB_DEGRES",
                                   "aucun degré par mot : fournir degres_mots ou un instrument avec degres_par_mot")

    lexique = instrument["lexique"]
    jetons = tokeniser_texte(texte)
    contenus = [m for m in jetons if est_mot_contenu(m)]

    nb_connus = 0
    nb_hors = 0
    nb_sans_degres = 0
    hors = set()
    somme = [0.0] * len(ATOMES)
    confiances_tokens: list[float] = []
    confiances_avec_degres: list[float] = []
    n_avec_degres = 0

    for mot in contenus:
        dans_lex = mot in lexique
        if dans_lex:
            nb_connus += 1
        else:
            nb_hors += 1
            hors.add(mot)
        vec = degres_mots.get(mot) if isinstance(degres_mots, dict) else None
        if vec is None or sum(float(x) for x in vec) <= 0.0:
            if dans_lex:
                nb_sans_degres += 1
            confiances_tokens.append(0.0)
            continue
        vec_n = _normaliser_vecteur([float(x) for x in vec])
        for i, x in enumerate(vec_n):
            somme[i] += x
        c = _entropie_normalisee(vec_n)
        confiances_tokens.append(c)
        confiances_avec_degres.append(c)
        n_avec_degres += 1

    n_contenus = len(contenus)
    if n_contenus:
        couv_brute = nb_connus / n_contenus
        inc_brut = 1.0 - couv_brute
    else:
        couv_brute, inc_brut = 0.0, 1.0
    inconnu_arrondi = round(inc_brut, 4)
    couverture_arrondie = round(1.0 - inconnu_arrondi, 4)
    if n_contenus == 0:
        couverture_arrondie = 0.0

    # sensibilité : tous les jetons, sans proxy de mots de contenu
    if jetons:
        couv_tous = sum(1 for m in jetons if m in lexique) / len(jetons)
    else:
        couv_tous = 0.0
    couv_tous_arr = round(couv_tous, 4)
    inc_tous_arr = round(1.0 - couv_tous_arr, 4)

    inconnu_declare = bool(
        n_contenus == 0 or couv_brute < float(seuil_couverture) or nb_hors > 0 or nb_sans_degres > 0
    )
    couverture_sous_seuil = bool(n_contenus == 0 or couv_brute < float(seuil_couverture))

    total = sum(somme)
    if total > 0.0:
        raw = [x / total for x in somme]
    else:
        raw = [0.0] * len(ATOMES)
    degres = _arrondir_degres(raw)

    statut_l3 = {}
    for i, a in enumerate(ATOMES):
        v = raw[i]
        if v >= float(tau):
            statut_l3[a] = "vrai"
        elif v > 0.0 or inconnu_declare:
            statut_l3[a] = "inconnu"
        else:
            statut_l3[a] = "faux"
    compte = {"vrai": 0, "inconnu": 0, "faux": 0}
    for s in statut_l3.values():
        compte[s] += 1

    confiance = None
    if confiances_tokens:
        confiance = round(sum(confiances_tokens) / len(confiances_tokens), 4)
    confiance_avec_degres = None
    if confiances_avec_degres:
        confiance_avec_degres = round(sum(confiances_avec_degres) / len(confiances_avec_degres), 4)

    resultat = {
        "degres": degres,
        "confiance": confiance,
        "inconnu": inconnu_arrondi,
        "couverture": couverture_arrondie,
        "statut_l3": statut_l3,
        "langue": langue,
        "tau_vrai": float(tau),
        "seuil_couverture": float(seuil_couverture),
        "inconnu_declare": inconnu_declare,
        "couverture_sous_seuil": couverture_sous_seuil,
        "jetons": len(jetons),
        "mots_contenu": n_contenus,
        "mots_connus": nb_connus,
        "mots_hors_lexique": nb_hors,
        "mots_sans_degres": nb_sans_degres,
        "hors_lexique": sorted(hors),
        "couverture_tous_jetons": couv_tous_arr,
        "inconnu_tous_jetons": inc_tous_arr,
        "degres_somme": round(sum(degres.values()), 6),
        "confiance_moyenne_avec_degres": confiance_avec_degres,
        "n_mots_avec_degres": n_avec_degres,
        "confiance_distribution": {
            "mots_contenu": _stats(confiances_tokens),
            "mots_avec_degres": _stats(confiances_avec_degres),
        },
        "statut_l3_compte": compte,
        "sha256_texte": sha_texte(texte),
    }
    if retour_confiances:
        resultat["confiances_par_mot"] = [round(x, 6) for x in confiances_tokens]
    return resultat


# --------------------------------------------------------------------------- mesure


def charger_articles_fra(chemin=CORPUS_DUDH, iso3: str = "fra", arts=(1, 2, 3)) -> dict[int, dict]:
    chemin = pathlib.Path(chemin)
    if not chemin.exists():
        raise RefusCalibration("CALIB_CORPUS", f"corpus introuvable : {chemin}")
    voulus = set(int(a) for a in arts)
    trouves: dict[int, dict] = {}
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        if not ligne.strip():
            continue
        try:
            o = json.loads(ligne)
        except json.JSONDecodeError as e:
            raise RefusCalibration("CALIB_CORPUS", f"ligne JSONL illisible : {e}") from e
        if o.get("iso3") == iso3 and o.get("art") in voulus:
            art = int(o["art"])
            if art in trouves:
                raise RefusCalibration("CALIB_CORPUS", f"article {iso3}/{art} dupliqué")
            trouves[art] = o
    manquants = sorted(voulus - set(trouves))
    if manquants:
        raise RefusCalibration("CALIB_CORPUS", f"articles {iso3} manquants : {manquants}")
    return dict(sorted(trouves.items()))


def _sous_ensemble_annotation(r: dict) -> dict:
    return {k: r[k] for k in ("degres", "confiance", "inconnu", "couverture", "statut_l3",
                              "inconnu_declare", "couverture_sous_seuil", "statut_l3_compte",
                              "confiance_distribution")}


def _controle_refus_sha256(instrument_meta=None) -> dict:
    meta_src = pathlib.Path(instrument_meta or META_LEXIQUE)
    with tempfile.TemporaryDirectory(prefix="calib-v14-") as t:
        t = pathlib.Path(t)
        meta = json.loads(meta_src.read_text(encoding="utf-8"))
        npz_src = meta_src.parent / meta["npz"]
        meta_dst = t / meta_src.name
        npz_dst = t / meta["npz"]
        shutil.copy2(meta_src, meta_dst)
        data = bytearray(npz_src.read_bytes())
        if data:
            data[len(data) // 2] ^= 0x01
        npz_dst.write_bytes(bytes(data))
        try:
            charger_instrument(meta_dst)
            return {"refuse": False, "code": None, "message": "aucun refus (ANOMALIE)"}
        except RefusCalibration as e:
            return {"refuse": True, "code": e.code, "message": str(e)}


def mesurer(meta_chemin=META_LEXIQUE, corpus=CORPUS_DUDH, arts=(1, 2, 3),
            seuil_couverture: float = SEUIL_COUVERTURE) -> tuple[dict, dict]:
    """Mesure la calibration sur les articles demandés ; rend (résultat JSON, détail travail)."""
    instrument = charger_instrument(meta_chemin)
    articles_src = charger_articles_fra(corpus, iso3="fra", arts=arts)
    resultats = []
    detail_articles = {}
    hashes_repetition = {}
    melanges = []
    confiances_pool: list[float] = []
    for art, o in articles_src.items():
        texte = o["texte"]
        r1 = calibrer_texte(texte, instrument, seuil_couverture=seuil_couverture, langue="fra",
                            retour_confiances=True)
        r2 = calibrer_texte(texte, instrument, seuil_couverture=seuil_couverture, langue="fra",
                            retour_confiances=True)
        ident = canonique(r1) == canonique(r2)
        hashes_repetition[str(art)] = {"identique": ident, "sha256": sha_texte(canonique(r1))}
        confiances_pool.extend(r1.get("confiances_par_mot", []))
        # mélange de mots : le sac est invariant (contrôle attendu)
        mix = melange_mots(texte, GRAINE_MELANGE)
        rm = calibrer_texte(mix, instrument, seuil_couverture=seuil_couverture, langue="fra")
        melanges.append({
            "art": art,
            "identique": _sous_ensemble_annotation(r1) == _sous_ensemble_annotation(rm),
            "couverture": rm["couverture"],
            "confiance": rm["confiance"],
        })
        # résultat publié (sans la liste interne des confiances par mot)
        detail = dict(r1)
        public = {k: v for k, v in r1.items() if k != "confiances_par_mot"}
        detail["source"] = {k: o.get(k) for k in ("fichier", "iso3", "nom", "art", "variante")}
        public["art"] = art
        public["source"] = {k: o.get(k) for k in ("fichier", "iso3", "nom", "art", "variante")}
        detail_articles[str(art)] = detail
        resultats.append(public)

    # contrôles négatifs
    nonce = "zorglub xanadu qwerty blorft zzzzz qqqqq xxxxx"
    r_nonce = calibrer_texte(nonce, instrument, seuil_couverture=seuil_couverture, langue="fra")
    arts_chars = []
    for g in (0, 1):
        r_mix_c = calibrer_texte(melange_caracteres(articles_src[arts[0]]["texte"], g),
                                 instrument, seuil_couverture=seuil_couverture, langue="fra")
        arts_chars.append({"graine": g, "couverture": r_mix_c["couverture"],
                           "inconnu": r_mix_c["inconnu"], "confiance": r_mix_c["confiance"],
                           "statut_l3_compte": r_mix_c["statut_l3_compte"],
                           "degres_somme": r_mix_c["degres_somme"]})

    refus_nan = _capturer_refus(lambda: calibrer_texte(
        "droits", instrument, degres_mots={"droits": {"∃": float("nan")}},
        seuil_couverture=seuil_couverture))
    refus_inf = _capturer_refus(lambda: calibrer_texte(
        "droits", instrument, degres_mots={"droits": {"∃": float("inf")}},
        seuil_couverture=seuil_couverture))
    refus_sha = _controle_refus_sha256(meta_chemin)

    res = {
        "schema": "drave.calibration-v14",
        "version": 1,
        "date": datetime.date.today().isoformat(),
        "ligne_roadmap": "N6.6f",
        "statut": "tete_calibration_lexique_proxy_non_integree",
        "instrument": {
            "lexique_npz": str(pathlib.Path(instrument["npz_chemin"]).resolve().relative_to(RACINE))
            if pathlib.Path(instrument["npz_chemin"]).resolve().is_relative_to(RACINE)
            else str(instrument["npz_chemin"]),
            "lexique_meta": str(pathlib.Path(instrument["meta_chemin"]).resolve().relative_to(RACINE))
            if pathlib.Path(instrument["meta_chemin"]).resolve().is_relative_to(RACINE)
            else str(instrument["meta_chemin"]),
            "sha256_attendu": instrument["sha256_attendu"],
            "sha256_calcule": instrument["sha256_calcule"],
            "sha256_verifie": instrument["sha256_verifie"],
            "mots": len(instrument["lexique"]),
            "atomes": len(ATOMES),
            "ybar_somme": round(sum(instrument["ybar"]), 6),
            "conversion_par_mot": "clip(Ȳ + ligne_du_lexique, 0) / somme",
            "confiance_par_mot": "1 - H(p)/log(14) (concentration normalisée)",
        },
        "parametres": {
            "tau_vrai": float(TAU_VRAI),
            "source_tau": "tools/rsn_atomes.py:TAU_VRAI",
            "seuil_couverture": float(seuil_couverture),
            "seuil_couverture_note": "seuil de garde documenté (non mesuré), paramétrable",
            "tokenisation": "NFC + minuscules + regex lettres Unicode [^\\W\\d_]+ (élisions coupées)",
            "mots_contenu": "proxy jetons de longueur >= 2 hors STOPWORDS_FR (repris de dhatu_v14_fr.py)",
            "normalisation_degres": "moyenne des distributions par mot des mots de contenu avec degré ; somme 1 ; arrondi 6 + ajustement du plus grand atome",
            "statut_l3_regle": "vrai si degre_non_arrondi >= tau_vrai ; sinon inconnu si degre > 0 ou inconnu_declare ; sinon faux",
            "inconnu_declare_regle": "couverture < seuil_couverture ou mot hors lexique ou mot sans degre ou aucun mot de contenu",
            "graine_melange": GRAINE_MELANGE,
        },
        "corpus": {
            "source": "data/udhr/articles_propres.jsonl",
            "source_sha256": sha_fichier(corpus),
            "iso3": "fra",
            "articles": list(arts),
            "textes_sha256": {str(a): sha_texte(o["texte"]) for a, o in articles_src.items()},
        },
        "articles": resultats,
        "agregat": {
            "couverture_moyenne": round(sum(r["couverture"] for r in resultats) / len(resultats), 4),
            "inconnu_moyen": round(sum(r["inconnu"] for r in resultats) / len(resultats), 4),
            "confiance_moyenne": round(sum(r["confiance"] for r in resultats if r["confiance"] is not None)
                                       / max(1, sum(1 for r in resultats if r["confiance"] is not None)), 4),
            "statut_l3_total": {
                s: sum(r["statut_l3_compte"][s] for r in resultats)
                for s in ("vrai", "inconnu", "faux")
            },
            "articles_inconnu_declare": sum(1 for r in resultats if r["inconnu_declare"]),
            "confiance_distribution_pool": _stats(confiances_pool),
        },
        "controles": {
            "determinisme": {
                "repetitions": 2,
                "identique": all(v["identique"] for v in hashes_repetition.values()),
                "par_article": hashes_repetition,
            },
            "melange_mots": {
                "attendu": "annotation invariante (sac de mots)",
                "identique": all(m["identique"] for m in melanges),
                "par_article": melanges,
            },
            "hors_lexique": {
                "texte": nonce,
                "couverture": r_nonce["couverture"],
                "inconnu": r_nonce["inconnu"],
                "confiance": r_nonce["confiance"],
                "inconnu_declare": r_nonce["inconnu_declare"],
                "statut_l3_compte": r_nonce["statut_l3_compte"],
                "degres_somme": r_nonce["degres_somme"],
                "couverture_nulle": r_nonce["couverture"] == 0.0,
                "inconnu_eleve": r_nonce["inconnu"] >= 0.9,
            },
            "melange_caracteres": {
                "attendu": "couverture ~0 et inconnu eleve",
                "graines": arts_chars,
                "couverture_nulle": any(x["couverture"] == 0.0 for x in arts_chars),
                "inconnu_eleve": all(x["inconnu"] >= 0.9 for x in arts_chars),
            },
            "refus_nan": refus_nan,
            "refus_inf": refus_inf,
            "refus_sha256": refus_sha,
            "json_strict": {"allow_nan": False, "verifie": True},
        },
        "limites": [
            "calibration sur le lexique/proxy, pas sur le chef v14",
            "pas de roles ni de tokenisation du decomposeur (regex + STOPWORDS_FR comme proxy)",
            "confiance = concentration normalisee par mot, non validee empiriquement",
            "seuil de couverture 0,90 = garde documentee, non mesuree",
            "aucune integration dans le moteur, aucun golden des 3 articles",
            "checkpoint chef-v14-mlp-torch present mais non consomme/evalue ici",
            "le lexique reste l'instrument de reference ; on ne pretend pas le battre",
        ],
    }
    # vérifie que le JSON du résultat est strict (sérialisation sans NaN/Infinity)
    relire_strict(dumps_strict(res))
    detail = {
        "articles": detail_articles,
        "controles": res["controles"],
        "instrument": {k: instrument[k] for k in ("meta_chemin", "npz_chemin", "sha256_attendu",
                                                  "sha256_calcule", "sha256_verifie")},
    }
    return res, detail


def _capturer_refus(fn) -> dict:
    try:
        fn()
        return {"refuse": False, "code": None, "message": "aucun refus (ANOMALIE)"}
    except RefusCalibration as e:
        return {"refuse": True, "code": e.code, "message": str(e)}


# --------------------------------------------------------------------------- CLI


def _resume_texte(r: dict) -> str:
    st = r["statut_l3_compte"]
    deg = ", ".join(f"{a}={r['degres'][a]:.4f}" for a in ATOMES)
    return (
        f"jetons={r['jetons']} contenu={r['mots_contenu']} connus={r['mots_connus']} "
        f"couverture={r['couverture']:.4f} inconnu={r['inconnu']:.4f} "
        f"inconnu_declare={r['inconnu_declare']} confiance={r['confiance']} "
        f"statut_l3={st['vrai']}v/{st['inconnu']}i/{st['faux']}f\n"
        f"degres: {deg}"
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tête de calibration V14 (contrat RSN, lexique consolidé)")
    ap.add_argument("--mesurer", action="store_true", help="mesure les 3 articles DUDH fra")
    ap.add_argument("--texte", default=None, help="calibre un texte unique")
    ap.add_argument("--meta", default=str(META_LEXIQUE), help="méta du lexique consolidé")
    ap.add_argument("--corpus", default=str(CORPUS_DUDH), help="JSONL DUDH")
    ap.add_argument("--arts", default="1,2,3", help="articles séparés par des virgules")
    ap.add_argument("--iso3", default="fra")
    ap.add_argument("--seuil-couverture", type=float, default=SEUIL_COUVERTURE)
    ap.add_argument("--json", default=str(JSON_DEFAUT))
    ap.add_argument("--travail", default=str(TRAVAIL_DEFAUT))
    ap.add_argument("--langue", default="fra")
    a = ap.parse_args(argv)
    try:
        if a.texte is not None:
            instrument = charger_instrument(a.meta)
            r = calibrer_texte(a.texte, instrument, seuil_couverture=a.seuil_couverture, langue=a.langue)
            if a.json:
                ecrire_strict(a.json, r)
            print(_resume_texte(r))
            return 0
        if not a.mesurer:
            ap.print_help()
            return 2
        arts = tuple(int(x) for x in a.arts.split(",") if x.strip())
        res, detail = mesurer(a.meta, a.corpus, arts=arts, seuil_couverture=a.seuil_couverture)
        texte_json = ecrire_strict(a.json, res)
        relire_strict(texte_json)
        # fichiers de travail
        travail = pathlib.Path(a.travail)
        (travail / "articles").mkdir(parents=True, exist_ok=True)
        for art, d in detail["articles"].items():
            ecrire_strict(travail / "articles" / f"fra-art{art}.json", d)
        ecrire_strict(travail / "controles.json", detail["controles"])
        ecrire_strict(travail / "instrument.json", detail["instrument"])
        empreintes = {
            "date": datetime.date.today().isoformat(),
            "commande": "python3 tools/calibration_v14.py --mesurer",
            "sha256": {
                "reports/calibration-v14.json": sha_texte(texte_json),
                "reports/calibration-v14.json_octets": len(texte_json.encode("utf-8")),
                "tools/calibration_v14.py": sha_fichier(pathlib.Path(__file__)),
                "reports/lexique-v14-30k.npz": sha_fichier(pathlib.Path(res["instrument"]["lexique_npz"])),
                "reports/lexique-v14-30k.meta.json": sha_fichier(pathlib.Path(res["instrument"]["lexique_meta"])),
                "data/udhr/articles_propres.jsonl": res["corpus"]["source_sha256"],
            },
            "repetition": res["controles"]["determinisme"],
        }
        ecrire_strict(travail / "empreintes.json", empreintes)
        # sortie lisible
        for r in res["articles"]:
            print(f"[art {r['art']}] " + _resume_texte(r))
        ag = res["agregat"]
        print(f"[agregat] couverture_moyenne={ag['couverture_moyenne']} "
              f"inconnu_moyen={ag['inconnu_moyen']} confiance_moyenne={ag['confiance_moyenne']} "
              f"statut_l3_total={ag['statut_l3_total']} "
              f"articles_inconnu_declare={ag['articles_inconnu_declare']}/{len(res['articles'])}")
        c = res["controles"]
        print(f"[controles] determinisme={c['determinisme']['identique']} "
              f"melange_mots={c['melange_mots']['identique']} "
              f"hors_lexique_cov={c['hors_lexique']['couverture']} "
              f"melange_caracteres_cov_zero={c['melange_caracteres']['couverture_nulle']} "
              f"refus_nan={c['refus_nan']['code']} refus_inf={c['refus_inf']['code']} "
              f"refus_sha256={c['refus_sha256']['code']} "
              f"json_strict={c['json_strict']['verifie']}")
        return 0
    except RefusCalibration as e:
        print(f"REFUS {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
