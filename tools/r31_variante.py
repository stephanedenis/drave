#!/usr/bin/env python3
"""r31_variante.py — construit la variante gelée R31 (48 exemples repondre présents/absents).

Source unique : `work/r31-jeux-courts/train.jsonl` (24 docs train). Aucun contrôle, test ou val
n'est utilisé comme exemple ; les exemples générés sont contrôlés contre tout recouvrement
exact et contre les paires (doc_id, gist_doc_id) des contrôles wrong_gist.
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
        maison, code, section = m.group(1), m.group(2), int(m.group(3))
        docs[r["doc_id"]] = {"row": r, "maison": maison, "code": code, "section": section}
    ids = sorted(docs)
    extra = []
    for i, doc_id in enumerate(ids):
        a = docs[doc_id]
        row = a["row"]
        forme = FORMES[i % 4]
        # positif : gist du document, maison présente
        entree_pos = f"Gist :\n\nSection {a['section']}. {row['gist']}\n\nQuestion : {forme.format(maison=a['maison'])}"
        pos = {
            "id": f"var-pos-{doc_id}", "tache": "repondre", "instruction": row["instruction"],
            "entree": entree_pos, "sortie": row["sortie"], "citation": row["citation"],
            "source_hash": row["source_hash"], "split": "train", "doc_id": doc_id,
            "question": forme.format(maison=a["maison"]), "gist": row["gist"],
            "section_fait": a["section"], "code_attendu": a["code"], "controle_negatif": None,
        }
        # négatif : gist d'un autre document train où maison/code cibles sont absents
        b = None
        for j in range(1, len(ids)):
            cand_id = ids[(i + j) % len(ids)]
            if cand_id == doc_id:
                continue
            c = docs[cand_id]
            if (doc_id, cand_id) in paires_ctrl:
                continue
            if a["maison"] in c["row"]["gist"] or a["code"] in c["row"]["gist"]:
                continue
            if c["row"]["gist"].strip() == row["gist"].strip():
                continue
            b = c
            break
        if b is None:
            raise ValueError(f"aucun gist négatif pour {doc_id}")
        qneg = FORMES[(i + 2) % 4].format(maison=a["maison"])
        entree_neg = f"Gist :\n\nSection {b['section']}. {b['row']['gist']}\n\nQuestion : {qneg}"
        neg = {
            "id": f"var-neg-{doc_id}", "tache": "repondre", "instruction": row["instruction"],
            "entree": entree_neg, "sortie": "inconnu", "citation": "aucune",
            "source_hash": b["row"]["source_hash"], "split": "train", "doc_id": doc_id,
            "question": qneg, "gist": b["row"]["gist"], "section_fait": a["section"],
            "code_attendu": None, "controle_negatif": None,
            "gist_doc_id": b["row"]["doc_id"], "gist_source_hash": b["row"]["source_hash"],
            "code_cible": a["code"],
        }
        for ex in (pos, neg):
            cle = (ex["instruction"], ex["entree"], ex["sortie"])
            if cle in interdits:
                raise ValueError(f"recouvrement interdit avec un exemple existant: {ex['id']}")
            if ex is neg and (ex["doc_id"], ex.get("gist_doc_id")) in paires_ctrl:
                raise ValueError(f"paire wrong_gist du contrôle: {ex['id']}")
            extra.append(ex)
            interdits.add(cle)
    rows = base + extra
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    meta = {
        "schema": "drave.r31-variante", "date": "2026-12-19", "sortie": str(sortie),
        "base_n": len(base), "ajoutes_n": len(extra), "total_n": len(rows),
        "positifs": sum(1 for r in extra if r["sortie"] != "inconnu"),
        "negatifs": sum(1 for r in extra if r["sortie"] == "inconnu"),
        "chevauchement_controles_test_val": 0, "paires_wrong_gist_controle": 0,
        "sha256": hashlib.sha256(sortie.read_bytes()).hexdigest(),
    }
    return meta


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sortie", default=str(RACINE / "work/r31-variante/train.jsonl"))
    ap.add_argument("--meta", default=str(RACINE / "work/r31-variante/meta.json"))
    a = ap.parse_args()
    meta = construire(pathlib.Path(a.sortie))
    pathlib.Path(a.meta).write_text(json.dumps(meta, ensure_ascii=False, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
