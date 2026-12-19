#!/usr/bin/env python3
"""Tests légers de N4.17 : `tools/n4_16_multiseed.py` (sans GPU ni entraînement)."""
from __future__ import annotations

import json
import math
import pathlib
import sys

import pytest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import n4_16_multiseed as m  # noqa: E402
from tools import n4_multiseed as m15  # noqa: E402

RAPPORT_JSON = RACINE / "reports" / "resultats-n4-17-multiseed.json"
RAPPORT_MD = RACINE / "reports" / "rapport-n4-17-multiseed.md"


def test_constantes_preregistrees():
    assert m.SEEDS_TOUS == [1, 2, 3, 4, 5]
    assert m.SEEDS_NOUVEAUX == [2, 3, 4, 5]
    assert m.SEED_DETERMINISME == 2
    assert m.N_PAS == 800 and m.LOT == 4 and m.LR == 1e-4
    assert m.SEUIL_EXACT_N == 64 and m.N_E80 == 80 and m.N_E160 == 160
    assert m.N_ATTENDU == 1264
    assert m.NOM_NEGATIF == "NEGATIF_N4_17_SEED_SOUS_64"
    assert m.NOM_POSITIF == "POSITIF_N4_17_MULTISEED_5SEEDS"
    assert m.CORPUS == RACINE / "work" / "n4-diacritiques2" / "corpus_train_augmente.jsonl"
    assert set(m.EVAL_EXISTANTES.keys()) == {1}
    assert m.EVAL_EXISTANTES[1]["torch_manual_seed"] == 1
    assert m.EVAL_EXISTANTES[1]["random_seed"] == 0


def test_encodage_exemple_identique_et_seed1_reutilise():
    for p in ({"q": "Répète : désert", "r": "désert"},
              {"q": "Mets au pluriel : cheval", "r": "chevaux"}):
        assert m.exemple(p, terminateur=True) == m15.exemple(p, terminateur=True)
        assert m.exemple(p, terminateur=False) == m15.exemple(p, terminateur=False)
    ev = m.lire_json_strict(m.EVAL_EXISTANTES[1]["chemin"])
    assert m.resumer_eval(ev, "tenus_canonique")["exact_n"] == 76
    assert m.resumer_eval(ev, "tenus_deux_casses")["exact_n"] == 154


def test_preregistre_une_fois_et_contient_critere(tmp_path):
    info1 = m.preregistrer(tmp_path)
    chemin = tmp_path / "preregistrement.md"
    assert chemin.exists()
    texte = chemin.read_text(encoding="utf-8")
    for attendu in ["64/80", "NEGATIF_N4_17_SEED_SOUS_64", "moyenne",
                    "écart-type", "pas de nouveau seuil", "0/80", "fuite",
                    "déterminisme", "json strict", "manual_seed(seed)"]:
        assert attendu.lower() in texte.lower(), attendu
    info2 = m.preregistrer(tmp_path)
    assert info2["sha256"] == info1["sha256"]
    assert chemin.read_text(encoding="utf-8") == texte


def test_statistiques_moyenne_ecarts_types_min_max():
    st = m.statistiques([76, 78, 80, 75, 70])
    assert st["n"] == 5 and st["valeurs"] == [76, 78, 80, 75, 70]
    assert st["moyenne"] == 75.8
    assert abs(st["ecart_type_echantillon"] - 3.768289) < 1e-4
    assert abs(st["ecart_type_population"] - 3.37046) < 1e-4
    assert st["min"] == 70 and st["max"] == 80


def _seeds_data(valeurs):
    return {
        str(i + 1): {
            "e80": {"n": 80, "exact_n": v, "exact_pct": round(100.0 * v / 80, 2),
                    "par_regle": {"regle_a": {"n": 80, "exact_n": v}}, "echecs": []},
            "e160": {"n": 160, "exact_n": 2 * v, "exact_pct": round(100.0 * 2 * v / 160, 2),
                     "par_regle": {"regle_a": {"n": 160, "exact_n": 2 * v}}, "echecs": []},
        }
        for i, v in enumerate(valeurs)
    }


def test_verdict_positif_negatif_et_invalides():
    base = {"n": 80, "exact_n": 0}
    bon = _seeds_data([76, 75, 80, 70, 72])
    v = m.decider_verdict(bon, base, 0, True, True)
    assert v["positif"] is True and v["code"] == m.NOM_POSITIF
    assert v["negatif_nomme"] is None and v["seeds_sous_seuil"] == []
    assert v["moyenne_e80"] == pytest.approx(74.6)
    mauvais = _seeds_data([76, 75, 63, 70, 72])
    v = m.decider_verdict(mauvais, base, 0, True, True)
    assert v["positif"] is False and v["code"] == m.NOM_NEGATIF
    assert v["negatif_nomme"] == m.NOM_NEGATIF
    assert v["seeds_sous_seuil"] == [3]
    assert m.decider_verdict(bon, base, 1, True, True)["code"] == "INVALIDE_FUITE"
    assert m.decider_verdict(bon, {"n": 80, "exact_n": 1}, 0, True, True)["code"] == "INVALIDE_CONTROLE_BASE"
    assert m.decider_verdict(bon, base, 0, False, True)["code"] == "INVALIDE_DETERMINISME"
    assert m.decider_verdict(bon, base, 0, True, False)["code"] == "INVALIDE_JSON"
    invalide_n = _seeds_data([76, 75, 80, 70, 72])
    invalide_n["3"]["e80"]["n"] = 79
    assert m.decider_verdict(invalide_n, base, 0, True, True)["code"] == "INVALIDE_E80"
    quatre = {k: bon[k] for k in ["1", "2", "3", "4"]}
    assert m.decider_verdict(quatre, base, 0, True, True)["code"] == "INVALIDE_N_SEEDS"


def test_agregation_par_seed_et_par_regle():
    sd = _seeds_data([76, 75, 80, 70, 72])
    agg = m.agreger(sd, [1, 2, 3, 4, 5])
    assert agg["n_seeds"] == 5
    assert agg["e80"]["exact_n"]["moyenne"] == pytest.approx(74.6)
    assert agg["e80"]["exact_n"]["min"] == 70 and agg["e80"]["exact_n"]["max"] == 80
    assert agg["e160"]["exact_n"]["moyenne"] == pytest.approx(149.2)
    r = agg["par_regle"]["tenus_canonique"]["regle_a"]
    assert r["exact_n_par_seed"] == [76, 75, 80, 70, 72]
    assert r["exact_n"]["moyenne"] == pytest.approx(74.6)


def test_json_strict_refuse_nan_et_infini(tmp_path):
    for valeur in (float("nan"), float("inf"), float("-inf")):
        with pytest.raises(ValueError):
            m.ecrire_json_strict({"x": valeur}, tmp_path / "x.json")
        chemin = tmp_path / "brut.json"
        chemin.write_text(json.dumps({"x": 1}).replace("1", "NaN"), encoding="utf-8")
        with pytest.raises(ValueError):
            m.lire_json_strict(chemin)
    with pytest.raises(ValueError):
        m.verifier_fini({"a": [1.0, float("inf")]})
    m.ecrire_json_strict({"x": 1.5, "y": [1, 2]}, tmp_path / "ok.json")
    assert m.lire_json_strict(tmp_path / "ok.json")["x"] == 1.5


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
        pytest.skip("rapport N4.17 pas encore produit")
    brut = RAPPORT_JSON.read_text(encoding="utf-8")
    d = json.loads(brut, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    _fini(d)
    assert d["tache"] == "N4.17"
    assert set(d["seeds"].keys()) == {"1", "2", "3", "4", "5"}
    assert d["agregat"]["n_seeds"] == 5
    vals_e80 = [d["seeds"][str(s)]["e80"]["exact_n"] for s in range(1, 6)]
    assert d["agregat"]["e80"]["exact_n"]["valeurs"] == vals_e80
    assert vals_e80[0] == 76
    assert d["agregat"]["e80"]["exact_n"]["moyenne"] == pytest.approx(sum(vals_e80) / 5, abs=1e-6)
    vals_e160 = [d["seeds"][str(s)]["e160"]["exact_n"] for s in range(1, 6)]
    assert d["agregat"]["e160"]["exact_n"]["valeurs"] == vals_e160
    c = d["controles"]
    assert c["base_q28_ok"] is True and c["base_q28_e80"] == "0/80"
    assert c["fuite_ok"] is True and c["fuite"]["occurrences_train"] == 0
    assert c["determinisme_ok"] is True and c["determinisme"]["ok"] is True
    assert c["json_strict_ok"] is True
    assert d["verdict"]["code"] in (m.NOM_POSITIF, m.NOM_NEGATIF)
    assert d["verdict"]["critere"].startswith("rapporter moyenne/ecart-type")
    assert d["commit"] == "aucun" and d["blocage"] == "aucun"
    assert len(d["ligne_en_cours"].split()) <= 60
    for rel in [d["fichiers"]["orchestrateur"], d["fichiers"]["test"],
                d["fichiers"]["preregistrement"], d["fichiers"]["determinisme"],
                d["fichiers"]["rapport_json"]]:
        assert (RACINE / rel).exists(), rel
    for s in (2, 3, 4, 5):
        for nom in (f"q28-seed{s}.pt", "train.log", "train_meta.json",
                    f"eval_seed{s}.json", f"eval_seed{s}.log"):
            assert (RACINE / "work" / "n4-16-multiseed" / f"seed{s}" / nom).exists()
    assert len(d["limites"]) >= 4


def test_rapport_md_fiche_verdict_si_present():
    if not RAPPORT_MD.exists():
        pytest.skip("rapport N4.17 pas encore produit")
    lignes = RAPPORT_MD.read_text(encoding="utf-8").splitlines()
    entete = "\n".join(lignes[:10]).lower()
    for attendu in ["chiffre", "mesure", "dispositif",
                    "contrôle négatif", "ce qui pourrait le rendre faux"]:
        assert attendu in entete, attendu
    assert "moyenne" in entete and "écart-type" in entete
    assert "5 seeds" in "\n".join(lignes).lower()
    assert "commit : aucun" in "\n".join(lignes).lower()
