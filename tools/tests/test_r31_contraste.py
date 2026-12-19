"""Test léger de tools/r31_contraste.py : paires appariées, équilibre et zéros recouvrements."""
import json
import pathlib

from tools.r31_contraste import construire


def test_contraste_apparie(tmp_path: pathlib.Path):
    sortie = tmp_path / "train.jsonl"
    meta = construire(sortie)
    assert meta["base_n"] == 96 and meta["ajoutes_n"] == 48 and meta["total_n"] == 144
    assert meta["paires"] == 24 and meta["positifs"] == 24 and meta["negatifs"] == 24
    assert meta["chevauchement_controles_test_val"] == 0
    assert meta["paires_wrong_gist_controle"] == 0
    rows = [json.loads(l) for l in sortie.read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(rows) == 144 and len({r["id"] for r in rows}) == 144
    extra = rows[96:]
    paires = {}
    for r in extra:
        paires.setdefault(r["paire_id"], []).append(r)
    assert len(paires) == 24
    for pair in paires.values():
        assert len(pair) == 2
        assert pair[0]["question"] == pair[1]["question"]
        assert {r["sortie"] == "inconnu" for r in pair} == {True, False}
