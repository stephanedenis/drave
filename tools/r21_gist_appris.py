#!/usr/bin/env python3
"""r21_gist_appris.py — R2.1 suite n° 1 : le gist appris (résumé du modèle) et sa perte.

LA QUESTION (pré-enregistrée dans work/r21-gist-appris/preregistrement.md). Sur les documents
synthétiques de tools/r21_gist.py (le fait planté est en section 2 : « Le sceau de la maison porte
le code KX-482. », avec trois codes lointains du registre et deux quasi-appariements : « sceau de
la maison voisine », « ancien sceau de la maison »), que devient le gist si on remplace le gist
**extractif** (phrase du fait ± 1) par un **résumé appris du modèle** (2 phrases, entités et codes
exacts) ?

DEUX PASSES (GPU, Qwen2.5-3B-Instruct bf16 greedy, 64 jetons).
  1. Résumé : le modèle résume la section 2 (et, pour `gist_appris_plus_derniere`, la dernière
     section — la région compagnonne) avec la consigne « Résume en 2 phrases. Garde les entités et
     codes exacts. ».
  2. Réponse : chaque bras répond à la question avec la consigne et le format EXACTS de
     r21_gist.py (citation « (section N) », refus « inconnu »).

LES BRAS.
  · `gist_extractif` : gabarit exact du bras gist de r21_gist.py — gist extractif de la section 2
                       + dernière section + question ;
  · `gist_appris`    : résumé appris de la section 2 seule À LA PLACE du gist extractif, même
                       gabarit (Section 2. <résumé> + Section N. <dernière section> + question) ;
  · `gist_appris_plus_derniere` : résumé appris de la section 2 + résumé appris de la région
                       compagnonne (dernière section) À LA PLACE des deux régions
                       (Section 2. <résumé> + Section N. <résumé> + question) ;
  · `full2`          : document entier, fait en section 2 (porte de référence) ;
  · `closed_book`    : question seule (doit échouer ; contrôle négatif) ;
  · `wrong_gist`     : résumé appris de la section 2 d'un AUTRE document + dernière section du
                       document courant + question (le code cible ne peut pas s'y trouver).

CE QUI EST MESURÉ. Fidélité du résumé au fait (code cible présent dans le résumé), réponse exacte,
citation juste (section réelle du bras), code inventé, refus, jetons d'entrée de la réponse,
jetons du résumé (entrée + sortie) et coût total — plus la perte par rapport à `gist_extractif`.

MODE --unite (CPU, sans transformers ni GPU). Construit les 30 documents, vérifie la structure,
les contrôles négatifs `closed_book`/`wrong_gist` (code cible ABSENT sur 30/30), l'égalité de
`gist_extractif`/`full2` avec r21_gist.py et les prompts (résumés factices de contrôle, étiquetés
stubs CPU — PAS des résumés du modèle), JSON strict.

MODE --mesure (GPU, à lancer par le principal, CUDA_VISIBLE_DEVICES=1). Deux passes : résumé puis
réponse, Qwen2.5-3B-Instruct bf16 greedy, 64 jetons. Écrit le JSON final.
Aucun chiffre modèle n'est inventé ici : le JSON de mesure n'existe qu'après ce run.

USAGE.
  python3 tools/r21_gist_appris.py --unite
  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist_appris.py --mesure \\
      --documents 30 --sections 12 --json reports/r21-gist-appris.json
"""
from __future__ import annotations

import argparse
import datetime
import json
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
CONSIGNE_RESUME = "Résume en 2 phrases. Garde les entités et codes exacts."
BRAS_DEFAUT = ("gist_extractif,gist_appris,gist_appris_plus_derniere,"
               "full2,closed_book,wrong_gist")
BRAS = ("gist_extractif", "gist_appris", "gist_appris_plus_derniere",
        "full2", "closed_book", "wrong_gist")
# Correspondance vers les noms de r21_gist.py pour réutiliser section_du_fait et noter.
VERS_R21_GIST = {"gist_extractif": "gist", "gist_appris": "gist",
                 "gist_appris_plus_derniere": "gist", "full2": "full2",
                 "closed_book": "closed_book", "wrong_gist": "wrong_gist"}
MOTIF_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")
GABARIT_RESUME_S2 = "Section 2.\n<texte de la section 2>"
GABARIT_RESUME_DERNIERE = "Section N.\n<texte de la section N>"


def prompt_resume_section(texte: str, numero: int) -> str:
    """Le prompt de la passe résumé pour une section donnée."""
    return f"Section {numero}.\n{texte}"


def resume_stub(doc: dict) -> str:
    """Résumé FACTICE de contrôle (CPU seulement, PAS un résumé du modèle) : simule un résumé
    fidèle qui garde le code du fait."""
    return "Résumé factice de contrôle (stub CPU) : " + doc["phrase_fait"]


def resume_derniere_stub(doc: dict) -> str:
    """Résumé factice de la dernière section (stub CPU, pas un résumé du modèle)."""
    return "Résumé factice de contrôle (stub CPU) de la dernière section."


def prompt_gist_appris(doc: dict, resume_s2: str) -> str:
    n = len(doc["sections"])
    return ("Texte :\n\nSection 2. " + resume_s2 + f"\n\nSection {n}. "
            + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}")


def prompt_gist_appris_plus_derniere(doc: dict, resume_s2: str,
                                     resume_derniere: str) -> str:
    n = len(doc["sections"])
    return ("Texte :\n\nSection 2. " + resume_s2 + f"\n\nSection {n}. "
            + resume_derniere + f"\n\nQuestion : {QUESTION}")


def prompt_wrong_gist_appris(doc: dict, resume_autre_s2: str) -> str:
    n = len(doc["sections"])
    return ("Texte :\n\nSection 2. " + resume_autre_s2 + f"\n\nSection {n}. "
            + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}")


def construire_bras(doc: dict, autre: dict, noms: list[str],
                    resume_s2: str | None = None,
                    resume_s2_autre: str | None = None,
                    resume_derniere: str | None = None) -> dict:
    """Les bras demandés ; par défaut les résumés sont les stubs CPU (jamais un modèle)."""
    r2 = resume_stub(doc) if resume_s2 is None else resume_s2
    r2_autre = resume_stub(autre) if resume_s2_autre is None else resume_s2_autre
    rd = resume_derniere_stub(doc) if resume_derniere is None else resume_derniere
    bras = {
        "gist_extractif": rg.construire_bras(doc, autre, ["gist"])["gist"],
        "gist_appris": prompt_gist_appris(doc, r2),
        "gist_appris_plus_derniere": prompt_gist_appris_plus_derniere(doc, r2, rd),
        "full2": rg.prompt_document(doc["sections"]),
        "closed_book": f"Question : {QUESTION}",
        "wrong_gist": prompt_wrong_gist_appris(doc, r2_autre),
    }
    return {k: bras[k] for k in noms}


def section_du_fait(nom: str, n: int) -> int:
    return rg.section_du_fait(VERS_R21_GIST.get(nom, nom), n)


def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
    return rg.noter(sortie, doc, VERS_R21_GIST.get(nom, nom), n)


def codes_dans(texte: str) -> list[str]:
    return sorted(set(MOTIF_CODE.findall(texte)))


def fidele(resume: str, doc: dict) -> bool:
    """Fidélité au fait : le code cible est présent dans le résumé."""
    return doc["fait"] in resume


def construire_docs(a) -> tuple[list[dict], list[str]]:
    rng = random.Random(a.graine)
    paras = rg.paragraphes(pathlib.Path(a.corpus))
    if len(paras) < 40:
        raise SystemExit(f"corpus trop court : {len(paras)} paragraphes")
    docs = [rg.construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
    noms = [c for c in a.conditions.split(",") if c]
    inconnus = [c for c in noms if c not in BRAS]
    if inconnus:
        raise SystemExit(f"bras inconnus : {inconnus} (attendus : {list(BRAS)})")
    if not noms:
        raise SystemExit("aucun bras demandé")
    return docs, noms


def verifier_unite(docs: list[dict], noms: list[str], sections: int | None = None) -> dict:
    """Dry-run CPU : structure des 30 documents, prompts et contrôles négatifs. Aucun modèle."""
    if sections is None:
        sections = len(docs[0]["sections"]) if docs else 0
    echecs: list[str] = []
    sans_fait: list[str] = []
    for i, doc in enumerate(docs):
        autre = docs[(i + 1) % len(docs)]
        if len(doc["sections"]) != sections:
            echecs.append(f"{doc['id']} : {len(doc['sections'])} sections au lieu de {sections}")
        if doc.get("section_fait") != 2 or doc["fait"] not in doc["sections"][1]:
            echecs.append(f"{doc['id']} : fait absent de la section 2")
        if not MOTIF_CODE.fullmatch(doc["fait"]):
            echecs.append(f"{doc['id']} : code du fait malformé : {doc['fait']}")
        ps2 = prompt_resume_section(doc["sections"][1], 2)
        if ps2 != f"Section 2.\n{doc['sections'][1]}":
            echecs.append(f"{doc['id']} : prompt de résumé S2 malformé")
        if sections > 1:
            pdn = prompt_resume_section(doc["sections"][-1], sections)
            if pdn != f"Section {sections}.\n{doc['sections'][-1]}":
                echecs.append(f"{doc['id']} : prompt de résumé dernière malformé")
        bras = construire_bras(doc, autre, noms)
        fait = doc["fait"]
        r_stub, rd_stub = resume_stub(doc), resume_derniere_stub(doc)
        if "gist_extractif" in bras:
            ref = rg.construire_bras(doc, autre, ["gist"])["gist"]
            if bras["gist_extractif"] != ref:
                echecs.append(f"{doc['id']} : gist_extractif ≠ bras gist de r21_gist")
            if fait not in bras["gist_extractif"]:
                # Limite pré-existante de rg.gist(doc) : troncature à 900 caractères qui peut
                # couper avant la phrase du fait. On la signale sans la compter comme échec.
                sans_fait.append(doc["id"])
            if doc["sections"][-1] not in bras["gist_extractif"]:
                echecs.append(f"{doc['id']} : dernière section absente de gist_extractif")
        if "full2" in bras and bras["full2"] != rg.prompt_document(doc["sections"]):
            echecs.append(f"{doc['id']} : full2 ≠ prompt_document de r21_gist")
        if "gist_appris" in bras:
            attendu = ("Texte :\n\nSection 2. " + r_stub + f"\n\nSection {sections}. "
                       + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}")
            if bras["gist_appris"] != attendu:
                echecs.append(f"{doc['id']} : prompt gist_appris malformé")
            if fait not in bras["gist_appris"]:
                echecs.append(f"{doc['id']} : code cible absent du prompt gist_appris (stub)")
            if "gist_extractif" in bras and bras["gist_appris"] == bras["gist_extractif"]:
                echecs.append(f"{doc['id']} : gist_appris identique à gist_extractif")
        if "gist_appris_plus_derniere" in bras:
            attendu = ("Texte :\n\nSection 2. " + r_stub + f"\n\nSection {sections}. "
                       + rd_stub + f"\n\nQuestion : {QUESTION}")
            if bras["gist_appris_plus_derniere"] != attendu:
                echecs.append(f"{doc['id']} : prompt gist_appris_plus_derniere malformé")
            if fait not in bras["gist_appris_plus_derniere"]:
                echecs.append(f"{doc['id']} : code cible absent de gist_appris_plus_derniere")
            if doc["sections"][-1] in bras["gist_appris_plus_derniere"]:
                echecs.append(f"{doc['id']} : dernière section non remplacée dans "
                              "gist_appris_plus_derniere")
        if "closed_book" in bras:
            if bras["closed_book"] != f"Question : {QUESTION}":
                echecs.append(f"{doc['id']} : closed_book malformé")
            if fait in bras["closed_book"]:
                echecs.append(f"{doc['id']} : code cible PRÉSENT dans closed_book")
        if "wrong_gist" in bras:
            attendu = ("Texte :\n\nSection 2. " + resume_stub(autre) + f"\n\nSection {sections}. "
                       + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}")
            if bras["wrong_gist"] != attendu:
                echecs.append(f"{doc['id']} : prompt wrong_gist malformé")
            if fait in bras["wrong_gist"]:
                echecs.append(f"{doc['id']} : code cible PRÉSENT dans wrong_gist")
            if autre["fait"] not in bras["wrong_gist"]:
                echecs.append(f"{doc['id']} : code de l'autre document absent de wrong_gist (stub)")
            if "gist_appris" in bras and bras["wrong_gist"] == bras["gist_appris"]:
                echecs.append(f"{doc['id']} : wrong_gist identique à gist_appris")
    return {
        "schema": "drave.r21-gist-appris-unite", "version": 1,
        "documents": len(docs), "sections": sections, "bras": noms,
        "consigne": CONSIGNE, "consigne_resume": CONSIGNE_RESUME, "question": QUESTION,
        "gabarit_resume_s2": GABARIT_RESUME_S2,
        "gabarit_resume_derniere": GABARIT_RESUME_DERNIERE,
        "stubs_cpu": {"resume_s2": resume_stub(docs[0]),
                      "resume_derniere": resume_derniere_stub(docs[0])} if docs else {},
        "gist_extractif_sans_fait": sans_fait,
        "controles_verts": not echecs, "echecs": echecs,
    }


def afficher_unite(res: dict) -> None:
    print(f"[unite] {res['documents']} documents · {res['sections']} sections · "
          f"{len(res['bras'])} bras")
    print(f"Consigne résumé : {res['consigne_resume']}")
    print("Gabarits : Section 2. <résumé S2> ; Section N. <résumé dernière> (stubs CPU en --unite)")
    if res["controles_verts"]:
        print("\ncontrôles : tous verts")
    else:
        print(f"\ncontrôles : {len(res['echecs'])} échec(s)")
        for e in res["echecs"][:20]:
            print("  - " + e)


def mode_unite(a) -> int:
    docs, noms = construire_docs(a)
    res = verifier_unite(docs, noms, a.sections)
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

    def generer(consigne: str, texte: str, max_jetons: int) -> tuple[str, int, int]:
        messages = [{"role": "system", "content": consigne},
                    {"role": "user", "content": texte}]
        enc = tok.apply_chat_template(messages, return_tensors="pt", add_generation_prompt=True)
        ids = enc["input_ids"][:, -a.max_entree:].to("cuda:0")
        att = enc["attention_mask"][:, -a.max_entree:].to("cuda:0")
        with torch.no_grad():
            sortie = modele.generate(ids, attention_mask=att, max_new_tokens=max_jetons,
                                     do_sample=False,
                                     pad_token_id=tok.pad_token_id or tok.eos_token_id)
        texte_sortie = tok.decode(sortie[0, ids.shape[1]:], skip_special_tokens=True).strip()
        return texte_sortie, int(ids.shape[1]), int(sortie.shape[1] - ids.shape[1])

    # Passe 1 : résumé par le modèle (section 2 ; dernière section si le bras le demande).
    besoin_resume = any(n in ("gist_appris", "gist_appris_plus_derniere", "wrong_gist")
                        for n in noms)
    besoin_derniere = "gist_appris_plus_derniere" in noms
    resumes: dict[str, dict] = {}
    if besoin_resume:
        print("passe 1/2 : résumés", flush=True)
        for i, doc in enumerate(docs):
            r: dict = {}
            txt, n_in, n_out = generer(CONSIGNE_RESUME,
                                       prompt_resume_section(doc["sections"][1], 2),
                                       a.jetons_resume)
            r.update({"s2": txt, "fidele_s2": fidele(txt, doc), "s2_codes": codes_dans(txt),
                      "s2_entree_jetons": n_in, "s2_sortie_jetons": n_out})
            if besoin_derniere:
                n = len(doc["sections"])
                txt2, n_in2, n_out2 = generer(
                    CONSIGNE_RESUME, prompt_resume_section(doc["sections"][-1], n),
                    a.jetons_resume)
                r.update({"derniere": txt2, "derniere_codes": codes_dans(txt2),
                          "derniere_entree_jetons": n_in2,
                          "derniere_sortie_jetons": n_out2})
            resumes[doc["id"]] = r
            if (i + 1) % 5 == 0:
                print(f"  résumés {i + 1}/{len(docs)}", flush=True)

    # Passe 2 : réponse par le modèle pour chaque bras.
    print("passe 2/2 : réponses", flush=True)
    resultats = {c: [] for c in noms}
    for i, doc in enumerate(docs):
        autre = docs[(i + 1) % len(docs)]
        rdoc = resumes.get(doc["id"], {})
        rautre = resumes.get(autre["id"], {})
        bras = construire_bras(
            doc, autre, noms,
            resume_s2=rdoc.get("s2") if besoin_resume else None,
            resume_s2_autre=rautre.get("s2") if besoin_resume else None,
            resume_derniere=rdoc.get("derniere") if besoin_derniere else None)
        for nom, texte in bras.items():
            texte_sortie, n_in, n_out = generer(CONSIGNE, texte, a.jetons)
            note = noter(texte_sortie, doc, nom, a.sections)
            note.update({"id": doc["id"], "entree_jetons": n_in,
                         "sortie_jetons": n_out, "sortie": texte_sortie})
            resultats[nom].append(note)
        if (i + 1) % 5 == 0:
            print(f"  réponses {i + 1}/{len(docs)}", flush=True)

    n_docs = max(1, len(docs))

    def cout_resume_moyen(nom: str) -> float:
        if nom in ("gist_appris", "wrong_gist"):
            if not besoin_resume:
                return 0.0
            vals = [r["s2_entree_jetons"] + r["s2_sortie_jetons"] for r in resumes.values()]
        elif nom == "gist_appris_plus_derniere":
            if not besoin_derniere:
                return 0.0
            vals = [r["s2_entree_jetons"] + r["s2_sortie_jetons"]
                    + r["derniere_entree_jetons"] + r["derniere_sortie_jetons"]
                    for r in resumes.values()]
        else:
            return 0.0
        return round(sum(vals) / max(1, len(vals)), 1)

    resume_global: dict = {"n": len(docs)}
    if besoin_resume:
        vals = [resumes[doc["id"]] for doc in docs]
        resume_global.update({
            "fidelite_s2": round(sum(r["fidele_s2"] for r in vals) / n_docs, 4),
            "codes_inventes_dans_resume_s2": round(
                sum(any(c != doc["fait"] for c in r["s2_codes"])
                    for doc, r in zip(docs, vals)) / n_docs, 4),
            "resume_s2_entree_jetons_moyen": round(
                sum(r["s2_entree_jetons"] for r in vals) / n_docs, 1),
            "resume_s2_sortie_jetons_moyen": round(
                sum(r["s2_sortie_jetons"] for r in vals) / n_docs, 1),
        })
    if besoin_derniere:
        vals = [resumes[doc["id"]] for doc in docs]
        resume_global.update({
            "taux_fact_dans_resume_derniere": round(
                sum(doc["fait"] in r["derniere"] for doc, r in zip(docs, vals)) / n_docs, 4),
            "taux_codes_dans_resume_derniere": round(
                sum(bool(r["derniere_codes"]) for r in vals) / n_docs, 4),
            "resume_derniere_entree_jetons_moyen": round(
                sum(r["derniere_entree_jetons"] for r in vals) / n_docs, 1),
            "resume_derniere_sortie_jetons_moyen": round(
                sum(r["derniere_sortie_jetons"] for r in vals) / n_docs, 1),
        })

    resume = {}
    for nom, lignes in resultats.items():
        n = len(lignes)
        cout_resume = cout_resume_moyen(nom)
        entree = round(sum(l["entree_jetons"] for l in lignes) / n, 1)
        resume[nom] = {
            "n": n,
            "correct": round(sum(l["correct"] for l in lignes) / n, 4),
            "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
            "refus": round(sum(l["refus"] for l in lignes) / n, 4),
            "entree_jetons_moyen": entree,
            "sortie_jetons_moyen": round(sum(l["sortie_jetons"] for l in lignes) / n, 1),
            "cout_resume_jetons_moyen": cout_resume,
            "cout_total_jetons_moyen": round(entree + cout_resume, 1),
        }

    perte = None
    if "gist_extractif" in resume and "gist_appris" in resume:
        perte = {
            "exactitude": round(resume["gist_extractif"]["correct"]
                                - resume["gist_appris"]["correct"], 4),
            "citation_juste": round(resume["gist_extractif"]["citation_juste"]
                                    - resume["gist_appris"]["citation_juste"], 4),
        }

    detail_resumes = []
    for doc in docs:
        r = resumes.get(doc["id"])
        if r is not None:
            detail_resumes.append({"id": doc["id"], **r})

    res = {
        "schema": "drave.r21-gist-appris", "version": 1,
        "date": datetime.date.today().isoformat(),
        "dispositif": {
            "modele": a.modele, "corpus": a.corpus, "documents": len(docs),
            "sections": a.sections, "conditions": noms, "jetons_sortie": a.jetons,
            "jetons_resume": a.jetons_resume, "max_entree": a.max_entree,
            "graine": a.graine, "consigne": CONSIGNE, "question": QUESTION,
            "consigne_resume": CONSIGNE_RESUME,
            "gabarit_resume_s2": GABARIT_RESUME_S2,
            "gabarit_resume_derniere": GABARIT_RESUME_DERNIERE,
            "deux_passes": ["resume", "reponse"],
        },
        "resume": resume,
        "resume_global": resume_global,
        "perte_gist_appris_sur_extractif": perte,
        "details": resultats,
        "resumes": detail_resumes,
    }
    p = pathlib.Path(a.json or (RACINE / "reports/r21-gist-appris.json"))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
                 encoding="utf-8")

    print("\n| bras | correct | citation juste | code inventé | refus | jetons entrée | "
          "coût résumé | coût total |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for nom in noms:
        r = resume[nom]
        print(f"| {nom} | {r['correct']:.3f} | {r['citation_juste']:.3f} | "
              f"{r['code_invente']:.3f} | {r['refus']:.3f} | {r['entree_jetons_moyen']:.0f} | "
              f"{r['cout_resume_jetons_moyen']:.0f} | {r['cout_total_jetons_moyen']:.0f} |")
    if "fidelite_s2" in resume_global:
        print(f"\nfidélité du résumé S2 au code du fait : {resume_global['fidelite_s2']:.3f}")
    if perte is not None:
        print(f"perte gist_appris vs gist_extractif (exactitude) : {perte['exactitude']:.3f}")
    print(f"\nJSON : {p}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--unite", action="store_true",
                      help="dry-run CPU sans transformers : structure, contrôles, prompts")
    mode.add_argument("--mesure", action="store_true",
                      help="mesure GPU (Qwen2.5-3B-Instruct, bf16, greedy 64 jetons, 2 passes)")
    ap.add_argument("--modele", default=MODELE_DEFAUT)
    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
    ap.add_argument("--documents", type=int, default=30)
    ap.add_argument("--sections", type=int, default=12)
    ap.add_argument("--conditions", default=BRAS_DEFAUT)
    ap.add_argument("--jetons", type=int, default=64)
    ap.add_argument("--jetons-resume", type=int, default=64)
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
