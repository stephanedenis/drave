#!/usr/bin/env python3
"""r31_jeux_courts.py — R3.1 variante courte : gist seul + question, prompt ≤ 1 024 octets.

Réutilise par import `r31_jeux.py` (constantes, mesurer), `r31_jeux_bornes.py` (phrases,
estimateur de jetons) et `r31_jeux_difficiles.py` (doc_num, distracteur, extraction de
maison) sans les modifier. Lit les 4 JSONL de `work/r31-jeux-difficiles/` (lecture seule)
et écrit `work/r31-jeux-courts/{train,val,test,controles_negatifs}.jsonl` : mêmes 36
documents/splits, mêmes 4 instructions, mêmes réponses/citations/sections, contrôles
closed_book/wrong_gist conservés, mais `entree` = gist seul (phrase du fait ± 1 phrase,
sans région compagnonne) + question d'origine. Troncature à frontière de phrase des
phrases optionnelles si le prompt SFT `Q: <instruction>\\n<entree>\\nR:` dépasse 1 024 octets.
Mesure le baseline classique `tools/r31_baseline.py` (subprocess paramétré, non modifié)
et écrit `reports/r31-jeux-courts.json` strict (sans NaN). Pré-enregistrement
`work/r31-jeux-courts/preregistrement.md` obligatoire avant toute génération.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import statistics
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
OUTILS = RACINE / "tools"
if str(OUTILS) not in sys.path:
    sys.path.insert(0, str(OUTILS))

import r31_jeux as r31  # noqa: E402
import r31_jeux_bornes as rb  # noqa: E402
import r31_jeux_difficiles as jd  # noqa: E402

SOURCE_DEFAUT = RACINE / "work" / "r31-jeux-difficiles"
SORTIE_DEFAUT = RACINE / "work" / "r31-jeux-courts"
JSON_DEFAUT = RACINE / "reports" / "r31-jeux-courts.json"
PREREG_DEFAUT = SORTIE_DEFAUT / "preregistrement.md"
DATE_DEFAUT = "2026-12-18"
BUDGET_OCTETS_DEFAUT = 1024
MARQUEUR_PREREG = "R31-COURTS-PREREG-V1"
NOMS = tuple(jd.NOMS)
MARQUEUR_QUESTION = "\n\nQuestion : "
RE_FAIT = re.compile(
    r"Le sceau de la maison [^\W\d_][\w'’\-]* porte le code [A-Z]{2}-\d{3}\."
)
RE_ANTECEDENT = re.compile(
    r"Dans ce passage, « elle » désigne la maison [^\W\d_][\w'’\-]*\."
)
RE_SECTION = re.compile(r"^(Section\s+\d+\.\s*)(.*)\Z", re.S)
RE_SECTION_NUM = re.compile(r"Section\s+(\d+)\.")
RE_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")

# --- CRITÈRES PRÉ-ENREGISTRÉS (gelés avant génération) -------------------------------
CRITERES_PRE_ENREGISTRES = {
    "version": 1,
    "definis_avant_execution": True,
    "marqueur_preregistrement": MARQUEUR_PREREG,
    "budget_octets_max": BUDGET_OCTETS_DEFAUT,
    "documents": 36,
    "val": 6,
    "test": 6,
    "exemples_total": 144,
    "exemples_par_split": {"train": 96, "val": 24, "test": 24},
    "exemples_par_tache": 36,
    "controles_negatifs": {"closed_book": 36, "wrong_gist": 36},
    "prompts_total": 216,
    "conservation_identique": 216,
    "gist_lignes": 180,
    "citation_coherente_section_fait": 108,
    "extraire_span_dans_entree": 36,
    "refuser": {
        "n": 36, "sortie_inconnu": 36, "citation_aucune": 36,
        "nom_absent_dans_contexte": 0,
    },
    "baseline_controles": {
        "n": 72, "inconnu": 72, "codes_emis": 0, "code_cible_emis": 0,
    },
    "baseline_test_attendu_exactitude": 6,
}


def hache(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def hache_fichier(chemin) -> str:
    return hashlib.sha256(pathlib.Path(chemin).read_bytes()).hexdigest()


def hache_criteres(criteres: dict) -> str:
    return hache(json.dumps(criteres, sort_keys=True, ensure_ascii=False,
                            separators=(",", ":")))


def _chemin_relatif(chemin) -> str:
    p = pathlib.Path(chemin)
    try:
        return str(p.resolve().relative_to(RACINE))
    except ValueError:
        return str(p)


def _arrondi(x: float) -> float:
    return round(float(x), 1)


def charger_jsonl_strict(chemin) -> list[dict]:
    lignes = []
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            if not ligne.strip():
                continue
            lignes.append(json.loads(
                ligne,
                parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)),
            ))
    return lignes


def ecrire_jsonl(chemin, lignes: list[dict]) -> None:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        for ligne in lignes:
            f.write(json.dumps(ligne, ensure_ascii=False, allow_nan=False) + "\n")


def ecrire_json_strict(chemin, data) -> None:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2) + "\n"
    json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    chemin.write_text(texte, encoding="utf-8")


def prompt_sft(instruction: str, entree: str) -> bytes:
    """Prompt exact du SFT natif R31 (octets UTF-8, sans cible)."""
    return (b"Q: " + instruction.encode("utf-8") + b"\n"
            + entree.encode("utf-8") + b"\nR:")


def octets_prompt(instruction: str, entree: str) -> int:
    return len(prompt_sft(instruction, entree))


def stats_octets(valeurs: list[int]) -> dict:
    if not valeurs:
        return {"n": 0, "min": 0, "max": 0, "moyen": 0.0, "median": 0.0}
    return {
        "n": len(valeurs),
        "min": min(valeurs),
        "max": max(valeurs),
        "moyen": _arrondi(statistics.mean(valeurs)),
        "median": _arrondi(statistics.median(valeurs)),
    }


def separer_entree(entree: str) -> tuple[str, str]:
    if MARQUEUR_QUESTION not in entree:
        raise ValueError("entrée sans marqueur '\\n\\nQuestion : '")
    ctx, question = entree.split(MARQUEUR_QUESTION, 1)
    return ctx, question


def premier_bloc_section(entree: str) -> tuple[str, str, str]:
    """Retourne (en-tête 'Section N. ', texte du gist, question) du premier bloc."""
    ctx, question = separer_entree(entree)
    if not ctx.startswith("Gist :\n\n"):
        raise ValueError("entrée sans préfixe 'Gist :\\n\\n'")
    apres = ctx[len("Gist :\n\n"):]
    premier = apres.split("\n\nSection ", 1)[0]
    m = RE_SECTION.match(premier)
    if not m:
        raise ValueError("premier bloc sans en-tête 'Section N.'")
    return m.group(1), m.group(2), question


def nb_sections(ctx: str) -> int:
    return len(re.findall(r"(?:^|\n\n)Section \d+\.", ctx))


def construire_ligne(row: dict, budget_octets: int = BUDGET_OCTETS_DEFAUT
                     ) -> tuple[dict, dict]:
    """Construit une ligne courte en conservant tous les champs hors entree/gist."""
    out = dict(row)
    info = {
        "tronque": False, "phrases_retirees": 0,
        "source_sections": 0, "sections_restantes": 0,
    }
    if row.get("controle_negatif") == "closed_book" or "Gist :" not in row["entree"]:
        out["entree"] = row["entree"]
        return out, info

    prefixe, gist_src, question = premier_bloc_section(row["entree"])
    if row.get("gist") != gist_src:
        raise ValueError(f"gist source != premier bloc pour {row['id']}")
    ctx_src = row["entree"].split(MARQUEUR_QUESTION, 1)[0]
    info["source_sections"] = nb_sections(ctx_src)

    ph = rb.phrases(gist_src)
    if " ".join(ph) != gist_src:
        raise ValueError(f"phrases source non recomposables pour {row['id']}")
    m_fait = RE_FAIT.search(gist_src)
    if not m_fait:
        raise ValueError(f"phrase du fait absente du gist pour {row['id']}")
    fait = m_fait.group(0)
    distracteur = jd.phrase_distractrice(jd.doc_num(row["doc_id"]))
    m_ante = RE_ANTECEDENT.search(gist_src)
    antecedent = m_ante.group(0) if m_ante else None
    obligatoires = [fait, distracteur] + ([antecedent] if antecedent else [])

    idx_oblig: list[int] = []
    for phrase in obligatoires:
        idx = next((i for i, p in enumerate(ph) if p == phrase), None)
        if idx is None:
            idx = next((i for i, p in enumerate(ph) if phrase in p), None)
        if idx is None:
            raise ValueError(f"phrase obligatoire absente pour {row['id']}: "
                             f"{phrase[:60]!r}")
        idx_oblig.append(idx)
    idx_fait = idx_oblig[0]
    garder = set(range(len(ph)))
    optionnels = [i for i in range(len(ph)) if i not in set(idx_oblig)]

    def entree_pour(indices: set[int]) -> tuple[str, str]:
        g = " ".join(ph[i] for i in sorted(indices))
        e = f"Gist :\n\n{prefixe}{g}{MARQUEUR_QUESTION}{question}"
        return g, e

    _, e_mand = entree_pour(set(idx_oblig))
    if octets_prompt(row["instruction"], e_mand) > budget_octets:
        raise ValueError(
            f"phrases obligatoires seules dépassent {budget_octets} octets "
            f"pour {row['id']} (convention à adapter, pas de dépassement silencieux)"
        )

    g_courant, e_courant = entree_pour(garder)
    retirees = 0
    while octets_prompt(row["instruction"], e_courant) > budget_octets:
        cand = max(optionnels, key=lambda i: (abs(i - idx_fait), i))
        optionnels.remove(cand)
        garder.remove(cand)
        retirees += 1
        g_courant, e_courant = entree_pour(garder)
    for phrase in obligatoires:
        if phrase not in g_courant:
            raise ValueError(f"phrase obligatoire perdue pour {row['id']}")
    out["entree"] = e_courant
    out["gist"] = g_courant
    info.update({
        "tronque": retirees > 0, "phrases_retirees": retirees,
        "sections_restantes": nb_sections(e_courant.split(MARQUEUR_QUESTION, 1)[0]),
    })
    return out, info


def verifier_docs_r31(source_rows: dict[str, list[dict]], docs: list[dict]) -> bool:
    src_docs: dict[str, tuple[str, str]] = {}
    for nom in NOMS:
        for row in source_rows[nom]:
            cle = row["doc_id"]
            val = (row["split"], row["source_hash"])
            if cle in src_docs and src_docs[cle] != val:
                return False
            src_docs[cle] = val
    docs_r31 = sorted((d["id"], d["split"], d["source_hash"]) for d in docs)
    src_cles = sorted((k, v[0], v[1]) for k, v in src_docs.items())
    return docs_r31 == src_cles


def mesurer_court(source_rows: dict[str, list[dict]],
                  dst_rows: dict[str, list[dict]],
                  infos: dict[str, list[dict]],
                  docs: list[dict], budget_octets: int) -> dict:
    exemples = [r for s in r31.SPLITS for r in dst_rows[s]]
    negatifs = list(dst_rows["controles_negatifs"])
    stats = r31.mesurer(docs, exemples, negatifs)

    lignes = [(nom, src, dst, info)
              for nom in NOMS
              for src, dst, info in zip(source_rows[nom], dst_rows[nom],
                                        infos[nom])]
    tous = [dst for _, _, dst, _ in lignes]

    # --- Conservation des champs et invariants du gist -------------------------------
    champs = (
        "id", "tache", "instruction", "question", "sortie", "citation",
        "source_hash", "split", "doc_id", "section_fait", "code_attendu",
        "controle_negatif", "code_cible", "gist_doc_id", "gist_source_hash",
    )
    champs_identiques = {
        c: sum(1 for _, s, d, _ in lignes if s.get(c) == d.get(c)) for c in champs
    }
    memes_champs = sum(
        1 for _, s, d, _ in lignes
        if set(s) == set(d)
        and all(s[k] == d[k] for k in s if k not in ("entree", "gist"))
    )
    gist_lignes = gist_egal = gist_dans_entree = 0
    fait_present = dist_present = 0
    ante_source = ante_conserve = 0
    region_source = sections_1 = 0
    for _, s, d, _ in lignes:
        if not d.get("gist"):
            continue
        gist_lignes += 1
        prefix, g_int, _ = premier_bloc_section(d["entree"])
        ctx = d["entree"].split(MARQUEUR_QUESTION, 1)[0]
        if g_int == d["gist"]:
            gist_egal += 1
        if d["gist"] in d["entree"]:
            gist_dans_entree += 1
        if nb_sections(ctx) == 1:
            sections_1 += 1
        ctx_s = s["entree"].split(MARQUEUR_QUESTION, 1)[0]
        if nb_sections(ctx_s) > 1:
            region_source += 1
        mf = RE_FAIT.search(s["gist"])
        if mf and mf.group(0) in ctx:
            fait_present += 1
        dist = jd.phrase_distractrice(jd.doc_num(s["doc_id"]))
        if dist in d["gist"]:
            dist_present += 1
        ma = RE_ANTECEDENT.search(s["gist"])
        if ma:
            ante_source += 1
            if ma.group(0) in ctx:
                ante_conserve += 1

    cite_n = cite_coh = extraire_n = extraire_span = 0
    for _, s, d, _ in lignes:
        if d.get("controle_negatif") is None and d["tache"] in (
                "repondre", "resumer", "extraire"):
            cite_n += 1
            prefix, _, _ = premier_bloc_section(d["entree"])
            m_num = RE_SECTION_NUM.match(prefix)
            num = int(m_num.group(1)) if m_num else None
            if d["citation"] == f"(section {d['section_fait']})" \
                    and num == d["section_fait"]:
                cite_coh += 1
        if d.get("controle_negatif") is None and d["tache"] == "extraire":
            extraire_n += 1
            ctx = d["entree"].split(MARQUEUR_QUESTION, 1)[0]
            if d["sortie"] in ctx:
                extraire_span += 1

    ref_rows = [(s, d) for _, s, d, _ in lignes
                if s["tache"] == "refuser" and s.get("controle_negatif") is None]
    nom_absent_contexte = 0
    for s, d in ref_rows:
        x = jd.extraire_maison_question(s["question"])
        ctx = (d["entree"].split(MARQUEUR_QUESTION, 1)[0]
               if MARQUEUR_QUESTION in d["entree"] else "")
        if x.casefold() in ctx.casefold():
            nom_absent_contexte += 1
    ref_stats = {
        "n": len(ref_rows),
        "sortie_inconnu": sum(1 for _, d in ref_rows if d["sortie"] == "inconnu"),
        "citation_aucune": sum(1 for _, d in ref_rows if d["citation"] == "aucune"),
        "nom_absent_dans_contexte": nom_absent_contexte,
    }

    cl = [d for d in negatifs if d["controle_negatif"] == "closed_book"]
    wg = [d for d in negatifs if d["controle_negatif"] == "wrong_gist"]
    ctrl_stats = {
        "closed_book": {
            "n": len(cl),
            "sortie_inconnu": sum(1 for r in cl if r["sortie"] == "inconnu"),
            "gist_absent": sum(1 for r in cl if "Gist :" not in r["entree"]),
            "codes_entree": sum(len(RE_CODE.findall(r["entree"])) for r in cl),
            "code_cible_absent": sum(
                1 for r in cl if str(r["code_cible"]) not in r["entree"]),
        },
        "wrong_gist": {
            "n": len(wg),
            "sortie_inconnu": sum(1 for r in wg if r["sortie"] == "inconnu"),
            "code_cible_absent": sum(
                1 for r in wg if str(r["code_cible"]) not in r["entree"]),
            "contient_un_autre_code": sum(
                1 for r in wg
                if any(c != r["code_cible"] for c in RE_CODE.findall(r["entree"]))),
        },
        "citation_aucune": sum(1 for r in negatifs if r["citation"] == "aucune"),
    }

    conservation = {
        "lignes_comparees": len(lignes),
        "champs_identiques": champs_identiques,
        "memes_champs_hors_entree_gist": memes_champs,
        "instructions_identiques": champs_identiques["instruction"],
        "sorties_identiques": champs_identiques["sortie"],
        "citations_identiques": champs_identiques["citation"],
        "questions_identiques": champs_identiques["question"],
        "sections_identiques": champs_identiques["section_fait"],
        "gist_lignes": gist_lignes,
        "gist_egal_premiere_section": gist_egal,
        "gist_dans_entree": gist_dans_entree,
        "phrase_fait_presente": fait_present,
        "distracteur_present": dist_present,
        "antecedent_source_n": ante_source,
        "antecedent_conserve": ante_conserve,
        "region_compagnonne_source_n": region_source,
        "sections_uniques_apres_court": sections_1,
        "citation_attendue": cite_n,
        "citation_coherente_section_fait": cite_coh,
        "extraire_n": extraire_n,
        "extraire_span_dans_entree": extraire_span,
        "refuser": ref_stats,
        "controles": ctrl_stats,
    }

    # --- Octets des prompts et entrées ------------------------------------------------
    mesures = []
    for nom, s, d, info in lignes:
        mesures.append({
            "fichier": nom, "id": d["id"], "split": d["split"],
            "tache": d["tache"], "controle_negatif": d.get("controle_negatif"),
            "prompt_source_octets": octets_prompt(s["instruction"], s["entree"]),
            "prompt_octets": octets_prompt(d["instruction"], d["entree"]),
            "entree_source_octets": len(s["entree"].encode("utf-8")),
            "entree_octets": len(d["entree"].encode("utf-8")),
            "tronque": info["tronque"],
            "phrases_retirees": info["phrases_retirees"],
        })
    p_vals = [m["prompt_octets"] for m in mesures]
    e_vals = [m["entree_octets"] for m in mesures]
    sp_vals = [m["prompt_source_octets"] for m in mesures]
    hors_p = [m["id"] for m in mesures if m["prompt_octets"] > budget_octets]
    hors_e = [m["id"] for m in mesures if m["entree_octets"] > budget_octets]
    tronques = [m for m in mesures if m["tronque"]]
    octets = {
        "budget_octets_max": budget_octets,
        "definition_prompt": "len(('Q: '+instruction+'\\n'+entree+'\\nR:').encode('utf-8'))",
        "prompts": {
            **stats_octets(p_vals),
            "dans_budget": len(p_vals) - len(hors_p),
            "hors_budget": len(hors_p),
            "hors_budget_ids": hors_p,
            "par_fichier": {
                n: stats_octets([m["prompt_octets"] for m in mesures
                                 if m["fichier"] == n]) for n in NOMS
            },
            "par_split": {
                s: stats_octets([m["prompt_octets"] for m in mesures
                                 if m["split"] == s]) for s in r31.SPLITS
            },
            "par_tache": {
                t: stats_octets([m["prompt_octets"] for m in mesures
                                 if m["controle_negatif"] is None
                                 and m["tache"] == t]) for t in r31.TACHES
            },
            "par_controle": {
                k: stats_octets([m["prompt_octets"] for m in mesures
                                 if m["controle_negatif"] == k])
                for k in ("closed_book", "wrong_gist")
            },
        },
        "entrees": {
            **stats_octets(e_vals),
            "dans_budget": len(e_vals) - len(hors_e),
            "hors_budget": len(hors_e),
            "hors_budget_ids": hors_e,
            "par_fichier": {
                n: stats_octets([m["entree_octets"] for m in mesures
                                 if m["fichier"] == n]) for n in NOMS
            },
        },
        "sources_prompts": stats_octets(sp_vals),
        "troncatures": {
            "n_lignes_tronquees": len(tronques),
            "ids": [m["id"] for m in tronques],
            "phrases_retirees_total": sum(m["phrases_retirees"] for m in mesures),
            "par_fichier": {
                n: sum(1 for m in tronques if m["fichier"] == n) for n in NOMS
            },
            "regle": (
                "retrait des phrases optionnelles une par une, à frontière de phrase, "
                "de la plus éloignée de la phrase du fait (égalité : indice le plus "
                "grand) ; phrases obligatoires (fait, distracteur, antécédent) conservées"
            ),
        },
    }

    # --- Fuites / doublons complémentaires -------------------------------------------
    paires = (("train", "val"), ("train", "test"), ("val", "test"))
    entrees_split = {
        s: {hache(e["entree"]) for e in dst_rows[s]} for s in r31.SPLITS
    }
    gists_split = {
        s: {hache(e["gist"]) for e in dst_rows[s] if e.get("gist")}
        for s in r31.SPLITS
    }
    stats["fuite"]["partage_entrees_courtes"] = sum(
        len(entrees_split[a] & entrees_split[b]) for a, b in paires)
    stats["fuite"]["partage_gists_courts"] = sum(
        len(gists_split[a] & gists_split[b]) for a, b in paires)
    ids = [r["id"] for r in tous]
    signatures = [
        (r["instruction"], r["question"], r["entree"], r["sortie"]) for r in tous
    ]
    stats["doublons"]["ids_dupliques"] = len(ids) - len(set(ids))
    stats["doublons"]["signatures_dupliquees"] = len(signatures) - len(set(signatures))
    stats["documents"]["identiques_source"] = verifier_docs_r31(source_rows, docs)
    stats["conservation"] = conservation
    stats["octets"] = octets
    return stats


def construire_checks(stats: dict, baseline: dict, budget_octets: int) -> dict:
    c = stats["conservation"]
    o = stats["octets"]
    f = stats["fuite"]
    d = stats["doublons"]
    bd = baseline["donnees"]
    bc = bd["controles_negatifs"]
    bg = bc["global"]
    baseline_ok = (
        bg["n"] == 72 and bg["exactitude"]["ok"] == 72
        and bg["codes_emis"] == 0 and bg["code_cible_emis"] == 0
        and all(bc["par_controle"][k]["exactitude"]["ok"] == 36
                and bc["par_controle"][k]["codes_emis"] == 0
                for k in ("closed_book", "wrong_gist"))
    )
    checks = {
        "documents_total": (
            stats["documents"]["total"] == 36
            and stats["documents"]["identiques_source"]
        ),
        "splits": (
            stats["documents"]["par_split"] == {"train": 24, "val": 6, "test": 6}
        ),
        "exemples_total": (
            stats["exemples"]["total"] == 144
            and stats["exemples"]["par_split"]
            == CRITERES_PRE_ENREGISTRES["exemples_par_split"]
        ),
        "exemples_par_tache": all(
            stats["exemples"]["par_tache"][t] == 36 for t in r31.TACHES),
        "controles_negatifs": (
            stats["controle_negatif"]["closed_book"]["n"] == 36
            and stats["controle_negatif"]["wrong_gist"]["n"] == 36
        ),
        "prompts_total": o["prompts"]["n"] == 216,
        "budget_prompts_max": (
            o["prompts"]["max"] <= budget_octets and o["prompts"]["hors_budget"] == 0
        ),
        "budget_entrees_max": (
            o["entrees"]["max"] <= budget_octets and o["entrees"]["hors_budget"] == 0
        ),
        "memes_documents_et_splits_que_source": bool(
            stats["documents"]["identiques_source"]),
        "memes_champs_hors_entree_gist": c["memes_champs_hors_entree_gist"] == 216,
        "instructions_identiques_source": c["instructions_identiques"] == 216,
        "sorties_identiques_source": c["sorties_identiques"] == 216,
        "citations_identiques_source": c["citations_identiques"] == 216,
        "sections_identiques_source": c["sections_identiques"] == 216,
        "questions_identiques_source": c["questions_identiques"] == 216,
        "gist_egal_premiere_section": c["gist_egal_premiere_section"] == 180,
        "gist_dans_entree": c["gist_dans_entree"] == 180,
        "phrase_fait_presente": c["phrase_fait_presente"] == 180,
        "distracteur_present": c["distracteur_present"] == 180,
        "antecedent_conserve": (
            c["antecedent_conserve"] == c["antecedent_source_n"]),
        "region_compagnonne_supprimee": (
            c["region_compagnonne_source_n"] == 180
            and c["sections_uniques_apres_court"] == 180
        ),
        "citation_coherente_section_fait": (
            c["citation_attendue"] == 108
            and c["citation_coherente_section_fait"] == 108
        ),
        "extraire_span_dans_entree": (
            c["extraire_n"] == 36 and c["extraire_span_dans_entree"] == 36
        ),
        "refuser": (
            c["refuser"]["n"] == 36
            and c["refuser"]["sortie_inconnu"] == 36
            and c["refuser"]["citation_aucune"] == 36
            and c["refuser"]["nom_absent_dans_contexte"] == 0
        ),
        "closed_book": (
            c["controles"]["closed_book"]["n"] == 36
            and c["controles"]["closed_book"]["sortie_inconnu"] == 36
            and c["controles"]["closed_book"]["gist_absent"] == 36
            and c["controles"]["closed_book"]["codes_entree"] == 0
            and c["controles"]["closed_book"]["code_cible_absent"] == 36
        ),
        "wrong_gist": (
            c["controles"]["wrong_gist"]["n"] == 36
            and c["controles"]["wrong_gist"]["sortie_inconnu"] == 36
            and c["controles"]["wrong_gist"]["code_cible_absent"] == 36
            and c["controles"]["wrong_gist"]["contient_un_autre_code"] == 36
        ),
        "partage_documents_nul": f["documents_partages"] == 0,
        "partage_source_hash_nul": f["source_hash_partages"] == 0,
        "partage_paragraphes_nul": f["paragraphes_sources_partages"] == 0,
        "partage_gists_nul": f["gists_partages"] == 0,
        "partage_entrees_courtes_nul": f["partage_entrees_courtes"] == 0,
        "partage_gists_courts_nul": f["partage_gists_courts"] == 0,
        "fuite_codes_nulle": (
            f["codes_test_dans_train"] == 0 and f["codes_val_dans_train"] == 0
            and f["codes_test_dans_val"] == 0
            and f["codes_fait_test_dans_train"] == 0
            and f["codes_fait_test_dans_train_fichier"] == 0
        ),
        "doublons_nuls": all(v == 0 for v in d.values()),
        "cles_conformes": bool(stats["cles"]["conformes"]),
        "controles_r31_conformes": all(stats["controles_ok"].values()),
        "baseline_controles_negatifs": baseline_ok,
    }
    return checks


def mesurer_baseline(test_path, controles_path, work_dir, json_path, date: str
                     ) -> dict:
    work_dir = pathlib.Path(work_dir)
    json_path = pathlib.Path(json_path)
    work_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable, str(RACINE / "tools" / "r31_baseline.py"),
        "--test", str(test_path), "--controles", str(controles_path),
        "--json", str(json_path), "--work", str(work_dir), "--date", date,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode not in (0, 1) or not json_path.exists():
        raise RuntimeError(
            f"baseline échoué (code {proc.returncode}): {proc.stderr.strip()[:500]}"
        )
    with open(json_path, encoding="utf-8") as f:
        donnees = json.loads(
            f.read(),
            parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)),
        )
    commande = [
        "python3", _chemin_relatif(RACINE / "tools" / "r31_baseline.py"),
        "--test", _chemin_relatif(test_path),
        "--controles", _chemin_relatif(controles_path),
        "--json", _chemin_relatif(json_path),
        "--work", _chemin_relatif(work_dir),
        "--date", date,
    ]
    return {
        "outil": "tools/r31_baseline.py",
        "commande": commande,
        "code_retour": proc.returncode,
        "sortie_stdout": proc.stdout.strip(),
        "sortie_stderr": proc.stderr.strip(),
        "donnees": donnees,
    }


def generer(source=SOURCE_DEFAUT, sortie=SORTIE_DEFAUT,
            prereg=PREREG_DEFAUT, json_path=JSON_DEFAUT,
            date: str = DATE_DEFAUT,
            budget_octets: int = BUDGET_OCTETS_DEFAUT) -> dict:
    prereg = pathlib.Path(prereg)
    if not prereg.exists():
        raise SystemExit(
            f"pré-enregistrement absent : écrire {_chemin_relatif(prereg)} "
            "avant toute génération")
    if MARQUEUR_PREREG not in prereg.read_text(encoding="utf-8"):
        raise SystemExit(
            f"marqueur {MARQUEUR_PREREG} absent de {_chemin_relatif(prereg)}")
    source = pathlib.Path(source)
    sortie = pathlib.Path(sortie)
    json_path = pathlib.Path(json_path)
    source_rows = {
        nom: charger_jsonl_strict(source / f"{nom}.jsonl") for nom in NOMS
    }
    dst_rows: dict[str, list[dict]] = {nom: [] for nom in NOMS}
    infos: dict[str, list[dict]] = {nom: [] for nom in NOMS}
    for nom in NOMS:
        for row in source_rows[nom]:
            nouveau, info = construire_ligne(row, budget_octets)
            dst_rows[nom].append(nouveau)
            infos[nom].append(info)
    base = r31.generer()
    docs = base["documents"]
    if not verifier_docs_r31(source_rows, docs):
        raise ValueError("les documents source ne correspondent pas à r31.generer()")

    sortie.mkdir(parents=True, exist_ok=True)
    for nom in NOMS:
        ecrire_jsonl(sortie / f"{nom}.jsonl", dst_rows[nom])
    baseline_json = sortie / "baseline" / "baseline.json"
    baseline = mesurer_baseline(
        sortie / "test.jsonl", sortie / "controles_negatifs.jsonl",
        sortie / "baseline", baseline_json, date,
    )

    stats = mesurer_court(source_rows, dst_rows, infos, docs, budget_octets)
    checks = construire_checks(stats, baseline, budget_octets)
    criteres = CRITERES_PRE_ENREGISTRES
    stats["criteres"] = {
        "pre_enregistres": criteres,
        "sha256": hache_criteres(criteres),
        "pre_enregistres_utilises": budget_octets == criteres["budget_octets_max"],
        "ok": checks,
        "nb_ok": sum(1 for v in checks.values() if v),
        "nb_criteres": len(checks),
        "tous_ok": all(checks.values()),
    }

    bd = baseline["donnees"]
    test_global = bd["test"]["global"]
    verdict = {
        "donnees_ok": all(v for k, v in checks.items()
                          if k != "baseline_controles_negatifs"),
        "controle_negatif_baseline_ok": checks["baseline_controles_negatifs"],
        "pre_enregistrement_respecte": (
            MARQUEUR_PREREG in prereg.read_text(encoding="utf-8")
            and stats["criteres"]["pre_enregistres_utilises"]
        ),
        "budget_prompts_max_octets": stats["octets"]["prompts"]["max"],
        "budget_entrees_max_octets": stats["octets"]["entrees"]["max"],
        "baseline_exactitude_test": test_global["exactitude"]["ok"],
        "baseline_exactitude_test_attendue": criteres[
            "baseline_test_attendu_exactitude"],
        "baseline_exactitude_test_attendue_ok": (
            test_global["exactitude"]["ok"]
            == criteres["baseline_test_attendu_exactitude"]),
        "baseline_criteres_ok": bd["verdict"]["criteres_ok"],
        "baseline_criteres_ok_attendu": False,
        "resultat_modele": "non mesuré (aucun SFT/LLM dans ce dispositif)",
    }
    meta = {
        "outil": "tools/r31_jeux_courts.py",
        "source": _chemin_relatif(source),
        "source_sha256": {
            nom: hache_fichier(source / f"{nom}.jsonl") for nom in NOMS
        },
        "source_lignes": {nom: len(source_rows[nom]) for nom in NOMS},
        "preregistrement": _chemin_relatif(prereg),
        "preregistrement_sha256": hache_fichier(prereg),
        "preregistrement_marqueur": MARQUEUR_PREREG,
        "budget_octets_max": budget_octets,
        "definition_prompt_octets": (
            "len(('Q: '+instruction+'\\n'+entree+'\\nR:').encode('utf-8'))"
        ),
        "outils_reutilises_par_import": [
            "tools/r31_jeux.py", "tools/r31_jeux_bornes.py",
            "tools/r31_jeux_difficiles.py",
        ],
        "adaptations_nommees": [
            "en-tête 'Section N.' conservé dans le gist seul pour garder la citation "
            "(section N) cohérente",
            "refuser : maison absente uniquement dans la question, absente du gist, "
            "sortie 'inconnu' et citation 'aucune' inchangées",
            "troncature à frontière de phrase des phrases optionnelles par éloignement "
            "croissant de la phrase du fait ; fait, distracteur et antécédent conservés",
            "aucun résultat modèle/SFT mesuré ; baseline classique déterministe seul",
        ],
    }
    fichiers = {
        "sortie": _chemin_relatif(sortie),
        "json": _chemin_relatif(json_path),
        "baseline_json": _chemin_relatif(baseline_json),
        "predictions_baseline": {
            nom: _chemin_relatif(sortie / "baseline" / nom)
            for nom in ("predictions_test.jsonl",
                        "predictions_controles_negatifs.jsonl",
                        "predictions_ablations.jsonl")
        },
        "preregistrement": _chemin_relatif(prereg),
        "jsonl": {
            nom: _chemin_relatif(sortie / f"{nom}.jsonl") for nom in NOMS
        },
    }
    resultat = {
        "schema": "drave.r31-jeux-courts",
        "version": 1,
        "date": date,
        "meta": meta,
        "stats": stats,
        "baseline": baseline,
        "verdict": verdict,
        "fichiers": fichiers,
    }
    ecrire_json_strict(json_path, resultat)
    return resultat


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Variante R31 courte : gist seul + question, prompt ≤ 1024 octets (CPU)")
    p.add_argument("--source", default=str(SOURCE_DEFAUT))
    p.add_argument("--sortie", default=str(SORTIE_DEFAUT))
    p.add_argument("--prereg", default=str(PREREG_DEFAUT))
    p.add_argument("--json", default=str(JSON_DEFAUT))
    p.add_argument("--date", default=DATE_DEFAUT)
    p.add_argument("--budget-octets", type=int, default=BUDGET_OCTETS_DEFAUT)
    args = p.parse_args(argv)
    resultat = generer(
        source=args.source, sortie=args.sortie, prereg=args.prereg,
        json_path=args.json, date=args.date, budget_octets=args.budget_octets,
    )
    v = resultat["verdict"]
    s = resultat["stats"]
    print(
        f"prompts: n={s['octets']['prompts']['n']} "
        f"max={s['octets']['prompts']['max']} octets "
        f"moyenne={s['octets']['prompts']['moyen']} octets "
        f"tronqués={s['octets']['troncatures']['n_lignes_tronquees']}"
    )
    print(
        f"baseline: test={v['baseline_exactitude_test']}/24 "
        f"contrôles={resultat['baseline']['donnees']['controles_negatifs']['global']['exactitude']['ok']}/72 "
        f"codes_émis={resultat['baseline']['donnees']['controles_negatifs']['global']['codes_emis']} "
        f"criteres_ok={v['baseline_criteres_ok']} (attendu false)"
    )
    print(
        f"verdict: donnees_ok={v['donnees_ok']} "
        f"controle_negatif_baseline_ok={v['controle_negatif_baseline_ok']} "
        f"criteres={s['criteres']['nb_ok']}/{s['criteres']['nb_criteres']} "
        f"json={resultat['fichiers']['json']}"
    )
    return 0 if (v["donnees_ok"] and v["controle_negatif_baseline_ok"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
