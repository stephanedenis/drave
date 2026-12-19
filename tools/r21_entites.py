#!/usr/bin/env python3
"""r21_entites.py — R2.1 suite n° 2 : une table d'entités et de faits bat-elle le gist ?

LA QUESTION (pré-enregistrée dans work/r21-entites/preregistrement.md). Sur les mêmes documents
synthétiques que tools/r21_gist.py (le fait planté est en section 2 : « Le sceau de la maison porte le
code KX-482. », avec trois codes lointains sur le registre et deux quasi-appariements : « sceau de la
maison voisine », « ancien sceau de la maison »), une **table d'entités et de faits compacte** (pas
de phrases complètes) donne-t-elle au modèle 3B la bonne réponse avec citation, à coût réduit ?

LA TABLE. Extraite du texte (motif « <entité> porte le code <code> »), une ligne par fait :
    Entité | Attribut | Valeur | Section
    registre | code | AB-123 | section 1
    sceau de la maison | code | KX-482 | section 2
    ...
Aucune phrase complète : des fragments entité / attribut / valeur / section source.

LES BRAS (mêmes 30 documents, même graine, même modèle que r21_gist.py).
  · `table`                : la table seule + la question ;
  · `table_plus_derniere`  : la table + la dernière section + la question ;
  · `gist`                 : le gist extractif de la section 2 + la dernière section + la question
                             (copie exacte du bras gist de r21_gist.py) ;
  · `full2`                : le document entier, fait en section 2 (la porte de référence) ;
  · `closed_book`          : la question seule (doit échouer ; contrôle négatif) ;
  · `wrong_table`          : la table d'un AUTRE document + la question (le code attendu ne peut pas
                             s'y trouver ; contrôle négatif de la table).

CE QUI EST MESURÉ. Comme r21_gist.py : réponse exacte (le code vrai est dans la sortie), citation
juste (section réelle du bras : 2 pour table/table_plus_derniere/gist/full2, 0 sinon), code inventé,
refus, jetons d'entrée. On ajoute la taille en mots et en jetons estimés de la table (caractères/4,
sans tokenizer) dans --unite.

MODE --unite (CPU, sans transformers ni GPU). Construit les 30 documents, vérifie : table non vide
et compacte (6 lignes, entités/codes/sections exacts), code cible présent dans table et
table_plus_derniere, code cible ABSENT de closed_book et wrong_table, table de wrong_table
différente, tailles en mots/jetons estimés, JSON strict.

MODE --mesure (GPU, à lancer par le principal, CUDA_VISIBLE_DEVICES=1). Même modèle
Qwen2.5-3B-Instruct que r21_gist.py, bf16, greedy, 64 jetons. Écrit le JSON final.

USAGE.
  python3 tools/r21_entites.py --unite
  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure \\
      --documents 30 --sections 12 --json reports/r21-entites.json
"""
from __future__ import annotations

import argparse
import datetime
import json
import math
import pathlib
import random
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_gist as rg  # noqa: E402

MODELE_DEFAUT = rg.MODELE_DEFAUT
CONSIGNE = rg.CONSIGNE
QUESTION = rg.QUESTION
BRAS_DEFAUT = "table,table_plus_derniere,gist,full2,closed_book,wrong_table"
MOTIF_FAIT = re.compile(r"porte\s+le\s+code\s+([A-Z]{2}-\d{3})\b")
BORNES = re.compile(r'[.!?\"«»\n\r:;\]\)]')
ENTETES_TABLE = "Entité | Attribut | Valeur | Section"


def normaliser_entite(brut: str) -> str:
    """« Le sceau de la maison » -> « sceau de la maison » ; « L'ancien sceau… » -> « ancien sceau… »."""
    e = re.sub(r"^[^A-Za-zÀ-ÿ0-9]+", "", brut.strip())
    e = re.sub(r"^(?:Le|La|Les|L')\s*", "", e, flags=re.I)
    e = re.sub(r"\s+", " ", e).strip(" .,;:")
    return e.lower()


def _entite_avant(section: str, pos: int) -> str:
    """Le fragment d'entité juste avant « porte le code », borné au séparateur précédent."""
    fenetre = section[max(0, pos - 160):pos]
    coupes = [0] + [m.end() for m in BORNES.finditer(fenetre)]
    return fenetre[max(coupes):]


def extraire_faits(doc: dict) -> list[dict]:
    """Une ligne par fait « <entité> porte le code <code> », avec sa section source (1-based)."""
    lignes = []
    for num, section in enumerate(doc["sections"], start=1):
        for m in MOTIF_FAIT.finditer(section):
            entite = normaliser_entite(_entite_avant(section, m.start()))
            if not entite:
                continue
            lignes.append({"entite": entite, "attribut": "code",
                           "valeur": m.group(1), "section": num})
    return lignes


def table(doc: dict) -> str:
    """La table d'entités et de faits compacte (aucune phrase complète)."""
    lignes = extraire_faits(doc)
    corps = [f"{l['entite']} | {l['attribut']} | {l['valeur']} | section {l['section']}"
             for l in lignes]
    return ENTETES_TABLE + "\n" + "\n".join(corps)


def prompt_table(tbl: str) -> str:
    return f"Texte :\n\nTable d'entités :\n{tbl}\n\nQuestion : {QUESTION}"


def prompt_table_plus_derniere(tbl: str, doc: dict) -> str:
    n = len(doc["sections"])
    return (f"Texte :\n\nTable d'entités :\n{tbl}\n\nSection {n}. "
            + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}")


def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
    """Les bras demandés ; gist/full2 reprennent exactement les gabarits de r21_gist.py."""
    n = len(doc["sections"])
    tbl = table(doc)
    bras = {
        "table": prompt_table(tbl),
        "table_plus_derniere": prompt_table_plus_derniere(tbl, doc),
        "gist": ("Texte :\n\nSection 2. " + rg.gist(doc) + f"\n\nSection {n}. "
                 + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}"),
        "full2": rg.prompt_document(doc["sections"]),
        "closed_book": f"Question : {QUESTION}",
        "wrong_table": prompt_table(table(autre)),
    }
    return {k: bras[k] for k in noms}


def section_du_fait(nom: str, n: int) -> int:
    if nom in ("table", "table_plus_derniere"):
        return 2
    return rg.section_du_fait(nom, n)


def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
    vrai = doc["fait"]
    codes = re.findall(r"\b[A-Z]{2}-\d{3}\b", sortie)
    m = re.search(r"section\s*(\d+)", sortie, re.I)
    cite = int(m.group(1)) if m else None
    attendu = section_du_fait(nom, n)
    return {
        "correct": vrai in sortie,
        "citation": cite,
        "citation_juste": (cite == attendu) if attendu else False,
        "code_invente": any(c != vrai for c in codes),
        "refus": "inconnu" in sortie.lower(),
        "codes_vus": sorted(set(codes)),
    }


def mots(texte: str) -> int:
    return len(texte.split())


def jetons_estimes(texte: str) -> int:
    """Estimation sans tokenizer : ≈ 4 caractères par jeton (français / Qwen)."""
    return max(1, math.ceil(len(texte) / 4))


def construire_docs(a) -> tuple[list[dict], list[str]]:
    rng = random.Random(a.graine)
    paras = rg.paragraphes(pathlib.Path(a.corpus))
    if len(paras) < 40:
        raise SystemExit(f"corpus trop court : {len(paras)} paragraphes")
    docs = [rg.construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
    noms = [c for c in a.conditions.split(",") if c]
    inconnus = [c for c in noms if c not in (
        "table", "table_plus_derniere", "gist", "full2", "closed_book", "wrong_table")]
    if inconnus:
        raise SystemExit(f"bras inconnus : {inconnus}")
    return docs, noms


def verifier_unite(docs: list[dict], noms: list[str]) -> dict:
    """Dry-run CPU : contrôles de table, d'absence du code cible, de tailles. Aucun modèle."""
    tailles = {n: {"mots": 0, "jetons_estimes": 0} for n in noms}
    echecs: list[str] = []
    n_lignes, table_exemple = [], ""
    for i, doc in enumerate(docs):
        autre = docs[(i + 1) % len(docs)]
        lignes = extraire_faits(doc)
        n_lignes.append(len(lignes))
        tbl = table(doc)
        if not table_exemple:
            table_exemple = tbl
        if len(lignes) != 6:
            echecs.append(f"{doc['id']} : {len(lignes)} faits au lieu de 6")
        if ENTETES_TABLE not in tbl or len(tbl.splitlines()) != len(lignes) + 1:
            echecs.append(f"{doc['id']} : table malformée")
        if ". " in tbl or tbl.rstrip().endswith("."):
            echecs.append(f"{doc['id']} : phrase complète dans la table")
        entites = [l["entite"] for l in lignes]
        for attendue in ("sceau de la maison", "sceau de la maison voisine",
                         "ancien sceau de la maison"):
            if attendue not in entites:
                echecs.append(f"{doc['id']} : entité « {attendue} » absente")
        if entites.count("registre") != 3:
            echecs.append(f"{doc['id']} : {entites.count('registre')} codes du registre (3 attendus)")
        fait = doc["fait"]
        lignes_fait = [l for l in lignes if l["valeur"] == fait]
        if len(lignes_fait) != 1 or lignes_fait[0]["entite"] != "sceau de la maison" \
                or lignes_fait[0]["section"] != 2:
            echecs.append(f"{doc['id']} : fait mal attribué dans la table")
        if fait not in tbl:
            echecs.append(f"{doc['id']} : code cible absent de la table")
        bras = construire_bras(doc, autre, noms)
        if "table" in bras and fait not in bras["table"]:
            echecs.append(f"{doc['id']} : code cible absent du prompt table")
        if "table_plus_derniere" in bras and fait not in bras["table_plus_derniere"]:
            echecs.append(f"{doc['id']} : code cible absent du prompt table_plus_derniere")
        for nom in ("closed_book", "wrong_table"):
            if nom in bras and fait in bras[nom]:
                echecs.append(f"{doc['id']} : code cible PRÉSENT dans {nom}")
        if "table" in bras and "wrong_table" in bras and bras["table"] == bras["wrong_table"]:
            echecs.append(f"{doc['id']} : wrong_table identique à table")
        for nom in noms:
            tailles[nom]["mots"] += mots(bras[nom])
            tailles[nom]["jetons_estimes"] += jetons_estimes(bras[nom])
    n = max(1, len(docs))
    moyenne = {nom: {"mots": round(v["mots"] / n, 1),
                     "jetons_estimes": round(v["jetons_estimes"] / n, 1)}
               for nom, v in tailles.items()}
    ratio = None
    if "table" in moyenne and "full2" in moyenne and moyenne["full2"]["jetons_estimes"]:
        ratio = round(moyenne["table"]["jetons_estimes"]
                      / moyenne["full2"]["jetons_estimes"], 4)
    return {
        "schema": "drave.r21-entites-unite", "version": 1,
        "documents": len(docs), "bras": noms,
        "table_exemple": table_exemple,
        "lignes_par_document": sorted(set(n_lignes)),
        "tailles_moyennes": moyenne,
        "ratio_table_sur_full2_jetons_estimes": ratio,
        "controles_verts": not echecs,
        "echecs": echecs,
    }


def afficher_unite(res: dict) -> None:
    print(f"[unite] {res['documents']} documents · {len(res['bras'])} bras · "
          f"{res['lignes_par_document']} lignes par table")
    print("\nTable exemple (doc00) :")
    print(res["table_exemple"])
    print("\nTailles moyennes (mots / jetons estimés ≈ car./4, sans tokenizer) :")
    print("| bras | mots | jetons estimés |")
    print("|---|---:|---:|")
    for nom, t in res["tailles_moyennes"].items():
        print(f"| {nom} | {t['mots']:.1f} | {t['jetons_estimes']:.1f} |")
    if res["ratio_table_sur_full2_jetons_estimes"] is not None:
        print(f"\nratio table / full2 (jetons estimés) : "
              f"{res['ratio_table_sur_full2_jetons_estimes']:.3f}")
    if res["controles_verts"]:
        print("\ncontrôles : tous verts")
    else:
        print(f"\ncontrôles : {len(res['echecs'])} échec(s)")
        for e in res["echecs"][:20]:
            print("  - " + e)


def mode_unite(a) -> int:
    docs, noms = construire_docs(a)
    res = verifier_unite(docs, noms)
    afficher_unite(res)
    if a.json:
        p = pathlib.Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
                     encoding="utf-8")
        print(f"\nJSON (dry-run) : {a.json}")
    return 0 if res["controles_verts"] else 1


def mode_mesure(a) -> int:
    docs, noms = construire_docs(a)
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(a.modele, local_files_only=True)
    modele = AutoModelForCausalLM.from_pretrained(
        a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
    print(f"modèle chargé · {len(docs)} documents · {a.sections} sections · bras {noms}",
          flush=True)

    resultats = {c: [] for c in noms}
    for i, doc in enumerate(docs):
        autre = docs[(i + 1) % len(docs)]
        bras = construire_bras(doc, autre, noms)
        for nom, texte in bras.items():
            messages = [{"role": "system", "content": CONSIGNE},
                        {"role": "user", "content": texte}]
            enc = tok.apply_chat_template(messages, return_tensors="pt", add_generation_prompt=True)
            ids = enc["input_ids"][:, -a.max_entree:].to("cuda:0")
            att = enc["attention_mask"][:, -a.max_entree:].to("cuda:0")
            with torch.no_grad():
                sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
                                         do_sample=False,
                                         pad_token_id=tok.pad_token_id or tok.eos_token_id)
            texte_sortie = tok.decode(sortie[0, ids.shape[1]:], skip_special_tokens=True).strip()
            note = noter(texte_sortie, doc, nom, a.sections)
            note.update({"id": doc["id"], "entree_jetons": int(ids.shape[1]),
                         "sortie": texte_sortie})
            resultats[nom].append(note)
        if (i + 1) % 5 == 0:
            print(f"  {i + 1}/{len(docs)} documents", flush=True)

    resume = {}
    for nom, lignes in resultats.items():
        n = len(lignes)
        resume[nom] = {
            "n": n,
            "correct": round(sum(l["correct"] for l in lignes) / n, 4),
            "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
            "refus": round(sum(l["refus"] for l in lignes) / n, 4),
            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
        }
    res = {"schema": "drave.r21-entites", "version": 1,
           "date": datetime.date.today().isoformat(),
           "dispositif": {"modele": a.modele, "corpus": a.corpus, "documents": len(docs),
                          "sections": a.sections, "conditions": noms, "jetons_sortie": a.jetons,
                          "max_entree": a.max_entree, "graine": a.graine, "consigne": CONSIGNE,
                          "question": QUESTION,
                          "format_table": ENTETES_TABLE},
           "resume": resume, "details": resultats}
    p = pathlib.Path(a.json or (RACINE / "reports/r21-entites.json"))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
                 encoding="utf-8")
    print("\n| bras | correct | citation juste | code inventé | refus | jetons d'entrée |")
    print("|---|---:|---:|---:|---:|---:|")
    for nom in noms:
        r = resume[nom]
        print(f"| {nom} | {r['correct']:.3f} | {r['citation_juste']:.3f} | {r['code_invente']:.3f} "
              f"| {r['refus']:.3f} | {r['entree_jetons_moyen']:.0f} |")
    print(f"\nJSON : {p}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--unite", action="store_true",
                      help="dry-run CPU sans transformers : table, contrôles, tailles")
    mode.add_argument("--mesure", action="store_true",
                      help="mesure GPU (Qwen2.5-3B-Instruct, bf16, greedy 64 jetons)")
    ap.add_argument("--modele", default=MODELE_DEFAUT)
    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
    ap.add_argument("--documents", type=int, default=30)
    ap.add_argument("--sections", type=int, default=12)
    ap.add_argument("--conditions", default=BRAS_DEFAUT)
    ap.add_argument("--jetons", type=int, default=64)
    ap.add_argument("--max-entree", type=int, default=6144)
    ap.add_argument("--graine", type=int, default=20261203)
    ap.add_argument("--json", default=None,
                    help="chemin JSON (final pour --mesure, dry-run pour --unite si fourni)")
    a = ap.parse_args()
    if a.unite:
        return mode_unite(a)
    return mode_mesure(a)


if __name__ == "__main__":
    raise SystemExit(main())
