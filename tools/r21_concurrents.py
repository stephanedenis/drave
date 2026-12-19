#!/usr/bin/env python3
"""r21_concurrents.py — R2.1 suite n° 3 : concurrents séparés à longueur constante.

LA QUESTION (pré-enregistrée dans work/r21-concurrents/preregistrement.md). Dans tools/r21_gist.py,
le fait est en section 2 et les deux quasi-appariements (« Le sceau de la maison voisine porte le
code … », « L'ancien sceau de la maison porte le code … ») sont fixes (sections 5 et 7). Ici le
**fait reste en section 2** et la **longueur totale du contexte est constante** (mêmes 12 sections,
mêmes mots, mêmes caractères) : seules les positions des deux quasi-appariements changent.

LES BRAS.
  · `adjacent`     : les deux quasi-appariements sont dans la section 2, juste après le fait ;
  · `separes_d3`   : voisin en section 3, ancien en section 4 ;
  · `separes_d6`   : voisin en section 6, ancien en section 7 ;
  · `separes_d10`  : voisin en section 10, ancien en section 11 ;
  · `gist`         : gist extractif de la section 2 + dernière section + question (hérité) ;
  · `closed_book`  : question seule (contrôle négatif, le code cible doit être absent) ;
  · `wrong_gist`   : gist d'un AUTRE document + dernière section + question (contrôle négatif).

Les trois codes lointains du registre restent aux sections fixes 1, 5 et 9 dans tous les bras de
contenu. Les paragraphes et les codes sont tirés exactement comme dans r21_gist.py (même graine,
même ordre de tirage) ; `gist`, `closed_book` et `wrong_gist` produisent les mêmes prompts que
r21_gist.py pour le document équivalent. Les prompts de contenu passent par `r21_gist.prompt_document`
et la notation par `r21_gist.noter` (code cible, citation juste, code inventé, refus).

MODE --unite (CPU, sans transformers ni GPU). Construit les 30 documents et vérifie : le fait est
toujours en section 2 ; les positions des deux quasi-appariements sont celles du bras ; les trois
lointains sont fixes ; les quatre bras de contenu ont exactement le même nombre de sections, de mots
et de caractères ; le code cible est absent de `closed_book` et de `wrong_gist`.

MODE --mesure (GPU, à lancer par le principal, CUDA_VISIBLE_DEVICES=1). Même modèle
Qwen2.5-3B-Instruct que r21_gist.py, bf16, greedy, 64 jetons, même consigne et même question.
Refuse de démarrer si le pré-enregistrement est absent. Écrit le JSON strict final.

USAGE.
  python3 tools/r21_concurrents.py --unite
  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure \\
      --documents 30 --sections 12 --json reports/r21-concurrents.json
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

import r21_gist as rg  # noqa: E402

MODELE_DEFAUT = rg.MODELE_DEFAUT
CONSIGNE = rg.CONSIGNE
QUESTION = rg.QUESTION
SECTION_FAIT = 2
LOINTAINS_SECTIONS = (1, 5, 9)
# None = les deux quasi-appariements dans la section 2 (adjacents au fait).
# Sinon (section du voisin, section de l'ancien) : deux sections séparées.
POSITIONS_CONCURRENTS = {
    "adjacent": None,
    "separes_d3": (3, 4),
    "separes_d6": (6, 7),
    "separes_d10": (10, 11),
}
BRAS_CONTENU = tuple(POSITIONS_CONCURRENTS)
BRAS_CONNUS = set(BRAS_CONTENU) | {"gist", "closed_book", "wrong_gist"}
BRAS_DEFAUT = "adjacent,separes_d3,separes_d6,separes_d10,gist,closed_book,wrong_gist"
PREREGISTREMENT = RACINE / "work/r21-concurrents/preregistrement.md"


def _positions_json() -> dict:
    """Positions attendues (listes JSON, pour le JSON strict)."""
    return {nom: ([SECTION_FAIT, SECTION_FAIT] if p is None else list(p))
            for nom, p in POSITIONS_CONCURRENTS.items()}


def construire_document(paras: list[str], i: int, rng: random.Random,
                        n_sections: int = 12) -> dict:
    """Document de base : fait en section 2, paragraphes et codes tirés comme r21_gist.py."""
    if n_sections < 12:
        raise ValueError("n_sections doit être >= 12 (positions 10/11 et section 12 neutre)")
    besoin = 3 * n_sections
    debut = (i * besoin) % max(1, len(paras) - besoin)
    blocs = list(paras[debut:debut + besoin])
    while len(blocs) < besoin:
        blocs.append(paras[0])
    fait = rg.code(rng)
    phrase_fait = f"Le sceau de la maison porte le code {fait}."
    blocs[4] = rg.inserer_au_milieu(blocs[4], phrase_fait)
    # Même ordre de tirage que r21_gist.construire_document : 3 lointains, voisin, ancien.
    lointains = [rg.code(rng) for _ in range(3)]
    voisin = rg.code(rng)
    ancien = rg.code(rng)
    sections = ["\n\n".join(blocs[k * 3:(k + 1) * 3]) for k in range(n_sections)]
    return {
        "id": f"doc{i:02d}", "sections": sections, "blocs": blocs,
        "n_sections": n_sections, "fait": fait, "section_fait": SECTION_FAIT,
        "distracteurs": lointains + [voisin, ancien],
        "phrase_fait": phrase_fait,
        "phrase_voisin": f"Le sceau de la maison voisine porte le code {voisin}.",
        "phrase_ancien": f"L'ancien sceau de la maison porte le code {ancien}.",
        "phrases_lointaines": [f"Le registre porte le code {d}." for d in lointains],
    }


def sections_contenu(doc: dict, nom: str) -> list[str]:
    """Sections du bras de contenu : fait en §2, lointains fixes, concurrents déplacés."""
    if nom not in POSITIONS_CONCURRENTS:
        raise ValueError(f"bras de contenu inconnu : {nom}")
    n_sections = doc["n_sections"]
    blocs = list(doc["blocs"])

    def ajouter(idx: int, phrase: str) -> None:
        blocs[idx] = blocs[idx].rstrip() + " " + phrase

    for sec, phrase in zip(LOINTAINS_SECTIONS, doc["phrases_lointaines"]):
        ajouter(3 * (sec - 1), phrase)
    pair = POSITIONS_CONCURRENTS[nom]
    if pair is None:
        blocs[4] = blocs[4].replace(
            doc["phrase_fait"],
            f"{doc['phrase_fait']} {doc['phrase_voisin']} {doc['phrase_ancien']}", 1)
    else:
        s_voisin, s_ancien = pair
        ajouter(3 * (s_voisin - 1), doc["phrase_voisin"])
        ajouter(3 * (s_ancien - 1), doc["phrase_ancien"])
    return ["\n\n".join(blocs[k * 3:(k + 1) * 3]) for k in range(n_sections)]


def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
    """Prompts des bras demandés : contenu via r21_gist.prompt_document, négatifs comme r21_gist."""
    n = len(doc["sections"])
    bras = {}
    for nom in BRAS_CONTENU:
        if nom in noms:
            bras[nom] = rg.prompt_document(sections_contenu(doc, nom))
    if "gist" in noms:
        bras["gist"] = ("Texte :\n\nSection 2. " + rg.gist(doc)
                        + f"\n\nSection {n}. " + doc["sections"][-1]
                        + f"\n\nQuestion : {QUESTION}")
    if "closed_book" in noms:
        bras["closed_book"] = f"Question : {QUESTION}"
    if "wrong_gist" in noms:
        bras["wrong_gist"] = ("Texte :\n\nSection 2. " + rg.gist(autre)
                              + f"\n\nSection {n}. " + doc["sections"][-1]
                              + f"\n\nQuestion : {QUESTION}")
    return {k: bras[k] for k in noms}


def section_du_fait(nom: str, n: int) -> int:
    """Section attendue : 2 pour les bras de contenu et gist, 0 pour les contrôles négatifs."""
    return SECTION_FAIT if (nom in BRAS_CONTENU or nom == "gist") else 0


def noter_bras(sortie: str, doc: dict, nom: str, n: int) -> dict:
    """Notation héritée de r21_gist.noter avec la section attendue de nos bras (2 ou 0)."""
    if nom not in BRAS_CONNUS:
        raise ValueError(f"bras inconnu : {nom}")
    alias = "full2" if section_du_fait(nom, n) == SECTION_FAIT else "closed_book"
    return rg.noter(sortie, doc, alias, n)


def longueurs(texte: str) -> dict:
    return {"mots": len(texte.split()), "caracteres": len(texte)}


def construire_docs(a) -> tuple[list[dict], list[str]]:
    rng = random.Random(a.graine)
    paras = rg.paragraphes(pathlib.Path(a.corpus))
    if len(paras) < 40:
        raise SystemExit(f"corpus trop court : {len(paras)} paragraphes")
    noms = [c for c in a.conditions.split(",") if c]
    inconnus = sorted({c for c in noms if c not in BRAS_CONNUS})
    if inconnus:
        raise SystemExit(f"bras inconnus : {inconnus}")
    if not noms:
        raise SystemExit("aucun bras demandé")
    if a.sections < 12:
        raise SystemExit("--sections doit être >= 12 (positions 10/11 et section 12 neutre)")
    if a.documents < 2:
        raise SystemExit("--documents doit être >= 2 (contrôle wrong_gist)")
    docs = [construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
    return docs, noms


def _sections_contenant(sections: list[str], phrase: str) -> list[int]:
    """Numéros (1-based) des sections où `phrase` apparaît."""
    return [k for k, s in enumerate(sections, 1) if phrase in s]


def _verifier_doc(doc: dict, autre: dict, noms: list[str]) -> dict:
    """Contrôles d'un document ; renvoie échecs, drapeaux et longueurs des prompts."""
    echecs: list[str] = []
    ok_fait = ok_positions = ok_longueur = True
    base = doc["sections"]
    fait = doc["fait"]
    if len(base) != doc["n_sections"]:
        echecs.append(f"{doc['id']} : {len(base)} sections au lieu de {doc['n_sections']}")
        ok_fait = False
    if _sections_contenant(base, doc["phrase_fait"]) != [SECTION_FAIT]:
        echecs.append(f"{doc['id']} : fait hors section 2 (document de base)")
        ok_fait = False
    if _sections_contenant(base, fait) != [SECTION_FAIT]:
        echecs.append(f"{doc['id']} : code cible hors section 2 (document de base)")
        ok_fait = False
    codes = [fait] + list(doc["distracteurs"])
    if len(set(codes)) != 6:
        echecs.append(f"{doc['id']} : les 6 codes ne sont pas distincts")
        ok_fait = False

    longueurs_armes = {}
    for nom in BRAS_CONTENU:
        sections = sections_contenu(doc, nom)
        if len(sections) != len(base):
            echecs.append(f"{doc['id']} {nom} : nombre de sections inconstant")
            ok_longueur = False
        if any(not s.strip() for s in sections):
            echecs.append(f"{doc['id']} {nom} : section vide")
            ok_longueur = False
        if _sections_contenant(sections, doc["phrase_fait"]) != [SECTION_FAIT]:
            echecs.append(f"{doc['id']} {nom} : fait hors section 2")
            ok_fait = False
        if _sections_contenant(sections, fait) != [SECTION_FAIT]:
            echecs.append(f"{doc['id']} {nom} : code cible hors section 2")
            ok_fait = False
        for c in codes:
            if sum(s.count(c) for s in sections) != 1:
                echecs.append(f"{doc['id']} {nom} : code {c} dupliqué ou absent")
                ok_positions = False
        for sec, phrase in zip(LOINTAINS_SECTIONS, doc["phrases_lointaines"]):
            if _sections_contenant(sections, phrase) != [sec]:
                echecs.append(f"{doc['id']} {nom} : lointain hors section {sec}")
                ok_positions = False
        vus_voisin = _sections_contenant(sections, doc["phrase_voisin"])
        vus_ancien = _sections_contenant(sections, doc["phrase_ancien"])
        if nom == "adjacent":
            attendu = (vus_voisin == [SECTION_FAIT] and vus_ancien == [SECTION_FAIT]
                       and f"{doc['phrase_fait']} {doc['phrase_voisin']} "
                           f"{doc['phrase_ancien']}" in sections[1])
            attendu_txt = "section 2, adjacents au fait"
        else:
            s1, s2 = POSITIONS_CONCURRENTS[nom]
            attendu = (vus_voisin == [s1] and vus_ancien == [s2]
                       and doc["phrase_voisin"] not in sections[1]
                       and doc["phrase_ancien"] not in sections[1])
            attendu_txt = f"sections {s1}/{s2}"
        if not attendu:
            echecs.append(f"{doc['id']} {nom} : concurrents en {vus_voisin}/{vus_ancien}, "
                          f"attendu {attendu_txt}")
            ok_positions = False
        longueurs_armes[nom] = {"sections": len(sections),
                                **longueurs("\n\n".join(sections))}
    ref = longueurs_armes[BRAS_CONTENU[0]]
    if any(longueurs_armes[k] != ref for k in BRAS_CONTENU):
        echecs.append(f"{doc['id']} : longueurs de contenu non constantes {longueurs_armes}")
        ok_longueur = False

    bras = construire_bras(doc, autre, noms)
    ok_closed = ok_wrong = True
    for nom, prompt in bras.items():
        if nom in ("closed_book", "wrong_gist"):
            if fait in prompt:
                echecs.append(f"{doc['id']} : code cible PRÉSENT dans {nom}")
                if nom == "closed_book":
                    ok_closed = False
                else:
                    ok_wrong = False
        elif nom in BRAS_CONTENU and fait not in prompt:
            echecs.append(f"{doc['id']} : code cible absent du prompt {nom}")
            ok_fait = False
    if "wrong_gist" in bras and autre["id"] == doc["id"]:
        echecs.append(f"{doc['id']} : wrong_gist utilise le même document")
        ok_wrong = False
    longueurs_prompts = {
        nom: {"sections": (len(base) if nom in BRAS_CONTENU
                           else 2 if nom in ("gist", "wrong_gist") else 0),
              **longueurs(prompt)}
        for nom, prompt in bras.items()
    }
    gist_avec_cible = "gist" in bras and fait in bras["gist"]
    return {"echecs": echecs, "ok_fait": ok_fait, "ok_positions": ok_positions,
            "ok_longueur": ok_longueur, "ok_closed": ok_closed, "ok_wrong": ok_wrong,
            "gist_avec_cible": gist_avec_cible, "longueurs_prompts": longueurs_prompts}


def verifier_unite(docs: list[dict], noms: list[str]) -> dict:
    """Dry-run CPU : 30 documents, fait §2, positions, longueurs constantes, négatifs."""
    inconnus = sorted({n for n in noms if n not in BRAS_CONNUS})
    if inconnus:
        raise ValueError(f"bras inconnus : {inconnus}")
    echecs: list[str] = []
    if not docs:
        echecs.append("aucun document")
    compteurs = {
        "fait_en_section_2": 0,
        "positions_concurrents": 0,
        "longueur_constante": 0,
        "code_cible_absent_closed_book": 0 if "closed_book" in noms else None,
        "code_cible_absent_wrong_gist": 0 if "wrong_gist" in noms else None,
    }
    cumul = {nom: {"sections": 0, "mots": 0, "caracteres": 0} for nom in noms}
    n_sections = docs[0]["n_sections"] if docs else 0
    for i, doc in enumerate(docs):
        if doc["n_sections"] != n_sections:
            echecs.append(f"{doc['id']} : {doc['n_sections']} sections incohérentes")
        autre = docs[(i + 1) % len(docs)]
        r = _verifier_doc(doc, autre, noms)
        echecs.extend(r["echecs"])
        compteurs["fait_en_section_2"] += int(r["ok_fait"])
        compteurs["positions_concurrents"] += int(r["ok_positions"])
        compteurs["longueur_constante"] += int(r["ok_longueur"])
        if "closed_book" in noms:
            compteurs["code_cible_absent_closed_book"] += int(r["ok_closed"])
        if "wrong_gist" in noms:
            compteurs["code_cible_absent_wrong_gist"] += int(r["ok_wrong"])
        for nom, lp in r["longueurs_prompts"].items():
            for k in cumul[nom]:
                cumul[nom][k] += lp[k]
    n = max(1, len(docs))
    moyennes = {nom: {k: round(v / n, 1) for k, v in d.items()}
                for nom, d in cumul.items()}
    return {
        "schema": "drave.r21-concurrents-unite",
        "version": 1,
        "documents": len(docs),
        "sections": n_sections,
        "bras": noms,
        "positions_attendues": _positions_json(),
        "lointains_sections": list(LOINTAINS_SECTIONS),
        "longueurs_moyennes": moyennes,
        "controles": compteurs,
        "controles_verts": not echecs,
        "echecs": echecs,
    }


def afficher_unite(res: dict) -> None:
    print(f"[unite] {res['documents']} documents · {res['sections']} sections · "
          f"{len(res['bras'])} bras")
    print("Positions attendues des quasi-appariements (fait en section 2) :")
    for nom, pos in res["positions_attendues"].items():
        desc = ("section 2, adjacents au fait" if nom == "adjacent"
                else f"sections {pos[0]}/{pos[1]}")
        print(f"  {nom} : {desc}")
    print("\nTailles moyennes des prompts (sections / mots / caractères) :")
    print("| bras | sections | mots | caractères |")
    print("|---|---:|---:|---:|")
    for nom, t in res["longueurs_moyennes"].items():
        print(f"| {nom} | {t['sections']:.0f} | {t['mots']:.1f} | {t['caracteres']:.1f} |")
    c = res["controles"]
    print("\nContrôles : " + " · ".join(f"{k}={v}" for k, v in c.items() if v is not None))
    if res["controles_verts"]:
        print("contrôles : tous verts")
    else:
        print(f"contrôles : {len(res['echecs'])} échec(s)")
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


def verifier_preregistrement() -> pathlib.Path:
    """Garde : aucun run GPU sans pré-enregistrement écrit."""
    p = PREREGISTREMENT
    if not p.is_file():
        raise SystemExit(f"pré-enregistrement manquant : {p}")
    if len(p.read_text(encoding="utf-8").strip()) < 100:
        raise SystemExit(f"pré-enregistrement vide ou trop court : {p}")
    return p


def _resume(resultats: dict) -> dict:
    resume = {}
    for nom, lignes in resultats.items():
        n = max(1, len(lignes))
        resume[nom] = {
            "n": len(lignes),
            "correct": round(sum(l["correct"] for l in lignes) / n, 4),
            "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
            "refus": round(sum(l["refus"] for l in lignes) / n, 4),
            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
        }
    return resume


def mode_mesure(a) -> int:
    prereg = verifier_preregistrement()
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
            note = noter_bras(texte_sortie, doc, nom, a.sections)
            note.update({"id": doc["id"], "entree_jetons": int(ids.shape[1]),
                         "sortie": texte_sortie})
            resultats[nom].append(note)
        if (i + 1) % 5 == 0:
            print(f"  {i + 1}/{len(docs)} documents", flush=True)

    resume = _resume(resultats)
    res = {"schema": "drave.r21-concurrents", "version": 1,
           "date": datetime.date.today().isoformat(),
           "dispositif": {"modele": a.modele, "corpus": a.corpus,
                          "documents": len(docs), "sections": a.sections,
                          "conditions": noms, "jetons_sortie": a.jetons,
                          "max_entree": a.max_entree, "graine": a.graine,
                          "consigne": CONSIGNE, "question": QUESTION,
                          "positions_concurrents": _positions_json(),
                          "lointains_sections": list(LOINTAINS_SECTIONS),
                          "preregistrement": str(prereg)},
           "resume": resume, "details": resultats}
    p = pathlib.Path(a.json or (RACINE / "reports/r21-concurrents.json"))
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
                      help="dry-run CPU sans transformers : 30 documents, positions, longueurs")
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
                    help="JSON final pour --mesure, dry-run pour --unite si fourni")
    a = ap.parse_args()
    if a.unite:
        return mode_unite(a)
    return mode_mesure(a)


if __name__ == "__main__":
    raise SystemExit(main())
