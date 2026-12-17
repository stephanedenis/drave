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
3. `traces_interaction(n=30)` : traces déterministes via `interaction.Session`
   (demande → clarification/confirmation → exécution/refus/annulation) ; événements
   rejouables par `interaction.rejouer`, rejeu identique et rejeu altéré différent.

`mesurer(seeds=(0, 1, 2))` agrège tailles, fuite=0, chutes des contrôles négatifs, temps.
Usage :
  python3 -m tools.interactions.corpus_interlingua --mesure reports/interlingua-corpus.json
"""
from __future__ import annotations

import argparse
import copy
import json
import pathlib
import random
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


def traces_interaction(n: int = 30) -> dict:
    """Traces déterministes rejouables ; rejeu identique, rejeu altéré différent."""
    if n < 1:
        raise ValueError("n doit être >= 1")
    actions = A._actions_mesure()
    traces = []
    familles_vues: dict[str, int] = {}
    for i in range(n):
        t = _construire_trace(i, actions)
        s = I.Session()
        resultats = [s.evenement(e) for e in t["evenements"]]
        rejeu = I.rejouer(t["evenements"])
        rejeu_altere = I.rejouer(t["alteration"])
        rejeu_identique = bool(rejeu == resultats)
        altere_different = bool(rejeu_altere != resultats)
        familles_vues[t["famille"]] = familles_vues.get(t["famille"], 0) + 1
        traces.append({
            "id": t["id"], "famille": t["famille"], "format": t["format"],
            "evenements": t["evenements"], "resultats": resultats,
            "alteration": t["alteration"],
            "rejeu_identique": rejeu_identique,
            "rejeu_altere_different": altere_different,
            "statut_final": resultats[-1].get("etat", {}).get("statut"),
            "ok_final": bool(resultats[-1].get("ok")),
        })
    return {
        "schema": "drave.corpus.interlingua.traces",
        "version": 1,
        "n": n,
        "tailles": {"traces": len(traces),
                    "evenements": sum(len(t["evenements"]) for t in traces),
                    "par_famille": familles_vues},
        "rejeu_identique": all(t["rejeu_identique"] for t in traces),
        "rejeu_altere_different": all(t["rejeu_altere_different"] for t in traces),
        "traces": traces,
    }


# --------------------------------------------------------------------------- 4. mesure

def mesurer(seeds: tuple[int, ...] = SEEDS_DEFAUT, n: int = 60, n_traces: int = 30) -> dict:
    """Mesure agrégée JSON strict (sans NaN) : tailles, fuite, chutes, temps."""
    t0 = time.perf_counter()
    par_seed = [_evaluer_seed(n, s) for s in seeds]
    ca = corpus_actions()
    ti = traces_interaction(n_traces)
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
    tr = {
        "n": ti["n"], "tailles": ti["tailles"],
        "rejeu_identique": ti["rejeu_identique"],
        "rejeu_altere_different": ti["rejeu_altere_different"],
        "controles": {"rejeu_identique": ti["rejeu_identique"],
                      "rejeu_altere_different": ti["rejeu_altere_different"]},
    }
    controles = {
        "semantique": all(sem["controles"].values()),
        "actions": all(ac["controles"].values()),
        "traces": all(tr["controles"].values()),
    }
    temps = round(time.perf_counter() - t0, 4)
    return {
        "schema": "drave.mesure.interlingua_corpus",
        "version": 1,
        "seeds": list(seeds),
        "semantique": sem,
        "actions": ac,
        "traces": tr,
        "controles": controles,
        "temps_s": temps,
        "limites": ["corpus synthétique/jouet (vocabulaire fermé, 3 classes)",
                    "pas de gold humain, pas de T15/B13",
                    "traces issues d'actions canoniques du registre (pas de langage libre)"],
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
        print(f"  traces : {tr['n']} traces · {tr['tailles']['evenements']} événements"
              f" · rejeu identique {tr['rejeu_identique']}"
              f" · altéré différent {tr['rejeu_altere_different']}")
        print(f"  contrôles globaux : {m['controles']} · temps {m['temps_s']}s")
        print(f"  écrit : {p}")
        return 0 if all(m["controles"].values()) else 1
    print("usage : --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
