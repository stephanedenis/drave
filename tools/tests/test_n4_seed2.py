#!/usr/bin/env python3
"""Tests légers de N4.14 : `tools/n4_seed2.py` (sans GPU ni entraînement)."""
from __future__ import annotations

import json
import math
import pathlib
import sys

import pytest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import n4_seed2 as n  # noqa: E402

RAPPORT_JSON = RACINE / "reports" / "resultats-n4-14-seed2.json"


def test_constantes_preregistrees():
    assert n.SEED == 2
    assert n.N_PAS == 800 and n.LOT == 4 and n.LR == 1e-4
    assert n.SEUIL_EXACT_N == 64 and n.N_E80 == 80
    assert n.N_ATTENDU == 1264
    assert n.NOM_NEGATIF == "NEGATIF_N4_14_SEED2_STABILITE"


def test_encodage_exemple_identical_sft_natif():
    p = {"q": "Répète : désert", "r": "désert"}
    ids, nq = n.exemple(p, terminateur=True)
    q = "Q: Répète : désert\nR:".encode()
    r = " désert\n".encode()
    assert ids == list(q + r)
    assert nq == len(q)
    ids2, nq2 = n.exemple(p, terminateur=False)
    assert ids2 == list(q + " désert".encode())
    assert nq2 == len(q)


def test_preregistre_une_fois_et_contient_critere(tmp_path):
    info1 = n.preregistrer(tmp_path)
    chemin = tmp_path / "preregistrement.md"
    assert chemin.exists()
    sha1 = info1["sha256"]
    texte = chemin.read_text(encoding="utf-8")
    assert "64/80" in texte and "NEGATIF_N4_14_SEED2_STABILITE" in texte
    assert "base q28 = 0/80" in texte and "fuite" in texte
    assert "torch.manual_seed(2)" in texte and "random.Random(2)" in texte
    assert "deux seeds" in texte or "Deux seeds" in texte
    info2 = n.preregistrer(tmp_path)
    assert info2["sha256"] == sha1
    assert chemin.read_text(encoding="utf-8") == texte


def test_verdict_seuils_et_invalides():
    e80_ok = {"n": 80, "exact_n": 64, "exact_pct": 80.0}
    e80_ko = {"n": 80, "exact_n": 63, "exact_pct": 78.75}
    base_ok = {"n": 80, "exact_n": 0}
    v = n.decider_verdict(e80_ok, base_ok, 0)
    assert v["positif"] is True and v["code"] == "POSITIF_N4_14_SEED2"
    v = n.decider_verdict(e80_ko, base_ok, 0)
    assert v["positif"] is False and v["code"] == n.NOM_NEGATIF
    assert v["negatif_nomme"] == n.NOM_NEGATIF
    assert n.decider_verdict(e80_ok, {"n": 80, "exact_n": 1}, 0)["code"] == "INVALIDE_CONTROLE_BASE"
    assert n.decider_verdict(e80_ok, base_ok, 1)["code"] == "INVALIDE_FUITE"
    assert n.decider_verdict({"n": 79, "exact_n": 64, "exact_pct": 81.0},
                             base_ok, 0)["code"] == "INVALIDE_E80"


def test_json_strict_refuse_nan(tmp_path):
    with pytest.raises(ValueError):
        n.ecrire_json_strict({"x": float("nan")}, tmp_path / "x.json")
    n.ecrire_json_strict({"x": 1.5, "y": "ok"}, tmp_path / "ok.json")
    assert json.loads((tmp_path / "ok.json").read_text(encoding="utf-8"))["y"] == "ok"


def _fini(x):
    if isinstance(x, float):
        assert math.isfinite(x)
    elif isinstance(x, dict):
        for v in x.values():
            _fini(v)
    elif isinstance(x, list):
        for v in x:
            _fini(v)


def test_rapport_json_strict_si_present():
    if not RAPPORT_JSON.exists():
        pytest.skip("rapport N4.14 pas encore produit")
    d = json.loads(RAPPORT_JSON.read_text(encoding="utf-8"))
    _fini(d)
    assert d["tache"] == "N4.14" and d["seed"]["torch_manual_seed"] == 2
    assert d["controles"]["base_q28_ok"] is True and d["controles"]["fuite_ok"] is True
    assert d["verdict"]["critere"].startswith("exact(E80) seed=2 >= 64/80")
    assert d["comparaison_seed1"]["seed1_e80_exact_n"] == 78
    assert "limites" in d and d["commit"] == "aucun"
    assert len(d["ligne_en_cours"].split()) <= 60
