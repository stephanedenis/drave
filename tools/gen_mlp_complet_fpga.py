#!/usr/bin/env python3
"""gen_mlp_complet_fpga.py — vecteurs de la chaîne MLP complète 224→2304→224.

Génère les fichiers consommés par `tb_mlp_full.sv` (dépôt FPGA-Stratix-V) pour
vérifier le chemin entier **bout en bout** :

  entrée ln2 réelle (int8) → couche up (poids int8, biais B, requantification
  fixe M/S, ReLU → int8) → couche down (poids int8, accumulateurs int32) ;

  - `up_weights.hex` : 58 groupes × 8 bancs × 224 mots de 40 bits ;
  - `up_bias.hex`    : 2 320 termes int32 B = round(biais/sh * 2^S) ;
  - `x.hex`          : 224 activations int8 ;
  - `hidden_attendu.hex` : 2 320 sorties int8 de la couche up (2 304 + 16 pad) ;
  - `down_weights.hex` : 6 groupes × 8 bancs × 2 304 mots de 40 bits ;
  - `down_bias.hex`  : 240 zéros (le bloc post n'est pas utilisé en down) ;
  - `down_expect.hex` : 240 accumulateurs int32 (224 + 16 pad) ;
  - `*_negatif.hex`  : contrôles négatifs (+1 sur une valeur) ;
  - `meta.json`      : échelles, M/S, plages, hashes, erreur bout en bout.

Requantification matérielle (identique à `rtl/mlp_block.sv`) :
  z = acc*M + B ; q = clamp((z + 2^(S-1)) >>> S, 0, 127), S = 20, M = round((sx*s_up/sh)*2^S).

Usage :
  python3 tools/gen_mlp_complet_fpga.py --sortie-dir ../FPGA-Stratix-V/work/mlp_tile_sim/full
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

try:
    from tools import modele_poids_fixe_fpga as M
except ImportError:
    import modele_poids_fixe_fpga as M  # type: ignore

P = 40
NB = P // 5
NUP = 224
NDN = 2304
NOUT_UP = 2304
NOUT_DN = 224
GUP = (NOUT_UP + P - 1) // P   # 58
GDN = (NOUT_DN + P - 1) // P   # 6
PAD_UP = GUP * P               # 2320
PAD_DN = GDN * P               # 240
S = 20


def quant_tenseur(W: np.ndarray, bits: int = 8):
    qmax = 2 ** (bits - 1) - 1
    s = max(float(np.max(np.abs(W))), 1e-30) / qmax
    Wq = np.clip(np.round(W / s), -qmax, qmax).astype(np.int64)
    return Wq, s


def mots40(Wq_groupe: np.ndarray) -> list[int]:
    """Wq [40, NIN] -> liste ordonnée (banc, adresse) de mots 40 bits."""
    P_, NIN = Wq_groupe.shape
    assert P_ == P
    out = []
    for b in range(NB):
        for i in range(NIN):
            word = 0
            for j in range(5):
                word |= (int(Wq_groupe[5 * b + j, i]) & 0xFF) << (8 * j)
            out.append(word)
    return out


def ecrire_mots(chemin: Path, groupes: list[np.ndarray]):
    with open(chemin, "w") as f:
        for G in groupes:
            for w in mots40(G):
                f.write(f"{w:010x}\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--drvm", default="work/n2h/base-propre.drvm")
    ap.add_argument("--corpus", default="data/wiki_mix/propre/val.txt")
    ap.add_argument("--sortie-dir", default="../FPGA-Stratix-V/work/mlp_tile_sim/full")
    a = ap.parse_args()

    mlp = M.charger_mlp(a.drvm)
    up_w, up_b = mlp["up_w"], mlp["up_b"]
    dn_w, dn_b = mlp["dn_w"], mlp["dn_b"]
    reel = M.extraire_activations_reelles(a.drvm, a.corpus)
    X_cal, X_test = reel["X_cal"], reel["X_test"]

    Wq_up, s_up = quant_tenseur(up_w)
    Wq_dn, s_dn = quant_tenseur(dn_w)
    qmax = 127
    sx = float(np.max(np.abs(X_cal))) / qmax
    _, a1c = M.mlp_float(up_w, up_b, dn_w, dn_b, X_cal)
    sh = float(np.max(np.abs(a1c))) / qmax

    # Requantification fixe de la couche up
    ratio = (sx * s_up) / sh
    Mq = int(round(ratio * (1 << S)))
    if not (0 < Mq < 32768):
        raise SystemExit(f"MULTIPLICATEUR_HORS_16BITS:{Mq}")
    B_full = np.rint(up_b / sh * (1 << S)).astype(np.int64)
    if int(np.max(np.abs(B_full))) >= 2 ** 31:
        raise SystemExit("BIAIS_HORS_INT32")

    qx = np.clip(np.round(X_test[0] / sx), -qmax, qmax).astype(np.int64)
    acc1 = Wq_up @ qx
    z1 = acc1 * Mq + B_full
    half = 1 << (S - 1)
    qh = np.clip((z1 + half) >> S, 0, qmax).astype(np.int64)

    # Référence float pour l'erreur bout en bout de ce x
    y_ref, _ = M.mlp_float(up_w, up_b, dn_w, dn_b, X_test[:1])
    y_ref = y_ref[0]
    acc2_full = Wq_dn @ qh
    y_new = acc2_full * (sh * s_dn) + dn_b
    rel_l2 = float(np.linalg.norm(y_new - y_ref) / np.linalg.norm(y_ref))

    # Padding des sorties (groupes de 40)
    Wq_up_pad = np.zeros((PAD_UP, NUP), dtype=np.int64)
    Wq_up_pad[:NOUT_UP] = Wq_up
    B_up_pad = np.zeros(PAD_UP, dtype=np.int64)
    B_up_pad[:NOUT_UP] = B_full
    qh_pad = np.zeros(PAD_UP, dtype=np.int64)
    qh_pad[:NOUT_UP] = qh

    Wq_dn_pad = np.zeros((PAD_DN, NDN), dtype=np.int64)
    Wq_dn_pad[:NOUT_DN] = Wq_dn
    acc2 = Wq_dn @ qh
    acc2_pad = np.zeros(PAD_DN, dtype=np.int64)
    acc2_pad[:NOUT_DN] = acc2

    out = Path(a.sortie_dir)
    out.mkdir(parents=True, exist_ok=True)

    # Groupes up
    up_groupes = [Wq_up_pad[g * P:(g + 1) * P, :] for g in range(GUP)]
    ecrire_mots(out / "up_weights.hex", up_groupes)
    with open(out / "up_bias.hex", "w") as f:
        for v in B_up_pad:
            f.write(f"{int(v) & 0xFFFFFFFF:08x}\n")
    with open(out / "x.hex", "w") as f:
        for v in qx:
            f.write(f"{int(v) & 0xFF:02x}\n")
    with open(out / "hidden_attendu.hex", "w") as f:
        for v in qh_pad:
            f.write(f"{int(v) & 0xFF:02x}\n")

    qh_neg = qh_pad.copy()
    qh_neg[0] = qh_neg[0] + 1 if qh_neg[0] < 127 else qh_neg[0] - 1
    with open(out / "hidden_attendu_negatif.hex", "w") as f:
        for v in qh_neg:
            f.write(f"{int(v) & 0xFF:02x}\n")

    # Groupes down
    dn_groupes = [Wq_dn_pad[g * P:(g + 1) * P, :] for g in range(GDN)]
    ecrire_mots(out / "down_weights.hex", dn_groupes)
    with open(out / "down_bias.hex", "w") as f:
        for _ in range(PAD_DN):
            f.write("00000000\n")
    with open(out / "down_expect.hex", "w") as f:
        for v in acc2_pad:
            f.write(f"{int(v) & 0xFFFFFFFF:08x}\n")
    acc2_neg = acc2_pad.copy()
    acc2_neg[0] += 1
    with open(out / "down_expect_negatif.hex", "w") as f:
        for v in acc2_neg:
            f.write(f"{int(v) & 0xFFFFFFFF:08x}\n")

    meta = {
        "schema": "drave.mlp-complet-vecteurs",
        "version": 1,
        "drvm": a.drvm,
        "drvm_sha256": M.sha256_fichier(a.drvm),
        "corpus": a.corpus,
        "p": P, "nb": NB,
        "nin_up": NUP, "nin_down": NDN,
        "groupes_up": GUP, "groupes_down": GDN,
        "sorties_up_reelles": NOUT_UP, "sorties_down_reelles": NOUT_DN,
        "padding_up": PAD_UP, "padding_down": PAD_DN,
        "echelles": {"sx": sx, "s_up": s_up, "s_down": s_dn, "sh": sh},
        "requant": {"M": Mq, "S": S, "ratio": ratio,
                    "B_max_abs": int(np.max(np.abs(B_full))),
                    "formule": "q = clamp((acc*M + B + 2^(S-1)) >>> S, 0, 127)"},
        "max_abs_acc_up": int(np.max(np.abs(acc1))),
        "max_abs_acc_down": int(np.max(np.abs(acc2))),
        "erreur_bout_en_bout_rel_l2": rel_l2,
        "sortie_attente_premiers": [int(v) for v in acc2[:4]],
        "hidden_premiers": [int(v) for v in qh[:8]],
        "negatif": "hidden[0] ±1 et down_expect[0] +1",
        "fichiers": {
            "up_weights": "up_weights.hex", "up_bias": "up_bias.hex",
            "x": "x.hex", "hidden_attendu": "hidden_attendu.hex",
            "hidden_attendu_negatif": "hidden_attendu_negatif.hex",
            "down_weights": "down_weights.hex", "down_bias": "down_bias.hex",
            "down_expect": "down_expect.hex", "down_expect_negatif": "down_expect_negatif.hex",
        },
    }
    (out / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
    print(f"MLP complet : {GUP} groupes up ({PAD_UP} sorties) + {GDN} groupes down "
          f"({PAD_DN} sorties), M={Mq} S={S}, max|acc| {meta['max_abs_acc_up']}/"
          f"{meta['max_abs_acc_down']}, rel_l2 bout en bout {rel_l2:.5f} → {out}")


if __name__ == "__main__":
    main()
