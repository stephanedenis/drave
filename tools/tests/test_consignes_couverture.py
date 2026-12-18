#!/usr/bin/env python3
"""Tests du générateur N4.11 `tools/generer_consignes_couverture.py`."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import generer_consignes_couverture as g  # noqa: E402

DATA_TRAIN = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL = RACINE / "data" / "consignes_val.jsonl"


def test_regles_et_comptes():
    assert [r[0] for r in g.REGLES] == [
        "repete", "maj", "min", "deux", "parentheses", "guillemets", "crochets", "trois_fois",
    ]
    train = g.generer_train(DATA_TRAIN, 0)
    assert len(train) == 784
    for regle in g.LIBELLES:
        assert sum(1 for e in train if e["regle"] == regle) == 98
    assert len({e["q"] for e in train}) == 784


def test_transformations():
    assert g.TRANSFOS["repete"]("forêt") == "forêt"
    assert g.TRANSFOS["maj"]("forêt") == "FORÊT"
    assert g.TRANSFOS["min"]("FORÊT") == "forêt"
    assert g.TRANSFOS["deux"]("tour") == "tour tour"
    assert g.TRANSFOS["parentheses"]("tour") == "(tour)"
    assert g.TRANSFOS["guillemets"]("tour") == "« tour »"
    assert g.TRANSFOS["crochets"]("tour") == "[tour]"
    assert g.TRANSFOS["trois_fois"]("tour") == "tour tour tour"


def test_determinisme_et_graine():
    a = g.generer_train(DATA_TRAIN, 0)
    b = g.generer_train(DATA_TRAIN, 0)
    c = g.generer_train(DATA_TRAIN, 1)
    assert a == b
    assert a != c
    # même multiset malgré l'ordre différent
    assert sorted(json.dumps(e, ensure_ascii=False, sort_keys=True) for e in a) == \
           sorted(json.dumps(e, ensure_ascii=False, sort_keys=True) for e in c)


def test_aucune_fuite_mots_tenus():
    train = g.generer_train(DATA_TRAIN, 0)
    tenus = g.mots_uniques(DATA_VAL)
    assert len(tenus) == 10
    assert len(g.mots_uniques(DATA_TRAIN)) == 49
    assert not (set(g.mots_uniques(DATA_TRAIN)) & set(tenus))
    fuite = g.verifier_fuite(train, tenus)
    assert fuite["occurrences_train"] == 0
    assert fuite["fuite"] is False
    # les règles crochets/trois_fois sont bien couvertes dans le train
    qs = " ".join(e["q"] for e in train)
    assert "Mets entre crochets" in qs and "Écris trois fois" in qs


def test_eval_tenus():
    ev = g.generer_eval(DATA_TRAIN, DATA_VAL, deux_casses=False)
    assert len(ev) == 80
    assert len({e["mot"] for e in ev}) == 10
    for regle in g.LIBELLES:
        items = [e for e in ev if e["regle"] == regle]
        assert len(items) == 10
    par_q = {e["q"]: e["r"] for e in ev}
    assert par_q["Mets en majuscules : désert"] == "DÉSERT"
    assert "Mets en minuscules : DÉSERT" in par_q
    assert par_q["Mets en minuscules : DÉSERT"] == "désert"
    assert par_q["Mets entre crochets : tour"] == "[tour]"
    assert par_q["Écris trois fois : tour"] == "tour tour tour"
    assert par_q["Mets entre guillemets : tour"] == "« tour »"
    assert par_q["Mets entre parenthèses : tour"] == "(tour)"
    ev2 = g.generer_eval(DATA_TRAIN, DATA_VAL, deux_casses=True)
    assert len(ev2) == 160
    assert len({e["q"] for e in ev2}) == 160


def test_eval_vus():
    ev = g.generer_eval_vus(DATA_TRAIN)
    assert len(ev) == 392
    for regle in g.LIBELLES:
        assert sum(1 for e in ev if e["regle"] == regle) == 49


def test_controles():
    ev = g.generer_eval(DATA_TRAIN, DATA_VAL, deux_casses=False)
    alea = g.generer_controle_aleatoire(ev, 0)
    assert len(alea) == len(ev)
    assert [e["q"] for e in alea] == [e["q"] for e in ev]
    assert all(a["r"] != e["r"] for a, e in zip(alea, ev))
    assert sorted(e["r"] for e in alea) == sorted(e["r"] for e in ev)
    assert alea == g.generer_controle_aleatoire(ev, 0)

    sans = g.generer_controle_sans_regle(ev)
    assert len(sans) == 80
    assert all(e["q"].startswith("Fais ceci : ") for e in sans)
    assert [e["r"] for e in sans] == [e["r"] for e in ev]

    perm = g.generer_controle_permute(ev, 1)
    assert len(perm) == 80
    libelles = [r[1] for r in g.REGLES]
    for e, origine in zip(perm, ev):
        lib = origine["q"].split(" : ", 1)[0]
        attendu_lib = libelles[(libelles.index(lib) + 1) % len(libelles)]
        assert e["q"].startswith(attendu_lib + " : ")
        assert e["r"] == origine["r"]

    inv = g.generer_controle_inversion_casse(ev)
    assert len(inv) == 20
    par_regle = {e["regle"]: e for e in ev}
    for e in inv:
        assert e["r"] in ("DÉSERT", "désert") or e["regle"] in ("maj", "min")
    # une entrée maj reçoit le préfixe min, et réciproquement
    for e in inv:
        if e["regle"] == "maj":
            assert e["q"].startswith("Mets en minuscules : ")
        else:
            assert e["q"].startswith("Mets en majuscules : ")


def test_ecriture_deterministe():
    with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
        m1 = g.generer_tout(pathlib.Path(d1), DATA_TRAIN, DATA_VAL, 0)
        m2 = g.generer_tout(pathlib.Path(d2), DATA_TRAIN, DATA_VAL, 0)
        assert m1 == m2
        assert m1["fuite_train"]["occurrences_mots_tenus"] == 0
        assert m1["comptes"]["corpus_train_couverture.jsonl"] == 784
        assert m1["comptes"]["eval_tenus_canonique.jsonl"] == 80
        assert m1["comptes"]["eval_tenus_deux_casses.jsonl"] == 160
        assert m1["comptes"]["eval_vus_canonique.jsonl"] == 392
        assert m1["comptes"]["controle_aleatoire.jsonl"] == 80
        assert m1["comptes"]["controle_sans_regle.jsonl"] == 80
        assert m1["comptes"]["controle_permute.jsonl"] == 80
        assert m1["comptes"]["controle_inversion_casse.jsonl"] == 20
        assert (pathlib.Path(d1) / "corpus_train_couverture.jsonl").read_bytes() == \
               (pathlib.Path(d2) / "corpus_train_couverture.jsonl").read_bytes()


def main():
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
    print(f"{len(tests)} tests OK")


if __name__ == "__main__":
    main()
