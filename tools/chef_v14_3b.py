#!/usr/bin/env python3
"""chef_v14_3b.py — le chef `v14` à 7 dhātu : tient-il sur des articles TENUS À L'ÉCART, et
traverse-t-il la langue ?

POURQUOI. La sonde N6.2 a montré que les 7 dhātu sont décodables dans `z` d'un 3B (R² +0,239,
p 0,001, couche 30, à travers la traduction). Mais une sonde laissée-un-dehors n'est pas un **chef** :
la question de N6.3 est de savoir si un modèle linéaire **entraîné** sur des articles rend la cible
sur des articles qu'il n'a jamais vus, et s'il **transfère** d'une langue à l'autre (le port `v14`
doit lire le français et rendre les atomes de la même matière).

LE DISPOSITIF. Les états `z` sauvés par `sonde_atomes_qwen.py` (30 articles de la DUDH, 2 langues,
couche 30, moyenne des positions) et les cibles V14 du texte anglais. Quatre évaluations :
  1. **EN → EN** (laisser-un-dehors) : la référence de la sonde ;
  2. **EN → FR** (entraîner sur les 30 états anglais, tester sur les 30 états français) : le transfert ;
  3. **FR → EN** (l'inverse) ;
  4. **le nul** : cibles mélangées, même protocole, 200 tirages.
Deux cibles : les **7 dhātu** (agrégés par la table) et les **14 atomes** ; deux lectures : ACP 6 et
ACP 16 (la sensibilité au sous-espace).

CE QUE ÇA NE DIT PAS. 30 articles ; une sonde linéaire ; la cible est un sac lexical ; Qwen 3B n'est
pas le natif.

USAGE.
  python3 tools/chef_v14_3b.py --etats work/sonde-3b --couche 30 --json reports/chef-v14-3b.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import DHATUS, MAPPING  # noqa: E402
from tools.sonde_atomes import ATOMES, reduire, ridge_loo_r2, standardiser  # noqa: E402


def agreger(Y: np.ndarray) -> np.ndarray:
    groupes = [[ATOMES.index(a) for a in ATOMES if MAPPING[a] == d] for d in DHATUS]
    return np.stack([Y[:, idx].sum(1) for idx in groupes], axis=1)


def r2_sur(pred: np.ndarray, cible: np.ndarray) -> float:
    pred, cible = np.asarray(pred, float), np.asarray(cible, float)
    num = ((cible - pred) ** 2).sum(0)
    den = ((cible - cible.mean(0)) ** 2).sum(0)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = 1.0 - num / np.where(den > 0, den, np.nan)
    return float(np.nanmean(r))


def ridge_fit_apply(Xtr, Ytr, Xte, lam=10.0, k=6):
    """ACP et standardisation apprises sur l'ENTRAÎNEMENT, appliquées au test.

    Le test ne doit pas être standardisé avec ses propres statistiques : en transfert EN→FR, les
    états des deux langues n'ont ni la même moyenne ni le même écart-type, et une standardisation
    par le test mesurerait le décalage de distribution, pas la sémantique (première version, R² −17).
    """
    mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-6
    Xtr_s = (Xtr - mu) / sd
    Xte_s = (Xte - mu) / sd
    _, _, Vt = np.linalg.svd(Xtr_s, full_matrices=False)
    kk = max(1, min(k, Xtr_s.shape[0] // 2 - 1, Xtr_s.shape[1]))
    Ztr, Zte = Xtr_s @ Vt[:kk].T, Xte_s @ Vt[:kk].T
    # re-standardisation du sous-espace (apprise sur l'entraînement)
    mu2, sd2 = Ztr.mean(0), Ztr.std(0) + 1e-6
    Ztr, Zte = (Ztr - mu2) / sd2, (Zte - mu2) / sd2
    Yc = Ytr - Ytr.mean(0)
    W = np.linalg.solve(Ztr.T @ Ztr + lam * np.eye(Ztr.shape[1]), Ztr.T @ Yc)
    return Zte @ W + Ytr.mean(0)


def loo_r2(X, Y, lam=10.0, k=6):
    Xs, _ = reduire(X, k)
    Xs = standardiser(Xs)
    Yc = Y - Y.mean(0)
    r2 = ridge_loo_r2(Xs, Yc, lam)
    return float(np.nanmean(r2))


def melange_r2(Z, Y, lam, k, tirages, graine):
    rng = np.random.default_rng(graine)
    nul = []
    for _ in range(tirages):
        Yp = Y[rng.permutation(len(Y))]
        nul.append(loo_r2(Z, Yp - Yp.mean(0), lam, k))
    nul = np.array(nul)
    return float(nul.mean()), float(nul.std())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--etats", default=str(RACINE / "work/sonde-3b"))
    ap.add_argument("--couche", type=int, default=30)
    ap.add_argument("--lam", type=float, default=10.0)
    ap.add_argument("--composantes", type=int, nargs="+", default=[6, 16])
    ap.add_argument("--tirages", type=int, default=200)
    ap.add_argument("--graine", type=int, default=20261204)
    ap.add_argument("--json", default=str(RACINE / "reports/chef-v14-3b.json"))
    a = ap.parse_args()

    d = pathlib.Path(a.etats)
    ZEN = np.load(d / f"z_eng_moyenne_couche{a.couche:02d}.npy")
    ZFR = np.load(d / f"z_fra_moyenne_couche{a.couche:02d}.npy")
    Y14 = np.load(d / "Y14_atomes.npy")
    Y7 = agreger(Y14)
    cibles = {"14_atomes": Y14, "7_dhatu": Y7}

    res = {"schema": "drave.chef-v14-3b", "version": 1, "date": "2026-12-04",
           "couche": a.couche, "etats": a.etats, "lambda": a.lam,
           "tirages_nul": a.tirages, "resultats": {}}
    for nom, Y in cibles.items():
        for k in a.composantes:
            cle = f"{nom}|acp{k}"
            # 1. laisser-un-dehors, langue identique
            loo_en = loo_r2(ZEN, Y, a.lam, k)
            loo_fr = loo_r2(ZFR, Y, a.lam, k)
            nul_en = melange_r2(ZEN, Y, a.lam, k, a.tirages, a.graine)
            nul_fr = melange_r2(ZFR, Y, a.lam, k, a.tirages, a.graine + 1)
            # 2. le transfert : entraîner sur une langue, tester sur l'autre
            en_fr = r2_sur(ridge_fit_apply(ZEN, Y, ZFR, a.lam, k), Y)
            fr_en = r2_sur(ridge_fit_apply(ZFR, Y, ZEN, a.lam, k), Y)
            # 3. le nul du transfert : cibles de la langue d'entraînement mélangées
            rng = np.random.default_rng(a.graine + 2)
            nul_tr = []
            for _ in range(a.tirages):
                Yp = Y[rng.permutation(len(Y))]
                nul_tr.append(r2_sur(ridge_fit_apply(ZEN, Yp, ZFR, a.lam, k), Y))
            nul_tr = np.array(nul_tr)
            # contrôle de l'appariement : le chef (entraîné sur EN) rend-il la cible de l'ARTICLE,
            # ou seulement un thème moyen ? On teste les états FR contre une cible MÉLANGÉE.
            rng2 = np.random.default_rng(a.graine + 3)
            nul_app = []
            for _ in range(a.tirages):
                Yp = Y[rng2.permutation(len(Y))]
                nul_app.append(r2_sur(ridge_fit_apply(ZEN, Y, ZFR, a.lam, k), Yp))
            nul_app = np.array(nul_app)
            res["resultats"][cle] = {
                "loo_en": round(loo_en, 4), "nul_en": [round(nul_en[0], 4), round(nul_en[1], 4)],
                "loo_fr": round(loo_fr, 4), "nul_fr": [round(nul_fr[0], 4), round(nul_fr[1], 4)],
                "en_vers_fr": round(en_fr, 4), "fr_vers_en": round(fr_en, 4),
                "nul_transfert": [round(float(nul_tr.mean()), 4), round(float(nul_tr.std()), 4)],
                "p_transfert": round((1 + int((nul_tr >= en_fr).sum())) / (1 + len(nul_tr)), 4),
                "appariement_melange": {"moyen": round(float(nul_app.mean()), 4),
                                        "ecart": round(float(nul_app.std()), 4),
                                        "p": round((1 + int((nul_app >= en_fr).sum())) / (1 + len(nul_app)), 4)}}
            r = res["resultats"][cle]
            print(f"{cle:>18} · LOO EN {r['loo_en']:+.3f} (nul {r['nul_en'][0]:+.3f}) · "
                  f"LOO FR {r['loo_fr']:+.3f} · EN→FR {r['en_vers_fr']:+.3f} "
                  f"(nul {r['nul_transfert'][0]:+.3f}, p {r['p_transfert']:.3f}) · "
                  f"FR→EN {r['fr_vers_en']:+.3f} · appariement mélangé "
                  f"{r['appariement_melange']['moyen']:+.3f} "
                  f"(p {r['appariement_melange']['p']:.3f})")

    p = pathlib.Path(a.json)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nJSON : {a.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
