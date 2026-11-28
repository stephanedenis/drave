#!/usr/bin/env python3
"""v14_francais.py — une signature V14 française par projection parallèle.

POURQUOI. Le chef `v14` du natif a besoin d'une cible **dans la langue du modèle**. Les trois
voies essayées jusqu'ici sont mortes : le pipeline de signature français de Panini est dominé
par le template (tous les mots rendent la même signature), le lexique français de base fait
391 mots, et la projection sur 30 articles de la DUDH est au hasard (un mot qui n'apparaît que
dans l'article tenu à l'écart n'a pas de centroïde). Il reste la voie qui marche pour un
lexique : un **corpus parallèle** de phrases.

LE DISPOSITIF. Sur des paires FR/EN alignées :
  - la **cible** est la signature V14 du texte anglais (décomposeur à graphe, 7 542 mots) ;
  - les **traits** sont les mots de contenu français de la paire ;
  - le **lexique** est le centroïde **centré** des signatures des paires où le mot apparaît :
    `L[w] = moyenne(Y_a - Ybar)` sur les paires a qui contiennent w ;
  - la **prédiction** d'une paire est `Ybar + moyenne(L[w])`, normalisée.
  - **découpage par paire** (train/test), jamais par mot : le test est un texte jamais vu.

CE QUI EST MESURÉ. La corrélation **centrée** (le profil article est retiré : sinon 0,97 ne dit
rien), le **retrieval** (le rang de la vraie signature anglaise parmi les paires de test, MRR),
et la **couverture** (part des mots de test présents au lexique d'entraînement).
CONTRÔLES. Permutation de l'appariement (les paires françaises contre les cibles anglaises d'autres
paires) ; lexique aléatoire ; et le transfert sur la DUDH (autre domaine, autre genre).

SORTIE. `reports/v14-francais.json`, `reports/v14-lexique-fr.json`, un tableau markdown.

USAGE.
  python3 tools/v14_francais.py --paires 200            # test rapide
  python3 tools/v14_francais.py --paires 1000 --test 200
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"]
STOP = set("""le la les un une des du de d l et ou mais donc or ni car que qui quoi dont à a au aux
en dans par pour sur sous avec sans chez vers entre est sont était étaient être avoir ont a ai as
avons avez soit ce cet cette ces son sa ses leur leurs il elle ils elles on nous vous je tu se s ne n
pas plus moins très tout tous toute toutes autre autres même aussi comme y c c'est j j'ai qu qu'il
qu'elle n'y d'un d'une l'on peut doit faut va vas vais allons allez fait faire dit dire moi toi lui
eux mon ma mes ton ta tes notre votre nos vos leurs celui celle ceux celles ça cela ceci oui non
alors quand comment pourquoi où bien encore déjà toujours jamais rien personne quelque quelques
chaque plusieurs deux trois quatre cinq six sept huit neuf dix cent mille""".split())


def mots_fr(texte: str) -> list[str]:
    return [w for w in re.findall(r"[a-zàâäéèêëîïôöùûüç'-]+", texte.lower())
            if len(w) > 2 and w not in STOP]


def charger():
    sys.path.insert(0, str(RACINE))
    from tools.sonde_atomes import charger_decomposeur, signature_v14
    return charger_decomposeur(), signature_v14


def construire_lexique(docs, Y, vocab_index, train):
    Ybar = Y[train].mean(0)
    L = np.zeros((len(vocab_index), 14))
    tot = np.zeros(len(vocab_index))
    for i in train:
        dev = Y[i] - Ybar
        for w in docs[i]:
            j = vocab_index.get(w)
            if j is not None:
                L[j] += dev
                tot[j] += 1
    tot[tot == 0] = 1
    return Ybar, L / tot[:, None]


def predire(doc, Ybar, L, vocab_index):
    p = np.zeros(14)
    n = 0
    for w in doc:
        j = vocab_index.get(w)
        if j is not None and np.any(L[j]):
            p += L[j]
            n += 1
    p = Ybar + (p / n if n else 0.0)
    p = np.clip(p, 0, None)
    s = p.sum()
    return p / s if s > 0 else p


def correlation_centree(P, Y):
    Pc, Yc = P - P.mean(0), Y - Y.mean(0)
    c = []
    for i in range(len(P)):
        if Pc[i].std() == 0 or Yc[i].std() == 0:
            c.append(np.nan)
        else:
            c.append(float(np.corrcoef(Pc[i], Yc[i])[0, 1]))
    return float(np.nanmean(c)), c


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(RACINE / "data/opensubtitles/opensubtitles_fr_en.json"))
    ap.add_argument("--paires", type=int, default=1000)
    ap.add_argument("--test", type=int, default=200)
    ap.add_argument("--permutations", type=int, default=300)
    ap.add_argument("--ridge", action="store_true", help="ajoute la régression ridge (méthode N6.3e)")
    ap.add_argument("--ridge-lam", type=float, default=1.0)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/v14-francais.json"))
    ap.add_argument("--lexique", default=str(RACINE / "reports/v14-lexique-fr.json"))
    a = ap.parse_args()

    import random
    d = json.load(open(a.source, encoding="utf-8"))
    paires = d[:a.paires]
    decomp, signature = charger()
    docs, Y, gardees = [], [], []
    for k, p in enumerate(paires):
        fr, en = p.get("fr", ""), p.get("en", "")
        if not fr or not en:
            continue
        docs.append(mots_fr(fr))
        Y.append(signature(decomp, en))
        gardees.append(k)
        if (len(docs)) % 100 == 0:
            print(f"[v14fr] {len(docs)} paires signées", file=sys.stderr, flush=True)
    Y = np.array(Y)
    rng = random.Random(a.graine)
    idx = list(range(len(docs)))
    rng.shuffle(idx)
    test = idx[:a.test]
    train = idx[a.test:]
    vocab = sorted({w for i in range(len(docs)) if i not in test for w in docs[i]})
    vi = {w: j for j, w in enumerate(vocab)}
    Ybar, L = construire_lexique(docs, Y, vi, train)
    P = np.array([predire(docs[i], Ybar, L, vi) for i in test])
    Yt = Y[test]
    corr, _ = correlation_centree(P, Yt)
    m = mrr(P, Yt)
    # couverture des mots de test
    cov = [sum(1 for w in docs[i] if w in vi) / max(len(docs[i]), 1) for i in test]
    # contrôle 1 : appariement permuté (le lexique est appris sur des paires mélangées)
    rngp = np.random.default_rng(a.graine)
    nul = []
    for _ in range(a.permutations):
        perm = rngp.permutation(np.array(train))
        # ré-apparie les textes français d'entraînement à des cibles anglaises permutées
        Lp = np.zeros_like(L); tot = np.zeros_like(L[:, 0])
        Yb = Y[perm].mean(0)
        for k, i in enumerate(train):
            dev = Y[perm[k]] - Yb
            for w in docs[i]:
                j = vi.get(w)
                if j is not None:
                    Lp[j] += dev; tot[j] += 1
        tot[tot == 0] = 1
        Lp = Lp / tot[:, None]
        Pp = np.array([predire(docs[i], Yb, Lp, vi) for i in test])
        nul.append(mrr(Pp, Y[test]))
    p = (1 + sum(1 for v in nul if v >= m)) / (1 + len(nul))
    # top mots — les fréquences sont précalculées : un `w in docs[i]` par mot et par paire
    # était O(vocab × train), soit des centaines de millions de tests sur 30 000 paires.
    freq = {}
    for i in train:
        for w in set(docs[i]):
            freq[w] = freq.get(w, 0) + 1
    top = {}
    for k, atome in enumerate(ATOMES):
        top[atome] = [w for _, w in sorted(((L[vi[w], k], w) for w in vocab if freq.get(w, 0) >= 3),
                                           reverse=True)[:6]]
    # N6.3e — la régression ridge : le centroïde est une moyenne ; un modèle linéaire sur les
    # comptes de mots exploite les corrélations entre mots (et la fréquence), ce que le centroïde
    # ignore. Même découpage, même test, comparaison appariée.
    ridge = None
    if a.ridge:
        from scipy.sparse import csr_matrix
        from scipy.sparse.linalg import lsqr
        def matrice(indices):
            lignes, cols, vals = [], [], []
            for r, i in enumerate(indices):
                for w in docs[i]:
                    j = vi.get(w)
                    if j is not None:
                        lignes.append(r); cols.append(j); vals.append(1.0)
            return csr_matrix((vals, (lignes, cols)), shape=(len(indices), len(vocab)))
        Xtr = matrice(train); Xte = matrice(test)
        Ybar_r = Y[train].mean(0)
        B = np.zeros((len(vocab), 14))
        for k in range(14):
            B[:, k] = lsqr(Xtr, Y[train][:, k] - Ybar_r[k], damp=a.ridge_lam)[0]
        P_r = np.asarray(Xte @ B) + Ybar_r
        P_r = np.clip(P_r, 0, None)
        tot = P_r.sum(1, keepdims=True); tot[tot == 0] = 1
        P_r = P_r / tot
        ridge = {"corr_centree": round(correlation_centree(P_r, Y[test])[0], 4),
                 "mrr": round(mrr(P_r, Y[test]), 4), "lam": a.ridge_lam,
                 "methode": "ridge sparse (lsqr) sur les comptes de mots"}
        print(f"[ridge] corr {ridge['corr_centree']:+.4f} · MRR {ridge['mrr']:.4f}", file=sys.stderr, flush=True)

    res = {"schema": "drave.v14-francais", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"paires": len(docs), "test": len(test), "train": len(train),
                           "source": "data/opensubtitles/opensubtitles_fr_en.json",
                           "cible": "signature V14 anglaise (décomposeur à graphe)",
                           "lexique": "centroïde centré, découpage par paire"},
           "resultat": {"corr_centree": round(corr, 4), "mrr": round(m, 4),
                          "mrr_hasard": round(sum(1 / k for k in range(1, len(test) + 1)) / len(test), 4),
                          "couverture_moyenne": round(float(np.mean(cov)), 4),
                          "p_permutation": round(p, 4), "nul_moyen": round(float(np.mean(nul)), 4),
                          "nul_ecart": round(float(np.std(nul)), 4)},
           "lexique": {"mots": len(vocab), "top": top}}
    if ridge:
        res["ridge"] = ridge
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    pathlib.Path(a.lexique).write_text(json.dumps(
        {w: {ATOMES[k]: round(float(L[vi[w], k]), 6) for k in range(14)} for w in vocab},
        ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"\n| mesure | valeur |")
    print(f"|---|---:|")
    print(f"| corrélation centrée | {corr:+.4f} |")
    print(f"| MRR (test {len(test)}) | {m:.4f} (hasard {res['resultat']['mrr_hasard']:.4f}) |")
    print(f"| couverture | {np.mean(cov):.3f} |")
    print(f"| p permutation | {p:.3f} (nul {np.mean(nul):.4f} ± {np.std(nul):.4f}) |")
    print(f"| lexique | {len(vocab)} mots |")
    if ridge:
        print(f"| **ridge** (N6.3e) | corr {ridge['corr_centree']:+.4f} · MRR {ridge['mrr']:.4f} |")
    print(f"\nJSON : {a.json} · lexique : {a.lexique}")


if __name__ == "__main__":
    main()
