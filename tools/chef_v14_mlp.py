#!/usr/bin/env python3
"""chef_v14_mlp.py — N6.3b3 : un chef NON LINÉAIRE sur la lecture `mots`.

POURQUOI. N6.3b2 a montré que la lecture `mots` (l'état aux fins de mots) est la meilleure des
quatre, et la validation 5 folds a tempéré son avantage sur `z`. N6.3b3 pose la question qui
reste : un chef **non linéaire** sur cette lecture bat-il le ridge linéaire (0,0183 sur 5 folds)
et le lexique (0,0262) ? Torch n'est pas installé : le MLP est en **numpy** (Adam, ReLU,
poids décroissants), sans dépendance lourde.

LE DISPOSITIF. Les 2 000 paires dont les états sont sauvés (`etats-2k.npz`, lecture `Z_mots`,
cible `Y`) ; les **mêmes 5 folds** que N6.3b2 (graine 0) ; quatre lectures comparées sur les
mêmes plis : le **lexique** (les mots), le **ridge** (linéaire sur `Z_mots`), le **MLP**
(384→64→14), et le **MLP sur cibles mélangées** (le nul).

MESURES. MRR et corrélation centrée par fold ; la moyenne ± écart-type ; l'écart apparié
MLP − ridge par fold ; le nul (MLP sur des cibles mélangées).

SORTIE. `reports/chef-v14-mlp.json` et un tableau.

USAGE.
  python3 tools/chef_v14_mlp.py --folds 5 --epochs 300
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import chef_ridge, corr_centree, mrr
from tools.v14_francais import construire_lexique, mots_fr, predire


def init_mlp(graine, d_in, h, d_out):
    rng = np.random.default_rng(graine)
    return {"W1": rng.normal(0, np.sqrt(2.0 / d_in), (d_in, h)), "b1": np.zeros(h),
            "W2": rng.normal(0, np.sqrt(2.0 / h), (h, d_out)), "b2": np.zeros(d_out)}


def forward(p, X):
    z1 = X @ p["W1"] + p["b1"]
    h = np.maximum(z1, 0.0)
    return h @ p["W2"] + p["b2"], h


def entrainer(X, Y, graine, h=64, epoques=300, lr=1e-3, wd=1e-4, lot=256):
    p = init_mlp(graine, X.shape[1], h, Y.shape[1])
    m = {k: np.zeros_like(v) for k, v in p.items()}
    v = {k: np.zeros_like(v) for k, v in p.items()}
    t = 0
    rng = np.random.default_rng(graine + 1)
    n = len(X)
    for ep in range(epoques):
        idx = rng.permutation(n)
        for d in range(0, n, lot):
            b = idx[d:d + lot]
            Xb, Yb = X[b], Y[b]
            pred, h = forward(p, Xb)
            dout = 2.0 * (pred - Yb) / len(b)
            gW2 = h.T @ dout; gb2 = dout.sum(0)
            dh = (dout @ p["W2"].T) * (h > 0)
            gW1 = Xb.T @ dh; gb1 = dh.sum(0)
            for k, g in (("W1", gW1), ("b1", gb1), ("W2", gW2), ("b2", gb2)):
                if k.startswith("W"):
                    g = g + wd * p[k]
                t += 1
                m[k] = 0.9 * m[k] + 0.1 * g
                v[k] = 0.999 * v[k] + 0.001 * g * g
                mh = m[k] / (1 - 0.9 ** t)
                vh = v[k] / (1 - 0.999 ** t)
                p[k] = p[k] - lr * mh / (np.sqrt(vh) + 1e-8)
    return p


def predire_mlp(P, X):
    out, _ = forward(P, X)
    out = np.clip(out, 0, None)
    s = out.sum(1, keepdims=True); s[s == 0] = 1
    return out / s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--etats", default=str(RACINE / "work/nuit-27-11/etats-2k.npz"))
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--epochs", type=int, default=300)
    ap.add_argument("--cache", type=int, default=64)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/chef-v14-mlp.json"))
    a = ap.parse_args()

    d = np.load(a.etats)
    Y = d["Y"]; Z = d["Z_mots"]
    raw = json.load(open(a.source, encoding="utf-8"))
    random.Random(a.graine).shuffle(raw)
    docs = [mots_fr(p["fr"]) for p in raw[: len(Y)] if p.get("fr") and p.get("en")]
    if len(docs) != len(Y):
        sys.exit(f"désalignement : {len(docs)} docs vs {len(Y)} cibles")

    idx = list(range(len(Y)))
    random.Random(a.graine).shuffle(idx)
    taille = len(idx) // a.folds
    splits = [(idx[:f * taille] + idx[(f + 1) * taille:], idx[f * taille:(f + 1) * taille])
              for f in range(a.folds)]
    res = {"lexique": {"mrr": [], "corr": []}, "ridge": {"mrr": [], "corr": []},
           "mlp": {"mrr": [], "corr": []}, "mlp_nul": {"mrr": []}}
    for f, (train, test) in enumerate(splits):
        m, e = Z[train].mean(0), Z[train].std(0); e = np.where(e == 0, 1.0, e)
        Xtr, Xte = (Z[train] - m) / e, (Z[test] - m) / e
        Ytr, Yte = Y[train], Y[test]
        # lexique
        vocab = sorted({w for i in train for w in docs[i]})
        vi = {w: j for j, w in enumerate(vocab)}
        Ybar, L = construire_lexique(docs, Y, vi, train)
        Pl = np.array([predire(docs[i], Ybar, L, vi) for i in test])
        res["lexique"]["mrr"].append(round(mrr(Pl, Yte), 4))
        res["lexique"]["corr"].append(round(corr_centree(Pl, Yte), 4))
        # ridge linéaire
        Pr, _ = chef_ridge(Z[train], Ytr, Z[test], 20, 10.0)
        res["ridge"]["mrr"].append(round(mrr(Pr, Yte), 4))
        res["ridge"]["corr"].append(round(corr_centree(Pr, Yte), 4))
        # MLP
        Pm = predire_mlp(entrainer(Xtr, Ytr, a.graine + f, h=a.cache, epoques=a.epochs), Xte)
        res["mlp"]["mrr"].append(round(mrr(Pm, Yte), 4))
        res["mlp"]["corr"].append(round(corr_centree(Pm, Yte), 4))
        # nul : MLP sur des cibles mélangées (une par fold)
        perm = np.random.default_rng(a.graine + 100 + f).permutation(len(train))
        Pn = predire_mlp(entrainer(Xtr, Ytr[perm], a.graine + 50 + f, h=a.cache, epoques=a.epochs), Xte)
        res["mlp_nul"]["mrr"].append(round(mrr(Pn, Yte), 4))
        print(f"[mlp] fold {f} : lexique {res['lexique']['mrr'][-1]:.4f} · ridge {res['ridge']['mrr'][-1]:.4f} · "
              f"mlp {res['mlp']['mrr'][-1]:.4f} · nul {res['mlp_nul']['mrr'][-1]:.4f}", file=sys.stderr, flush=True)

    agregat = {}
    for nom, v in res.items():
        agregat[nom] = {"mrr_moyen": round(float(np.mean(v["mrr"])), 4),
                         "mrr_ecart": round(float(np.std(v["mrr"])), 4),
                         "mrr_par_fold": v["mrr"]}
        if "corr" in v:
            agregat[nom]["corr_moyenne"] = round(float(np.mean(v["corr"])), 4)
    diff = [res["mlp"]["mrr"][i] - res["ridge"]["mrr"][i] for i in range(len(splits))]
    sortie = {"schema": "drave.chef-v14-mlp", "version": 1,
              "date": __import__("datetime").date.today().isoformat(),
              "dispositif": {"paires": len(Y), "folds": a.folds, "features": "Z_mots (384)",
                              "mlp": f"384→{a.cache}→14, ReLU, Adam, {a.epochs} époques, wd 1e-4",
                              "cible": "signature V14 anglaise", "graine": a.graine},
              "agregat": agregat,
              "comparaison": {"mlp_moins_ridge_moyen": round(float(np.mean(diff)), 4),
                               "ecart": round(float(np.std(diff)), 4), "par_fold": diff,
                               "mlp_bat_ridge": bool(np.mean(diff) > 0),
                               "mlp_bat_lexique": bool(agregat["mlp"]["mrr_moyen"] > agregat["lexique"]["mrr_moyen"]),
                               "nul_au_hasard": bool(abs(agregat["mlp_nul"]["mrr_moyen"] - 0.0164) < 0.003)}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| lecture | MRR moyen | écart | corr. moyenne |")
    print("|---|---:|---:|---:|")
    for nom in ("lexique", "ridge", "mlp", "mlp_nul"):
        ag = agregat[nom]
        print(f"| {nom} | {ag['mrr_moyen']:.4f} | {ag['mrr_ecart']:.4f} | {ag.get('corr_moyenne', float('nan')):+.4f} |")
    print(f"\nMLP − ridge : {sortie['comparaison']['mlp_moins_ridge_moyen']:+.4f} ± {sortie['comparaison']['ecart']:.4f} (5 folds)")
    print(f"MLP bat le ridge : {sortie['comparaison']['mlp_bat_ridge']} · bat le lexique : {sortie['comparaison']['mlp_bat_lexique']}")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
