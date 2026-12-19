#!/usr/bin/env python3
"""r31_jeux_bornes.py — R3.1 étape 1b : variante bornée des jeux de restitution SFT.

Mêmes documents et splits que `tools/r31_jeux.py` (régénérés à l'identique par import de
`r31.generer` avec la même graine), mêmes 4 instructions et mêmes sorties, mais l'entrée
n'est plus le document entier : c'est un contexte borné de type gist + région :
  - gist extractif de la section du fait (phrase du fait ± 1 phrase) ;
  - région compagnonne : dernière section du document (ou section 1 si le fait est dans la
    dernière), tronquée à la frontière de phrase pour tenir dans le budget de jetons ;
  - question d'origine (même texte que R31).
Les contrôles négatifs closed-book et wrong-gist sont conservés (le wrong-gist utilise
l'entrée bornée d'un autre document du même split).

Les critères de contrôle sont PRÉ-ENREGISTRÉS dans `CRITERES_PRE_ENREGISTRES` (ci-dessous),
gelés avant l'exécution, et le JSON écrit contient leur empreinte SHA-256 et le verdict.

Réutilise par import `tools/r31_jeux.py` (lui-même réutilise `tools/r21_gist.py`) sans les
modifier. Sorties : work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl +
reports/r31-jeux-bornes.json strict (sans NaN).

Usage :
  python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12-18
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import pathlib
import re
import statistics
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
OUTILS = RACINE / "tools"
if str(OUTILS) not in sys.path:
    sys.path.insert(0, str(OUTILS))

import r31_jeux as r31  # noqa: E402  (réutilisation par import, sans modification)

SORTIE_DEFAUT = RACINE / "work" / "r31-jeux-bornes"
JSON_DEFAUT = RACINE / "reports" / "r31-jeux-bornes.json"
BUDGET_JETONS_DEFAUT = 900
ESTIMATEUR_JETONS = (
    "proxy déterministe sans dépendance : mots et ponctuation (regex \\w+|[^\\w\\s]), "
    "mot alphanumérique découpé en blocs de 4 caractères ; le document entier R31 donne "
    "~4 534 jetons estimés (l'ordre de grandeur Qwen de R31, ~5 500, est ~1,2x ce proxy)"
)

# --- CRITÈRES PRÉ-ENREGISTRÉS (gelés avant l'exécution) --------------------------------
# Toute exécution de production (36 documents, val=6, test=6, budget 900) est jugée contre
# ce dictionnaire exact ; pour les tests sur corpus factice, `criteres_derives` applique
# les mêmes règles avec des effectifs proportionnels au nombre de documents demandé.
CRITERES_PRE_ENREGISTRES = {
    "version": 1,
    "definis_avant_execution": True,
    "budget_jetons_max": 900,
    "moyenne_jetons_exemples_max": 650,
    "reduction_moyenne_vs_document_min": 0.80,
    "documents": 36,
    "val": 6,
    "test": 6,
    "exemples_total": 144,
    "exemples_par_tache": 36,
    "controles_negatifs": {"closed_book": 36, "wrong_gist": 36},
    "refuser": {"n": 36, "sortie_inconnu": 36, "nom_absent_dans_entree": 0},
    "citation": {"presente_pour_tous": 144, "coherente_section_fait": 108},
    "gist_dans_entree": {"exemples": 144},
    "entree_plus_courte_que_document": 144,
    "memes_documents_et_splits_que_r31": True,
    "memes_champs_hors_entree_que_r31": 144,
    "instructions_identiques_a_r31": 144,
}


def criteres_derives(documents: int, val: int, test: int, budget: int = BUDGET_JETONS_DEFAUT) -> dict:
    """Mêmes critères que les pré-enregistrés, effectifs proportionnels (tests)."""
    n = documents
    return {
        "version": 1,
        "definis_avant_execution": True,
        "budget_jetons_max": budget,
        "moyenne_jetons_exemples_max": 650,
        "reduction_moyenne_vs_document_min": 0.80,
        "documents": n,
        "val": val,
        "test": test,
        "exemples_total": 4 * n,
        "exemples_par_tache": n,
        "controles_negatifs": {"closed_book": n, "wrong_gist": n},
        "refuser": {"n": n, "sortie_inconnu": n, "nom_absent_dans_entree": 0},
        "citation": {"presente_pour_tous": 4 * n, "coherente_section_fait": 3 * n},
        "gist_dans_entree": {"exemples": 4 * n},
        "entree_plus_courte_que_document": 4 * n,
        "memes_documents_et_splits_que_r31": True,
        "memes_champs_hors_entree_que_r31": 4 * n,
        "instructions_identiques_a_r31": 4 * n,
    }


def hache(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def hache_criteres(criteres: dict) -> str:
    return hache(json.dumps(criteres, sort_keys=True, ensure_ascii=False, separators=(",", ":")))


def compter_jetons(texte: str) -> int:
    """Estimateur déterministe de jetons (proxy BPE français, sans dépendance externe)."""
    morceaux = re.findall(r"\w+|[^\w\s]", texte)
    return sum(
        max(1, (len(m) + 3) // 4) if m[0].isalnum() else 1
        for m in morceaux
    )


def phrases(texte: str) -> list[str]:
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+", texte) if p.strip()]


def gist_borne(doc: dict) -> str:
    """Gist extractif R31, avec garantie que la phrase du fait y figure en entier."""
    g = r31.gist_extractif(doc)
    if doc["phrase_fait"] not in g:
        g = doc["phrase_fait"]
    return g


def contexte_borne(doc: dict, question: str, budget: int = BUDGET_JETONS_DEFAUT,
                   gist: str | None = None) -> str:
    """Contexte borné : gist de la section du fait + région compagnonne tronquée aux phrases."""
    gist = gist_borne(doc) if gist is None else gist
    s = doc["section_fait"]
    n = len(doc["sections"])
    cs = 1 if s == n else n
    prefixe = f"Gist :\n\nSection {s}. {gist}\n\nSection {cs}. "
    suffixe = f"\n\nQuestion : {question}"

    def entree(region: str) -> str:
        return (prefixe + region).rstrip() + suffixe

    if compter_jetons(entree("")) > budget:
        raise ValueError(
            f"budget {budget} trop petit pour le gist + la question du document {doc['id']}"
        )
    choisie = ""
    for ph in phrases(doc["sections"][cs - 1]):
        candidate = ph if not choisie else choisie + " " + ph
        if compter_jetons(entree(candidate)) <= budget:
            choisie = candidate
        else:
            break
    if not choisie:
        ph = (phrases(doc["sections"][cs - 1]) or [""])[0]
        lo, hi = 0, len(ph)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if compter_jetons(entree(ph[:mid].rstrip())) <= budget:
                lo = mid
            else:
                hi = mid - 1
        choisie = ph[:lo].rstrip()
    return entree(choisie)


def question_de_entree(entree: str) -> str:
    marqueur = "\n\nQuestion : "
    if marqueur not in entree:
        raise ValueError("entrée R31 sans marqueur 'Question :'")
    return entree.split(marqueur, 1)[1]


def _arrondi(x: float, n: int = 1) -> float:
    return round(float(x), n)


def _stats_jetons(valeurs: list[int], par_cle: dict[str, list[int]] | None = None) -> dict:
    d = {
        "n": len(valeurs), "min": min(valeurs), "max": max(valeurs),
        "moyen": _arrondi(statistics.mean(valeurs)),
        "median": _arrondi(statistics.median(valeurs)),
    }
    if par_cle is not None:
        d["par_cle"] = {
            k: {"n": len(v), "min": min(v), "max": max(v),
                "moyen": _arrondi(statistics.mean(v))}
            for k, v in sorted(par_cle.items())
        }
    return d


def mesurer_bornes(base: dict, docs: list[dict], exemples: list[dict],
                   negatifs: list[dict], budget: int,
                   criteres: dict) -> dict:
    stats = r31.mesurer(docs, exemples, negatifs)
    doc_par_id = {d["id"]: d for d in docs}
    orig_ex = {e["id"]: e for e in base["exemples"]}

    j_ex = [compter_jetons(e["entree"]) for e in exemples]
    par_tache: dict[str, list[int]] = {}
    par_split: dict[str, list[int]] = {}
    for e, j in zip(exemples, j_ex):
        par_tache.setdefault(e["tache"], []).append(j)
        par_split.setdefault(e["split"], []).append(j)
    j_neg = [compter_jetons(n["entree"]) for n in negatifs]
    par_type: dict[str, list[int]] = {}
    for n, j in zip(negatifs, j_neg):
        par_type.setdefault(n["controle_negatif"], []).append(j)
    j_doc = [compter_jetons(e["entree"]) for e in base["exemples"]]
    moyen_doc = statistics.mean(j_doc)
    reduction = 1.0 - statistics.mean(j_ex) / moyen_doc

    # partage des entrées bornées (empreintes) et codes test dans train
    entrees_split = {
        s: {hache(e["entree"]) for e in exemples if e["split"] == s}
        for s in r31.SPLITS
    }
    paires = (("train", "val"), ("train", "test"), ("val", "test"))
    partage_entrees = sum(len(entrees_split[a] & entrees_split[b]) for a, b in paires)
    codes_split = {
        s: set().union(*(
            set(re.findall(r"\b[A-Z]{2}-\d{3}\b", e["entree"]))
            for e in exemples if e["split"] == s
        ))
        for s in r31.SPLITS
    }
    codes_test_train = len(codes_split["test"] & codes_split["train"])

    gist_present = 0
    phrase_fait_presente = 0
    citation_presente = 0
    citation_coherente = 0
    plus_courte = 0
    memes_champs = 0
    instructions_id = 0
    sorties_id = 0
    for e in exemples:
        d = doc_par_id[e["doc_id"]]
        g = gist_borne(d)
        if g in e["entree"] and d["fait"] in e["entree"]:
            gist_present += 1
        if d["phrase_fait"] in e["entree"]:
            phrase_fait_presente += 1
        if e["citation"]:
            citation_presente += 1
        if e["tache"] != "refuser":
            if e["citation"] == f"(section {d['section_fait']})" and (
                f"Section {d['section_fait']}." in e["entree"]
            ):
                citation_coherente += 1
        o = orig_ex.get(e["id"])
        if o is not None:
            if compter_jetons(e["entree"]) < compter_jetons(o["entree"]):
                plus_courte += 1
            champs_ok = all(
                e.get(k) == o.get(k)
                for k in set(e) | set(o) if k != "entree"
            )
            if champs_ok:
                memes_champs += 1
            if e["instruction"] == o["instruction"]:
                instructions_id += 1
            if e["sortie"] == o["sortie"]:
                sorties_id += 1

    ref = [e for e in exemples if e["tache"] == "refuser"]
    # Le nom absent est dans la QUESTION du refus par construction : on vérifie son
    # absence du CONTEXTE (partie documentaire de l'entrée, avant la question).
    nom_absent_entree = sum(
        1 for e in ref
        if doc_par_id[e["doc_id"]]["nom_absent"].lower()
        in e["entree"].split("\n\nQuestion : ", 1)[0].lower()
    )
    docs_cles = sorted((d["id"], d["source_hash"], d["split"]) for d in docs)
    base_cles = sorted(
        (d["id"], d["source_hash"], d["split"]) for d in base["documents"]
    )
    memes_docs = docs_cles == base_cles

    stats["bornes"] = {
        "estimateur_jetons": ESTIMATEUR_JETONS,
        "budget_jetons_max": budget,
        "jetons": {
            "exemples": _stats_jetons(
                j_ex, {"tache:" + k: v for k, v in par_tache.items()}
                | {"split:" + k: v for k, v in par_split.items()}
            ),
            "controles_negatifs": _stats_jetons(j_neg, par_type),
            "document_entier_r31": _stats_jetons(j_doc),
            "reduction_moyenne_vs_document": _arrondi(reduction, 4),
        },
        "partage_entrees_bornes": partage_entrees,
        "codes_test_dans_train_entrees": codes_test_train,
        "gist_present": gist_present,
        "phrase_fait_presente": phrase_fait_presente,
        "citation_presente": citation_presente,
        "citation_coherente_section_fait": citation_coherente,
        "refuser_nom_absent_dans_entree": nom_absent_entree,
        "entree_plus_courte_que_document": plus_courte,
        "memes_documents_et_splits_que_r31": memes_docs,
        "memes_champs_hors_entree": memes_champs,
        "instructions_identiques": instructions_id,
        "sorties_identiques": sorties_id,
        "controles_negatifs_jetons_max": max(j_neg) if j_neg else 0,
    }

    checks = {
        "documents_total": stats["documents"]["total"] == criteres["documents"],
        "splits_val_test": (
            stats["documents"]["par_split"]["val"] == criteres["val"]
            and stats["documents"]["par_split"]["test"] == criteres["test"]
        ),
        "exemples_total": stats["exemples"]["total"] == criteres["exemples_total"],
        "exemples_par_tache": all(
            stats["exemples"]["par_tache"][t] == criteres["exemples_par_tache"]
            for t in r31.TACHES
        ),
        "budget_jetons_max": (
            stats["bornes"]["jetons"]["exemples"]["max"] <= criteres["budget_jetons_max"]
            and stats["bornes"]["controles_negatifs_jetons_max"]
            <= criteres["budget_jetons_max"]
        ),
        "moyenne_jetons_exemples_max": (
            stats["bornes"]["jetons"]["exemples"]["moyen"]
            <= criteres["moyenne_jetons_exemples_max"]
        ),
        "reduction_moyenne_vs_document_min": (
            stats["bornes"]["jetons"]["reduction_moyenne_vs_document"]
            >= criteres["reduction_moyenne_vs_document_min"]
        ),
        "partage_documents_nul": stats["fuite"]["documents_partages"] == 0,
        "partage_source_hash_nul": stats["fuite"]["source_hash_partages"] == 0,
        "partage_paragraphes_nul": stats["fuite"]["paragraphes_sources_partages"] == 0,
        "partage_gists_nul": stats["fuite"]["gists_partages"] == 0,
        "partage_entrees_bornes_nul": partage_entrees == 0,
        "fuite_codes_test_train_nulle": (
            stats["fuite"]["codes_test_dans_train"] == 0
            and stats["fuite"]["codes_fait_test_dans_train"] == 0
            and stats["fuite"]["codes_fait_test_dans_train_fichier"] == 0
            and codes_test_train == 0
        ),
        "doublons_nuls": all(v == 0 for v in stats["doublons"].values()),
        "closed_book": (
            stats["controle_negatif"]["closed_book"]["n"]
            == criteres["controles_negatifs"]["closed_book"]
            and stats["controle_negatif"]["closed_book"]["sortie_inconnu"]
            == criteres["controles_negatifs"]["closed_book"]
            and stats["controle_negatif"]["closed_book"]["code_cible_dans_entree"] == 0
            and stats["controle_negatif"]["closed_book"]["codes_entree"] == 0
        ),
        "wrong_gist": (
            stats["controle_negatif"]["wrong_gist"]["n"]
            == criteres["controles_negatifs"]["wrong_gist"]
            and stats["controle_negatif"]["wrong_gist"]["sortie_inconnu"]
            == criteres["controles_negatifs"]["wrong_gist"]
            and stats["controle_negatif"]["wrong_gist"]["code_cible_dans_entree"] == 0
            and stats["controle_negatif"]["wrong_gist"]["entree_contient_un_autre_code"]
            == criteres["controles_negatifs"]["wrong_gist"]
        ),
        "refuser": (
            stats["refuser"]["n"] == criteres["refuser"]["n"]
            and stats["refuser"]["sortie_inconnu"] == criteres["refuser"]["sortie_inconnu"]
            and nom_absent_entree == criteres["refuser"]["nom_absent_dans_entree"]
            and stats["refuser"]["nom_absent_dans_document"] == 0
        ),
        "citation": (
            citation_presente == criteres["citation"]["presente_pour_tous"]
            and citation_coherente == criteres["citation"]["coherente_section_fait"]
        ),
        "gist_dans_entree": (
            gist_present == criteres["gist_dans_entree"]["exemples"]
            and phrase_fait_presente == criteres["gist_dans_entree"]["exemples"]
        ),
        "entree_plus_courte_que_document": (
            plus_courte == criteres["entree_plus_courte_que_document"]
        ),
        "memes_documents_et_splits_que_r31": (
            memes_docs is criteres["memes_documents_et_splits_que_r31"]
        ),
        "memes_champs_hors_entree_que_r31": (
            memes_champs == criteres["memes_champs_hors_entree_que_r31"]
        ),
        "instructions_identiques_a_r31": (
            instructions_id == criteres["instructions_identiques_a_r31"]
        ),
        "cles_et_controles_r31_conformes": (
            stats["cles"]["conformes"] and all(stats["controles_ok"].values())
        ),
    }
    stats["criteres"] = {
        "pre_enregistres": criteres,
        "sha256": hache_criteres(criteres),
        "pre_enregistres_utilises": criteres == CRITERES_PRE_ENREGISTRES,
        "ok": checks,
        "nb_ok": sum(1 for v in checks.values() if v),
        "nb_criteres": len(checks),
        "tous_ok": all(checks.values()),
    }
    return stats


def generer_bornes(corpus: str | pathlib.Path = r31.CORPUS_DEFAUT, documents: int = 36,
                   val: int = 6, test: int = 6, sec_min: int = 8, sec_max: int = 12,
                   pps: int = 3, graine: int = 20261218, budget_jetons: int = BUDGET_JETONS_DEFAUT,
                   criteres: dict | None = None) -> dict:
    """Régénère les documents R31 à l'identique et construit les entrées bornées."""
    base = r31.generer(
        corpus=corpus, documents=documents, val=val, test=test,
        sec_min=sec_min, sec_max=sec_max, pps=pps, graine=graine,
    )
    docs = base["documents"]
    doc_par_id = {d["id"]: d for d in docs}
    if criteres is None:
        prod = (documents, val, test, sec_min, sec_max, pps, graine,
                budget_jetons) == (36, 6, 6, 8, 12, 3, 20261218, BUDGET_JETONS_DEFAUT)
        criteres = (CRITERES_PRE_ENREGISTRES if prod
                    else criteres_derives(documents, val, test, budget_jetons))

    exemples = []
    for e in base["exemples"]:
        d = doc_par_id[e["doc_id"]]
        question = question_de_entree(e["entree"])
        g = gist_borne(d)
        nb = dict(e)
        nb["gist"] = g
        nb["entree"] = contexte_borne(d, question, budget_jetons, gist=g)
        exemples.append({k: nb[k] for k in r31.CHAMPS_EXEMPLE})

    negatifs = []
    for n in base["negatifs"]:
        nb = dict(n)
        if n["controle_negatif"] == "wrong_gist":
            autre = doc_par_id[n["gist_doc_id"]]
            g = gist_borne(autre)
            nb["gist"] = g
            nb["entree"] = contexte_borne(autre, n["question"], budget_jetons, gist=g)
        negatifs.append(nb)

    stats = mesurer_bornes(base, docs, exemples, negatifs, budget_jetons, criteres)
    meta = dict(base["meta"])
    meta.update({
        "source_outil": "tools/r31_jeux.py",
        "variante": "bornee",
        "budget_jetons_max": budget_jetons,
        "estimateur_jetons": ESTIMATEUR_JETONS,
        "criteres_pre_enregistres_sha256": hache_criteres(CRITERES_PRE_ENREGISTRES),
    })
    return {
        "documents": docs, "exemples": exemples, "negatifs": negatifs,
        "stats": stats, "meta": meta,
    }


def _jsonl(lignes: list[dict]) -> str:
    return "".join(
        json.dumps(l, ensure_ascii=False, allow_nan=False) + "\n" for l in lignes
    )


def ecrire_sorties(resultat: dict, dossier: str | pathlib.Path = SORTIE_DEFAUT,
                   chemin_json: str | pathlib.Path = JSON_DEFAUT,
                   date: str | None = None) -> dict:
    dossier = pathlib.Path(dossier)
    chemin_json = pathlib.Path(chemin_json)
    dossier.mkdir(parents=True, exist_ok=True)
    chemin_json.parent.mkdir(parents=True, exist_ok=True)
    exemples = resultat["exemples"]
    fichiers = {}
    for split in r31.SPLITS:
        lignes = [e for e in exemples if e["split"] == split]
        texte = _jsonl(lignes)
        chemin = dossier / f"{split}.jsonl"
        chemin.write_text(texte, encoding="utf-8")
        fichiers[chemin.name] = {"lignes": len(lignes), "sha256": hache(texte)}
    texte_neg = _jsonl(resultat["negatifs"])
    chemin_neg = dossier / "controles_negatifs.jsonl"
    chemin_neg.write_text(texte_neg, encoding="utf-8")
    fichiers[chemin_neg.name] = {
        "lignes": len(resultat["negatifs"]), "sha256": hache(texte_neg)
    }
    res = {
        "schema": "drave.r31-jeux-bornes",
        "version": 1,
        "date": date or _dt.date.today().isoformat(),
        "meta": resultat.get("meta", {}),
        "stats": resultat["stats"],
        "fichiers": fichiers,
        "sortie": str(dossier),
    }
    texte_json = json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    json.loads(texte_json)
    chemin_json.write_text(texte_json, encoding="utf-8")
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="R31 — jeux de restitution SFT bornés")
    ap.add_argument("--corpus", default=str(r31.CORPUS_DEFAUT))
    ap.add_argument("--documents", type=int, default=36)
    ap.add_argument("--val", type=int, default=6)
    ap.add_argument("--test", type=int, default=6)
    ap.add_argument("--sections-min", type=int, default=8)
    ap.add_argument("--sections-max", type=int, default=12)
    ap.add_argument("--paras-section", type=int, default=3)
    ap.add_argument("--graine", type=int, default=20261218)
    ap.add_argument("--jetons-max", type=int, default=BUDGET_JETONS_DEFAUT)
    ap.add_argument("--sortie", default=str(SORTIE_DEFAUT))
    ap.add_argument("--json", default=str(JSON_DEFAUT))
    ap.add_argument("--date", default=None)
    a = ap.parse_args(argv)
    resultat = generer_bornes(
        corpus=a.corpus, documents=a.documents, val=a.val, test=a.test,
        sec_min=a.sections_min, sec_max=a.sections_max, pps=a.paras_section,
        graine=a.graine, budget_jetons=a.jetons_max,
    )
    res = ecrire_sorties(resultat, dossier=a.sortie, chemin_json=a.json, date=a.date)
    st = res["stats"]
    bor = st["bornes"]
    cri = st["criteres"]
    print(
        f"R31 bornés : {st['documents']['total']} documents "
        f"{st['documents']['par_split']} ; {st['exemples']['total']} exemples "
        f"{st['exemples']['par_split']} ; {len(resultat['negatifs'])} contrôles négatifs"
    )
    print(
        f"jetons exemples max={bor['jetons']['exemples']['max']} "
        f"moyen={bor['jetons']['exemples']['moyen']} "
        f"réduction={bor['jetons']['reduction_moyenne_vs_document']} "
        f"(document R31 moyen={bor['jetons']['document_entier_r31']['moyen']})"
    )
    print(f"doublons={st['doublons']} fuite={st['fuite']}")
    print(f"critères pré-enregistrés : {cri['nb_ok']}/{cri['nb_criteres']} "
          f"tous_ok={cri['tous_ok']} sha256={cri['sha256'][:16]}")
    if not cri["tous_ok"]:
        rates = [k for k, v in cri["ok"].items() if not v]
        print(f"ÉCHEC des critères : {rates}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
