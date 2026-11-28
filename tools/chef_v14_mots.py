#!/usr/bin/env python3
"""chef_v14_mots.py — N6.3b4 : le chef PAR TOKEN, en torch (somme de mots + attention apprise).

POURQUOI. Les lectures testées jusqu'ici sont des **poolings** (moyenne, dernière, max, fin de mot
moyennée) : elles écrasent les mots, et le MLP sur la moyenne n'apprend pas le profil des atomes.
Or un atome V14 est porté par un **mot**. Ce chef lit chaque mot séparément :
  `mots_somme`     : un mot → 14 atomes (linéaire partagé), la paire = la **somme** des mots ;
  `mots_attention` : le même, avec une **attention apprise** par mot (la paire = la somme pondérée).
C'est le pendant appris du lexique : un mot → 14 atomes, mais depuis l'état du modèle.

DISPOSITIF. Les états par mot (`work/nuit-27-11/etats-mots.npz`) ; les **mêmes 5 folds** (graine 0) ;
trois références sur les mêmes plis : le **lexique** (les mots), le **ridge** (`Z_mots`), le **MLP**
(N6.3b3) ; et le **nul** (cibles mélangées). Torch 2.15 CPU (venv `work/venv-torch`).

SORTIE. `reports/chef-v14-mots.json` et un tableau.

USAGE.
  work/venv-torch/bin/python tools/chef_v14_mots.py --folds 5 --epoques 300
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
    ap.add_argument("--etats", default=str(RACINE / "work/nuit-27-11/etats-mots.npz"))
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--epoques", type=int, default=300)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--wd", type=float, default=1e-4)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/chef-v14-mots.json"))
    a = ap.parse_args()

    import torch
    import torch.nn as nn
    torch.manual_seed(a.graine)
    d = np.load(a.etats)
    X = torch.tensor(d["X"], dtype=torch.float32)
    offsets = d["offsets"]
    Y = d["Y"]
    n_paires = len(offsets) - 1
    raw = json.load(open(a.source, encoding="utf-8"))
    random.Random(a.graine).shuffle(raw)
    docs = [mots_fr(p["fr"]) for p in raw[: n_paires] if p.get("fr") and p.get("en")]
    if len(docs) != n_paires:
        sys.exit(f"désalignement : {len(docs)} docs vs {n_paires} paires")

    idx = list(range(n_paires))
    random.Random(a.graine).shuffle(idx)
    taille = n_paires // a.folds
    splits = [(idx[:f * taille] + idx[(f + 1) * taille:], idx[f * taille:(f + 1) * taille])
              for f in range(a.folds)]

    class Tete(nn.Module):
        def __init__(self, attention: bool):
            super().__init__()
            self.lin = nn.Linear(384, 14)
            self.att = nn.Linear(384, 1) if attention else None

        def forward(self, x, pair_index, n):
            w = self.lin(x)
            if self.att is not None:
                s = self.att(x).squeeze(-1)
                mx = torch.full((n,), -1e9)
                mx.index_reduce_(0, pair_index, s, "amax", include_self=True)
                e = torch.exp(s - mx[pair_index])
                z = torch.zeros(n).index_add_(0, pair_index, e)
                poids = e / z[pair_index]
                w = w * poids[:, None]
            return torch.zeros(n, 14).index_add_(0, pair_index, w)

    def mots_de(paires):
        mots = torch.cat([X[offsets[i]:offsets[i + 1]] for i in paires])
        pair_index = torch.cat([torch.full((int(offsets[i + 1] - offsets[i]),), k, dtype=torch.long)
                                for k, i in enumerate(paires)])
        return mots, pair_index

    def normaliser(out):
        o = torch.clamp(out, min=0)
        s = o.sum(1, keepdim=True); s[s == 0] = 1
        return (o / s).numpy()

    resultats = {"lexique": {"mrr": [], "corr": []}, "ridge": {"mrr": [], "corr": []},
                  "mots_somme": {"mrr": [], "corr": []}, "mots_attention": {"mrr": [], "corr": []},
                  "mots_nul": {"mrr": []}}
    for f, (train, test) in enumerate(splits):
        vocab = sorted({w for i in train for w in docs[i]})
        vi = {w: j for j, w in enumerate(vocab)}
        Ybar, L = construire_lexique(docs, Y, vi, train)
        Pl = np.array([predire_lexique(docs[i], Ybar, L, vi) for i in test])
        resultats["lexique"]["mrr"].append(round(mrr(Pl, Y[test]), 4))
        resultats["lexique"]["corr"].append(round(corr_centree(Pl, Y[test]), 4))
        # le ridge sur la moyenne des mots (le pooling de référence)
        Xnp = d["X"]
        Zm = np.array([Xnp[offsets[i]:offsets[i + 1]].mean(0) for i in range(n_paires)])
        Pr, _ = chef_ridge(Zm[train], Y[train], Zm[test], 20, 10.0)
        resultats["ridge"]["mrr"].append(round(mrr(Pr, Y[test]), 4))
        resultats["ridge"]["corr"].append(round(corr_centree(Pr, Y[test]), 4))
        Xtr, ptr = mots_de(train)
        Xte, pte = mots_de(test)
        Ytr = torch.tensor(Y[train], dtype=torch.float32)
        for nom, att in (("mots_somme", False), ("mots_attention", True)):
            torch.manual_seed(a.graine + f)
            modele = Tete(att)
            opt = torch.optim.Adam(modele.parameters(), lr=a.lr, weight_decay=a.wd)
            for ep in range(a.epoques):
                opt.zero_grad()
                out = modele(Xtr, ptr, len(train))
                o = torch.clamp(out, min=0); s = o.sum(1, keepdim=True); s[s == 0] = 1
                perte = ((o / s - Ytr) ** 2).mean()
                perte.backward(); opt.step()
            with torch.no_grad():
                Pm = normaliser(modele(Xte, pte, len(test)))
            resultats[nom]["mrr"].append(round(mrr(Pm, Y[test]), 4))
            resultats[nom]["corr"].append(round(corr_centree(Pm, Y[test]), 4))
        # le nul : cibles d'entraînement mélangées
        perm = np.random.default_rng(a.graine + 100 + f).permutation(len(train))
        torch.manual_seed(a.graine + 50 + f)
        modele = Tete(False)
        opt = torch.optim.Adam(modele.parameters(), lr=a.lr, weight_decay=a.wd)
        Yn = torch.tensor(Y[perm], dtype=torch.float32)
        for ep in range(a.epoques):
            opt.zero_grad()
            out = modele(Xtr, ptr, len(train))
            o = torch.clamp(out, min=0); s = o.sum(1, keepdim=True); s[s == 0] = 1
            ((o / s - Yn) ** 2).mean().backward(); opt.step()
        with torch.no_grad():
            Pn = normaliser(modele(Xte, pte, len(test)))
        resultats["mots_nul"]["mrr"].append(round(mrr(Pn, Y[test]), 4))
        print(f"[mots] fold {f} : lexique {resultats['lexique']['mrr'][-1]:.4f} · ridge {resultats['ridge']['mrr'][-1]:.4f} · "
              f"somme {resultats['mots_somme']['mrr'][-1]:.4f} · attention {resultats['mots_attention']['mrr'][-1]:.4f} · "
              f"nul {resultats['mots_nul']['mrr'][-1]:.4f}", file=sys.stderr, flush=True)

    agregat = {}
    for nom, v in resultats.items():
        agregat[nom] = {"mrr_moyen": round(float(np.mean(v["mrr"])), 4),
                         "mrr_ecart": round(float(np.std(v["mrr"])), 4), "mrr_par_fold": v["mrr"]}
        if "corr" in v:
            agregat[nom]["corr_moyenne"] = round(float(np.mean(v["corr"])), 4)
    sortie = {"schema": "drave.chef-v14-mots", "version": 1,
              "date": __import__("datetime").date.today().isoformat(),
              "dispositif": {"paires": n_paires, "mots": int(offsets[-1]), "folds": a.folds,
                              "modele": f"torch {torch.__version__} · linéaire 384→14 par mot + somme/attention",
                              "epoques": a.epoques, "lr": a.lr, "wd": a.wd, "graine": a.graine},
              "agregat": agregat,
              "comparaison": {"somme_bat_lexique": bool(agregat["mots_somme"]["mrr_moyen"] > agregat["lexique"]["mrr_moyen"]),
                               "somme_bat_ridge": bool(agregat["mots_somme"]["mrr_moyen"] > agregat["ridge"]["mrr_moyen"]),
                               "attention_bat_somme": bool(agregat["mots_attention"]["mrr_moyen"] > agregat["mots_somme"]["mrr_moyen"])}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| lecture | MRR moyen | écart | corr. moyenne |")
    print("|---|---:|---:|---:|")
    for nom in ("lexique", "ridge", "mots_somme", "mots_attention", "mots_nul"):
        ag = agregat[nom]
        print(f"| {nom} | {ag['mrr_moyen']:.4f} | {ag['mrr_ecart']:.4f} | {ag.get('corr_moyenne', float('nan')):+.4f} |")
    print(f"\nsomme > lexique : {sortie['comparaison']['somme_bat_lexique']} · > ridge : {sortie['comparaison']['somme_bat_ridge']} · "
          f"attention > somme : {sortie['comparaison']['attention_bat_somme']}")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
