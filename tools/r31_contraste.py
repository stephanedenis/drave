#!/usr/bin/env python3
"""r31_contraste.py — construit le jeu contrastif apparié R31 (même question, gist présent/absent).

24 paires à partir des 24 documents train : chaque paire a la MÊME question (maison cible),
un positif avec le gist du document (maison présente) et un négatif avec le gist d'un autre
document train où maison et code cibles sont absents. Aucun contrôle/test/val n'est réutilisé.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parent.parent
FORMES = (
    "Quel code est attribué au sceau de la maison {maison} ?",
    "Quelle est la valeur du code du sceau de la maison {maison} ?",
    "Quel est le code du sceau que l'on associe à la maison {maison} ?",
    "Quel code de sceau correspond à la maison {maison} ?",
)
RE_ANSWER = re.compile(r"^Le sceau de la maison (.+?) porte le code ([A-Z]{2}-\d+)\. \(section (\d+)\)$")


def _lire(p: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def construire(sortie: pathlib.Path) -> dict:
    base = _lire(RACINE / "work/r31-jeux-courts/train.jsonl")
    controles = _lire(RACINE / "work/r31-jeux-courts/controles_negatifs.jsonl")
    test = _lire(RACINE / "work/r31-jeux-courts/test.jsonl")
    val = _lire(RACINE / "work/r31-jeux-courts/val.jsonl")
    interdits = {(r.get("instruction"), r.get("entree"), r.get("sortie")) for r in controles + test + val + base}
    paires_ctrl = {(r.get("doc_id"), r.get("gist_doc_id")) for r in controles if r.get("controle_negatif") == "wrong_gist"}
    rep = [r for r in base if r.get("tache") == "repondre" and r.get("controle_negatif") is None]
    assert len(rep) == 24, len(rep)
    docs = {}
    for r in rep:
        m = RE_ANSWER.match(r["sortie"])
        if not m:
            raise ValueError(f"sortie inattendue: {r['id']} {r['sortie']}")
        docs[r["doc_id"]] = {"row": r, "maison": m.group(1), "code": m.group(2), "section": int(m.group(3))}
    ids = sorted(docs)
    extra = []
    for i, doc_id in enumerate(ids):
        a = docs[doc_id]
        row = a["row"]
        question = FORMES[i % 4].format(maison=a["maison"])
        entree_pos = f"Gist :\n\nSection {a['section']}. {row['gist']}\n\nQuestion : {question}"
        pos = {
            "id": f"ctr-pos-{doc_id}", "tache": "repondre", "instruction": row["instruction"],
            "entree": entree_pos, "sortie": row["sortie"], "citation": row["citation"],
            "source_hash": row["source_hash"], "split": "train", "doc_id": doc_id,
            "question": question, "gist": row["gist"], "section_fait": a["section"],
            "code_attendu": a["code"], "controle_negatif": None, "paire_id": f"paire-{doc_id}",
        }
        b = None
        for j in range(1, len(ids)):
            cand_id = ids[(i + j) % len(ids)]
            c = docs[cand_id]
            if cand_id == doc_id or (doc_id, cand_id) in paires_ctrl:
                continue
            if a["maison"] in c["row"]["gist"] or a["code"] in c["row"]["gist"]:
                continue
            if c["row"]["gist"].strip() == row["gist"].strip():
                continue
            b = c
            break
        if b is None:
            raise ValueError(f"aucun gist négatif pour {doc_id}")
        entree_neg = f"Gist :\n\nSection {b['section']}. {b['row']['gist']}\n\nQuestion : {question}"
        neg = {
            "id": f"ctr-neg-{doc_id}", "tache": "repondre", "instruction": row["instruction"],
            "entree": entree_neg, "sortie": "inconnu", "citation": "aucune",
            "source_hash": b["row"]["source_hash"], "split": "train", "doc_id": doc_id,
            "question": question, "gist": b["row"]["gist"], "section_fait": a["section"],
            "code_attendu": None, "controle_negatif": None,
            "gist_doc_id": b["row"]["doc_id"], "gist_source_hash": b["row"]["source_hash"],
            "code_cible": a["code"], "paire_id": f"paire-{doc_id}",
        }
        if pos["question"] != neg["question"]:
            raise ValueError("paire non appariée")
        for ex in (pos, neg):
            cle = (ex["instruction"], ex["entree"], ex["sortie"])
            if cle in interdits:
                raise ValueError(f"recouvrement interdit: {ex['id']}")
            if ex is neg and (ex["doc_id"], ex.get("gist_doc_id")) in paires_ctrl:
                raise ValueError(f"paire wrong_gist du contrôle: {ex['id']}")
            extra.append(ex)
            interdits.add(cle)
    rows = base + extra
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    return {
        "schema": "drave.r31-contraste", "date": "2026-12-19", "sortie": str(sortie),
        "base_n": len(base), "ajoutes_n": len(extra), "total_n": len(rows),
        "paires": len(ids), "positifs": 24, "negatifs": 24,
        "question_identique_dans_paire": True,
        "chevauchement_controles_test_val": 0, "paires_wrong_gist_controle": 0,
        "sha256": hashlib.sha256(sortie.read_bytes()).hexdigest(),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sortie", default=str(RACINE / "work/r31-contraste/train.jsonl"))
    ap.add_argument("--meta", default=str(RACINE / "work/r31-contraste/meta.json"))
    a = ap.parse_args()
    meta = construire(pathlib.Path(a.sortie))
    pathlib.Path(a.meta).write_text(json.dumps(meta, ensure_ascii=False, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
