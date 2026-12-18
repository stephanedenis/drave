#!/usr/bin/env python3
"""Tests de N4.16 : `tools/n4_diacritiques2.py`."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import generer_consignes_couverture as g  # noqa: E402
from tools import n4_diacritiques as n13  # noqa: E402
from tools import n4_diacritiques2 as n  # noqa: E402

CORPUS_FR = RACINE / "data" / "corpus_fr_train.txt"
CORPUS_N411 = RACINE / "work" / "n4-couverture" / "corpus_train_couverture.jsonl"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-16-diacritiques-ile.json"
PREREG = RACINE / "work" / "n4-diacritiques2" / "preregistrement.md"


def test_selection_deterministe_accents_et_ile():
    texte = CORPUS_FR.read_text(encoding="utf-8")
    vus = n.mots_vus()
    tenus = n.mots_tenus()
    n413 = list(n.MOTS_N413)
    m1 = n.selectionner_mots(texte, vus, tenus, n413, n.N_MOTS)
    m2 = n.selectionner_mots(texte, vus, tenus, n413, n.N_MOTS)
    assert m1 == m2
    assert len(m1) == 30 and len(set(m1)) == 30
    assert all(n.est_accentue(m) for m in m1)
    verif = n.verifier_selection(m1, texte, vus, tenus, n413, n.N_MOTS)
    assert verif["conforme"] is True
    assert verif["accents_requis_couverts"] is True
    for a in n.ACCENTS_REQUIS:
        assert verif["couverture_accents"][a] >= 1
    assert verif["nb_mots_avec_ile"] >= 3
    assert sum("î" in m for m in m1) >= 3
    assert verif["aucun_vu"] and verif["aucun_tenu"] and verif["aucun_n413"]
    assert verif["mots_contenant_un_tenu"] == []
    assert verif["mots_sous_chaine_d_un_tenu"] == []
    assert verif["mots_en_relation_avec_n413"] == []
    assert verif["mots_len_2_exception"] == ["où"]
    assert verif["exception_len_2_valide"] is True
    sel = n.selection_et_verification()
    assert [x["mot"] for x in sel["mots_selectionnes"]] == m1
    assert sel["verification"]["conforme"] is True


def test_exclusion_sous_chaines_tenus_et_n413():
    vus, tenus, n413 = {"étoile"}, {"forêt", "île", "tour"}, {"mesuré", "tête"}
    assert n.mot_exclu("forêt", vus, tenus, n413)
    assert n.mot_exclu("forêts", vus, tenus, n413)
    assert n.mot_exclu("îles", vus, tenus, n413)
    assert n.mot_exclu("tournée", vus, tenus, n413)
    assert n.mot_exclu("mesurée", vus, tenus, n413)
    assert n.mot_exclu("têtes", vus, tenus, n413)
    assert n.mot_exclu("étoile", vus, tenus, n413)
    assert not n.mot_exclu("vérifié", vus, tenus, n413)
    for interdit in ("forêt", "forêts", "mégaforêt", "île", "îles", "tour",
                     "tournée", "contour", "étoile", "mesurée", "têtes"):
        assert not n.est_candidat(interdit, vus, tenus, n413)
    for autorise in ("vérifié", "règle", "entraînement", "où"):
        assert n.est_candidat(autorise, vus, tenus, n413)
    texte = "mesurée vérifié règle entraînement"
    mauvais = n.verifier_selection(["mesurée", "vérifié"], texte,
                                   sorted(vus), sorted(tenus), sorted(n413), 2)
    assert mauvais["conforme"] is False
    assert "mesurée" in mauvais["mots_en_relation_avec_n413"]
    mauvais2 = n.verifier_selection(["règle", "ünic"], texte,
                                    sorted(vus), sorted(tenus), sorted(n413), 2)
    assert mauvais2["conforme"] is False


def test_paires_accentuees_et_transformations():
    mots = ["vérifié", "chaîne", "où"]
    p1 = n.paires_accentuees(mots, 0)
    p2 = n.paires_accentuees(mots, 0)
    p3 = n.paires_accentuees(mots, 1)
    assert p1 == p2
    assert len(p1) == 8 * 3 * 2 == 48
    assert len({e["q"] for e in p1}) == 48
    assert p1 != p3
    cle = lambda es: sorted(json.dumps(e, ensure_ascii=False, sort_keys=True) for e in es)
    assert cle(p1) == cle(p3)
    for regle in g.LIBELLES:
        assert sum(1 for e in p1 if e["regle"] == regle) == 6
    par_q = {e["q"]: e["r"] for e in p1}
    assert par_q["Répète : où"] == "où"
    assert par_q["Mets en majuscules : chaîne"] == "CHAÎNE"
    assert par_q["Mets en minuscules : CHAÎNE"] == "chaîne"
    assert par_q["Écris trois fois : vérifié"] == "vérifié vérifié vérifié"
    assert par_q["Mets entre guillemets : où"] == "« où »"


def test_corpus_augmente_1264_et_controles_fuite():
    base = n.lire_jsonl(CORPUS_N411)
    assert len(base) == 784
    sel = n.selection_et_verification()
    mots = [x["mot"] for x in sel["mots_selectionnes"]]
    tenus = g.mots_uniques(n.DATA_VAL)
    gen = n.generer_corpus_augmente(base, mots, tenus, 0)
    assert (gen["n_base"], gen["n_ajoute"], gen["n_total"]) == (784, 480, 1264)
    assert gen["augmente"][:784] == base
    assert all(v == 158 for v in gen["par_regle"].values())
    assert len({e["q"] for e in gen["augmente"]}) == 1264
    assert gen["fuite"]["fuite"] is False
    assert gen["fuite"]["occurrences_train"] == 0
    e80 = n.lire_jsonl(n.EVAL_E80)
    e160 = n.lire_jsonl(n.EVAL_E160)
    cf = n.controles_fuite(mots, tenus, base, e80, e160, gen["augmente"])
    assert cf["fuite"] is False
    assert cf["tenus_train_augmente"]["occurrences_train"] == 0
    assert cf["tenus_base_n411"]["total"] == 0
    assert cf["mots_selectionnes_base_n411"]["total"] == 0
    assert cf["mots_selectionnes_e80"]["total"] == 0
    assert cf["mots_selectionnes_e160"]["total"] == 0
    assert (cf["base_n"], cf["e80_n"], cf["e160_n"]) == (784, 80, 160)
    gen2 = n.generer_corpus_augmente(base, mots, tenus, 0)
    assert gen2["augmente"] == gen["augmente"]
    with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
        for d in (d1, d2):
            n.ecrire_jsonl(gen["augmente"], pathlib.Path(d) / "c.jsonl")
            n.ecrire_jsonl(gen["ajoute"], pathlib.Path(d) / "a.jsonl")
        assert (pathlib.Path(d1) / "c.jsonl").read_bytes() == \
               (pathlib.Path(d2) / "c.jsonl").read_bytes()
        assert len((pathlib.Path(d1) / "c.jsonl").read_text().splitlines()) == 1264
        assert len((pathlib.Path(d1) / "a.jsonl").read_text().splitlines()) == 480


def test_verdict_pre_enregistre_strict():
    base = {"exact_n": 0, "n": 80}

    def e80(k):
        return {"exact_n": k, "n": 80, "exact_pct": round(100.0 * k / 80, 2)}

    pos = n.decider_verdict(e80(78), base, 0)
    assert pos["code"] == "POSITIF_N4_16" and pos["positif"] is True
    assert pos["negatif_nomme"] is None
    pos2 = n.decider_verdict(e80(80), base, 0)
    assert pos2["code"] == "POSITIF_N4_16" and pos2["positif"] is True
    baisse = n.decider_verdict(e80(77), base, 0)
    assert baisse["code"] == "NEGATIF_N4_16_BAISSE" and baisse["positif"] is False
    assert baisse["negatif_nomme"] == "NEGATIF_N4_16_BAISSE"
    porte = n.decider_verdict(e80(63), base, 0)
    assert porte["code"] == "NEGATIF_N4_16_PORTE" and porte["positif"] is False
    assert n.decider_verdict(e80(64), base, 0)["code"] == "NEGATIF_N4_16_BAISSE"
    inv_base = n.decider_verdict(e80(80), {"exact_n": 1, "n": 80}, 0)
    assert inv_base["code"] == "INVALIDE_CONTROLE_BASE"
    inv_fuite = n.decider_verdict(e80(80), base, 1)
    assert inv_fuite["code"] == "INVALIDE_FUITE" and inv_fuite["positif"] is False
    inv_sel = n.decider_verdict(e80(80), base, 0, selection_conforme=False)
    assert inv_sel["code"] == "INVALIDE_SELECTION"
    assert n.decider_verdict(e80(78), base, 1)["positif"] is False


def test_resumer_eval_par_regle():
    res = {"jeux": {"j": {"n": 3, "exact_n": 1, "prefixe_n": 2, "exact": "1/3",
                            "prefixe": "2/3", "details": [
        {"q": "Répète : forêt", "attendu": "forêt", "obtenu": "forêt",
         "prefixe": True, "exact": True},
        {"q": "Répète : désert", "attendu": "désert", "obtenu": "désert!",
         "prefixe": True, "exact": False},
        {"q": "Mets en majuscules : île", "attendu": "ÎLE", "obtenu": "ÉSLE",
         "prefixe": False, "exact": False},
    ]}}}
    r = n.resumer_eval(res, "j")
    assert r["n"] == 3 and r["exact_n"] == 1 and r["prefixe_n"] == 2
    assert r["par_regle"]["repete"]["exact_n"] == 1
    assert r["par_regle"]["maj"]["exact_n"] == 0
    assert len(r["echecs"]) == 2 and r["echecs"][1]["regle"] == "maj"


def test_rapport_json_strict_si_present():
    if not RAPPORT_JSON.exists():
        return

    def interdit(x):
        raise ValueError(f"constante JSON non stricte : {x}")

    r = json.loads(RAPPORT_JSON.read_text(encoding="utf-8"), parse_constant=interdit)
    assert r["ligne_roadmap"] == "N4"
    prereg = r["pre_enregistrement"]
    assert prereg["gele_avant_entrainement"] is True
    assert prereg["seuils_inchanges"] is True
    assert prereg["prereg_sha256_verifie_avant_train"] is True
    assert prereg["horodatage_section_utc"] <= prereg["debut_entrainement_utc"]
    assert prereg["debut_entrainement_utc"] <= prereg["fin_entrainement_utc"]
    assert PREREG.exists()
    assert hashlib.sha256(PREREG.read_bytes()).hexdigest() == prereg["sha256"]
    sel = r["selection"]
    assert sel["verification"]["conforme"] is True
    assert len(sel["mots_selectionnes"]) == 30
    assert all(n.est_accentue(x["mot"]) for x in sel["mots_selectionnes"])
    assert sel["verification"]["nb_mots_avec_ile"] >= 3
    assert sel["verification"]["accents_requis_couverts"] is True
    for a in n.ACCENTS_REQUIS:
        assert sel["verification"]["couverture_accents"][a] >= 1
    corpus = r["corpus"]
    assert (corpus["n_base"], corpus["n_ajoute"], corpus["n_total"]) == (784, 480, 1264)
    cf = corpus["controles_fuite"]
    assert cf["fuite"] is False
    assert cf["tenus_train_augmente"]["occurrences_train"] == 0
    assert cf["tenus_base_n411"]["total"] == 0
    assert cf["mots_selectionnes_base_n411"]["total"] == 0
    assert cf["mots_selectionnes_e80"]["total"] == 0
    assert cf["mots_selectionnes_e160"]["total"] == 0
    assert (cf["base_n"], cf["e80_n"], cf["e160_n"]) == (784, 80, 160)
    base = r["resultats"]["base_q28_e80"]
    e80 = r["resultats"]["e80"]
    e160 = r["resultats"]["e160"]
    assert base["n"] == 80 and base["exact_n"] == 0
    assert e80["n"] == 80
    assert len(e80["echecs"]) == 80 - e80["exact_n"]
    assert list(e80["par_regle"]) == list(g.LIBELLES)
    assert all(v["n"] == 10 for v in e80["par_regle"].values())
    assert sum(v["exact_n"] for v in e80["par_regle"].values()) == e80["exact_n"]
    assert e160["n"] == 160
    assert all(v["n"] == 20 for v in e160["par_regle"].values())
    assert sum(v["exact_n"] for v in e160["par_regle"].values()) == e160["exact_n"]
    v = r["verdict"]
    assert v["exact_n"] == e80["exact_n"]
    if e80["exact_n"] < 64:
        attendu = "NEGATIF_N4_16_PORTE"
    elif e80["exact_n"] < 78:
        attendu = "NEGATIF_N4_16_BAISSE"
    else:
        attendu = "POSITIF_N4_16"
    assert v["code"] == attendu
    assert v["positif"] is (attendu == "POSITIF_N4_16")
    assert any("sur-ajustement" in x for x in r["limites"])
    assert any("80 paires" in x for x in r["limites"])
    assert any("seed" in x for x in r["limites"])


def main():
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
    print(f"{len(tests)} tests OK")


if __name__ == "__main__":
    main()
