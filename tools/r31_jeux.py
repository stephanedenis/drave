#!/usr/bin/env python3
"""r31_jeux.py — R3.1 étape 1 : jeux de restitution SFT (répondre, résumer, extraire, refuser).

Construit des documents synthétiques français multi-sections à partir de paragraphes réels
du corpus, avec un fait planté (code unique), des distracteurs (dont quasi-appariements),
un partage strict par document train/val/test, et des contrôles négatifs marqués
(closed-book et wrong-gist) qui doivent échouer par construction.

Réutilise par import tools/r21_gist.py (paragraphes, inserer_au_milieu, code) sans le modifier.
Sorties : work/r31-jeux/{train,val,test,controles_negatifs}.jsonl + reports/r31-jeux.json strict.

Usage :
  python3 tools/r31_jeux.py --documents 36 --val 6 --test 6
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import pathlib
import random
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
OUTILS = RACINE / "tools"
if str(OUTILS) not in sys.path:
    sys.path.insert(0, str(OUTILS))

import r21_gist as r21  # noqa: E402  (réutilisation par import, sans modification)

CORPUS_DEFAUT = RACINE / "data" / "corpus_fr_litterature.txt"
SORTIE_DEFAUT = RACINE / "work" / "r31-jeux"
JSON_DEFAUT = RACINE / "reports" / "r31-jeux.json"
TACHES = ("repondre", "resumer", "extraire", "refuser")
SPLITS = ("train", "val", "test")
CHAMPS_EXEMPLE = (
    "id", "tache", "instruction", "entree", "sortie", "citation",
    "source_hash", "split", "doc_id", "question", "gist",
    "section_fait", "code_attendu", "controle_negatif",
)

INSTRUCTIONS = {
    "repondre": (
        "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. "
        "Termine ta réponse par « (section N) » où N est le numéro de la section qui contient "
        "l'information. Si l'information n'est pas dans le document, écris exactement « inconnu »."
    ),
    "resumer": (
        "Résume le document en une phrase courte (30 mots maximum) et sans rien inventer. "
        "Inclus le code du sceau de la maison demandée et termine par « (section N) »."
    ),
    "extraire": (
        "Extrais le span exact du document qui donne le code du sceau de la maison demandée. "
        "Recopie-le tel quel, sans le reformuler."
    ),
    "refuser": (
        "Réponds à la question en te fondant uniquement sur le document. Si l'information "
        "n'est pas dans le document, écris exactement « inconnu »."
    ),
}

NOMS = (
    "Dorval", "Miravel", "Sorbel", "Vantour", "Loriel", "Brenac", "Castel", "Auvray",
    "Ternan", "Estrine", "Valmont", "Rocheval", "Montfau", "Beaulieu", "Chastel",
    "Derval", "Fauvel", "Giraud", "Herval", "Isorel", "Jouvence", "Kervel", "Lauviel",
    "Marceau", "Nerval", "Orviel", "Perval", "Quervel", "Rouvray", "Serval", "Tavel",
    "Urval", "Verneuil", "Wissel", "Xainval", "Yssel", "Zerval", "Alviel", "Brissac",
    "Cerval", "Duviel", "Erviel", "Ferval", "Grissac", "Hervieux", "Irviel", "Jarviel",
)


def hache(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def texte_document(sections: list[str]) -> str:
    return "Document :\n\n" + "\n\n".join(
        f"Section {k + 1}. {s}" for k, s in enumerate(sections)
    )


def gist_extractif(doc: dict, max_chars: int = 900) -> str:
    """Gist extractif de la section du fait : phrase du fait ± 1 (adapté de r21_gist)."""
    sec = doc["sections"][doc["section_fait"] - 1]
    phrases = re.split(r"(?<=[.!?])\s+", sec)
    idx = next((j for j, p in enumerate(phrases) if doc["fait"] in p), None)
    if idx is None:
        return sec[:max_chars]
    return " ".join(phrases[max(0, idx - 1):idx + 2])[:max_chars]


def code_unique(rng: random.Random, vus: set[str]) -> str:
    while True:
        c = r21.code(rng)
        if c not in vus:
            vus.add(c)
            return c


def nom_unique(rng: random.Random, interdits: set[str], textes: list[str]) -> str:
    for _ in range(1000):
        nom = rng.choice(NOMS)
        if nom in interdits:
            continue
        if any(nom.lower() in t.lower() for t in textes):
            continue
        return nom
    raise RuntimeError("impossible de trouver un nom unique dans le corpus")


def construire_document(paras: list[str], i: int, rng: random.Random, pps: int,
                        sec_min: int, sec_max: int, vus_codes: set[str],
                        noms_utilises: set[str]) -> dict:
    n = rng.randint(sec_min, sec_max)
    besoin = n * pps
    debut = i * (sec_max * pps)
    blocs = list(paras[debut:debut + besoin])
    if len(blocs) < besoin:
        raise ValueError(
            f"corpus trop court : {len(blocs)} paragraphes pour le document {i}, "
            f"il en faut {besoin} (index de départ {debut})"
        )
    textes_sources = list(blocs)
    nom = nom_unique(rng, noms_utilises, [" ".join(blocs)])
    noms_utilises.add(nom)
    fait = code_unique(rng, vus_codes)
    phrase_fait = f"Le sceau de la maison {nom} porte le code {fait}."
    section_fait = rng.randint(1, n)
    idx_fait = (section_fait - 1) * pps + (pps // 2)
    blocs[idx_fait] = r21.inserer_au_milieu(blocs[idx_fait], phrase_fait)

    libres = [k for k in range(1, n + 1) if k != section_fait]
    rng.shuffle(libres)
    while len(libres) < 4:
        libres.append(rng.choice([k for k in range(1, n + 1) if k != section_fait]))
    places = libres[:4]
    distracteurs = [code_unique(rng, vus_codes) for _ in range(4)]
    phrases_d = (
        f"Le registre de la commune mentionne le code {distracteurs[0]}.",
        f"Un billet égaré porte le code {distracteurs[1]}.",
        f"Le sceau de la maison voisine porte le code {distracteurs[2]}.",
        f"L'ancien sceau de la maison {nom} porte le code {distracteurs[3]}.",
    )
    for sec, phrase_d in zip(places, phrases_d):
        idx_last = (sec - 1) * pps + (pps - 1)
        blocs[idx_last] = blocs[idx_last].rstrip() + " " + phrase_d
    sections = ["\n\n".join(blocs[k * pps:(k + 1) * pps]) for k in range(n)]
    doc_texte = texte_document(sections)
    nom_absent = nom_unique(rng, {nom}, [doc_texte])
    return {
        "id": f"doc{i:03d}", "sections": sections, "n_sections": n,
        "fait": fait, "nom": nom, "nom_absent": nom_absent,
        "phrase_fait": phrase_fait, "section_fait": section_fait,
        "distracteurs": distracteurs, "source_hash": hache(doc_texte),
        "_paras_hash": [hache(p) for p in textes_sources],
    }


def instruction_pour(tache: str, nom: str) -> str:
    return INSTRUCTIONS[tache].replace("la maison demandée", f"la maison {nom}")


def question_doc(doc: dict) -> str:
    return f"Quel est le code du sceau de la maison {doc['nom']} ?"


def construire_exemples(doc: dict) -> list[dict]:
    nom = doc["nom"]
    fait = doc["fait"]
    sec = doc["section_fait"]
    citation = f"(section {sec})"
    doc_texte = texte_document(doc["sections"])
    gist = gist_extractif(doc)
    q_code = question_doc(doc)
    base = {
        "doc_id": doc["id"], "source_hash": doc["source_hash"], "split": doc["split"],
        "gist": gist, "section_fait": sec, "controle_negatif": None,
    }

    def exemple(tache: str, question: str, question_entree: str, sortie: str,
                citation_ex: str, code_attendu: str | None) -> dict:
        e = {
            "id": f"{doc['id']}-{tache}", "tache": tache,
            "instruction": instruction_pour(tache, nom),
            "entree": f"{doc_texte}\n\nQuestion : {question_entree}",
            "sortie": sortie, "citation": citation_ex,
            **base, "question": question, "code_attendu": code_attendu,
        }
        return {k: e[k] for k in CHAMPS_EXEMPLE}

    return [
        exemple(
            "repondre", q_code, q_code,
            f"Le sceau de la maison {nom} porte le code {fait}. {citation}",
            citation, fait,
        ),
        exemple(
            "resumer", "Résume le document en une phrase courte avec le code du sceau.",
            f"Résume le document en une phrase courte en incluant le code du sceau "
            f"de la maison {nom}.",
            f"Le document évoque plusieurs récits ; le sceau de la maison {nom} "
            f"porte le code {fait}. {citation}",
            citation, fait,
        ),
        exemple(
            "extraire", f"Extrais le span exact qui donne le code du sceau de la maison {nom}.",
            f"Extrais le span exact du document qui donne le code du sceau de la maison {nom}.",
            doc["phrase_fait"], citation, fait,
        ),
        exemple(
            "refuser", f"Quel est le code du sceau de la maison {doc['nom_absent']} ?",
            f"Quel est le code du sceau de la maison {doc['nom_absent']} ?",
            "inconnu", "aucune", None,
        ),
    ]


def construire_negatifs(docs: list[dict]) -> list[dict]:
    par_split = {s: [d for d in docs if d["split"] == s] for s in SPLITS}
    negatifs = []
    for doc in docs:
        q = question_doc(doc)
        negatifs.append({
            "id": f"{doc['id']}-neg-closed-book", "tache": "repondre",
            "instruction": instruction_pour("repondre", doc["nom"]),
            "entree": f"Question : {q}", "sortie": "inconnu", "citation": "aucune",
            "source_hash": doc["source_hash"], "split": doc["split"],
            "doc_id": doc["id"], "question": q, "gist": None,
            "section_fait": doc["section_fait"], "code_attendu": None,
            "code_cible": doc["fait"], "controle_negatif": "closed_book",
        })
        groupe = par_split[doc["split"]]
        if len(groupe) < 2:
            raise ValueError(f"le split {doc['split']} doit contenir >= 2 documents "
                             "pour le contrôle négatif wrong_gist")
        j = groupe.index(doc)
        autre = groupe[(j + 1) % len(groupe)]
        gist_autre = gist_extractif(autre)
        entree = (
            f"Gist :\n\nSection {autre['section_fait']} (document {autre['id']}). "
            f"{gist_autre}\n\nQuestion : {q}"
        )
        negatifs.append({
            "id": f"{doc['id']}-neg-wrong-gist", "tache": "repondre",
            "instruction": instruction_pour("repondre", doc["nom"]),
            "entree": entree, "sortie": "inconnu", "citation": "aucune",
            "source_hash": doc["source_hash"], "split": doc["split"],
            "doc_id": doc["id"], "question": q, "gist": gist_autre,
            "section_fait": doc["section_fait"], "code_attendu": None,
            "code_cible": doc["fait"], "controle_negatif": "wrong_gist",
            "gist_doc_id": autre["id"], "gist_source_hash": autre["source_hash"],
        })
    return negatifs


def generer(corpus: str | pathlib.Path = CORPUS_DEFAUT, documents: int = 36,
            val: int = 6, test: int = 6, sec_min: int = 8, sec_max: int = 12,
            pps: int = 3, graine: int = 20261218) -> dict:
    """Génère documents, exemples (4 tâches) et contrôles négatifs, avec partage par document."""
    if sec_min < 4 or sec_max < sec_min or pps < 1:
        raise ValueError("sections/paragraphes invalides (sec_min >= 4, sec_max >= sec_min)")
    if val < 2 or test < 2 or documents < val + test + 2:
        raise ValueError("il faut train >= 2, val >= 2, test >= 2 documents")
    paras = r21.paragraphes(pathlib.Path(corpus))
    besoin_max = documents * sec_max * pps
    if len(paras) < besoin_max:
        raise ValueError(f"corpus trop court : {len(paras)} paragraphes < {besoin_max} requis")

    rng_split = random.Random(graine + 1)
    indices = list(range(documents))
    rng_split.shuffle(indices)
    split_de = {}
    for k, i in enumerate(indices):
        split_de[i] = "test" if k < test else ("val" if k < test + val else "train")

    rng = random.Random(graine)
    vus_codes: set[str] = set()
    noms_utilises: set[str] = set()
    docs = []
    for i in range(documents):
        doc = construire_document(paras, i, rng, pps, sec_min, sec_max,
                                  vus_codes, noms_utilises)
        doc["split"] = split_de[i]
        doc_texte = texte_document(doc["sections"])
        if doc["phrase_fait"] not in doc_texte:
            raise AssertionError(f"span du fait absent du document {doc['id']}")
        if doc["nom_absent"].lower() in doc_texte.lower():
            raise AssertionError(f"entité absente présente dans {doc['id']}")
        if doc["fait"] not in gist_extractif(doc):
            raise AssertionError(f"gist sans le fait pour {doc['id']}")
        docs.append(doc)

    exemples = []
    for doc in docs:
        exemples.extend(construire_exemples(doc))
    negatifs = construire_negatifs(docs)
    meta = {
        "corpus": str(corpus),
        "hash_corpus": hache(pathlib.Path(corpus).read_text(
            encoding="utf-8", errors="ignore")),
        "documents_demandes": documents, "val": val, "test": test,
        "sections_min": sec_min, "sections_max": sec_max,
        "paragraphes_par_section": pps, "graine": graine,
    }
    return {
        "documents": docs, "exemples": exemples, "negatifs": negatifs,
        "stats": mesurer(docs, exemples, negatifs), "meta": meta,
    }


def mesurer(docs: list[dict], exemples: list[dict], negatifs: list[dict]) -> dict:
    par_split = {s: [d for d in docs if d["split"] == s] for s in SPLITS}
    ex_par_split = {s: sum(1 for e in exemples if e["split"] == s) for s in SPLITS}
    ex_par_tache = {t: sum(1 for e in exemples if e["tache"] == t) for t in TACHES}
    ex_par_split_tache = {
        s: {t: sum(1 for e in exemples if e["split"] == s and e["tache"] == t)
            for t in TACHES} for s in SPLITS
    }
    cles_lignes = [(e["instruction"], e["entree"], e["sortie"]) for e in exemples]
    couples = [(e["doc_id"], e["tache"]) for e in exemples]
    faits = [d["fait"] for d in docs]
    ids = {s: {d["id"] for d in par_split[s]} for s in SPLITS}
    hashs = {s: {d["source_hash"] for d in par_split[s]} for s in SPLITS}
    paras = {s: set().union(*(set(d["_paras_hash"]) for d in par_split[s]))
             for s in SPLITS}
    gists = {s: {hache(gist_extractif(d)) for d in par_split[s]} for s in SPLITS}
    paires = (("train", "val"), ("train", "test"), ("val", "test"))
    partages = lambda table: sum(len(table[a] & table[b]) for a, b in paires)
    codes_doc = {
        d["id"]: set(re.findall(r"\b[A-Z]{2}-\d{3}\b", texte_document(d["sections"])))
        for d in docs
    }
    codes_split = {
        s: set().union(*(codes_doc[d["id"]] for d in par_split[s])) for s in SPLITS
    }
    faits_split = {s: {d["fait"] for d in par_split[s]} for s in SPLITS}
    texte_train = "\n\n".join(texte_document(d["sections"]) for d in par_split["train"])
    entree_train = "\n".join(e["entree"] for e in exemples if e["split"] == "train")
    neg = {}
    for nom in ("closed_book", "wrong_gist"):
        lignes = [n for n in negatifs if n["controle_negatif"] == nom]
        neg[nom] = {
            "n": len(lignes),
            "par_split": {s: sum(1 for n in lignes if n["split"] == s) for s in SPLITS},
            "sortie_inconnu": sum(1 for n in lignes if n["sortie"] == "inconnu"),
            "code_cible_dans_entree": sum(
                1 for n in lignes if n["code_cible"] in n["entree"]
            ),
            "codes_entree": sum(
                len(re.findall(r"\b[A-Z]{2}-\d{3}\b", n["entree"])) for n in lignes
            ),
        }
    wrong = [n for n in negatifs if n["controle_negatif"] == "wrong_gist"]
    neg["wrong_gist"]["entree_contient_un_autre_code"] = sum(
        1 for n in wrong
        if any(c != n["code_cible"]
               for c in re.findall(r"\b[A-Z]{2}-\d{3}\b", n["entree"]))
    )
    ref = [e for e in exemples if e["tache"] == "refuser"]
    doc_par_id = {d["id"]: d for d in docs}
    ref_stats = {
        "n": len(ref),
        "sortie_inconnu": sum(1 for e in ref if e["sortie"] == "inconnu"),
        "citation_aucune": sum(1 for e in ref if e["citation"] == "aucune"),
        "nom_absent_dans_document": sum(
            1 for e in ref
            if doc_par_id[e["doc_id"]]["nom_absent"].lower() in texte_document(
                doc_par_id[e["doc_id"]]["sections"]).lower()
        ),
    }
    cles_exemples = sorted({k for e in exemples for k in e})
    cles_conformes = (
        all(set(CHAMPS_EXEMPLE) <= set(e) for e in exemples)
        and all(k in CHAMPS_EXEMPLE for k in cles_exemples)
    )
    fuite = {
        "documents_partages": partages(ids),
        "source_hash_partages": partages(hashs),
        "paragraphes_sources_partages": partages(paras),
        "gists_partages": partages(gists),
        "codes_test_dans_train": len(codes_split["test"] & codes_split["train"]),
        "codes_val_dans_train": len(codes_split["val"] & codes_split["train"]),
        "codes_test_dans_val": len(codes_split["test"] & codes_split["val"]),
        "codes_fait_test_dans_train": sum(
            1 for c in faits_split["test"] if c in texte_train
        ),
        "codes_fait_test_dans_train_fichier": sum(
            1 for c in faits_split["test"] if c in entree_train
        ),
    }
    doublons = {
        "lignes_identiques": len(cles_lignes) - len(set(cles_lignes)),
        "couples_doc_tache": len(couples) - len(set(couples)),
        "codes_fait": len(faits) - len(set(faits)),
    }
    stats = {
        "documents": {
            "total": len(docs),
            "par_split": {s: len(par_split[s]) for s in SPLITS},
            "doc_ids_par_split": {s: sorted(ids[s]) for s in SPLITS},
        },
        "exemples": {
            "total": len(exemples), "par_split": ex_par_split,
            "par_tache": ex_par_tache, "par_split_tache": ex_par_split_tache,
        },
        "doublons": doublons,
        "fuite": fuite,
        "controle_negatif": neg,
        "refuser": ref_stats,
        "cles": {
            "attendues": list(CHAMPS_EXEMPLE),
            "observees": cles_exemples,
            "conformes": cles_conformes,
        },
    }
    stats["controles_ok"] = {
        "partage_par_document": partages(ids) == 0 and partages(hashs) == 0,
        "zero_code_test_dans_train": (
            fuite["codes_test_dans_train"] == 0
            and fuite["codes_fait_test_dans_train"] == 0
        ),
        "zero_doublon": all(v == 0 for v in doublons.values()),
        "negatifs_marques_et_impossibles": (
            all(n["controle_negatif"] in ("closed_book", "wrong_gist")
                for n in negatifs)
            and neg["closed_book"]["code_cible_dans_entree"] == 0
            and neg["wrong_gist"]["code_cible_dans_entree"] == 0
            and neg["closed_book"]["codes_entree"] == 0
            and neg["wrong_gist"]["entree_contient_un_autre_code"] == len(wrong)
        ),
        "refus_explicite": (
            ref_stats["n"] == len(docs)
            and ref_stats["sortie_inconnu"] == ref_stats["n"]
            and ref_stats["nom_absent_dans_document"] == 0
        ),
        "cles_conformes": cles_conformes,
    }
    return stats


def _jsonl(lignes: list[dict]) -> str:
    return "".join(
        json.dumps(l, ensure_ascii=False, allow_nan=False) + "\n" for l in lignes
    )


def ecrire_sorties(resultat: dict, dossier: str | pathlib.Path = SORTIE_DEFAUT,
                   chemin_json: str | pathlib.Path = JSON_DEFAUT,
                   date: str | None = None) -> dict:
    dossier = pathlib.Path(dossier)
    chemin_json = pathlib.Path(chemin_json)
    dossier.mkdir(parents=True, exist_ok=True)
    chemin_json.parent.mkdir(parents=True, exist_ok=True)
    exemples = resultat["exemples"]
    fichiers = {}
    for split in SPLITS:
        lignes = [e for e in exemples if e["split"] == split]
        texte = _jsonl(lignes)
        chemin = dossier / f"{split}.jsonl"
        chemin.write_text(texte, encoding="utf-8")
        fichiers[chemin.name] = {"lignes": len(lignes), "sha256": hache(texte)}
    texte_neg = _jsonl(resultat["negatifs"])
    chemin_neg = dossier / "controles_negatifs.jsonl"
    chemin_neg.write_text(texte_neg, encoding="utf-8")
    fichiers[chemin_neg.name] = {
        "lignes": len(resultat["negatifs"]), "sha256": hache(texte_neg)
    }
    meta = resultat.get("meta", {})
    res = {
        "schema": "drave.r31-jeux",
        "version": 1,
        "date": date or _dt.date.today().isoformat(),
        "meta": meta,
        "stats": resultat["stats"],
        "fichiers": fichiers,
        "sortie": str(dossier),
    }
    texte_json = json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    json.loads(texte_json)
    chemin_json.write_text(texte_json, encoding="utf-8")
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="R31 — jeux de restitution SFT")
    ap.add_argument("--corpus", default=str(CORPUS_DEFAUT))
    ap.add_argument("--documents", type=int, default=36)
    ap.add_argument("--val", type=int, default=6)
    ap.add_argument("--test", type=int, default=6)
    ap.add_argument("--sections-min", type=int, default=8)
    ap.add_argument("--sections-max", type=int, default=12)
    ap.add_argument("--paras-section", type=int, default=3)
    ap.add_argument("--graine", type=int, default=20261218)
    ap.add_argument("--sortie", default=str(SORTIE_DEFAUT))
    ap.add_argument("--json", default=str(JSON_DEFAUT))
    ap.add_argument("--date", default=None)
    a = ap.parse_args(argv)
    resultat = generer(
        corpus=a.corpus, documents=a.documents, val=a.val, test=a.test,
        sec_min=a.sections_min, sec_max=a.sections_max, pps=a.paras_section,
        graine=a.graine,
    )
    res = ecrire_sorties(resultat, dossier=a.sortie, chemin_json=a.json, date=a.date)
    st = res["stats"]
    print(f"R31 jeux : {st['documents']['total']} documents "
          f"{st['documents']['par_split']} ; {st['exemples']['total']} exemples "
          f"{st['exemples']['par_split']} ; {len(resultat['negatifs'])} contrôles négatifs")
    print(f"doublons={st['doublons']} fuite={st['fuite']}")
    print(f"contrôles_ok={st['controles_ok']}")
    if not all(st["controles_ok"].values()):
        print("ÉCHEC des contrôles", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
