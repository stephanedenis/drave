#!/usr/bin/env python3
"""modele_poids_fixe_fpga.py — faisabilité d'un MLP multicouche à poids fixes sur FPGA.

Mesure sur CPU la quantification d'un MLP réel (le FFN `up/down` du bloc b0 de
`work/n2h/base-propre.drvm`, même convention que l'A/B P0 : ReLU, 224→2304→224)
et calcule les budgets matériels de la carte Stratix V GS D5 : M20K, DSP,
latence, bande passante, comparaison CPU/GPU. Aucun RTL, aucune carte.

Ce que l'outil mesure :
  - la quantification des poids (int8/int4/ternaire) et le chemin entier
    (poids int8, activations int8, accumulateur int32) sur entrées gaussiennes
    ET sur de vraies activations `ln2` du bloc b0 du modèle ;
  - les contrôles négatifs (poids permutés/mélangés, entrée bruitée, référence
    exacte, égalité chemin entier / flottant quantifié) ;
  - les estimations de ressources et de temps (calculées, pas mesurées en RTL).

Sortie : JSON strict (`allow_nan=False`). Usage :
  python3 tools/modele_poids_fixe_fpga.py \
      --sortie-json reports/poids-fixe-fpga.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

import numpy as np

try:
    from tools import drvm
    from tools import drvm_infere as drvm_infere
except ImportError:  # exécution directe : python3 tools/modele_poids_fixe_fpga.py
    import drvm  # type: ignore
    import drvm_infere  # type: ignore


# --------------------------------------------------------------------------- constantes matérielles
# Sources : docs/implantation/strategies-fpga.md, ../FPGA-Stratix-V/docs/carte-storey-peak.md,
# ../FPGA-Stratix-V/docs/rapport-pe-evenementiel.md, journal-bringup.md (Quartus).
CARTE = {
    "nom": "Stratix V GS D5 (Storey Peak, 5SGSMD5K1F40C1)",
    "alm": 172_600,
    "m20k_blocs_fiche": 1_963,
    "m20k_blocs_quartus": 2_014,
    "m20k_octets_par_bloc": 2_500,          # 20 kbit / 8 (convention du dépôt)
    "m20k_octets_total": 4_907_500,          # 1 963 × 2 500
    "m20k_utile_90": 4_416_750,              # 90 % du total
    "dsp_18x18": 1_590,
    "ddr3_go_s_lecture": 9.66,
    "pcie_x8_gen3_go_s": 6.5,
    "qsfp_40g_go_s_utile": 4.8,
    "pe_evenementiel_alm": 176,
    "pe_evenementiel_dsp": 0,
    "pe_evenementiel_m20k": 5,
    "pe_evenementiel_mhz": 112.5,
    "banc_32_pe_alm": 6_498,
    "banc_32_pe_m20k": 384,
    "banc_32_pe_dsp": 0,
    "banc_32_pe_mhz": 177.0,
    "lecteur_ddr3_alm": 1_202,
    "lecteur_ddr3_m20k": 4,
    "lecteur_ddr3_efficacite": 0.86,
    "lecteur_ddr3_mhz": 109.9,
    "gpu_bw_go_s": 380.0,
    "gpu_evt_s": 29.37e9,
}

SOURCE_FPGA = (
    "docs/implantation/strategies-fpga.md ; "
    "../FPGA-Stratix-V/docs/carte-storey-peak.md ; "
    "../FPGA-Stratix-V/docs/rapport-pe-evenementiel.md ; "
    "../FPGA-Stratix-V/docs/journal-bringup.md"
)

# Mesures existantes du dépôt (citées, non refaites ici).
REFERENCES = {
    "cpu_numpy_float64_mlp_ms": 0.9914,
    "cpu_numpy_float64_mlp_source": "reports/rapport-bloc-fonctionnel-drvm.md",
    "cpu_natif_evenementiel_mlp_ms": 6.1891,
    "cpu_natif_source": "reports/rapport-bloc-fonctionnel-drvm.md",
    "mlp_p0_poids_f32_octets": 4_138_880,
    "mlp_toy_float_accuracy": 0.7607,
    "mlp_toy_int8_accuracy": 0.7627,
    "mlp_toy_int4_accuracy": 0.7412,
    "mlp_toy_ternaire_ptq_accuracy": 0.4971,
    "mlp_toy_4plans_ternaires_accuracy": 0.7598,
    "mlp_toy_source": "reports/rapport-minimal.md",
}


def sha256_fichier(chemin: str | Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def charger_mlp(chemin: str | Path) -> dict[str, Any]:
    """Charge `blocks.0.ffn.up/down` (poids + biais) et rend les dimensions."""
    with drvm.read_drvm(chemin) as d:
        noms = [
            "blocks.0.ffn.up.weight", "blocks.0.ffn.up.bias",
            "blocks.0.ffn.down.weight", "blocks.0.ffn.down.bias",
        ]
        specs = {}
        for nom in noms:
            if nom not in d.tensors:
                raise ValueError(f"TENSEUR_ABSENT:{nom}")
            specs[nom] = d.tensors[nom]
        up_w = np.frombuffer(d.tensor(noms[0]), dtype="<f4").reshape(
            [int(x) for x in specs[noms[0]]["shape"]]).astype(np.float64).copy()
        up_b = np.frombuffer(d.tensor(noms[1]), dtype="<f4").astype(np.float64).copy()
        dn_w = np.frombuffer(d.tensor(noms[2]), dtype="<f4").reshape(
            [int(x) for x in specs[noms[2]]["shape"]]).astype(np.float64).copy()
        dn_b = np.frombuffer(d.tensor(noms[3]), dtype="<f4").astype(np.float64).copy()
        modele = str(d.manifest.get("model", {}).get("name", ""))
        octets_poids = sum(int(specs[n]["nbytes"]) for n in noms)
    if up_w.ndim != 2 or dn_w.ndim != 2:
        raise ValueError("POIDS_NON_MATRICIEL")
    if up_b.shape[0] != up_w.shape[0] or dn_b.shape[0] != dn_w.shape[0]:
        raise ValueError("BIAIS_DIMENSION")
    if up_w.shape[1] != dn_w.shape[0]:
        raise ValueError(f"DIMENSION_COUCHES:{up_w.shape[1]}!={dn_w.shape[0]}")
    return {
        "modele": modele,
        "dimensions": [int(up_w.shape[1]), int(up_w.shape[0]), int(dn_w.shape[0])],
        "poids_matriciels": int(up_w.size + dn_w.size),
        "mac_par_inference": int(up_w.size + dn_w.size),
        "octets_poids_et_biais_f32": int(octets_poids),
        "up_w": up_w, "up_b": up_b, "dn_w": dn_w, "dn_b": dn_b,
    }


def extraire_activations_reelles(chemin_drvm: str | Path, chemin_corpus: str | Path,
                                 n_tokens: int = 1024, fenetre: int = 256) -> dict[str, Any]:
    """Extrait les entrées `ln2` du FFN du bloc b0 du modèle (numpy, sans torch).

    Le forward est celui du modèle `drave-n0` : embed + position -> attention
    locale du bloc b0 -> LayerNorm `ln2`. On ne calcule que le bloc 0 : c'est
    l'entrée réelle du MLP `up/down` évalué.
    """
    chemin_corpus = Path(chemin_corpus)
    if not chemin_corpus.exists():
        raise FileNotFoundError(f"CORPUS_ABSENT:{chemin_corpus}")
    brut = chemin_corpus.read_bytes()[:n_tokens]
    t, cfg, _impls = drvm_infere.charger(str(chemin_drvm))
    d = int(cfg["d_model"])
    nh = int(cfg["n_heads"])
    dh = d // nh
    fen = min(int(cfg["window"]), fenetre)
    blocs = []
    for debut in range(0, len(brut) - fen + 1, fen):
        ids = list(brut[debut:debut + fen])
        x = t["embed.weight"][ids] + t["pos.weight"][:fen]
        p = "blocks.0"
        h = drvm_infere._ln(x, t[p + ".ln1.weight"], t[p + ".ln1.bias"])
        qkv = drvm_infere._linear(h, t[p + ".qkv.weight"], t[p + ".qkv.bias"])
        q, k, v = np.split(qkv, 3, axis=-1)
        q = q.reshape(fen, nh, dh)
        k = k.reshape(fen, nh, dh)
        v = v.reshape(fen, nh, dh)
        scores = np.einsum("ihd,jhd->hij", q, k) / np.sqrt(np.float32(dh))
        pos = np.arange(fen)
        masque = (pos[:, None] >= pos[None, :]) & ((pos[:, None] - pos[None, :]) < fen)
        scores = np.where(masque[None, :, :], scores, -np.inf)
        scores = scores - scores.max(-1, keepdims=True)
        probs = np.exp(scores)
        probs = probs / probs.sum(-1, keepdims=True)
        y = np.einsum("hij,jhd->ihd", probs, v).reshape(fen, d)
        x = x + drvm_infere._linear(y, t[p + ".out.weight"], t[p + ".out.bias"])
        blocs.append(drvm_infere._ln(x, t[p + ".ln2.weight"], t[p + ".ln2.bias"]).astype(np.float64))
    if len(blocs) < 4:
        raise ValueError(f"CORPUS_TROP_COURT:{len(blocs)}_blocs")
    X = np.concatenate(blocs, axis=0)  # (n_blocs * 256, 224)
    # Calibration sur le premier bloc ; test sur un échantillon régulier des blocs 2–3.
    cal = X[:fen]
    test = X[2 * fen:4 * fen]
    test = test[:: max(1, test.shape[0] // 64)][:64]
    return {
        "X_cal": cal,
        "X_test": test,
        "meta": {
            "fichier": str(chemin_corpus),
            "sha256_corpus": sha256_fichier(chemin_corpus),
            "octets_lus": len(brut),
            "fenetre": fen,
            "blocs": len(blocs),
            "lignes_extraites": int(X.shape[0]),
            "lignes_calibration": int(cal.shape[0]),
            "lignes_test": int(test.shape[0]),
            "std_activation": float(np.std(X)),
            "max_abs_activation": float(np.max(np.abs(X))),
            "note": "entrées ln2 du FFN du bloc b0 ; le MLP évalué est up/down+ReLU (convention P0)",
        },
    }


# --------------------------------------------------------------------------- métriques
def mlp_float(W1: np.ndarray, b1: np.ndarray, W2: np.ndarray, b2: np.ndarray,
              X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    z1 = X @ W1.T + b1
    a1 = np.maximum(z1, 0.0)
    return a1 @ W2.T + b2, a1


def rel_l2(y: np.ndarray, ref: np.ndarray) -> tuple[float, float]:
    num = np.linalg.norm(y - ref, axis=-1)
    den = np.linalg.norm(ref, axis=-1)
    r = num / np.maximum(den, 1e-300)
    return float(np.median(r)), float(np.max(r))


def cos_med(y: np.ndarray, ref: np.ndarray) -> float:
    a = (y * ref).sum(-1)
    b = np.linalg.norm(y, axis=-1) * np.linalg.norm(ref, axis=-1)
    return float(np.median(a / np.maximum(b, 1e-300)))


def max_abs(y: np.ndarray, ref: np.ndarray) -> float:
    return float(np.max(np.abs(y - ref)))


# --------------------------------------------------------------------------- quantification
def quant_sym(W: np.ndarray, bits: int) -> dict[str, Any]:
    qmax = 2 ** (bits - 1) - 1
    s_t = max(float(np.max(np.abs(W))), 1e-30) / qmax
    Wq_t = np.clip(np.round(W / s_t), -qmax, qmax).astype(np.int64)
    s_r = np.maximum(np.max(np.abs(W), axis=1), 1e-30) / qmax
    Wq_r = np.clip(np.round(W / s_r[:, None]), -qmax, qmax).astype(np.int64)
    return {
        "par_tenseur": (Wq_t, s_t),
        "par_ligne": (Wq_r, s_r),
    }


def dequant(Wq: np.ndarray, s: Any) -> np.ndarray:
    return Wq.astype(np.float64) * (np.asarray(s)[:, None] if not np.isscalar(s) else s)


def twn(W: np.ndarray) -> np.ndarray:
    alpha = 0.7 * float(np.mean(np.abs(W)))
    return np.where(W > alpha, alpha, np.where(W < -alpha, -alpha, 0.0))


def evaluer_quantification(mlp: dict[str, Any], X_cal: np.ndarray, X_test: np.ndarray) -> dict[str, Any]:
    up_w, up_b = mlp["up_w"], mlp["up_b"]
    dn_w, dn_b = mlp["dn_w"], mlp["dn_b"]
    D, H = up_w.shape[1], up_w.shape[0]
    ref_test, act_test = mlp_float(up_w, up_b, dn_w, dn_b, X_test)
    out: dict[str, Any] = {
        "activations": {
            "sparsite_apres_relu": float(np.mean(act_test == 0)),
            "max_abs_cache": float(np.max(np.abs(act_test))),
            "max_abs_sortie": float(np.max(np.abs(ref_test))),
        },
        "variantes": {},
    }

    def ajouter(nom: str, y: np.ndarray, W1d: np.ndarray, W2d: np.ndarray,
                W1q: np.ndarray, W2q: np.ndarray) -> None:
        med, mx = rel_l2(y, ref_test)
        out["variantes"][nom] = {
            "rel_l2_median_test": med,
            "rel_l2_max_test": mx,
            "cos_median_test": cos_med(y, ref_test),
            "err_poids_up_rel_l2": float(np.linalg.norm(W1d - up_w) / np.linalg.norm(up_w)),
            "err_poids_down_rel_l2": float(np.linalg.norm(W2d - dn_w) / np.linalg.norm(dn_w)),
            "zeros_up": float(np.mean(W1q == 0)),
            "zeros_down": float(np.mean(W2q == 0)),
        }

    # Poids quantifiés seuls (activations flottantes)
    for bits in (8, 4):
        q1 = quant_sym(up_w, bits)
        q2 = quant_sym(dn_w, bits)
        for mode in ("par_tenseur", "par_ligne"):
            W1q, s1 = q1[mode]
            W2q, s2 = q2[mode]
            W1d, W2d = dequant(W1q, s1), dequant(W2q, s2)
            y, _ = mlp_float(W1d, up_b, W2d, dn_b, X_test)
            ajouter(f"int{bits}_{mode}", y, W1d, W2d, W1q, W2q)

    up_t, dn_t = twn(up_w), twn(dn_w)
    y, _ = mlp_float(up_t, up_b, dn_t, dn_b, X_test)
    out["variantes"]["ternaire_twn"] = {
        "bps_poids": 2.0,
        "rel_l2_median_test": rel_l2(y, ref_test)[0],
        "rel_l2_max_test": rel_l2(y, ref_test)[1],
        "cos_median_test": cos_med(y, ref_test),
        "err_poids_up_rel_l2": float(np.linalg.norm(up_t - up_w) / np.linalg.norm(up_w)),
        "err_poids_down_rel_l2": float(np.linalg.norm(dn_t - dn_w) / np.linalg.norm(dn_w)),
        "zeros_up": float(np.mean(up_t == 0)),
        "zeros_down": float(np.mean(dn_t == 0)),
    }

    # Chemin entier : poids et activations int8, accumulateur int32, échelles statiques.
    def chemin_entier(bits: int, per_row: bool) -> dict[str, Any]:
        qmax_w = 2 ** (bits - 1) - 1
        qmax_a = 127  # activations toujours int8
        if per_row:
            s1 = np.maximum(np.max(np.abs(up_w), axis=1), 1e-30) / qmax_w
            s2 = np.maximum(np.max(np.abs(dn_w), axis=1), 1e-30) / qmax_w
            s1v, s2v = s1, s2
        else:
            s1 = max(float(np.max(np.abs(up_w))), 1e-30) / qmax_w
            s2 = max(float(np.max(np.abs(dn_w))), 1e-30) / qmax_w
            s1v, s2v = np.full(H, s1), np.full(D, s2)
        W1q = np.clip(np.round(up_w / s1v[:, None]), -qmax_w, qmax_w).astype(np.int64)
        W2q = np.clip(np.round(dn_w / s2v[:, None]), -qmax_w, qmax_w).astype(np.int64)
        # Échelles d'activation statiques, étalonnées sur X_cal (activations int8).
        _, a1c = mlp_float(up_w, up_b, dn_w, dn_b, X_cal)
        sx = float(np.max(np.abs(X_cal))) / qmax_a
        sh = float(np.max(np.abs(a1c))) / qmax_a
        qx = np.clip(np.round(X_test / sx), -qmax_a, qmax_a).astype(np.int64)
        acc1 = qx @ W1q.T
        y1 = acc1.astype(np.float64) * (sx * s1v[None, :]) + up_b[None, :]
        y1 = np.maximum(y1, 0.0)
        qh = np.clip(np.round(y1 / sh), -qmax_a, qmax_a).astype(np.int64)
        acc2 = qh @ W2q.T
        y2 = acc2.astype(np.float64) * (sh * s2v[None, :]) + dn_b[None, :]
        # Contrôle : même modèle quantifié, calculé en flottant déquantifié.
        W1d = W1q.astype(np.float64) * s1v[:, None]
        W2d = W2q.astype(np.float64) * s2v[:, None]
        qx_f = qx.astype(np.float64) * sx
        y1f = np.maximum(qx_f @ W1d.T + up_b, 0.0)
        qh_f = np.clip(np.round(y1f / sh), -qmax_a, qmax_a) * sh
        y2f = qh_f @ W2d.T + dn_b
        med, mx = rel_l2(y2, ref_test)
        return {
            "bits_poids": bits, "bits_activations": 8, "par_ligne": per_row,
            "rel_l2_median_test": med, "rel_l2_max_test": mx,
            "cos_median_test": cos_med(y2, ref_test),
            "err_vs_float_quantifie": rel_l2(y2, y2f)[0],
            "diff_sim_max": max_abs(y2, y2f),
            "max_abs_acc_couche1": int(np.max(np.abs(acc1))),
            "max_abs_acc_couche2": int(np.max(np.abs(acc2))),
            "int32_ok": bool(max(int(np.max(np.abs(acc1))), int(np.max(np.abs(acc2)))) < 2 ** 31 - 1),
            "saturation_entree": float(np.mean(np.abs(X_test / sx) > qmax_a)),
            "saturation_cachee": float(np.mean(np.abs(y1 / sh) > qmax_a)),
            "zeros_poids_up": float(np.mean(W1q == 0)),
            "zeros_poids_down": float(np.mean(W2q == 0)),
            "poids_quantifies_octets": int(W1q.size + W2q.size),
        }

    out["variantes"]["chemin_entier_int8_par_tenseur"] = chemin_entier(8, False)
    out["variantes"]["chemin_entier_int8_par_ligne"] = chemin_entier(8, True)
    out["variantes"]["chemin_entier_int4_par_ligne"] = chemin_entier(4, True)
    return out


def controles_negatifs(mlp: dict[str, Any], X_test: np.ndarray, graine: int) -> dict[str, Any]:
    up_w, up_b = mlp["up_w"], mlp["up_b"]
    dn_w, dn_b = mlp["dn_w"], mlp["dn_b"]
    D, H = up_w.shape[1], up_w.shape[0]
    ref, _ = mlp_float(up_w, up_b, dn_w, dn_b, X_test)
    rng = np.random.default_rng(graine + 1)
    perm_up = up_w[rng.permutation(H)]
    perm_dn = dn_w[rng.permutation(D)]
    y_perm, _ = mlp_float(perm_up, up_b, perm_dn, dn_b, X_test)
    flat1 = up_w.flatten().copy()
    flat2 = dn_w.flatten().copy()
    rng.shuffle(flat1)
    rng.shuffle(flat2)
    y_shuf, _ = mlp_float(flat1.reshape(up_w.shape), up_b, flat2.reshape(dn_w.shape), dn_b, X_test)
    y_bruit, _ = mlp_float(up_w, up_b, dn_w, dn_b,
                           X_test + 0.01 * np.random.default_rng(graine + 2).standard_normal(X_test.shape))
    y_ref2, _ = mlp_float(up_w, up_b, dn_w, dn_b, X_test)
    return {
        "permutation_lignes_rel_l2_median": rel_l2(y_perm, ref)[0],
        "permutation_lignes_cos_median": cos_med(y_perm, ref),
        "melange_poids_rel_l2_median": rel_l2(y_shuf, ref)[0],
        "melange_poids_cos_median": cos_med(y_shuf, ref),
        "entree_plus_bruit_rel_l2_median": rel_l2(y_bruit, ref)[0],
        "reference_recalculee_max_abs": max_abs(y_ref2, ref),
    }


# --------------------------------------------------------------------------- estimations matérielles
def estimations(mlp: dict[str, Any]) -> dict[str, Any]:
    n_poids = int(mlp["poids_matriciels"])
    n_mac = int(mlp["mac_par_inference"])
    total = CARTE["m20k_octets_total"]
    utile = CARTE["m20k_utile_90"]
    reserve = 200_000  # octets pour activations, échelles, contrôle (hypothèse de travail)
    blocs_par_octet = 1.0 / CARTE["m20k_octets_par_bloc"]

    formats = [
        ("f32", 32.0), ("int8", 8.0), ("int4", 4.0),
        ("ternaire_2b_dense", 2.0), ("binaire_1b", 1.0),
    ]
    mlp_formats = {}
    for nom, bits in formats:
        octets = n_poids * bits / 8.0
        mlp_formats[nom] = {
            "bits_par_poids": bits,
            "octets_poids": octets,
            "blocs_m20k": math.ceil(octets * blocs_par_octet),
            "pct_m20k_total": 100.0 * octets / total,
            "pct_m20k_utile_90": 100.0 * octets / utile,
        }
    capacites = {}
    for nom, bits in formats:
        poids_max = ((utile - reserve) * 8.0) / bits
        capacites[nom] = {
            "bits_par_poids": bits,
            "poids_max_sur_puce": int(poids_max),
            "octets_poids_max": int(poids_max * bits / 8.0),
        }

    debit = {}
    for f_mhz in (200.0, 110.0):
        gm = CARTE["dsp_18x18"] * f_mhz * 1e6 / 1e9  # GMAC/s à 1 MAC/DSP/cycle
        lat = {}
        for u in (1.0, 0.5, 0.25):
            us = n_mac / (u * gm * 1e9) * 1e6
            lat[str(u)] = {
                "latence_us": us,
                "inferences_par_s": 1.0 / (us * 1e-6),
            }
        debit[str(int(f_mhz))] = {
            "gmac_s_1_mac_dsp_cycle": gm,
            "utilisations": lat,
        }
    octets_int8 = n_poids
    latence_100_200 = debit["200"]["utilisations"]["1.0"]["latence_us"]
    besoin_bw = octets_int8 / (latence_100_200 * 1e-6) / 1e9  # Go/s
    bw_m20k = {}
    for f_mhz in (200.0, 110.0):
        for largeur in (20, 40):
            go_s = CARTE["m20k_blocs_fiche"] * largeur * f_mhz * 1e6 / 8.0 / 1e9
            bw_m20k[f"{int(f_mhz)}MHz_{largeur}b"] = go_s

    # Chemin événementiel (PE existant) : 1 événement/cycle/PE, 32 PE mesurés.
    debit_evt = 32 * CARTE["banc_32_pe_mhz"] * 1e6 * CARTE["lecteur_ddr3_efficacite"]
    evt_dense = n_mac  # un événement par poids non nul
    evt_sparse = n_mac * 0.139  # densité d'événements réels du MLP jouet (rapport-eparsite)
    chemin_evt = {
        "pe_banc_32": {
            "evenements_s": debit_evt,
            "latence_us_pour_tous_les_poids": evt_dense / debit_evt * 1e6,
            "latence_us_a_13_9_pct_evenements": evt_sparse / debit_evt * 1e6,
        }
    }

    # Références CPU/GPU (mesures ou bornes).
    cpu_ms = REFERENCES["cpu_numpy_float64_mlp_ms"]
    gpu_bw = CARTE["gpu_bw_go_s"] * 1e9
    gpu = {
        "borne_memoire_int8_us": octets_int8 / gpu_bw * 1e6,
        "borne_memoire_f32_us": mlp_formats["f32"]["octets_poids"] / gpu_bw * 1e6,
        "note": "borne de lecture des poids en VRAM, hors lancement de noyau et hors overhead",
    }
    cpu = {
        "numpy_mesure_ms": cpu_ms,
        "rapport_fpga_100pct_200mhz_sur_numpy": cpu_ms * 1e3 / latence_100_200,
        "note": "référence P0 (numpy float64, Python) ; un noyau C/Rust/GPU int8 serait plus rapide",
    }
    return {
        "mlp": {
            "poids_matriciels": n_poids,
            "mac_par_inference": n_mac,
            "formats": mlp_formats,
        },
        "capacite_sur_puce": {
            "hypothese": "90 % des 4,91 Mo utiles − 0,20 Mo de réserve (activations, échelles, contrôle)",
            "formats": capacites,
        },
        "debit_dsp": debit,
        "bande_passante_m20k_go_s": bw_m20k,
        "bande_passante_requise_int8_go_s": besoin_bw,
        "chemin_evenementiel": chemin_evt,
        "cpu": cpu,
        "gpu": gpu,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--drvm", default="work/n2h/base-propre.drvm")
    ap.add_argument("--corpus", default="data/wiki_mix/propre/val.txt")
    ap.add_argument("--graine", type=int, default=20261219)
    ap.add_argument("--n-cal", type=int, default=128)
    ap.add_argument("--n-test", type=int, default=64)
    ap.add_argument("--sortie-json", default="work/poids-fixe-fpga/mesure.json")
    a = ap.parse_args()

    mlp = charger_mlp(a.drvm)
    rng = np.random.default_rng(a.graine)
    X_cal_g = rng.standard_normal((a.n_cal, mlp["dimensions"][0]))
    X_test_g = rng.standard_normal((a.n_test, mlp["dimensions"][0]))

    reel = extraire_activations_reelles(a.drvm, a.corpus)

    res = {
        "schema": "drave.modele-poids-fixe-fpga",
        "version": 1,
        "date": "2026-12-19",
        "ligne_roadmap": "P2 / P0 — candidat P2-lite (bloc MLP dense à poids fixes)",
        "statut": "mesure CPU + estimations calculées ; aucun RTL, aucune carte",
        "commande": "python3 tools/modele_poids_fixe_fpga.py --sortie-json reports/poids-fixe-fpga.json",
        "dispositif": {
            "drvm": str(a.drvm),
            "drvm_sha256": sha256_fichier(a.drvm),
            "modele": mlp["modele"],
            "bloc": "b0 — FFN up/down (ReLU), convention P0",
            "dimensions": mlp["dimensions"],
            "poids_matriciels": mlp["poids_matriciels"],
            "mac_par_inference": mlp["mac_par_inference"],
            "octets_poids_et_biais_f32": mlp["octets_poids_et_biais_f32"],
            "graine_gaussienne": a.graine,
            "n_cal_gaussien": a.n_cal,
            "n_test_gaussien": a.n_test,
            "activations_reelles": reel["meta"],
            "precision": "numpy float64, poids f32 d'origine ; chemin entier simulé en int64",
            "limites": [
                "MLP à deux couches up/down+ReLU (convention P0), pas le FFN complet "
                "(gate/up/SiLU/k-WTA/routeur) ni le modèle complet",
                "entrées gaussiennes et ln2 réelles du bloc b0, pas la métrique de bout en bout (bpb)",
                "pas de mesure RTL, Quartus, carte, énergie ni latence murale",
            ],
        },
        "references_depot": REFERENCES,
        "entrees_materielles": {**CARTE, "source": SOURCE_FPGA},
        "estimations": estimations(mlp),
        "quantification": {
            "gaussien": evaluer_quantification(mlp, X_cal_g, X_test_g),
            "reel": evaluer_quantification(mlp, reel["X_cal"], reel["X_test"]),
        },
        "controles_negatifs": {
            "gaussien": controles_negatifs(mlp, X_test_g, a.graine),
            "reel": controles_negatifs(mlp, reel["X_test"], a.graine),
        },
    }
    sortie = Path(a.sortie_json)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(json.dumps(res, indent=2, ensure_ascii=False, allow_nan=False) + "\n")

    # Résumé lisible
    print(f"DRVM {a.drvm} · MLP {mlp['dimensions']} · {mlp['poids_matriciels']} poids · "
          f"{mlp['mac_par_inference']} MAC/inférence")
    for jeu in ("gaussien", "reel"):
        q = res["quantification"][jeu]["variantes"]
        print(f"-- {jeu} --")
        for nom in ("int8_par_tenseur", "int8_par_ligne", "int4_par_ligne", "ternaire_twn",
                    "chemin_entier_int8_par_tenseur", "chemin_entier_int8_par_ligne",
                    "chemin_entier_int4_par_ligne"):
            v = q[nom]
            print(f"  {nom:34s} rel_l2 méd {v['rel_l2_median_test']:.4g} "
                  f"max {v['rel_l2_max_test']:.4g} cos {v['cos_median_test']:.5f}")
    est = res["estimations"]
    print("M20K int8 :", est["mlp"]["formats"]["int8"])
    print("DSP 200 MHz :", est["debit_dsp"]["200"]["utilisations"])
    print("JSON :", sortie)


if __name__ == "__main__":
    main()
