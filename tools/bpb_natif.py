#!/usr/bin/env python3
"""bpb_natif.py — le bpb d'un modèle natif, depuis un `.pt` ou un DRVM (f32 ou `liste-h`).

POURQUOI. Une mesure de format n'est un résultat que si elle porte la QUALITÉ en face des
octets : `reports/rapport-listes-huffman.md` a mesuré les bits, ce script mesure le prix en
bpb. Il charge soit un point de contrôle d'entraînement (`.pt`), soit directement un DRVM
(donc il passe par le MÊME décodeur que le moteur numpy — c'est le format qui est mesuré,
pas une réimplémentation).

Les fenêtres sont celles du dépôt (van der Corput, compteur fixe) : deux exécutions avec les
mêmes arguments notent les mêmes octets. La validation est `--val` (épinglée), jamais la fin
du train.

Usage :
  python3 tools/bpb_natif.py --pt work/n2ac/cap-1147m-512.pt --val data/wiki_mix/propre/val.txt
  python3 tools/bpb_natif.py --drvm work/listes/12m-lh-10.drvm --val … --json out.json
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys

import torch
import torch.nn.functional as F

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.native_model import NativeConfig, NativeModel  # noqa: E402
from tools.vdc import departs_vdc  # noqa: E402


def charger_modele(pt: str | None, drvm: str | None) -> tuple[NativeModel, dict]:
    if pt:
        ck = torch.load(pt, map_location="cpu", weights_only=False)
        cfg = NativeConfig(**ck["config"])
        m = NativeModel(cfg)
        m.load_state_dict(ck["state"], strict=False)
        m.eval()
        return m, {"source": pt, "kind": "pt", "config": cfg.__dict__}
    from tools.drvm_infere import charger
    tens, cfg_d, _ = charger(drvm)
    cfg_d = dict(cfg_d)
    # `max_pos` : déclaré depuis le 23/11 ; sinon on le lit dans `pos.weight`.
    cfg_d.setdefault("max_pos", tuple(tens["pos.weight"].shape)[0]
                     if "pos.weight" in tens else 2048)
    cfg = NativeConfig(**{k: v for k, v in cfg_d.items() if k in NativeConfig.__dataclass_fields__})
    m = NativeModel(cfg)
    m.load_state_dict({k: torch.tensor(v) for k, v in tens.items() if k in m.state_dict()},
                      strict=False)
    m.eval()
    return m, {"source": drvm, "kind": "drvm", "config": cfg.__dict__}


def bpb(modele: NativeModel, data: torch.Tensor, seq: int, lot: int,
        n_lots: int, compteur: int = 7_000_000) -> tuple[float, int]:
    total, n = 0.0, 0
    with torch.no_grad():
        for k in range(n_lots):
            idx = torch.tensor(departs_vdc(compteur + k * lot, lot, len(data) - seq - 1, seq))
            x = torch.stack([data[j:j + seq] for j in idx]).long()
            y = torch.stack([data[j + 1:j + seq + 1] for j in idx]).long()
            lg = modele(x)["logits"]
            total += float(F.cross_entropy(lg.reshape(-1, 256), y.reshape(-1), reduction="sum"))
            n += y.numel()
    return total / max(1, n) / math.log(2.0), n


def main() -> None:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pt")
    g.add_argument("--drvm")
    ap.add_argument("--val", default="data/wiki_mix/propre/val.txt")
    ap.add_argument("--octets-val", type=int, default=2_000_000)
    ap.add_argument("--seq", type=int, default=512)
    ap.add_argument("--lot", type=int, default=8)
    ap.add_argument("--n-lots", type=int, default=6)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    with pathlib.Path(a.val).open("rb") as f:
        data = torch.frombuffer(bytearray(f.read(a.octets_val)), dtype=torch.uint8)
    modele, info = charger_modele(a.pt, a.drvm)
    p, n = bpb(modele, data, a.seq, a.lot, a.n_lots)
    res = {**info, "val": a.val, "octets_val": len(data), "seq": a.seq, "lot": a.lot,
           "n_lots": a.n_lots, "jetons": n, "bpb": round(p, 5), "ppl": round(2.0 ** p, 4),
           "parametres": modele.nb_parametres()}
    print(json.dumps(res, ensure_ascii=False, indent=1))
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
