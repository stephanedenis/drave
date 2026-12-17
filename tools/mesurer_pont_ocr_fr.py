#!/usr/bin/env python3
"""mesurer_pont_ocr_fr.py — le pont dhātu × V14 sur les textes OCR FRANÇAIS (N6.7).

POURQUOI. Le pont français natif ([`rapport-pont-dhatu-v14-fr.md`]) est mesuré sur trois
textes propres ; le pont OCR n'a été mesuré qu'en anglais ([`rapport-pont-dhatu-v14.md`],
8 textes de `work/ocr-eng/`, décomposeur Panini). Les textes OCR français de la campagne
(`work/dossier-vivant/ocr-index.jsonl`, 186 `fra`) n'ont pas de texte brut stocké : ils ont
une RSN (`rsn-ocr/`, signée par `signer_fr` + le lexique V14) et un index de termes
(`termes-ocr.jsonl`, 600 termes/doc avec comptes, sur les 40 000 premiers caractères
ré-OCRés). Ce script mesure le pont sur les deux populations disponibles et nomme les limites.

DEUX DISPOSITIFS.
  1. CAMPAGNE OCR (`termes-ocr.jsonl`, 186 docs `fra`, dont 76 contenus uniques) : sac de
     mots à comptes, tokenisé avec la règle du pont FR (`tokeniser` de `dhatu_v14_fr.py`,
     qui coupe les élisions), filtré par `est_contenu`, restreint aux mots de l'artefact
     `lexique-v14-30k.npz` qui déclenchent une liste `FRANCAIS`. L'atome dominant vient du
     même lexique que `signer_fr`. Population principale = les 186 docs tels qu'indexés ;
     contrôle de non-indépendance = 76 contenus uniques (hash OCR) ; sensibilités =
     niveau type, sans cognats, sans document à langue suspecte.
  2. TEXTES OCR BRUTS (pour le protocole EXACT du pont FR : tokenisation, mots de contenu,
     `lexique`, `FRANCAIS`, plafond 40 000 car.) : les 5 documents uniques de
     `work/ocr/cegep64/par-doc/`, les 40 000 premiers caractères du train CEGEP propre
     (`work/ocr/cegep64/propre/train.txt`), le val CEGEP (`.../val.txt`), et le test CEGEP
     (non français, mesuré et écarté du pool). Chaque texte est aussi signé par `signer_fr`
     et la RSN produite est vérifiée par `tools.rsn_codec.verifier`.

CONTRÔLES NÉGATIFS (comme le pont FR, 10 000 tirages, graine 20261203, p =
(1 + #{nul >= observé}) / (1 + tirages)) : table permutée, atomes mélangés, listes mélangées,
listes échangées, plus la constante. La comparaison anglaise reprend l'artefact existant
`reports/pont-dhatu-v14-ocr.json` (8 docs OCR anglais, 1 552 observables, 0,511) — non
recalculée ici (le décomposeur Panini n'est pas chargé).

CE QUE LA MESURE NE DIT PAS. Les textes bruts de la campagne ne sont pas stockés : les
observables de la campagne sont un plancher (termes top-600 seulement, tokens de longueur
>= 3 avant tokenisation FR, stopwords de `ocr_termes.py`). Le libellé de langue `fra` vient
de `ocr_scans.py` (comptage de mots-outils sur les 4 000 premiers caractères), non vérifié
mot à mot. L'artefact V14 français est une projection apprise (bruit) et les listes sont
petites : mêmes réserves que le pont FR natif.

USAGE.
  python3 tools/mesurer_pont_ocr_fr.py --json reports/n6-7-ocr-fr.json
  python3 tools/mesurer_pont_ocr_fr.py --n-perm 200 --essai   # fumée, sans écrire la fiche
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import pathlib
import sys
import time
import unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import DHATUS, FRANCAIS, LEXIQUE as LEXIQUE_EN, MAPPING  # noqa: E402
from tools.dhatu_v14_fr import (  # noqa: E402  (importé, jamais modifié)
    ATOMES, GRAINE, IDX, N_PERM, STOPWORDS, controle_constante, dhatau_fr,
    est_contenu, lexique_normalise, mesurer, mesurer_texte, normaliser, tokeniser,
)
from tools.lexique_v14 import charger  # noqa: E402
from tools.drave_quotidien import signer_fr  # noqa: E402
from tools.rsn_codec import encoder, verifier as verifier_rsn  # noqa: E402

VIVANT = RACINE / "work/dossier-vivant"
TERMES_OCR = VIVANT / "termes-ocr.jsonl"
OCR_INDEX = VIVANT / "ocr-index.jsonl"
RSN_OCR = VIVANT / "rsn-ocr"
LEX_META = RACINE / "reports/lexique-v14-30k.meta.json"
TABLE_GELÉE = RACINE / "reports/table-pont-dhatu-v14.json"
ANGLAIS_JSON = RACINE / "reports/pont-dhatu-v14-ocr.json"
ANGLAIS_POOL = RACINE / "reports/pont-dhatu-v14-ocr-pool.json"
PAR_DOC = RACINE / "work/ocr/cegep64/par-doc"
CEGEP_TRAIN = RACINE / "work/ocr/cegep64/propre/train.txt"
CEGEP_VAL = RACINE / "work/ocr/cegep64/propre/val.txt"
CEGEP_TEST = RACINE / "data/corpus_ocr_cegep/test.txt"
LIMITE = 40000
JOUR = "2026-12-17"


def sha256_fichier(chemin: pathlib.Path) -> str | None:
    return hashlib.sha256(chemin.read_bytes()).hexdigest() if chemin.exists() else None


def sha256_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- construction


def termes_vers_jetons(termes: dict) -> collections.Counter:
    """Applique la tokenisation FR du pont (élisions coupées) aux termes indexés, comptes gardés."""
    c: collections.Counter = collections.Counter()
    for terme, n in (termes or {}).items():
        try:
            n = int(n)
        except (TypeError, ValueError):
            continue
        for tok in tokeniser(str(terme)):
            if tok:
                c[tok] += n
    return c


def observables_depuis_termes(termes: dict, lex: dict, listes: dict | None = None) -> tuple[list, dict]:
    """[(mot, atome dominant)] au niveau jeton + méta, règles du pont FR."""
    listes = FRANCAIS if listes is None else listes
    c = termes_vers_jetons(termes)
    cache: dict = {}
    contenu = 0
    obs: list[tuple[str, str]] = []
    for mot, n in c.items():
        if not est_contenu(mot):
            continue
        contenu += n
        v = lex.get(mot)
        if not v or not dhatau_fr(mot, listes, cache):
            continue
        atome = max(v, key=v.get)
        if atome not in MAPPING:
            continue
        obs.extend([(mot, atome)] * n)
    meta = {
        "termes_indexes": sum(int(n) for n in (termes or {}).values() if str(n).lstrip("-").isdigit()),
        "types_termes": len(termes or {}),
        "jetons_reconstruits": sum(c.values()),
        "mots_contenu_top600": contenu,
        "observables": len(obs),
        "types_observables": len({w for w, _ in obs}),
        "couverture_termes": round(len(obs) / contenu, 4) if contenu else None,
    }
    return obs, meta


def observables_depuis_texte(texte: str, lex: dict, listes: dict | None = None) -> tuple[list, dict]:
    """Règles exactes de `dhatu_v14_fr.mesurer_texte`, sans lancer les permutations."""
    listes = FRANCAIS if listes is None else listes
    jetons = tokeniser(texte)
    contenu = [t for t in jetons if est_contenu(t)]
    cache: dict = {}
    obs: list[tuple[str, str]] = []
    couverts = 0
    for mot in contenu:
        v = lex.get(mot)
        if not v:
            continue
        couverts += 1
        if not dhatau_fr(mot, listes, cache):
            continue
        atome = max(v, key=v.get)
        if atome not in MAPPING:
            continue
        obs.append((mot, atome))
    meta = {
        "caracteres": len(texte),
        "jetons": len(jetons),
        "mots_contenu": len(contenu),
        "types_contenu": len(set(contenu)),
        "couverts_artefact": couverts,
        "types_observables": len({w for w, _ in obs}),
        "observables": len(obs),
        "couverture": round(len(obs) / len(contenu), 4) if contenu else None,
        "couverture_artefact": round(couverts / len(contenu), 4) if contenu else None,
    }
    return obs, meta


def mesure(obs: list, n_perm: int, graine: int, controles=("table", "atomes", "listes", "listes_echangees"),
           avec_detail: bool = True) -> dict:
    if not obs:
        return {"observables": 0, "succes": 0, "taux": None, "controles": {},
                "par_dhatu_predit": {}, "par_atome": {}}
    r = mesurer(obs, n_perm=n_perm, graine=graine, controles=controles)
    if not avec_detail:
        r.pop("par_dhatu_predit", None)
        r.pop("par_atome", None)
    return r


# --------------------------------------------------------------------------- campagne OCR


def mesurer_campagne(lex: dict, n_perm: int, graine: int, avec_par_doc: bool = True) -> dict:
    t0 = time.time()
    index = {}
    for ligne in open(OCR_INDEX, encoding="utf-8"):
        try:
            x = json.loads(ligne)
        except json.JSONDecodeError:
            continue
        index[x.get("id")] = x
    rows = []
    for ligne in open(TERMES_OCR, encoding="utf-8"):
        try:
            x = json.loads(ligne)
        except json.JSONDecodeError:
            continue
        if x.get("langue") == "fra":
            rows.append(x)
    # RSN française de la campagne : vérifiées par le codec
    rows_by_id = {x["id"]: x for x in rows}
    rsn_ok = rsn_bad = rsn_absent = 0
    for x in rows:
        p = RSN_OCR / f"{x['id']}.rsn.json"
        if not p.exists():
            rsn_absent += 1
            continue
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            refus = verifier_rsn(d)
        except Exception:
            refus = ["illisible"]
        if refus:
            rsn_bad += 1
        else:
            rsn_ok += 1
    # langue des extraits (heuristique sur 400 caractères)
    from tools.v14_francais import STOP as STOP_V14
    en = {"the", "and", "of", "to", "a", "in", "is", "that", "for", "with", "as", "on", "are"}
    suspects = []
    populations = {}
    docs_meta = {}
    uniques = {}
    for x in rows:
        obs, meta = observables_depuis_termes(x.get("termes", {}), lex)
        xid = x["id"]
        populations[xid] = obs
        idx = index.get(xid, {})
        extrait = (x.get("extrait") or "").lower().split()
        fr = sum(1 for m in extrait if m in STOP_V14)
        en_c = sum(1 for m in extrait if m in en)
        if en_c > fr:
            suspects.append({"id": xid, "fr": fr, "en": en_c,
                             "relpath": x.get("relpath"), "extrait": (x.get("extrait") or "")[:120]})
        docs_meta[xid] = {
            **meta,
            "source": x.get("source"),
            "relpath": x.get("relpath"),
            "pages": idx.get("pages") if idx.get("pages") is not None else x.get("pages"),
            "n_index": x.get("n"),
            "couverture_index": round(len(obs) / x["n"], 4) if x.get("n") else None,
            "langue": x.get("langue"),
            "hash_ocr": idx.get("hash"),
            "couverture_declaree": x.get("couverture"),
            "extrait_fr": fr,
            "extrait_en": en_c,
        }
        h = idx.get("hash") or sha256_texte(json.dumps(x.get("termes", {}), sort_keys=True, ensure_ascii=False))
        if h not in uniques:
            uniques[h] = {"repr": xid, "ids": []}
        uniques[h]["ids"].append(xid)

    def agreger(ids: list[str], cle: str) -> dict:
        obs_all: list = []
        for i in ids:
            obs_all.extend(populations[i])
        r = mesure(obs_all, n_perm, graine, avec_detail=True)
        r["documents"] = len(ids)
        r["pages"] = sum(int(docs_meta[i].get("pages") or 0) for i in ids)
        r["termes_indexes"] = sum(int(docs_meta[i].get("termes_indexes") or 0) for i in ids)
        r["mots_contenu_top600"] = sum(int(docs_meta[i].get("mots_contenu_top600") or 0) for i in ids)
        r["n_index"] = sum(int(docs_meta[i].get("n_index") or 0) for i in ids)
        r["types_observables"] = len({w for w, _ in obs_all})
        r["couverture_index"] = (round(len(obs_all) / r["n_index"], 4) if r["n_index"] else None)
        r["couverture_termes"] = (round(len(obs_all) / r["mots_contenu_top600"], 4)
                                  if r["mots_contenu_top600"] else None)
        r["documents_avec_observables"] = sum(1 for i in ids if populations[i])
        r["_obs"] = obs_all  # retiré avant sérialisation
        return r

    ids_186 = [x["id"] for x in rows]
    ids_76 = [g["repr"] for g in uniques.values()]
    pool_186 = agreger(ids_186, "pool_186")
    pool_76 = agreger(ids_76, "pool_76_uniques")
    # niveau type (un mot = un jeton, première occurrence) sur le pool dédoublonné
    vus, types = set(), []
    for mot, atome in pool_76["_obs"]:
        if mot not in vus:
            vus.add(mot)
            types.append((mot, atome))
    niveau_type = mesure(types, n_perm, graine, avec_detail=True)
    niveau_type["note"] = "un type = un mot (première occurrence), pool 76 contenus uniques"
    # sensibilité sans les mots cognats des listes anglaises (table seule)
    en_mots = set().union(*LEXIQUE_EN.values())
    sans_cognats_obs = [o for o in pool_76["_obs"] if o[0] not in en_mots]
    cognats_obs = [o for o in pool_76["_obs"] if o[0] in en_mots]
    sans_cognats = mesure(sans_cognats_obs, n_perm, graine, controles=("table",), avec_detail=True)
    sans_cognats["retires"] = len(cognats_obs)
    sans_cognats["types_cognats"] = sorted({w for w, _ in cognats_obs})
    sans_cognats["taux_cognats"] = (round(sum(1 for w, a in cognats_obs if MAPPING[a] in dhatau_fr(w)) / len(cognats_obs), 4)
                                    if cognats_obs else None)
    sans_cognats["note"] = "mots présents dans les listes anglaises LEXIQUE retirés"
    # sensibilité clés réparées : ponctuation de bord retirée, doublons fusionnés par moyenne
    lex2 = lexique_normalise(lex)
    obs_rep = []
    for i in ids_76:
        o, _ = observables_depuis_termes(rows_by_id[i].get("termes", {}), lex2)
        obs_rep.extend(o)
    cles_normalisees = mesure(obs_rep, n_perm, graine, controles=("table",), avec_detail=True)
    cles_normalisees["formes_normalisees"] = len(lex2)
    cles_normalisees["note"] = ("clés de bord de l'artefact réparées et doublons fusionnés par moyenne ; "
                                "pool 76 contenus uniques, contrôle table seul")
    # sensibilité sans le document à langue suspecte (5 copies d'un même contenu)
    ids_suspects = {s["id"] for s in suspects}
    ids_propres = [i for i in ids_76 if i not in ids_suspects]
    pool_sans_suspects = agreger(ids_propres, "pool_sans_suspects")

    # par document (uniquement les 76 contenus uniques : les 110 copies ont le même texte)
    par_doc = []
    if avec_par_doc:
        for h, g in uniques.items():
            i = g["repr"]
            obs = populations[i]
            if not obs:
                par_doc.append({**docs_meta[i], "id": i, "copies": len(g["ids"]),
                                "hash_ocr": h, "mesure": {"observables": 0, "succes": 0, "taux": None,
                                                          "controles": {}}})
                continue
            r = mesure(obs, n_perm, graine, controles=("table",), avec_detail=False)
            par_doc.append({**docs_meta[i], "id": i, "copies": len(g["ids"]),
                            "hash_ocr": h, "mesure": r})
        par_doc.sort(key=lambda d: -(d.get("observables") or 0))
    # constante (pool 76)
    constante = controle_constante({"_pool": pool_76["_obs"]})

    for r in (pool_186, pool_76, pool_sans_suspects):
        r.pop("_obs", None)
    return {
        "source": "work/dossier-vivant/termes-ocr.jsonl + ocr-index.jsonl + rsn-ocr/",
        "sha256_termes_ocr": sha256_fichier(TERMES_OCR),
        "sha256_ocr_index": sha256_fichier(OCR_INDEX),
        "documents_fra_indexes": len(rows),
        "contenus_uniques": len(uniques),
        "copies_en_double": len(rows) - len(uniques),
        "documents_avec_observables_186": pool_186["documents_avec_observables"],
        "documents_avec_observables_76": pool_76["documents_avec_observables"],
        "rsn_fra": {"ok": rsn_ok, "refusees": rsn_bad, "absentes": rsn_absent},
        "documents_suspects_langue": suspects,
        "pool_186": pool_186,
        "pool_76_uniques": pool_76,
        "pool_sans_suspects_langue": pool_sans_suspects,
        "niveau_type": niveau_type,
        "sans_cognats": sans_cognats,
        "cles_normalisees": cles_normalisees,
        "controle_constante": constante,
        "par_document_76": par_doc,
        "duree_s": round(time.time() - t0, 2),
    }


# --------------------------------------------------------------------------- OCR brut exact


def mesurer_ocr_brut(lex: dict, lex_y: tuple, n_perm: int, graine: int) -> dict:
    t0 = time.time()
    # 1) les documents uniques de work/ocr/cegep64/par-doc (dédup par sha256)
    docs = []
    vus = {}
    for p in sorted(PAR_DOC.glob("*.txt")):
        h = sha256_fichier(p)
        if h in vus:
            continue
        vus[h] = p.name
        texte = p.read_text(encoding="utf-8", errors="replace")[:LIMITE]
        docs.append({"nom": "pardoc_" + p.stem, "chemin": str(p.relative_to(RACINE)),
                     "sha256_fichier": h, "sha256_texte": sha256_texte(texte), "famille": "par-doc",
                     "texte": texte})
    # 2) corpus CEGEP propre
    for nom, p, famille in (("cegep_train_40k", CEGEP_TRAIN, "cegep"),
                            ("cegep_val", CEGEP_VAL, "cegep"),
                            ("cegep_test", CEGEP_TEST, "cegep")):
        if not p.exists():
            continue
        texte = p.read_text(encoding="utf-8", errors="replace")[:LIMITE]
        docs.append({"nom": nom, "chemin": str(p.relative_to(RACINE)),
                     "sha256_fichier": sha256_fichier(p), "sha256_texte": sha256_texte(texte),
                     "famille": famille, "texte": texte})
    from tools.v14_francais import STOP as STOP_V14
    en = {"the", "and", "of", "to", "a", "in", "is", "that", "for", "with", "as", "on", "are"}
    resultats = {}
    pops = {}
    pops_rep = {}
    lex2 = lexique_normalise(lex)
    for d in docs:
        texte = d.pop("texte")
        mots = texte[:4000].lower().split()
        fr = sum(1 for m in mots if m in STOP_V14)
        en_c = sum(1 for m in mots if m in en)
        obs, meta = observables_depuis_texte(texte, lex)
        pops[d["nom"]] = obs
        obs_rep, _ = observables_depuis_texte(texte, lex2)
        pops_rep[d["nom"]] = obs_rep
        # mesure par document (table 10 000 tirages) via la fonction du pont FR
        r, _ = mesurer_texte(texte, lex, n_perm=n_perm, graine=graine, controles=("table",))
        r["meta_bridge"] = meta
        r["langue_indice"] = {"fr_mots_outils": fr, "en_mots_outils": en_c,
                              "francais_probable": fr >= en_c}
        # signature RSN par signer_fr + lexique, vérifiée par le codec
        c = signer_fr(texte, lex_y[0], lex_y[1], langue="fra")
        doc_rsn = encoder(c["body"], c["annotation"])
        refus = verifier_rsn(doc_rsn)
        r["signer_fr"] = {"jetons": c["jetons"], "atomes_distincts": c["atomes_distincts"],
                          "couverture": c["annotation"]["couverture"],
                          "inconnu": c["annotation"]["inconnu"],
                          "hash": c["hash"], "rsn_valide": not refus, "refus": refus}
        d["mesure"] = r
        resultats[d["nom"]] = d

    def pool(noms: list[str]) -> dict:
        obs = [o for n in noms for o in pops.get(n, [])]
        r = mesure(obs, n_perm, graine, avec_detail=True)
        r["textes"] = noms
        r["documents"] = len(noms)
        r["caracteres"] = sum(resultats[n]["mesure"]["meta_bridge"]["caracteres"] for n in noms)
        r["mots_contenu"] = sum(resultats[n]["mesure"]["meta_bridge"]["mots_contenu"] for n in noms)
        r["couverture"] = round(len(obs) / r["mots_contenu"], 4) if r["mots_contenu"] else None
        return r

    tous_sauf_test = [n for n in resultats if n != "cegep_test"]
    sans_doublon = [n for n in tous_sauf_test if n != "pardoc_06_DOC2"]
    sans_doc1_doc2 = [n for n in tous_sauf_test if n not in ("pardoc_05_DOC1", "pardoc_06_DOC2")]
    r_rep = mesure([o for n in sans_doublon for o in pops_rep.get(n, [])], n_perm, graine,
                   controles=("table",), avec_detail=True)
    r_rep["textes"] = sans_doublon
    r_rep["formes_normalisees"] = len(lex2)
    r_rep["note"] = "clés de bord réparées et doublons fusionnés par moyenne ; pool ocr brut FR, contrôle table seul"
    return {
        "source": "work/ocr/cegep64/par-doc (dédup sha256), work/ocr/cegep64/propre/{train,val}, data/corpus_ocr_cegep/test",
        "protocole": "règles exactes de tools/dhatu_v14_fr.py : tokeniser, est_contenu, lexique V14, FRANCAIS ; plafond 40 000 caractères ; signer_fr + codec RSN",
        "textes": resultats,
        "pool_ocr_brut_francais": pool(sans_doublon),
        "pool_ocr_brut_tous_sauf_test": pool(tous_sauf_test),
        "pool_ocr_brut_sans_doc1_doc2": pool(sans_doc1_doc2),
        "pool_ocr_brut_francais_cles_normalisees": r_rep,
        "test_cegep_non_francais": resultats.get("cegep_test", {}).get("mesure"),
        "duree_s": round(time.time() - t0, 2),
    }


# --------------------------------------------------------------------------- anglais (référence)


def reference_anglaise() -> dict:
    if not ANGLAIS_JSON.exists() or not ANGLAIS_POOL.exists():
        return {"disponible": False, "blocage": "reports/pont-dhatu-v14-ocr.json ou pool absent"}
    d = json.loads(ANGLAIS_JSON.read_text(encoding="utf-8"))
    p = json.loads(ANGLAIS_POOL.read_text(encoding="utf-8"))
    docs = {}
    for k, v in d.get("resultats", {}).items():
        f = RACINE / "work/ocr-eng" / f"{k}.txt"
        docs[k] = {
            "observables": v.get("observables"), "taux": v.get("taux"),
            "nul_table": v.get("nul_table"), "p_table": v.get("p_table"),
            "nul_melange": v.get("nul_melange"), "p_melange": v.get("p_melange"),
            "cosinus": v.get("cosinus"), "p_cosinus": v.get("p_cosinus"),
            "caracteres": v.get("caracteres"),
            "texte_work_ocr_eng_present": f.exists(),
            "sha256_texte_work_ocr_eng": sha256_fichier(f),
            "n_perm": v.get("n_perm"), "graine": v.get("graine"),
        }
    return {
        "disponible": True,
        "note": "artefact existant repris tel quel (8 textes OCR anglais, décomposeur Panini) ; non recalculé ici",
        "graphe": d.get("graphe"), "table": d.get("table"),
        "sha256_json": sha256_fichier(ANGLAIS_JSON),
        "sha256_pool": sha256_fichier(ANGLAIS_POOL),
        "documents": docs,
        "pool": p.get("resultats", {}).get("_pool"),
    }


# --------------------------------------------------------------------------- principal


def principal() -> int:
    a = argparse.ArgumentParser(description="Le pont dhātu × V14 sur les textes OCR français.")
    a.add_argument("--json", default=None, metavar="CHEMIN", help="écrit le JSON complet")
    a.add_argument("--n-perm", type=int, default=N_PERM)
    a.add_argument("--graine", type=int, default=GRAINE)
    a.add_argument("--essai", action="store_true", help="n'écrit pas de JSON, résumé court")
    a.add_argument("--sans-par-doc", action="store_true",
                   help="saute les 76 mesures par document (plus rapide)")
    args = a.parse_args()

    t0 = time.time()
    if not LEX_META.exists():
        print(f"artefact absent : {LEX_META}", file=sys.stderr)
        return 2
    lex = charger(LEX_META)
    lex_y = charger(LEX_META, avec_ybar=True)
    meta = json.loads(LEX_META.read_text(encoding="utf-8"))
    table_gelee = json.loads(TABLE_GELÉE.read_text(encoding="utf-8")) if TABLE_GELÉE.exists() else None
    if table_gelee != MAPPING:
        print("ATTENTION : la table gelée diffère de MAPPING", file=sys.stderr)
    print(f"[lexique] {len(lex)} mots · {meta.get('sha256', '')[:16]}…", flush=True)
    print("[campagne] 186 docs fra / 76 contenus uniques…", flush=True)
    campagne = mesurer_campagne(lex, args.n_perm, args.graine, avec_par_doc=not args.sans_par_doc)
    print(f"[campagne] pool 186 : {campagne['pool_186']['observables']} obs · "
          f"taux {campagne['pool_186']['taux']} · p table "
          f"{campagne['pool_186']['controles'].get('table_permutee', {}).get('p')} · {campagne['duree_s']} s",
          flush=True)
    print(f"[campagne] pool 76 uniques : {campagne['pool_76_uniques']['observables']} obs · "
          f"taux {campagne['pool_76_uniques']['taux']} · p table "
          f"{campagne['pool_76_uniques']['controles'].get('table_permutee', {}).get('p')}", flush=True)
    print("[ocr brut] par-doc + CEGEP (protocole exact)…", flush=True)
    brut = mesurer_ocr_brut(lex, lex_y, args.n_perm, args.graine)
    print(f"[ocr brut] pool FR : {brut['pool_ocr_brut_francais']['observables']} obs · "
          f"taux {brut['pool_ocr_brut_francais']['taux']} · p table "
          f"{brut['pool_ocr_brut_francais']['controles'].get('table_permutee', {}).get('p')} · "
          f"{brut['duree_s']} s", flush=True)
    anglais = reference_anglaise()

    sortie = {
        "outil": "tools/mesurer_pont_ocr_fr.py",
        "date": JOUR,
        "objet": "le pont dhātu × V14 sur les textes OCR français (N6.7)",
        "graine": args.graine,
        "n_perm": args.n_perm,
        "formule_p": "p = (1 + #{nul >= observé}) / (1 + tirages)",
        "population": "mots de contenu : jetons de longueur >= 2 hors stopwords du pont FR",
        "tokenisation": {
            "regex": r"[^\W\d_]+", "unicode": "NFC", "minuscule": True,
            "ponctuation": "retirée (l'élision coupe : l'homme -> l + homme)",
            "note_campagne": "termes-ocr.jsonl est un index top-600 par document, tokens de longueur >= 3 "
                             "hors STOP_FR|STOP_EN avant tokenisation FR ; les observables campagne sont "
                             "un plancher",
        },
        "table": {
            "MAPPING": {a: MAPPING[a] for a in ATOMES},
            "tailles_groupes": {d: sum(1 for a in ATOMES if MAPPING[a] == d) for d in DHATUS},
            "table_gelee": "reports/table-pont-dhatu-v14.json",
            "sha256_table_gelee": sha256_fichier(TABLE_GELÉE),
            "egale_a_MAPPING": table_gelee == MAPPING,
        },
        "entrees": {
            "artefact": {
                "meta": "reports/lexique-v14-30k.meta.json",
                "sha256_meta": sha256_fichier(LEX_META),
                "npz": "reports/lexique-v14-30k.npz",
                "sha256_npz": sha256_fichier(RACINE / "reports" / meta.get("npz", "")),
                "mots": len(lex), "format": meta.get("format"), "version": meta.get("version"),
                "provenance": meta.get("provenance"),
            },
            "outils": {
                "tools/dhatu_v14.py": sha256_fichier(RACINE / "tools/dhatu_v14.py"),
                "tools/dhatu_v14_fr.py": sha256_fichier(RACINE / "tools/dhatu_v14_fr.py"),
                "tools/lexique_v14.py": sha256_fichier(RACINE / "tools/lexique_v14.py"),
                "tools/drave_quotidien.py": sha256_fichier(RACINE / "tools/drave_quotidien.py"),
                "tools/ocr_termes.py": sha256_fichier(RACINE / "tools/ocr_termes.py"),
            },
            "listes_fr": {
                "tailles": {d: len(FRANCAIS[d]) for d in DHATUS},
                "union": len(set().union(*FRANCAIS.values())),
                "dans_artefact": len(set().union(*FRANCAIS.values()) & set(lex)),
                "stopwords": len(STOPWORDS),
            },
        },
        "campagne_ocr_fr": campagne,
        "textes_ocr_bruts": brut,
        "anglais_reference": anglais,
        "limites": [
            "les textes bruts des 186 documents OCR français de la campagne ne sont pas stockés : "
            "seuls rsn-ocr/ (atomes, degrés) et termes-ocr.jsonl (top-600 termes + extrait 400 car.) le sont",
            "termes-ocr.jsonl a été produit par une ré-OCR à 150 dpi des 40 000 premiers caractères ; "
            "tokenisation amont (>= 3 car., STOP_FR|STOP_EN) et troncature top-600 : observables plancher",
            "le libellé de langue fra vient de ocr_scans.py (mots-outils sur 4 000 car.), non vérifié mot à mot ; "
            "5 copies d'un contenu à extrait plutôt anglais sont signalées",
            "l'artefact V14 français est une projection apprise (corr. 0,340) ; les listes FR sont petites "
            "(128 mots, 35 absents de l'artefact) et de la main de la table",
            "mesures par document et p-values non corrigées pour tests multiples ; les copies de documents "
            "gonflent les effectifs (contrôle par 76 contenus uniques fourni)",
            "le p de permutation est conditionnel à la table déclarée (teste si cette table bat les tables au hasard)",
            "la sensibilité clés réparées (ponctuation de bord retirée) est fournie dans le JSON ; elle baisse le taux comme dans le pont FR natif",
        ],
        "blocages": [
            "aucun blocage total : la mesure est possible sur les termes OCR de la campagne (186 fra, "
            "76 uniques) et sur les textes OCR bruts CEGEP/par-doc",
            "pour un protocole strictement identique sur les 186 docs de la campagne : ré-OCR des PDF "
            "sources (chemins dans termes-ocr.jsonl) ou restauration du texte brut par ocr_scans.py "
            "(actuellement non écrit dans rsn-ocr/)",
            "comparaison anglaise non recalculée : charger_decomposeur() (graphe Panini 33 Mo) non appelé ; "
            "artefact reports/pont-dhatu-v14-ocr.json repris",
        ],
        "duree_s": round(time.time() - t0, 2),
    }
    if args.json and not args.essai:
        chemin = pathlib.Path(args.json)
        if not chemin.is_absolute():
            chemin = RACINE / chemin
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(json.dumps(sortie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"[json] {chemin} ({chemin.stat().st_size} o)", flush=True)
    elif args.essai or not args.json:
        print(json.dumps({
            "pool_186": {k: campagne["pool_186"][k] for k in
                         ("observables", "succes", "taux", "couverture_index", "couverture_termes", "documents")},
            "pool_76": {k: campagne["pool_76_uniques"][k] for k in
                        ("observables", "succes", "taux", "couverture_index", "couverture_termes", "documents")},
            "brut_pool": {k: brut["pool_ocr_brut_francais"][k] for k in
                          ("observables", "succes", "taux", "couverture", "textes")},
        }, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(principal())
