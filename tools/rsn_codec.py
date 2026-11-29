#!/usr/bin/env python3
"""rsn_codec.py — le format RSN v0 : encoder, refuser, rejouer.

POURQUOI. Le corps à deux identités existait en mémoire (`tools/rsn_atomes.py`) ; un format
existe quand il se **sérialise**, se **vérifie** et se **refuse**. Ce codec est la référence
de [`docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md) :

  - `encoder(corps, annotation)` → un document à six clés, canonicalisé, avec `produit`,
    `hash` et `sha256` ;
  - `verifier(doc)` → la liste des refus (format, version, clé, atome, compte, flottant,
    ordre, niveaux, hash, produit, fuite d'annotation) ;
  - `autotest()` → les 11 refus nommés + un aller-retour valide (le contrôle négatif) ;
  - `--articles N` → construit N documents depuis la DUDH, mesure le coût, écrit le JSON.

SORTIE. `reports/format-rsn.json` et un tableau markdown.

USAGE.
  python3 tools/rsn_codec.py --autotest
  python3 tools/rsn_codec.py --articles 8
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

# les produits de premiers des livres dépassent la limite de 4 300 chiffres de Python 3.11+
sys.set_int_max_str_digits(0)
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent

ATOMES = [("∃", 2), ("∆", 3), ("∼", 5), ("↗", 7), ("⊙", 11), ("⧖", 13), ("◇", 17),
          ("№", 19), ("⊕", 23), ("⊗", 29), ("λ", 31), ("⊞", 37), ("≍", 41), ("≡", 43)]
PREMIER = dict(ATOMES)
SYMBOLES = {s for s, _ in ATOMES}
GLU = "·"
CLES = {"format", "version", "corps", "annotation", "identites", "sha256"}


def canonique(objet) -> str:
    return json.dumps(objet, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def produit(atomes: dict) -> int:
    p = 1
    for s, n in atomes.items():
        p *= PREMIER[s] ** int(n)
    return p


def encoder(corps: dict, annotation: dict) -> dict:
    """Le document canonique. Le hash ne couvre que le corps ; l'annotation est le chemin."""
    corps = {"atomes": {s: int(n) for s, n in corps.get("atomes", {}).items() if int(n) > 0},
             "ordre": str(corps.get("ordre", "")),
             "niveaux": list(corps.get("niveaux", []))}
    h = sha(canonique(corps))
    return {"format": "RSN", "version": 0, "corps": corps, "annotation": annotation,
            "identites": {"produit": str(produit(corps["atomes"])), "hash": h}, "sha256": h}


def verifier(doc) -> list[str]:
    """Les refus, dans l'ordre de la spécification. Une liste vide = le document est valide."""
    e = []
    if not isinstance(doc, dict):
        return ["RSN_FORMAT"]
    if doc.get("format") != "RSN":
        e.append("RSN_FORMAT")
    if doc.get("version") != 0:
        e.append("RSN_VERSION")
    cles = set(doc)
    if cles - CLES:
        e.append("RSN_CLE")
    if CLES - cles:
        e.append("RSN_CLE")
    corps = doc.get("corps")
    if not isinstance(corps, dict):
        return e + ["RSN_CLE"]
    # une annotation dans le corps est une fuite (l'anti-patron nommé)
    if set(corps) & {"annotation", "degres", "langue", "confiance", "statut_l3"}:
        e.append("RSN_FUITE")
    if set(corps) - {"atomes", "ordre", "niveaux"}:
        e.append("RSN_CLE")
    atomes = corps.get("atomes", {})
    if not isinstance(atomes, dict):
        e.append("RSN_COMPTE")
        atomes = {}
    for s, n in atomes.items():
        if s not in SYMBOLES:
            e.append("RSN_ATOME")
        if not isinstance(n, int) or isinstance(n, bool):
            e.append("RSN_FLOTTANT" if isinstance(n, float) else "RSN_COMPTE")
        elif n < 0:
            e.append("RSN_COMPTE")
    ordre, niveaux = corps.get("ordre"), corps.get("niveaux")
    if not isinstance(ordre, str) or any(c not in SYMBOLES | {GLU} for c in ordre):
        e.append("RSN_ORDRE")
    if not isinstance(niveaux, list) or any(not isinstance(x, str) for x in niveaux):
        e.append("RSN_NIVEAUX")
    elif isinstance(ordre, str) and len(niveaux) != len(ordre):
        e.append("RSN_NIVEAUX")
    if not e:
        h = sha(canonique(corps))
        id_ = doc.get("identites", {})
        if id_.get("hash") != h or doc.get("sha256") != h:
            e.append("RSN_HASH")
        if id_.get("produit") != str(produit(atomes)):
            e.append("RSN_PRODUIT")
    return sorted(set(e))


# ─────────────────────────────────────────────────────────── autotest
def autotest() -> int:
    corps = {"atomes": {"∃": 1, "∆": 1, "∼": 2}, "ordre": "·∃·∼·⊗",
             "niveaux": ["modifier", "subject", "verb", "object", "punct", "verb"]}
    ann = {"degres": {"∃": 0.5}, "confiance": 0.9, "inconnu": 0.0, "couverture": 1.0,
           "langue": "eng", "statut_l3": {"∃": "vrai"}}
    doc = encoder(corps, ann)
    cas = [("valide", doc, []),
           ("format", {**doc, "format": "GGUF"}, ["RSN_FORMAT"]),
           ("version", {**doc, "version": 1}, ["RSN_VERSION"]),
           ("clé en trop", {**doc, "extra": 1}, ["RSN_CLE"]),
           ("atome inconnu", {**doc, "corps": {**doc["corps"], "atomes": {"Ω": 1}}}, ["RSN_ATOME"]),
           ("compte négatif", {**doc, "corps": {**doc["corps"], "atomes": {"∃": -1}}}, ["RSN_COMPTE"]),
           ("flottant", {**doc, "corps": {**doc["corps"], "atomes": {"∃": 1.5}}}, ["RSN_FLOTTANT"]),
           ("ordre inconnu", {**doc, "corps": {**doc["corps"], "ordre": "·Z", "niveaux": ["a", "b"]}}, ["RSN_ORDRE"]),
           ("niveaux", {**doc, "corps": {**doc["corps"], "niveaux": ["a"]}}, ["RSN_NIVEAUX"]),
           ("hash", {**doc, "identites": {**doc["identites"], "hash": "0" * 64}}, ["RSN_HASH"]),
           ("produit", {**doc, "identites": {**doc["identites"], "produit": "1"}}, ["RSN_PRODUIT"]),
           ("fuite", {**doc, "corps": {**doc["corps"], "langue": "fra"}}, ["RSN_CLE", "RSN_FUITE"])]
    ok = 0
    for nom, d, attendu in cas:
        obtenu = verifier(d)
        bon = (obtenu == attendu) if attendu else (obtenu == [])
        ok += bon
        print(f"  {'✅' if bon else '❌'} {nom:18s} attendu {attendu or '[]'} · obtenu {obtenu}")
    # aller-retour : décoder ce qui a été encodé redonne le même corps canonique
    round_trip = canonique(json.loads(canonique(doc))["corps"]) == canonique(doc["corps"])
    print(f"  {'✅' if round_trip else '❌'} aller-retour canonique")
    print(f"\nautotest · {ok}/{len(cas)} refus conformes · aller-retour {'ok' if round_trip else 'KO'}")
    return 0 if ok == len(cas) and round_trip else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--autotest", action="store_true")
    ap.add_argument("--articles", type=int, default=8)
    ap.add_argument("--json", default=str(RACINE / "reports/format-rsn.json"))
    a = ap.parse_args()
    if a.autotest:
        sys.exit(autotest())

    sys.path.insert(0, str(RACINE))
    from tools.rsn_atomes import charger_decomposeur, corps as construire

    decomp, graphe = charger_decomposeur()
    articles = {}
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if d.get("iso3") == "eng" and isinstance(d.get("art"), int) and 1 <= d["art"] <= a.articles:
            articles[d["art"]] = d["texte"]
    docs, lignes = {}, []
    for art, texte in sorted(articles.items()):
        t0 = time.perf_counter()
        c = construire(decomp, texte)
        t1 = time.perf_counter()
        doc = encoder(c["body"], c["annotation"])
        t2 = time.perf_counter()
        refus = verifier(doc)
        t3 = time.perf_counter()
        docs[art] = doc
        lignes.append({"article": art, "jetons": c["jetons"], "octets_corps": len(canonique(doc["corps"])),
                       "octets_doc": len(canonique(doc)), "produit_chiffres": len(doc["identites"]["produit"]),
                       "hash": doc["sha256"][:16], "refus": refus,
                       "ms_corps": round((t1 - t0) * 1000, 2), "ms_encoder": round((t2 - t1) * 1000, 2),
                       "ms_verifier": round((t3 - t2) * 1000, 2)})
        print(f"[codec] art {art} : {c['jetons']} jetons, {lignes[-1]['octets_corps']} o de corps, "
              f"refus {refus or 'aucun'}", file=sys.stderr, flush=True)

    res = {"schema": "drave.format-rsn", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "spec": "docs/implantation/format-rsn.md",
           "corpus": {"source": "data/udhr/articles.jsonl", "langue": "eng", "articles": list(articles)},
           "documents": docs, "textes": lignes,
           "controles": {"aucun_refus": all(not l["refus"] for l in lignes),
                         "coût_moyen_verifier_ms": round(sum(l["ms_verifier"] for l in lignes) / len(lignes), 3),
                         "coût_moyen_corps_ms": round(sum(l["ms_corps"] for l in lignes) / len(lignes), 3)}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\n| article | jetons | corps (o) | doc (o) | produit (ch.) | hash | refus |")
    print("|---:|---:|---:|---:|---:|---|---|")
    for l in lignes:
        print(f"| {l['article']} | {l['jetons']} | {l['octets_corps']} | {l['octets_doc']} | "
              f"{l['produit_chiffres']} | `{l['hash']}` | {l['refus'] or 'aucun'} |")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
