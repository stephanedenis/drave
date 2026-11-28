#!/usr/bin/env python3
"""compose_sens.py — N6.6e : la composition des trois mondes EXÉCUTÉE sur un texte.

POURQUOI. Le banc à trois colonnes (N6.6) a dit la pièce manquante : les trois mondes sont mesurés,
la composition a un contrat et trois blocs, mais rien ne les **exécute ensemble sur un texte**. Ce
pipeline le fait, dans l'ordre des guaranties :

  M (le mathématique) : le corps exact (comptes, ordre, niveaux) → le produit de premiers, le hash ;
  F (le flou)         : les degrés V14 (annotation), l'inconnu, le statut Ł3 (τ_haut mesuré) ;
  N (le neuronal)     : l'instrument qui lit la surface (le décomposeur à graphe) et la porte RSN
                        (le codec) qui VÉRIFIE le document avant de le rendre.

CE QUI EST MESURÉ. Par texte : les identités (produit, hash), les degrés, les statuts, l'inconnu, la
validation du codec, et la **cohérence** entre les trois (les atomes du corps ⊆ les degrés ; le
produit et le hash recalculés ; les statuts conformes à la règle τ/coverage).

CONTRÔLES. Le mélange : même produit, hash différent, mêmes degrés. La corruption : le codec refuse
(`RSN_HASH`). Le non-sens : `inconnu` élevé, produit différent.

SORTIE. `reports/composition-sens.json` et un tableau.

USAGE.
  python3 tools/compose_sens.py --articles 3
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.rsn_atomes import ATOMES, charger_decomposeur, corps as construire, melange_mots, melange_caracteres
from tools.rsn_codec import encoder, verifier, canonique, sha, produit as recalculer_produit

TAU_HAUT = 0.01   # mesuré (flou-calibration) : 0/2 922 basculements au-dessus de 0,02, seuil 0,01


def composer(decomp, texte: str) -> dict:
    """Le pipeline N → F → M sur un texte ; rend le document, la validation et la cohérence."""
    c = construire(decomp, texte)
    doc = encoder(c["body"], c["annotation"])
    refus = verifier(doc)
    # la cohérence : le corps est un résumé des degrés ; les deux viennent du même instrument.
    atomes_corps = set(doc["corps"]["atomes"])
    atomes_degres = {a for a, v in doc["annotation"]["degres"].items() if v > 0}
    # le statut Ł3 : vrai si le degré atteint τ, inconnu si le degré est faible ou la couverture
    # est trouée, faux si le degré est nul ET la couverture est complète.
    inconnu = doc["annotation"]["inconnu"]
    statuts = {}
    for a, v in doc["annotation"]["degres"].items():
        if v >= TAU_HAUT:
            statuts[a] = "vrai"
        elif v > 0 or inconnu > 0:
            statuts[a] = "inconnu"
        else:
            statuts[a] = "faux"
    n_vrai = sum(1 for s in statuts.values() if s == "vrai")
    n_inconnu = sum(1 for s in statuts.values() if s == "inconnu")
    n_faux = sum(1 for s in statuts.values() if s == "faux")
    coherence = {
        "atomes_corps_inclus_degres": atomes_corps <= atomes_degres,
        "produit_recalcule": str(recalculer_produit(doc["corps"]["atomes"])) == doc["identites"]["produit"],
        "hash_recalcule": sha(canonique(doc["corps"])) == doc["identites"]["hash"] == doc["sha256"],
        "statuts_coherents": all(statuts[a] == "vrai" for a in atomes_corps if doc["annotation"]["degres"][a] >= TAU_HAUT),
        "doc_valide": refus == [],
    }
    return {"texte": texte, "jetons": c["jetons"], "contenus": c["contenus"],
            "atomes_corps": sorted(atomes_corps), "produit": doc["identites"]["produit"],
            "produit_chiffres": len(doc["identites"]["produit"]), "hash": doc["identites"]["hash"],
            "degres": doc["annotation"]["degres"], "inconnu": inconnu,
            "statuts": statuts, "statuts_compte": {"vrai": n_vrai, "inconnu": n_inconnu, "faux": n_faux},
            "refus": refus, "coherence": coherence, "coherent": all(coherence.values()),
            "doc": doc}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--articles", type=int, default=3)
    ap.add_argument("--json", default=str(RACINE / "reports/composition-sens.json"))
    a = ap.parse_args()
    decomp, _ = charger_decomposeur()
    articles = {}
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if d.get("iso3") == "eng" and isinstance(d.get("art"), int) and 1 <= d["art"] <= a.articles:
            articles[d["art"]] = d["texte"]
    lignes = []
    for art, texte in sorted(articles.items()):
        r = composer(decomp, texte)
        # contrôle 1 : le mélange
        m = composer(decomp, melange_mots(texte, 0))
        # contrôle 2 : la corruption du document
        faux = json.loads(json.dumps(r["doc"]))
        faux["sha256"] = "0" * 64
        faux["identites"]["hash"] = "0" * 64
        refus_faux = verifier(faux)
        # contrôle 3 : le non-sens
        ns = composer(decomp, melange_caracteres(texte, 0))
        lignes.append({"article": art, "jetons": r["jetons"], "atomes": len(r["atomes_corps"]),
                        "produit_chiffres": r["produit_chiffres"], "hash": r["hash"][:16],
                        "vrai": r["statuts_compte"]["vrai"], "inconnu_statut": r["statuts_compte"]["inconnu"],
                        "faux": r["statuts_compte"]["faux"], "inconnu": r["inconnu"],
                        "valide": not r["refus"], "coherent": r["coherent"],
                        "melange_meme_produit": m["produit"] == r["produit"],
                        "melange_hash_different": m["hash"] != r["hash"],
                        "melange_memes_degres": m["degres"] == r["degres"],
                        "corruption_refusee": "RSN_HASH" in refus_faux,
                        "non_sens_inconnu": ns["inconnu"],
                        "non_sens_produit_different": ns["produit"] != r["produit"]})
        print(f"[compose] art {art} : {r['jetons']} jetons · {len(r['atomes_corps'])} atomes · "
              f"statuts {r['statuts_compte']} · valide {not r['refus']} · cohérent {r['coherent']}", file=sys.stderr, flush=True)
    controles = {
        "tous_coherents": all(l["coherent"] for l in lignes),
        "tous_valides": all(l["valide"] for l in lignes),
        "melange_meme_produit": all(l["melange_meme_produit"] for l in lignes),
        "melange_hash_different": all(l["melange_hash_different"] for l in lignes),
        "melange_memes_degres": all(l["melange_memes_degres"] for l in lignes),
        "corruption_refusee": all(l["corruption_refusee"] for l in lignes),
        "non_sens_inconnu_eleve": all(l["non_sens_inconnu"] >= 0.9 for l in lignes),
        "non_sens_produit_different": all(l["non_sens_produit_different"] for l in lignes),
    }
    res = {"schema": "drave.composition-sens", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "pipeline": ["M — le corps exact, le produit, le hash", "F — les degrés, l'inconnu, le statut Ł3",
                         "N — l'instrument qui lit la surface, la porte qui vérifie"],
           "tau_haut": TAU_HAUT, "corpus": {"source": "data/udhr/articles.jsonl", "langue": "eng"},
           "textes": lignes, "controles": controles}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| art | jetons | atomes | vrai | inconnu | faux | inconnu (couverture) | produit (ch.) | cohérent | mélange : sac = / hash ≠ | corruption refusée |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|")
    for l in lignes:
        print(f"| {l['article']} | {l['jetons']} | {l['atomes']} | {l['vrai']} | {l['inconnu_statut']} | {l['faux']} | "
              f"{l['inconnu']:.3f} | {l['produit_chiffres']} | {'oui' if l['coherent'] else 'NON'} | "
              f"{'oui' if l['melange_meme_produit'] else 'NON'} / {'oui' if l['melange_hash_different'] else 'NON'} | "
              f"{'oui' if l['corruption_refusee'] else 'NON'} |")
    print(f"\ncontrôles : {sum(1 for v in controles.values() if v)}/{len(controles)}")
    print(f"JSON : {a.json}")


if __name__ == "__main__":
    main()
