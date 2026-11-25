#!/usr/bin/env python3
"""Conversion des activations en TRAINS D'IMPULSIONS : essais sur Qwen2.5-0.5B.

Ce que l'on simule
------------------
Le flux d'activation (les deux listes par couche : entrée d'attention et entrée
FFN) est converti en taux de décharge. **Les poids ne sont pas transmis** : le
récepteur garde ses poids locaux et multiplie le taux reçu. Le seul côté
transmis est l'activation (magnitude + signe), avec une échelle.

Les régimes comparés
--------------------
    exact           la référence flottante
    rate8_pervec    8 bits par vecteur, compte EXACT (la LUT unaire, sans bruit)
    rate8_fixe      8 bits, échelle GLOBALE calibrée (la saturation de l'early
                    activation : les valeurs au-dessus de l'échelle saturent)
    stoch{N}        réfractaire : une impulsion par cycle au plus, N cycles,
                    probabilité p = |x|/max ; le récepteur compte (bruit p(1-p)/N)
    unsync{N}       pas de synchronisation : chaque source a une phase fixe ;
                    le récepteur lit son cycle et attribue l'impulsion au créneau
                    (adressage relatif) → permutation / perte des tardives
    lut8            la LUT unaire SANS réfractaire : I impulsions par cycle,
                    compte exact, énergie I (variable) — le contrôle énergétique

Ce qui est mesuré
-----------------
  · la perplexité de bout en bout (64 jetons) ;
  · les impulsions par source et par jeton (moyenne, CV) — l'énergie ;
  · la saturation (rate8_fixe), la fraction capturée (unsync), la dispersion
    temporelle (écart-type des phases).
"""
import argparse
import json
import math
import sys

import numpy as np

sys.path.insert(0, "src")
from gguf_min import GGUF                     # noqa: E402
from transformer_np import Qwen2, rms_norm, silu, rope, softmax   # noqa: E402

NIVEAUX = 255
NIVEAUX16 = 65535


class Banc:
    def __init__(self, m, ids):
        self.m, self.ids = m, ids
        self.rng = np.random.default_rng(1234)
        self.fixe = None          # échelle globale, calibrée sur le forward exact
        self.stat = {}

    def _reset(self):
        self.stat = {"impulsions": 0, "sources": 0, "cycles": 0, "appels": 0,
                     "satures": 0, "valeurs": 0, "capture": 0.0,
                     "phases": [], "max_abs": 0.0, "somme_abs": 0.0}

    # ------------------------------------------------------------- transmission
    def transmettre(self, x, mode, n_cycles=1, fenetre=1.0):
        """x : (T, n) — T jetons, n sources. Les poids ne sont pas transmis."""
        if mode == "exact":
            return x
        if mode in ("rate8_pervec", "rate16_pervec"):
            echelle = np.abs(x).max(axis=1, keepdims=True)
        elif mode in ("rate8_fixe", "stoch", "lut8", "unsync"):
            echelle = np.float64(self.fixe)
        else:
            raise ValueError(mode)
        if np.all(echelle == 0.0):
            return x
        p = np.minimum(np.abs(x) / echelle, 1.0)
        signe = np.sign(x)
        n = x.shape[1]
        s = self.stat
        s["valeurs"] += x.size
        s["appels"] += 1
        s["sources"] += x.size
        s["max_abs"] = max(s["max_abs"], float(np.abs(x).max()))

        if mode in ("rate8_pervec", "rate8_fixe", "lut8", "rate16_pervec"):
            niveaux = NIVEAUX16 if mode == "rate16_pervec" else NIVEAUX
            I = np.rint(p * niveaux)
            s["satures"] += int((np.abs(x) > echelle).sum())
            s["cycles"] += x.size
            s["impulsions"] += int(I.sum())
            return (signe * (I / niveaux) * echelle).astype(np.float32)

        if mode == "stoch":
            fires = self.rng.random((n_cycles,) + x.shape) < p[None]
            s["impulsions"] += int(fires.sum())
            s["cycles"] += x.size * n_cycles
            return (signe * fires.mean(axis=0) * echelle).astype(np.float32)

        if mode == "unsync":
            phase = self.rng.random(x.shape)
            capture = phase < fenetre
            fires = self.rng.random((n_cycles,) + x.shape) < p[None]
            retenues = fires & capture[None]
            count = retenues.sum(axis=0)
            s["impulsions"] += int(retenues.sum())
            s["cycles"] += x.size * n_cycles
            s["capture"] += float(capture.mean())
            s["phases"].append(float(np.std(phase)))
            xhat = np.zeros(x.shape, dtype=np.float64)
            for t in range(x.shape[0]):
                dec = np.floor(phase[t] * n).astype(int)
                dst = (np.arange(n) + dec) % n
                val = np.where(capture[t], (count[t] / n_cycles) * echelle
                               if np.isscalar(echelle) else
                               (count[t] / n_cycles) * echelle[t, 0], 0.0)
                np.add.at(xhat[t], dst, signe[t] * val)
            return (xhat / max(fenetre, 1e-9)).astype(np.float32)
        raise ValueError(mode)

    # ------------------------------------------------------------------ forward
    def forward(self, mode, n_cycles=1, fenetre=1.0, collecte=False):
        m, T = self.m, len(self.ids)
        pos = np.arange(T)
        h = m.embd[self.ids].astype(np.float32)
        for d in m.layers:
            xn = rms_norm(h, d["attn_norm"], m.eps)
            if collecte:
                self._abs = getattr(self, "_abs", []) + [np.abs(xn).ravel()]
            xn = self.transmettre(xn, mode, n_cycles, fenetre)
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
            if collecte:
                self._abs.append(np.abs(xn2).ravel())
            xn2 = self.transmettre(xn2, mode, n_cycles, fenetre)
            g_ = silu(xn2 @ d["Wg"].T)
            dd = (g_ * (xn2 @ d["Wu"].T)) @ d["Wd"].T
            h = h + o + dd
        if h.dtype != np.float32:
            raise TypeError(f"le tenseur caché a dérivé en {h.dtype}")
        return rms_norm(h, m.out_norm, m.eps) @ m.embd.T

    def perplexite(self, mode, n_cycles=1, fenetre=1.0):
        logits = self.forward(mode, n_cycles, fenetre)
        lp = logits[:-1] - np.log(np.exp(logits[:-1]).sum(-1, keepdims=True))
        tgt = self.ids[1:]
        return float(np.exp(-lp[np.arange(len(tgt)), tgt].mean()))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modele", default="models/Qwen2.5-0.5B-Q8_0.gguf")
    ap.add_argument("--ids", default="work/coalescence/ids.txt")
    ap.add_argument("--n", type=int, default=64)
    ap.add_argument("--json", default="reports/impulsions-activation.json")
    a = ap.parse_args()
    ids = np.array([int(x) for x in open(a.ids).read().strip().split(",")[:a.n]],
                   dtype=np.int64)
    banc = Banc(Qwen2(GGUF(a.modele)), ids)

    # Calibration : le 99,9e centile des |activation| du forward exact.
    banc._abs = []
    banc.forward("exact", collecte=True)
    absx = np.concatenate(banc._abs)
    banc.fixe = float(np.percentile(absx, 99.9))
    print(f"échelle fixe (99,9e centile) = {banc.fixe:.4f} · max = {absx.max():.3f}")

    essais = [
        ("exact", 1, 1.0, 1),
        ("rate16_pervec", 1, 1.0, 1),
        ("rate8_pervec", 1, 1.0, 1),
        ("rate8_fixe", 1, 1.0, 1),
        ("lut8", 1, 1.0, 1),
        ("stoch", 1, 1.0, 3),
        ("stoch", 64, 1.0, 1),
        ("unsync", 1, 1.0, 3),
    ]
    res = []
    for mode, N, W, graines in essais:
        noms = f"{mode}" + (f"·N={N}" if mode == "stoch" else "") + \
               (f"·W={W}" if mode == "unsync" else "")
        ppls, stats = [], []
        for g in range(graines):
            banc.rng = np.random.default_rng(1234 + g)
            banc._reset()
            ppl = banc.perplexite(mode, N, W)
            ppls.append(ppl)
            stats.append(dict(banc.stat))
        imp = np.mean([s["impulsions"] for s in stats])
        sources = np.mean([s["sources"] for s in stats])
        cycles = np.mean([s["cycles"] for s in stats])
        res.append({
            "mode": noms, "n_cycles": N, "fenetre": W, "graines": graines,
            "ppl_moy": float(np.mean(ppls)), "ppl_min": float(np.min(ppls)),
            "ppl_max": float(np.max(ppls)),
            "impulsions_par_source_cycle": float(imp / max(cycles, 1)),
            "impulsions_par_source": float(imp / max(sources, 1)),
            "impulsions_totales": float(imp),
            "satures": float(np.mean([s["satures"] for s in stats])),
            "capture": float(np.mean([s["capture"] / max(s["appels"], 1)
                                      for s in stats])),
            "phase_std": float(np.mean([np.mean(s["phases"]) for s in stats
                                        if s["phases"]])) if any(s["phases"] for s in stats) else 0.0,
        })
        r = res[-1]
        print(f"{noms:<20} PPL {r['ppl_moy']:>9.3f}  "
              f"imp/source/cycle {r['impulsions_par_source_cycle']:.4f}  "
              f"satures {r['satures']:.0f}  capture {r['capture']:.2f}")
    with open(a.json, "w") as f:
        json.dump({"n": a.n, "echelle_fixe": banc.fixe, "essais": res}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
