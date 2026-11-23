#!/usr/bin/env python3
"""listes_modele.py — ce que coûterait un FFN natif en LISTES, sur un vrai point de contrôle.

POURQUOI. Le banc (`tools/bench_listes.py`) mesure la structure *imposée* sur un modèle
de 575 k. Reste la question du moteur : sur un **vrai** `drave-n0` déjà entraîné, que
coûte le FFN si on le range en listes d'adresses, et qu'y gagne-t-on par rapport au
f32 et au ternaire dense ? Ce module répond sans réentraîner : il prend les poids,
choisit le support (top-k par liste, le régime « découvrir »), et compte les bits avec
le codec de `tools/codec_listes.py` — en-tête de codebook comprise.

Ce qu'il ne dit pas : la qualité perdue par le top-k (c'est le banc qui la mesure) ; il
donne le **prix exact de la représentation**, à densité fixée, pour les 18 matrices FFN.

Usage :
  python3 tools/listes_modele.py work/n2ac/cap-1147m-512.pt --densites 0.10 0.20 0.40
  python3 tools/listes_modele.py work/n2ac/mix1024-100m-30k.pt --json reports/listes-modele-100m.json
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys

import numpy as np
import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.codec_listes import resume_multi  # noqa: E402


def supports_topk(w: np.ndarray, densite: float, axe: str):
    """Les listes d'une matrice : top-k par |w| — `efferent` = par colonne, `afferent` = par ligne."""
    W = w.shape[0] if axe == "efferent" else w.shape[1]
    k = max(1, int(round(densite * W)))
    a = np.abs(w)
    if axe == "efferent":                 # (W, d) : une liste par entrée (colonne)
        idx = np.argpartition(-a, k - 1, axis=0)[:k]
        return [np.sort(idx[:, j]) for j in range(a.shape[1])]
    idx = np.argpartition(-a, k - 1, axis=1)[:, :k]   # (d, W) : une liste par sortie
    return [np.sort(idx[i]) for i in range(a.shape[0])]


def etudier(ckpt: str, densites, json_out: str | None, seuil_hub: float = 0.95) -> dict:
    ck = torch.load(ckpt, map_location="cpu", weights_only=False)
    cfg = ck.get("config") or {}
    sd = ck["state"]
    d = int(cfg.get("d_model", 0))
    blocs = int(cfg.get("n_blocks", 0))
    W = int(cfg.get("n_experts", 0)) * int(cfg.get("expert_hidden", 0))
    if not (d and blocs and W):
        raise SystemExit("config incomplète dans le point de contrôle")
    print(f"  {ckpt} · d_model {d} · {blocs} blocs · W {W} · "
          f"{sum(v.numel() for v in sd.values())} paramètres", flush=True)

    out = {"schema": "drave.listes-modele", "version": 1, "checkpoint": ckpt,
           "config": {"d_model": d, "blocs": blocs, "largeur": W,
                      "n_experts": cfg.get("n_experts"),
                      "expert_hidden": cfg.get("expert_hidden")},
           "densites": {}}
    for dens in densites:
        # Le codebook est partagé par AXE sur tout le modèle (la conception du moteur).
        eff, aff = [], []
        for b in range(blocs):
            g = sd[f"blocks.{b}.ffn.gate.weight"].numpy().astype(np.float32)
            u = sd[f"blocks.{b}.ffn.up.weight"].numpy().astype(np.float32)
            dn = sd[f"blocks.{b}.ffn.down.weight"].numpy().astype(np.float32)
            eff.append(supports_topk(g, dens, "efferent") + supports_topk(u, dens, "efferent"))
            aff.append(supports_topk(dn, dens, "afferent"))
        g_eff = sum(len(x) for x in eff)
        g_aff = sum(len(x) for x in aff)
        r_eff = resume_multi(eff, W, g_eff, seuil_hub)
        r_aff = resume_multi(aff, W, g_aff, seuil_hub)
        r = resume_multi(eff + aff, W, g_eff + g_aff, seuil_hub)
        n_listes = r["n_listes"]
        nnz = r["nnz"]
        b = {k: r["bits_total"][k] for k in r["bits_total"]}
        # Les valeurs : 1 bit de signe par non-nul (ternaire) ; échelles par ligne ignorées
        # (elles coûtent 32 bits par liste, soit 32/nnz ≈ 0,16 b/nnz à 10 %).
        signes = nnz
        # Le FFN total en bits : on prend le meilleur code d'ADRESSE de la fiche.
        support = min(b["ecarts_entropie"], b["hub_entropie"])
        entree = {
            "densite": dens, "n_listes": n_listes, "nnz": nnz,
            "hubs_detectes": r["hubs_detectes"],
            "bits_par_liste": {k: round(v / n_listes, 2) for k, v in b.items()},
            "support_bits": round(support, 1),
            "signes_bits": signes,
            "total_bits": round(support + signes, 1),
            "b_par_poids": round((support + signes) / (n_listes * W), 4),
            "f32_bits": n_listes * W * 32,
            "ternaire_dense_2b": n_listes * W * 2,
            "gain_sur_f32": round(n_listes * W * 32 / (support + signes), 2),
            "gain_sur_ternaire": round(n_listes * W * 2 / (support + signes), 2),
        }
        out["densites"][str(dens)] = entree
        print(f"\n  densité {dens:.0%} · {n_listes} listes · {nnz} non-nuls "
              f"({nnz/(n_listes*W):.2%}) · hubs {r['hubs_detectes']}")
        for k in ("ecarts_gamma", "ecarts_entropie", "huffman_abs", "hub_entropie",
                  "plancher_binomial", "plancher_hubs"):
            print(f"    {k:18s} {b[k] / n_listes:8.1f} bits/liste")
        print(f"    → support {entree['support_bits']/1e6:.2f} Mbit + signes "
              f"{signes/1e6:.2f} Mbit = {entree['total_bits']/1e6:.2f} Mbit "
              f"({entree['b_par_poids']:.3f} b/poids) · ×{entree['gain_sur_ternaire']} "
              f"le ternaire dense · ×{entree['gain_sur_f32']} le f32", flush=True)

    if json_out:
        pathlib.Path(json_out).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(json_out).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
        print(f"\n  écrit : {json_out}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("checkpoint")
    ap.add_argument("--densites", nargs="+", type=float, default=[0.10, 0.20, 0.40])
    ap.add_argument("--seuil-hub", type=float, default=0.95)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    etudier(a.checkpoint, a.densites, a.json, a.seuil_hub)


if __name__ == "__main__":
    main()
