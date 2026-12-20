#!/usr/bin/env python3
"""r31_ablation.py — ablations positives seules / négatifs seuls du contraste R31.

Réutilise strictement le jeu apparié `tools/r31_contraste.py` (24 paires) et ne garde que
les 24 positifs ou les 24 négatifs ajoutés à la base de 96 exemples. Aucun contrôle/test/val.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.r31_contraste import construire as _construire_contraste


def _lire(p: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def construire(mode: str, sortie: pathlib.Path) -> dict:
    if mode not in ("pos", "neg"):
        raise ValueError(f"mode inconnu: {mode}")
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td) / "all.jsonl"
        meta_all = _construire_contraste(tmp)
        rows = _lire(tmp)
    base = rows[:meta_all["base_n"]]
    extra = rows[meta_all["base_n"]:]
    prefix = "ctr-pos-" if mode == "pos" else "ctr-neg-"
    ajoutes = [r for r in extra if r["id"].startswith(prefix)]
    if len(ajoutes) != 24:
        raise ValueError(f"ablations {mode}: {len(ajoutes)} exemples au lieu de 24")
    out = base + ajoutes
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n", encoding="utf-8")
    return {
        "schema": "drave.r31-ablation", "date": "2026-12-19", "mode": mode,
        "sortie": str(sortie), "base_n": len(base), "ajoutes_n": len(ajoutes),
        "total_n": len(out), "sha256": hashlib.sha256(sortie.read_bytes()).hexdigest(),
        "source_contraste_sha256": meta_all["sha256"],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("pos", "neg"), required=True)
    ap.add_argument("--sortie", required=True)
    ap.add_argument("--meta", required=True)
    a = ap.parse_args()
    meta = construire(a.mode, pathlib.Path(a.sortie))
    pathlib.Path(a.meta).write_text(json.dumps(meta, ensure_ascii=False, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
