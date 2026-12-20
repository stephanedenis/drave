"""Test léger de tools/r31_ablation.py : 120 exemples, 24 ajoutés du bon type, ids uniques."""
import json
import pathlib

from tools.r31_ablation import construire


def test_ablation_pos_neg(tmp_path: pathlib.Path):
    for mode, prefix in (("pos", "ctr-pos-"), ("neg", "ctr-neg-")):
        sortie = tmp_path / f"train-{mode}.jsonl"
        meta = construire(mode, sortie)
        assert meta["base_n"] == 96 and meta["ajoutes_n"] == 24 and meta["total_n"] == 120
        rows = [json.loads(l) for l in sortie.read_text(encoding="utf-8").splitlines() if l.strip()]
        assert len(rows) == 120 and len({r["id"] for r in rows}) == 120
        assert sum(r["id"].startswith(prefix) for r in rows) == 24
        if mode == "neg":
            assert sum(r["sortie"] == "inconnu" for r in rows) == 24 + 24  # 24 refuser de base + 24 négatifs
        else:
            assert sum(r["id"].startswith("ctr-pos-") for r in rows) == 24
