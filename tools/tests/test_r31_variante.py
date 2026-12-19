"""Test léger de tools/r31_variante.py : équilibre, total et absence de recouvrement."""
import json
import pathlib

from tools.r31_variante import construire


def test_variante_equilibree(tmp_path: pathlib.Path):
    sortie = tmp_path / "train.jsonl"
    meta = construire(sortie)
    assert meta["base_n"] == 96 and meta["ajoutes_n"] == 48 and meta["total_n"] == 144
    assert meta["positifs"] == 24 and meta["negatifs"] == 24
    assert meta["chevauchement_controles_test_val"] == 0
    assert meta["paires_wrong_gist_controle"] == 0
    rows = [json.loads(l) for l in sortie.read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(rows) == 144 and len({r["id"] for r in rows}) == 144
    assert sum(r["sortie"] == "inconnu" for r in rows) == 48
    assert all("maison" in r["question"] for r in rows[96:])
