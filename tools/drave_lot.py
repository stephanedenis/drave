#!/usr/bin/env python3
"""drave_lot.py — le lot de 100 documents signés et vérifiés (le critère de sortie de la phase 0).

POURQUOI. Le CLI signe un document ; le quotidien en signe des **dizaines**. Ce banc prend 100 textes
réels et hétérogènes — 30 articles de la DUDH en anglais, 30 en français, 20 paires de Verne en
anglais, 20 en français —, les signe (la RSN), les vérifie (**les deux codecs**), corrompt 5 documents
(le contrôle négatif), et mesure : la couverture, les statuts Ł3, la taille du produit, le temps.

SORTIE. `work/lot-100/docs/*.rsn.json` et `reports/lot-100.json`.

USAGE.
  python3 tools/drave_lot.py --docs 100
"""
from __future__ import annotations

import argparse, json, pathlib, subprocess, sys, tempfile, time
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.drave_quotidien import signer_en, signer_fr
from tools.rsn_atomes import charger_decomposeur
from tools.rsn_codec import encoder, verifier
from tools.lexique_v14 import charger


def corpus(n: int) -> list[dict]:
    docs = []
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if isinstance(d.get("art"), int) and d.get("texte") and d.get("iso3") in ("eng", "fra"):
            docs.append({"id": f"dudh-{d['iso3']}-{d['art']}", "langue": "en" if d["iso3"] == "eng" else "fr",
                         "source": "DUDH", "texte": d["texte"]})
    v = json.load(open(RACINE / "data/alignement/verne_fr_en.json", encoding="utf-8"))
    for k, p in enumerate(v.get("paires", [])[:20]):
        if p.get("en"):
            docs.append({"id": f"verne-en-{k}", "langue": "en", "source": "Verne", "texte": p["en"]})
        if p.get("fr"):
            docs.append({"id": f"verne-fr-{k}", "langue": "fr", "source": "Verne", "texte": p["fr"]})
    en = [d for d in docs if d["langue"] == "en"][:50]
    fr = [d for d in docs if d["langue"] == "fr"][:50]
    return (en + fr)[:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", type=int, default=100)
    ap.add_argument("--sortie", default=str(RACINE / "work/lot-100"))
    ap.add_argument("--json", default=str(RACINE / "reports/lot-100.json"))
    a = ap.parse_args()
    out = pathlib.Path(a.sortie); (out / "docs").mkdir(parents=True, exist_ok=True)
    docs = corpus(a.docs)
    decomp, _ = charger_decomposeur()
    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    rust = RACINE / "drave-core/target/release/drave"
    lignes, corrompus = [], 0
    for d in docs:
        t0 = time.perf_counter()
        c = signer_en(d["texte"], decomp) if d["langue"] == "en" else signer_fr(d["texte"], lex, ybar)
        doc = encoder(c["body"], c["annotation"])
        ms = round((time.perf_counter() - t0) * 1000)
        refus = verifier(doc)
        chemin = out / "docs" / (d["id"] + ".rsn.json")
        chemin.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
        valide_rust = None
        if rust.exists():
            r = subprocess.run([str(rust), "--rsn-doc", str(chemin)], capture_output=True, text=True)
            valide_rust = r.returncode == 0
        st = c["annotation"]["statut_l3"]
        lignes.append({"id": d["id"], "langue": d["langue"], "source": d["source"], "jetons": c["jetons"],
                        "atomes": c["atomes_distincts"], "couverture": c["annotation"]["couverture"],
                        "inconnu": c["annotation"]["inconnu"], "vrai": sum(1 for s in st.values() if s == "vrai"),
                        "inconnu_statut": sum(1 for s in st.values() if s == "inconnu"),
                        "faux": sum(1 for s in st.values() if s == "faux"),
                        "produit_chiffres": c["produit_chiffres"], "hash": c["hash"][:16],
                        "valide_python": not refus, "valide_rust": valide_rust, "ms": ms})
        # le contrôle négatif : 5 documents corrompus, sur 20
        if len(lignes) % 20 == 0:
            faux = json.loads(json.dumps(doc)); faux["sha256"] = "0" * 64
            if "RSN_HASH" in verifier(faux):
                corrompus += 1
        if len(lignes) % 20 == 0:
            print(f"[lot] {len(lignes)} documents signés", file=sys.stderr, flush=True)
    en = [l for l in lignes if l["langue"] == "en"]
    fr = [l for l in lignes if l["langue"] == "fr"]
    agr = lambda ls, k: round(float(np.mean([l[k] for l in ls])), 4) if ls else None
    res = {"schema": "drave.lot-100", "version": 1, "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"documents": len(lignes), "en": len(en), "fr": len(fr),
                           "sources": {"DUDH": sum(1 for l in lignes if l["source"] == "DUDH"),
                                        "Verne": sum(1 for l in lignes if l["source"] == "Verne")}},
           "documents": lignes,
           "agregat": {"couverture_moyenne": {"en": agr(en, "couverture"), "fr": agr(fr, "couverture")},
                        "inconnu_moyen": {"en": agr(en, "inconnu"), "fr": agr(fr, "inconnu")},
                        "produit_chiffres_moyen": {"en": agr(en, "produit_chiffres"), "fr": agr(fr, "produit_chiffres")},
                        "ms_moyen": {"en": agr(en, "ms"), "fr": agr(fr, "ms")},
                        "statuts": {"vrai": sum(l["vrai"] for l in lignes),
                                     "inconnu": sum(l["inconnu_statut"] for l in lignes),
                                     "faux": sum(l["faux"] for l in lignes)},
                        "verifies_python": sum(1 for l in lignes if l["valide_python"]),
                        "verifies_rust": sum(1 for l in lignes if l["valide_rust"])},
           "controles": {"corrompus_refuses": corrompus, "corrompus_testes": len(lignes) // 20},
           "verdict": {"tous_valides": all(l["valide_python"] for l in lignes) and all(l["valide_rust"] is not False for l in lignes),
                        "corrompus_tous_refuses": corrompus == len(lignes) // 20}}
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n{len(lignes)} documents · en {len(en)} / fr {len(fr)}")
    print(f"couverture : en {res['agregat']['couverture_moyenne']['en']} · fr {res['agregat']['couverture_moyenne']['fr']}")
    print(f"vérifiés : Python {res['agregat']['verifies_python']}/{len(lignes)} · Rust {res['agregat']['verifies_rust']}/{len(lignes)}")
    print(f"corrompus refusés : {corrompus}/{len(lignes)//20}")
    print(f"temps : en {res['agregat']['ms_moyen']['en']} ms · fr {res['agregat']['ms_moyen']['fr']} ms")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
