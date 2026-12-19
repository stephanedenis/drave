#!/usr/bin/env python3
"""Tests de N4.18 : `tools/n4_diacritiques3.py` (variante 1354 paires)."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import generer_consignes_couverture as g  # noqa: E402
from tools import n4_diacritiques3 as n  # noqa: E402

CORPUS_N411 = n.CORPUS_N411
RAPPORT_JSON = n.RAPPORT_JSON
PREREG = RACINE / "work" / "n4-diacritiques3" / "preregistrement.md"


def test_selection_identique_n416_conforme():
    sel = n.selection_et_verification()
    mots = [x["mot"] for x in sel["mots_selectionnes"]]
    assert len(mots) == 30 and len(set(mots)) == 30
    assert all(n16_est_accentue(m) for m in mots)
    assert sel["verification"]["conforme"] is True
    assert sel["verification"]["nb_mots_avec_ile"] == 3
    assert sel["verification"]["accents_requis_couverts"] is True
    assert set(mots) == set(x["mot"] for x in
                            __import__("tools.n4_diacritiques2",
                                       fromlist=["x"]).selection_et_verification()
                            ["mots_selectionnes"])


def n16_est_accentue(mot: str) -> bool:
    from tools import n4_diacritiques2 as n16
    return n16.n.est_accentue(mot)


def test_paires_3_formes_90_et_unicite():
    sel = n.selection_et_verification()
    mots = [x["mot"] for x in sel["mots_selectionnes"]]
    p3 = n.paires_3_formes(mots)
    assert len(p3) == 90
    assert len({e["q"] for e in p3}) == 90
    assert {e["regle"] for e in p3} == {"repete", "maj", "min"}
    par_q = {e["q"]: e["r"] for e in p3}
    assert par_q["Répète : Chaîne"] == "Chaîne"
    assert par_q["Mets en majuscules : Chaîne"] == "CHAÎNE"
    assert par_q["Mets en minuscules : Chaîne"] == "chaîne"
    assert par_q["Répète : Où"] == "Où"
    q8 = {e["q"] for e in n.paires_8_regles(mots)}
    assert len(q8) == 480
    assert q8.isdisjoint({e["q"] for e in p3})


def test_corpus_1354_controles_fuite_et_determinisme():
    base = n.lire_jsonl(CORPUS_N411)
    sel = n.selection_et_verification()
    mots = [x["mot"] for x in sel["mots_selectionnes"]]
    tenus = g.mots_uniques(n.n13.DATA_VAL)
    gen = n.generer_corpus_augmente(base, mots, tenus, 0)
    assert (gen["n_base"], gen["n_ajoute"], gen["n_ajoute_8_regles"],
            gen["n_ajoute_3_formes"], gen["n_total"]) == (784, 570, 480, 90, 1354)
    assert gen["augmente"][:784] == base
    assert len({e["q"] for e in gen["augmente"]}) == 1354
    for r, attendu in (("repete", 188), ("maj", 188), ("min", 188),
                       ("deux", 158), ("parentheses", 158), ("guillemets", 158),
                       ("crochets", 158), ("trois_fois", 158)):
        assert gen["par_regle"][r] == attendu
    assert gen["fuite"]["fuite"] is False
    assert gen["fuite"]["occurrences_train"] == 0
    e80, e160 = n.lire_jsonl(n.EVAL_E80), n.lire_jsonl(n.EVAL_E160)
    cf = n.controles_fuite(mots, tenus, base, e80, e160, gen["augmente"])
    assert cf["fuite"] is False
    assert cf["tenus_train_augmente"]["occurrences_train"] == 0
    assert cf["tenus_base_n411"]["total"] == 0
    assert cf["mots_selectionnes_base_n411"]["total"] == 0
    assert cf["mots_selectionnes_e80"]["total"] == 0
    assert cf["mots_selectionnes_e160"]["total"] == 0
    gen2 = n.generer_corpus_augmente(base, mots, tenus, 0)
    assert gen2["augmente"] == gen["augmente"]


def test_verdict_pre_enregistre_strict():
    base = {"exact_n": 0, "n": 80}

    def e80(k):
        return {"exact_n": k, "n": 80, "exact_pct": round(100.0 * k / 80, 2)}

    for k in (78, 79, 80):
        v = n.decider_verdict(e80(k), base, 0)
        assert v["code"] == "POSITIF_N4_18" and v["positif"] is True
        assert v["negatif_nomme"] is None
    for k in (64, 76, 77):
        v = n.decider_verdict(e80(k), base, 0)
        assert v["code"] == "NEGATIF_N4_18_BAISSE" and v["positif"] is False
        assert v["negatif_nomme"] == "NEGATIF_N4_18_BAISSE"
    v63 = n.decider_verdict(e80(63), base, 0)
    assert v63["code"] == "NEGATIF_N4_18_PORTE" and v63["positif"] is False
    assert n.decider_verdict(e80(78), base, 1)["code"] == "INVALIDE_FUITE"
    assert n.decider_verdict(e80(78), {"exact_n": 1, "n": 80}, 0)["code"] == \
        "INVALIDE_CONTROLE_BASE"
    assert n.decider_verdict(e80(78), base, 0, False)["code"] == "INVALIDE_SELECTION"
    assert n.decider_verdict(e80(78), base, 1)["positif"] is False


def test_rapport_json_strict_si_present():
    if not RAPPORT_JSON.exists():
        return

    def interdit(x):
        raise ValueError(f"constante JSON non stricte : {x}")

    r = json.loads(RAPPORT_JSON.read_text(encoding="utf-8"), parse_constant=interdit)
    assert r["ligne_roadmap"] == "N4"
    pre = r["pre_enregistrement"]
    assert pre["gele_avant_entrainement"] is True
    assert pre["seuils_inchanges"] is True
    assert pre["prereg_sha256_verifie_avant_train"] is True
    assert pre["horodatage_section_utc"] <= pre["debut_entrainement_utc"]
    assert pre["debut_entrainement_utc"] <= pre["fin_entrainement_utc"]
    assert PREREG.exists()
    assert hashlib.sha256(PREREG.read_bytes()).hexdigest() == pre["sha256"]
    assert r["corpus"]["n_total"] == 1354
    assert r["corpus"]["n_base"] == 784
    assert r["corpus"]["n_ajoute"] == 570
    assert r["corpus"]["n_ajoute_3_formes"] == 90
    assert r["resultats"]["base_q28_e80"]["exact_n"] == 0
    assert r["verdict"]["code"] in {
        "POSITIF_N4_18", "NEGATIF_N4_18_BAISSE", "NEGATIF_N4_18_PORTE"}
    assert r["verdict"]["base_exact_n"] == 0
    assert r["verdict"]["fuite_occurrences"] == 0
    assert r["comparaisons"]["n4_13_e80_exact_n"] == 78
    assert r["comparaisons"]["n4_16_e80_exact_n"] == 76
