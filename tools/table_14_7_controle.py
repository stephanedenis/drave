#!/usr/bin/env python3
"""table_14_7_controle.py — la table 14 → 7 est-elle SPÉCIALE, ou n'importe quel regroupement
en 7 fait-il aussi bien ?

POURQUOI. La sonde des atomes sur Qwen2.5-3B (reports/rapport-sonde-atomes-3b.md) décode la cible
« 7 dhātu » mieux que la cible « 14 atomes » à la couche 30 (R² +0,216 / +0,239, p 0,001). Mais la
cible 7 est une PROJECTION LINÉAIRE de la cible 14 : un regroupement en 7 dimensions peut être plus
lisible simplement parce qu'il débruite, sans que la table a priori (MAPPING de tools/dhatu_v14.py)
soit la bonne. Ce script sépare les deux : il compare la table observée à 500 regroupements
aléatoires de MÊME TAILLE (COMM 2, ITER 1, TRANS 1, DECIDE 3, LOCATE 2, GROUP 4, SEQ 1).

CE QUE LE RÉSULTAT VEUT DIRE.
  · p_table petit  → la table apporte quelque chose que le hasard des regroupements n'apporte pas ;
  · p_table grand  → n'importe quel regroupement fait aussi bien : la lisibilité est celle de la
    projection, pas de la table — et la table n'est pas validée par cette sonde.

USAGE.
  python3 tools/table_14_7_controle.py --etats work/sonde-3b --couche 30 --tirages 500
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


def groupes_de_la_table() -> list[list[int]]:
    return [[ATOMES.index(a) for a in ATOMES if MAPPING[a] == d] for d in DHATUS]


def agreger(Y: np.ndarray, groupes: list[list[int]]) -> np.ndarray:
    return np.stack([Y[:, idx].sum(1) for idx in groupes], axis=1)


def r2_point(X: np.ndarray, Y: np.ndarray, lam: float, k: int) -> float:
    Xs, _ = reduire(X, k)
    Xs = standardiser(Xs)
    r = ridge_loo_r2(Xs, Y - Y.mean(0), lam)
    return float(np.nanmean(r))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--etats", default=str(RACINE / "work/sonde-3b"))
    ap.add_argument("--couches", type=int, nargs="+", default=[30])
    ap.add_argument("--tirages", type=int, default=500)
    ap.add_argument("--lam", type=float, default=10.0)
    ap.add_argument("--composantes", type=int, default=6)
    ap.add_argument("--graine", type=int, default=20261203)
    ap.add_argument("--json", default=str(RACINE / "reports/sonde-atomes-3b-table.json"))
    a = ap.parse_args()

    dossier = pathlib.Path(a.etats)
    Y14 = np.load(dossier / "Y14_atomes.npy")
    groupes = groupes_de_la_table()
    tailles = [len(g) for g in groupes]
    rng = np.random.default_rng(a.graine)

    res = {"schema": "drave.sonde-atomes-3b-table", "version": 2, "date": "2026-12-03",
           "couches": a.couches, "tirages": a.tirages, "groupes_table": groupes,
           "tailles": tailles, "sonde": {}}

    for couche in a.couches:
        for lecture in ("moyenne", "dernier_token"):
            for source in ("eng", "fra"):
                f = dossier / f"z_{source}_{lecture}_couche{couche:02d}.npy"
                if not f.exists():
                    continue
                Z = np.load(f)
                obs = r2_point(Z, agreger(Y14, groupes), a.lam, a.composantes)
                nul = []
                for _ in range(a.tirages):
                    perm = rng.permutation(len(ATOMES))
                    groupes_p = []
                    debut = 0
                    for t in tailles:
                        groupes_p.append(list(perm[debut:debut + t]))
                        debut += t
                    nul.append(r2_point(Z, agreger(Y14, groupes_p), a.lam, a.composantes))
                nul = np.array(nul)
                p = (1 + int((nul >= obs).sum())) / (1 + len(nul))
                cle = f"L{couche:02d}_{source}_{lecture}"
                res["sonde"][cle] = {"couche": couche, "source": source, "lecture": lecture,
                                     "r2_table": round(obs, 4),
                                     "nul_moyen": round(float(nul.mean()), 4),
                                     "nul_ecart": round(float(nul.std()), 4),
                                     "nul_max": round(float(nul.max()), 4),
                                     "p_table": round(p, 4)}
                print(f"{cle:>22} · table R² {obs:+.4f} · regroupements aléatoires "
                      f"{nul.mean():+.4f} ± {nul.std():.4f} (max {nul.max():+.4f}) · p_table {p:.4f}")

    p = pathlib.Path(a.json)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nJSON : {a.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
