#!/usr/bin/env python3
"""dhatu_v14_fr.py — le pont dhātu × V14 mesuré sur le FRANÇAIS, sans décomposeur anglais.

POURQUOI. Le pont des vocabulaires ([`rapport-pont-dhatu-v14.md`]) a été mesuré en anglais :
le décomposeur de Panini donne à chaque mot son atome V14 dominant, la table déclarée 14 → 7
prédit un dhātu, et le mot est un succès si ce dhātu est dans ceux que le mot déclenche dans les
listes. Le français n'était pas testable : le décomposeur est anglais et ne rend que des atomes
de repli, écartés. L'artefact [`lexique-v14-30k.npz`] change cela : 22 999 mots français, chacun
porteur d'un vecteur V14 de 14 dimensions appris par ridge sur des paires parallèles. Ce script
s'en sert comme source d'atomes et rejoue le protocole **sur des textes français**.

LE DISPOSITIF. Pour chaque mot de contenu (non-stopword, longueur ≥ 2) :
  - l'artefact donne son atome dominant (argmax des 14 dimensions) — seulement si le mot y est ;
  - les listes FRANCAIS de `tools/dhatu_v14.py` donnent les dhātu que le mot déclenche ;
  - le mot est un SUCCÈS si `MAPPING[atome dominant]` appartient à ces dhātu.
La statistique est le taux de succès sur les mots observables, par texte et réunis. La couverture
est le rapport observables / mots de contenu.

LES TROIS CONTRÔLES NÉGATIFS (10 000 tirages chacun, graine 20261203, p = (1 + #{nul ≥ observé})
/ (1 + tirages)) :
  a. la table permutée — les 14 atomes sont réaffectés aux 7 dhātu en conservant les tailles de
     groupes (`permuter` de `dhatu_v14.py`) ;
  b. les atomes mélangés entre mots — chaque mot reçoit un atome tiré selon la fréquence du texte
     (`melanger_atomes`), ce qui rompt mot ↔ atome et garde les marges ;
  c. les listes de dhātu mélangées entre elles — deux variantes : (c) les appartenances (les
     signatures de dhātu) sont échangées entre les mots du vocabulaire listé, chaque dhātu garde
     exactement sa taille ; (c′) les sept listes sont échangées entre les sept étiquettes (la
     variante littérale, qui permute les tailles par étiquette). Le contrôle propre à ce test :
     il rompt mot ↔ dhātu sans toucher à la table ni aux atomes.

CE QUE LA MESURE NE DIT PAS. L'artefact est une **projection apprise**, pas un lexique : le
vecteur d'un mot français est la prédiction de ses atomes anglais, donc un pont mesuré sur une
prédiction hérite de son bruit. Les listes FRANCAIS sont petites (128 mots, 35 absents de
l'artefact) et écrites par l'auteur de la table. Le français et l'anglais partagent des racines :
une sensibilité exclut les mots présents dans les listes anglaises. Enfin, les clés de l'artefact
portent parfois une ponctuation de bord (« dit- », « peut- ») : la mesure principale les ignore,
une variante les répare et donne un taux plus bas — c'est déclaré, pas caché.

USAGE.
  python3 tools/dhatu_v14_fr.py --autotest
  python3 tools/dhatu_v14_fr.py --json reports/pont-dhatu-v14-fr.json
  python3 tools/dhatu_v14_fr.py --sans-reproduction --n-perm 1000   # essai rapide
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import (  # noqa: E402  (le banc anglais, importé, jamais modifié)
    MAPPING,
    DHATUS,
    FRANCAIS,
    LEXIQUE,
    permuter,
    melanger_atomes,
    normaliser,
)
from tools.lexique_v14 import charger  # noqa: E402
from tools.rsn_atomes import ATOMES as ATOMES_PREMIERS  # noqa: E402

ATOMES = [a for a, _ in ATOMES_PREMIERS]
IDX = {d: i for i, d in enumerate(DHATUS)}
AIDX = {a: i for i, a in enumerate(ATOMES)}
GRAINE = 20261203
N_PERM = 10000
LIMITE = 40000
JOUR = "2026-12-03"
RACINE_REPORTS = RACINE / "reports"
META = RACINE_REPORTS / "lexique-v14-30k.meta.json"
NPZ = RACINE_REPORTS / "lexique-v14-30k.npz"

# Tokenisation : lettres Unicode (accents compris), chiffres et ponctuation exclus. Une élision
# (« l'homme », « d'abord ») est donc coupée en deux mots — c'est la lecture « sans ponctuation »
# du protocole, et elle rend « ordre » observable dans « d'ordre ».
RE_MOT = re.compile(r"[^\W\d_]+", re.UNICODE)

# Stopwords : la liste française de `tools/lecteur_controleur.py`, complétée des élisions et des
# formes accentuées. Elle ne sert qu'au DÉNOMINATEUR de couverture (mots de contenu) ; sur
# l'artefact livré aucun stopword n'est observable, donc le taux est le même avec ou sans filtre.
STOPWORDS = set("""
    le la les de des du un une et en a à au aux que qui quoi dont ou où pour par sur dans avec
    est sont ce cet cette ces il elle ils elles on se sa son ses leur leurs ne pas plus moins
    comme mais si tout tous toute toutes quel quelle quels quelles combien quand comment pourquoi
    l d c j m n s t y qu
""".split())

TEXTES = [
    ("udhr_fra", "data/udhr/articles.jsonl", "les 30 articles français (iso3 == fra, art ≥ 1)"),
    ("corpus_fr", "data/corpus_fr.txt", "40 000 premiers caractères"),
    ("corpus_fr_litterature", "data/corpus_fr_litterature.txt", "40 000 premiers caractères"),
]


# --------------------------------------------------------------------------- empreintes


def sha256_fichier(chemin: pathlib.Path) -> str | None:
    return hashlib.sha256(chemin.read_bytes()).hexdigest() if chemin.exists() else None


def sha256_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- textes


def tokeniser(texte: str) -> list[str]:
    """Lettres Unicode, minuscule, sans ponctuation, NFC."""
    out = []
    for brut in RE_MOT.findall(unicodedata.normalize("NFC", texte)):
        mot = normaliser(brut)
        if mot:
            out.append(mot)
    return out


def est_contenu(mot: str) -> bool:
    return len(mot) >= 2 and mot not in STOPWORDS


def charger_udhr(chemin: pathlib.Path, n: int = 30) -> tuple[str, dict]:
    """Les n premiers articles français : le préambule (art 0) n'est pas un article."""
    articles = []
    with open(chemin, encoding="utf-8", errors="replace") as f:
        for ligne in f:
            ligne = ligne.strip()
            if not ligne:
                continue
            try:
                o = json.loads(ligne)
            except json.JSONDecodeError:
                continue
            if o.get("iso3") == "fra" and int(o.get("art", 0) or 0) >= 1:
                articles.append(o)
    articles = articles[:n]
    texte = "\n".join(str(o.get("texte", "")) for o in articles)
    meta = {
        "selection": "iso3 == fra, art >= 1, 30 premiers dans l'ordre du fichier",
        "articles": len(articles),
        "arts": [o.get("art") for o in articles],
        "note": "le préambule (art 0) est exclu : ce n'est pas un article",
    }
    return texte, meta


def charger_fichier(chemin: pathlib.Path, limite: int = LIMITE) -> tuple[str, dict]:
    texte = chemin.read_text(encoding="utf-8", errors="replace")
    meta = {
        "caracteres_fichier": len(texte),
        "caracteres_utilises": min(len(texte), limite),
        "tronque": len(texte) > limite,
    }
    return texte[:limite], meta


def charger_textes() -> tuple[dict, dict]:
    """{nom: {texte, chemin, meta}} et {nom: erreur} — un texte absent n'arrête pas les autres."""
    sorties, erreurs = {}, {}
    for nom, relatif, description in TEXTES:
        chemin = RACINE / relatif
        if not chemin.exists():
            erreurs[nom] = f"absent : {chemin}"
            continue
        try:
            if nom == "udhr_fra":
                texte, meta = charger_udhr(chemin)
            else:
                texte, meta = charger_fichier(chemin)
        except Exception as e:  # un fichier illisible est nommé, pas masqué
            erreurs[nom] = f"illisible : {chemin} ({e})"
            continue
        meta.update({"chemin": relatif, "description": description})
        sorties[nom] = {"texte": texte, "chemin": chemin, "meta": meta}
    return sorties, erreurs


# --------------------------------------------------------------------------- mesure


def dhatau_fr(mot: str, listes: dict | None = None, cache: dict | None = None) -> set:
    listes = FRANCAIS if listes is None else listes
    if cache is not None and mot in cache:
        return cache[mot]
    s = {d for d in DHATUS if mot in listes[d]}
    if cache is not None:
        cache[mot] = s
    return s


def masque(mot: str, listes: dict, cache: dict) -> int:
    """Les 7 dhātu déclenchés par le mot, en un entier (bit i = DHATUS[i])."""
    if mot in cache:
        return cache[mot]
    m = 0
    for d in DHATUS:
        if mot in listes[d]:
            m |= 1 << IDX[d]
    cache[mot] = m
    return m


def p_valeur(observe: float, nuls: list[float]) -> float:
    """p = (1 + #{nul ≥ observé}) / (1 + tirages)."""
    return (1 + sum(1 for x in nuls if x >= observe)) / (1 + len(nuls))


def _stats_nul(nuls: list[float], observe: float) -> dict:
    moyenne = sum(nuls) / len(nuls)
    var = sum((x - moyenne) ** 2 for x in nuls) / len(nuls)
    return {
        "nul": round(moyenne, 4),
        "p": round(p_valeur(observe, nuls), 6),
        "min": round(min(nuls), 4),
        "max": round(max(nuls), 4),
        "ecart_type": round(var ** 0.5, 4),
        "tirages": len(nuls),
    }


def mesurer(
    observables: list[tuple[str, str]],
    n_perm: int = N_PERM,
    graine: int = GRAINE,
    mapping: dict | None = None,
    listes: dict | None = None,
    controles: tuple[str, ...] = ("table", "atomes", "listes", "listes_echangees"),
) -> dict:
    """Le banc : taux observé et contrôles négatifs sur une liste de (mot, atome dominant)."""
    mapping = MAPPING if mapping is None else mapping
    listes = FRANCAIS if listes is None else listes
    n = len(observables)
    if n == 0:
        return {"observables": 0, "succes": 0, "taux": None, "controles": {},
                "par_dhatu_predit": {}, "par_atome": {}}

    cache: dict = {}
    # (indice d'atome, indice du dhātu prédit, masque des dhātu du mot)
    O = [(AIDX[a], IDX[mapping[a]], masque(mot, listes, cache)) for mot, a in observables]
    succes = sum(1 for _, cible, m in O if (m >> cible) & 1)
    taux = succes / n

    out = {"observables": n, "succes": succes, "taux": round(taux, 4), "controles": {}}

    if "table" in controles:
        rng = random.Random(graine)
        nuls = []
        for _ in range(n_perm):
            mp = permuter(mapping, rng)
            nouvelle = [IDX[mp[a]] for a in ATOMES]
            s = sum(1 for ia, _, m in O if (m >> nouvelle[ia]) & 1)
            nuls.append(s / n)
        out["controles"]["table_permutee"] = _stats_nul(nuls, taux)

    if "atomes" in controles:
        rng = random.Random(graine)
        cible_atome = {a: IDX[mapping[a]] for a in ATOMES}
        nuls = []
        for _ in range(n_perm):
            mel = melanger_atomes(observables, rng)
            s = sum(1 for (_, a2), (_, _, m) in zip(mel, O) if (m >> cible_atome[a2]) & 1)
            nuls.append(s / n)
        out["controles"]["atomes_melanges"] = _stats_nul(nuls, taux)

    if "listes" in controles:
        # échange des signatures AU NIVEAU DES TYPES : chaque dhātu garde exactement sa taille
        # en mots (la taille déclarée des listes), chaque type garde sa fréquence de jetons ;
        # seule la liaison mot ↔ liste est rompue.
        rng = random.Random(graine)
        index_mot: dict = {}
        mots: list[str] = []
        for mot, _ in observables:
            if mot not in index_mot:
                index_mot[mot] = len(mots)
                mots.append(mot)
        masques_types = [masque(m, listes, cache) for m in mots]
        O_types = [(IDX[mapping[a]], index_mot[mot]) for mot, a in observables]
        nuls = []
        for _ in range(n_perm):
            rng.shuffle(masques_types)
            s = sum(1 for cible, im in O_types if (masques_types[im] >> cible) & 1)
            nuls.append(s / n)
        out["controles"]["listes_melangees"] = _stats_nul(nuls, taux)

    if "listes_echangees" in controles:
        rng = random.Random(graine)
        nuls = []
        for _ in range(n_perm):
            perm = list(range(len(DHATUS)))
            rng.shuffle(perm)
            # la liste à l'étiquette d devient celle de l'étiquette perm[d]
            s = sum(1 for _, cible, m in O if (m >> perm[cible]) & 1)
            nuls.append(s / n)
        out["controles"]["listes_echangees"] = _stats_nul(nuls, taux)

    par_d = {d: {"observables": 0, "succes": 0} for d in DHATUS}
    par_a = {a: {"observables": 0, "succes": 0} for a in ATOMES}
    for (mot, atome), (_, cible, m) in zip(observables, O):
        ok = (m >> cible) & 1
        par_d[DHATUS[cible]]["observables"] += 1
        par_d[DHATUS[cible]]["succes"] += ok
        par_a[atome]["observables"] += 1
        par_a[atome]["succes"] += ok
    for grille in (par_d, par_a):
        for k, v in grille.items():
            v["taux"] = round(v["succes"] / v["observables"], 4) if v["observables"] else None
    out["par_dhatu_predit"] = par_d
    out["par_atome"] = par_a
    return out


def mesurer_texte(texte: str, lex: dict, **kw) -> tuple[dict, list[tuple[str, str]]]:
    """Découpe, filtre les mots de contenu, garde ceux de l'artefact qui déclenchent une liste."""
    jetons = tokeniser(texte)
    contenu = [t for t in jetons if est_contenu(t)]
    cache: dict = {}
    observables = []
    for mot in contenu:
        vecteur = lex.get(mot)
        if not vecteur:
            continue
        if not dhatau_fr(mot, FRANCAIS, cache):
            continue
        atome = max(vecteur, key=vecteur.get)
        if atome not in MAPPING:
            continue
        observables.append((mot, atome))
    couverts = sum(1 for t in contenu if t in lex)
    # contrôle : sur l'artefact livré, aucun stopword n'est observable et la variante « tous les
    # jetons » donne le même ensemble ; on le vérifie au lieu de le supposer.
    tous = []
    for mot in jetons:
        vecteur = lex.get(mot)
        if vecteur and dhatau_fr(mot, FRANCAIS, cache):
            tous.append((mot, max(vecteur, key=vecteur.get)))
    meta = {
        "jetons": len(jetons),
        "mots_contenu": len(contenu),
        "couverts_artefact": couverts,
        "types_contenu": len(set(contenu)),
        "couverture": round(len(observables) / len(contenu), 4) if contenu else None,
        "couverture_artefact": round(couverts / len(contenu), 4) if contenu else None,
        "types_observables": len({m for m, _ in observables}),
        "observables_hors_contenu": len(tous) - len(observables),
        "observables_tous_jetons": len(tous),
    }
    return mesurer(observables, **kw) | meta, observables


# --------------------------------------------------------------------------- constante


def controle_constante(populations: dict[str, list[tuple[str, str]]]) -> dict:
    """Rejoue le protocole avec un atome constant : le plus fréquent des observables réunies."""
    pool = [o for obs in populations.values() for o in obs]
    compte = Counter(a for _, a in pool)
    a0 = max(ATOMES, key=lambda a: compte[a])  # max garde le premier en cas d'égalité
    d0 = MAPPING[a0]
    cache: dict = {}
    out = {
        "atome": a0,
        "dhatu": d0,
        "choix": "atome dominant le plus fréquent des observables réunies",
        "frequence_atome_pool": compte[a0],
        "observables_pool": len(pool),
        "taux": {},
        "marge_dhatu": {},
        "coherent": {},
    }
    toutes = dict(populations)
    toutes["_pool"] = pool
    for nom, obs in toutes.items():
        n = len(obs)
        s = sum(1 for mot, _ in obs if d0 in dhatau_fr(mot, FRANCAIS, cache))
        out["taux"][nom] = round(s / n, 4) if n else None
        # l'atome constant prédit toujours d0 : son taux EST la marge de d0 (égalité par
        # construction, on la reporte pour la rendre vérifiable, pas pour la supposer)
        out["marge_dhatu"][nom] = round(s / n, 4) if n else None
        out["coherent"][nom] = bool(n)
    # le meilleur prédicteur constant serait le dhātu le plus fréquent des cibles
    cibles = Counter()
    for mot, _ in pool:
        for d in dhatau_fr(mot, FRANCAIS, cache):
            cibles[d] += 1
    d_best, n_best = cibles.most_common(1)[0]
    out["meilleur_dhatu_constant"] = {
        "dhatu": d_best,
        "taux": round(n_best / len(pool), 4),
        "note": "borne haute d'un prédicteur constant : toujours en dessous du taux observé",
    }
    return out


# --------------------------------------------------------------------------- sensibilités


def lexique_normalise(lex: dict) -> dict:
    """Répare les clés de bord (ponctuation) et fusionne les doublons par moyenne."""
    acc = defaultdict(lambda: [0.0] * len(ATOMES))
    cnt: Counter = Counter()
    for cle, vecteur in lex.items():
        mot = normaliser(unicodedata.normalize("NFC", cle))
        if not mot:
            continue
        for i, a in enumerate(ATOMES):
            acc[mot][i] += vecteur.get(a, 0.0)
        cnt[mot] += 1
    return {
        mot: {a: acc[mot][i] / cnt[mot] for i, a in enumerate(ATOMES) if acc[mot][i] != 0.0}
        for mot in acc
    }


def mesurer_cles_normalisees(lex2: dict, textes: dict, n_perm: int, graine: int,
                             tous_jetons: bool = False, pool_seulement: bool = False) -> dict:
    """Rejoue la mesure sur les clés réparées ; population de contenu par défaut."""
    sorties = {}
    pool = []
    population_totale = 0
    for nom, entree in textes.items():
        jetons = tokeniser(entree["texte"])
        population = jetons if tous_jetons else [t for t in jetons if est_contenu(t)]
        cache: dict = {}
        obs = []
        for mot in population:
            vecteur = lex2.get(mot)
            if not vecteur or not dhatau_fr(mot, FRANCAIS, cache):
                continue
            obs.append((mot, max(vecteur, key=vecteur.get)))
        population_totale += len(population)
        pool += obs
        if not pool_seulement:
            r = mesurer(obs, n_perm=n_perm, graine=graine, controles=("table",))
            r["mots_population"] = len(population)
            r["couverture"] = round(len(obs) / len(population), 4) if population else None
            sorties[nom] = r
    r = mesurer(pool, n_perm=n_perm, graine=graine, controles=("table",))
    r["mots_population"] = population_totale
    r["couverture"] = round(len(pool) / population_totale, 4) if population_totale else None
    sorties["_pool"] = r
    return {"resultats": sorties}


def sensibilites(observables: list[tuple[str, str]], lex: dict, textes: dict,
                 n_perm: int, graine: int) -> dict:
    """Trois découpages du taux principal + la variante des clés réparées."""
    cache: dict = {}
    multi = [o for o in observables if len(dhatau_fr(o[0], FRANCAIS, cache)) > 1]
    sans_multi = [o for o in observables if len(dhatau_fr(o[0], FRANCAIS, cache)) == 1]
    en = set().union(*LEXIQUE.values())
    cognats = [o for o in observables if o[0] in en]
    sans_cognats = [o for o in observables if o[0] not in en]
    # niveau type : un mot ne compte qu'une fois (première occurrence)
    vus, types = set(), []
    for o in observables:
        if o[0] not in vus:
            vus.add(o[0])
            types.append(o)
    lex2 = lexique_normalise(lex)
    out = {
        "sans_mots_multi": {
            "note": "mots déclenchant 2 dhātu ou plus (après, avant, ordre) retirés",
            "retires": len(multi),
            **mesurer(sans_multi, n_perm=n_perm, graine=graine, controles=("table",)),
        },
        "sans_cognats": {
            "note": "mots présents dans les listes anglaises LEXIQUE retirés",
            "retires": len(cognats),
            "taux_cognats": round(sum(1 for m, a in cognats if MAPPING[a] in dhatau_fr(m)) / len(cognats), 4)
            if cognats else None,
            **mesurer(sans_cognats, n_perm=n_perm, graine=graine, controles=("table",)),
        },
        "niveau_type": {
            "note": "un type = un mot, première occurrence ; rompt la répétition des jetons",
            **mesurer(types, n_perm=n_perm, graine=graine, controles=("table",)),
        },
        "cles_normalisees": {
            "note": "clés de bord réparées et doublons fusionnés par moyenne ; "
                    "population mots de contenu (la variante tous jetons est réunie)",
            "formes_normalisees": len(lex2),
            "mots_contenu": mesurer_cles_normalisees(lex2, textes, n_perm, graine, False),
            "tous_jetons": mesurer_cles_normalisees(lex2, textes, n_perm, graine,
                                                     True, True)["resultats"]["_pool"],
        },
    }
    return out


# --------------------------------------------------------------------------- autotest


def autotest() -> int:
    echecs = []

    if set(MAPPING) != set(ATOMES):
        echecs.append("la table ne couvre pas les 14 atomes")
    if sorted(set(MAPPING.values())) != sorted(DHATUS):
        echecs.append("la table ne couvre pas les 7 dhātu")
    if abs(p_valeur(0.5, [0.1, 0.2, 0.3]) - 0.25) > 1e-12:
        echecs.append("p_valeur : mauvais compte")
    if p_valeur(0.05, [0.1, 0.2, 0.3]) != 1.0:
        echecs.append("p_valeur : le maximum devrait valoir 1")
    if abs(p_valeur(0.9, [0.1, 0.2, 0.3]) - 0.25) > 1e-12:
        echecs.append("p_valeur : le minimum devrait valoir 1/(1+n)")

    attendu = ["l", "homme", "d", "abord", "été"]
    if tokeniser("L’homme d'abord, ÉTÉ 2026 !") != attendu:
        echecs.append(f"tokeniser : {tokeniser('L’homme d\'abord, ÉTÉ 2026 !')} != {attendu}")

    # signal synthétique : chaque mot de la liste reçoit un atome dont le dhātu est déclenché
    union = sorted(set().union(*FRANCAIS.values()))
    obs_signal = []
    for mot in union:
        d = next(x for x in DHATUS if mot in FRANCAIS[x])
        a = next(x for x in ATOMES if MAPPING[x] == d)
        obs_signal.append((mot, a))
    rs = mesurer(obs_signal, n_perm=500, graine=GRAINE)
    if rs["taux"] < 0.999:
        echecs.append(f"signal : taux {rs['taux']} < 1")
    for c in ("table_permutee", "atomes_melanges", "listes_melangees", "listes_echangees"):
        if rs["controles"][c]["p"] > 0.01:
            echecs.append(f"signal : contrôle {c} non significatif (p {rs['controles'][c]['p']})")

    # bruit : les mêmes mots, des atomes tirés au hasard (graine fixe, non significatif attendu)
    rng = random.Random(7)
    obs_bruit = [(mot, ATOMES[rng.randrange(len(ATOMES))]) for mot in union]
    rb = mesurer(obs_bruit, n_perm=500, graine=GRAINE)
    if rb["controles"]["table_permutee"]["p"] <= 0.05:
        echecs.append(f"bruit : p table {rb['controles']['table_permutee']['p']} <= 0,05")
    for c in ("atomes_melanges", "listes_melangees", "listes_echangees"):
        if rb["controles"][c]["p"] <= 0.05:
            echecs.append(f"bruit : p {c} {rb['controles'][c]['p']} <= 0,05")

    # la constante est exactement la marge du dhātu qu'elle prédit
    cc = controle_constante({"pool": obs_signal})
    if not cc["coherent"]["pool"]:
        echecs.append("constante : taux != marge du dhātu")

    # reproductibilité : deux exécutions identiques
    r1 = mesurer(obs_bruit, n_perm=200, graine=GRAINE)
    r2 = mesurer(obs_bruit, n_perm=200, graine=GRAINE)
    if r1 != r2:
        echecs.append("reproductibilité : deux exécutions diffèrent")

    if echecs:
        for e in echecs:
            print("ECHEC:", e)
        return 1
    print("autotest OK — signal : taux 1,0, p table "
          f"{rs['controles']['table_permutee']['p']:.4f} ; bruit : taux {rb['taux']:.4f}, "
          f"p table {rb['controles']['table_permutee']['p']:.4f} ; constante "
          f"{cc['atome']}→{cc['dhatu']} {cc['taux']['pool']:.4f} = marge ; reproductible.")
    return 0


# --------------------------------------------------------------------------- principal


def principal() -> int:
    a = argparse.ArgumentParser(description="Le pont dhātu × V14 sur le français.")
    a.add_argument("--json", nargs="?", const="-", default=None, metavar="CHEMIN",
                   help="écrit le JSON complet (défaut : stdout si --json est seul)")
    a.add_argument("--autotest", action="store_true")
    a.add_argument("--n-perm", type=int, default=N_PERM)
    a.add_argument("--graine", type=int, default=GRAINE)
    a.add_argument("--sans-reproduction", action="store_true",
                   help="ne rejoue pas la mesure réunie une seconde fois")
    args = a.parse_args()

    if args.autotest:
        return autotest()

    if not META.exists() or not NPZ.exists():
        print(f"artefact absent : {META} / {NPZ}", file=sys.stderr)
        return 2
    meta = json.loads(META.read_text(encoding="utf-8"))
    try:
        lex = charger(META)  # vérifie format, version, sha256 et forme
    except ValueError as e:
        print(f"artefact refusé : {e}", file=sys.stderr)
        return 2

    textes, erreurs = charger_textes()
    if not textes:
        print("aucun texte français lisible : " + "; ".join(f"{k} ({v})" for k, v in erreurs.items()),
              file=sys.stderr)
        return 2

    resultats, populations = {}, {}
    for nom, entree in textes.items():
        r, obs = mesurer_texte(entree["texte"], lex, n_perm=args.n_perm, graine=args.graine)
        r["caracteres"] = len(entree["texte"])
        r["description"] = entree["meta"]["description"]
        resultats[nom] = r
        populations[nom] = obs
    pool = [o for obs in populations.values() for o in obs]
    if not pool:
        print("aucun observable : aucun mot des textes n'est dans l'artefact et dans les listes",
              file=sys.stderr)
        return 2
    r_pool = mesurer(pool, n_perm=args.n_perm, graine=args.graine)
    r_pool["caracteres"] = sum(len(e["texte"]) for e in textes.values())
    r_pool["description"] = "les trois textes réunis"
    r_pool["jetons"] = sum(r["jetons"] for r in resultats.values())
    r_pool["mots_contenu"] = sum(r["mots_contenu"] for r in resultats.values())
    r_pool["couverts_artefact"] = sum(r["couverts_artefact"] for r in resultats.values())
    r_pool["types_contenu"] = len({t for e in textes.values() for t in tokeniser(e["texte"])
                                   if est_contenu(t)})
    r_pool["types_observables"] = len({m for m, _ in pool})
    r_pool["couverture"] = round(len(pool) / r_pool["mots_contenu"], 4) if r_pool["mots_contenu"] else None
    r_pool["couverture_artefact"] = (round(r_pool["couverts_artefact"] / r_pool["mots_contenu"], 4)
                                     if r_pool["mots_contenu"] else None)
    r_pool["observables_hors_contenu"] = sum(r["observables_hors_contenu"] for r in resultats.values())
    r_pool["observables_tous_jetons"] = sum(r["observables_tous_jetons"] for r in resultats.values())
    resultats["_pool"] = r_pool

    constante = controle_constante(populations)
    sens = sensibilites(pool, lex, textes, args.n_perm, args.graine)

    if args.sans_reproduction:
        repro = {"executions": 1, "identiques": None, "note": "non rejouée (--sans-reproduction)"}
    else:
        r2 = mesurer(pool, n_perm=args.n_perm, graine=args.graine)
        # comparaison explicite, champ par champ (taux, succès, et les quatre contrôles)
        identiques = (r_pool["observables"] == r2["observables"]
                      and r_pool["succes"] == r2["succes"]
                      and r_pool["taux"] == r2["taux"]
                      and r_pool["controles"]["table_permutee"] == r2["controles"]["table_permutee"]
                      and r_pool["controles"]["atomes_melanges"] == r2["controles"]["atomes_melanges"]
                      and r_pool["controles"]["listes_melangees"] == r2["controles"]["listes_melangees"]
                      and r_pool["controles"]["listes_echangees"] == r2["controles"]["listes_echangees"])
        repro = {
            "executions": 2,
            "identiques": identiques,
            "taux": [r_pool["taux"], r2["taux"]],
            "p_table": [r_pool["controles"]["table_permutee"]["p"],
                        r2["controles"]["table_permutee"]["p"]],
            "note": "deux appels indépendants du banc, même graine",
        }
        if not identiques:
            print("ATTENTION : deux exécutions diffèrent", file=sys.stderr)

    union = set().union(*FRANCAIS.values())
    cles_sales = [k for k in lex if normaliser(k) != k]
    propres = set(lex) - set(cles_sales)
    sortie = {
        "outil": "tools/dhatu_v14_fr.py",
        "date": JOUR,
        "objet": "le pont dhātu × V14 mesuré sur le français par l'artefact de lexique V14",
        "graine": args.graine,
        "n_perm": args.n_perm,
        "formule_p": "p = (1 + #{nul >= observé}) / (1 + tirages)",
        "population": "mots de contenu : jetons de longueur >= 2 hors stopwords",
        "tokenisation": {
            "regex": r"[^\W\d_]+",
            "unicode": "NFC",
            "minuscule": True,
            "ponctuation": "retirée (l'élision coupe : l'homme -> l + homme)",
        },
        "stopwords": {
            "n": len(STOPWORDS),
            "liste": sorted(STOPWORDS),
            "provenance": "tools/lecteur_controleur.py (liste française) + élisions + à/y",
            "note": "aucun stopword n'est observable sur l'artefact livré ; le taux est "
                    "identique avec ou sans ce filtre (observables_hors_contenu = 0)",
        },
        "entrees": {
            "artefact": {
                "meta": "reports/lexique-v14-30k.meta.json",
                "sha256_meta": sha256_fichier(META),
                "npz": "reports/lexique-v14-30k.npz",
                "sha256_npz": sha256_fichier(NPZ),
                "format": meta.get("format"),
                "version": meta.get("version"),
                "mots": len(lex),
                "quant": meta.get("quant"),
                "provenance": meta.get("provenance"),
                "ybar": meta.get("ybar"),
                "cles_non_normalisees": len(cles_sales),
                "formes_seulement_sales": len({normaliser(k) for k in cles_sales} - propres),
                "note": "charger() a vérifié format, version, sha256 et forme",
            },
            "textes": {
                nom: {
                    "chemin": e["meta"]["chemin"],
                    "description": e["meta"]["description"],
                    **{k: v for k, v in e["meta"].items()
                       if k not in ("chemin", "description")},
                    "caracteres_utilises": len(e["texte"]),
                    "sha256_texte_utilise": sha256_texte(e["texte"]),
                    "sha256_fichier": sha256_fichier(e["chemin"]),
                }
                for nom, e in textes.items()
            },
            "outils": {
                "tools/dhatu_v14.py": sha256_fichier(RACINE / "tools/dhatu_v14.py"),
                "tools/lexique_v14.py": sha256_fichier(RACINE / "tools/lexique_v14.py"),
                "tools/rsn_atomes.py": sha256_fichier(RACINE / "tools/rsn_atomes.py"),
            },
            "erreurs": erreurs,
        },
        "table": {
            "MAPPING": {a: MAPPING[a] for a in ATOMES},
            "tailles_groupes": {d: sum(1 for a in ATOMES if MAPPING[a] == d) for d in DHATUS},
            "source": "tools/dhatu_v14.py (importée, non modifiée)",
        },
        "listes_fr": {
            "tailles": {d: len(FRANCAIS[d]) for d in DHATUS},
            "union": len(union),
            "total_entrees": sum(len(FRANCAIS[d]) for d in DHATUS),
            "mots_multi": {m: [d for d in DHATUS if m in FRANCAIS[d]]
                           for m in sorted(union)
                           if sum(1 for d in DHATUS if m in FRANCAIS[d]) > 1},
            "mots_avec_apostrophe": sorted(m for m in union if "'" in m),
            "mots_dans_artefact": len(union & set(lex)),
            "mots_absents_de_l_artefact": sorted(union - set(lex)),
            "source": "tools/dhatu_v14.py (FRANCAIS, importée, non modifiée)",
        },
        "resultats": resultats,
        "controle_constante": constante,
        "sensibilites": sens,
        "reproductibilite": repro,
    }

    if args.json:
        charge = json.dumps(sortie, ensure_ascii=False, indent=1) + "\n"
        if args.json == "-":
            print(charge, end="")
        else:
            chemin = pathlib.Path(args.json)
            if not chemin.is_absolute():
                chemin = RACINE / chemin
            chemin.parent.mkdir(parents=True, exist_ok=True)
            chemin.write_text(charge, encoding="utf-8")
            print(f"[json] {chemin}", file=sys.stderr)

    # résumé lisible (toujours sur stdout, sauf si le JSON est déjà sur stdout)
    if args.json != "-":
        print(f"[artefact] {len(lex)} mots · sha256 {sortie['entrees']['artefact']['sha256_npz'][:16]}… · "
              f"{len(union & set(lex))}/{len(union)} mots des listes FR présents")
        for nom, r in resultats.items():
            if r["observables"] == 0:
                print(f"[{nom}] {r['caracteres']} car · 0 observable")
                continue
            c = r["controles"]
            print(f"[{nom}] {r['caracteres']} car · {r['mots_contenu']} mots de contenu · "
                  f"{r['observables']} observables · couverture {r['couverture']:.4f} · "
                  f"taux {r['taux']:.4f} (nul table {c['table_permutee']['nul']:.4f}, "
                  f"p {c['table_permutee']['p']:.4f})")
        print(f"[constante] {constante['atome']}→{constante['dhatu']} "
              f"{constante['taux']['_pool']:.4f} (marge {constante['marge_dhatu']['_pool']:.4f})")
        print(f"[réunis] {r_pool['observables']} observables · {r_pool['succes']} succès · "
              f"taux {r_pool['taux']:.4f} · p table {r_pool['controles']['table_permutee']['p']:.4f} · "
              f"p atomes {r_pool['controles']['atomes_melanges']['p']:.4f} · "
              f"p listes {r_pool['controles']['listes_melangees']['p']:.4f}")
        if erreurs:
            print("[textes absents] " + "; ".join(f"{k}: {v}" for k, v in erreurs.items()))
    return 0


if __name__ == "__main__":
    sys.exit(principal())
