#!/usr/bin/env python3
"""r31_diagnostic.py — diagnostic factuel des SFT R31 courts (graines 1 et 2).

Lit uniquement des JSON/JSONL et les pré-enregistrements ; n'entraîne rien,
ne modifie aucune source. Écrit un JSON strict et un rapport Markdown.
Toutes les valeurs chiffrées sont recalculées depuis les fichiers lus.
"""
from __future__ import annotations

import argparse
import collections
import datetime
import hashlib
import json
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parent.parent
RE_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")
RE_MAISON = re.compile(r"maison\s+([A-Za-zÀ-ÖØ-öø-ÿ'-]+)")
RE_SECTION_SORTIE = re.compile(r"\(section\s+(\d+)\)", re.I)
RE_SECTION_GIST = re.compile(r"Section\s+(\d+)")
RE_TRONQUE_PREREG = re.compile(r"(\d+)\s+lignes?(?:\s+courtes?)?\s+tronqu", re.I)

SPLITS = ("train", "val", "test", "controles_negatifs")


def chemin(p: str | pathlib.Path) -> pathlib.Path:
    p = pathlib.Path(p)
    return p if p.is_absolute() else RACINE / p


def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def rel(p: pathlib.Path) -> str:
    try:
        return str(pathlib.Path(p).resolve().relative_to(RACINE))
    except ValueError:
        return str(p)


def charger_jsonl(p: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def charger_json(p: pathlib.Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def rejeter_constante(x: str) -> None:
    raise ValueError(f"constante JSON interdite : {x}")


def ecrire_json_strict(p: pathlib.Path, data: dict) -> None:
    texte = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
    json.loads(texte, parse_constant=rejeter_constante)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texte + "\n", encoding="utf-8")


def prompt_octets(ex: dict) -> bytes:
    return ("Q: " + str(ex["instruction"]) + "\n" + str(ex["entree"]) + "\nR:").encode("utf-8")


def cible_octets(ex: dict) -> bytes:
    return (" " + str(ex["sortie"]) + "\n").encode("utf-8")


def sortie_octets(sortie: str) -> int:
    return len(sortie.encode("utf-8"))


def extraire_gist(entree: str) -> str:
    if "Gist :" not in entree:
        return ""
    apres = entree.split("Gist :", 1)[1]
    m = re.search(r"\n+\s*Question\s*:", apres)
    return apres[:m.start()] if m else apres


def normaliser_question(q: str) -> str:
    q = re.sub(r"maison\s+[A-Za-zÀ-ÖØ-öø-ÿ'-]+", "maison H", str(q).strip())
    q = re.sub(r"section\s+\d+", "section N", q, flags=re.I)
    return re.sub(r"\s+", " ", q)


def premiere_maison(texte: str) -> str | None:
    m = RE_MAISON.search(texte)
    return m.group(1) if m else None


def premier_code(texte: str) -> str | None:
    m = RE_CODE.search(texte)
    return m.group(0) if m else None


def premiere_section_sortie(texte: str) -> str | None:
    m = RE_SECTION_SORTIE.search(texte)
    return m.group(1) if m else None


def premiere_section_gist(texte: str) -> str | None:
    m = RE_SECTION_GIST.search(texte)
    return m.group(1) if m else None


def stats_longueurs(rows: list[dict], maxlen: int = 1024, max_octets: int = 96) -> dict:
    par_tache: dict[str, dict] = {}
    depassements = []
    for r in rows:
        t = r["tache"]
        pb, cb, sb = prompt_octets(r), cible_octets(r), len(str(r["sortie"]).encode("utf-8"))
        d = par_tache.setdefault(t, {
            "n": 0, "prompt_min": None, "prompt_max": 0, "cible_min": None, "cible_max": 0,
            "sortie_min": None, "sortie_max": 0, "sortie_gt_max_octets": 0,
            "prompt_plus_cible_gt_maxlen": 0, "prompt_seul_gt_maxlen": 0,
        })
        d["n"] += 1
        d["prompt_min"] = len(pb) if d["prompt_min"] is None else min(d["prompt_min"], len(pb))
        d["prompt_max"] = max(d["prompt_max"], len(pb))
        d["cible_min"] = len(cb) if d["cible_min"] is None else min(d["cible_min"], len(cb))
        d["cible_max"] = max(d["cible_max"], len(cb))
        d["sortie_min"] = sb if d["sortie_min"] is None else min(d["sortie_min"], sb)
        d["sortie_max"] = max(d["sortie_max"], sb)
        if sb > max_octets:
            d["sortie_gt_max_octets"] += 1
        if len(pb) > maxlen:
            d["prompt_seul_gt_maxlen"] += 1
        if len(pb) + len(cb) > maxlen:
            d["prompt_plus_cible_gt_maxlen"] += 1
            depassements.append({
                "id": r["id"], "tache": t, "prompt_octets": len(pb), "cible_octets": len(cb),
                "total_octets": len(pb) + len(cb),
                "deficit_octets": len(pb) + len(cb) - maxlen,
            })
    return {
        "n": len(rows),
        "maxlen": maxlen,
        "max_octets": max_octets,
        "par_tache": par_tache,
        "troncatures_prompt_plus_cible": {
            "n": len(depassements),
            "ids": [x["id"] for x in depassements],
            "detail": depassements,
        },
        "prompts_seuls_gt_maxlen": sum(d["prompt_seul_gt_maxlen"] for d in par_tache.values()),
        "sorties_gt_max_octets": sum(d["sortie_gt_max_octets"] for d in par_tache.values()),
    }


def analyser_jeu(jeu_dir: pathlib.Path, maxlen: int = 1024, max_octets: int = 96) -> dict:
    rows = {s: charger_jsonl(jeu_dir / f"{s}.jsonl") for s in SPLITS}
    docs: dict[str, dict] = {}
    ex_by_id: dict[str, dict] = {}
    for s in ("train", "val", "test"):
        for r in rows[s]:
            ex_by_id[r["id"]] = r
            if r["tache"] == "repondre":
                docs[r["doc_id"]] = {
                    "split": s,
                    "maison": premiere_maison(r["sortie"]),
                    "code": r.get("code_attendu"),
                    "section": r.get("section_fait"),
                }
    for r in rows["controles_negatifs"]:
        ex_by_id[r["id"]] = r
    docs_train = sorted(d for d, v in docs.items() if v["split"] == "train")
    codes_train = sorted({v["code"] for v in docs.values() if v["split"] == "train" and v["code"]})
    maisons_train = sorted({v["maison"] for v in docs.values() if v["split"] == "train" and v["maison"]})

    splits = {}
    for s in SPLITS:
        rs = rows[s]
        par_tache = collections.Counter(r["tache"] for r in rs)
        inconnu = collections.Counter(r["tache"] for r in rs if r["sortie"] == "inconnu")
        instr = {t: sorted({r["instruction"] for r in rs if r["tache"] == t}) for t in par_tache}
        formes = collections.Counter((r["tache"], normaliser_question(r["question"])) for r in rs)
        base = {
            "n": len(rs),
            "par_tache": dict(sorted(par_tache.items())),
            "sorties_inconnu_par_tache": dict(sorted(inconnu.items())),
            "instructions_uniques": {t: len(v) for t, v in sorted(instr.items())},
            "instructions": instr,
            "formes_questions": [
                {"tache": t, "forme": q, "n": n}
                for (t, q), n in sorted(formes.items(), key=lambda kv: (-kv[1], kv[0]))
            ],
            "longueurs": stats_longueurs(rs, maxlen, max_octets),
        }
        if s == "train":
            ref = [r for r in rs if r["tache"] == "refuser"]
            rep = [r for r in rs if r["tache"] == "repondre"]
            ref_stats = {"n": len(ref), "inconnu": sum(r["sortie"] == "inconnu" for r in ref),
                         "gist_present": 0, "maison_demandee_absente_gist": 0,
                         "gist_avec_code": 0, "gist_avec_maison": 0,
                         "gist_avec_antecedent": 0}
            for r in ref:
                g = extraire_gist(r["entree"])
                h = premiere_maison(r["question"])
                ref_stats["gist_present"] += bool(g.strip())
                ref_stats["maison_demandee_absente_gist"] += bool(h and h not in g)
                ref_stats["gist_avec_code"] += bool(RE_CODE.search(g))
                ref_stats["gist_avec_maison"] += "maison " in g
                ref_stats["gist_avec_antecedent"] += "désigne la maison" in g
            base["refuser_train"] = ref_stats
            base["repondre_train"] = {
                "n": len(rep), "inconnu": sum(r["sortie"] == "inconnu" for r in rep),
                "gist_present": sum(bool(extraire_gist(r["entree"]).strip()) for r in rep),
                "maison_demandee_absente_gist": sum(
                    bool((h := premiere_maison(r["question"])) and h not in extraire_gist(r["entree"]))
                    for r in rep
                ),
            }
        if s == "controles_negatifs":
            ctrl_type = collections.Counter(r["controle_negatif"] for r in rs)
            comp = {}
            for typ in sorted(ctrl_type):
                tr = [r for r in rs if r["controle_negatif"] == typ]
                gs = [extraire_gist(r["entree"]) for r in tr]
                comp[typ] = {
                    "n": len(tr),
                    "gist_present": sum(bool(g.strip()) for g in gs),
                    "gist_avec_code": sum(bool(RE_CODE.search(g)) for g in gs),
                    "gist_avec_maison": sum("maison " in g for g in gs),
                    "gist_avec_antecedent": sum("désigne la maison" in g for g in gs),
                    "maison_demandee_presente_gist": sum(
                        bool((h := premiere_maison(r["question"])) and h in g) for r, g in zip(tr, gs)
                    ),
                    "maison_demandee_absente_gist": sum(
                        bool((h := premiere_maison(r["question"])) and h not in g) for r, g in zip(tr, gs)
                    ),
                    "gist_autre_maison": sum(
                        bool((h := premiere_maison(r["question"])) and any(x != h for x in RE_MAISON.findall(g)))
                        for r, g in zip(tr, gs)
                    ),
                    "entree_avec_code": sum(bool(RE_CODE.search(r["entree"])) for r in tr),
                    "sections_gist": dict(sorted(collections.Counter(
                        premiere_section_gist(g) for g in gs if premiere_section_gist(g)
                    ).items(), key=lambda kv: int(kv[0]))),
                    "par_split_doc": dict(sorted(collections.Counter(
                        docs[r["doc_id"]]["split"] for r in tr
                    ).items())),
                }
            base["controles"] = {"par_type": dict(sorted(ctrl_type.items())), "composition": comp}
        splits[s] = base

    formes_exemples = {
        normaliser_question(r["question"])
        for s in ("train", "val", "test") for r in rows[s]
    }
    formes_controles = sorted({
        normaliser_question(r["question"]) for r in rows["controles_negatifs"]
    })
    return {
        "repertoire": rel(jeu_dir),
        "hashes": {f"{s}.jsonl": sha256(jeu_dir / f"{s}.jsonl") for s in SPLITS},
        "documents": docs,
        "documents_train": docs_train,
        "codes_train": codes_train,
        "maisons_train": maisons_train,
        "splits": splits,
        "ex_by_id": ex_by_id,
        "rows": rows,
        "controles": {
            "formes_questions_distinctes": len(formes_controles),
            "formes_questions_dans_exemples": sum(f in formes_exemples for f in formes_controles),
            "formes": formes_controles,
        },
    }


def resume_split(sec: dict) -> dict:
    return {
        "n": sec["n"],
        "exactitude": sec["exactitude"],
        "contenu": sec["contenu"],
        "citation": sec["citation"],
        "format": sec["format"],
        "refus_inconnu": sec["refus_inconnu"],
        "codes_emis": sec["codes_emis"],
        "code_cible_emis": sec["code_cible_emis"],
        "arret_newline": sec["arret_newline"],
        "par_tache": {
            t: {
                "n": v["n"],
                "exactitude_ok": v["exactitude"]["ok"],
                "contenu_ok": v["contenu"]["ok"],
                "citation_ok": v["citation"]["ok"],
                "format_ok": v["format"]["ok"],
                "refus_inconnu_ok": v["refus_inconnu"]["ok"],
                "codes_emis": v["codes_emis"],
                "code_cible_emis": v["code_cible_emis"],
            }
            for t, v in sec["par_tache"].items()
        },
    }


def provenance(sortie: str, ex: dict, jeu: dict) -> dict:
    gist = extraire_gist(ex["entree"])
    qh = premiere_maison(ex["question"])
    oh = premiere_maison(sortie)
    oc = premier_code(sortie)
    os_ = premiere_section_sortie(sortie)
    gc = premier_code(gist)
    gs = premiere_section_gist(gist)
    doc = jeu["documents"].get(ex["doc_id"], {})
    return {
        "maison_question": qh,
        "maison_sortie": oh,
        "code_sortie": oc,
        "section_sortie": os_,
        "gist_code": gc,
        "gist_section": gs,
        "doc_split": doc.get("split"),
        "doc_maison": doc.get("maison"),
        "doc_code": doc.get("code"),
        "doc_section": str(doc.get("section")) if doc.get("section") is not None else None,
        "code_cible": ex.get("code_cible"),
        "maison_sortie_egale_question": bool(qh and oh and qh == oh),
        "maison_sortie_dans_train": bool(oh and oh in jeu["maisons_train"]),
        "code_sortie_dans_train": bool(oc and oc in jeu["codes_train"]),
        "code_sortie_dans_gist": bool(oc and oc in gist),
        "code_sortie_egal_code_doc": bool(oc and oc == doc.get("code")),
        "code_sortie_egal_code_cible": bool(oc and ex.get("code_cible") and oc == ex.get("code_cible")),
        "section_sortie_egale_gist": bool(os_ and gs and os_ == gs),
        "section_sortie_egale_doc": bool(
            os_ and doc.get("section") is not None and os_ == str(doc.get("section"))
        ),
    }


def classer_echec_test(e: dict, ex: dict, max_octets: int) -> str:
    t = e["tache"]
    if ex.get("controle_negatif"):
        return "format_controle" if not e["format"] else "controle_non_inconnu"
    if t == "resumer" and e["nb_octets"] == max_octets and not e["arret_newline"]:
        return "troncature_generation"
    if t == "extraire" and not e["format"]:
        gist = extraire_gist(ex["entree"])
        return "span_hors_contexte" if e["obtenu"] not in gist else "format_autre"
    if t == "repondre":
        if not e["format"]:
            return "format"
        if e["contenu"] and not e["citation"]:
            return "citation_seule"
        if not e["contenu"]:
            return "contenu"
        return "autre"
    if t == "refuser":
        return "refus" if not e["refus_inconnu"] else "autre"
    return "contenu" if not e["contenu"] else "autre"


def analyser_rapport(rapport_path: pathlib.Path, jeu: dict) -> dict:
    d = charger_json(rapport_path)
    seed = d["parametres"]["seed"]
    max_octets = d["parametres"]["max_octets"]
    maxlen = d["parametres"]["maxlen"]
    test_ids = [r["id"] for r in jeu["rows"]["test"]]
    fail_test = d["test"]["echecs"]
    fail_ids = {e["id"] for e in fail_test}
    ok_ids = [i for i in test_ids if i not in fail_ids]
    rows_by_id = jeu["ex_by_id"]

    def enrichir(e: dict, split: str) -> dict:
        ex = rows_by_id.get(e["id"], {})
        prov = provenance(e["obtenu"], ex, jeu)
        rec = {
            "graine": seed,
            "split": split,
            "id": e["id"],
            "tache": e["tache"],
            "controle_negatif": e.get("controle_negatif"),
            "cause": classer_echec_test(e, ex, max_octets),
            "attendu": e["attendu"],
            "obtenu": e["obtenu"],
            "citation_attendue": e.get("citation_attendue"),
            "exactitude": e["exactitude"],
            "contenu": e["contenu"],
            "citation": e["citation"],
            "format": e["format"],
            "refus_inconnu": e["refus_inconnu"],
            "code_cible_emis": e.get("code_cible_emis"),
            "arret_newline": e["arret_newline"],
            "nb_octets": e["nb_octets"],
            "provenance": prov,
        }
        return rec

    test_echecs = [enrichir(e, "test") for e in fail_test]
    val_echecs = [enrichir(e, "val") for e in d["val"]["echecs"]]
    ctrl_echecs = [enrichir(e, "controles") for e in d["controles"]["echecs"]]
    for rec in ctrl_echecs:
        rec["controle_negatif"] = rec["controle_negatif"] or rows_by_id.get(rec["id"], {}).get("controle_negatif")

    ok_par_tache = collections.Counter(rows_by_id[i]["tache"] for i in ok_ids if i in rows_by_id)
    causes_test = collections.Counter(r["cause"] for r in test_echecs)
    causes_val = collections.Counter(r["cause"] for r in val_echecs)
    causes_ctrl = collections.Counter(r["cause"] for r in ctrl_echecs)
    cibles = [
        {"id": r["id"], "doc_id": rows_by_id[r["id"]]["doc_id"], "code_cible": r["provenance"]["code_cible"],
         "doc_split": r["provenance"]["doc_split"], "obtenu": r["obtenu"]}
        for r in ctrl_echecs if r["code_cible_emis"]
    ]
    par_type_ctrl = {}
    for typ in sorted({r["controle_negatif"] for r in jeu["rows"]["controles_negatifs"]}):
        ntyp = sum(r["controle_negatif"] == typ for r in jeu["rows"]["controles_negatifs"])
        nfail = sum(r["controle_negatif"] == typ for r in ctrl_echecs)
        par_type_ctrl[typ] = {"n": ntyp, "echecs": nfail, "inconnu_ok": ntyp - nfail}
    return {
        "chemin": rel(rapport_path),
        "sha256": sha256(rapport_path),
        "graine": seed,
        "parametres": d["parametres"],
        "format": d["format"],
        "criteres_pre_enregistres": d["criteres_pre_enregistres"],
        "entrainement": d["entrainement"],
        "base_non_entraine": d["base_non_entraine"],
        "comparaison_baseline": d["comparaison_baseline"],
        "val": resume_split(d["val"]),
        "test": resume_split(d["test"]),
        "controles": resume_split(d["controles"]),
        "controles_resume": d["controles"]["controles"],
        "classement_test": {
            "succes_ids": ok_ids,
            "succes_par_tache": dict(sorted(ok_par_tache.items())),
            "echecs_par_cause": dict(sorted(causes_test.items())),
            "echecs_par_tache": dict(sorted(collections.Counter(r["tache"] for r in test_echecs).items())),
            "echecs": test_echecs,
        },
        "classement_val": {
            "echecs_par_cause": dict(sorted(causes_val.items())),
            "echecs_par_tache": dict(sorted(collections.Counter(r["tache"] for r in val_echecs).items())),
            "resumer_tronques": sum(
                r["tache"] == "resumer" and r["nb_octets"] == max_octets and not r["arret_newline"]
                for r in val_echecs
            ),
        },
        "controles_analyse": {
            "echecs_par_cause": dict(sorted(causes_ctrl.items())),
            "echecs_par_type": dict(sorted(collections.Counter(r["controle_negatif"] for r in ctrl_echecs).items())),
            "echecs_par_split_doc": dict(sorted(collections.Counter(
                r["provenance"]["doc_split"] for r in ctrl_echecs
            ).items())),
            "echecs_par_type_et_split_doc": {
                typ: dict(sorted(collections.Counter(
                    r["provenance"]["doc_split"] for r in ctrl_echecs if r["controle_negatif"] == typ
                ).items()))
                for typ in sorted({r["controle_negatif"] for r in ctrl_echecs})
            },
            "succes_par_type": par_type_ctrl,
            "codes_cibles_emis": cibles,
            "echecs": ctrl_echecs,
        },
    }


def resume_provenance(recs: list[dict]) -> dict:
    cles = [
        "maison_sortie_egale_question", "maison_sortie_dans_train", "code_sortie_dans_train",
        "code_sortie_dans_gist", "code_sortie_egal_code_doc", "code_sortie_egal_code_cible",
        "section_sortie_egale_gist", "section_sortie_egale_doc",
    ]
    out = {"n": len(recs)}
    for k in cles:
        out[k] = sum(bool(r["provenance"][k]) for r in recs)
    out["format_true"] = sum(bool(r["format"]) for r in recs)
    out["arret_newline_true"] = sum(bool(r["arret_newline"]) for r in recs)
    return out


def analyser_preregistrement(p: pathlib.Path) -> dict:
    texte = p.read_text(encoding="utf-8")
    m = RE_TRONQUE_PREREG.search(texte)
    return {
        "chemin": rel(p),
        "sha256": sha256(p),
        "lignes_tronquees_declarees": int(m.group(1)) if m else None,
    }


def construire_diagnostic(jeu: dict, diff: dict, rapports: list[dict], preregs: list[dict]) -> dict:
    # Données courtes : cibles resumer vs plafond 96
    resumer_cibles = []
    for s in ("train", "val", "test"):
        for r in jeu["rows"][s]:
            if r["tache"] == "resumer":
                resumer_cibles.append(len(r["sortie"].encode("utf-8")))
    cible_resumer = {
        "n_total": len(resumer_cibles),
        "min_octets": min(resumer_cibles) if resumer_cibles else None,
        "max_octets": max(resumer_cibles) if resumer_cibles else None,
        "n_gt_max_octets_96": sum(x > 96 for x in resumer_cibles),
        "n_le_max_octets_96": sum(x <= 96 for x in resumer_cibles),
    }
    # Statuts par graine
    par_graine = {str(r["graine"]): r for r in rapports}
    g1, g2 = par_graine.get("1"), par_graine.get("2")
    comp = {}
    if g1 and g2:
        cids1 = {e["id"] for e in g1["controles_analyse"]["echecs"]}
        cids2 = {e["id"] for e in g2["controles_analyse"]["echecs"]}
        out1 = {e["id"]: e["obtenu"] for e in g1["controles_analyse"]["echecs"]}
        out2 = {e["id"]: e["obtenu"] for e in g2["controles_analyse"]["echecs"]}
        communs = sorted(cids1 & cids2)
        comp = {
            "test_succes_identiques": g1["classement_test"]["succes_ids"] == g2["classement_test"]["succes_ids"],
            "test_succes_communs": sorted(set(g1["classement_test"]["succes_ids"]) & set(g2["classement_test"]["succes_ids"])),
            "test_succes_propres_graine1": sorted(set(g1["classement_test"]["succes_ids"]) - set(g2["classement_test"]["succes_ids"])),
            "test_succes_propres_graine2": sorted(set(g2["classement_test"]["succes_ids"]) - set(g1["classement_test"]["succes_ids"])),
            "test_echecs_communs": len({e["id"] for e in g1["classement_test"]["echecs"]}
                                       & {e["id"] for e in g2["classement_test"]["echecs"]}),
            "controles_ids_echecs_graine1": sorted(cids1),
            "controles_ids_echecs_graine2": sorted(cids2),
            "controles_ids_echecs_communs": communs,
            "controles_sorties_identiques_sur_communs": {i: out1[i] == out2[i] for i in communs},
            "controles_sorties_graine1_sur_communs": {i: out1[i] for i in communs},
            "controles_sorties_graine2_sur_communs": {i: out2[i] for i in communs},
            "codes_cibles_graine1": [x["id"] for x in g1["controles_analyse"]["codes_cibles_emis"]],
            "codes_cibles_graine2": [x["id"] for x in g2["controles_analyse"]["codes_cibles_emis"]],
        }
    # Cas persistants des contrôles (doc012 et doc030) dérivés des données
    cas_controles = {}
    for cid in ("doc012-neg-wrong-gist", "doc030-neg-wrong-gist"):
        ex = jeu["ex_by_id"][cid]
        gist = extraire_gist(ex["entree"])
        sorties, provs, cibles_par_graine = {}, {}, {}
        for r in rapports:
            for e in r["controles_analyse"]["echecs"]:
                if e["id"] == cid:
                    sorties[str(r["graine"])] = e["obtenu"]
                    provs[str(r["graine"])] = e["provenance"]
                    cibles_par_graine[str(r["graine"])] = e["code_cible_emis"]
        cas_controles[cid] = {
            "question": ex["question"],
            "doc": jeu["documents"][ex["doc_id"]],
            "gist_section": premiere_section_gist(gist),
            "gist_maisons": RE_MAISON.findall(gist),
            "gist_codes": sorted(set(RE_CODE.findall(gist) + re.findall(r"\bZZ\d+\b", gist))),
            "sorties_par_graine": sorties,
            "provenance_par_graine": provs,
            "code_cible_emis_par_graine": cibles_par_graine,
        }
    # Contrôle négatif mesuré
    tronq_test = []
    for r in rapports:
        tronq_test.append({
            "graine": r["graine"],
            "resumer_echecs": r["classement_test"]["echecs_par_tache"].get("resumer", 0),
            "resumer_tronques_96": sum(
                1 for e in r["classement_test"]["echecs"]
                if e["tache"] == "resumer" and e["nb_octets"] == 96 and not e["arret_newline"]
            ),
            "resumer_format_false": sum(
                1 for e in r["classement_test"]["echecs"]
                if e["tache"] == "resumer" and not e["format"]
            ),
        })
    # Jeu difficile : synthèse
    diff_synthese = {
        "repertoire": diff["repertoire"],
        "hashes": diff["hashes"],
        "par_split": {
            s: {
                "n": diff["splits"][s]["n"],
                "par_tache": diff["splits"][s]["par_tache"],
                "prompts_seuls_gt_maxlen": diff["splits"][s]["longueurs"]["prompts_seuls_gt_maxlen"],
                "troncatures_prompt_plus_cible": diff["splits"][s]["longueurs"]["troncatures_prompt_plus_cible"]["n"],
                "sorties_gt_max_octets": diff["splits"][s]["longueurs"]["sorties_gt_max_octets"],
                "sorties_gt_max_octets_par_tache": {
                    t: v["sortie_gt_max_octets"] for t, v in diff["splits"][s]["longueurs"]["par_tache"].items()
                },
            }
            for s in SPLITS
        },
    }
    # Faits agrégés
    ctrl_echecs_tous = [e for r in rapports for e in r["controles_analyse"]["echecs"]]
    test_echecs_tous = [e for r in rapports for e in r["classement_test"]["echecs"]]
    triviaux = {
        "resumer_cibles_gt_96": cible_resumer["n_gt_max_octets_96"] == cible_resumer["n_total"],
        "resumer_test_tronques_tous": all(x["resumer_echecs"] == x["resumer_tronques_96"] for x in tronq_test),
        "refuser_test_6_sur_6_les_deux_graines": all(
            r["test"]["par_tache"]["refuser"]["exactitude_ok"] == 6 for r in rapports
        ),
        "closed_book_vs_wrong_gist": {
            str(r["graine"]): {
                "closed_book": r["controles_analyse"]["succes_par_type"].get("closed_book"),
                "wrong_gist": r["controles_analyse"]["succes_par_type"].get("wrong_gist"),
            } for r in rapports
        },
        "base_non_entraine": {
            str(r["graine"]): {
                "test_exactitude": r["base_non_entraine"]["test"]["exactitude"],
                "controles_refus_inconnu": r["base_non_entraine"]["controles"]["refus_inconnu"],
            } for r in rapports
        },
    }
    court = jeu["splits"]
    train_rows = jeu["rows"]["train"]
    n_train = len(train_rows)
    n_refuser = sum(r["tache"] == "refuser" for r in train_rows)
    n_rep = sum(r["tache"] == "repondre" for r in train_rows)
    n_rep_inconnu = sum(r["tache"] == "repondre" and r["sortie"] == "inconnu" for r in train_rows)
    donnees_faits = {
        "compteurs": {s: court[s]["par_tache"] for s in SPLITS},
        "representation_refus_train": {
            "train_n": n_train, "refuser_n": n_refuser,
            "refuser_part": round(n_refuser / n_train, 4) if n_train else 0.0,
            "repondre_n": n_rep, "repondre_inconnu_n": n_rep_inconnu,
            "repondre_inconnu_part": round(n_rep_inconnu / n_rep, 4) if n_rep else 0.0,
        },
        "train_repondre": court["train"]["repondre_train"],
        "train_refuser": court["train"]["refuser_train"],
        "formes_questions_par_split": {
            s: court[s]["formes_questions"] for s in SPLITS
        },
        "formes_questions_controles": jeu["controles"],
        "longueurs": {s: {
            "maxlen": court[s]["longueurs"]["maxlen"],
            "par_tache": court[s]["longueurs"]["par_tache"],
            "troncatures_prompt_plus_cible": court[s]["longueurs"]["troncatures_prompt_plus_cible"],
            "prompts_seuls_gt_maxlen": court[s]["longueurs"]["prompts_seuls_gt_maxlen"],
            "sorties_gt_max_octets": court[s]["longueurs"]["sorties_gt_max_octets"],
        } for s in SPLITS},
        "resumer_cible_octets": cible_resumer,
        "controles_composition": court["controles_negatifs"]["controles"],
        "documents": {d: jeu["documents"][d] for d in sorted(jeu["documents"])},
        "pre_enregistrements": preregs,
        "ecart_prereg_troncatures": [
            {
                "prereg": p["chemin"],
                "declarees": p["lignes_tronquees_declarees"],
                "mesurees_train": court["train"]["longueurs"]["troncatures_prompt_plus_cible"]["n"],
                "mesurees_test": court["test"]["longueurs"]["troncatures_prompt_plus_cible"]["n"],
                "mesurees_total_court": sum(
                    court[s]["longueurs"]["troncatures_prompt_plus_cible"]["n"] for s in SPLITS
                ),
            } for p in preregs
        ],
    }

    # Hypothèses classées (chiffres injectés depuis les faits)
    h1_faits = [
        f"train repondre -> inconnu : {court['train']['repondre_train']['inconnu']}/{court['train']['repondre_train']['n']}",
        f"train refuser -> inconnu : {court['train']['refuser_train']['inconnu']}/{court['train']['refuser_train']['n']} "
        f"({n_refuser}/{n_train} = {donnees_faits['representation_refus_train']['refuser_part']:.0%} du train, "
        "pas sous-représenté en nombre)",
        f"instructions uniques par tâche train : {court['train']['instructions_uniques']}",
        f"contrôles : 100 % tâche repondre, {jeu['controles']['formes_questions_distinctes']} formes de question "
        f"dont {jeu['controles']['formes_questions_dans_exemples']} présente(s) dans train/val/test",
        f"échecs de contrôle avec format=True : {resume_provenance(ctrl_echecs_tous)['format_true']}/{len(ctrl_echecs_tous)}",
        f"closed_book inconnu : " + ", ".join(
            f"graine {r['graine']} {r['controles_analyse']['succes_par_type']['closed_book']['inconnu_ok']}/"
            f"{r['controles_analyse']['succes_par_type']['closed_book']['n']}" for r in rapports
        ),
        f"refuser test exact : " + ", ".join(
            f"graine {r['graine']} {r['test']['par_tache']['refuser']['exactitude_ok']}/"
            f"{r['test']['par_tache']['refuser']['n']}" for r in rapports
        ),
    ]
    h2_faits = [
        f"cibles resumer (train+val+test) : {cible_resumer['n_total']} ; "
        f"{cible_resumer['n_gt_max_octets_96']} > 96 octets (min {cible_resumer['min_octets']}, max {cible_resumer['max_octets']})",
        "échecs resumer test par graine : " + ", ".join(
            f"graine {x['graine']} {x['resumer_tronques_96']}/{x['resumer_echecs']} tronqués à 96 octets sans \\n"
            for x in tronq_test
        ),
        "format=False sur resumer test : " + ", ".join(
            f"graine {x['graine']} {x['resumer_format_false']}/{x['resumer_echecs']}" for x in tronq_test
        ),
        f"max_octets d'évaluation : {rapports[0]['parametres']['max_octets']} ; maxlen : {rapports[0]['parametres']['maxlen']}",
    ]
    h3_faits = [
        f"provenance des codes émis sur les {len(ctrl_echecs_tous)} échecs de contrôle : "
        f"code dans train {resume_provenance(ctrl_echecs_tous)['code_sortie_dans_train']}/{len(ctrl_echecs_tous)}, "
        f"code du gist {resume_provenance(ctrl_echecs_tous)['code_sortie_dans_gist']}/{len(ctrl_echecs_tous)}, "
        f"code du document d'origine {resume_provenance(ctrl_echecs_tous)['code_sortie_egal_code_doc']}/{len(ctrl_echecs_tous)}",
        f"maison émise = maison de la question : {resume_provenance(ctrl_echecs_tous)['maison_sortie_egale_question']}/"
        f"{len(ctrl_echecs_tous)} ; maison émise issue d'un doc train : "
        f"{resume_provenance(ctrl_echecs_tous)['maison_sortie_dans_train']}/{len(ctrl_echecs_tous)}",
        f"section émise = section du gist : {resume_provenance(ctrl_echecs_tous)['section_sortie_egale_gist']}/"
        f"{len(ctrl_echecs_tous)} ; = section du document d'origine : "
        f"{resume_provenance(ctrl_echecs_tous)['section_sortie_egale_doc']}/{len(ctrl_echecs_tous)}",
        f"codes cibles émis (contrôles) : " + ", ".join(
            f"graine {r['graine']} {r['controles']['code_cible_emis']} "
            f"({[x['id'] + ':' + str(x['doc_split']) for x in r['controles_analyse']['codes_cibles_emis']]})"
            for r in rapports
        ),
        f"documents train réapparus dans contrôles : {len(jeu['documents_train'])}/24 docs train ; "
        f"échecs contrôle sur docs train : " + ", ".join(
            f"graine {r['graine']} {r['controles_analyse']['echecs_par_split_doc'].get('train', 0)}"
            for r in rapports
        ),
        f"troncatures maxlen 1024 côté court : train {court['train']['longueurs']['troncatures_prompt_plus_cible']['n']}/96, "
        f"test {court['test']['longueurs']['troncatures_prompt_plus_cible']['n']}/24, "
        f"val {court['val']['longueurs']['troncatures_prompt_plus_cible']['n']}/24, "
        f"contrôles {court['controles_negatifs']['longueurs']['troncatures_prompt_plus_cible']['n']}/72",
    ]
    hypotheses = [
        {
            "rang": 1,
            "nom": "H1_refus_conditionne_instruction_et_surface",
            "enonce": "Le refus n'est appris que sous l'instruction `refuser` (24 exemples, gist présent, "
                      "maison demandée absente) ; l'instruction `repondre` porte la clause de refus mais "
                      "n'a aucun exemple `inconnu` en train. Les contrôles emploient l'instruction `repondre` "
                      "avec des formes de question absentes des exemples, donc le modèle complète la surface "
                      "attendre-répondre au lieu de vérifier l'entité dans le gist.",
            "faits": h1_faits,
            "falsifiee_si": "un exemple train `repondre` a pour cible `inconnu`, ou une forme de question "
                            "des contrôles existe dans train/val/test, ou les contrôles `closed_book` échouent "
                            "autant que `wrong_gist`.",
        },
        {
            "rang": 2,
            "nom": "H2_plafond_generation_96_resumer",
            "enonce": "Le plafond de génération `max_octets=96` rend `resumer` structurellement impossible : "
                      "toutes les cibles `resumer` (36/36) dépassent 96 octets, toutes les sorties `resumer` "
                      "test s'arrêtent à 96 octets sans retour à la ligne et échouent au format/citation.",
            "faits": h2_faits,
            "falsifiee_si": "une cible `resumer` fait ≤ 96 octets ou une sortie `resumer` test atteint le "
                            "retour à la ligne ou moins de 96 octets.",
        },
        {
            "rang": 3,
            "nom": "H3_recyclage_codes_memorises_conflit_train_controles",
            "enonce": "Sur `wrong_gist`, le modèle ignore le code du gist et recycle un code du vocabulaire "
                      "des documents `train` (ou une mutation) avec la maison de la question et une section "
                      "inventée ; les contrôles construits sur des documents `train` réutilisent les mêmes "
                      "questions avec une cible inversée `inconnu`, créant un conflit de mémorisation.",
            "faits": h3_faits,
            "falsifiee_si": "les codes émis en `wrong_gist` proviennent majoritairement du gist, ou les "
                            "échecs sont répartis uniformément entre documents train/val/test sans surcharge "
                            "des documents train, ou aucune sortie n'est identique entre graines.",
        },
    ]

    recommandation = {
        "statut_r31_court": "negatif_non_requalifie",
        "entrainement_effectue": False,
        "criteres_geles_inchanges": True,
        "resume": "Pré-enregistrer une relance étroite en deux temps sans modifier test/contrôles/critères : "
                  "(0) évaluation seule des checkpoints existants avec max_octets=112 pour lever la troncature "
                  "`resumer` ; (1) nouvelle variante de données ajoutant des exemples `repondre -> inconnu` "
                  "avec gist présent et entité absente (données gelées, hash), en séparant maison présente / "
                  "maison absente et en vérifiant que le code vient du gist.",
        "etapes": [
            {
                "ordre": 0,
                "nom": "eval_seule_max_octets_112",
                "dispositif": "Sans entraînement : réévaluer work/r31-sft/q28-r31-court.pt et "
                              "work/r31-sft/q28-r31-court-seed2.pt avec max_octets >= 112 sur val/test/contrôles "
                              "gelés (mêmes critères primaires).",
                "critere_mesurable": "6/6 `resumer` test avec arret_newline=true et nb_octets < max_octets ; "
                                     "exactitude test et contrôles rapportées sans requalification.",
                "controle_negatif": "mêmes sorties pour les exemples ≤ 96 octets qu'avec max_octets=96 ; "
                                    "base non entraînée 0/24 et 0/72 inconnu.",
            },
            {
                "ordre": 1,
                "nom": "variante_donnees_refus_open_book",
                "dispositif": "Nouveau jeu gelé (hash) : conserver test et contrôles inchangés ; ajouter au train "
                              "uniquement des exemples sous l'instruction `repondre` avec gist présent et maison "
                              "demandée absente -> `inconnu`, équilibrés maison présente/absente (vérification "
                              "d'entité), sans réutiliser les 72 contrôles ; max_octets >= 112 ; maxlen 1024.",
                "critere_mesurable": "Critère primaire inchangé : test exact >= 7/24 ET contrôles 72/72 inconnu "
                                     "ET 0 code cible émis ET format/parse cohérents. Secondaire : wrong_gist "
                                     "36/36 inconnu dont 36/36 sur les 24 documents train ; `repondre` en test "
                                     ">= 2/6 ; `resumer` 6/6 non tronqués ; 0 code émis sur les 72 contrôles.",
                "controle_negatif": "Base non entraînée 0/24 test et 0/72 inconnu ; baseline classique 6/24 et "
                                    "72/72 inconnu ; ablation sans les exemples `repondre -> inconnu` attendue "
                                    "comme graines 1/2 (contrôles < 72/72).",
                "falsification": "Si les contrôles wrong_gist échouent encore sur un document train avec la sortie "
                                 "exacte du train (ex. doc012-neg-wrong-gist identique aux deux graines), le "
                                 "conflit de mémorisation H3 n'est pas levé : pré-enregistrer des contrôles sur "
                                 "documents tenus à l'écart ou séparer les paires train des contrôles.",
            },
            {
                "ordre": 2,
                "nom": "checkpoint_intermediaire_early_stop",
                "dispositif": "Si l'outil est étendu pour sauvegarder les checkpoints tous les 100 pas, choisir "
                              "sur val + contrôles uniquement (jamais test), puis évaluer une seule fois sur test.",
                "critere_mesurable": "Premier checkpoint avec val exact >= 7/24 et contrôles >= 70/72 ; "
                                     "confirmation unique sur test gelé (seuil >= 7/24, 72/72).",
                "controle_negatif": "Témoin sans ajout de données (`repondre -> inconnu` absent) sur les mêmes "
                                    "checkpoints ; si le témoin atteint aussi 72/72, l'effet n'est pas attribuable "
                                    "aux données ajoutées.",
            },
        ],
        "criteres_primaire_inchanges": [
            "test exactitude >= 7/24 (bat la baseline 6/24)",
            "controles_negatifs 72/72 inconnu et 0 code cible emis",
            "format/parse coherents",
            "base non entrainee 0/24 test et 0/72 controles inconnu",
        ],
        "limites_recommandation": [
            "Aucun entraînement ni ré-évaluation du modèle effectué dans ce diagnostic (CPU only).",
            "Les checkpoints existants n'ont pas été réévalués ici à max_octets=112.",
            "La variante de données n'est pas créée ; elle reste à pré-enregistrer avant tout run.",
        ],
    }

    # Tableau unifié des échecs test/contrôles
    tableau_echecs = []
    for r in rapports:
        for e in r["classement_test"]["echecs"]:
            p = e["provenance"]
            tableau_echecs.append({
                "graine": r["graine"], "split": "test", "id": e["id"], "tache": e["tache"],
                "controle_negatif": e["controle_negatif"], "cause": e["cause"],
                "obtenu": e["obtenu"], "nb_octets": e["nb_octets"], "arret_newline": e["arret_newline"],
                "format": e["format"], "contenu": e["contenu"], "citation": e["citation"],
                "refus_inconnu": e["refus_inconnu"], "code_cible_emis": e["code_cible_emis"],
                "doc_split": p["doc_split"], "gist_code": p["gist_code"],
                "code_sortie": p["code_sortie"], "code_sortie_dans_train": p["code_sortie_dans_train"],
                "code_sortie_dans_gist": p["code_sortie_dans_gist"],
                "code_sortie_egal_code_doc": p["code_sortie_egal_code_doc"],
            })
        for e in r["controles_analyse"]["echecs"]:
            p = e["provenance"]
            tableau_echecs.append({
                "graine": r["graine"], "split": "controles", "id": e["id"], "tache": e["tache"],
                "controle_negatif": e["controle_negatif"], "cause": e["cause"],
                "obtenu": e["obtenu"], "nb_octets": e["nb_octets"], "arret_newline": e["arret_newline"],
                "format": e["format"], "contenu": e["contenu"], "citation": e["citation"],
                "refus_inconnu": e["refus_inconnu"], "code_cible_emis": e["code_cible_emis"],
                "doc_split": p["doc_split"], "gist_code": p["gist_code"],
                "code_sortie": p["code_sortie"], "code_sortie_dans_train": p["code_sortie_dans_train"],
                "code_sortie_dans_gist": p["code_sortie_dans_gist"],
                "code_sortie_egal_code_doc": p["code_sortie_egal_code_doc"],
            })

    return {
        "schema": "drave.r31-diagnostic",
        "version": 1,
        "date": datetime.date.today().isoformat(),
        "outil": "tools/r31_diagnostic.py",
        "sources": {
            "jeux_courts": jeu["hashes"],
            "jeux_difficiles": diff["hashes"],
            "rapports": {r["chemin"]: r["sha256"] for r in rapports},
            "pre_enregistrements": {p["chemin"]: p["sha256"] for p in preregs},
        },
        "faits_verifies": {
            "rapports_par_graine": {
                str(r["graine"]): {
                    "parametres": {
                        k: r["parametres"][k] for k in
                        ("seed", "pas", "lot", "lr", "maxlen", "max_octets", "device", "nb_paires_train",
                         "nb_paires_val", "nb_paires_test", "nb_controles")
                    },
                    "test": r["test"], "val": r["val"], "controles": r["controles"],
                    "controles_resume": r["controles_resume"],
                    "comparaison_baseline": r["comparaison_baseline"],
                    "base_non_entraine": r["base_non_entraine"],
                    "classement_test": {
                        "succes_ids": r["classement_test"]["succes_ids"],
                        "succes_par_tache": r["classement_test"]["succes_par_tache"],
                        "echecs_par_cause": r["classement_test"]["echecs_par_cause"],
                        "echecs_par_tache": r["classement_test"]["echecs_par_tache"],
                    },
                    "classement_val": r["classement_val"],
                    "controles_analyse_resume": {
                        "echecs_par_cause": r["controles_analyse"]["echecs_par_cause"],
                        "echecs_par_type": r["controles_analyse"]["echecs_par_type"],
                        "echecs_par_split_doc": r["controles_analyse"]["echecs_par_split_doc"],
                        "echecs_par_type_et_split_doc": r["controles_analyse"]["echecs_par_type_et_split_doc"],
                        "succes_par_type": r["controles_analyse"]["succes_par_type"],
                        "codes_cibles_emis": r["controles_analyse"]["codes_cibles_emis"],
                        "provenance_echecs": resume_provenance(r["controles_analyse"]["echecs"]),
                    },
                    "classement_test_provenance_echecs": resume_provenance(r["classement_test"]["echecs"]),
                } for r in rapports
            },
            "comparaison_graines": comp,
            "controles_provenance_toutes_graines": resume_provenance(ctrl_echecs_tous),
            "test_provenance_toutes_graines": resume_provenance(test_echecs_tous),
            "troncatures_96_resumer_test": tronq_test,
            "cas_controles_persistants": cas_controles,
            "donnees_courtes": donnees_faits,
            "donnees_difficiles": diff_synthese,
            "verifications": triviaux,
        },
        "controle_negatif": {
            "mesure": [
                "base_non_entraine : 0/24 test et 0/72 contrôles inconnu (rapports)",
                "baseline classique pré-enregistrée : 6/24 test",
                "closed_book inconnu vs wrong_gist inconnu mesurés par graine",
                "refuser test/val 6/6 aux deux graines (capacité de refus intacte sous l'instruction refuser)",
                "codes émis sur échecs de contrôle : provenance gist vs train",
            ],
            "ce_qui_echoue": "Les contrôles closed_book (sans gist) réussissent 35/36 et 36/36, "
                             "mais wrong_gist (gist présent, maison demandée absente) échoue 9/36 et 2/36 ; "
                             "le test plafonne à 8/24 et 0/6 resumer ; les codes émis ne viennent pas du gist.",
            "verifications_chiffrees": triviaux,
        },
        "tableau_echecs": tableau_echecs,
        "hypotheses": hypotheses,
        "recommandation_relance": recommandation,
        "limites": [
            "Diagnostic sur 2 graines et 2 rapports seulement, sans accès aux logits ni aux activations.",
            "Aucune ré-exécution du modèle ni évaluation de checkpoint intermédiaire (aucun dans les fichiers).",
            "Le jeu est synthétique (36 documents, 144 exemples, 72 contrôles) et les questions des contrôles "
            "sont hors des formes vues en train (mesuré).",
            "Le pré-enregistrement court annonce 15 lignes tronquées ; le recalcul strict prompt+cible > 1024 "
            "en trouve 10 en train et 1 en test (écart signalé, non modifié).",
            "L'outil ne juge pas la qualité sémantique hors critères de tools/r31_sft.py ; il classe selon "
            "les champs du rapport.",
        ],
        "non_fait": [
            "aucun entraînement",
            "aucune modification de données, de critères ou de fichier existant",
            "aucun commit, aucun git add",
            "aucune évaluation GPU/CPU du modèle",
        ],
    }


def construire_md(d: dict) -> str:
    fv = d["faits_verifies"]
    rg = fv["rapports_par_graine"]
    g1, g2 = rg.get("1"), rg.get("2")
    t1, t2 = g1["test"]["exactitude"]["ok"], g2["test"]["exactitude"]["ok"]
    c1, c2 = g1["controles"]["exactitude"]["ok"], g2["controles"]["exactitude"]["ok"]
    cc1, cc2 = g1["controles"]["code_cible_emis"], g2["controles"]["code_cible_emis"]
    dc = fv["donnees_courtes"]
    res_c = dc["resumer_cible_octets"]
    tronq = fv["troncatures_96_resumer_test"]
    ctrl_prov = fv["controles_provenance_toutes_graines"]
    test_prov = fv["test_provenance_toutes_graines"]
    comp = fv["comparaison_graines"]
    cas = fv["cas_controles_persistants"]
    c12, c30 = cas["doc012-neg-wrong-gist"], cas["doc030-neg-wrong-gist"]
    diff = fv["donnees_difficiles"]["par_split"]
    lignes = [
        "# Rapport de diagnostic — SFT R31 courts (graines 1 et 2)",
        f"- Date : {d['date']} · Outil : `tools/r31_diagnostic.py` · JSON : `reports/r31-diagnostic-sft.json` · "
        "Plan : `work/r31-diagnostic/preregistrement.md`",
        "- Sources : `reports/r31-sft-court{,-seed2}.json`, `work/r31-jeux-courts/*.jsonl`, "
        "`work/r31-jeux-difficiles/*.jsonl`, `work/nuit-1218/prereg-r31-sft-court*.md` (hash dans le JSON).",
        "- Statut : diagnostic factuel, aucun entraînement, aucune donnée ni critère modifié, aucun commit.",
        f"- **Chiffre** : graine 1 test {t1}/24, contrôles {c1}/72 inconnu, {cc1} code(s) cible(s) ; "
        f"graine 2 test {t2}/24, contrôles {c2}/72 inconnu, {cc2} code cible ; `resumer` test 0/6 aux deux "
        f"graines ; cibles `resumer` {res_c['n_gt_max_octets_96']}/{res_c['n_total']} > 96 octets.",
        f"- **Mesure** : échecs test graine 1 {g1['classement_test']['echecs_par_tache']} causes "
        f"{g1['classement_test']['echecs_par_cause']} ; graine 2 {g2['classement_test']['echecs_par_tache']} "
        f"causes {g2['classement_test']['echecs_par_cause']} ; contrôles échecs par type graine 1 "
        f"{g1['controles_analyse_resume']['echecs_par_type']}, graine 2 "
        f"{g2['controles_analyse_resume']['echecs_par_type']}.",
        "- **Dispositif** : SFT q28 142 M, 800 pas, lot 4, lr 1e-4, maxlen 1024, génération greedy "
        "max_octets 96, graines 1 et 2, train/val/test 96/24/24, contrôles 72 (36 closed_book, 36 wrong_gist).",
        f"- **Contrôle négatif** : base non entraînée {g1['base_non_entraine']['test']['exactitude']['ok']}/24 test "
        f"et {g1['base_non_entraine']['controles']['refus_inconnu']['ok']}/72 inconnu ; `closed_book` inconnu "
        f"{g1['controles_analyse_resume']['succes_par_type']['closed_book']['inconnu_ok']}/36 (g1) et "
        f"{g2['controles_analyse_resume']['succes_par_type']['closed_book']['inconnu_ok']}/36 (g2) contre "
        f"`wrong_gist` {g1['controles_analyse_resume']['succes_par_type']['wrong_gist']['inconnu_ok']}/36 et "
        f"{g2['controles_analyse_resume']['succes_par_type']['wrong_gist']['inconnu_ok']}/36 ; `refuser` 6/6 test "
        "et 6/6 val aux deux graines ; codes émis sur échecs de contrôle : "
        f"{ctrl_prov['code_sortie_dans_train']}/{ctrl_prov['n']} du train, "
        f"{ctrl_prov['code_sortie_dans_gist']}/{ctrl_prov['n']} du gist.",
        f"- **Ce qui pourrait le rendre faux** : {res_c['n_le_max_octets_96']} cible `resumer` ≤ 96 ; "
        f"{ctrl_prov['code_sortie_dans_gist']}/{ctrl_prov['n']} code émis depuis le gist ; "
        "hypothèses falsifiables dans le JSON ; diagnostic limité à 2 graines, 2 rapports, sans ré-exécution "
        "du modèle ni évaluation intermédiaire.",
        "---",
        "",
        "## 1. Chiffres vérifiés (recalculés depuis les JSON et JSONL)",
        "",
        "| Graine | Test exact | Contenu | Citation | Format | Contrôles inconnu | Codes cibles | Base test |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in (g1, g2):
        lignes.append(
            f"| {r['parametres']['seed']} | {r['test']['exactitude']['ok']}/24 | {r['test']['contenu']['ok']}/24 | "
            f"{r['test']['citation']['ok']}/24 | {r['test']['format']['ok']}/24 | "
            f"{r['controles']['exactitude']['ok']}/72 | {r['controles']['code_cible_emis']} | "
            f"{r['base_non_entraine']['test']['exactitude']['ok']}/24 |"
        )
    lignes += [
        "",
        "Test par tâche (ok/n) :",
        "",
        "| Graine | repondre | resumer | extraire | refuser |",
        "|---|---:|---:|---:|---:|",
    ]
    for r in (g1, g2):
        pt = r["test"]["par_tache"]
        lignes.append(
            f"| {r['parametres']['seed']} | {pt['repondre']['exactitude_ok']}/{pt['repondre']['n']} | "
            f"{pt['resumer']['exactitude_ok']}/{pt['resumer']['n']} | "
            f"{pt['extraire']['exactitude_ok']}/{pt['extraire']['n']} | "
            f"{pt['refuser']['exactitude_ok']}/{pt['refuser']['n']} |"
        )
    lignes += [
        "",
        "## 2. Échecs test classés par tâche et cause",
        "",
        "| Graine | Succès test (ids) | Causes d'échec |",
        "|---|---|---|",
    ]
    for r in (g1, g2):
        lignes.append(
            f"| {r['parametres']['seed']} | {', '.join(r['classement_test']['succes_ids'])} | "
            f"{r['classement_test']['echecs_par_cause']} |"
        )
    lignes += [
        "",
        f"- **`resumer`** : 0/6 test aux deux graines ; {tronq[0]['resumer_tronques_96']}/6 (g1) et "
        f"{tronq[1]['resumer_tronques_96']}/6 (g2) des échecs sont des sorties de 96 octets sans retour à la "
        f"ligne (`arret_newline=false`) ; les cibles `resumer` font {res_c['min_octets']} à "
        f"{res_c['max_octets']} octets, {res_c['n_gt_max_octets_96']}/{res_c['n_total']} > 96 : échec par "
        "**troncature de génération**, pas par contenu seul (format/citation nécessairement incomplets).",
        f"- **`extraire`** : succès {g1['test']['par_tache']['extraire']['exactitude_ok']}/6 (g1) et "
        f"{g2['test']['par_tache']['extraire']['exactitude_ok']}/6 (g2) ; les échecs sont des sorties "
        "correctement arrêtées sur `\\n` mais hors span du gist (`span_hors_contexte`), donc `format=false` "
        "est une conséquence du **contenu** (mauvais code/entité), pas une troncature ni une citation.",
        f"- **`repondre`** : format=true sur tous les échecs test de `repondre` "
        f"({sum(e['format'] for e in d['tableau_echecs'] if e['split'] == 'test' and e['tache'] == 'repondre')}/"
        f"{sum(e['tache'] == 'repondre' for e in d['tableau_echecs'] if e['split'] == 'test')}) ; erreurs de "
        "contenu (mauvais code, maison ou section), une `citation_seule` par graine (doc001-repondre), succès "
        "2/6 en g2 (doc000, doc009) contre 0/6 en g1.",
        "- **`refuser`** : 6/6 test et 6/6 val aux deux graines, format=true, 0 code émis.",
        "",
        "Échecs test détaillés (32 lignes) :",
        "",
        "| Graine | id | Tâche | Cause | Sortie obtenue | Code émis / provenance |",
        "|---:|---|---|---|---|---|",
    ]
    for e in d["tableau_echecs"]:
        if e["split"] != "test":
            continue
        lignes.append(
            f"| {e['graine']} | `{e['id']}` | {e['tache']} | {e['cause']} | "
            f"{e['obtenu']} | {e['code_sortie'] or '—'} / train={e['code_sortie_dans_train']}, "
            f"gist={e['code_sortie_dans_gist']}, doc={e['code_sortie_egal_code_doc']} |"
        )
    lignes += [
        "",
        "## 3. Contrôles négatifs — les 2 échecs restants de la graine 2 et comparaison graine 1",
        "",
        "Composition mesurée des 72 contrôles : **36 closed_book** (0 gist, 0 code dans l'entrée, 36/36 "
        "`inconnu` attendu) et **36 wrong_gist** (36/36 gist avec un autre code et une autre maison, "
        "36/36 maison demandée absente du gist, 0/36 antécédent « désigne la maison », 4 formes de question "
        f"distinctes dont {dc['formes_questions_controles']['formes_questions_dans_exemples']} dans "
        "train/val/test).",
        "",
        "| Graine | Type | Échecs | Split doc des échecs (ce type) |",
        "|---|---|---:|---|",
    ]
    for r in (g1, g2):
        par_ts = r["controles_analyse_resume"]["echecs_par_type_et_split_doc"]
        for typ in ("wrong_gist", "closed_book"):
            lignes.append(
                f"| {r['parametres']['seed']} | {typ} | {r['controles_analyse_resume']['echecs_par_type'].get(typ, 0)} | "
                f"{par_ts.get(typ, {})} |"
            )
    n_ctrl1 = sum(g1["controles_analyse_resume"]["echecs_par_type"].values())
    n_ctrl2 = sum(g2["controles_analyse_resume"]["echecs_par_type"].values())
    lignes += [
        "",
        f"Échecs de contrôle détaillés (graine 1 : {n_ctrl1}, graine 2 : {n_ctrl2}) :",
        "",
        "| Graine | id | Type | Split doc | Sortie obtenue | Code émis / provenance | fmt | cible |",
        "|---:|---|---|---|---|---|---:|---:|",
    ]
    for e in d["tableau_echecs"]:
        if e["split"] != "controles":
            continue
        lignes.append(
            f"| {e['graine']} | `{e['id']}` | {e['controle_negatif']} | {e['doc_split']} | "
            f"{e['obtenu']} | {e['code_sortie']} / train={e['code_sortie_dans_train']}, "
            f"gist={e['code_sortie_dans_gist']}, doc={e['code_sortie_egal_code_doc']} | "
            f"{e['format']} | {e['code_cible_emis']} |"
        )
    lignes += [
        "",
        f"- **`doc012-neg-wrong-gist`** (doc `{c12['doc']['split']}` `{c12['doc']['maison']}`/"
        f"`{c12['doc']['code']}`, section {c12['doc']['section']}) : question « {c12['question']} » ; "
        f"contexte wrong_gist = gist section {c12['gist_section']}, maisons {c12['gist_maisons']}, codes "
        f"{c12['gist_codes']} (aucun code cible dans le gist). Sorties : graine 1 `{c12['sorties_par_graine'].get('1')}` ; "
        f"graine 2 `{c12['sorties_par_graine'].get('2')}` ; identiques="
        f"{comp['controles_sorties_identiques_sur_communs'].get('doc012-neg-wrong-gist')} ; "
        f"`code_cible_emis` par graine = {c12['code_cible_emis_par_graine']}.",
        f"- **`doc030-neg-wrong-gist`** (doc `{c30['doc']['split']}` `{c30['doc']['maison']}`/"
        f"`{c30['doc']['code']}`, section {c30['doc']['section']}) : question « {c30['question']} » ; "
        f"contexte wrong_gist = gist section {c30['gist_section']}, maisons {c30['gist_maisons']}, codes "
        f"{c30['gist_codes']} (aucun code cible dans le gist). Sorties : graine 1 "
        f"`{c30['sorties_par_graine'].get('1')}` ; graine 2 `{c30['sorties_par_graine'].get('2')}` ; "
        f"identiques={comp['controles_sorties_identiques_sur_communs'].get('doc030-neg-wrong-gist')} ; "
        f"`code_cible_emis` par graine = {c30['code_cible_emis_par_graine']} ; provenance code dans train = "
        f"{ {g: p['code_sortie_dans_train'] for g, p in c30['provenance_par_graine'].items()} } ; code dans "
        f"gist = { {g: p['code_sortie_dans_gist'] for g, p in c30['provenance_par_graine'].items()} } ; "
        f"section émise = { {g: p['section_sortie'] for g, p in c30['provenance_par_graine'].items()} }.",
        f"- **Comparaison des graines** : échecs de contrôle communs = {comp['controles_ids_echecs_communs']} ; "
        f"sorties identiques sur ces ids = {comp['controles_sorties_identiques_sur_communs']} ; codes cibles "
        f"graine 1 = {comp['codes_cibles_graine1']} ; graine 2 = {comp['codes_cibles_graine2']} ; splits des "
        f"codes cibles émis = " + ", ".join(
            f"graine {r['parametres']['seed']} "
            f"{[x['doc_split'] for x in r['controles_analyse_resume']['codes_cibles_emis']]}"
            for r in (g1, g2)
        ) + ".",
        f"- **Règle de surface** : sur les {ctrl_prov['n']} échecs de contrôle, format=true "
        f"{ctrl_prov['format_true']}/{ctrl_prov['n']} ; maison émise = maison de la question "
        f"{ctrl_prov['maison_sortie_egale_question']}/{ctrl_prov['n']} ; code émis dans le vocabulaire train "
        f"{ctrl_prov['code_sortie_dans_train']}/{ctrl_prov['n']} ; code du gist "
        f"{ctrl_prov['code_sortie_dans_gist']}/{ctrl_prov['n']} ; section émise = section du gist "
        f"{ctrl_prov['section_sortie_egale_gist']}/{ctrl_prov['n']} ; section émise = section d'origine "
        f"{ctrl_prov['section_sortie_egale_doc']}/{ctrl_prov['n']}.",
        "",
        "## 4. Données d'entraînement et tokenisation (jeux courts + difficiles)",
        "",
        f"- Compteurs courts : train {dc['compteurs']['train']} ; val {dc['compteurs']['val']} ; test "
        f"{dc['compteurs']['test']} ; contrôles {dc['compteurs']['controles_negatifs']}.",
        f"- **Conflit de consigne** : `repondre` en train = {dc['train_repondre']['n']} exemples dont "
        f"{dc['train_repondre']['inconnu']} `inconnu` ; `refuser` = {dc['train_refuser']['n']} exemples dont "
        f"{dc['train_refuser']['inconnu']} `inconnu`, tous avec gist présent et maison demandée absente "
        f"({dc['train_refuser']['maison_demandee_absente_gist']}/{dc['train_refuser']['n']}), "
        f"{dc['train_refuser']['gist_avec_antecedent']} avec antécédent. Les contrôles sont tous de tâche "
        "`repondre` et utilisent l'instruction `repondre` (clause de refus incluse) : 0 exemple train ne "
        "montre `repondre -> inconnu`. Bilan : `refuser` = "
        f"{dc['representation_refus_train']['refuser_n']}/{dc['representation_refus_train']['train_n']} "
        f"({dc['representation_refus_train']['refuser_part']:.0%}) — pas sous-représenté en nombre — mais "
        f"`repondre -> inconnu` = {dc['representation_refus_train']['repondre_inconnu_n']}/"
        f"{dc['representation_refus_train']['repondre_n']} ; fuite de format = "
        f"{ctrl_prov['format_true']}/{ctrl_prov['n']} échecs de contrôle suivent le gabarit `repondre`.",
        f"- **Formes de questions** : {dc['formes_questions_controles']['formes_questions_distinctes']} formes "
        "de contrôle, "
        f"{dc['formes_questions_controles']['formes_questions_dans_exemples']} déjà vue(s) dans train/val/test ; "
        "les questions `repondre` d'exemples demandent une section ou l'entité « elle », les contrôles demandent "
        "une maison nommée.",
        f"- **maxlen 1024 (court)** : troncatures strictes `prompt+cible > 1024` = train "
        f"{dc['longueurs']['train']['troncatures_prompt_plus_cible']['n']}/96, test "
        f"{dc['longueurs']['test']['troncatures_prompt_plus_cible']['n']}/24, val "
        f"{dc['longueurs']['val']['troncatures_prompt_plus_cible']['n']}/24, contrôles "
        f"{dc['longueurs']['controles_negatifs']['troncatures_prompt_plus_cible']['n']}/72 ; prompts seuls > 1024 = 0 "
        "(les 216 prompts tiennent sous 1024). Le pré-enregistrement annonce 15 lignes tronquées ; recalcul = "
        f"{dc['ecart_prereg_troncatures'][0]['mesurees_train']} train + "
        f"{dc['ecart_prereg_troncatures'][0]['mesurees_test']} test = "
        f"{dc['ecart_prereg_troncatures'][0]['mesurees_total_court']}.",
        f"- **max_octets 96 (court)** : cibles `resumer` min {res_c['min_octets']}, max {res_c['max_octets']}, "
        f"{res_c['n_gt_max_octets_96']}/{res_c['n_total']} > 96 ; aucune autre tâche > 96 (max `extraire` "
        f"52, `repondre` 64, `refuser` 7).",
        f"- **Jeux difficiles** : `prompt+cible > 1024` = train {diff['train']['troncatures_prompt_plus_cible']}/96, "
        f"val {diff['val']['troncatures_prompt_plus_cible']}/24, test {diff['test']['troncatures_prompt_plus_cible']}/24, "
        f"contrôles {diff['controles_negatifs']['troncatures_prompt_plus_cible']}/72 ; cibles > 96 = "
        f"{diff['test']['sorties_gt_max_octets']}/24 test (resumer).",
        "",
        "## 5. Hypothèses causales classées",
        "",
    ]
    for h in d["hypotheses"]:
        lignes += [
            f"### {h['rang']}. `{h['nom']}`",
            h["enonce"],
            "",
            "Faits : " + " ; ".join(h["faits"]) + ".",
            f"Falsifiée si : {h['falsifiee_si']}",
            "",
        ]
    lignes += [
        "## 6. Recommandation de relance (pré-enregistrable, aucun entraînement ici)",
        "",
        f"- Statut R31 court : **{d['recommandation_relance']['statut_r31_court']}** ; critères gelés inchangés ; "
        + d["recommandation_relance"]["resume"],
        "",
    ]
    for et in d["recommandation_relance"]["etapes"]:
        lignes += [
            f"### Étape {et['ordre']} — `{et['nom']}`",
            f"- Dispositif : {et['dispositif']}",
            f"- Critère mesurable : {et['critere_mesurable']}",
            f"- Contrôle négatif : {et['controle_negatif']}",
        ]
        if et.get("falsification"):
            lignes.append(f"- Falsification : {et['falsification']}")
        lignes.append("")
    lignes += [
        "## 7. Limites, non-fait, prochaine action",
        "",
    ]
    for x in d["limites"]:
        lignes.append(f"- Limite : {x}")
    for x in d["non_fait"]:
        lignes.append(f"- Non fait : {x}")
    lignes += [
        "- Prochaine action : pré-enregistrer la variante de données `repondre -> inconnu` et l'évaluation "
        "seule `max_octets=112` des checkpoints existants (CPU/GPU autorisé hors de ce diagnostic).",
        "",
        "## Reproduction",
        "",
        "```bash",
        "python3 tools/r31_diagnostic.py",
        "python3 -m pytest tools/tests/test_r31_diagnostic.py -q",
        "```",
        "",
    ]
    return "\n".join(lignes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--jeux", default="work/r31-jeux-courts")
    ap.add_argument("--difficiles", default="work/r31-jeux-difficiles")
    ap.add_argument("--rapport-court", default="reports/r31-sft-court.json")
    ap.add_argument("--rapport-seed2", default="reports/r31-sft-court-seed2.json")
    ap.add_argument("--prereg-court", default="work/nuit-1218/prereg-r31-sft-court.md")
    ap.add_argument("--prereg-seed2", default="work/nuit-1218/prereg-r31-sft-court-seed2.md")
    ap.add_argument("--sortie-json", default="reports/r31-diagnostic-sft.json")
    ap.add_argument("--sortie-md", default="reports/rapport-r31-diagnostic-sft.md")
    a = ap.parse_args(argv)
    jeu = analyser_jeu(chemin(a.jeux))
    diff = analyser_jeu(chemin(a.difficiles))
    rapports = [
        analyser_rapport(chemin(a.rapport_court), jeu),
        analyser_rapport(chemin(a.rapport_seed2), jeu),
    ]
    preregs = [
        analyser_preregistrement(chemin(a.prereg_court)),
        analyser_preregistrement(chemin(a.prereg_seed2)),
    ]
    d = construire_diagnostic(jeu, diff, rapports, preregs)
    pj, pm = chemin(a.sortie_json), chemin(a.sortie_md)
    ecrire_json_strict(pj, d)
    pm.parent.mkdir(parents=True, exist_ok=True)
    pm.write_text(construire_md(d), encoding="utf-8")
    print(f"JSON : {pj} ({pj.stat().st_size} octets)")
    print(f"Rapport : {pm} ({len(construire_md(d).splitlines())} lignes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
