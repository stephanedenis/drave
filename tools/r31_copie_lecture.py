#!/usr/bin/env python3
"""r31_copie_lecture.py — supervision de copie/lecture ciblée R31 (données synthétiques).

À partir des documents extra (`r31-extra120/extra-pos.jsonl`, docs 127 disjoints des
jeux d'origine), génère 4 exemples de lecture/copie directs par document :
  1. `copie_code`  : question directe « Quel est le code du sceau de la maison X ? »
                     → phrase+code+(section N) ;
  2. `copie_code2` : autre forme directe « Quelle est la valeur du code ... ? » ;
  3. `copie_section` : « Dans quelle section le code C de la maison X est-il mentionné ? »
                     → phrase code+section+(section N) ;
  4. `copie_extraire` : tâche `extraire`, copie exacte du span du gist contenant le code.

But : renforcer la **sélection du bon code et de la bonne section dans un gist à
plusieurs codes** (le point dur `resumer`/`repondre`/`extraire` de R31), sans toucher
val/test/contrôles. Les lignes générées sont ajoutées au train existant
(`train-neg-extra.jsonl`) ; toute collision avec les jeux d'évaluation est refusée.

CLI :
  python3 tools/r31_copie_lecture.py \\
    --source work/hors-ligne-8h/r31-extra120/extra-pos.jsonl \\
    --base-train work/hors-ligne-8h/r31-extra120/train-neg-extra.jsonl \\
    --sortie work/autonomie-1220/r31-copie/train-copie.jsonl \\
    --meta work/autonomie-1220/r31-copie/meta.json
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
RE_ANSWER = re.compile(
    r"^Le sceau de la maison (.+?) porte le code ([A-Z]{2}-\d{3})\. \(section (\d+)\)$")
INSTR_REPONDRE = (
    "Réponds brièvement à la question en t'appuyant uniquement sur le document. "
    "Termine ta réponse par « (section N) » où N est le numéro de la section contenant "
    "l'information. Si l'information n'est pas dans le document, écris exactement « inconnu ».")
INSTR_EXTRAIRE = (
    "Extrais le span exact du document qui donne le code du sceau mentionné à la "
    "section demandée. Recopie-le tel quel, sans le reformuler.")


def hache(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def lire_jsonl(p: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def ecrire_jsonl(p: pathlib.Path, rows: list[dict]) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n",
                 encoding="utf-8")


def generer_lignes_copie(source_rows: list[dict], eval_rows: list[dict]) -> tuple[list[dict], dict]:
    """Retourne (lignes copie, stats) ; aucune ligne ne recoupe les jeux d'évaluation."""
    interdits = {(r.get("instruction"), r.get("entree"), r.get("sortie")) for r in eval_rows}
    par_doc: dict[str, dict] = {}
    for r in source_rows:
        if r.get("tache") != "repondre":
            continue
        if r.get("doc_id") not in par_doc:
            par_doc[r["doc_id"]] = r
    lignes: list[dict] = []
    exclusions: list[str] = []
    for doc_id in sorted(par_doc):
        r = par_doc[doc_id]
        m = RE_ANSWER.match(str(r.get("sortie", "")))
        if not m:
            exclusions.append(f"{doc_id}:sortie_non_plate")
            continue
        maison, code, section = m.group(1), m.group(2), m.group(3)
        gist = str(r["gist"])
        if code not in gist or maison not in gist:
            exclusions.append(f"{doc_id}:cible_absente_du_gist")
            continue
        if str(r.get("code_attendu")) != code or str(r.get("section_fait")) != section:
            exclusions.append(f"{doc_id}:metadonnees_incoherentes")
            continue
        base = {
            "source_hash": r.get("source_hash"), "split": "train", "doc_id": doc_id,
            "gist": gist, "section_fait": section, "code_attendu": code,
            "controle_negatif": None,
        }
        def entree(question: str) -> str:
            return f"Gist :\n\nSection {section}. {gist}\n\nQuestion : {question}"
        sortie_rep = f"Le sceau de la maison {maison} porte le code {code}. (section {section})"
        citation = f"(section {section})"
        qs = [
            ("copie_code", "repondre", INSTR_REPONDRE,
             f"Quel est le code du sceau de la maison {maison} ?", sortie_rep),
            ("copie_code2", "repondre", INSTR_REPONDRE,
             f"Quelle est la valeur du code du sceau de la maison {maison} ?", sortie_rep),
            ("copie_section", "repondre", INSTR_REPONDRE,
             f"Dans quelle section le code {code} du sceau de la maison {maison} est-il mentionné ?",
             f"Le code {code} est mentionné à la section {section}. (section {section})"),
            ("copie_extraire", "extraire", INSTR_EXTRAIRE,
             f"Recopie exactement la phrase du gist qui mentionne le code {code} de la maison {maison}.",
             f"Le sceau de la maison {maison} porte le code {code}."),
        ]
        for genre, tache, instruction, question, sortie in qs:
            ex = {
                "id": f"copie-{doc_id}-{genre}", "tache": tache,
                "instruction": instruction, "entree": entree(question), "sortie": sortie,
                "citation": citation, "source_hash": base["source_hash"],
                "split": "train", "doc_id": doc_id, "question": question, "gist": gist,
                "section_fait": section, "code_attendu": code, "controle_negatif": None,
                "genre_supervision": genre,
            }
            cle = (ex["instruction"], ex["entree"], ex["sortie"])
            if cle in interdits:
                exclusions.append(f"{ex['id']}:collision_eval")
                continue
            interdits.add(cle)
            lignes.append(ex)
    stats = {
        "documents": len(par_doc), "lignes_copie": len(lignes),
        "par_genre": dict(collections.Counter(x["genre_supervision"] for x in lignes)),
        "exclusions": exclusions, "collisions_eval": sum(1 for e in exclusions if "collision" in e),
    }
    return lignes, stats


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Génère le train copie/lecture R31")
    ap.add_argument("--source", type=pathlib.Path,
                    default=RACINE / "work/hors-ligne-8h/r31-extra120/extra-pos.jsonl")
    ap.add_argument("--base-train", type=pathlib.Path,
                    default=RACINE / "work/hors-ligne-8h/r31-extra120/train-neg-extra.jsonl")
    ap.add_argument("--jeux-eval", type=pathlib.Path, nargs="*", default=[
        RACINE / "work/r31-jeux-courts/val.jsonl",
        RACINE / "work/r31-jeux-courts/test.jsonl",
        RACINE / "work/r31-jeux-courts/controles_negatifs.jsonl"])
    ap.add_argument("--sortie", type=pathlib.Path,
                    default=RACINE / "work/autonomie-1220/r31-copie/train-copie.jsonl")
    ap.add_argument("--meta", type=pathlib.Path,
                    default=RACINE / "work/autonomie-1220/r31-copie/meta.json")
    a = ap.parse_args(argv)
    source_rows = lire_jsonl(a.source)
    base_rows = lire_jsonl(a.base_train)
    eval_rows = []
    for p in a.jeux_eval:
        eval_rows.extend(lire_jsonl(p))
    lignes, stats = generer_lignes_copie(source_rows, eval_rows)
    rows = base_rows + lignes
    ids = [r.get("id") for r in rows]
    if len(ids) != len(set(ids)):
        raise SystemExit("identifiants dupliqués dans le train combiné")
    ecrire_jsonl(a.sortie, rows)
    meta = {
        "schema": "drave.r31-copie-lecture", "version": 1,
        "source": str(a.source), "source_sha256": hashlib.sha256(a.source.read_bytes()).hexdigest(),
        "base_train": str(a.base_train), "base_n": len(base_rows),
        "lignes_copie": len(lignes), "total_n": len(rows), **stats,
        "sortie": str(a.sortie), "sortie_sha256": hashlib.sha256(a.sortie.read_bytes()).hexdigest(),
        "jeux_eval": [str(p) for p in a.jeux_eval],
        "jeux_eval_sha256": {str(p): hashlib.sha256(p.read_bytes()).hexdigest()
                             for p in a.jeux_eval},
        "interdits": "aucune ligne copie ne recoupe (instruction, entree, sortie) d'un jeu d'évaluation",
    }
    a.meta.parent.mkdir(parents=True, exist_ok=True)
    js = json.dumps(meta, ensure_ascii=False, indent=1, allow_nan=False)
    json.loads(js, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    a.meta.write_text(js + "\n", encoding="utf-8")
    print(js)
    return 0


if __name__ == "__main__":
    sys.exit(main())
