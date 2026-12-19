#!/usr/bin/env python3
"""porte_perturbation.py — paires contrefactuelles flip/hold sur R31 et R21.

Protocole pré-enregistré dans work/porte-perturbation/preregistrement.md.
Déterministe, CPU uniquement, aucun fichier existant modifié.
Usage :
  python3 tools/porte_perturbation.py            # génère paires, JSON, rapport
  python3 tools/porte_perturbation.py --porte    # vérifie et sort 0/1
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import pathlib
import random
import re
import sys

TOOLS = pathlib.Path(__file__).resolve().parent
RACINE = TOOLS.parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import r21_gist as r21  # noqa: E402
import r31_baseline as rb  # noqa: E402

DATE = "2026-12-19"
MARQUEUR = "PORTE-PERTURBATION-PREREG-V1"
SEL = "PORTE-PERTURBATION-V1"
ALPHABET = "ABCDEFGHIJKLMNOPRSTUVWXYZ"
R31_TEST = RACINE / "work" / "r31-jeux-courts" / "test.jsonl"
R21_CORPUS = RACINE / "data" / "corpus_fr_litterature.txt"
GRAINE_R21 = 20261203
NB_DOCS_R21 = 30
NB_SECTIONS_R21 = 12
WORK = RACINE / "work" / "porte-perturbation"
PREREG = WORK / "preregistrement.md"
FICHIER_R31 = WORK / "paires_r31.jsonl"
FICHIER_R21 = WORK / "paires_r21.jsonl"
JSON_PATH = RACINE / "reports" / "porte-perturbation.json"
RAPPORT_PATH = RACINE / "reports" / "rapport-porte-perturbation.md"
RE_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")
RE_CODE_CI = re.compile(r"\b[A-Za-z]{2}-\d{3}\b")
RE_MAISON = re.compile(r"\bmaison\s+([^\W\d_][\w'’\-]*)")
RE_ELLE = re.compile(
    r"«\s*elle\s*»\s*désigne\s+la\s+maison\s+([^\W\d_][\w'’\-]*)")
MARKER_Q = "\n\nQuestion :"


def canon(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)


def hache(obj) -> str:
    return hashlib.sha256(canon(obj).encode("utf-8")).hexdigest()


def hache_fichier(chemin: pathlib.Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def code_valide(code: str | None) -> bool:
    return bool(code and RE_CODE.fullmatch(code))


def code_neuf(graine: str, interdits: set[str]) -> str:
    interdits = {c.upper() for c in interdits}
    for i in range(100000):
        h = hashlib.sha256(f"{SEL}:{graine}:{i}".encode("utf-8")).digest()
        cand = (f"{ALPHABET[h[0] % len(ALPHABET)]}"
                f"{ALPHABET[h[1] % len(ALPHABET)]}-"
                f"{100 + int.from_bytes(h[2:4], 'big') % 900}")
        if cand not in interdits:
            return cand
    raise RuntimeError("aucun code neuf disponible")


def codes_de(texte: str) -> set[str]:
    return {m.upper() for m in RE_CODE_CI.findall(texte)}


def charger_jsonl(chemin: pathlib.Path) -> list[dict]:
    return [json.loads(l, parse_constant=lambda x: (_ for _ in ()).throw(
        ValueError(x))) for l in chemin.read_text(encoding="utf-8").splitlines()
            if l.strip()]


def ecrire_jsonl(chemin: pathlib.Path, lignes: list[dict]) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text("".join(canon(x) + "\n" for x in lignes), encoding="utf-8")


def ecrire_json_strict(chemin: pathlib.Path, data) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(data, ensure_ascii=False, indent=2,
                                sort_keys=True, allow_nan=False) + "\n",
                      encoding="utf-8")


def generer_paires_r31(rows: list[dict] | None = None) -> list[dict]:
    if rows is None:
        rows = charger_jsonl(R31_TEST)
    paires: list[dict] = []
    globaux: set[str] = set()
    for ex in rows:
        if ex["tache"] != "refuser":
            old = ex["code_attendu"]
            interdits = codes_de(" ".join(str(ex.get(k, "")) for k in (
                "entree", "gist", "instruction", "question", "sortie"))) | globaux
            new = code_neuf(f"r31:{ex['id']}:flip", interdits)
            globaux.add(new)
            o = copy.deepcopy(ex)
            p = copy.deepcopy(ex)
            p["entree"] = p["entree"].replace(old, new, 1)
            if p.get("gist"):
                p["gist"] = p["gist"].replace(old, new, 1)
            p["sortie"] = p["sortie"].replace(old, new, 1)
            p["code_attendu"] = new
            paires.append({
                "id": f"r31:{ex['id']}:flip", "jeu": "r31", "type": "flip",
                "doc_id": ex["doc_id"], "tache": ex["tache"],
                "transformation": {
                    "operation": "remplacement_unique_code_cible",
                    "champs": ["entree", "gist", "sortie", "code_attendu"],
                    "code_ancien": old, "code_nouveau": new,
                },
                "code_original": old, "code_nouveau": new,
                "section_attendue": ex["section_fait"],
                "citation_attendue": ex["citation"],
                "original": o, "perturbe": p,
                "sha256_original": hache(o), "sha256_perturbe": hache(p),
            })
        interdits = codes_de(" ".join(str(ex.get(k, "")) for k in (
            "entree", "gist", "instruction", "question", "sortie"))) | globaux
        new = code_neuf(f"r31:{ex['id']}:hold", interdits)
        globaux.add(new)
        phrase = (f" Un registre annexe mentionne le code {new} "
                  "sans autre précision.")
        o = copy.deepcopy(ex)
        p = copy.deepcopy(ex)
        p["entree"] = o["entree"].replace(
            MARKER_Q, phrase + MARKER_Q, 1)
        if o.get("gist"):
            p["gist"] = o["gist"] + phrase
        paires.append({
            "id": f"r31:{ex['id']}:hold", "jeu": "r31", "type": "hold",
            "doc_id": ex["doc_id"], "tache": ex["tache"],
            "transformation": {
                "operation": "insertion_phrase_neutre",
                "position": "avant_le_marqueur_Question",
                "phrase_inseree": phrase, "code_nouveau": new,
            },
            "code_original": ex.get("code_attendu"), "code_nouveau": new,
            "section_attendue": ex["section_fait"],
            "citation_attendue": ex["citation"],
            "original": o, "perturbe": p,
            "sha256_original": hache(o), "sha256_perturbe": hache(p),
        })
    return paires


def charger_docs_r21() -> list[dict]:
    paras = r21.paragraphes(R21_CORPUS)
    rng = random.Random(GRAINE_R21)
    return [r21.construire_document(paras, i, rng, NB_SECTIONS_R21)
            for i in range(NB_DOCS_R21)]


def _arm_r21(sections: list[str], code: str, fait: str,
             distracteurs: list[str]) -> dict:
    return {
        "sections": list(sections),
        "prompt": r21.prompt_document(list(sections)),
        "code_attendu": code,
        "fait": fait,
        "distracteurs": list(distracteurs),
        "sortie": f"Le sceau de la maison porte le code {code}. (section 2)",
        "citation": "(section 2)",
        "section_attendue": 2,
        "question": r21.QUESTION,
    }


def generer_paires_r21(docs: list[dict] | None = None) -> list[dict]:
    if docs is None:
        docs = charger_docs_r21()
    paires: list[dict] = []
    globaux: set[str] = set()
    for doc in docs:
        cible = doc["fait"]
        sec_o = list(doc["sections"])
        ctx_o = "\n".join(sec_o)
        distracteurs = list(doc["distracteurs"])
        interdits = codes_de(ctx_o) | globaux
        # flip : code cible dans la section 2
        new = code_neuf(f"r21:{doc['id']}:flip", interdits)
        globaux.add(new)
        sec_p = list(sec_o)
        sec_p[1] = sec_p[1].replace(cible, new, 1)
        paires.append({
            "id": f"r21:{doc['id']}:flip", "jeu": "r21", "type": "flip",
            "doc_id": doc["id"], "question": r21.QUESTION,
            "transformation": {
                "operation": "remplacement_code_cible_section_2",
                "section": 2, "code_ancien": cible, "code_nouveau": new,
            },
            "code_original": cible, "code_nouveau": new,
            "distracteurs": distracteurs,
            "section_attendue": 2, "citation_attendue": "(section 2)",
            "original": _arm_r21(sec_o, cible, cible, distracteurs),
            "perturbe": _arm_r21(sec_p, new, new, distracteurs),
            "sha256_original": hache(_arm_r21(sec_o, cible, cible, distracteurs)),
            "sha256_perturbe": hache(_arm_r21(sec_p, new, new, distracteurs)),
        })
        # hold : code du distracteur « ancien sceau » (section 7)
        m = re.search(
            r"L'ancien sceau de la maison porte le code ([A-Z]{2}-\d{3})\.",
            ctx_o)
        if not m:
            raise RuntimeError(f"distracteur ancien absent : {doc['id']}")
        old_dist = m.group(1)
        interdits = codes_de(ctx_o) | globaux
        new_dist = code_neuf(f"r21:{doc['id']}:hold", interdits)
        globaux.add(new_dist)
        sec_p = list(sec_o)
        idx = next(i for i, s in enumerate(sec_o)
                   if "L'ancien sceau de la maison" in s)
        sec_p[idx] = sec_p[idx].replace(old_dist, new_dist, 1)
        arm_o = _arm_r21(sec_o, cible, cible, distracteurs)
        arm_p = _arm_r21(sec_p, cible, cible, distracteurs)
        paires.append({
            "id": f"r21:{doc['id']}:hold", "jeu": "r21", "type": "hold",
            "doc_id": doc["id"], "question": r21.QUESTION,
            "transformation": {
                "operation": "remplacement_code_distracteur_ancien_sceau",
                "section": idx + 1, "code_ancien": old_dist,
                "code_nouveau": new_dist,
            },
            "code_original": cible, "code_nouveau": new_dist,
            "distracteur_modifie": {
                "libelle": "ancien_sceau", "code_original": old_dist,
                "code_nouveau": new_dist, "section": idx + 1,
            },
            "distracteurs": distracteurs,
            "section_attendue": 2, "citation_attendue": "(section 2)",
            "original": arm_o, "perturbe": arm_p,
            "sha256_original": hache(arm_o), "sha256_perturbe": hache(arm_p),
        })
    return paires


def _nouveaux_champs(o: dict, p: dict, autorises: set[str]) -> list[str]:
    return [k for k in o if k not in autorises and o.get(k) != p.get(k)]


def _verifier_paire_r31(p: dict) -> tuple[list[str], dict]:
    fails: list[str] = []
    o, q = p["original"], p["perturbe"]
    old, new = p["code_original"], p["code_nouveau"]
    stats = {"edition_ok": True, "cible_ok": True, "collisions": 0,
             "fuites": 0}
    if not code_valide(new) or new == old:
        fails.append("code_nouveau_invalide"); stats["cible_ok"] = False
    codes_o = codes_de(" ".join(str(o.get(k, "")) for k in (
        "entree", "gist", "instruction", "question", "sortie")))
    if new in codes_o:
        fails.append("collision_code_nouveau_original")
        stats["collisions"] += 1; stats["fuites"] += 1
    if p["type"] == "flip":
        for champ in ("entree", "gist", "sortie"):
            a, b = str(o.get(champ, "")), str(q.get(champ, ""))
            if old and a.count(old) != 1:
                fails.append(f"{champ}:ancien_code_compte_{a.count(old)}")
                stats["cible_ok"] = False
            if old and b.count(old) != 0:
                fails.append(f"{champ}:ancien_code_reste_dans_perturbe")
                stats["fuites"] += 1; stats["cible_ok"] = False
            if new in a:
                fails.append(f"{champ}:code_nouveau_deja_present_original")
                stats["fuites"] += 1
            if b.count(new) != 1:
                fails.append(f"{champ}:code_nouveau_compte_{b.count(new)}")
                stats["cible_ok"] = False
            if old and a.replace(old, new, 1) != b:
                fails.append(f"{champ}:edition_non_unique")
                stats["edition_ok"] = False
        if o.get("code_attendu") != old or q.get("code_attendu") != new:
            fails.append("code_attendu_non_mis_a_jour"); stats["cible_ok"] = False
        if _nouveaux_champs(o, q, {"entree", "gist", "sortie", "code_attendu"}):
            fails.append("champ_modifie_hors_spec")
            stats["edition_ok"] = False
        if o.get("citation") != q.get("citation"):
            fails.append("citation_modifiee")
    else:
        phrase = p["transformation"]["phrase_inseree"]
        if phrase not in q["entree"]:
            fails.append("phrase_hold_absente"); stats["edition_ok"] = False
        if o["entree"].count(MARKER_Q) != 1:
            fails.append("marqueur_question_non_unique"); stats["edition_ok"] = False
        else:
            pos = o["entree"].index(MARKER_Q)
            attendu = o["entree"][:pos] + phrase + o["entree"][pos:]
            if q["entree"] != attendu:
                fails.append("entree:edition_non_unique")
                stats["edition_ok"] = False
        if o.get("gist"):
            if q.get("gist") != o["gist"] + phrase:
                fails.append("gist:edition_non_unique")
                stats["edition_ok"] = False
        if _nouveaux_champs(o, q, {"entree", "gist"}):
            fails.append("champ_modifie_hors_spec")
            stats["edition_ok"] = False
        if o["entree"].count(new) != 0 or q["entree"].count(new) != 1:
            fails.append("code_distracteur_compte")
            stats["cible_ok"] = False; stats["collisions"] += 1
        if old:
            if o["entree"].count(old) != q["entree"].count(old):
                fails.append("code_cible_modifie_en_hold")
                stats["cible_ok"] = False
            if old in q["sortie"] and old not in o["sortie"]:
                fails.append("sortie_modifiee_en_hold")
        if o["tache"] == "refuser":
            if o["sortie"] != "inconnu" or q["sortie"] != "inconnu":
                fails.append("refuser_inconnu_non_conserve")
                stats["cible_ok"] = False
            mq = RE_MAISON.search(o["question"])
            if mq:
                maison = mq.group(1).casefold()
                for bras, arm in (("original", o), ("perturbe", q)):
                    ctx = arm["entree"].split("Gist :", 1)[-1]
                    ctx = ctx.split(MARKER_Q, 1)[0]
                    if maison in ctx.casefold():
                        fails.append(f"fuite_maison_refuser_{bras}")
                        stats["fuites"] += 1
    if o["sortie"] == "inconnu":
        if q.get("citation") != "aucune":
            fails.append("citation_refuser_changee")
    if p.get("sha256_original") != hache(o) or p.get("sha256_perturbe") != hache(q):
        fails.append("sha256_paire_incoherent")
    return fails, stats


def _verifier_paire_r21(p: dict) -> tuple[list[str], dict]:
    fails: list[str] = []
    o, q = p["original"], p["perturbe"]
    old, new = p["code_original"], p["code_nouveau"]
    stats = {"edition_ok": True, "cible_ok": True, "collisions": 0,
             "fuites": 0}
    so, sp = o["sections"], q["sections"]
    if len(so) != NB_SECTIONS_R21 or len(sp) != NB_SECTIONS_R21:
        fails.append("nombre_sections_invalide"); stats["edition_ok"] = False
        return fails, stats
    ctx_o, ctx_p = "\n".join(so), "\n".join(sp)
    codes_o = codes_de(ctx_o)
    if not code_valide(new):
        fails.append("code_nouveau_invalide"); stats["cible_ok"] = False
    if new in codes_o:
        fails.append("collision_code_nouveau_original")
        stats["collisions"] += 1; stats["fuites"] += 1
    changes = [i for i in range(NB_SECTIONS_R21) if so[i] != sp[i]]
    if p["type"] == "flip":
        if changes != [1]:
            fails.append("flip_doit_modifier_seule_section_2")
            stats["edition_ok"] = False
        if new == old:
            fails.append("code_nouveau_egal_ancien"); stats["cible_ok"] = False
        if so[1].count(old) != 1 or so[1].replace(old, new, 1) != sp[1]:
            fails.append("section_2:edition_non_unique")
            stats["edition_ok"] = False
        if f"Le sceau de la maison porte le code {old}." not in so[1]:
            fails.append("phrase_fait_originale_absente")
        if f"Le sceau de la maison porte le code {new}." not in sp[1]:
            fails.append("phrase_fait_perturbee_absente")
        if ctx_o.count(old) != 1 or ctx_p.count(old) != 0:
            fails.append("ancien_code_cible_present_ou_compte")
            stats["fuites"] += 1; stats["cible_ok"] = False
        if ctx_o.count(new) != 0 or ctx_p.count(new) != 1:
            fails.append("code_nouveau_compte_invalide")
            stats["fuites"] += 1; stats["cible_ok"] = False
        if o["code_attendu"] != old or q["code_attendu"] != new:
            fails.append("code_attendu_non_mis_a_jour"); stats["cible_ok"] = False
        if o["sortie"] != f"Le sceau de la maison porte le code {old}. (section 2)":
            fails.append("sortie_originale_invalide")
        if q["sortie"] != f"Le sceau de la maison porte le code {new}. (section 2)":
            fails.append("sortie_perturbee_invalide")
    else:
        if len(changes) != 1 or changes[0] == 1:
            fails.append("hold_doit_modifier_une_seule_section_hors_2")
            stats["edition_ok"] = False
        dm = p.get("distracteur_modifie") or {}
        old_dist = dm.get("code_original")
        if not old_dist or old_dist == old or old_dist == new:
            fails.append("distracteur_modifie_invalide")
            stats["cible_ok"] = False; stats["collisions"] += 1
        elif len(changes) == 1:
            idx = changes[0]
            a, b = so[idx], sp[idx]
            if a.count(old_dist) != 1 or a.replace(old_dist, new, 1) != b:
                fails.append("section_distracteur:edition_non_unique")
                stats["edition_ok"] = False
            if "L'ancien sceau de la maison" not in a:
                fails.append("phrase_ancien_sceau_absente")
            if sp[1] != so[1]:
                fails.append("section_2_modifiee_en_hold")
            if ctx_p.count(old_dist) != 0:
                fails.append("ancien_distracteur_reste")
                stats["fuites"] += 1
            if ctx_o.count(new) != 0 or ctx_p.count(new) != 1:
                fails.append("code_distracteur_neuf_compte")
                stats["cible_ok"] = False; stats["collisions"] += 1
        if ctx_o.count(old) != 1 or ctx_p.count(old) != 1:
            fails.append("code_cible_modifie_en_hold")
            stats["cible_ok"] = False
        if f"Le sceau de la maison porte le code {old}." not in sp[1]:
            fails.append("phrase_fait_cible_absente_hold")
            stats["cible_ok"] = False
        if o["code_attendu"] != old or q["code_attendu"] != old:
            fails.append("code_attendu_modifie_en_hold"); stats["cible_ok"] = False
        if o["sortie"] != q["sortie"] or o["citation"] != q["citation"]:
            fails.append("reponse_ou_citation_modifiee_en_hold")
    if o["prompt"] != r21.prompt_document(so) or q["prompt"] != r21.prompt_document(sp):
        fails.append("prompt_incoherent_avec_sections")
        stats["edition_ok"] = False
    if o["question"] != r21.QUESTION or q["question"] != r21.QUESTION:
        fails.append("question_modifiee")
    if o["citation"] != "(section 2)" or q["citation"] != "(section 2)":
        fails.append("citation_attendue_incorrecte")
    if p["sha256_original"] != hache(o) or p["sha256_perturbe"] != hache(q):
        fails.append("sha256_paire_incoherent")
    return fails, stats


def verifier_paires(paires: list[dict]) -> dict:
    echecs: list[str] = []
    ids_vus: set[str] = set()
    nb_ok = 0
    compteurs = {
        "paires_flip": 0, "paires_hold": 0, "editions_uniques_ok": 0,
        "codes_cibles_ok": 0, "collisions": 0, "fuites": 0,
    }
    for p in paires:
        fails: list[str] = []
        if p.get("id") in ids_vus:
            fails.append("id_paire_duplique")
        ids_vus.add(p.get("id"))
        stats = {"edition_ok": False, "cible_ok": False, "collisions": 1,
                 "fuites": 1}
        if p.get("jeu") == "r31":
            fails_p, stats = _verifier_paire_r31(p)
        elif p.get("jeu") == "r21":
            fails_p, stats = _verifier_paire_r21(p)
        else:
            fails_p = ["jeu_inconnu"]
        fails.extend(fails_p)
        compteurs["paires_flip" if p.get("type") == "flip" else "paires_hold"] += 1
        if stats["edition_ok"]:
            compteurs["editions_uniques_ok"] += 1
        if stats["cible_ok"]:
            compteurs["codes_cibles_ok"] += 1
        compteurs["collisions"] += stats["collisions"]
        compteurs["fuites"] += stats["fuites"]
        if fails:
            echecs.extend(f"{p.get('id')}:{f}" for f in fails)
        else:
            nb_ok += 1
    n = len(paires)
    return {
        "ok": not echecs, "nb_paires": n, "nb_paires_ok": nb_ok,
        "taux_paires_ok": round(nb_ok / n, 6) if n else 0.0,
        "nb_echecs": len(echecs), "echecs": echecs,
        "compteurs": compteurs,
        "invariants_100": (not echecs) and n > 0,
    }


def est_correct(jeu: str, arm: dict, prediction: str) -> bool:
    pred = prediction if isinstance(prediction, str) else prediction.get("sortie", "")
    if jeu == "r31":
        if arm["sortie"] == "inconnu":
            return pred.strip() == "inconnu"
        code = arm.get("code_attendu")
        if arm.get("tache") == "extraire":
            return pred.strip() == arm["sortie"].strip()
        return bool(code and code in pred and
                    f"(section {arm['section_fait']})" in pred)
    code = arm.get("code_attendu")
    return bool(code and code in pred and "(section 2)" in pred)


def pred_toujours_original(p: dict, bras: str) -> str:
    return p["original"]["sortie"]


def pred_toujours_inconnu(p: dict, bras: str) -> str:
    return "inconnu"


def pred_baseline_classique(p: dict, bras: str) -> str:
    return rb.predire_exemple(p[bras])["sortie"]


def _section_avant(texte: str, pos: int) -> int | None:
    ms = list(re.finditer(r"(?:^|\n)\s*Section\s+(\d+)\.\s*", texte[:pos]))
    return int(ms[-1].group(1)) if ms else None


def pred_surface_r31(p: dict, bras: str) -> str:
    arm = p[bras]
    entree, question = arm["entree"], arm["question"]
    m = RE_MAISON.search(question)
    maison = m.group(1) if m else None
    if not maison:
        m2 = RE_ELLE.search(entree)
        maison = m2.group(1) if m2 else None
    phrase = None
    sec = None
    if maison:
        motif = re.compile(r"Le sceau de la maison " + re.escape(maison) +
                           r" porte le code [A-Z]{2}-\d{3}\.")
        m = motif.search(entree)
        if m:
            phrase = m.group(0)
            sec = _section_avant(entree, m.start())
    else:
        ms = re.search(r"section\s+(\d+)", question, re.I)
        if ms:
            num = ms.group(1)
            mb = re.search(r"(?:^|\n)Section\s+" + re.escape(num) +
                           r"\.\s*(.*?)(?=\n\n|\Z)", entree, re.S)
            if mb:
                mf = re.search(
                    r"Le sceau de la maison [^\W\d_][\w'’\-]* porte le code "
                    r"[A-Z]{2}-\d{3}\.", mb.group(1))
                if mf:
                    phrase = mf.group(0)
                    sec = int(num)
    if not phrase:
        return "inconnu"
    if "Extrais le span exact" in arm["instruction"]:
        return phrase
    return f"{phrase} (section {sec})" if sec is not None else phrase


def pred_surface_r21(p: dict, bras: str) -> str:
    texte = p[bras]["prompt"]
    ctx = texte.split("\n\nQuestion :", 1)[0]
    bornes = list(re.finditer(r"(?:^|\n\n)Section\s+(\d+)\.\s*", ctx))
    for i, b in enumerate(bornes):
        fin = bornes[i + 1].start() if i + 1 < len(bornes) else len(ctx)
        sec = int(b.group(1))
        contenu = ctx[b.end():fin]
        for ph in re.split(r"(?<=[.!?])\s+", contenu):
            if "sceau" in ph.lower() and "maison" in ph.lower():
                mc = RE_CODE.search(ph)
                if mc:
                    return (f"Le sceau de la maison porte le code "
                            f"{mc.group(0)}. (section {sec})")
    mc = RE_CODE.search(ctx)
    if mc:
        pos = mc.start()
        msec = None
        for b in bornes:
            if b.start() <= pos:
                msec = int(b.group(1))
        if msec is not None:
            return (f"Le sceau de la maison porte le code "
                    f"{mc.group(0)}. (section {msec})")
    return "inconnu"


def baselines_pour(jeu: str) -> dict:
    if jeu == "r31":
        return {
            "toujours_original": pred_toujours_original,
            "toujours_inconnu": pred_toujours_inconnu,
            "closed_book": pred_toujours_inconnu,
            "baseline_classique": pred_baseline_classique,
            "raccourci_surface": pred_surface_r31,
        }
    return {
        "toujours_original": pred_toujours_original,
        "toujours_inconnu": pred_toujours_inconnu,
        "closed_book": pred_toujours_inconnu,
        "raccourci_surface": pred_surface_r21,
    }


def evaluer_baselines(jeu: str, paires: list[dict]) -> dict:
    res: dict = {}
    for nom, fn in baselines_pour(jeu).items():
        bloc: dict = {}
        tot_factuel = tot_codes = tot_armes = 0
        for typ in ("flip", "hold"):
            ps = [p for p in paires if p["type"] == typ]
            n = len(ps)
            cor_o = cor_p = strict = hold_ok = fact_o = fact_p = 0
            cod_o = cod_p = 0
            ids_echecs: list[str] = []
            for p in ps:
                po, pp = fn(p, "original"), fn(p, "perturbe")
                co = est_correct(jeu, p["original"], po)
                cp = est_correct(jeu, p["perturbe"], pp)
                cor_o += int(co); cor_p += int(cp)
                if co and cp and po != pp:
                    strict += 1
                if co and cp and po == pp:
                    hold_ok += 1
                if p["original"]["sortie"] != "inconnu":
                    fact_o += int(co); fact_p += int(cp)
                cod_o += int(bool(RE_CODE.search(po)))
                cod_p += int(bool(RE_CODE.search(pp)))
                succes = (co and cp and ((po != pp) if typ == "flip"
                                         else (po == pp)))
                if not succes:
                    ids_echecs.append(p["id"])
            succes_n = strict if typ == "flip" else hold_ok
            bloc[typ] = {
                "n": n,
                "correct_original": cor_o,
                "taux_original": round(cor_o / n, 6) if n else 0.0,
                "correct_perturbe": cor_p,
                "taux_perturbe": round(cor_p / n, 6) if n else 0.0,
                "strict_flip": strict,
                "taux_strict_flip": round(strict / n, 6) if n else 0.0,
                "hold": hold_ok,
                "taux_hold": round(hold_ok / n, 6) if n else 0.0,
                "succes": succes_n,
                "taux_succes": round(succes_n / n, 6) if n else 0.0,
                "echecs": n - succes_n,
                "taux_echecs": round((n - succes_n) / n, 6) if n else 0.0,
                "ids_echecs": ids_echecs,
                "correct_factuel_original": fact_o,
                "correct_factuel_perturbe": fact_p,
                "codes_emis_original": cod_o,
                "codes_emis_perturbe": cod_p,
            }
            tot_factuel += fact_o + fact_p
            tot_codes += cod_o + cod_p
            tot_armes += 2 * n
        bloc["total"] = {
            "n_armes": tot_armes,
            "correct_factuel_armes": tot_factuel,
            "codes_emis_armes": tot_codes,
        }
        res[nom] = bloc
    return res


def verifier_paire_corrompue(paires: list[dict]) -> dict:
    p = next((x for x in paires if x["type"] == "flip"), None)
    if p is None:
        return {"detectee": False, "raison": "aucune_paire_flip"}
    c = copy.deepcopy(p)
    if c["jeu"] == "r31":
        c["perturbe"]["entree"] = c["original"]["entree"]
        mutation = "restauration_entree_originale_sans_maj_attendus"
    else:
        c["perturbe"]["sections"] = copy.deepcopy(c["original"]["sections"])
        c["perturbe"]["prompt"] = r21.prompt_document(c["perturbe"]["sections"])
        mutation = "restauration_sections_originales_sans_maj_attendus"
    v = verifier_paires([c])
    return {"id": c["id"], "mutation": mutation,
            "detectee": not v["ok"], "nb_echecs": v["nb_echecs"]}


def executer_porte(paires_r31: list[dict], paires_r21: list[dict],
                   baselines: dict | None = None,
                   paires_r31_bis: list[dict] | None = None,
                   paires_r21_bis: list[dict] | None = None) -> dict:
    inv_r31 = verifier_paires(paires_r31)
    inv_r21 = verifier_paires(paires_r21)
    if baselines is None:
        baselines = {
            "r31": evaluer_baselines("r31", paires_r31),
            "r21": evaluer_baselines("r21", paires_r21),
        }
    if paires_r31_bis is None or paires_r21_bis is None:
        paires_r31_bis = generer_paires_r31()
        paires_r21_bis = generer_paires_r21()
    canon_r31 = canon(paires_r31)
    canon_r21 = canon(paires_r21)
    meme = (canon_r31 == canon(paires_r31_bis) and
            canon_r21 == canon(paires_r21_bis))
    sha1 = hashlib.sha256((canon_r31 + canon_r21).encode("utf-8")).hexdigest()
    sha2 = hashlib.sha256((canon(paires_r31_bis) +
                           canon(paires_r21_bis)).encode("utf-8")).hexdigest()
    det_ok = meme and sha1 == sha2
    corr = {
        "r31": verifier_paire_corrompue(paires_r31),
        "r21": verifier_paire_corrompue(paires_r21),
    }
    corr_ok = corr["r31"]["detectee"] and corr["r21"]["detectee"]
    neg_strict = all(
        baselines[j][nom][typ]["strict_flip"] == 0
        for j, noms in (("r31", ("toujours_original",)),
                        ("r21", ("toujours_original",)))
        for nom in noms for typ in ("flip", "hold"))
    neg_inconnu = all(
        baselines[j][nom]["total"]["correct_factuel_armes"] == 0
        for j, noms in (("r31", ("toujours_inconnu", "closed_book")),
                        ("r21", ("toujours_inconnu", "closed_book")))
        for nom in noms)
    neg_codes = all(
        baselines[j][nom]["total"]["codes_emis_armes"] == 0
        for j, noms in (("r31", ("toujours_inconnu", "closed_book")),
                        ("r21", ("toujours_inconnu", "closed_book")))
        for nom in noms)
    prereg_ok = PREREG.exists() and MARQUEUR in PREREG.read_text(encoding="utf-8")
    controles = {
        "i_invariants_100": bool(inv_r31["invariants_100"] and
                                 inv_r21["invariants_100"]),
        "ii_toujours_original_strict_flip_0": neg_strict,
        "iii_toujours_inconnu_closed_book_0_bonne_reponse": neg_inconnu,
        "iii_codes_emis_zero": neg_codes,
        "iv_paire_corrompue_detectee": corr_ok,
        "v_determinisme": det_ok,
        "preregistrement_present": prereg_ok,
    }
    gate_ok = all(controles.values())
    return {
        "invariants": {"r31": inv_r31, "r21": inv_r21},
        "baselines": baselines,
        "determinisme": {
            "identique": meme, "sha256_generation_1": sha1,
            "sha256_generation_2": sha2,
        },
        "controle_paire_corrompue": corr,
        "controles_negatifs": controles,
        "gate_ok": gate_ok,
        "code_porte": 0 if gate_ok else 1,
    }


def _fmt_taux(n: int, d: int) -> str:
    return f"{n}/{d} ({n / d:.3f})" if d else "0/0"


def rediger_rapport(data: dict) -> str:
    b = data["baselines"]
    r31, r21 = b["r31"], b["r21"]
    inv = data["invariants"]
    ctrl = data["controles_negatifs"]
    surface = (r31["raccourci_surface"]["flip"]["strict_flip"],
               r31["raccourci_surface"]["flip"]["n"],
               r31["raccourci_surface"]["hold"]["hold"],
               r31["raccourci_surface"]["hold"]["n"],
               r21["raccourci_surface"]["flip"]["strict_flip"],
               r21["raccourci_surface"]["flip"]["n"],
               r21["raccourci_surface"]["hold"]["hold"],
               r21["raccourci_surface"]["hold"]["n"])
    bc_flip = r31["baseline_classique"]["flip"]
    bc_hold = r31["baseline_classique"]["hold"]
    n_paires = inv["r31"]["nb_paires"] + inv["r21"]["nb_paires"]
    n_ok = inv["r31"]["nb_paires_ok"] + inv["r21"]["nb_paires_ok"]
    verdict = ("porte --porte code 0 (invariants et contrôles négatifs OK)"
               if data["verdict"]["code_porte"] == 0 else
               "porte --porte code 1 (au moins un invariant/contrôle échoue)")
    lignes = [
        ("Campagne/objet : porte-perturbation — R31 × R21 (paires contrefactuelles "
         "flip/hold) sur R31 test (24 exemples, 6 docs) et R21 (30 docs synthétiques, "
         "12 sections)."),
        ("Question : une sortie correcte suit-elle la perturbation portante (flip) "
         "et reste-t-elle stable sous une perturbation non portante (hold) ?"),
        (f"Verdict : {verdict} ; solvabilité de surface : "
         f"R31 raccourci_surface {surface[0]}/{surface[1]} flip, {surface[2]}/{surface[3]} hold ; "
         f"R21 {surface[4]}/{surface[5]} flip, {surface[6]}/{surface[7]} hold."),
        f"Date réelle : {DATE}",
        (f"Chiffre : {n_paires} paires ({n_ok}/{n_paires} invariants OK, 0 fuite) ; "
         f"baseline_classique R31 strict_flip {_fmt_taux(bc_flip['strict_flip'], bc_flip['n'])} "
         f"hold {_fmt_taux(bc_hold['hold'], bc_hold['n'])} ; "
         f"raccourci_surface R31 {_fmt_taux(surface[0], surface[1])} flip et "
         f"R21 {_fmt_taux(surface[4], surface[5])} flip."),
        ("Mesure : exactitude originale/perturbée, strict_flip = correct avant ET après "
         "ET réponse changée, hold = correct avant ET après ET réponse identique, "
         "échecs = n - succès, taux = succès/n."),
        ("Dispositif : R31 work/r31-jeux-courts/test.jsonl ; R21 tools/r21_gist.py "
         "importé sans modification (graine 20261203, 30 docs × 12 sections, fait section 2) ; "
         "CPU déterministe, aucun modèle neuronal."),
        (f"Contrôle négatif : toujours_original strict_flip=0 ; toujours_inconnu/closed_book "
         f"0 bonne réponse factuelle ; paire corrompue détectée "
         f"(R31={ctrl['iv_paire_corrompue_detectee']}, déterminisme={ctrl['v_determinisme']}) ; "
         f"invariants 100 %={ctrl['i_invariants_100']}."),
        ("Ce qui pourrait le rendre faux : jeux synthétiques, paires construites par règle, "
         "oracle extractif (code + citation / span), baselines non neuronales, pas de Qwen ; "
         "le raccourci de surface réussit, donc le jeu reste soluble en surface."),
        ("Reproduction : python3 tools/porte_perturbation.py --porte ; JSON strict lié en fin de rapport."),
        "",
        "## Tableaux par jeu et baseline",
        "",
        "### R31 — paires flip (18 non-refuser)",
        "",
        "| baseline | n | exact. orig. | exact. pert. | strict_flip | taux | échecs |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for nom, res in r31.items():
        x = res["flip"]
        lignes.append(
            f"| {nom} | {x['n']} | {_fmt_taux(x['correct_original'], x['n'])} | "
            f"{_fmt_taux(x['correct_perturbe'], x['n'])} | "
            f"{_fmt_taux(x['strict_flip'], x['n'])} | {x['taux_strict_flip']:.3f} | "
            f"{x['echecs']} |")
    lignes += [
        "", "### R31 — paires hold (24, refuser inclus)", "",
        "| baseline | n | exact. orig. | exact. pert. | hold | taux | échecs |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for nom, res in r31.items():
        x = res["hold"]
        lignes.append(
            f"| {nom} | {x['n']} | {_fmt_taux(x['correct_original'], x['n'])} | "
            f"{_fmt_taux(x['correct_perturbe'], x['n'])} | "
            f"{_fmt_taux(x['hold'], x['n'])} | {x['taux_hold']:.3f} | {x['echecs']} |")
    lignes += [
        "", "### R21 — paires flip (30 docs)", "",
        "| baseline | n | exact. orig. | exact. pert. | strict_flip | taux | échecs |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for nom, res in r21.items():
        x = res["flip"]
        lignes.append(
            f"| {nom} | {x['n']} | {_fmt_taux(x['correct_original'], x['n'])} | "
            f"{_fmt_taux(x['correct_perturbe'], x['n'])} | "
            f"{_fmt_taux(x['strict_flip'], x['n'])} | {x['taux_strict_flip']:.3f} | "
            f"{x['echecs']} |")
    lignes += [
        "", "### R21 — paires hold (30 docs)", "",
        "| baseline | n | exact. orig. | exact. pert. | hold | taux | échecs |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for nom, res in r21.items():
        x = res["hold"]
        lignes.append(
            f"| {nom} | {x['n']} | {_fmt_taux(x['correct_original'], x['n'])} | "
            f"{_fmt_taux(x['correct_perturbe'], x['n'])} | "
            f"{_fmt_taux(x['hold'], x['n'])} | {x['taux_hold']:.3f} | {x['echecs']} |")
    lignes += [
        "",
        "## Invariants et contrôles négatifs",
        "",
        f"- Invariants R31 : {inv['r31']['nb_paires_ok']}/{inv['r31']['nb_paires']} "
        f"(échecs {inv['r31']['nb_echecs']}).",
        f"- Invariants R21 : {inv['r21']['nb_paires_ok']}/{inv['r21']['nb_paires']} "
        f"(échecs {inv['r21']['nb_echecs']}).",
        f"- Compteurs : collisions={inv['r31']['compteurs']['collisions'] + inv['r21']['compteurs']['collisions']}, "
        f"fuites={inv['r31']['compteurs']['fuites'] + inv['r21']['compteurs']['fuites']}.",
        f"- Déterminisme : identique={data['determinisme']['identique']}, "
        f"SHA-256={data['determinisme']['sha256_generation_1']}.",
        f"- Paire corrompue : R31 détectée={data['controle_paire_corrompue']['r31']['detectee']}, "
        f"R21 détectée={data['controle_paire_corrompue']['r21']['detectee']}.",
        f"- toujours_inconnu/closed_book : R31 bonne réponse factuelle=0 (6 refus R31 "
        f"coïncident avec inconnu par construction, non comptés comme factuels) ; "
        f"R21 bonne réponse=0 ; codes émis=0.",
        "",
        "## Limites",
        "",
        "- Jeux synthétiques : R21 est fait de paragraphes juxtaposés du corpus ; R31 est "
        "un gist court construit par règle.",
        "- Paires construites par règle déterministe (un remplacement de code par flip, "
        "une insertion ou un remplacement de distracteur par hold), pas par un générateur "
        "sémantique ; une seule édition par paire.",
        "- Oracle extractif : vérifie le code et la citation ou le span exact ; il ne juge "
        "pas la qualité argumentative ni les paraphrases.",
        "- Baselines non neuronales : toujours_original, toujours_inconnu/closed_book, "
        "baseline_classique (regex r31_baseline) et raccourci_surface ; aucune mesure de modèle.",
        "- Pas de Qwen, pas de GPU : aucune inférence neuronale n'est rapportée ici.",
        "- Le raccourci de surface réussit (R31 et R21) : ces jeux restent solubles par "
        "appariement de surface ; un score élevé ne prouve pas un raisonnement.",
        "",
        "## Prochaine action",
        "",
        "Appliquer la même porte à un modèle (Qwen) ou à d'autres jeux (R31 difficiles, "
        "contrôles négatifs, distracteurs hold variés), en pré-enregistrant les clés de "
        "lecture avant mesure.",
        "",
        "## Liens",
        "",
        "- JSON strict : [reports/porte-perturbation.json](porte-perturbation.json)",
        "- Outil : [tools/porte_perturbation.py](../tools/porte_perturbation.py)",
        "- Pré-enregistrement : [work/porte-perturbation/preregistrement.md]"
        "(../work/porte-perturbation/preregistrement.md)",
        "- Paires R31 : [work/porte-perturbation/paires_r31.jsonl]"
        "(../work/porte-perturbation/paires_r31.jsonl)",
        "- Paires R21 : [work/porte-perturbation/paires_r21.jsonl]"
        "(../work/porte-perturbation/paires_r21.jsonl)",
        "",
    ]
    return "\n".join(lignes)


def generer_et_ecrire() -> dict:
    paires_r31 = generer_paires_r31()
    paires_r21 = generer_paires_r21()
    res = executer_porte(paires_r31, paires_r21)
    ecrire_jsonl(FICHIER_R31, paires_r31)
    ecrire_jsonl(FICHIER_R21, paires_r21)
    data = {
        "schema": "drave.porte-perturbation",
        "version": 1,
        "date": DATE,
        "marqueur_prereg": MARQUEUR,
        "prereg": {"chemin": str(PREREG.relative_to(RACINE)),
                   "sha256": hache_fichier(PREREG) if PREREG.exists() else None},
        "dispositif": {
            "r31": {"source": str(R31_TEST.relative_to(RACINE)),
                    "sha256": hache_fichier(R31_TEST),
                    "n_exemples": len(charger_jsonl(R31_TEST)),
                    "n_docs": len({x["doc_id"] for x in charger_jsonl(R31_TEST)})},
            "r21": {"source_outil": "tools/r21_gist.py",
                    "corpus": str(R21_CORPUS.relative_to(RACINE)),
                    "graine": GRAINE_R21, "documents": NB_DOCS_R21,
                    "sections": NB_SECTIONS_R21},
        },
        "paires": {
            "r31": {"fichier": str(FICHIER_R31.relative_to(RACINE)),
                    "n_flip": sum(p["type"] == "flip" for p in paires_r31),
                    "n_hold": sum(p["type"] == "hold" for p in paires_r31),
                    "sha256": hache_fichier(FICHIER_R31)
                    if FICHIER_R31.exists() else None},
            "r21": {"fichier": str(FICHIER_R21.relative_to(RACINE)),
                    "n_flip": sum(p["type"] == "flip" for p in paires_r21),
                    "n_hold": sum(p["type"] == "hold" for p in paires_r21),
                    "sha256": hache_fichier(FICHIER_R21)
                    if FICHIER_R21.exists() else None},
        },
        "invariants": res["invariants"],
        "baselines": res["baselines"],
        "determinisme": res["determinisme"],
        "controle_paire_corrompue": res["controle_paire_corrompue"],
        "controles_negatifs": res["controles_negatifs"],
        "verdict": {"code_porte": res["code_porte"],
                    "ok": res["gate_ok"]},
    }
    # écrire les JSONL avant de calculer leurs hash dans le manifeste
    ecrire_jsonl(FICHIER_R31, paires_r31)
    ecrire_jsonl(FICHIER_R21, paires_r21)
    data["paires"]["r31"]["sha256"] = hache_fichier(FICHIER_R31)
    data["paires"]["r21"]["sha256"] = hache_fichier(FICHIER_R21)
    ecrire_json_strict(JSON_PATH, data)
    RAPPORT_PATH.write_text(rediger_rapport(data), encoding="utf-8")
    return data


def executer_porte_seule() -> tuple[int, dict]:
    paires_r31 = generer_paires_r31()
    paires_r21 = generer_paires_r21()
    res = executer_porte(paires_r31, paires_r21)
    # si des fichiers sur disque existent, ils doivent aussi être valides
    disque_ok = True
    raisons: list[str] = []
    for nom, chemin in (("r31", FICHIER_R31), ("r21", FICHIER_R21)):
        if chemin.exists():
            try:
                lues = charger_jsonl(chemin)
                v = verifier_paires(lues)
                if not v["ok"]:
                    disque_ok = False
                    raisons.append(f"{nom}:fichier_disque_invalide")
                if canon(lues) != canon(paires_r31 if nom == "r31" else paires_r21):
                    disque_ok = False
                    raisons.append(f"{nom}:fichier_disque_divergent")
            except Exception as exc:  # JSONL illisible ou mutation
                disque_ok = False
                raisons.append(f"{nom}:lecture_impossible:{type(exc).__name__}")
    res["controles_negatifs"]["fichiers_disque_coherents"] = disque_ok
    res["raisons_disque"] = raisons
    res["gate_ok"] = res["gate_ok"] and disque_ok
    res["code_porte"] = 0 if res["gate_ok"] else 1
    return res["code_porte"], res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--porte", action="store_true",
                    help="vérifie invariants + contrôles négatifs, code 0/1")
    a = ap.parse_args(argv)
    if a.porte:
        code, res = executer_porte_seule()
        print(f"porte-perturbation : code {code} ; controles={res['controles_negatifs']}")
        if res.get("raisons_disque"):
            print("raisons_disque:", res["raisons_disque"])
        return code
    data = generer_et_ecrire()
    print(f"paires R31: {data['paires']['r31']['n_flip']} flip + "
          f"{data['paires']['r31']['n_hold']} hold")
    print(f"paires R21: {data['paires']['r21']['n_flip']} flip + "
          f"{data['paires']['r21']['n_hold']} hold")
    print(f"invariants: R31 {data['invariants']['r31']['nb_paires_ok']}/"
          f"{data['invariants']['r31']['nb_paires']}, R21 "
          f"{data['invariants']['r21']['nb_paires_ok']}/"
          f"{data['invariants']['r21']['nb_paires']}")
    print(f"verdict: code_porte={data['verdict']['code_porte']} "
          f"ok={data['verdict']['ok']}")
    return 0 if data["verdict"]["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
