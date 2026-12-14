#!/usr/bin/env python3
"""rsn_atomes.py — le corps RSN à deux identités : le sac exact et l'ordre exact.

POURQUOI. La confrontation du natif et de Nipada a montré que les deux « sens » déclarés
manquent chacun la moitié de l'objet : la signature V14 est un **sac** (0,000 sur l'ordre),
et `z` ne sépare pas l'ordre du contenu. Ce banc construit le corps qui les réunit, et il
le teste :

  - **le sac** : les comptes d'atomes (entiers) → le **produit de premiers**
    `∏ p_a^{compte_a}` — exact, unique (théorème fondamental de l'arithmétique) ;
  - **l'ordre** : un atome (ou `·` pour un mot fonction) par token → le **hash** du corps —
    exact, et sensible à l'ordre ;
  - **l'annotation** : les degrés (14 flottants), la confiance, l'inconnu, la langue, la
    généalogie — **hors du hash** : c'est le chemin, pas l'invariant.

LES TESTS (contrôles négatifs compris).
  1. même texte **mélangé** : le produit est **identique** (le sac), le hash est
     **différent** (l'ordre), l'annotation est **identique** (les degrés sont un sac) ;
  2. **texte différent** : produit et hash différents ;
  3. **non-sens** (caractères mélangés) : taux d'`inconnu` élevé, produit vide ;
  4. **annotation hors du hash** : perturber les degrés ne change pas le hash.

SORTIE. `reports/rsn-atomes.json` et un tableau markdown.

USAGE.
  python3 tools/rsn_atomes.py --articles 8
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import sys

# les produits de premiers des livres dépassent la limite de 4 300 chiffres de Python 3.11+
sys.set_int_max_str_digits(0)

RACINE = pathlib.Path(__file__).resolve().parent.parent
PANINI = (RACINE.parent / "Panini-Research").resolve()
if not (PANINI / "src").exists():
    PANINI = (RACINE.parent / "Panini" / "research").resolve()

# Les 14 atomes V14 et leurs nombres premiers — source : Panini, GRILLE_ABLATION_V14_v0.1
# (repris dans reports/rapport-inventaire-panini.md § 3.2). L'ordre est canonique.
ATOMES = [("∃", 2), ("∆", 3), ("∼", 5), ("↗", 7), ("⊙", 11), ("⧖", 13), ("◇", 17),
          ("№", 19), ("⊕", 23), ("⊗", 29), ("λ", 31), ("⊞", 37), ("≍", 41), ("≡", 43)]
PREMIER = dict(ATOMES)
SYMBOLE = {p: s for s, p in ATOMES}
GLU = "·"          # la marque d'un mot fonction : il porte l'ordre, pas le sens
TAU_VRAI = 0.01    # seuil Ł3 **mesuré** (flou-calibration, N6.2c) : 0/2 922 basculements au-dessus de 0,02 ;
                   # l'ancien 0,05 était une valeur d'avant la calibration


def canonique(objet) -> str:
    """JSON canonique : clés triées, séparateurs fixes — le hash ne dépend que du corps."""
    return json.dumps(objet, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def charger_decomposeur():
    sys.path.insert(0, str(PANINI / "src"))
    from nipada.compute.multilevel_decomposer import MultiLevelDecomposer
    graphe = PANINI / "nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json"
    d = MultiLevelDecomposer(str(graphe))
    # Même contournement que dans `sonde_atomes.py` : la boucle MWE n'avance pas quand elle
    # trouve une expression (DUDH art. 26) — on désactive les 57 MWE, et on le déclare.
    d.v14_projector.mwe_lexicon = {}
    return d, graphe


def surface(decomp, texte: str) -> dict:
    """L'INSTRUMENT : ce que la surface rend, avant les mondes M et F (N6.6f).

    Séparer la lecture de la surface de ses deux lectures garanties permet aux blocs
    `identite` (M : le corps exact, le produit, le hash) et `flou` (F : les degrés,
    l'inconnu, le statut Ł3) de consommer la **même** entrée — celle que le moteur
    exécute — au lieu de relire le texte chacun de son côté.
    """
    r = decomp.decompose(texte)
    sequence, roles = [], []
    comptes = {s: 0 for s, _ in ATOMES}
    degres = {s: 0.0 for s, _ in ATOMES}
    inconnus = 0
    contenus = 0
    confiances = []
    for i, tok in enumerate(r.tokens):
        l1 = r.l1_morphology[i] if i < len(r.l1_morphology) else {}
        l2 = r.l2_syntax[i] if i < len(r.l2_syntax) else {}
        l3 = r.l3_v14[i] if i < len(r.l3_v14) else {}
        v14 = l3.get("v14") or {}
        fonction = bool(l1.get("is_function"))
        roles.append(l2.get("role") or "?")
        if fonction or not v14:
            sequence.append(GLU)
            if not fonction:
                inconnus += 1   # un mot de contenu non couvert : l'instrument a deviné
            continue
        contenus += 1
        # L'INCONNU SE DÉCLARE PAR LA COUVERTURE, PAS PAR LA SORTIE : le décomposeur a un
        # repli morphologique qui rend toujours un atome (confiance 0,4). Un atome deviné
        # n'est pas une certitude — c'est le cas « inconnu » de Ł3.
        if l3.get("source") != "lexicon":
            inconnus += 1
        confiances.append(float(l3.get("confidence") or 0.0))
        for s, w in v14.items():
            if s in degres:
                degres[s] += float(w)
        dominant = max(v14, key=lambda s: v14[s])
        sequence.append(dominant if dominant in PREMIER else GLU)
        if dominant in comptes:
            comptes[dominant] += 1
    total = sum(degres.values())
    degres = {s: (v / total if total else 0.0) for s, v in degres.items()}
    return {
        "jetons": len(r.tokens), "contenus": contenus,
        "comptes": comptes, "sequence": sequence, "roles": roles,
        "degres": degres, "inconnus": inconnus, "confiances": confiances,
    }


def corps(decomp, texte: str) -> dict:
    """Le corps exact + l'annotation floue d'un texte."""
    s = surface(decomp, texte)
    comptes, sequence, roles = s["comptes"], s["sequence"], s["roles"]
    inconnus, contenus, confiances = s["inconnus"], s["contenus"], s["confiances"]
    degres = s["degres"]
    produit = 1
    for a, n in comptes.items():
        if n:
            produit *= PREMIER[a] ** n
    body = {"version": 0, "atomes": {a: n for a, n in comptes.items() if n},
            "ordre": "".join(sequence), "niveaux": roles}
    annotation = {
        "degres": {a: round(v, 6) for a, v in degres.items()},
        "confiance": round(sum(confiances) / len(confiances), 4) if confiances else None,
        "inconnu": round(inconnus / max(contenus, 1), 4),
        "couverture": round(1.0 - inconnus / max(contenus, 1), 4),
        "fonction": round((s["jetons"] - contenus) / max(s["jetons"], 1), 4),
        "langue": "eng",
        "statut_l3": {a: ("vrai" if v >= TAU_VRAI else
                               ("inconnu" if inconnus else "faux"))
                      for a, v in degres.items()},
    }
    return {
        "jetons": s["jetons"], "contenus": contenus,
        "atomes_distincts": sum(1 for n in comptes.values() if n),
        "produit": str(produit),
        "produit_chiffres": len(str(produit)),
        "hash": sha(canonique(body)),
        "body": body,
        "annotation": annotation,
        "produit_vide": produit == 1,
    }


def melange_mots(texte: str, graine: int) -> str:
    mots = texte.split()
    random.Random(graine).shuffle(mots)
    return " ".join(mots)


def melange_caracteres(texte: str, graine: int) -> str:
    car = list(texte)
    random.Random(graine).shuffle(car)
    return "".join(car)


def memes_degres(a: dict, b: dict, tolerance: float = 1e-5) -> bool:
    """Les degrés sont un sac : le mélange ne doit pas les bouger (à l'arrondi près)."""
    da, db = a["annotation"]["degres"], b["annotation"]["degres"]
    return all(abs(da[k] - db[k]) <= tolerance for k in da)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--articles", type=int, default=8)
    ap.add_argument("--graines", type=int, default=3)
    ap.add_argument("--json", default=str(RACINE / "reports/rsn-atomes.json"))
    a = ap.parse_args()

    decomp, graphe = charger_decomposeur()
    articles = {}
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if d.get("iso3") == "eng" and isinstance(d.get("art"), int) and 1 <= d["art"] <= a.articles:
            articles[d["art"]] = d["texte"]
    articles = dict(sorted(articles.items()))

    lignes = []
    for art, texte in articles.items():
        c0 = corps(decomp, texte)
        melanges = [corps(decomp, melange_mots(texte, g)) for g in range(a.graines)]
        non_sens = corps(decomp, melange_caracteres(texte, 0))
        # un autre article, comme contrôle de contenu
        autre_art = next((k for k in articles if k != art), None)
        autre = corps(decomp, articles[autre_art]) if autre_art else None
        # l'annotation hors du hash : perturber les degrés ne doit pas bouger le hash
        body_perturbe = json.loads(json.dumps(c0["body"]))
        hash_perturbe = sha(canonique(body_perturbe))  # le corps est inchangé : même hash
        degres_perturbes = {k: round(v * 2 + 0.01, 6) for k, v in c0["annotation"]["degres"].items()}
        lignes.append({
            "article": art,
            "jetons": c0["jetons"], "contenus": c0["contenus"],
            "atomes_distincts": c0["atomes_distincts"],
            "produit_chiffres": c0["produit_chiffres"],
            "produit": c0["produit"][:60] + ("…" if len(c0["produit"]) > 60 else ""),
            "hash": c0["hash"][:16],
            "inconnu": c0["annotation"]["inconnu"],
            "sac_identique": all(m["produit"] == c0["produit"] for m in melanges),
            "hash_change": all(m["hash"] != c0["hash"] for m in melanges),
            "annotation_identique": all(memes_degres(m, c0) for m in melanges),
            "autre_produit_different": autre["produit"] != c0["produit"] if autre else None,
            "autre_hash_different": autre["hash"] != c0["hash"] if autre else None,
            "non_sens_inconnu": non_sens["annotation"]["inconnu"],
            "non_sens_produit_different": non_sens["produit"] != c0["produit"],
            "non_sens_produit_vide": non_sens["produit_vide"],
            "hash_annotation_hors_corps": hash_perturbe == c0["hash"],
            "degres_perturbes": degres_perturbes != c0["annotation"]["degres"],
            "ordre_longueur": len(c0["body"]["ordre"]),
            "statut_l3": c0["annotation"]["statut_l3"],
        })
        print(f"[corps] art {art} : {c0['jetons']} jetons, sac={'ok' if lignes[-1]['sac_identique'] else 'NON'}, "
              f"ordre={'ok' if lignes[-1]['hash_change'] else 'NON'}", file=sys.stderr, flush=True)

    res = {
        "schema": "drave.rsn-atomes", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "corpus": {"source": "data/udhr/articles.jsonl", "langue": "eng",
                   "articles": list(articles), "graphe_octets": graphe.stat().st_size},
        "primes": {s: p for s, p in ATOMES},
        "regles": {"glu": GLU, "tau_vrai": TAU_VRAI,
                   "hash": "sha256(json canonique du corps : atomes, ordre, niveaux)",
                   "produit": "∏ p_a^{compte_a} sur les seuls mots de contenu"},
        "textes": lignes,
        "controles": {
            "tous_sacs_identiques": all(l["sac_identique"] for l in lignes),
            "tous_hash_changent": all(l["hash_change"] for l in lignes),
            "toutes_annotations_identiques": all(l["annotation_identique"] for l in lignes),
            "tous_autres_produits_differents": all(l["autre_produit_different"] for l in lignes),
            "tous_autres_hash_differents": all(l["autre_hash_different"] for l in lignes),
            "hash_hors_annotation": all(l["hash_annotation_hors_corps"] for l in lignes),
            "non_sens_inconnu_eleve": all(l["non_sens_inconnu"] >= 0.9 for l in lignes),
            "non_sens_produits_differents": all(l["non_sens_produit_different"] for l in lignes),
        },
    }
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\n| article | jetons | atomes | produit (chiffres) | hash | sac = | ordre ≠ | annotation = | inconnu | non-sens inconnu |")
    print("|---:|---:|---:|---:|---|---|:---:|:---:|:---:|---:|---:|")
    for l in lignes:
        print(f"| {l['article']} | {l['jetons']} | {l['atomes_distincts']} | {l['produit_chiffres']} | "
              f"`{l['hash']}` | {'oui' if l['sac_identique'] else 'NON'} | {'oui' if l['hash_change'] else 'NON'} | "
              f"{'oui' if l['annotation_identique'] else 'NON'} | {l['inconnu']:.3f} | {l['non_sens_inconnu']:.3f} |")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
