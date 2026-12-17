#!/usr/bin/env python3
"""test_n2_plongement_probe.py — fonctions pures de la probe N2 (CPU, sans données)."""
import math
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

import numpy as np  # noqa: E402

from tools.n2_plongement_probe import (MLP1, RidgeGrille, ajuster_ridge, arrondir,  # noqa: E402
                                       choisir_lambda_et_poids, controle_permute,
                                       evaluer_scores, evaluer_scores_tache, metriques,
                                       predire, scores_cosinus, scores_euclidiens)


def _donnees_lineaires(n=80, d=8, k=4, bruit=0.0, graine=0):
    rng = np.random.default_rng(graine)
    X = rng.normal(size=(n, d)).astype(np.float32)
    W = rng.normal(size=(d, k)).astype(np.float32)
    Y = (X @ W + bruit * rng.normal(size=(n, k))).astype(np.float32)
    return X, Y, W


def test_ridge_ferme():
    X, Y, W = _donnees_lineaires(n=100, d=8, k=4, graine=1)
    Wr, b = ajuster_ridge(X, Y, lam=1e-4)
    P = predire(X, Wr, b)
    assert np.allclose(P, Y, atol=0.5), np.max(np.abs(P - Y))
    # décalage d'intercept
    Y2 = Y + np.array([1.5, -2.0, 0.3, 4.0], dtype=np.float32)
    W2, b2 = ajuster_ridge(X, Y2, lam=1e-4)
    assert np.allclose(predire(X, W2, b2), Y2, atol=0.5)
    # λ énorme : la pente s'effondre vers la moyenne de Y
    Wh, bh = ajuster_ridge(X, Y, lam=1e9)
    assert np.allclose(predire(X, Wh, bh), Y.mean(axis=0)[None, :], atol=1e-3)
    # grille : même poids que ajuster_ridge pour un λ donné
    g = RidgeGrille(X, Y)
    Wg, bg = g.poids(1.0)
    Wd, bd = ajuster_ridge(X, Y, 1.0)
    assert np.allclose(Wg, Wd) and np.allclose(bg, bd)
    # poids avec cible permutée : s'écarte de la cible d'origine
    perm = np.random.default_rng(0).permutation(len(Y))
    Wp, bp = g.poids(1.0, Y_perm=Y[perm])
    assert not np.allclose(predire(X, Wp, bp), predire(X, Wg, bg))
    print("OK ridge fermé : exactitude, intercept, λ fort, grille, cible permutée")


def test_scores_et_metriques():
    D = np.eye(4, dtype=np.float32)
    Q = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
                 dtype=np.float32)
    s = scores_cosinus(Q, D)
    assert np.allclose(s, np.eye(4, dtype=np.float32))
    ev = evaluer_scores(s, [[i] for i in range(4)], tirages=20, graine=0)
    assert math.isclose(ev["top1"], 1.0) and math.isclose(ev["top5"], 1.0)
    assert math.isclose(ev["mrr"], 1.0)
    assert ev["hasard"]["top1"] == 0.25
    assert ev["permute"]["tirages"] == 20
    assert ev["permute"]["top1"] < 0.6
    # classement inverse : top1=0, top5=1 (m=4 <= 5), MRR=1/4
    inv = -s
    ev2 = metriques(inv, [[i] for i in range(4)], k=5)
    assert ev2["top1"] == 0.0 and ev2["top5"] == 1.0
    assert math.isclose(ev2["mrr"], 0.25)
    # score euclidien négatif : classe correctement des points proches
    Qe = np.array([[0.0, 0.0], [2.0, 0.0]], dtype=np.float32)
    De = np.array([[2.1, 0.0], [0.1, 0.0]], dtype=np.float32)
    eu = scores_euclidiens(Qe, De)
    assert int(np.argmax(eu[0])) == 1 and int(np.argmax(eu[1])) == 0
    assert np.allclose(evaluer_scores_tache(
        Q, D, [[i] for i in range(4)])["top1"], 1.0)
    assert arrondir({"a": 0.123456, "b": [1.00004]}) == {"a": 0.1235, "b": [1.0]}
    print("OK scores/métriques : cosinus/euclidien, top-1/top-5/MRR, hasard, permuté")


def test_controle_permute_deterministe():
    scores = np.eye(12, dtype=np.float32)
    pert = [[i] for i in range(12)]
    p1 = controle_permute(scores, pert, tirages=100, graine=5)
    p2 = controle_permute(scores, pert, tirages=100, graine=5)
    assert p1 == p2
    assert abs(p1["top1"] - 1 / 12) < 0.04 and p1["mrr"] < 0.45
    print("OK contrôle permuté déterministe sur petite matrice")


def test_mlp_apprend_et_retrouve():
    rng = np.random.default_rng(7)
    n, d, k = 72, 6, 6
    X = rng.normal(size=(n, d)).astype(np.float32)
    W = rng.normal(size=(d, k)).astype(np.float32)
    Y = (X @ W).astype(np.float32)
    Xtr, Ytr, Xv, Yv = X[:48], Y[:48], X[48:60], Y[48:60]
    Xte, Yte = X[60:], Y[60:]
    m = MLP1(d, H=16, graine=0)
    m.entrainer(Xtr, Ytr, Xv, Yv, epochs=120, batch=16, lr=0.02, wd=1e-4,
                patience=30, backend="numpy")
    assert m._backend == "numpy" and m._epoch_best >= 0
    P = m.predire(Xte)
    assert P.shape == Yte.shape
    score = float(np.mean(np.sum(P * Yte, axis=1)
                          / (np.linalg.norm(P, axis=1) * np.linalg.norm(Yte, axis=1))))
    assert score > 0.75, score
    # même API via torch si disponible
    try:
        import torch  # noqa: F401
        mt = MLP1(d, H=16, graine=0)
        mt.entrainer(Xtr, Ytr, Xv, Yv, epochs=40, batch=16, lr=0.02, wd=1e-4,
                     patience=15, backend="auto")
        Pt = mt.predire(Xte)
        assert Pt.shape == Yte.shape
        st = float(np.mean(np.sum(Pt * Yte, axis=1)
                           / (np.linalg.norm(Pt, axis=1) * np.linalg.norm(Yte, axis=1))))
        assert st > 0.75, st
        print(f"OK MLP 1 couche : numpy cos={score:.3f}, torch cos={st:.3f}")
    except ImportError:
        print(f"OK MLP 1 couche (numpy, torch absent) : cos={score:.3f}")


def test_probe_retrieval_et_permutation():
    # 10 classes, 2 exemples/apprentissage, requêtes = points bruités de la même classe
    rng = np.random.default_rng(3)
    d, nc = 12, 8
    centres = rng.normal(size=(nc, d)).astype(np.float32)
    Xtr = np.repeat(centres, 3, axis=0) + 0.05 * rng.normal(size=(nc * 3, d)).astype(np.float32)
    Ytr = np.repeat(np.eye(nc, dtype=np.float32), 3, axis=0)  # cibles one-hot
    Xq = centres + 0.05 * rng.normal(size=(nc, d)).astype(np.float32)
    Ydoc = np.eye(nc, dtype=np.float32)
    lam, W, b, evv, grille = choisir_lambda_et_poids(
        Xtr, Ytr, Xq, Ydoc, [[i] for i in range(nc)],
        lambdas=(1e-3, 1e-2, 1e-1, 1.0, 10.0))
    assert lam in (1e-3, 1e-2, 1e-1, 1.0, 10.0)
    ev = evaluer_scores_tache(predire(Xq, W, b), Ydoc, [[i] for i in range(nc)])
    assert ev["top1"] >= 0.875 and ev["mrr"] >= 0.9, (ev, evv)
    # cibles d'entraînement permutées : le retrieval s'effondre
    perm = rng.permutation(len(Ytr))
    Wp, bp = grille.poids(lam, Y_perm=Ytr[perm])
    evp = evaluer_scores_tache(predire(Xq, Wp, bp), Ydoc, [[i] for i in range(nc)])
    assert evp["top1"] <= 0.375 and evp["mrr"] < 0.65, evp
    print(f"OK probe retrieval : top1={ev['top1']:.2f} MRR={ev['mrr']:.2f} ; "
          f"cibles permutées top1={evp['top1']:.2f} MRR={evp['mrr']:.2f}")


def main():
    test_ridge_ferme()
    test_scores_et_metriques()
    test_controle_permute_deterministe()
    test_mlp_apprend_et_retrouve()
    test_probe_retrieval_et_permutation()
    print("N2 plongement probe : 5/5 tests (CPU)")


if __name__ == "__main__":
    main()
