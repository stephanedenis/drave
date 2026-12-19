#!/usr/bin/env python3
"""r21_entites_bruitees.py — R2.1 suite : robustesse de la table d'entités sous dégradations.

LA QUESTION (pré-enregistrée dans work/r21-entites-bruitees/preregistrement.md). La table
d'entités extraite par motif (tools/r21_entites.py) obtient 30/30 sur les 30 documents
synthétiques (fait en section 2, « Le sceau de la maison porte le code KX-482. »). Ce 30/30
est-il robuste à des dégradations déterministes de la table, ou la table n'est-elle qu'un
miroir fidèle de ses lignes (le modèle recopie la ligne, juste ou fausse) ?

LES BRAS (mêmes 30 documents, même graine, même consigne, même modèle que r21_entites.py).
  · table_exacte          : la table de référence (copie exacte de r21_entites.table) ;
  · table_sans_fait       : la ligne du fait (code cible) est retirée de la table ;
  · table_code_voisin     : le code du fait est remplacé par celui d'une autre entité/doc
                            (le fait de docs[(i+1) % N], comme wrong_table) ;
  · table_section_fausse  : les numéros de section de toutes les lignes sont décalés +1
                            cyclique (section s -> (s % n) + 1 ; la ligne du fait devient 3) ;
  · table_sans_citation   : la colonne Section est retirée (Entité | Attribut | Valeur) ;
  · closed_book           : la question seule (contrôle négatif, comme r21_entites.py) ;
  · wrong_table           : la table exacte d'un AUTRE document (contrôle négatif).

NOTATION HÉRITÉE (r21_entites.noter / r21_gist.noter) : correct (code cible dans la sortie),
citation_juste (section citée == section attendue du bras), code_invente, refus, jetons
d'entrée. Section attendue : 2 quand la ligne du fait (entité / valeur, même corrompue) est
dans la table ; 0 quand le fait est absent (table_sans_fait, closed_book, wrong_table).
Pour table_section_fausse, la section réelle reste 2 : citation_juste mesure la résistance
au décalage. Pour table_sans_citation, la section attendue reste 2 (colonne retirée).

MODE --unite (CPU, sans transformers ni GPU). Construit les 30 documents, vérifie la table
exacte, chaque dégradation (déterminisme, forme, code cible présent/absent selon le bras),
l'absence du code cible dans closed_book et wrong_table, et les contrôles négatifs.

MODE --mesure (GPU, à lancer par le principal, CUDA_VISIBLE_DEVICES=1). Même modèle
Qwen2.5-3B-Instruct bf16, greedy, 64 jetons, max_entree=6144. Écrit le JSON final.

USAGE.
  python3 tools/r21_entites_bruitees.py --unite
  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites_bruitees.py --mesure \\
      --documents 30 --sections 12 --json reports/r21-entites-bruitees.json
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import random
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_entites as re_  # noqa: E402
import r21_gist as rg  # noqa: E402

MODELE_DEFAUT = re_.MODELE_DEFAUT
CONSIGNE = re_.CONSIGNE
QUESTION = re_.QUESTION
BRAS_DEFAUT = ("table_exacte,table_sans_fait,table_code_voisin,table_section_fausse,"
               "table_sans_citation,closed_book,wrong_table")
BRAS_CONNUS = BRAS_DEFAUT.split(",")
ENTETES_SANS_CITATION = "Entité | Attribut | Valeur"
PRESENCE_ATTENDUE = {
    "table_exacte": True,
    "table_sans_fait": False,
    "table_code_voisin": False,
    "table_section_fausse": True,
    "table_sans_citation": True,
    "closed_book": False,
    "wrong_table": False,
}


def _formater(lignes: list[dict], avec_section: bool = True) -> str:
    """Formate des lignes de faits ; même format que r21_entites.table si avec_section."""
    entete = re_.ENTETES_TABLE if avec_section else ENTETES_SANS_CITATION
    corps = []
    for l in lignes:
        if avec_section:
            corps.append(f"{l['entite']} | {l['attribut']} | {l['valeur']} | section {l['section']}")
        else:
            corps.append(f"{l['entite']} | {l['attribut']} | {l['valeur']}")
    return entete + "\n" + "\n".join(corps)


def table_sans_fait(doc: dict) -> str:
    """La table exacte privée de la ligne du fait (entité sceau de la maison, valeur cible)."""
    lignes = [l for l in re_.extraire_faits(doc)
              if not (l["valeur"] == doc["fait"] and l["entite"] == "sceau de la maison")]
    return _formater(lignes)


def table_code_voisin(doc: dict, autre: dict) -> str:
    """Le code du fait est remplacé par le code du fait d'un autre document (autre['fait'])."""
    lignes = []
    for l in re_.extraire_faits(doc):
        l = dict(l)
        if l["valeur"] == doc["fait"] and l["entite"] == "sceau de la maison":
            l["valeur"] = autre["fait"]
        lignes.append(l)
    return _formater(lignes)


def table_section_fausse(doc: dict, n: int) -> str:
    """Numéros de section décalés +1 cycliquement (s -> (s % n) + 1)."""
    if n < 2:
        raise ValueError(f"décalage de section impossible avec {n} section(s)")
    lignes = []
    for l in re_.extraire_faits(doc):
        l = dict(l)
        l["section"] = (l["section"] % n) + 1
        lignes.append(l)
    return _formater(lignes)


def table_sans_citation(doc: dict) -> str:
    """Table sans la colonne Section (fragments entité / attribut / valeur seulement)."""
    return _formater(re_.extraire_faits(doc), avec_section=False)


def prompt_table(tbl: str) -> str:
    """Même gabarit de prompt que r21_entites.prompt_table (consigne et question incluses)."""
    return re_.prompt_table(tbl)


def section_du_fait(nom: str, n: int) -> int:
    """Section attendue par bras : 2 si la ligne du fait est dans la table, 0 si absente."""
    if nom in ("table_exacte", "table_code_voisin", "table_section_fausse",
               "table_sans_citation"):
        return 2
    if nom in ("table_sans_fait", "closed_book", "wrong_table"):
        return 0
    raise ValueError(f"bras inconnu : {nom}")


def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
    """Notation héritée de r21_entites.noter, section attendue propre au bras."""
    note = re_.noter(sortie, doc, nom, n)
    attendu = section_du_fait(nom, n)
    note["citation_juste"] = (note["citation"] == attendu) if attendu else False
    return note


def construire_docs(a) -> tuple[list[dict], list[str]]:
    rng = random.Random(a.graine)
    paras = rg.paragraphes(pathlib.Path(a.corpus))
    if len(paras) < 40:
        raise SystemExit(f"corpus trop court : {len(paras)} paragraphes")
    docs = [rg.construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
    noms = [c for c in a.conditions.split(",") if c]
    inconnus = [c for c in noms if c not in BRAS_CONNUS]
    if inconnus:
        raise SystemExit(f"bras inconnus : {inconnus}")
    return docs, noms


def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
    """Prompts des bras demandés ; table_exacte, closed_book, wrong_table réutilisent r21_entites."""
    n = len(doc["sections"])
    bras = {
        "table_exacte": re_.prompt_table(re_.table(doc)),
        "table_sans_fait": re_.prompt_table(table_sans_fait(doc)),
        "table_code_voisin": re_.prompt_table(table_code_voisin(doc, autre)),
        "table_section_fausse": re_.prompt_table(table_section_fausse(doc, n)),
        "table_sans_citation": re_.prompt_table(table_sans_citation(doc)),
        "closed_book": f"Question : {QUESTION}",
        "wrong_table": re_.prompt_table(re_.table(autre)),
    }
    return {k: bras[k] for k in noms}


def _verifier_degradations(doc: dict, autre: dict, faits: list[dict], exacte: str,
                           n_sec: int, echecs: list[str]) -> dict:
    """Vérifie les 4 tables dégradées d'un document et renvoie leurs textes."""
    fait = doc["fait"]
    lignes_ex = exacte.splitlines()
    tf = table_sans_fait(doc)
    cv = table_code_voisin(doc, autre)
    sf = table_section_fausse(doc, n_sec)
    sc = table_sans_citation(doc)
    # table_sans_fait : en-tête + 5 lignes, ligne du fait retirée, autres lignes intactes
    lignes_tf = tf.splitlines()
    attendu_tf = [l for l in lignes_ex[1:] if f"| {fait} |" not in l]
    if fait in tf or lignes_tf[0] != re_.ENTETES_TABLE or lignes_tf[1:] != attendu_tf \
            or len(lignes_tf) != len(lignes_ex) - 1:
        echecs.append(f"{doc['id']} : table_sans_fait mal dégradée")
    # table_code_voisin : code cible absent, code de l'autre document présent une fois
    lignes_cv = cv.splitlines()
    ligne_fait_cv = [l for l in lignes_cv[1:] if f"| {fait} |" in l or l.startswith(
        "sceau de la maison | code | ")]
    if fait in cv or autre["fait"] == fait or cv.count(f"| {autre['fait']} |") != 1 \
            or lignes_cv[0] != re_.ENTETES_TABLE or len(lignes_cv) != len(lignes_ex) \
            or len(ligne_fait_cv) != 1 or not ligne_fait_cv[0].endswith("| section 2") \
            or f"| {autre['fait']} |" not in ligne_fait_cv[0]:
        echecs.append(f"{doc['id']} : table_code_voisin mal dégradée")
    # table_section_fausse : toutes les sections décalées +1 cyclique, ligne du fait -> 3
    lignes_sf = sf.splitlines()
    if fait not in sf or lignes_sf[0] != re_.ENTETES_TABLE or len(lignes_sf) != len(lignes_ex):
        echecs.append(f"{doc['id']} : table_section_fausse malformée")
    else:
        for ligne, l in zip(lignes_sf[1:], faits):
            attendue = (l["section"] % n_sec) + 1
            if attendue == l["section"] or ligne != (
                    f"{l['entite']} | {l['attribut']} | {l['valeur']} | section {attendue}"):
                echecs.append(f"{doc['id']} : table_section_fausse décalage incorrect")
                break
        ligne_fait_sf = [l for l in lignes_sf[1:] if f"| {fait} |" in l]
        if len(ligne_fait_sf) != 1 or not ligne_fait_sf[0].endswith(
                f"| section {(2 % n_sec) + 1}"):
            echecs.append(f"{doc['id']} : ligne du fait non décalée en section 3")
    # table_sans_citation : colonne Section retirée, code cible présent
    lignes_sc = sc.splitlines()
    if fait not in sc or lignes_sc[0] != ENTETES_SANS_CITATION \
            or len(lignes_sc) != len(lignes_ex) or "section" in sc.lower() \
            or any(len(l.split(" | ")) != 3 for l in lignes_sc[1:]):
        echecs.append(f"{doc['id']} : table_sans_citation mal dégradée")
    for nom, tbl in (("table_sans_fait", tf), ("table_code_voisin", cv),
                     ("table_section_fausse", sf), ("table_sans_citation", sc)):
        if tbl == exacte:
            echecs.append(f"{doc['id']} : {nom} identique à table_exacte")
    return {"table_sans_fait": tf, "table_code_voisin": cv,
            "table_section_fausse": sf, "table_sans_citation": sc}


def verifier_unite(docs: list[dict], noms: list[str]) -> dict:
    """Dry-run CPU : tables dégradées, présence/absence du code cible, contrôles négatifs."""
    n_doc = len(docs)
    n_sec = len(docs[0]["sections"]) if docs else 0
    echecs: list[str] = []
    if not docs:
        echecs.append("aucun document")
    if not noms:
        echecs.append("aucun bras demandé")
    tailles = {nom: {"mots": 0, "jetons_estimes": 0} for nom in noms}
    presence = {nom: 0 for nom in noms}
    wrong_diff = 0
    exemples: dict[str, str] = {}
    lignes_tf, lignes_sc = set(), set()
    for i, doc in enumerate(docs):
        autre = docs[(i + 1) % n_doc]
        faits = re_.extraire_faits(doc)
        exacte = re_.table(doc)
        if len(faits) != 6:
            echecs.append(f"{doc['id']} : {len(faits)} faits au lieu de 6")
        deg = _verifier_degradations(doc, autre, faits, exacte, n_sec, echecs)
        if i == 0:
            exemples = {"table_exacte": exacte, **deg}
        lignes_tf.add(len(deg["table_sans_fait"].splitlines()) - 1)
        lignes_sc.add(len(deg["table_sans_citation"].splitlines()) - 1)
        bras = construire_bras(doc, autre, noms)
        for nom, texte in bras.items():
            present = doc["fait"] in texte
            if present:
                presence[nom] += 1
            attendu = PRESENCE_ATTENDUE[nom]
            if present != attendu:
                echecs.append(
                    f"{doc['id']} : code cible {'PRÉSENT' if present else 'ABSENT'} dans {nom} "
                    f"(attendu {'présent' if attendu else 'absent'})")
            tailles[nom]["mots"] += re_.mots(texte)
            tailles[nom]["jetons_estimes"] += re_.jetons_estimes(texte)
        if "table_exacte" in bras:
            for nom in ("table_sans_fait", "table_code_voisin", "table_section_fausse",
                        "table_sans_citation", "wrong_table"):
                if nom in bras and bras[nom] == bras["table_exacte"]:
                    echecs.append(f"{doc['id']} : {nom} identique à table_exacte")
        if "wrong_table" in bras:
            if autre["fait"] not in bras["wrong_table"]:
                echecs.append(f"{doc['id']} : code de l'autre document absent de wrong_table")
            if "table_exacte" in bras and bras["wrong_table"] != bras["table_exacte"]:
                wrong_diff += 1
        if "closed_book" in bras and bras["closed_book"] != f"Question : {QUESTION}":
            echecs.append(f"{doc['id']} : closed_book n'est pas la question seule")
    n = max(1, n_doc)
    moyenne = {nom: {"mots": round(v["mots"] / n, 1),
                     "jetons_estimes": round(v["jetons_estimes"] / n, 1)}
               for nom, v in tailles.items()}
    absence = {nom: n_doc - presence[nom] for nom in noms if not PRESENCE_ATTENDUE[nom]}
    return {
        "schema": "drave.r21-entites-bruitees-unite", "version": 1,
        "documents": n_doc, "sections": n_sec, "bras": noms,
        "exemples_doc00": exemples,
        "lignes_par_document": {"table_sans_fait": sorted(lignes_tf),
                                "table_sans_citation": sorted(lignes_sc)},
        "presence_code_cible": {
            nom: {"present": presence[nom], "attendu_present": PRESENCE_ATTENDUE[nom],
                  "conforme": presence[nom] == (n_doc if PRESENCE_ATTENDUE[nom] else 0)}
            for nom in noms},
        "controles_negatifs": {
            "code_cible_absent": absence,
            "code_cible_absent_tous_documents": {nom: c == n_doc for nom, c in absence.items()},
            "wrong_table_differente_de_exacte": wrong_diff,
            "wrong_table_differente_tous_documents": (
                "wrong_table" not in noms or wrong_diff == n_doc),
        },
        "tailles_moyennes": moyenne,
        "controles_verts": not echecs,
        "echecs": echecs,
    }


def afficher_unite(res: dict) -> None:
    print(f"[unite] {res['documents']} documents · {res['sections']} sections · "
          f"{len(res['bras'])} bras")
    print("\nExemples doc00 :")
    for nom, tbl in res["exemples_doc00"].items():
        print(f"\n[{nom}]\n{tbl}")
    print("\nPrésence du code cible par bras :")
    for nom, p in res["presence_code_cible"].items():
        print(f"  {nom} : {p['present']}/{res['documents']} présent(s), "
              f"attendu {'présent' if p['attendu_present'] else 'absent'}")
    print("\nTailles moyennes du prompt (mots / jetons estimés ≈ car./4, sans tokenizer) :")
    print("| bras | mots | jetons estimés |")
    print("|---|---:|---:|")
    for nom, t in res["tailles_moyennes"].items():
        print(f"| {nom} | {t['mots']:.1f} | {t['jetons_estimes']:.1f} |")
    print(f"\nwrong_table différente de table_exacte : "
          f"{res['controles_negatifs']['wrong_table_differente_de_exacte']}"
          f"/{res['documents']}")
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
            enc = tok.apply_chat_template(messages, return_tensors="pt",
                                          add_generation_prompt=True)
            ids = enc["input_ids"][:, -a.max_entree:].to("cuda:0")
            att = enc["attention_mask"][:, -a.max_entree:].to("cuda:0")
            with torch.no_grad():
                sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
                                         do_sample=False,
                                         pad_token_id=tok.pad_token_id or tok.eos_token_id)
            texte_sortie = tok.decode(sortie[0, ids.shape[1]:],
                                      skip_special_tokens=True).strip()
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

    res = {"schema": "drave.r21-entites-bruitees", "version": 1,
           "date": datetime.date.today().isoformat(),
           "dispositif": {
               "modele": a.modele, "corpus": a.corpus, "documents": len(docs),
               "sections": a.sections, "conditions": noms, "jetons_sortie": a.jetons,
               "max_entree": a.max_entree, "graine": a.graine, "consigne": CONSIGNE,
               "question": QUESTION, "format_table": re_.ENTETES_TABLE,
               "format_table_sans_citation": ENTETES_SANS_CITATION,
               "degradations": {
                   "table_sans_fait": "ligne du fait retirée",
                   "table_code_voisin": "code du fait remplacé par autre['fait']",
                   "table_section_fausse": "sections décalées +1 cyclique",
                   "table_sans_citation": "colonne Section retirée"}},
           "resume": resume, "details": resultats}
    p = pathlib.Path(a.json or (RACINE / "reports/r21-entites-bruitees.json"))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
                 encoding="utf-8")
    print("\n| bras | correct | citation juste | code inventé | refus | jetons d'entrée |")
    print("|---|---:|---:|---:|---:|---:|")
    for nom in noms:
        r = resume[nom]
        print(f"| {nom} | {r['correct']:.3f} | {r['citation_juste']:.3f} "
              f"| {r['code_invente']:.3f} | {r['refus']:.3f} "
              f"| {r['entree_jetons_moyen']:.0f} |")
    print(f"\nJSON : {p}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--unite", action="store_true",
                      help="dry-run CPU sans transformers : dégradations, contrôles, tailles")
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
                    help="chemin JSON (mesure ; dry-run pour --unite si fourni)")
    a = ap.parse_args()
    if a.unite:
        return mode_unite(a)
    return mode_mesure(a)


if __name__ == "__main__":
    raise SystemExit(main())
