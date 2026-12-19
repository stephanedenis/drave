#!/usr/bin/env python3
"""gen_tuile_mlp_fpga.py — vecteurs et référence int32 pour la tuile MLP FPGA.

Génère, pour la tuile `mlp_tile` (P voies, NIN entrées, poids int8 par bancs de
40 bits), les fichiers `.hex` consommés par le banc SystemVerilog :
  - `weights.hex` : NB × NIN mots de 40 bits (5 poids int8 par mot, par banc) ;
  - `x.hex`       : NIN activations int8 signées ;
  - `expect.hex`  : P accumulateurs int32 attendus, calculés en CPU (int64) ;
  - `expect_negatif.hex` : attente volontairement fausse (contrôle négatif) ;
  - `meta.json`   : dimensions, échelles, empreintes, plage des accumulateurs.

Deux couches réelles du FFN du bloc `b0` de `work/n2h/base-propre.drvm` :
  - `up`   : 224 → 2304, on garde les P premières sorties (P = 40) ;
  - `down` : 2304 → 224, entrées = sortie ReLU requantifiée de la couche up,
    on garde les P premières sorties.
Les poids sont quantifiés int8 par tenseur (même convention que
`tools/modele_poids_fixe_fpga.py`), les activations int8 avec les échelles
statiques étalonnées sur les activations `ln2` réelles du bloc b0.

Usage :
  python3 tools/gen_tuile_mlp_fpga.py --couche up \
      --sortie-dir ../FPGA-Stratix-V/sim/mlp_tile/up
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

try:
    from tools import modele_poids_fixe_fpga as M
except ImportError:  # exécution directe : python3 tools/gen_tuile_mlp_fpga.py
    import modele_poids_fixe_fpga as M  # type: ignore


def quantifier_tenseur(W: np.ndarray, bits: int = 8):
    qmax = 2 ** (bits - 1) - 1
    s = max(float(np.max(np.abs(W))), 1e-30) / qmax
    Wq = np.clip(np.round(W / s), -qmax, qmax).astype(np.int8)
    return Wq, s


def ecrire_hex40(chemin: Path, Wq: np.ndarray):
    """Wq [P, NIN] int8 -> NB*NIN lignes de 40 bits (mot = 5 voies)."""
    P, NIN = Wq.shape
    assert P % 5 == 0
    NB = P // 5
    with open(chemin, "w") as f:
        for g in range(NB):
            for i in range(NIN):
                word = 0
                for j in range(5):
                    v = int(Wq[5 * g + j, i]) & 0xFF
                    word |= v << (8 * j)
                f.write(f"{word:010x}\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--drvm", default="work/n2h/base-propre.drvm")
    ap.add_argument("--corpus", default="data/wiki_mix/propre/val.txt")
    ap.add_argument("--couche", choices=("up", "down"), required=True)
    ap.add_argument("--p", type=int, default=40, help="voies de sortie (multiple de 5)")
    ap.add_argument("--ligne", type=int, default=0, help="première ligne de sortie")
    ap.add_argument("--sortie-dir", required=True)
    a = ap.parse_args()
    if a.p % 5 != 0:
        raise SystemExit("--p doit être multiple de 5")

    mlp = M.charger_mlp(a.drvm)
    up_w, up_b = mlp["up_w"], mlp["up_b"]
    dn_w, dn_b = mlp["dn_w"], mlp["dn_b"]
    reel = M.extraire_activations_reelles(a.drvm, a.corpus)
    X_cal, X_test = reel["X_cal"], reel["X_test"]

    # Échelles int8 (convention du chemin entier par tenseur).
    Wq_up, s_up = quantifier_tenseur(up_w)
    Wq_dn, s_dn = quantifier_tenseur(dn_w)
    qmax = 127
    sx = float(np.max(np.abs(X_cal))) / qmax
    _, a1c = M.mlp_float(up_w, up_b, dn_w, dn_b, X_cal)
    sh = float(np.max(np.abs(a1c))) / qmax

    x_test = X_test[0]
    qx = np.clip(np.round(x_test / sx), -qmax, qmax).astype(np.int8)

    if a.couche == "up":
        assert a.ligne + a.p <= up_w.shape[0]
        W_slice = Wq_up[a.ligne:a.ligne + a.p, :]
        x_in = qx
        NIN = up_w.shape[1]
    else:
        assert a.ligne + a.p <= dn_w.shape[0]
        # Entrée de la couche down : ReLU(up) requantifiée int8, calculée avec
        # les poids up quantifiés et les échelles ci-dessus (chemin entier).
        acc1 = (Wq_up.astype(np.int64) @ qx.astype(np.int64))
        y1 = acc1.astype(np.float64) * (sx * s_up) + up_b
        y1 = np.maximum(y1, 0.0)
        x_in = np.clip(np.round(y1 / sh), -qmax, qmax).astype(np.int8)
        W_slice = Wq_dn[a.ligne:a.ligne + a.p, :]
        NIN = dn_w.shape[1]

    assert W_slice.shape == (a.p, NIN) and x_in.shape == (NIN,)
    acc = W_slice.astype(np.int64) @ x_in.astype(np.int64)
    assert acc.shape == (a.p,)
    max_acc = int(np.max(np.abs(acc)))
    if max_acc >= 2 ** 31:
        raise SystemExit(f"ACCUMULATEUR_DEPASSE_INT32:{max_acc}")

    out = Path(a.sortie_dir)
    out.mkdir(parents=True, exist_ok=True)
    ecrire_hex40(out / "weights.hex", W_slice)
    with open(out / "x.hex", "w") as f:
        for v in x_in:
            f.write(f"{int(v) & 0xFF:02x}\n")
    with open(out / "expect.hex", "w") as f:
        for v in acc:
            f.write(f"{int(v) & 0xFFFFFFFF:08x}\n")
    acc_bad = acc.copy()
    acc_bad[0] += 1
    with open(out / "expect_negatif.hex", "w") as f:
        for v in acc_bad:
            f.write(f"{int(v) & 0xFFFFFFFF:08x}\n")

    meta = {
        "schema": "drave.tuile-mlp-vecteurs",
        "version": 1,
        "couche": a.couche,
        "drvm": a.drvm,
        "drvm_sha256": M.sha256_fichier(a.drvm),
        "corpus": a.corpus,
        "p": a.p,
        "nin": int(NIN),
        "nb": a.p // 5,
        "ligne_debut": a.ligne,
        "poids_int8_par_tenseur": True,
        "echelle_poids_up": s_up,
        "echelle_poids_down": s_dn,
        "echelle_activation_entree_sx": sx,
        "echelle_activation_cachee_sh": sh,
        "max_abs_accumulateur": max_acc,
        "int32_ok": True,
        "premiers_attendus": [int(v) for v in acc[:4]],
        "premiers_poids_int8": [int(v) for v in W_slice[0, :8]],
        "premiere_entree_int8": int(x_in[0]),
        "fichiers": {
            "weights": "weights.hex",
            "x": "x.hex",
            "expect": "expect.hex",
            "expect_negatif": "expect_negatif.hex",
        },
    }
    (out / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
    print(f"tuile {a.couche} : P={a.p} NIN={NIN} NB={a.p // 5} "
          f"max|acc|={max_acc} → {out}")


if __name__ == "__main__":
    main()
