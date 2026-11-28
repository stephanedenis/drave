#!/usr/bin/env python3
"""v14_filtre.py — N6.3e2 : filtrer les noms propres du lexique V14 français.

POURQUOI. Le lexique de 30 000 paires (N6.3c) a une bonne couverture (90,4 %) mais ses top mots
sont des **noms** (`osborne`, `mado`, `niki`) : un nom propre est un excellent marqueur de paire,
et il pollue l'interprétation du lexique. Ce banc teste un **filtre de noms** (un mot dont les
occurrences sont majoritairement capitalisées hors début de phrase) et une **normalisation par la
longueur** de la paire (les paires longues dominent le centroïde).

CE QUI EST MESURÉ. En 5 folds, sur les 2 000 paires dont les états sont sauvés : le MRR et la
corrélation centrée du lexique **base**, **filtré**, **normalisé**, et **les deux** ; et la part de
noms dans les top mots.

SORTIE. `reports/v14-filtre.json` et un tableau.

USAGE.
  python3 tools/v14_filtre.py
"""
from __future__ import annotations

import argparse, json, pathlib, random, re, sys
from collections import Counter
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import corr_centree, mrr
from tools.v14_francais import STOP, mots_fr


def charger_paires(source: str, paires: int, graine: int):
    raw = json.load(open(source, encoding="utf-8"))
    random.Random(graine).shuffle(raw)
    raw = raw[:paires]
    docs, frs = [], []
    for p in raw:
        fr, en = p.get("fr", ""), p.get("en", "")
        if not fr or not en:
            continue
        docs.append(mots_fr(fr)); frs.append(fr)
    return docs, frs


def noms_scores(frs):
    caps, tot = Counter(), Counter()
    for fr in frs:
        for m in re.finditer(r"[A-Za-zÀ-ÿ'-]+", fr):
            w = m.group(0).lower()
            if len(w) <= 2 or w in STOP:
                continue
            tot[w] += 1
            if m.group(0)[0].isupper():
                avant = fr[:m.start()].rstrip()
                if avant and avant[-1] not in '.!?"«»':
                    caps[w] += 1
    return {w: caps[w] / tot[w] for w in tot}


def lexique(docs, Y, vi, train, poids=None):
    poids = poids or {i: 1.0 for i in train}
    Ybar = Y[train].mean(0)
    L = np.zeros((len(vi), 14)); tot = np.zeros(len(vi))
    for i in train:
        dev = (Y[i] - Ybar) * poids[i]
        for w in docs[i]:
            j = vi.get(w)
            if j is not None:
                L[j] += dev; tot[j] += poids[i]
    tot[tot == 0] = 1
    return Ybar, L / tot[:, None]


def predire(doc, Ybar, L, vi, masque=None):
    p = np.zeros(14); n = 0
    for w in doc:
        j = vi.get(w)
        if j is None or (masque is not None and not masque[j]):
            continue
        if np.any(L[j]):
            p += L[j]; n += 1
    p = Ybar + (p / n if n else 0.0)
    p = np.clip(p, 0, None); s = p.sum()
    return p / s if s > 0 else p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--etats", default=str(RACINE / "work/nuit-27-11/etats-2k.npz"))
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=str(RACINE / "reports/v14-filtre.json"))
    a = ap.parse_args()

    d = np.load(a.etats)
    Y = d["Y"]
    docs, frs = charger_paires(a.source, len(Y), a.graine)
    if len(docs) != len(Y):
        sys.exit(f"désalignement : {len(docs)} docs vs {len(Y)} cibles")
    ns = noms_scores(frs)
    idx = list(range(len(docs)))
    random.Random(a.graine).shuffle(idx)
    taille = len(idx) // a.folds
    splits = [(idx[:f * taille] + idx[(f + 1) * taille:], idx[f * taille:(f + 1) * taille])
              for f in range(a.folds)]

    variants = {"base": {}, "filtre": {}, "longueur": {}, "filtre+longueur": {}}
    for f, (train, test) in enumerate(splits):
        vocab = sorted({w for i in train for w in docs[i]})
        vi = {w: j for j, w in enumerate(vocab)}
        masque = np.array([ns.get(w, 0.0) < 0.5 for w in vocab])   # garde les non-noms
        poids = {i: 1.0 / max(len(docs[i]), 1) for i in train}
        for nom, (poids_v, masque_v) in {
                "base": (None, None), "filtre": (None, masque),
                "longueur": (poids, None), "filtre+longueur": (poids, masque)}.items():
            Ybar, L = lexique(docs, Y, vi, train, poids_v)
            P = np.array([predire(docs[i], Ybar, L, vi, masque_v) for i in test])
            variants[nom].setdefault("mrr", []).append(round(mrr(P, Y[test]), 4))
            variants[nom].setdefault("corr", []).append(round(corr_centree(P, Y[test]), 4))
        print(f"[filtre] fold {f} : " + " · ".join(f"{n} {variants[n]['mrr'][-1]:.4f}" for n in variants),
              file=sys.stderr, flush=True)

    agregat = {}
    for nom, v in variants.items():
        agregat[nom] = {"mrr_moyen": round(float(np.mean(v["mrr"])), 4),
                         "mrr_ecart": round(float(np.std(v["mrr"])), 4),
                         "corr_moyenne": round(float(np.mean(v["corr"])), 4),
                         "mrr_par_fold": v["mrr"]}
    # la part de noms dans les top mots du lexique complet
    vocab = sorted({w for i in range(len(docs)) for w in docs[i]})
    vi = {w: j for j, w in enumerate(vocab)}
    Ybar, L = lexique(docs, Y, vi, list(range(len(docs))))
    ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"]
    part = {}
    for k, at in enumerate(ATOMES):
        top = [w for _, w in sorted(((L[vi[w], k], w) for w in vocab), reverse=True)[:6]]
        part[at] = {"top": top, "noms": sum(1 for w in top if ns.get(w, 0) >= 0.5)}
    res = {"schema": "drave.v14-filtre", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "dispositif": {"paires": len(docs), "folds": a.folds,
                           "filtre": "un mot est un nom si ses occurrences capitalisées hors début de phrase sont majoritaires",
                           "longueur": "poids 1/len(paire)"},
           "agregat": agregat, "top_mots": part,
           "controles": {"filtre_effet": agregat["filtre"]["mrr_moyen"] >= agregat["base"]["mrr_moyen"],
                          "longueur_effet": agregat["longueur"]["mrr_moyen"] >= agregat["base"]["mrr_moyen"]}}
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n| variante | MRR moyen | écart | corr. moyenne |")
    print("|---|---:|---:|---:|")
    for nom, v in agregat.items():
        print(f"| {nom} | {v['mrr_moyen']:.4f} | {v['mrr_ecart']:.4f} | {v['corr_moyenne']:+.4f} |")
    noms_top = sum(x["noms"] for x in part.values()); total_top = 6 * len(part)
    print(f"\nnoms dans les top-6 : {noms_top}/{total_top}")
    for at in ("⧖", "⊗", "⊞"):
        print(f"  {at} : {', '.join(part[at]['top'])} ({part[at]['noms']} noms)")
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
