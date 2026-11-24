#!/usr/bin/env python3
"""drvm_listes.py — écrire un DRVM dont le FFN est en LISTES (`liste-h`).

POURQUOI. `reports/rapport-listes-modele-natif.md` a mesuré ce que coûte le FFN d'un natif
rangé en listes (0,571 b/poids de support + signes à 10 %) et `reports/rapport-listes-huffman.md`
a montré que le préfixe partagé divise ce support par 1,6 à 1,8 quand il est imposé. Ce
script fait entrer le résultat dans le CONTENEUR : il écrit un DRVM dont les trois matrices
FFN (`gate`, `up`, `down`) sont des tenseurs `quant="liste-h"` — préfixe partagé + écarts
entropiques + valeurs int8 + une échelle par liste — et le reste en f32.

Le graphe et le manifeste sont ceux de `tools/native_model.py` (`manifeste_drvm`) : deux
exporteurs, un seul manifeste. Le payload, lui, change.

Le MOTEUR numpy (`tools/drvm_infere.py`) décode ; le moteur Rust REFUSE (`Native::open`),
explicitement — un conteneur à moitié compris qui s'exécute est un conteneur qui ment.

Usage :
  python3 tools/drvm_listes.py work/n2ac/cap-1147m-512.pt --sortie work/listes/12m-lh.drvm
  python3 tools/drvm_listes.py … --densite 0        # support exact (modèle déjà masqué)
  python3 tools/drvm_listes.py … --densite 0.10     # top-k (modèle dense)
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

import numpy as np
import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.codec_listes import encoder_matrice  # noqa: E402
from tools.drvm import TensorSpec, write_drvm  # noqa: E402
from tools.native_model import NativeConfig, NativeModel, manifeste_drvm, specs_f32  # noqa: E402

FFN = ("ffn.gate.weight", "ffn.up.weight", "ffn.down.weight")


def _axe(nom: str) -> int:
    """gate/up : listes par colonne (efférentes) ; down : par ligne (afférentes)."""
    return 1 if nom.endswith(("gate.weight", "up.weight")) else 0


def ecrire(ckpt: str, sortie: str, densite: float, seuil_hub: float,
           placement: str = "local", valeurs: str = "int8",
           dense_tout: bool = False) -> dict:
    ck = torch.load(ckpt, map_location="cpu", weights_only=False)
    cfg = NativeConfig(**ck["config"])
    modele = NativeModel(cfg)
    modele.load_state_dict(ck["state"], strict=False)
    modele.eval()

    specs = []
    detail = {}
    octets_f32 = 0
    for spec in specs_f32(modele):
        nom = spec.name
        # Le DENSE non-FFN (attention, embeddings, têtes) : c'est 80 % du fichier restant.
        # Quantifié à 8 bits par ligne, il ne coûte presque rien en bpb et divise le fichier.
        if dense_tout and len(spec.shape) == 2 and int(np.prod(spec.shape)) >= 4096 and not any(
                nom.endswith(f) for f in FFN):
            w = np.frombuffer(spec.data, dtype=np.float32).reshape(spec.shape)
            axe = 1 if w.shape[0] > w.shape[1] else 0   # listes le long de la petite dimension
            bloc = encoder_matrice(w, axe=axe, densite=1.0, valeurs="int8")
            specs.append(TensorSpec(nom, bloc, dtype="i8", shape=tuple(spec.shape),
                                    bloc=spec.bloc, quant="liste-h",
                                    sparsity=0.0))
            detail[nom] = {"f32": len(spec.data), "liste-h": len(bloc), "valeurs": "int8",
                           "rapport": round(len(spec.data) / max(1, len(bloc)), 2),
                           "dense": True}
            octets_f32 += len(spec.data)
            continue
        if any(nom.endswith(f) for f in FFN):
            w = np.frombuffer(spec.data, dtype=np.float32).reshape(spec.shape)
            t0 = time.time()
            axe = _axe(nom)
            bloc = encoder_matrice(w, axe=axe, densite=densite, seuil_hub=seuil_hub,
                                   valeurs=valeurs)
            if densite <= 0:
                nnz = int(np.count_nonzero(w))
            else:
                n_listes, largeur = (w.shape[0], w.shape[1]) if axe == 0 else (w.shape[1], w.shape[0])
                nnz = max(1, int(round(densite * largeur))) * n_listes
            specs.append(TensorSpec(nom, bloc, dtype="i8", shape=tuple(spec.shape),
                                    bloc=spec.bloc, quant="liste-h",
                                    sparsity=round(1.0 - nnz / w.size, 6)))
            detail[nom] = {"f32": len(spec.data), "liste-h": len(bloc), "valeurs": valeurs,
                           "rapport": round(len(spec.data) / max(1, len(bloc)), 2),
                           "s": round(time.time() - t0, 2)}
            octets_f32 += len(spec.data)
        else:
            specs.append(spec)

    manifeste = manifeste_drvm(modele, placement=placement)
    manifeste["model"]["parametres"] = modele.nb_parametres()
    manifeste["model"]["compression"] = {
        "kind": "liste-h", "version": 0, "deterministe": True, "valeurs": valeurs,
        "note": "préfixe partagé + écarts entropiques (Huffman canonique, Kraft vérifié) "
                "+ une échelle f32 par liste ; le reste en f32",
    }
    h = write_drvm(sortie, manifeste, specs)
    taille = pathlib.Path(sortie).stat().st_size
    res = {"checkpoint": ckpt, "sortie": sortie, "sha256": h, "valeurs": valeurs,
           "octets": taille, "octets_f32": sum(len(s.data) for s in specs_f32(modele)),
           "densite": densite, "seuil_hub": seuil_hub,
           "ffn": detail,
           "rapport_ffn": round(sum(v["f32"] for v in detail.values())
                                / max(1, sum(v["liste-h"] for v in detail.values())), 2),
           "parametres": modele.nb_parametres()}
    sortie_json = sortie + ".json"
    pathlib.Path(sortie_json).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("octets", "octets_f32", "rapport_ffn", "densite")},
                     ensure_ascii=False, indent=1))
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("checkpoint")
    ap.add_argument("--sortie", required=True)
    ap.add_argument("--densite", type=float, default=0.0,
                    help="0 = le support exact du point de contrôle ; >0 = top-k par liste")
    ap.add_argument("--seuil-hub", type=float, default=1.0)
    ap.add_argument("--placement", default="local")
    ap.add_argument("--valeurs", choices=("int8", "ternaire", "int4"), default="int8")
    ap.add_argument("--dense-tout", action="store_true",
                    help="quantifie aussi les tenseurs 2-D non-FFN (8 bits, format liste-h dense)")
    a = ap.parse_args()
    ecrire(a.checkpoint, a.sortie, a.densite, a.seuil_hub, a.placement, a.valeurs,
           a.dense_tout)


if __name__ == "__main__":
    main()
