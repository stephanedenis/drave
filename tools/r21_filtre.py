#!/usr/bin/env python3
"""r21_filtre.py — R2.1 : un filtre d'entités CLASSIQUE bat-il le contexte long, sans oracle ?

LA QUESTION. La fiche R2.1 a montré que le gist gagne parce qu'il **retire les entités
concurrentes** — mais son gist est **extractif et sait où est le fait** (l'oracle). La question de ce
script : un filtre **classique**, qui ne connaît pas la réponse, peut-il faire le même travail ?

LE FILTRE. Il prend l'entité de la question (« sceau de la maison »), trouve ses occurrences dans le
document, et **écarte** celles qui sont modifiées : un modificateur **avant** (« ancien sceau de la
maison ») ou **après** (« le sceau de la maison voisine ») change l'entité. Il garde la phrase de
l'entité exacte. C'est de la **résolution d'entité** par lexique de modificateurs — pas de la
sémantique apprise, et c'est le point : le levier est la désambiguïsation, pas la mémoire.

LES BRAS.
  · `filtre`        : la phrase de l'entité exacte + la question (~100 jetons) ;
  · `filtre_section`: la phrase exacte + la dernière section + la question (~600) ;
  · `bm25`          : la phrase la mieux classée par BM25 (lexical, sans entité) + la question ;
  · `full`          : le document entier (la référence) ;
  · `closed_book`   : la question seule.

CE QUI EST MESURÉ. L'exactitude (le code vrai est-il dans la sortie), la citation de la section, le
code inventé, et le **coût en jetons**. Le filtre est aussi jugé **en isolation** : a-t-il choisi la
phrase qui contient le vrai code (précision 1/0) ?

CE QUI POURRAIT LE RENDRE FAUX. Le lexique de modificateurs est petit et écrit pour ce banc ; l'entité
est extraite de la question à la main (« sceau de la maison ») ; le banc est synthétique.

USAGE.
  CUDA_VISIBLE_DEVICES=0 python3 tools/r21_filtre.py --documents 30 --json reports/r21-filtre.json
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import random
import re

import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.r21_gist import (CONSIGNE, QUESTION, construire_document, paragraphes)  # noqa: E402

MODELE_DEFAUT = ("/home/stephane/IA/cache/huggingface/hub/"
                 "models--Qwen--Qwen2.5-3B-Instruct/snapshots/"
                 "aa8e72537993ba99e69dfaafa59ed015b17504d1")

ENTITE = ("sceau", "de", "la", "maison")
PRE = {"ancien", "ancienne", "vieux", "vieille", "nouveau", "nouvelle", "premier", "première",
       "grand", "grande", "petit", "petite", "autre", "même"}
POST = {"voisin", "voisine", "voisins", "voisines", "principal", "principale", "second", "seconde"}


def phrases(texte: str) -> list[str]:
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+", texte) if p.strip()]


def mots(s: str) -> list[str]:
    return re.findall(r"[a-zàâäéèêëîïôöùûüç']+", s.lower())


def mentions(phrase: str) -> list[tuple[int, bool]]:
    """[(index du mot 'sceau', exact ?)] pour chaque occurrence de l'entité dans la phrase."""
    m = mots(phrase)
    out = []
    for i in range(len(m) - len(ENTITE) + 1):
        if tuple(m[i:i + len(ENTITE)]) != ENTITE:
            continue
        avant = m[i - 1] if i > 0 else ""
        apres = m[i + len(ENTITE)] if i + len(ENTITE) < len(m) else ""
        # L'ÉLISION : « L'ancien » est un seul jeton pour la regex (`l'ancien`) ; il faut lire le
        # suffixe, sinon le modificateur antéposé passe pour exact (bug trouvé le 04/12 par le
        # contrôle d'ordre : le fait déplacé en dernière section, le filtre choisissait « l'ancien »).
        pre = any(avant == p or avant.endswith(p) for p in PRE)
        out.append((i, not pre and apres not in POST))
    return out


def filtre(doc: dict) -> tuple[str, bool]:
    """La phrase de l'entité EXACTE, ou la première phrase qui la contient. Rend (phrase, exacte)."""
    for section in doc["sections"]:
        for p in phrases(section):
            for _, exact in mentions(p):
                if exact:
                    return p, True
    # repli : la première phrase qui contient l'entité (même modifiée)
    for section in doc["sections"]:
        for p in phrases(section):
            if mentions(p):
                return p, False
    return doc["sections"][1][:600], False


def bm25_scores(doc: dict, question: str):
    corpus = [p for section in doc["sections"] for p in phrases(section)]
    tokenises = [mots(p) for p in corpus]
    N = len(corpus)
    df = {}
    for t in tokenises:
        for w in set(t):
            df[w] = df.get(w, 0) + 1
    avg = sum(len(t) for t in tokenises) / max(1, N)
    q = [w for w in mots(question) if len(w) > 2]
    scores = []
    for t in tokenises:
        s = 0.0
        for w in q:
            if w not in df:
                continue
            tf = t.count(w)
            idf = math.log((N - df[w] + 0.5) / (df[w] + 0.5) + 1)
            s += idf * (tf * 2.2) / (tf + 1.2 * (0.25 + 0.75 * len(t) / max(1, avg)))
        scores.append(s)
    return corpus, scores


def bm25(doc: dict, question: str) -> str:
    corpus, scores = bm25_scores(doc, question)
    return corpus[int(max(range(len(scores)), key=lambda i: scores[i]))]


def bm25_top(doc: dict, question: str, n: int = 3) -> str:
    """Les n meilleures phrases, dans l'ordre du document (le lecteur doit désambiguïser)."""
    corpus, scores = bm25_scores(doc, question)
    idx = sorted(sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:n])
    return " ".join(corpus[i] for i in idx)


def noter(sortie: str, doc: dict) -> dict:
    vrai = doc["fait"]
    codes = re.findall(r"\b[A-Z]{2}-\d{3}\b", sortie)
    m = re.search(r"section\s*(\d+)", sortie, re.I)
    return {"correct": vrai in sortie, "citation": int(m.group(1)) if m else None,
            "code_invente": any(c != vrai for c in codes),
            "refus": "inconnu" in sortie.lower()}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modele", default=MODELE_DEFAUT)
    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
    ap.add_argument("--documents", type=int, default=30)
    ap.add_argument("--sections", type=int, default=12)
    ap.add_argument("--conditions", default="filtre,filtre_section,bm25,bm25_top3,full,closed_book")
    ap.add_argument("--jetons", type=int, default=64)
    ap.add_argument("--max-entree", type=int, default=6144)
    ap.add_argument("--graine", type=int, default=20261203)
    ap.add_argument("--json", default=str(RACINE / "reports/r21-filtre.json"))
    a = ap.parse_args()

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    rng = random.Random(a.graine)
    paras = paragraphes(pathlib.Path(a.corpus))
    docs = [construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
    noms = [c for c in a.conditions.split(",") if c]

    tok = AutoTokenizer.from_pretrained(a.modele, local_files_only=True)
    modele = AutoModelForCausalLM.from_pretrained(
        a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
    print(f"modèle chargé · {len(docs)} documents · bras {noms}", flush=True)

    resultats = {c: [] for c in noms}
    for i, doc in enumerate(docs):
        phrase_exacte, est_exacte = filtre(doc)
        top_bm25 = bm25(doc, QUESTION)
        bras = {
            "filtre": f"Texte :\n\n{phrase_exacte}\n\nQuestion : {QUESTION}",
            "filtre_section": (f"Texte :\n\n{phrase_exacte}\n\nSection {a.sections}. "
                               + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}"),
            "bm25": f"Texte :\n\n{top_bm25}\n\nQuestion : {QUESTION}",
            "bm25_top3": f"Texte :\n\n{bm25_top(doc, QUESTION)}\n\nQuestion : {QUESTION}",
            "full": "Texte :\n\n" + "\n\n".join(f"Section {k+1}. {t}"
                                                for k, t in enumerate(doc["sections"]))
                    + f"\n\nQuestion : {QUESTION}",
            "closed_book": f"Question : {QUESTION}",
        }
        for nom in noms:
            messages = [{"role": "system", "content": CONSIGNE},
                        {"role": "user", "content": bras[nom]}]
            enc = tok.apply_chat_template(messages, return_tensors="pt", add_generation_prompt=True)
            ids = enc["input_ids"][:, -a.max_entree:].to("cuda:0")
            att = enc["attention_mask"][:, -a.max_entree:].to("cuda:0")
            with torch.no_grad():
                sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
                                         do_sample=False,
                                         pad_token_id=tok.pad_token_id or tok.eos_token_id)
            texte = tok.decode(sortie[0, ids.shape[1]:], skip_special_tokens=True).strip()
            note = noter(texte, doc)
            note.update({"id": doc["id"], "entree_jetons": int(ids.shape[1]),
                         "filtre_exact": est_exacte,
                         "filtre_bonne_phrase": doc["fait"] in phrase_exacte,
                         "sortie": texte})
            resultats[nom].append(note)
        if (i + 1) % 5 == 0:
            print(f"  {i + 1}/{len(docs)} documents", flush=True)

    resume = {}
    for nom, lignes in resultats.items():
        n = len(lignes)
        resume[nom] = {
            "n": n,
            "correct": round(sum(l["correct"] for l in lignes) / n, 4),
            "citation_2": round(sum(l["citation"] == 2 for l in lignes) / n, 4),
            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
            "refus": round(sum(l["refus"] for l in lignes) / n, 4),
            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
        }
    bons = [l for l in resultats[noms[0]] if l["filtre_bonne_phrase"]]
    resume["filtre_instrument"] = {
        "phrases_exactes": sum(1 for l in resultats[noms[0]] if l["filtre_exact"]),
        "bonne_phrase": len(bons), "n": len(resultats[noms[0]]),
        "precision": round(len(bons) / max(1, len(resultats[noms[0]])), 4)}

    res = {"schema": "drave.r21-filtre", "version": 1, "date": "2026-12-04",
           "dispositif": {"modele": a.modele, "documents": len(docs), "sections": a.sections,
                          "entite": " ".join(ENTITE), "pre": sorted(PRE), "post": sorted(POST),
                          "graine": a.graine}, "resume": resume, "details": resultats}
    p = pathlib.Path(a.json)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\n| bras | correct | citation §2 | code inventé | refus | jetons |")
    print("|---|---:|---:|---:|---:|---:|")
    for nom in noms:
        r = resume[nom]
        print(f"| {nom} | {r['correct']:.3f} | {r['citation_2']:.3f} | {r['code_invente']:.3f} "
              f"| {r['refus']:.3f} | {r['entree_jetons_moyen']:.0f} |")
    f = resume["filtre_instrument"]
    print(f"\nfiltre : {f['bonne_phrase']}/{f['n']} bonnes phrases "
          f"(précision {f['precision']:.3f}), {f['phrases_exactes']} phrases exactes")
    print(f"\nJSON : {a.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
