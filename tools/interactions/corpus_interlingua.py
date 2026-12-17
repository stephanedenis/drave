#!/usr/bin/env python3
"""corpus_interlingua.py — C3b : corpus/gold interlingua (sémantique, actions, traces).

Trois corpus synthétiques déterministes construits par le code, sans réseau ni dépendance :

1. `corpus_semantique(n=60, seed=0)` : documents neutres à 3 classes lexicales, rendus
   dans les 6 formats (`formats.rendre`), variantes bruitées contrôlées (casse, espaces,
   ponctuation, seed), labels `{type, classe}`, 5 folds disjoints par document.
2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples
   `{capacite, action, surface, format, params, neutre}`, split déterministe par action
   (8/2/2), contrôles négatifs (action inconnue, paramètres invalides, surface corrompue).
   Gold minimal : `{capacite, params}` ; **T15/B13 absents** (limite déclarée).
3. `traces_interaction(n=60)` : traces déterministes via `interaction.Session`
   (demande → clarification/confirmation → exécution/refus/annulation) ; événements
   rejouables par `interaction.rejouer`, rejeu identique et rejeu altéré différent ;
   couverture des 6 actes (demande, clarification, confirmation, exécution, refus,
   annulation), familles équilibrées.
4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),
   train/dev/test disjoints **stratifiés par action** (les 12 actions dans chaque split),
   variantes de surface/format/params, labels `{action, capacite, params}`, fuite=0,
   négatifs (action inconnue, paramètres invalides) et sonde avec étiquettes permutées.
5. `corpus_semantique_bruite()` / `corpus_actions_bruitees()` : bruit réaliste contrôlé
   supplémentaire (casse, espaces, ponctuation, synonymes de libellé de même classe ou
   synonymes de verbe du registre), gold conservé, contrôles négatifs.

`mesurer(seeds=(0, 1, 2), n=60, n_traces=60)` agrège tailles, fuite=0, chutes des
contrôles négatifs, temps. Usage :
  python3 -m tools.interactions.corpus_interlingua --mesure reports/interlingua-corpus.json
"""
from __future__ import annotations

import argparse
import copy
import json
import pathlib
import random
import re
import shlex
import sys
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import corpus_interactions as CI  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions.sondes import aplatir, features_texte, sonde  # noqa: E402

CLASSES = ("classe-a", "classe-b", "classe-c")
NB_FOLDS = 5
SEEDS_DEFAUT = (0, 1, 2)
CHUTE_MIN = 0.40
CLASSE_MIN = 0.85
NEG_MAX = 0.60  # tolérance d'échantillonnage par fold (72 exemples test)
SPLITS_ACTIONS = ("train", "dev", "test")
ACTES_TRACE = ("demande", "clarification", "confirmation",
               "execution", "refus", "annulation")


# --------------------------------------------------------------------------- 1. sémantique

def _bruiter_texte(texte: str, rng: random.Random) -> str:
    """Bruit contrôlé : casse, espaces doubles, ponctuation — mots intacts."""
    mots = []
    for m in str(texte).split(" "):
        if not m:
            continue
        r = rng.random()
        if r < 0.20:
            m = m.upper()
        elif r < 0.35 and len(m) > 2:
            m = m.capitalize()
        if rng.random() < 0.15:
            m = m + rng.choice([".", ",", ";", "!"])
        mots.append(m)
    sep = "  " if rng.random() < 0.25 else " "
    sortie = sep.join(mots)
    if rng.random() < 0.20:
        sortie = " " + sortie
    if rng.random() < 0.25:
        sortie = sortie + rng.choice([".", "...", " ?"])
    return sortie


def _bruiter_corps(corps: dict, rng: random.Random) -> dict:
    return {
        "type": "document",
        "titre": _bruiter_texte(corps["titre"], rng),
        "paragraphes": [_bruiter_texte(p, rng) for p in corps["paragraphes"]],
        "liste": [_bruiter_texte(x, rng) for x in corps["liste"]],
    }


def _folds_par_seed(docs: list[dict], seed: int) -> dict[int, int]:
    """Attribue les folds (0..4, équilibrés par classe) de façon déterministe par seed."""
    rng = random.Random(seed * 1009 + 7)
    idx_par_classe: dict[str, list[int]] = {}
    for i, d in enumerate(docs):
        idx_par_classe.setdefault(d["_classe"], []).append(i)
    attribution: dict[int, int] = {}
    for classe in sorted(idx_par_classe):
        indices = list(idx_par_classe[classe])
        rng.shuffle(indices)
        for pos, i in enumerate(indices):
            attribution[i] = pos % NB_FOLDS
    return attribution


def corpus_semantique(n: int = 60, seed: int = 0) -> dict:
    """Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""
    docs = CI.documents_formats_robustes(n)
    folds = _folds_par_seed(docs, seed)
    rng = random.Random(seed * 7919 + 13)
    formats = F.formats_ids()
    documents = []
    octets_total = 0
    for i, d in enumerate(docs):
        corps = CI._corps(d)
        bruite = _bruiter_corps(corps, rng)
        surfaces: dict[str, str] = {}
        for fid in formats:
            r = F.rendre(bruite, fid, langue="fr")
            if not r["ok"]:
                raise RuntimeError(f"rendu impossible {fid} doc {i} : {r.get('refus')}")
            surfaces[fid] = r["surface"]
            octets_total += len(r["surface"].encode("utf-8"))
        documents.append({
            "id": f"doc-{i:03d}",
            "classe": d["_classe"],
            "label": {"type": "document", "classe": d["_classe"]},
            "fold": folds[i],
            "bruit": True,
            "corps": bruite,
            "surfaces": surfaces,
        })
    return {
        "schema": "drave.corpus.interlingua.semantique",
        "version": 1,
        "n_docs": len(documents),
        "seed": seed,
        "classes": sorted(CLASSES),
        "formats": formats,
        "folds": NB_FOLDS,
        "tailles": {"documents": len(documents), "surfaces": len(documents) * len(formats),
                    "octets_surfaces": octets_total,
                    "par_classe": {c: sum(1 for d in documents if d["classe"] == c)
                                   for c in sorted(CLASSES)},
                    "par_fold": {str(f): sum(1 for d in documents if d["fold"] == f)
                                 for f in range(NB_FOLDS)}},
        "documents": documents,
    }


def _evaluer_seed(n: int, seed: int) -> dict:
    """5 folds disjoints sur un seed : sonde de classe + 3 contrôles négatifs."""
    cs = corpus_semantique(n, seed)
    docs = cs["documents"]
    par_fold = []
    fuite_total = 0
    rng_perm = random.Random(seed * 31 + 5)
    for fold in range(NB_FOLDS):
        train = [d for d in docs if d["fold"] != fold]
        test = [d for d in docs if d["fold"] == fold]
        ids_train = {d["id"] for d in train}
        ids_test = {d["id"] for d in test}
        fuite = len(ids_train & ids_test)
        fuite_total += fuite

        def surfaces_exemples(sel: list[dict]) -> list[tuple[str, str]]:
            return [(d["surfaces"][fid], d["classe"]) for d in sel for fid in cs["formats"]]

        tr = surfaces_exemples(train)
        te = surfaces_exemples(test)
        feats = lambda obj: features_texte(obj)  # noqa: E731
        s_classe = sonde(tr, te, feats)
        # N1 : étiquettes permutées cycliquement côté train
        classes = sorted(CLASSES)
        tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
        tr_perm = [(x, tourne[y]) for x, y in tr]
        s_perm = sonde(tr_perm, te, feats)
        # N2 : corpus permuté (mélange aléatoire seedé des étiquettes train)
        labels_train = [y for _, y in tr]
        rng_perm.shuffle(labels_train)
        tr_mel = [(x, labels_train[k]) for k, (x, _) in enumerate(tr)]
        s_corpus = sonde(tr_mel, te, feats)
        # N3 : unigramme neutre unique « document » (commun aux 3 classes)
        f_uni = lambda obj: {"document": features_texte(obj).get("document", 0)}  # noqa: E731
        s_uni = sonde(tr, te, f_uni)
        par_fold.append({
            "fold": fold, "n_train": len(tr), "n_test": len(te),
            "fuite": fuite,
            "classe": s_classe["exactitude"],
            "etiquettes_permutees": s_perm["exactitude"],
            "corpus_permute": s_corpus["exactitude"],
            "unigramme": s_uni["exactitude"],
        })
    moy = lambda cle: round(sum(f[cle] for f in par_fold) / len(par_fold), 4)  # noqa: E731
    res = {
        "seed": seed, "n_docs": cs["n_docs"], "n_surfaces": cs["tailles"]["surfaces"],
        "folds": NB_FOLDS, "fuite": fuite_total,
        "par_fold": par_fold,
        "classe_moyenne": moy("classe"), "classe_min": min(f["classe"] for f in par_fold),
        "etiquettes_permutees_moyenne": moy("etiquettes_permutees"),
        "etiquettes_permutees_max": max(f["etiquettes_permutees"] for f in par_fold),
        "corpus_permute_moyenne": moy("corpus_permute"),
        "corpus_permute_max": max(f["corpus_permute"] for f in par_fold),
        "unigramme_moyenne": moy("unigramme"),
        "unigramme_max": max(f["unigramme"] for f in par_fold),
        "chute_etiquettes_permutees": round(moy("classe") - moy("etiquettes_permutees"), 4),
        "chute_corpus_permute": round(moy("classe") - moy("corpus_permute"), 4),
        "chute_unigramme": round(moy("classe") - moy("unigramme"), 4),
    }
    res["controles"] = {
        "fuite_zero": fuite_total == 0,
        "folds_disjoints": len({d["id"] for d in cs["documents"]}) == cs["n_docs"],
        "classe_reussit": res["classe_min"] >= CLASSE_MIN,
        "etiquettes_permutees_chutent": (res["etiquettes_permutees_max"] <= NEG_MAX
                                         and res["chute_etiquettes_permutees"] >= CHUTE_MIN),
        "corpus_permute_chute": (res["corpus_permute_max"] <= NEG_MAX
                                 and res["chute_corpus_permute"] >= CHUTE_MIN),
        "unigramme_chute": (res["unigramme_max"] <= NEG_MAX
                            and res["chute_unigramme"] >= CHUTE_MIN),
    }
    return res


def _synonymes_classe(classe: str) -> dict[str, str]:
    """Synonymes de libellé contrôlés : rotation dans le vocabulaire de la même classe."""
    vocab = list(CI.VOCABS_CLASSES[classe])
    return {vocab[i]: vocab[(i + 1) % len(vocab)] for i in range(len(vocab))}


def _synonymes_texte(texte: str, classe: str, rng: random.Random) -> str:
    """Remplace mots de classe et « Document » par des synonymes de même classe/neutres."""
    mapping = _synonymes_classe(classe)

    def repl(m: re.Match) -> str:
        mot = m.group(0)
        bas = mot.lower()
        if bas == "document":
            syn = rng.choice(("fiche", "note", "page"))
        elif bas in mapping:
            syn = mapping[bas]
        else:
            return mot
        if mot.isupper():
            return syn.upper()
        if mot[:1].isupper():
            return syn.capitalize()
        return syn

    return re.sub(r"[A-Za-zÀ-ÿ]+", repl, str(texte))


def _bruiter_texte_ambigu(texte: str, classe: str, rng: random.Random) -> str:
    """Bruit réaliste contrôlé : synonymes + casse/espaces/ponctuation."""
    t = _synonymes_texte(texte, classe, rng)
    t = _bruiter_texte(t, rng)
    if rng.random() < 0.5:
        t = t + rng.choice([" ;", " .", " !"])
    return t


def corpus_semantique_bruite(n: int = 60, seed: int = 0) -> dict:
    """Variantes bruitées supplémentaires du corpus sémantique, gold conservé, 5 folds."""
    cs = corpus_semantique(n, seed)
    formats = cs["formats"]
    docs_base = cs["documents"]
    rng = random.Random(seed * 104729 + 37)
    variantes = []
    for i, dbase in enumerate(docs_base):
        classe = dbase["classe"]
        corps = dbase["corps"]
        bruite = {
            "type": "document",
            "titre": _bruiter_texte_ambigu(corps["titre"], classe, rng),
            "paragraphes": [_bruiter_texte_ambigu(p, classe, rng)
                            for p in corps["paragraphes"]],
            "liste": [_bruiter_texte_ambigu(x, classe, rng) for x in corps["liste"]],
        }
        surfaces = {}
        for fid in formats:
            r = F.rendre(bruite, fid, langue="fr")
            if not r["ok"]:
                raise RuntimeError(f"rendu ambigu impossible {fid} doc {i} : {r.get('refus')}")
            surfaces[fid] = r["surface"]
        variantes.append({
            "id": f"amb-{i:03d}",
            "doc_id": dbase["id"],
            "classe": classe,
            "label": {"type": "document", "classe": classe},
            "fold": dbase["fold"],
            "synonymes": True,
            "surfaces": surfaces,
        })
    par_fold = []
    fuite_total = 0
    for fold in range(NB_FOLDS):
        train = [d for d in docs_base if d["fold"] != fold]
        test = [v for v in variantes if v["fold"] == fold]
        fuite = len({d["id"] for d in train} & {v["doc_id"] for v in test})
        fuite_total += fuite
        tr = [(d["surfaces"][fid], d["classe"]) for d in train for fid in formats]
        te = [(v["surfaces"][fid], v["classe"]) for v in test for fid in formats]
        s_bruit = sonde(tr, te, features_texte)
        classes = sorted(CLASSES)
        tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
        tr_perm = [(x, tourne[y]) for x, y in tr]
        s_perm = sonde(tr_perm, te, features_texte)
        s_neutre = sonde(tr, te, lambda _obj: {"neutre": 1})
        par_fold.append({
            "fold": fold, "n_train": len(tr), "n_test": len(te), "fuite": fuite,
            "bruit": s_bruit["exactitude"],
            "etiquettes_permutees": s_perm["exactitude"],
            "neutre": s_neutre["exactitude"],
        })
    moy = lambda cle: round(sum(f[cle] for f in par_fold) / len(par_fold), 4)  # noqa: E731
    gold_conserve = all(v["classe"] == docs_base[i]["classe"]
                        for i, v in enumerate(variantes))
    distinctes = all(
        all(v["surfaces"][fid] != docs_base[i]["surfaces"][fid] for fid in formats)
        for i, v in enumerate(variantes))
    res = {
        "schema": "drave.corpus.interlingua.ambiguite.semantique",
        "version": 1, "seed": seed, "n_docs": len(variantes),
        "formats": formats, "folds": NB_FOLDS, "fuite": fuite_total,
        "tailles": {"documents": len(variantes),
                    "variantes_surfaces": len(variantes) * len(formats),
                    "octets_surfaces": sum(len(s.encode("utf-8"))
                                           for v in variantes for s in v["surfaces"].values())},
        "gold_conserve": gold_conserve,
        "variantes_distinctes": distinctes,
        "bruit_moyenne": moy("bruit"), "bruit_min": min(f["bruit"] for f in par_fold),
        "etiquettes_permutees_moyenne": moy("etiquettes_permutees"),
        "etiquettes_permutees_max": max(f["etiquettes_permutees"] for f in par_fold),
        "neutre_moyenne": moy("neutre"), "neutre_max": max(f["neutre"] for f in par_fold),
        "chute_etiquettes_permutees": round(moy("bruit") - moy("etiquettes_permutees"), 4),
        "chute_neutre": round(moy("bruit") - moy("neutre"), 4),
        "par_fold": par_fold,
        "controles": {
            "fuite_zero": fuite_total == 0,
            "gold_conserve": gold_conserve,
            "variantes_distinctes": distinctes,
            "bruit_reussit": min(f["bruit"] for f in par_fold) >= CLASSE_MIN,
            "etiquettes_permutees_chutent": (
                max(f["etiquettes_permutees"] for f in par_fold) <= NEG_MAX
                and round(moy("bruit") - moy("etiquettes_permutees"), 4) >= CHUTE_MIN),
            "neutre_chute": (max(f["neutre"] for f in par_fold) <= NEG_MAX
                             and round(moy("bruit") - moy("neutre"), 4) >= CHUTE_MIN),
        },
        "variantes": variantes,
    }
    return res


# --------------------------------------------------------------------------- 2. actions

def corpus_actions() -> dict:
    """12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""
    actions = A._actions_mesure()
    exemples = []
    for i, act in enumerate(actions):
        surfaces = A._surfaces(act)
        split = "train" if i < 8 else ("dev" if i < 10 else "test")
        for fid in A.FORMATS_ACTION:
            surface = surfaces[fid]
            r = A.interpreter(surface, fid)
            if not r["ok"]:
                raise RuntimeError(f"interprétation impossible action {i} {fid} : {r.get('refus')}")
            exemples.append({
                "id": f"act-{i:02d}-{fid}",
                "index_action": i,
                "split": split,
                "capacite": r["capacite"],
                "action": {"domaine": act["domaine"], "verbe": act["verbe"],
                           "cible": act["cible"]},
                "surface": surface,
                "format": fid,
                "params": act["parametres"],
                "neutre": True,
                "confirmation": bool(r["confirmation"]),
            })
    splits = {s: sorted({e["index_action"] for e in exemples if e["split"] == s})
              for s in ("train", "dev", "test")}
    # contrôles négatifs
    cap_trad = next(c for c in A.charger_capacites() if c["id"] == "traduction.traduire")
    negatifs = {}
    r = A.interpreter("voler case:0", "commande-console")
    negatifs["action_inconnue"] = bool(
        not r["ok"] and r.get("refus", {}).get("code") == "ACTION_INCONNUE")
    cas_params = {
        "parametre_manquant": ({}, "PARAMETRE_MANQUANT"),
        "parametre_inconnu": ({"de": "fr", "vers": "en", "texte": "x", "inconnu": 1},
                              "PARAMETRE_INCONNU"),
        "parametre_enum_invalide": ({"de": "fr", "vers": "en", "texte": "x",
                                     "mode": "magique"}, "PARAMETRE_INVALIDE"),
        "parametre_type_invalide": ({"de": "fr", "vers": "en", "texte": 3},
                                    "PARAMETRE_INVALIDE"),
    }
    for nom, (params, attendu) in cas_params.items():
        ok = False
        try:
            A.valide_parametres(cap_trad, params)
        except Exception as exc:  # noqa: BLE001
            ok = getattr(exc, "code", None) == attendu
        negatifs[nom] = ok
    corrompues = {
        "format_inconnu": ("jouer case:0", "inconnu", "FORMAT_ACTION_INCONNU"),
        "json_illisible": ("{", "requete-http", "FORMAT_ILLISIBLE"),
        "cible_invalide": ("jouer case:9", "commande-console", "CIBLE_INVALIDE"),
        "surface_alteree": ("j0uer case:0", "commande-console", "ACTION_INCONNUE"),
    }
    for nom, (surface, fid, attendu) in corrompues.items():
        rr = A.interpreter(surface, fid)
        negatifs[nom] = bool(not rr["ok"]
                             and rr.get("refus", {}).get("code") == attendu)
    return {
        "schema": "drave.corpus.interlingua.actions",
        "version": 1,
        "n_actions": len(actions),
        "n_surfaces": len(exemples),
        "formats": list(A.FORMATS_ACTION),
        "splits": splits,
        "disjoints": not (set(splits["train"]) & set(splits["dev"])
                          or set(splits["train"]) & set(splits["test"])
                          or set(splits["dev"]) & set(splits["test"])),
        "exemples": exemples,
        "gold": {"schema": "drave.gold.interlingua.actions", "version": 1,
                 "cles": ["capacite", "action", "surface", "format", "params", "neutre"],
                 "minimal": {"capacite": "str", "params": "obj"},
                 "n": len(exemples),
                 "limite": "T15/B13 absents : pas de gold humain ni de corpus externe ; "
                           "gold dérivé mechaniquement de actions.interpreter"},
        "negatifs": negatifs,
        "tailles": {"exemples": len(exemples), "par_surface": {
            f: sum(1 for e in exemples if e["format"] == f) for f in A.FORMATS_ACTION},
            "par_split": {s: sum(1 for e in exemples if e["split"] == s)
                          for s in ("train", "dev", "test")}},
    }


def _variante_surface(surface: str, fid: str) -> str:
    """Variante de surface sémantiquement équivalente (casse/espaces/ordre JSON)."""
    if fid == "commande-console":
        jetons = shlex.split(surface)
        if jetons:
            jetons[0] = jetons[0].upper()
        variante = "  ".join(shlex.quote(j) for j in jetons)
        if variante == surface:
            variante = " " + surface + " "
        return variante
    obj = json.loads(surface)
    inverse = {k: obj[k] for k in reversed(list(obj))}
    variante = json.dumps(inverse, ensure_ascii=False, separators=(",", ":"))
    if variante == surface:
        variante = json.dumps(inverse, ensure_ascii=False, indent=1)
    return variante


def _label_action(r: dict) -> dict:
    return {"domaine": r["corps"]["domaine"], "verbe": r["corps"]["verbe"],
            "cible": r["corps"]["cible"]}


def _params_variante(act: dict, params: dict, k: int) -> dict | None:
    """Variante valide de paramètres (texte/mode) pour les actions paramétrées."""
    if not params:
        return None
    p = copy.deepcopy(params)
    if "texte" in p:
        p["texte"] = f"{p['texte']} variante {k + 1}"
    modes = ["auto", "natif", "professeur"]
    if "mode" in p:
        p["mode"] = modes[(modes.index(p["mode"]) + 1 + k) % len(modes)]
    else:
        p["mode"] = modes[k % len(modes)]
    return p if p != params else None


def exemples_actions_stratifies() -> dict:
    """Train/dev/test disjoints stratifiés par action, variantes surface/format/params."""
    ca = corpus_actions()
    actions = A._actions_mesure()
    exemples = []
    for i, act in enumerate(actions):
        par_fmt = {e["format"]: e for e in ca["exemples"] if e["index_action"] == i}
        ordre = list(A.FORMATS_ACTION)
        rotation = ordre[i % len(ordre):] + ordre[:i % len(ordre)]
        split_par_fmt = {rotation[0]: "train", rotation[1]: "dev", rotation[2]: "test"}
        for fid in ordre:
            split = split_par_fmt[fid]
            base = par_fmt[fid]
            r_base = A.interpreter(base["surface"], fid)
            if not r_base["ok"]:
                raise RuntimeError(f"stratifié : base invalide {i} {fid}")
            gold = (_label_action(r_base), r_base["capacite"],
                    r_base["corps"]["parametres"])
            exemples.append({
                "id": f"strat-{split}-{i:02d}-base-{fid}", "index_action": i,
                "split": split, "variante": "base", "surface": base["surface"],
                "format": fid, "capacite": gold[1], "action": gold[0], "params": gold[2],
                "neutre": True, "confirmation": bool(r_base["confirmation"]),
            })
            surf_v = _variante_surface(base["surface"], fid)
            r_v = A.interpreter(surf_v, fid)
            if not r_v["ok"]:
                raise RuntimeError(f"stratifié : variante surface invalide {i} {fid}")
            exemples.append({
                "id": f"strat-{split}-{i:02d}-surface-{fid}", "index_action": i,
                "split": split, "variante": "surface", "surface": surf_v,
                "format": fid, "capacite": r_v["capacite"], "action": _label_action(r_v),
                "params": r_v["corps"]["parametres"], "neutre": True,
                "confirmation": bool(r_v["confirmation"]),
            })
            pv = _params_variante(act, base["params"], i + len(exemples))
            if pv is not None:
                act2 = {"domaine": act["domaine"], "verbe": act["verbe"],
                        "cible": act["cible"], "parametres": pv}
                surf_p = A._surfaces(act2)[fid]
                r_p = A.interpreter(surf_p, fid)
                if not r_p["ok"] or r_p["capacite"] != r_base["capacite"]:
                    raise RuntimeError(f"stratifié : variante params invalide {i} {fid}")
                exemples.append({
                    "id": f"strat-{split}-{i:02d}-params-{fid}", "index_action": i,
                    "split": split, "variante": "params", "surface": surf_p,
                    "format": fid, "capacite": r_p["capacite"], "action": _label_action(r_p),
                    "params": r_p["corps"]["parametres"], "neutre": True,
                    "confirmation": bool(r_p["confirmation"]),
                })
    splits = {s: sorted({e["index_action"] for e in exemples if e["split"] == s})
              for s in SPLITS_ACTIONS}
    toutes = set(range(len(actions)))
    cles = {s: {(e["surface"], e["format"]) for e in exemples if e["split"] == s}
            for s in SPLITS_ACTIONS}
    ids = {s: {e["id"] for e in exemples if e["split"] == s} for s in SPLITS_ACTIONS}
    fuite_cles = sum(len(cles[a] & cles[b])
                     for idx, a in enumerate(SPLITS_ACTIONS)
                     for b in SPLITS_ACTIONS[idx + 1:])
    fuite_ids = sum(len(ids[a] & ids[b])
                    for idx, a in enumerate(SPLITS_ACTIONS)
                    for b in SPLITS_ACTIONS[idx + 1:])
    doublons = len(exemples) - len({(e["surface"], e["format"]) for e in exemples})
    negatifs = dict(ca["negatifs"])
    r_inconnue = A.interpreter("voler case:0", "commande-console")
    negatifs["variante_action_inconnue"] = bool(
        not r_inconnue["ok"]
        and r_inconnue.get("refus", {}).get("code") == "ACTION_INCONNUE")
    cap_trad = next(c for c in A.charger_capacites() if c["id"] == "traduction.traduire")
    params_invalide = {"de": "fr", "vers": "en", "texte": "x", "mode": "magique"}
    try:
        A.valide_parametres(cap_trad, params_invalide)
        negatifs["variante_params_invalides"] = False
    except Exception as exc:  # noqa: BLE001
        negatifs["variante_params_invalides"] = (
            getattr(exc, "code", None) == "PARAMETRE_INVALIDE")
    train = [e for e in exemples if e["split"] == "train"]
    test = [e for e in exemples if e["split"] == "test"]
    tr = [(e["surface"], e["capacite"]) for e in train]
    te = [(e["surface"], e["capacite"]) for e in test]
    s_cap = sonde(tr, te, features_texte)
    classes = sorted({e["capacite"] for e in exemples})
    tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
    s_perm = sonde([(x, tourne[y]) for x, y in tr], te, features_texte)
    chute = round(s_cap["exactitude"] - s_perm["exactitude"], 4)
    variantes = {v: sum(1 for e in exemples if e["variante"] == v)
                 for v in ("base", "surface", "params")}
    controles = {
        "fuite_zero": fuite_cles == 0 and fuite_ids == 0,
        "disjoints": fuite_cles == 0 and fuite_ids == 0 and doublons == 0,
        "toutes_actions_train_test": (
            set(splits["train"]) == toutes and set(splits["test"]) == toutes
            and set(splits["dev"]) == toutes),
        "labels_presents": all({"action", "capacite", "params"} <= set(e)
                               for e in exemples),
        "variantes_presentes": all(variantes[v] > 0 for v in variantes),
        "negatifs_tous": all(negatifs.values()),
        "capacite_reussit": s_cap["exactitude"] >= CLASSE_MIN,
        "etiquettes_permutees_chutent": (s_perm["exactitude"] <= NEG_MAX
                                         and chute >= CHUTE_MIN),
    }
    return {
        "schema": "drave.corpus.interlingua.actions_stratifiees", "version": 1,
        "n_actions": len(actions), "n_exemples": len(exemples),
        "formats": list(A.FORMATS_ACTION), "splits": splits,
        "disjoints": controles["disjoints"],
        "fuite": fuite_cles, "fuite_ids": fuite_ids, "doublons": doublons,
        "tailles": {
            "exemples": len(exemples),
            "par_split": {s: sum(1 for e in exemples if e["split"] == s)
                          for s in SPLITS_ACTIONS},
            "par_action": {str(i): sum(1 for e in exemples if e["index_action"] == i)
                           for i in range(len(actions))},
            "par_format": {f: sum(1 for e in exemples if e["format"] == f)
                           for f in A.FORMATS_ACTION},
            "par_variante": variantes,
        },
        "labels": {"cles": ["action", "capacite", "params"],
                   "tous_presents": controles["labels_presents"]},
        "exactitude_capacite": s_cap["exactitude"],
        "etiquettes_permutees": s_perm["exactitude"],
        "chute_etiquettes_permutees": chute,
        "negatifs": negatifs,
        "controles": controles,
        "exemples": exemples,
    }


def corpus_actions_bruitees() -> dict:
    """Variantes d'actions bruitées (synonymes de verbe, casse/espaces/format JSON)."""
    ca = corpus_actions()
    actions = A._actions_mesure()
    caps = {c["id"]: c for c in A.charger_capacites()}
    variantes = []
    for e in ca["exemples"]:
        act = actions[e["index_action"]]
        cap = caps[e["capacite"]]
        base = A.interpreter(e["surface"], e["format"])
        if not base["ok"]:
            raise RuntimeError(f"actions bruitées : base invalide {e['id']}")
        gold = (_label_action(base), base["capacite"], base["corps"]["parametres"])
        syns = [s for s in cap["synonymes"]
                if A._norm(s) != A._norm(e["action"]["verbe"])]
        syn = syns[e["index_action"] % len(syns)]
        act_syn = {"domaine": act["domaine"], "verbe": syn, "cible": act["cible"],
                   "parametres": act["parametres"]}
        for genre, surface in (
                ("synonyme", A._surfaces(act_syn)[e["format"]]),
                ("surface", _variante_surface(e["surface"], e["format"]))):
            r = A.interpreter(surface, e["format"])
            ok = bool(r["ok"])
            gold_v = ((_label_action(r), r["capacite"],
                       r["corps"]["parametres"]) if ok else None)
            conserve = bool(ok and gold_v == gold)
            variantes.append({
                "id": f"amb-act-{e['index_action']:02d}-{e['format']}-{genre}",
                "base_id": e["id"], "type": genre, "surface": surface,
                "format": e["format"], "gold_conserve": conserve,
                "action": gold_v[0] if ok else None,
                "capacite": gold_v[1] if ok else None,
                "params": gold_v[2] if ok else None,
            })
    negatifs = dict(ca["negatifs"])
    r_inconnue = A.interpreter("voler case:0", "commande-console")
    negatifs["synonyme_inconnu"] = bool(
        not r_inconnue["ok"]
        and r_inconnue.get("refus", {}).get("code") == "ACTION_INCONNUE")
    r_casse = A.interpreter("j0uer case:0", "commande-console")
    negatifs["surface_cassee"] = bool(
        not r_casse["ok"]
        and r_casse.get("refus", {}).get("code") == "ACTION_INCONNUE")
    gold_conserve = all(v["gold_conserve"] for v in variantes)
    par_type = {t: sum(1 for v in variantes if v["type"] == t)
                for t in ("synonyme", "surface")}
    return {
        "schema": "drave.corpus.interlingua.ambiguite.actions", "version": 1,
        "n_base": len(ca["exemples"]), "n_variantes": len(variantes),
        "tailles": {"variantes": len(variantes), "par_type": par_type,
                    "par_format": {f: sum(1 for v in variantes if v["format"] == f)
                                   for f in A.FORMATS_ACTION}},
        "gold_conserve": gold_conserve,
        "gold_conserve_n": sum(1 for v in variantes if v["gold_conserve"]),
        "negatifs": negatifs,
        "controles": {
            "gold_conserve": gold_conserve,
            "variantes_presentes": all(par_type[t] > 0 for t in par_type),
            "negatifs_tous": all(negatifs.values()),
        },
        "variantes": variantes,
    }


# --------------------------------------------------------------------------- 3. traces

FAMILLES = ("execution", "confirmation", "clarification", "refus", "annulation")


def _surface_action(actions: list[dict], i: int, fid: str) -> str:
    return A._surfaces(actions[i % len(actions)])[fid]


def _construire_trace(i: int, actions: list[dict]) -> dict:
    famille = FAMILLES[i % len(FAMILLES)]
    fid = A.FORMATS_ACTION[i % len(A.FORMATS_ACTION)]
    tour = i // len(FAMILLES)
    if famille == "execution":
        k = tour % 8  # morpion + maths : pas de confirmation
        evts = [{"type": "demande", "surface": _surface_action(actions, k, fid), "format": fid}]
        alteration = copy.deepcopy(evts)
        alteration[0]["surface"] = _surface_action(actions, (k + 1) % 8, fid)
    elif famille == "confirmation":
        k = 8 + (tour % 4)  # traduction : confirmation requise
        evts = [{"type": "demande", "surface": _surface_action(actions, k, fid), "format": fid},
                {"type": "confirmation", "confirme": True}]
        alteration = copy.deepcopy(evts)
        alteration[1]["confirme"] = False
    elif famille == "clarification":
        fid = A.FORMATS_ACTION[tour % len(A.FORMATS_ACTION)]
        ra = A.interpreter(_surface_action(actions, 0, fid), fid)
        rb = A.interpreter(_surface_action(actions, 4, fid), fid)
        evts = [{"type": "demande", "candidats": [ra, rb]},
                {"type": "choix", "choix": "c1"}]
        alteration = copy.deepcopy(evts)
        alteration[1]["choix"] = "c2"
    elif famille == "refus":
        f = A.FORMATS_ACTION[tour % len(A.FORMATS_ACTION)]
        surface = "voler case:0" if f != "requete-http" else "{"
        if f == "evenement-ui":
            surface = "voler case:0"
        evts = [{"type": "demande", "surface": surface, "format": f}]
        alteration = copy.deepcopy(evts)
        alteration[0]["surface"] = _surface_action(
            actions, 0, "commande-console" if f == "evenement-ui" else f)
        alteration[0] = {"type": "demande",
                         "surface": _surface_action(actions, 0, f),
                         "format": f}
    else:  # annulation
        k = tour % 8
        evts = [{"type": "demande", "surface": _surface_action(actions, k, fid), "format": fid},
                {"type": "annulation"}]
        alteration = copy.deepcopy(evts)
        alteration[0]["surface"] = _surface_action(actions, (k + 1) % 8, fid)
    return {"id": f"trace-{i:02d}", "famille": famille, "format": fid,
            "evenements": evts, "alteration": alteration}


def _actes_trace(trace: dict, resultats: list[dict]) -> list[str]:
    """Actes couverts par une trace (demande, clarification, confirmation, exécution, refus, annulation)."""
    vus: set[str] = set()
    for evt in trace["evenements"]:
        typ = evt.get("type")
        if typ == "demande":
            vus.add("demande")
        elif typ == "confirmation":
            vus.add("confirmation")
        elif typ == "annulation":
            vus.add("annulation")
    for r in resultats:
        if not r.get("ok"):
            vus.add("refus")
        statut = r.get("etat", {}).get("statut")
        if statut == "clarification":
            vus.add("clarification")
        elif statut == "confirmation":
            vus.add("confirmation")
        elif statut == "settled":
            vus.add("execution")
    return [a for a in ACTES_TRACE if a in vus]


def traces_interaction(n: int = 60) -> dict:
    """Traces déterministes rejouables ; actes et familles couverts, rejeu identique/altéré."""
    if n < 1:
        raise ValueError("n doit être >= 1")
    actions = A._actions_mesure()
    traces = []
    familles_vues: dict[str, int] = {}
    actes_vus = {a: 0 for a in ACTES_TRACE}
    formats_vus: dict[str, int] = {f: 0 for f in A.FORMATS_ACTION}
    for i in range(n):
        t = _construire_trace(i, actions)
        s = I.Session()
        resultats = [s.evenement(e) for e in t["evenements"]]
        rejeu = I.rejouer(t["evenements"])
        rejeu_altere = I.rejouer(t["alteration"])
        rejeu_identique = bool(rejeu == resultats)
        altere_different = bool(rejeu_altere != resultats)
        familles_vues[t["famille"]] = familles_vues.get(t["famille"], 0) + 1
        formats_vus[t["format"]] = formats_vus.get(t["format"], 0) + 1
        actes = _actes_trace(t, resultats)
        for a in actes:
            actes_vus[a] += 1
        traces.append({
            "id": t["id"], "famille": t["famille"], "format": t["format"],
            "actes": actes,
            "evenements": t["evenements"], "resultats": resultats,
            "alteration": t["alteration"],
            "rejeu_identique": rejeu_identique,
            "rejeu_altere_different": altere_different,
            "statut_final": resultats[-1].get("etat", {}).get("statut"),
            "ok_final": bool(resultats[-1].get("ok")),
            "confirmation_requise": any(
                r.get("etat", {}).get("statut") == "confirmation" for r in resultats),
            "refus_final": any(not r.get("ok") for r in resultats),
        })
    familles_couvertes = sorted(familles_vues)
    equilibre_familles = (max(familles_vues.values()) - min(familles_vues.values()) <= 1
                          if familles_vues else False)
    actes_couverts = [a for a in ACTES_TRACE if actes_vus.get(a, 0) > 0]
    controles = {
        "rejeu_identique": all(t["rejeu_identique"] for t in traces),
        "rejeu_altere_different": all(t["rejeu_altere_different"] for t in traces),
        "actes_tous_couverts": set(actes_couverts) == set(ACTES_TRACE),
        "familles_equilibrees": equilibre_familles,
        "formats_couverts": set(formats_vus) == set(A.FORMATS_ACTION),
    }
    return {
        "schema": "drave.corpus.interlingua.traces",
        "version": 2,
        "n": n,
        "tailles": {"traces": len(traces),
                    "evenements": sum(len(t["evenements"]) for t in traces),
                    "par_famille": familles_vues,
                    "par_acte": actes_vus,
                    "par_format": formats_vus},
        "actes": list(ACTES_TRACE),
        "actes_couverts": actes_couverts,
        "familles_couvertes": familles_couvertes,
        "rejeu_identique": controles["rejeu_identique"],
        "rejeu_altere_different": controles["rejeu_altere_different"],
        "controles": controles,
        "traces": traces,
    }


# --------------------------------------------------------------------------- 4. mesure

def mesurer(seeds: tuple[int, ...] = SEEDS_DEFAUT, n: int = 60,
            n_traces: int = 60) -> dict:
    """Mesure agrégée JSON strict (sans NaN) : tailles, fuite, chutes, temps."""
    t0 = time.perf_counter()
    par_seed = [_evaluer_seed(n, s) for s in seeds]
    ca = corpus_actions()
    ti = traces_interaction(n_traces)
    eas = exemples_actions_stratifies()
    amb_sem_seeds = [corpus_semantique_bruite(n, s) for s in seeds]
    amb_act = corpus_actions_bruitees()
    moy = lambda cle: round(sum(s[cle] for s in par_seed) / len(par_seed), 4)  # noqa: E731
    sem = {
        "seeds": list(seeds),
        "n_docs": n, "n_surfaces_par_seed": n * len(F.formats_ids()),
        "n_surfaces_total": sum(s["n_surfaces"] for s in par_seed),
        "folds": NB_FOLDS,
        "fuite": sum(s["fuite"] for s in par_seed),
        "classe_moyenne": moy("classe_moyenne"),
        "classe_min": min(s["classe_min"] for s in par_seed),
        "etiquettes_permutees_moyenne": moy("etiquettes_permutees_moyenne"),
        "corpus_permute_moyenne": moy("corpus_permute_moyenne"),
        "unigramme_moyenne": moy("unigramme_moyenne"),
        "chute_etiquettes_permutees": moy("chute_etiquettes_permutees"),
        "chute_corpus_permute": moy("chute_corpus_permute"),
        "chute_unigramme": moy("chute_unigramme"),
        "controles": {k: all(s["controles"][k] for s in par_seed)
                      for k in par_seed[0]["controles"]},
        "par_seed": par_seed,
    }
    ac = {
        "n_actions": ca["n_actions"], "n_surfaces": ca["n_surfaces"],
        "splits": ca["splits"], "disjoints": ca["disjoints"],
        "tailles": ca["tailles"], "negatifs": ca["negatifs"],
        "gold_limite": ca["gold"]["limite"],
        "controles": {"disjoints": ca["disjoints"],
                      "negatifs_tous": all(ca["negatifs"].values())},
    }
    moy_amb = lambda cle: round(  # noqa: E731
        sum(a[cle] for a in amb_sem_seeds) / len(amb_sem_seeds), 4)
    amb_sem = {
        "seeds": list(seeds), "n_docs": n, "folds": NB_FOLDS,
        "n_variantes_total": sum(a["tailles"]["variantes_surfaces"]
                                 for a in amb_sem_seeds),
        "fuite": sum(a["fuite"] for a in amb_sem_seeds),
        "gold_conserve": all(a["gold_conserve"] for a in amb_sem_seeds),
        "variantes_distinctes": all(a["variantes_distinctes"] for a in amb_sem_seeds),
        "bruit_moyenne": moy_amb("bruit_moyenne"),
        "bruit_min": min(a["bruit_min"] for a in amb_sem_seeds),
        "etiquettes_permutees_moyenne": moy_amb("etiquettes_permutees_moyenne"),
        "etiquettes_permutees_max": max(a["etiquettes_permutees_max"]
                                        for a in amb_sem_seeds),
        "neutre_moyenne": moy_amb("neutre_moyenne"),
        "neutre_max": max(a["neutre_max"] for a in amb_sem_seeds),
        "chute_etiquettes_permutees": moy_amb("chute_etiquettes_permutees"),
        "chute_neutre": moy_amb("chute_neutre"),
        "controles": {k: all(a["controles"][k] for a in amb_sem_seeds)
                      for k in amb_sem_seeds[0]["controles"]},
        "par_seed": [{k: v for k, v in a.items() if k != "variantes"}
                     for a in amb_sem_seeds],
    }
    amb_actions = {k: v for k, v in amb_act.items() if k != "variantes"}
    ambiguite = {
        "semantique": amb_sem,
        "actions": amb_actions,
        "controles": {
            "semantique": all(amb_sem["controles"].values()),
            "actions": all(amb_act["controles"].values()),
        },
    }
    acs = {
        "n_actions": eas["n_actions"], "n_exemples": eas["n_exemples"],
        "splits": eas["splits"], "disjoints": eas["disjoints"],
        "fuite": eas["fuite"], "fuite_ids": eas["fuite_ids"],
        "doublons": eas["doublons"],
        "tailles": eas["tailles"], "labels": eas["labels"],
        "exactitude_capacite": eas["exactitude_capacite"],
        "etiquettes_permutees": eas["etiquettes_permutees"],
        "chute_etiquettes_permutees": eas["chute_etiquettes_permutees"],
        "negatifs": eas["negatifs"], "controles": eas["controles"],
    }
    tr = {
        "n": ti["n"], "tailles": ti["tailles"],
        "actes": ti["actes"], "actes_couverts": ti["actes_couverts"],
        "familles_couvertes": ti["familles_couvertes"],
        "rejeu_identique": ti["rejeu_identique"],
        "rejeu_altere_different": ti["rejeu_altere_different"],
        "controles": ti["controles"],
    }
    controles = {
        "semantique": all(sem["controles"].values()),
        "actions": all(ac["controles"].values()),
        "actions_stratifiees": all(eas["controles"].values()),
        "ambiguite": all(ambiguite["controles"].values()),
        "traces": all(tr["controles"].values()),
    }
    temps = round(time.perf_counter() - t0, 4)
    return {
        "schema": "drave.mesure.interlingua_corpus",
        "version": 2,
        "seeds": list(seeds),
        "semantique": sem,
        "actions": ac,
        "actions_stratifiees": acs,
        "ambiguite": ambiguite,
        "traces": tr,
        "controles": controles,
        "temps_s": temps,
        "limites": [
            "corpus synthétique/jouet (vocabulaire fermé, 3 classes)",
            "pas de gold humain, pas de T15/B13",
            "gold actions dérivé mécaniquement de actions.interpreter (circulaire)",
            "exemples stratifiés et variantes bruitées dérivés du registre fermé",
            "traces issues d'actions canoniques du registre (pas de langage libre)",
            "acte demande présent dans toutes les traces (équilibre des 5 familles de sortie)",
        ],
    }


def _json_strict(valeur: Any) -> str:
    return json.dumps(valeur, ensure_ascii=False, indent=1, allow_nan=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.mesure:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(_json_strict(m), encoding="utf-8")
        s, ac, tr = m["semantique"], m["actions"], m["traces"]
        print(f"  sémantique : {s['n_docs']} docs × 6 formats × {len(s['seeds'])} seeds"
              f" = {s['n_surfaces_total']} surfaces · fuite {s['fuite']}"
              f" · classe min {s['classe_min']}")
        print(f"  contrôles : permutées {s['etiquettes_permutees_moyenne']}"
              f" (chute {s['chute_etiquettes_permutees']}) · corpus {s['corpus_permute_moyenne']}"
              f" (chute {s['chute_corpus_permute']}) · unigramme {s['unigramme_moyenne']}"
              f" (chute {s['chute_unigramme']})")
        print(f"  actions : {ac['n_actions']} × 3 = {ac['n_surfaces']} exemples"
              f" · splits {[len(ac['splits'][k]) for k in ('train', 'dev', 'test')]}"
              f" · négatifs {sum(1 for v in ac['negatifs'].values() if v)}/{len(ac['negatifs'])}")
        acs = m["actions_stratifiees"]
        print(f"  stratifiées : {acs['n_exemples']} exemples · splits "
              f"{acs['tailles']['par_split']} · fuite {acs['fuite']}"
              f" · variantes {acs['tailles']['par_variante']}"
              f" · capacité {acs['exactitude_capacite']} (permutées "
              f"{acs['etiquettes_permutees']})")
        amb = m["ambiguite"]
        print(f"  ambiguïté : sémantique {amb['semantique']['n_variantes_total']} variantes"
              f" · bruit {amb['semantique']['bruit_moyenne']}"
              f" · gold {amb['semantique']['gold_conserve']} · actions "
              f"{amb['actions']['n_variantes']} variantes gold "
              f"{amb['actions']['gold_conserve']}")
        print(f"  traces : {tr['n']} traces · {tr['tailles']['evenements']} événements"
              f" · actes {tr['actes_couverts']}"
              f" · rejeu identique {tr['rejeu_identique']}"
              f" · altéré différent {tr['rejeu_altere_different']}")
        print(f"  contrôles globaux : {m['controles']} · temps {m['temps_s']}s")
        print(f"  écrit : {p}")
        return 0 if all(m["controles"].values()) else 1
    print("usage : --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
