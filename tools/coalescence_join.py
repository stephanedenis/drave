#!/usr/bin/env python3
"""Coalescence de CONTRIBUTIONS avant sortie : additionner les listes que le
consommateur additionne, et n'en pousser qu'une.

Ce qui distingue cette coalescence de celle d'adresses
-----------------------------------------------------
`tools/coalescence_flux.py` rapproche des adresses VOISINES : il change la ligne
de poids lue par le consommateur, donc il perd de l'information. Ici, les
adresses sont IDENTIQUES : deux contributions au même canal sont ajoutées avant
l'émission, et le consommateur reçoit exactement la somme qu'il aurait calculée.
C'est exact par construction (aux arrondis de quantification près), et c'est la
seule forme d'addition qui ne coûte pas de qualité.

Le cas mesuré est réel : dans une couche de transformer, la sortie d'attention
`o` et la sortie FFN `d` sont toutes deux ajoutées au résidu
(`h ← h + o + d`). Si un producteur possède les deux (une couche fusionnée, ou
un combinateur qui reçoit les deux), il peut n'émettre que `o + d`. Deux listes
deviennent une ; à 16 bits et sans seuil, les deux sont pleines (896 canaux), et
le flux est divisé par deux SANS perte.

Ce que l'outil mesure
---------------------
Sur les activations RÉELLES de Qwen2.5-0.5B (poids Q8 déquantifiés, numpy) :
  · événements et octets DRVF v2 de chaque stratégie ;
  · erreur L2 de la somme reconstruite, contre la somme exacte `o + d` ;
  · perplexité de bout en bout, chaque stratégie réinjectée dans le résidu.

Stratégies
----------
    exact    h ← h + o + d                    (référence, aucune liste)
    sep      h ← h + q(o) + q(d)             2 listes   (l'existant)
    fused    h ← h + q(o + d)                1 liste    (la coalescence)
    drop     h ← h + q(o)                    1 liste    (contrôle NÉGATIF :
                                             même taille que fused, moitié de
                                             l'information — doit s'effondrer)
    bucket   h ← h + q(coalesce(o+d, w=2))   1 liste, moitié des événements,
                                             adresses VOISINES — contrôle
                                             NÉGATIF : l'addition au mauvais
                                             canal doit coûter cher

Usage
-----
    coalescence_join.py [--n 64] [--seuil 0] [--json out.json]
"""
import argparse
import json
import math
import sys

import numpy as np

sys.path.insert(0, "src")
from gguf_min import GGUF                     # noqa: E402
from transformer_np import Qwen2, rms_norm, silu, rope, softmax   # noqa: E402

NIVEAUX = 32767          # 16 bits : le défaut du chemin --ppl du moteur


def liste(x, seuil=0.0):
    """Quantifie un vecteur en liste DRVF v2 : (indices, valeurs, échelle, octets).

    `seuil` est une fraction du max : 0 = tous les canaux non nuls (le régime
    de qualité du moteur, 16 bits). Les octets comptent l'en-tête de liste et
    les écarts, échappement 255 compris.
    """
    mx = float(np.abs(x).max()) if x.size else 0.0
    if mx == 0.0:
        return np.zeros(0, np.int64), np.zeros(0, np.int64), 1.0, 14
    ech = mx / NIVEAUX
    q = np.rint(x / ech).astype(np.int64)
    garde = (np.abs(x) >= seuil * mx) if seuil > 0 else (q != 0)
    garde &= q != 0
    idx = np.nonzero(garde)[0].astype(np.int64)
    return idx, q[idx], ech, octets_liste(idx)


def octets_liste(idx):
    o, prev = 14, 0
    for i in idx:
        ecart = int(i) - prev
        o += 5 if (ecart < 0 or ecart >= 255) else 3
        prev = int(i)
    return o


def dequant(idx, val, ech, n):
    x = np.zeros(n, np.float64)
    x[idx] = val * ech
    return x


def bucket(x, w=2, seuil=0.0):
    """Coalescence d'ADRESSES : somme dans l'adresse du plus fort |v| du groupe."""
    idx, val, ech, _ = liste(x, seuil)
    v = dequant(idx, val, ech, len(x))
    if w <= 1:
        return idx, val, ech
    out = {}
    for i, a in zip(idx, v):
        out.setdefault(int(i) // w, []).append((int(i), float(a)))
    ev = []
    for paires in out.values():
        adr = max(paires, key=lambda p: (abs(p[1]), -p[0]))[0]
        ev.append((adr, sum(b for _, b in paires)))
    mx = max((abs(b) for _, b in ev), default=0.0)
    if mx == 0.0:
        return np.zeros(0, np.int64), np.zeros(0, np.int64), 1.0
    ech2 = mx / NIVEAUX
    idx2 = np.array([a for a, _ in ev], np.int64)
    val2 = np.rint(np.array([b for _, b in ev]) / ech2).astype(np.int64)
    return idx2, val2, ech2


class Banc:
    def __init__(self, modele, ids, seuil=0.0):
        self.m, self.ids, self.seuil = modele, ids, seuil
        self.stat = {"evenements": 0, "octets": 0, "err2": 0.0,
                     "ref2": 0.0, "listes": 0}
        # Rempli par `forward("exact")` quand on veut les statistiques de taille
        # hors perplexité : (o, d) par couche, pour rejouer les seuils à froid.
        self.collect = None

    def _note(self, idx, octets, err_vec, vrai):
        self.stat["evenements"] += len(idx)
        self.stat["octets"] += octets
        self.stat["listes"] += 1
        self.stat["err2"] += float(np.sum(err_vec.astype(np.float64) ** 2))
        self.stat["ref2"] += float(np.sum(vrai.astype(np.float64) ** 2))

    def forward(self, mode="exact"):
        m, T = self.m, len(self.ids)
        pos = np.arange(T)
        h = m.embd[self.ids].astype(np.float32)
        for d in m.layers:
            xn = rms_norm(h, d["attn_norm"], m.eps)
            q_ = (xn @ d["Wq"].T + d["bq"]).reshape(T, m.n_head, m.head_dim)
            k_ = (xn @ d["Wk"].T + d["bk"]).reshape(T, m.n_kv, m.head_dim)
            v_ = (xn @ d["Wv"].T + d["bv"]).reshape(T, m.n_kv, m.head_dim)
            q_, k_ = rope(q_, pos, m.rope_base), rope(k_, pos, m.rope_base)
            k_ = np.repeat(k_, m.n_rep, axis=1)
            v_ = np.repeat(v_, m.n_rep, axis=1)
            sc = np.einsum("thd,shd->hts", q_, k_) * (1.0 / math.sqrt(m.head_dim))
            masque = np.triu(np.full((T, T), -np.inf, dtype=np.float32), 1)
            p = softmax(sc + masque[None], axis=-1)
            o = np.einsum("hts,shd->thd", p, v_).reshape(T, m.hidden) @ d["Wo"].T
            xn2 = rms_norm(h + o, d["ffn_norm"], m.eps)
            g_ = silu(xn2 @ d["Wg"].T)
            d_ = (g_ * (xn2 @ d["Wu"].T)) @ d["Wd"].T
            if mode == "exact":
                if self.collect is not None:
                    self.collect.append((o.copy(), d_.copy()))
                h = h + o + d_
                continue
            vrai = (o + d_).astype(np.float64)
            if mode == "sep":
                ob = np.empty_like(o, dtype=np.float64)
                db = np.empty_like(d_, dtype=np.float64)
                for t in range(T):
                    i1, v1, e1, n1 = liste(o[t], self.seuil)
                    i2, v2, e2, n2 = liste(d_[t], self.seuil)
                    ob[t] = dequant(i1, v1, e1, m.hidden)
                    db[t] = dequant(i2, v2, e2, m.hidden)
                    self._note(np.concatenate([i1, i2]), n1 + n2,
                               ob[t] + db[t] - vrai[t], vrai[t])
                h = h + ob.astype(np.float32) + db.astype(np.float32)
                continue
            if mode == "fused":
                fb = np.empty_like(o, dtype=np.float64)
                for t in range(T):
                    i3, v3, e3, n3 = liste((o + d_)[t], self.seuil)
                    fb[t] = dequant(i3, v3, e3, m.hidden)
                    self._note(i3, n3, fb[t] - vrai[t], vrai[t])
                h = h + fb.astype(np.float32)
                continue
            if mode == "drop":
                ob = np.empty_like(o, dtype=np.float64)
                for t in range(T):
                    i1, v1, e1, n1 = liste(o[t], self.seuil)
                    ob[t] = dequant(i1, v1, e1, m.hidden)
                    self._note(i1, n1, ob[t] - vrai[t], vrai[t])
                h = h + ob.astype(np.float32)
                continue
            if mode == "bucket":
                bb = np.empty_like(o, dtype=np.float64)
                for t in range(T):
                    i4, v4, e4 = bucket((o + d_)[t], 2)
                    bb[t] = dequant(i4, v4, e4, m.hidden)
                    self._note(i4, octets_liste(i4), bb[t] - vrai[t], vrai[t])
                h = h + bb.astype(np.float32)
                continue
            raise ValueError(mode)
        if h.dtype != np.float32:
            raise TypeError(f"le tenseur caché a dérivé en {h.dtype}")
        return rms_norm(h, m.out_norm, m.eps) @ m.embd.T

    def perplexite(self, mode="exact"):
        if len(self.ids) > 64:
            raise SystemExit("une seule fenêtre : --n ≤ 64")
        logits = self.forward(mode)
        lp = logits[:-1] - np.log(np.exp(logits[:-1]).sum(-1, keepdims=True))
        tgt = self.ids[1:]
        return float(np.exp(-lp[np.arange(len(tgt)), tgt].mean()))

    def statistiques(self, seuils):
        """Événements et octets sep / fused / bucket, à seuils froids.

        Le forward exact est fait UNE fois : les contributions (o, d) sont
        collectées, puis les seuils sont appliqués hors ligne. C'est ce qui
        montre comment le gain de la coalescence fond quand le flux s'éclaircit.
        """
        if not self.collect:
            self.collect = []
            self.forward("exact")
        res = []
        for seuil in seuils:
            ev_s = oct_s = ev_f = oct_f = ev_b = oct_b = 0
            for o, d in self.collect:
                for t in range(len(o)):
                    i1, _, _, n1 = liste(o[t], seuil)
                    i2, _, _, n2 = liste(d[t], seuil)
                    i3, _, _, n3 = liste((o + d)[t], seuil)
                    i4, _, _ = bucket((o + d)[t], 2, seuil)
                    ev_s += len(i1) + len(i2)
                    oct_s += n1 + n2
                    ev_f += len(i3)
                    oct_f += n3
                    ev_b += len(i4)
                    oct_b += octets_liste(i4)
            res.append({
                "seuil": seuil,
                "sep": {"evenements": ev_s, "octets": oct_s},
                "fused": {"evenements": ev_f, "octets": oct_f},
                "bucket": {"evenements": ev_b, "octets": oct_b},
                "fused_sur_sep": (ev_f / ev_s) if ev_s else 0.0,
            })
        return res


def autotest():
    """Vérifie la quantification, les octets et la loi du joint (aucun modèle).

    Une liste pleine et son joint : le joint doit coûter MOINS d'octets que les
    deux listes, et sa somme doit être la même à la quantification près. C'est
    l'invariant qui porte le ÷2 de la fiche.
    """
    x = np.array([0.5, -0.25, 0.0, 0.125], dtype=np.float32)
    i, v, e, o = liste(x)
    assert list(i) == [0, 1, 3] and o == 23, (i, o)
    assert np.abs(dequant(i, v, e, 4) - x).max() < 1e-3
    # bucket w=2 : (0,1) somme 0.25 sur l'adresse 0, puis (3) 0.125.
    b0, b1, b2 = bucket(x, 2)
    assert list(b0) == [0, 3], b0
    assert abs(b1[0] * b2 - 0.25) < 1e-3
    # joint de deux listes pleines : moins d'octets, même somme.
    o1 = np.linspace(-1, 1, 64, dtype=np.float32)
    d1 = np.linspace(1, -1, 64, dtype=np.float32)
    a = liste(o1); b = liste(d1); f = liste(o1 + d1)
    assert f[3] < a[3] + b[3], (f[3], a[3] + b[3])
    s_sep = dequant(a[0], a[1], a[2], 64) + dequant(b[0], b[1], b[2], 64)
    s_fus = dequant(f[0], f[1], f[2], 64)
    assert np.abs(s_sep - s_fus).max() < 1e-3, np.abs(s_sep - s_fus).max()
    print("✅ joint exact : liste, octets, bucket, somme conservée")
    return 0


def main():
    if "--autotest" in sys.argv:
        return autotest()
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modele", default="models/Qwen2.5-0.5B-Q8_0.gguf")
    ap.add_argument("--ids", default="work/coalescence/ids.txt")
    ap.add_argument("--n", type=int, default=64)
    ap.add_argument("--seuil", type=float, default=0.0)
    ap.add_argument("--stats", action="store_true",
                    help="taille seule, à plusieurs seuils (un forward exact)")
    ap.add_argument("--json")
    a = ap.parse_args()
    ids = np.array([int(x) for x in open(a.ids).read().strip().split(",")[:a.n]],
                   dtype=np.int64)
    m = Qwen2(GGUF(a.modele))
    banc = Banc(m, ids, a.seuil)
    res = {}
    if a.stats:
        banc.collect = []
        tab = banc.statistiques([0.0, 0.01, 0.02, 0.05, 0.10])
        print(f"{'seuil':>6} {'sep év':>10} {'fused év':>10} {'fused/sep':>10} "
              f"{'sep o':>10} {'fused o':>10} {'bucket év':>10}")
        for r in tab:
            print(f"{r['seuil']:>6.2f} {r['sep']['evenements']:>10} "
                  f"{r['fused']['evenements']:>10} {r['fused_sur_sep']:>10.4f} "
                  f"{r['sep']['octets']:>10} {r['fused']['octets']:>10} "
                  f"{r['bucket']['evenements']:>10}")
        if a.json:
            with open(a.json, "w") as f:
                json.dump({"n": a.n, "statistiques": tab}, f, indent=1)
        return 0
    for mode in ("exact", "sep", "fused", "drop", "bucket"):
        banc.stat = {"evenements": 0, "octets": 0, "err2": 0.0,
                     "ref2": 0.0, "listes": 0}
        res[mode] = {"ppl": banc.perplexite(mode)}
        s = banc.stat
        res[mode].update({
            "evenements": s["evenements"], "octets": s["octets"],
            "listes": s["listes"],
            "erreur_l2_rel": (s["err2"] / s["ref2"]) ** 0.5 if s["ref2"] else 0.0,
        })
        print(f"{mode:<7} PPL {res[mode]['ppl']:>8.4f} · "
              f"{s['evenements']:>8} évén. · {s['octets']:>9} o · "
              f"err L2 {res[mode]['erreur_l2_rel']:.2e}")
    if a.json:
        with open(a.json, "w") as f:
            json.dump({"n": a.n, "seuil": a.seuil, "resultats": res}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
