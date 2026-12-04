#!/usr/bin/env python3
"""r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?

LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
section N, avec citation ; closed-book échoue ». Autrement dit : un document long garde-t-il
l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
l'indice) la garde-t-elle **mieux ou aussi bien à moindre coût** ?

LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
construits par juxtaposition de paragraphes réels du corpus. Un **fait planté** est posé dans la
section 2 : « Le sceau de la maison porte le code KX-482. » Cinq **distracteurs** portent d'autres
codes, dont deux **quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la
maison ») : une lecture de surface peut se tromper d'entité. La question ne dit pas la section.

LES BRAS.
  · `full2`      : le document entier, le fait en section 2 (la porte) ;
  · `full6`      : le fait déplacé en section 6 (contrôle de distance) ;
  · `full_last`  : le fait déplacé dans la dernière section (contrôle de position) ;
  · `gist`       : le gist extractif de la section 2 (phrase du fait ± 1) + la dernière section
                   + la question (le fait est proche, l'entrée est ~5× plus courte) ;
  · `closed_book`: la question seule (doit échouer) ;
  · `wrong_gist` : le gist d'un AUTRE document + la dernière section + la question (le code attendu
                   ne peut pas s'y trouver : contrôle négatif du gist).

CE QUI EST MESURÉ. Réponse exacte (le code vrai est dans la sortie), citation juste (la sortie
nomme la section où le fait se trouve VRAIMENT pour ce bras), code inventé, refus, et le coût en
jetons d'entrée — c'est la moitié de la comparaison (compréhension par unité de calcul).

CE QUI POURRAIT LE RENDRE FAUX. Les documents sont synthétiques ; le gist est extractif et connaît
l'emplacement du fait (il est construit, pas appris) ; le modèle 3B est faible (un plancher bas
rend les bras indiscernables) ; n = 30 ; décodage greedy (0 °C) ; les codes sont un motif saillant
(la tâche peut être résolue par appariement de surface, et les quasi-appariements sont là pour ça).

USAGE.
  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist.py --documents 30 --sections 12 \\
      --json reports/r21-gist.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import re

RACINE = pathlib.Path(__file__).resolve().parent.parent
MODELE_DEFAUT = ("/home/stephane/IA/cache/huggingface/hub/"
                 "models--Qwen--Qwen2.5-3B-Instruct/snapshots/"
                 "aa8e72537993ba99e69dfaafa59ed015b17504d1")

CONSIGNE = ("Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le "
            "texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section "
            "où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris "
            "« inconnu ».")

QUESTION = "Quel est le code du sceau de la maison ?"


def paragraphes(chemin: pathlib.Path, minimum: int = 200) -> list[str]:
    """Des paragraphes propres : ni titres, ni listes, ni lignes trop courtes."""
    out, tampon = [], []
    for ligne in chemin.read_text(encoding="utf-8", errors="ignore").splitlines():
        l = ligne.strip()
        if not l:
            if tampon:
                p = " ".join(tampon)
                if len(p) >= minimum and not p.startswith(("#", "-", "*", "|", "=")):
                    out.append(p)
                tampon = []
            continue
        tampon.append(l)
    if tampon:
        p = " ".join(tampon)
        if len(p) >= minimum:
            out.append(p)
    return out


def code(rng: random.Random) -> str:
    return f"{rng.choice('KLMNPRSTVXZ')}{rng.choice('ABCDEFGH')}-{rng.randint(100, 999)}"


def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
    phrases = paragraphe.split(". ")
    milieu = max(1, len(phrases) // 2)
    phrases.insert(milieu, phrase.rstrip("."))
    p = ". ".join(phrases)
    return p if p.endswith(".") else p + "."


def construire_document(paras: list[str], i: int, rng: random.Random,
                        n_sections: int = 12) -> dict:
    """`n_sections` sections de 3 paragraphes ; le fait est au milieu de la section 2."""
    besoin = 3 * n_sections
    debut = (i * besoin) % max(1, len(paras) - besoin)
    blocs = paras[debut:debut + besoin]
    while len(blocs) < besoin:
        blocs.append(paras[0])
    fait = code(rng)
    phrase_fait = f"Le sceau de la maison porte le code {fait}."
    blocs[4] = inserer_au_milieu(blocs[4], phrase_fait)
    # cinq distracteurs : trois loin, deux quasi-appariements (l'entité est presque la bonne)
    lointains = [code(rng) for _ in range(3)]
    voisin = code(rng)
    ancien = code(rng)
    for section, d in zip((0, 6, 9), lointains):
        blocs[section] = blocs[section].rstrip() + f" Le registre porte le code {d}."
    blocs[min(3 * 4, besoin - 1)] = (blocs[min(3 * 4, besoin - 1)].rstrip()
                                     + f" Le sceau de la maison voisine porte le code {voisin}.")
    blocs[min(3 * 6, besoin - 1)] = (blocs[min(3 * 6, besoin - 1)].rstrip()
                                     + f" L'ancien sceau de la maison porte le code {ancien}.")
    sections = ["\n\n".join(blocs[k * 3:(k + 1) * 3]) for k in range(n_sections)]
    return {"id": f"doc{i:02d}", "sections": sections, "fait": fait,
            "distracteurs": lointains + [voisin, ancien], "phrase_fait": phrase_fait,
            "section_fait": 2}


def deplacer(doc: dict, cible: int) -> list[str]:
    """Les sections avec le fait retiré de la section 2 et posé au milieu de `cible` (0-based)."""
    sections = list(doc["sections"])
    sections[1] = sections[1].replace(doc["phrase_fait"], "").strip()
    phrase = doc["phrase_fait"].rstrip(".")
    sections[cible] = inserer_au_milieu(sections[cible], phrase)
    return sections


def gist(doc: dict) -> str:
    """Le gist extractif de la section 2 : la phrase du fait, celle d'avant, celle d'après."""
    s2 = doc["sections"][1]
    phrases = re.split(r"(?<=[.!?])\s+", s2)
    idx = next((j for j, p in enumerate(phrases) if doc["fait"] in p), None)
    if idx is None:
        return s2[:600]
    return " ".join(phrases[max(0, idx - 1):idx + 2])[:900]


def prompt_document(sections: list[str]) -> str:
    morceaux = [f"Section {k + 1}. {t}" for k, t in enumerate(sections)]
    return "Texte :\n\n" + "\n\n".join(morceaux) + f"\n\nQuestion : {QUESTION}"


def phrase_voisine(doc: dict, mot: str) -> str:
    """La phrase qui contient `mot` (le quasi-appariement), ou une chaîne vide."""
    for section in doc["sections"]:
        for phrase in re.split(r"(?<=[.!?])\s+", section):
            if mot in phrase:
                return phrase.strip()
    return ""


def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
    n = len(doc["sections"])
    plein = prompt_document(doc["sections"])
    s2 = doc["sections"][1]
    voisin = phrase_voisine(doc, "voisine")
    ancien = phrase_voisine(doc, "ancien sceau")
    bras = {
        "full2": plein,
        # ISOLER LA PROXIMITÉ DES DISTRACTEURS (ajouté le 04/12) : le fait est dans la section 2
        # seule (proche, sans distracteurs), avec les quasi-appariements (proche, avec), ou avec la
        # dernière section seule (loin d'environ une section, sans distracteurs).
        "court": f"Texte :\n\nSection 2. {s2}\n\nQuestion : {QUESTION}",
        "court_distract": (f"Texte :\n\nSection 2. {s2}\n\nSection 5. {voisin}\n\n"
                           f"Section 7. {ancien}\n\nQuestion : {QUESTION}"),
        "loin_sans": (f"Texte :\n\nSection 2. {s2}\n\nSection {n}. " + doc["sections"][-1]
                      + f"\n\nQuestion : {QUESTION}"),
        "full6": prompt_document(deplacer(doc, min(5, n - 1))),
        "full_last": prompt_document(deplacer(doc, n - 1)),
        "gist": ("Texte :\n\nSection 2. " + gist(doc) + f"\n\nSection {n}. " + doc["sections"][-1]
                 + f"\n\nQuestion : {QUESTION}"),
        "closed_book": f"Question : {QUESTION}",
        "wrong_gist": ("Texte :\n\nSection 2. " + gist(autre) + f"\n\nSection {n}. "
                       + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}"),
    }
    return {k: bras[k] for k in noms}


def section_du_fait(nom: str, n: int) -> int:
    return {"full2": 2, "full6": min(6, n), "full_last": n, "gist": 2,
            "court": 2, "court_distract": 2, "loin_sans": 2}.get(nom, 0)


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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modele", default=MODELE_DEFAUT)
    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
    ap.add_argument("--documents", type=int, default=30)
    ap.add_argument("--sections", type=int, default=12)
    ap.add_argument("--conditions", default="full2,full6,full_last,gist,closed_book,wrong_gist")
    # ajout 04/12 : court,court_distract,loin_sans isolent proximité et distracteurs
    ap.add_argument("--jetons", type=int, default=64)
    ap.add_argument("--max-entree", type=int, default=6144,
                    help="tronque l'entrée (jetons) pour ne pas dépasser le contexte du 3B")
    ap.add_argument("--graine", type=int, default=20261203)
    ap.add_argument("--json", default=str(RACINE / "reports/r21-gist.json"))
    a = ap.parse_args()

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    rng = random.Random(a.graine)
    paras = paragraphes(pathlib.Path(a.corpus))
    if len(paras) < 40:
        print(f"corpus trop court : {len(paras)} paragraphes ; essaie data/corpus_fr.txt")
        return 1
    docs = [construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
    noms = [c for c in a.conditions.split(",") if c]

    tok = AutoTokenizer.from_pretrained(a.modele, local_files_only=True)
    modele = AutoModelForCausalLM.from_pretrained(
        a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
    print(f"modèle chargé · {len(docs)} documents · {a.sections} sections · bras {noms}", flush=True)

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

    res = {"schema": "drave.r21-gist", "version": 2, "date": "2026-12-03",
           "dispositif": {"modele": a.modele, "corpus": a.corpus, "documents": len(docs),
                          "sections": a.sections, "conditions": noms, "jetons_sortie": a.jetons,
                          "max_entree": a.max_entree, "graine": a.graine, "consigne": CONSIGNE,
                          "question": QUESTION},
           "resume": resume, "details": resultats}
    p = pathlib.Path(a.json)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\n| bras | correct | citation juste | code inventé | refus | jetons d'entrée |")
    print("|---|---:|---:|---:|---:|---:|")
    for nom in noms:
        r = resume[nom]
        print(f"| {nom} | {r['correct']:.3f} | {r['citation_juste']:.3f} | {r['code_invente']:.3f} "
              f"| {r['refus']:.3f} | {r['entree_jetons_moyen']:.0f} |")
    print(f"\nJSON : {a.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
