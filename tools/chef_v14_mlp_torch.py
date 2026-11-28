#!/usr/bin/env python3
"""chef_v14_mlp_torch.py — N6.3b3bis : le MLP en torch, avec arrêt précoce et dropout.

POURQUOI. N6.3b3 a conclu que le MLP numpy (384→64→14) ne bat pas le ridge et que sa corrélation
est nulle ; la fiche nomme la limite : « le MLP est en numpy (torch absent) ; une implémentation
torch pourrait faire mieux ». Torch est installé (2.15 CPU, venv `work/venv-torch`). Ce banc refait
le MLP **en torch**, sur les mêmes features (`Z_mots`), les mêmes 5 folds, avec **arrêt précoce**
(10 % du train en validation) et **dropout** — et compare au numpy, au ridge et au lexique.

SORTIE. `reports/chef-v14-mlp-torch.json` et un tableau.

USAGE.
  work/venv-torch/bin/python tools/chef_v14_mlp_torch.py --folds 5
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import chef_ridge, corr_centree, mrr
from tools.v14_francais import construire_lexique, mots_fr, predire as predire_lexique


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--etats", default=str(RACINE / "work/nuit-27-11/etats-2k.npz"))
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--epoques", type=int, default=300)
    ap.add_argument("--patience", type=int, default=20)
    ap.add_argument("--h", type=int, default=64)
    ap.add_argument("--dropout", type=float, default=0.2)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--wd", type=float, default=1e-4)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/chef-v14-mlp-torch.json"))
    a = ap.parse_args()
    import torch
    import torch.nn as nn

    d = np.load(a.etats)
    Y = d["Y"]; Z = d["Z_mots"]
    raw = json.load(open(a.source, encoding="utf-8"))
    random.Random(a.graine).shuffle(raw)
    docs = [mots_fr(p["fr"]) for p in raw[: len(Y)] if p.get("fr") and p.get("en")]
    idx = list(range(len(Y)))
    random.Random(a.graine).shuffle(idx)
    taille = len(idx) // a.folds
    splits = [(idx[:f * taille] + idx[(f + 1) * taille:], idx[f * taille:(f + 1) * taille])
              for f in range(a.folds)]
    res = {"lexique": {"mrr": [], "corr": []}, "ridge": {"mrr": [], "corr": []},
           "mlp_torch": {"mrr": [], "corr": []}, "mlp_torch_nul": {"mrr": []}}
    for f, (train, test) in enumerate(splits):
        m, e = Z[train].mean(0), Z[train].std(0); e = np.where(e == 0, 1.0, e)
        Xtr, Xte = (Z[train] - m) / e, (Z[test] - m) / e
        Ytr, Yte = Y[train], Y[test]
        vocab = sorted({w for i in train for w in docs[i]})
        vi = {w: j for j, w in enumerate(vocab)}
        Ybar, L = construire_lexique(docs, Y, vi, train)
        Pl = np.array([predire_lexique(docs[i], Ybar, L, vi) for i in test])
        res["lexique"]["mrr"].append(round(mrr(Pl, Yte), 4)); res["lexique"]["corr"].append(round(corr_centree(Pl, Yte), 4))
        Pr, _ = chef_ridge(Z[train], Ytr, Z[test], 20, 10.0)
        res["ridge"]["mrr"].append(round(mrr(Pr, Yte), 4)); res["ridge"]["corr"].append(round(corr_centree(Pr, Yte), 4))

        class MLP(nn.Module):
            def __init__(self):
                super().__init__()
                self.net = nn.Sequential(nn.Linear(384, a.h), nn.ReLU(), nn.Dropout(a.dropout), nn.Linear(a.h, 14))
            def forward(self, x):
                return self.net(x)

        def entrainer(cible):
            torch.manual_seed(a.graine + f)
            modele = MLP()
            opt = torch.optim.Adam(modele.parameters(), lr=a.lr, weight_decay=a.wd)
            nval = max(1, int(0.1 * len(Xtr)))
            Xv = torch.tensor(Xtr[-nval:], dtype=torch.float32); Yv = torch.tensor(cible[-nval:], dtype=torch.float32)
            Xa = torch.tensor(Xtr[:-nval], dtype=torch.float32); Ya = torch.tensor(cible[:-nval], dtype=torch.float32)
            meilleur, patience = 1e9, 0
            for ep in range(a.epoques):
                modele.train(); opt.zero_grad()
                out = modele(Xa); o = torch.clamp(out, min=0); s = o.sum(1, keepdim=True); s[s == 0] = 1
                ((o / s - Ya) ** 2).mean().backward(); opt.step()
                modele.eval()
                with torch.no_grad():
                    ov = modele(Xv); ov = torch.clamp(ov, min=0); sv = ov.sum(1, keepdim=True); sv[sv == 0] = 1
                    perte = float(((ov / sv - Yv) ** 2).mean())
                if perte < meilleur - 1e-6:
                    meilleur, patience = perte, 0
                else:
                    patience += 1
                    if patience >= a.patience:
                        break
            modele.eval()
            with torch.no_grad():
                out = modele(torch.tensor(Xte, dtype=torch.float32))
                o = torch.clamp(out, min=0); s = o.sum(1, keepdim=True); s[s == 0] = 1
                return (o / s).numpy()

        Pm = entrainer(Ytr)
        res["mlp_torch"]["mrr"].append(round(mrr(Pm, Yte), 4)); res["mlp_torch"]["corr"].append(round(corr_centree(Pm, Yte), 4))
        perm = np.random.default_rng(a.graine + 100 + f).permutation(len(train))
        Pn = entrainer(Y[perm])
        res["mlp_torch_nul"]["mrr"].append(round(mrr(Pn, Yte), 4))
        print(f"[torch] fold {f} : lexique {res['lexique']['mrr'][-1]:.4f} · ridge {res['ridge']['mrr'][-1]:.4f} · "
              f"torch {res['mlp_torch']['mrr'][-1]:.4f} (corr {res['mlp_torch']['corr'][-1]:+.3f}) · nul {res['mlp_torch_nul']['mrr'][-1]:.4f}",
              file=sys.stderr, flush=True)
    agregat = {}
    for nom, v in res.items():
        agregat[nom] = {"mrr_moyen": round(float(np.mean(v["mrr"])), 4), "mrr_ecart": round(float(np.std(v["mrr"])), 4),
                         "mrr_par_fold": v["mrr"]}
        if "corr" in v:
            agregat[nom]["corr_moyenne"] = round(float(np.mean(v["corr"])), 4)
    sortie = {"schema": "drave.chef-v14-mlp-torch", "version": 1,
              "date": __import__("datetime").date.today().isoformat(),
              "dispositif": {"paires": len(Y), "folds": a.folds, "torch": torch.__version__,
                              "mlp": f"384→{a.h}→14, ReLU, dropout {a.dropout}, Adam, arrêt précoce (patience {a.patience})",
                              "features": "Z_mots", "graine": a.graine},
              "agregat": agregat,
              "comparaison": {"torch_bat_ridge": bool(agregat["mlp_torch"]["mrr_moyen"] > agregat["ridge"]["mrr_moyen"]),
                               "torch_bat_lexique": bool(agregat["mlp_torch"]["mrr_moyen"] > agregat["lexique"]["mrr_moyen"])}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| lecture | MRR moyen | écart | corr. moyenne |")
    print("|---|---:|---:|---:|")
    for nom in ("lexique", "ridge", "mlp_torch", "mlp_torch_nul"):
        ag = agregat[nom]
        print(f"| {nom} | {ag['mrr_moyen']:.4f} | {ag['mrr_ecart']:.4f} | {ag.get('corr_moyenne', float('nan')):+.4f} |")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
