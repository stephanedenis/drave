#!/usr/bin/env python3
"""sonde_atomes.py — l'état du natif contient-il les atomes de Nipada, à travers la traduction ?

POURQUOI. Le programme des trois mondes (docs/theorie/trois-mondes.md) dit que le natif doit
intégrer les atomes V14. Avant d'entraîner un chef, une question moins chère : l'information
est-elle **déjà** dans l'état caché ? Si oui, un chef linéaire suffit ; si non, il faut
entraîner — et la sonde le dit avant la dépense.

LE DISPOSITIF. Pour chaque article de la DUDH (1..N) :
  - la **source** est le texte **français** (le natif est entraîné en français) ;
  - la **cible** est la signature V14 du texte **anglais** du même article, calculée par le
    décomposeur à graphe de Panini (lexique 7 542 mots) — l'instrument fort ;
  - la **lecture** est `z`, la moyenne des états cachés du natif sur la fenêtre (192 octets).

Deux sondes, deux questions :
  A. `z(EN) → v14(EN)` : le natif lit-il les atomes du texte qu'il voit ? (contrôle lexical)
  B. `z(FR) → v14(EN)` : les atomes traversent-ils la traduction ? (la question d'universalité)

CONTRÔLES. Ridge avec validation croisée laissée-un-dehors (LOO), cibles permutées (1 000)
pour la distribution nulle, et R² par atome. La fenêtre est la même des deux côtés.

SORTIE. `reports/sonde-atomes.json` et un tableau markdown.

USAGE.
  python3 tools/sonde_atomes.py --articles 30 --fenetre 192
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
PANINI = (RACINE.parent / "Panini-Research").resolve()
if not (PANINI / "src").exists():
    PANINI = (RACINE.parent / "Panini" / "research").resolve()

ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"]


def fenetre(texte: str, n_octets: int) -> str:
    brut = texte.encode("utf-8")
    if len(brut) <= n_octets:
        return texte
    brut = brut[:n_octets]
    i = brut.rfind(b" ")
    return (brut[:i] if i > n_octets // 2 else brut).decode("utf-8", "ignore")


def charger_decomposeur():
    sys.path.insert(0, str(PANINI / "src"))
    from nipada.compute.multilevel_decomposer import MultiLevelDecomposer
    graphe = PANINI / "nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json"
    d = MultiLevelDecomposer(str(graphe))
    # DÉFAUT DE L'INSTRUMENT, CONTOURNÉ ET DÉCLARÉ : la boucle MWE de `V14Projector.project`
    # n'incrémente pas `i` quand elle trouve une expression multi-mots (`if not found: i += 1`),
    # donc elle boucle à l'infini sur un texte qui en contient une (DUDH article 26). On
    # désactive les 57 MWE : l'instrument perd les expressions, pas les mots simples.
    d.v14_projector.mwe_lexicon = {}
    return d


def signature_v14(decomp, texte: str) -> np.ndarray:
    """La signature d'un texte : la somme des atomes des mots de contenu, normalisée."""
    r = decomp.decompose(texte)
    v = {s: 0.0 for s in ATOMES}
    for i, tok in enumerate(r.tokens):
        l1 = r.l1_morphology[i] if i < len(r.l1_morphology) else {}
        if l1.get("is_function"):
            continue
        l3 = r.l3_v14[i] if i < len(r.l3_v14) else {}
        for s, w in (l3.get("v14") or {}).items():
            if s in v:
                v[s] += float(w)
    t = sum(v.values())
    return np.array([v[s] / t if t else 0.0 for s in ATOMES], dtype=np.float64)


class Natif:
    def __init__(self, drvm):
        sys.path.insert(0, str(RACINE))
        from tools.ecart_natif_nipada import Natif as N
        self.n = N(pathlib.Path(drvm))

    def z(self, texte: str) -> np.ndarray:
        return self.n.lectures(texte)["z_moyenne"]


def reduire(X: np.ndarray, k: int) -> tuple[np.ndarray, float]:
    """ACP non supervisée : n≪p, un ridge sur 384 colonnes interpole même une cible aléatoire."""
    Xs = standardiser(X)
    U, S, Vt = np.linalg.svd(Xs, full_matrices=False)
    # k = n-1 ferait interpoler : le R² LOO devient constant même sur une cible aléatoire.
    k = max(1, min(k, Xs.shape[0] // 2 - 1, Xs.shape[1]))
    part = float((S[:k] ** 2).sum() / (S ** 2).sum())
    return Xs @ Vt[:k].T, part


def standardiser(X: np.ndarray) -> np.ndarray:
    m, e = X.mean(0), X.std(0)
    e = np.where(e == 0, 1.0, e)
    return (X - m) / e


def ridge_loo_r2(X: np.ndarray, Y: np.ndarray, lam: float) -> np.ndarray:
    """R² LOO du ridge (forme noyau) : H = K (K + λI)^{-1}, résidu LOO = r / (1 - h_ii)."""
    n = X.shape[0]
    K = X @ X.T
    A = K + lam * np.eye(n)
    Ainv = np.linalg.inv(A)
    H = K @ Ainv
    Yhat = K @ (Ainv @ Y)
    resid = (Y - Yhat) / (1.0 - np.diag(H))[:, None]
    ss_res = (resid ** 2).sum(0)
    ss_tot = ((Y - Y.mean(0)) ** 2).sum(0)
    with np.errstate(invalid="ignore", divide="ignore"):
        return 1.0 - ss_res / np.where(ss_tot > 0, ss_tot, np.nan)


def sonde(X: np.ndarray, Y: np.ndarray, lam: float, permutations: int, graine: int, k: int):
    Xs, part = reduire(X, k)
    Xs = standardiser(Xs)
    Yc = Y - Y.mean(0)
    r2 = ridge_loo_r2(Xs, Yc, lam)
    valides = ~np.isnan(r2)
    observe = float(np.nanmean(r2))
    rng = np.random.default_rng(graine)
    nul = np.empty(permutations)
    for k in range(permutations):
        Yp = Yc[rng.permutation(len(Yc))]
        nul[k] = float(np.nanmean(ridge_loo_r2(Xs, Yp, lam)))
    p = (1 + int((nul >= observe).sum())) / (1 + permutations)
    return {"r2_moyen": round(observe, 4), "p": round(p, 4),
            "composantes": int(Xs.shape[1]), "variance_expliquee": round(part, 4),
            "nul_moyen": round(float(nul.mean()), 4), "nul_ecart": round(float(nul.std()), 4),
            "r2_par_atome": {a: (round(float(v), 4) if not np.isnan(v) else None)
                             for a, v in zip(ATOMES, r2)},
            "atomes_valides": int(valides.sum()), "permutations": permutations}


def autotest(permutations: int = 200) -> int:
    """Le banc n'est pas cassé : il retrouve un signal synthétique et pas une cible aléatoire."""
    rng = np.random.default_rng(0)
    X = rng.normal(size=(30, 384))
    # le signal doit vivre dans le sous-espace que la sonde regarde (les k premières ACP) :
    # un signal hors de ce sous-espace serait invisible, et l'autotest doit tester le banc,
    # pas la géométrie de la cible.
    _, _, Vt = np.linalg.svd(standardiser(X), full_matrices=False)
    C = rng.normal(size=(6, 14))
    Y_signal = (standardiser(X) @ Vt[:6].T) @ C + 0.1 * rng.normal(size=(30, 14))
    Y_bruit = rng.normal(size=(30, 14))
    s_pos = sonde(X, Y_signal, 10.0, permutations, 0, 6)
    s_neg = sonde(X, Y_bruit, 10.0, permutations, 1, 6)
    ok = s_pos["p"] <= 0.05 and s_neg["p"] > 0.05 and s_pos["r2_moyen"] > s_neg["r2_moyen"]
    print(f"autotest · signal : R² {s_pos['r2_moyen']:+.3f}, p {s_pos['p']:.3f} | "
          f"bruit : R² {s_neg['r2_moyen']:+.3f}, p {s_neg['p']:.3f} → {'✅' if ok else '❌'}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--autotest", action="store_true", help="contrôle positif et négatif du banc")
    ap.add_argument("--articles", type=int, default=30)
    ap.add_argument("--fenetre", type=int, default=192)
    ap.add_argument("--lam", type=float, default=10.0)
    ap.add_argument("--composantes", type=int, default=6)
    ap.add_argument("--permutations", type=int, default=1000)
    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
    ap.add_argument("--json", default=str(RACINE / "reports/sonde-atomes.json"))
    a = ap.parse_args()
    if a.autotest:
        sys.exit(autotest())

    textes = {"fra": {}, "eng": {}}
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if d.get("iso3") in textes and isinstance(d.get("art"), int) and 1 <= d["art"] <= a.articles:
            textes[d["iso3"]][d["art"]] = d["texte"]
    arts = sorted(set(textes["fra"]) & set(textes["eng"]))

    decomp = charger_decomposeur()
    natif = Natif(pathlib.Path(a.drvm))

    Y, ZEN, ZFR = [], [], []
    for art in arts:
        fr = fenetre(textes["fra"][art], a.fenetre)
        en = fenetre(textes["eng"][art], a.fenetre)
        Y.append(signature_v14(decomp, en))
        ZEN.append(natif.z(en))
        ZFR.append(natif.z(fr))
        print(f"[sonde] art {art} ({len(en.encode())} o EN, {len(fr.encode())} o FR)", file=sys.stderr, flush=True)

    Y, ZEN, ZFR = np.array(Y), np.array(ZEN), np.array(ZFR)
    res = {
        "schema": "drave.sonde-atomes", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "dispositif": {"source_modele": "fra", "cible": "v14 du texte eng (décomposeur à graphe)",
                        "lecture": "z = moyenne des états cachés", "fenetre_octets": a.fenetre,
                        "articles": arts, "lambda_ridge": a.lam, "permutations": a.permutations},
        "sonde_A_zEN_vers_v14EN": sonde(ZEN, Y, a.lam, a.permutations, 0, a.composantes),
        "sonde_B_zFR_vers_v14EN": sonde(ZFR, Y, a.lam, a.permutations, 1, a.composantes),
        "cible": {"moyenne": {s: round(float(v), 4) for s, v in zip(ATOMES, Y.mean(0))},
                   "articles_cibles_non_nulles": int((Y.sum(1) > 0).sum())},
    }
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\n| sonde | R² moyen | nul moyen | p | atomes valides |")
    print("|---|---:|---:|---:|---:|")
    for nom, s in (("A — z(EN) → v14(EN)", res["sonde_A_zEN_vers_v14EN"]),
                   ("B — z(FR) → v14(EN)", res["sonde_B_zFR_vers_v14EN"])):
        print(f"| {nom} | {s['r2_moyen']:.4f} | {s['nul_moyen']:.4f} | {s['p']:.3f} | "
              f"{s['composantes']}, {s['variance_expliquee']:.2f} | {s['atomes_valides']} |")
    for nom, s in (("A", res["sonde_A_zEN_vers_v14EN"]), ("B", res["sonde_B_zFR_vers_v14EN"])):
        top = sorted(((v, k) for k, v in s["r2_par_atome"].items() if v is not None), reverse=True)[:5]
        print(f"\n{nom} — meilleurs atomes : " + ", ".join(f"{k} {v:+.3f}" for v, k in top))
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
