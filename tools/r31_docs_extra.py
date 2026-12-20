#!/usr/bin/env python3
"""r31_docs_extra.py — documents R31 supplémentaires pour le SFT, générs hors-ligne.

Génère des documents synthétiques avec le même générateur `r31_jeux` (corpus local),
une liste de maisons disjointes, puis applique la chaîne bornes → difficiles → courts.
Les splits val/test d'origine ne sont pas touchés : seuls des documents `train` neufs
(identifiants `doc1000+`) sont exportés. Tout code/maison déjà présent dans les jeux
courts d'origine est exclu ; un document dont une transformation échoue est exclu entier.

Sorties (dossier `--sortie`) : `extra-pos.jsonl`, `extra-neg.jsonl`, `extra-train.jsonl`,
`meta.json` (JSON strict, SHA-256 des fichiers et des sources).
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
OUTILS = RACINE / "tools"
if str(OUTILS) not in sys.path:
    sys.path.insert(0, str(OUTILS))

import r31_jeux as r31  # noqa: E402
import r31_jeux_bornes as rb  # noqa: E402
import r31_jeux_courts as rc  # noqa: E402
import r31_jeux_difficiles as jd  # noqa: E402

SOURCE_DEFAUT = RACINE / "work/r31-jeux-courts"
SORTIE_DEFAUT = RACINE / "work/hors-ligne-8h/r31-extra"
GRAINE_DEFAUT = 20261221
NOMS_EXTRA = (
    "Abelin", "Berval", "Cindel", "Davel", "Elvirol", "Fanel", "Grisel", "Helvel",
    "Ivel", "Joriel", "Kerlou", "Lauzel", "Merval", "Noliel", "Orbel", "Paviel",
    "Queriel", "Ravel", "Sorel", "Taviel", "Uvel", "Vanel", "Wilbel", "Xorel",
    "Yvel", "Zanel", "Aubry", "Béline", "Corbel", "Delaunay", "Emeraud", "Fresnel",
    "Garnier", "Hautecour", "Ivoire", "Jolivet", "Kermarec", "Lassalle", "Maubert",
    "Noyal", "Ormesson", "Peyrolles", "Quercy", "Rivoal", "Sauvaget", "Tréguier",
    "Uchard", "Vasseur", "Wattier", "Ximenes", "Yvonnet", "Zeller", "Amaury",
    "Bastien", "Céleste", "Dufresne", "Estève", "Fabre", "Gauthier", "Hébert",
    "Isnard", "Jullien", "Klein", "Lemoine", "Marchand", "Noël", "Olivier", "Perrin",
    "Renard", "Simon", "Thomas", "Urbain", "Vidal", "Weber", "Xavier", "Yves",
    "Zola", "Alain", "Bruno", "Claude",
)
NOMS_LONG = NOMS_EXTRA + (
    "Alberic", "Beltran", "Cyprien", "Damien", "Eloi", "Fulbert", "Gaspard", "Hilaire",
    "Ignace", "Jocelyn", "Kevin", "Lubin", "Marius", "Narcisse", "Octave", "Pascal",
    "Quentin", "Romain", "Sébastien", "Thibault", "Ulysse", "Valentin", "Wilfried",
    "Xénon", "Yannick", "Zacharie", "Adeline", "Bérénice", "Capucine", "Delphine",
    "Eulalie", "Félicie", "Gwenaëlle", "Hortense", "Irène", "Joséphine", "Karine",
    "Léonie", "Mathilde", "Noémie", "Ophélie", "Pascale", "Quitterie", "Rosalie",
    "Séverine", "Thérèse", "Ursule", "Véronique", "Wanda", "Xavière", "Yolande",
    "Zoé", "Ambroise", "Blandine", "Côme", "Diane", "Eugène", "Fortuné", "Gisèle",
    "Hippolyte", "Inès", "Jérôme", "Kilian", "Laure", "Maël", "Nadia", "Oscar",
    "Pauline", "Quentin", "Raphaël", "Solange", "Tristan", "Ugo", "Victoire",
    "William", "Ximène", "Yann", "Zélie", "Amaël", "Balthazar", "Clémence",
)


def hache(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def hache_fichier(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def charger_jsonl(p: pathlib.Path) -> list[dict]:
    return [json.loads(l, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
            for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def ecrire_jsonl(p: pathlib.Path, lignes: list[dict]) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for ligne in lignes:
            f.write(json.dumps(ligne, ensure_ascii=False, allow_nan=False) + "\n")


def ecrire_json(p: pathlib.Path, data: dict) -> None:
    texte = json.dumps(data, ensure_ascii=False, indent=1, allow_nan=False)
    json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texte + "\n", encoding="utf-8")


def codes_et_noms(rows: list[dict]) -> tuple[set[str], set[str]]:
    t = "\n".join(" ".join(str(r.get(k, "")) for k in ("entree", "gist", "sortie", "question",
                                                       "instruction")) for r in rows)
    return set(re.findall(r"\b[A-Z]{2}-\d{3}\b", t)), set(
        re.findall(r"maison\s+([^\W\d_][\w'’\-]*)", t))


def generer_extra(graine: int = GRAINE_DEFAUT, documents: int = 64,
                  source: pathlib.Path = SOURCE_DEFAUT,
                  noms: tuple[str, ...] | None = None) -> dict:
    """Retourne {pos, neg, meta} ; seuls les documents train valides et sans collision sortent."""
    originaux = []
    for nom in ("train", "val", "test", "controles_negatifs"):
        originaux.extend(charger_jsonl(source / f"{nom}.jsonl"))
    codes_orig, noms_orig = codes_et_noms(originaux)
    ancien_noms = r31.NOMS
    try:
        r31.NOMS = tuple(NOMS_EXTRA if noms is None else noms)
        bornes = rb.generer_bornes(documents=documents, val=2, test=2, graine=graine)
    finally:
        r31.NOMS = ancien_noms
    train_docs = [d for d in bornes["documents"] if d["split"] == "train"]
    exclus_collision = [d["id"] for d in train_docs
                        if d["fait"] in codes_orig or d["nom"] in noms_orig
                        or d["nom_absent"] in noms_orig]
    gardes = [d for d in train_docs if d["id"] not in set(exclus_collision)]
    mapping = {d["id"]: f"doc{1000 + i}" for i, d in enumerate(gardes)}
    gardes_ids = set(mapping)
    lignes_pos: dict[str, list[dict]] = {}
    lignes_neg: dict[str, list[dict]] = {}
    erreurs: dict[str, str] = {}

    def renommer(r: dict) -> dict:
        r = dict(r)
        old, new = r["doc_id"], mapping[r["doc_id"]]
        r["id"] = r["id"].replace(old, new, 1)
        r["doc_id"] = new
        if r.get("gist_doc_id") in mapping:
            r["gist_doc_id"] = mapping[r["gist_doc_id"]]
        for k in ("entree", "gist", "question", "instruction"):
            if isinstance(r.get(k), str):
                for o, n in sorted(mapping.items(), key=lambda kv: -len(kv[0])):
                    r[k] = r[k].replace(o, n)
        return r

    for e in bornes["exemples"]:
        if e["doc_id"] not in gardes_ids:
            continue
        try:
            r = rc.construire_ligne(jd.transformer(renommer(e)), budget_octets=1024)[0]
            lignes_pos.setdefault(r["doc_id"], []).append(r)
        except Exception as exc:  # noqa: BLE001
            erreurs[e["doc_id"]] = f"{type(exc).__name__}:{str(exc)[:120]}"
    for n in bornes["negatifs"]:
        if n["doc_id"] not in gardes_ids:
            continue
        if n.get("gist_doc_id") and n["gist_doc_id"] not in gardes_ids:
            continue
        try:
            r = rc.construire_ligne(jd.transformer(renommer(n)), budget_octets=1024)[0]
            lignes_neg.setdefault(r["doc_id"], []).append(r)
        except Exception as exc:  # noqa: BLE001
            erreurs[n["doc_id"]] = f"{type(exc).__name__}:{str(exc)[:120]}"

    docs_valides = sorted(set(lignes_pos) & set(lignes_neg))
    docs_exclus = sorted(set(mapping.values()) - set(docs_valides))
    pos: list[dict] = []
    neg: list[dict] = []
    for d in docs_valides:
        pos.extend(lignes_pos[d])
        neg.extend(lignes_neg[d])

    def nettoyer(lignes: list[dict]) -> list[dict]:
        return [dict(x) for x in lignes]

    pos, neg = nettoyer(pos), nettoyer(neg)
    # contrôles finaux
    ids = [x["id"] for x in pos + neg]
    assert len(ids) == len(set(ids)), "identifiants dupliqués"
    assert all(x["doc_id"] in set(docs_valides) for x in pos + neg)
    assert all(x["split"] == "train" for x in pos + neg)
    tasks = collections.Counter(x["tache"] for x in pos)
    ctrls = collections.Counter(x.get("controle_negatif") for x in neg)
    for d in gardes:
        assert d["fait"] not in codes_orig, "code cible original présent dans les extras"
        assert d["nom"] not in noms_orig and d["nom_absent"] not in noms_orig, \
            "maison cible originale présente dans les extras"
    assert not ({x.get("code_attendu") for x in pos} & codes_orig)
    assert not ({x.get("code_cible") for x in neg if x.get("code_cible")} & codes_orig)
    meta = {
        "schema": "drave.r31-docs-extra", "version": 1,
        "graine": graine, "documents_demandes": documents,
        "documents_train": len(train_docs), "documents_gardes": len(docs_valides),
        "documents_exclus_collision": exclus_collision,
        "documents_exclus_echec": docs_exclus,
        "erreurs": erreurs,
        "exemples_positifs": len(pos), "exemples_negatifs": len(neg),
        "taches_positives": dict(sorted(tasks.items())),
        "controles_negatifs": {k: v for k, v in sorted(ctrls.items())},
        "collisions_codes": 0, "collisions_maisons": 0,
        "sources": {n: {"sha256": hache_fichier(source / f"{n}.jsonl")}
                    for n in ("train", "val", "test", "controles_negatifs")},
        "ids": sorted(x["id"] for x in pos + neg)[:5],
    }
    meta["sha256_pos"] = hache("\n".join(json.dumps(x, sort_keys=True, ensure_ascii=False)
                                         for x in pos))
    meta["sha256_neg"] = hache("\n".join(json.dumps(x, sort_keys=True, ensure_ascii=False)
                                         for x in neg))
    return {"pos": pos, "neg": neg, "meta": meta}


def ecrire_sortie(res: dict, sortie: pathlib.Path = SORTIE_DEFAUT,
                  base_neg: pathlib.Path = RACINE / "work/r31-ablation/train-neg.jsonl"
                  ) -> dict:
    sortie = pathlib.Path(sortie)
    pos, neg = res["pos"], res["neg"]
    ecrire_jsonl(sortie / "extra-pos.jsonl", pos)
    ecrire_jsonl(sortie / "extra-neg.jsonl", neg)
    extra = pos + neg
    ecrire_jsonl(sortie / "extra-train.jsonl", extra)
    base = charger_jsonl(base_neg)
    combine = base + extra
    ids = [x["id"] for x in combine]
    if len(ids) != len(set(ids)):
        raise ValueError("collision d'identifiants avec train-neg de base")
    ecrire_jsonl(sortie / "train-neg-extra.jsonl", combine)
    meta = dict(res["meta"])
    meta.update({
        "base_neg": str(base_neg.relative_to(RACINE)) if base_neg.is_relative_to(RACINE) else str(base_neg),
        "base_neg_sha256": hache_fichier(base_neg),
        "base_neg_n": len(base), "combine_n": len(combine),
        "sha256_extra_train": hache_fichier(sortie / "extra-train.jsonl"),
        "sha256_train_neg_extra": hache_fichier(sortie / "train-neg-extra.jsonl"),
    })
    ecrire_json(sortie / "meta.json", meta)
    return meta


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="documents R31 supplémentaires hors-ligne")
    ap.add_argument("--graine", type=int, default=GRAINE_DEFAUT)
    ap.add_argument("--documents", type=int, default=64)
    ap.add_argument("--source", default=str(SOURCE_DEFAUT))
    ap.add_argument("--sortie", default=str(SORTIE_DEFAUT))
    ap.add_argument("--base-neg", default=str(RACINE / "work/r31-ablation/train-neg.jsonl"))
    ap.add_argument("--jeu-noms", choices=("court", "long"), default="court",
                    help="court = 81 maisons (défaut) ; long = 160 maisons (plus de docs)")
    a = ap.parse_args(argv)
    res = generer_extra(a.graine, a.documents, pathlib.Path(a.source),
                        NOMS_LONG if a.jeu_noms == "long" else None)
    meta = ecrire_sortie(res, pathlib.Path(a.sortie), pathlib.Path(a.base_neg))
    print(json.dumps({k: meta[k] for k in ("documents_gardes", "exemples_positifs",
                                           "exemples_negatifs", "taches_positives",
                                           "controles_negatifs", "combine_n")},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
