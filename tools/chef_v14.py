#!/usr/bin/env python3
"""chef_v14.py — le chef `v14` du natif : un ridge `z(FR) → v14(EN)` sur le corpus parallèle.

POURQUOI. La cible française existe (N6.3a, [`rapport-v14-francais.md`]) ; la sonde linéaire sur
30 articles de la DUDH était négative. La question de N6.3b est plus juste : **sur 800 paires
parallèles**, l'état du natif (`z`, la moyenne des états cachés) apprend-il la signature V14 de la
phrase anglaise appariée ? Et fait-il **mieux que le lexique** (l'instrument) sur les mêmes paires ?

LE DISPOSITIF.
  - corpus : les paires FR/EN d'OpenSubtitles (défaut 1 000) ;
  - cible : la signature V14 **anglaise** de la paire (décomposeur à graphe) ;
  - traits : `z` du texte **français** (le natif, fenêtre 192 octets) ;
  - découpage **par paire** (800/200, graine 0) — le même pour le chef et le lexique ;
  - chef : ACP (k=20) + ridge (λ=10), ajusté sur 800, évalué sur 200 ;
  - **la référence** : le lexique de `v14_francais.py` sur les **mêmes** 200 paires.

CE QUI EST MESURÉ. Corrélation **centrée**, **MRR**, et l'écart au lexique. Contrôles : permutation
de l'appariement d'entraînement (le chef réapprend sur des cibles mélangées), et le hasard du
retrieval (1/200). Coût : une passe avant du natif par phrase (la nuit : 19 h 30 → 9 h).

SORTIE. `reports/chef-v14.json` et un tableau markdown.

USAGE.
  python3 tools/chef_v14.py --paires 60 --test 15 --permutations 20    # test rapide
  python3 tools/chef_v14.py --paires 1000 --test 200 --permutations 100 # la nuit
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


def charger_outils():
    sys.path.insert(0, str(RACINE))
    from tools.sonde_atomes import charger_decomposeur, signature_v14, reduire, standardiser
    from tools.v14_francais import mots_fr, construire_lexique, predire
    return charger_decomposeur, signature_v14, reduire, standardiser, mots_fr, construire_lexique, predire


def corr_centree(P, Y):
    Pc, Yc = P - P.mean(0), Y - Y.mean(0)
    c = []
    for i in range(len(P)):
        if Pc[i].std() == 0 or Yc[i].std() == 0:
            c.append(np.nan)
        else:
            c.append(float(np.corrcoef(Pc[i], Yc[i])[0, 1]))
    return float(np.nanmean(c))


def mrr(P, Y, bloc: int = 256) -> float:
    """MRR vectorisé par blocs : la version O(n²) avec 2 000 tests × 100 permutations
    était infaisable (400 M appels de distance)."""
    n = len(P)
    rangs = np.empty(n, dtype=np.int64)
    for d in range(0, n, bloc):
        f = min(d + bloc, n)
        D = np.abs(P[d:f, None, :] - Y[None, :, :]).sum(2) / 2
        idx = np.arange(d, f)
        rangs[d:f] = (D < D[np.arange(f - d), idx][:, None]).sum(1) + 1
    return float(np.mean(1.0 / rangs))


def chef_ridge(Z_train, Y_train, Z_test, k: int, lam: float):
    """ACP non supervisée ajustée sur l'entraînement, puis ridge fermé (sans fuite du test)."""
    m, e = Z_train.mean(0), Z_train.std(0)
    e = np.where(e == 0, 1.0, e)
    Ztr = (Z_train - m) / e
    Zte = (Z_test - m) / e
    _, S, Vt = np.linalg.svd(Ztr, full_matrices=False)
    kk = max(1, min(k, len(Ztr) // 2 - 1, Ztr.shape[1]))
    P = Vt[:kk].T
    Xtr, Xte = Ztr @ P, Zte @ P
    mc, ec = Xtr.mean(0), Xtr.std(0)
    ec = np.where(ec == 0, 1.0, ec)
    Xtr, Xte = (Xtr - mc) / ec, (Xte - mc) / ec
    Xtr1 = np.hstack([Xtr, np.ones((len(Xtr), 1))])
    Xte1 = np.hstack([Xte, np.ones((len(Xte), 1))])
    A = Xtr1.T @ Xtr1 + lam * np.eye(Xtr1.shape[1])
    B = np.linalg.solve(A, Xtr1.T @ Y_train)
    part = float((S[:kk] ** 2).sum() / (S ** 2).sum())
    return Xte1 @ B, part


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(RACINE / "data/opensubtitles/opensubtitles_fr_en.json"))
    ap.add_argument("--paires", type=int, default=1000)
    ap.add_argument("--test", type=int, default=200)
    ap.add_argument("--composantes", type=int, default=20)
    ap.add_argument("--lam", type=float, default=10.0)
    ap.add_argument("--permutations", type=int, default=100)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
    ap.add_argument("--json", default=str(RACINE / "reports/chef-v14.json"))
    a = ap.parse_args()

    charger_decomposeur, signature_v14, _, _, mots_fr, construire_lexique, predire = charger_outils()
    from tools.ecart_natif_nipada import Natif
    natif = Natif(pathlib.Path(a.drvm))
    d = json.load(open(a.source, encoding="utf-8"))
    random.Random(a.graine).shuffle(d)   # diversité : ne pas prendre les 2 000 premiers d'un seul film
    d = d[:a.paires]
    decomp = charger_decomposeur()

    docs, Y, Z = [], [], []
    for k, p in enumerate(d):
        fr, en = p.get("fr", ""), p.get("en", "")
        if not fr or not en:
            continue
        docs.append(mots_fr(fr))
        Y.append(signature_v14(decomp, en))
        Z.append(natif.lectures(fr[:192])["z_moyenne"])
        if len(docs) % 100 == 0:
            print(f"[chef] {len(docs)} paires", file=sys.stderr, flush=True)
    Y, Z = np.array(Y), np.array(Z)
    idx = list(range(len(docs)))
    random.Random(a.graine).shuffle(idx)
    test, train = idx[:a.test], idx[a.test:]

    # le chef
    P_chef, part = chef_ridge(Z[train], Y[train], Z[test], a.composantes, a.lam)
    corr_chef, m_chef = corr_centree(P_chef, Y[test]), mrr(P_chef, Y[test])

    # le lexique (l'instrument), même découpage
    vocab = sorted({w for i in train for w in docs[i]})
    vi = {w: j for j, w in enumerate(vocab)}
    Ybar, L = construire_lexique(docs, Y, vi, train)
    P_lex = np.array([predire(docs[i], Ybar, L, vi) for i in test])
    corr_lex, m_lex = corr_centree(P_lex, Y[test]), mrr(P_lex, Y[test])

    # contrôle : permutations de l'appariement d'entraînement (le chef réapprend)
    rng = np.random.default_rng(a.graine)
    nul = []
    for _ in range(a.permutations):
        perm = rng.permutation(np.array(train))
        Pp, _ = chef_ridge(Z[train], Y[perm], Z[test], a.composantes, a.lam)
        nul.append(mrr(Pp, Y[test]))
    p = (1 + sum(1 for v in nul if v >= m_chef)) / (1 + len(nul))
    hasard = sum(1 / k for k in range(1, len(test) + 1)) / len(test)

    res = {"schema": "drave.chef-v14", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"paires": len(docs), "train": len(train), "test": len(test),
                           "source": "data/opensubtitles/opensubtitles_fr_en.json",
                           "cible": "signature V14 anglaise (décomposeur à graphe)",
                           "lecture": "z = moyenne des états cachés (natif, fenêtre 192 o)",
                           "chef": f"ACP {a.composantes} + ridge λ {a.lam}"},
           "resultat": {"chef": {"corr_centree": round(corr_chef, 4), "mrr": round(m_chef, 4),
                                  "p_permutation": round(p, 4), "nul_moyen": round(float(np.mean(nul)), 4),
                                  "nul_ecart": round(float(np.std(nul)), 4)},
                         "lexique": {"corr_centree": round(corr_lex, 4), "mrr": round(m_lex, 4)},
                         "mrr_hasard": round(hasard, 4),
                         "variance_acp": round(part, 4)},
           "controles": {"chef_bat_le_lexique": bool(m_chef > m_lex),
                          "chef_bat_le_hasard": bool(m_chef > hasard),
                          "significatif": bool(p <= 0.05)}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\n| lecture | corr. centrée | MRR | p |")
    print("|---|---:|---:|---:|")
    print(f"| chef `z(FR) → v14(EN)` | {corr_chef:+.4f} | {m_chef:.4f} | {p:.3f} |")
    print(f"| lexique (instrument) | {corr_lex:+.4f} | {m_lex:.4f} | — |")
    print(f"| hasard | 0 | {hasard:.4f} | — |")
    print(f"\nchef > lexique : {res['controles']['chef_bat_le_lexique']} · "
          f"chef > hasard : {res['controles']['chef_bat_le_hasard']}")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
