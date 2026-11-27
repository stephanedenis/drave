#!/usr/bin/env python3
"""flou_calibration.py — le degré est-il une confiance ? l'`inconnu` annonce-t-il l'instabilité ?

POURQUOI. Le contrat des trois mondes fait du degré une **annotation** et de l'`inconnu` un
**statut** (Ł3). Une annotation n'est utile que si elle est **calibrée** : un degré élevé doit
être **stable** (une perturbation d'un mot ne le fait pas disparaître), un `inconnu` élevé doit
annoncer une signature **fragile**. Sinon le flou est un vocabulaire, pas une garantie.

LE DISPOSITIF. Sur les articles de la DUDH anglaise :
  - on calcule les degrés V14 (décomposeur à graphe) et l'`inconnu` (part des mots de contenu
    non couverts) ;
  - on **perturbe** un mot de contenu : on le remplace par un autre mot de contenu du corpus,
    et on recalcule les degrés ;
  - on mesure le **basculement de présence** d'un atome (présent → absent, ou l'inverse) et la
    **variation** |Δdegré| par atome.

DEUX CALIBRATIONS.
  A. **le degré** : taux de basculement par tranche de degré → τ_bas (bascule ≥ 50 %) et
     τ_haut (bascule ≤ 5 %). Ce sont les seuils Ł3, **mesurés**, pas choisis.
  B. **l'`inconnu`** : par article, l'`inconnu` prédit-il l'instabilité moyenne (|Δ|) ?
     Spearman, avec 1 000 permutations des `inconnu` comme contrôle.

CONTRÔLES. Perturbation par le mot lui-même (Δ = 0 attendu) ; permutations des `inconnu` ;
et le taux de basculement au hasard (la fréquence de base de chaque atome).

SORTIE. `reports/flou-calibration.json` et un tableau markdown.

USAGE.
  python3 tools/flou_calibration.py --articles 30 --perturbations 10
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"]
TRANCHES = [0.0, 0.005, 0.01, 0.02, 0.05, 0.10, 0.20, 1.01]


def charger():
    sys.path.insert(0, str(RACINE))
    from tools.rsn_atomes import charger_decomposeur
    return charger_decomposeur()[0]


def contenu(decomp, texte: str):
    """Les mots de contenu (token, signature) et les degrés du texte."""
    r = decomp.decompose(texte)
    mots, degres, inconnus = [], {a: 0.0 for a in ATOMES}, 0
    for i, tok in enumerate(r.tokens):
        l1 = r.l1_morphology[i] if i < len(r.l1_morphology) else {}
        l3 = r.l3_v14[i] if i < len(r.l3_v14) else {}
        if l1.get("is_function"):
            continue
        v14 = l3.get("v14") or {}
        if l3.get("source") != "lexicon":
            inconnus += 1
        if v14:
            for a, w in v14.items():
                if a in degres:
                    degres[a] += float(w)
            mots.append((tok, v14))
    total = sum(degres.values())
    degres = {a: (v / total if total else 0.0) for a, v in degres.items()}
    return {"tokens": r.tokens, "mots": mots, "degres": degres,
            "inconnu": inconnus / max(len(mots), 1), "contenus": len(mots)}


def remplacer(texte: str, mot: str, autre: str) -> str:
    """Remplace la première occurrence entière du mot (insensible à la casse)."""
    import re
    return re.sub(rf"\b{re.escape(mot)}\b", autre, texte, count=1, flags=re.IGNORECASE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--articles", type=int, default=30)
    ap.add_argument("--perturbations", type=int, default=10)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/flou-calibration.json"))
    a = ap.parse_args()

    decomp = charger()
    articles = {}
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if d.get("iso3") == "eng" and isinstance(d.get("art"), int) and 1 <= d["art"] <= a.articles:
            articles[d["art"]] = d["texte"]
    articles = dict(sorted(articles.items()))

    base = {art: contenu(decomp, t) for art, t in articles.items()}
    vocab = sorted({m for c in base.values() for m, _ in c["mots"]})
    rng = random.Random(a.graine)

    # ── A. basculement de présence par tranche de degré
    bascules = {i: [0, 0] for i in range(len(TRANCHES) - 1)}  # [bascule, total]
    variations = []
    par_article = []
    for art, c in base.items():
        jetons = c["mots"]
        if not jetons:
            continue
        instab = []
        for k in range(a.perturbations):
            mot, _ = jetons[rng.randrange(len(jetons))]
            autre = vocab[rng.randrange(len(vocab))]
            if autre == mot:
                continue
            texte2 = remplacer(articles[art], mot, autre)
            c2 = contenu(decomp, texte2)
            d = [abs(c2["degres"][x] - c["degres"][x]) for x in ATOMES]
            instab.append(float(np.mean(d)))
            variations.extend(d)
            for j, x in enumerate(ATOMES):
                p0 = c["degres"][x] > 0
                p1 = c2["degres"][x] > 0
                tranche = next((i for i in range(len(TRANCHES) - 1)
                                if TRANCHES[i] <= c["degres"][x] < TRANCHES[i + 1]), None)
                if tranche is not None:
                    bascules[tranche][1] += 1
                    bascules[tranche][0] += int(p0 != p1)
        par_article.append({"article": art, "inconnu": c["inconnu"], "contenus": c["contenus"],
                            "instabilite": float(np.mean(instab)) if instab else None})

    courbe = []
    for i in range(len(TRANCHES) - 1):
        b, n = bascules[i]
        courbe.append({"tranche": [TRANCHES[i], TRANCHES[i + 1]], "bascule": b, "total": n,
                       "taux": round(b / n, 4) if n else None})
    taux = [x for x in courbe if x["taux"] is not None]
    tau_haut = next((x["tranche"][1] for x in taux if x["taux"] <= 0.05), None)
    tau_bas = next((x["tranche"][1] for x in reversed(taux) if x["taux"] >= 0.5), None)

    # ── contrôle : remplacer un mot par lui-même ne doit rien changer
    auto = []
    for art, c in base.items():
        if not c["mots"]:
            continue
        mot, _ = c["mots"][rng.randrange(len(c["mots"]))]
        c2 = contenu(decomp, remplacer(articles[art], mot, mot))
        auto.append(float(np.max([abs(c2["degres"][x] - c["degres"][x]) for x in ATOMES])))

    # ── B. l'inconnu prédit-il l'instabilité ?
    xs = [p["inconnu"] for p in par_article if p["instabilite"] is not None]
    ys = [p["instabilite"] for p in par_article if p["instabilite"] is not None]
    from scipy.stats import spearmanr
    rho = float(spearmanr(xs, ys).statistic) if len(xs) > 2 else float("nan")
    rngp = np.random.default_rng(a.graine)
    nul = []
    for _ in range(1000):
        perm = rngp.permutation(len(xs))
        nul.append(float(spearmanr(np.array(xs)[perm], ys).statistic))
    p = (1 + sum(1 for v in nul if abs(v) >= abs(rho))) / (1 + len(nul))

    res = {"schema": "drave.flou-calibration", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"articles": list(articles), "perturbations": a.perturbations,
                          "remplacement": "un mot de contenu par un autre mot du corpus",
                          "mesure": "bascule de présence + |Δdegré| par atome"},
           "calibration_degre": {"courbe": courbe, "tau_haut": tau_haut, "tau_bas": tau_bas},
           "calibration_inconnu": {"rho": round(rho, 4), "p": round(p, 4), "n": len(xs),
                                    "nul_moyen": round(float(np.mean(nul)), 4),
                                    "par_article": par_article},
           "controles": {"variation_moyenne": round(float(np.mean(variations)), 6) if variations else None,
                          "auto_remplacement_max": round(float(max(auto)), 9) if auto else None,
                          "articles_sans_contenu": sum(1 for c in base.values() if not c["mots"])}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\n| tranche de degré | basculements | total | taux |")
    print("|---|---:|---:|---:|")
    for x in courbe:
        taux = "—" if x["taux"] is None else f"{x['taux']:.3f}"
        print(f"| [{x['tranche'][0]}, {x['tranche'][1]}) | {x['bascule']} | {x['total']} | {taux} |")
    print(f"\nτ_bas (bascule ≥ 50 %) : {tau_bas} · τ_haut (bascule ≤ 5 %) : {tau_haut}")
    print(f"inconnu → instabilité : ρ = {rho:+.3f} (n = {len(xs)}, p = {p:.3f}, nul {np.mean(nul):+.3f})")
    print(f"contrôle auto-remplacement : Δmax = {res['controles']['auto_remplacement_max']}")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
