#!/usr/bin/env python3
"""Tests de N4.13 : `tools/n4_diacritiques.py`."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import generer_consignes_couverture as g  # noqa: E402
from tools import n4_diacritiques as n  # noqa: E402

DATA_TRAIN = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL = RACINE / "data" / "consignes_val.jsonl"
CORPUS_FR = RACINE / "data" / "corpus_fr_train.txt"
CORPUS_N411 = RACINE / "work" / "n4-couverture" / "corpus_train_couverture.jsonl"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-13-diacritiques.json"
PREREG = RACINE / "work" / "n4-diacritiques" / "preregistrement.md"


def test_selection_deterministe_et_conforme():
    texte = CORPUS_FR.read_text(encoding="utf-8")
    vus = g.mots_uniques(DATA_TRAIN)
    tenus = g.mots_uniques(DATA_VAL)
    m1 = n.selectionner_mots(texte, vus, tenus, n.N_MOTS)
    m2 = n.selectionner_mots(texte, vus, tenus, n.N_MOTS)
    assert m1 == m2
    assert len(m1) == 30
    assert len(set(m1)) == 30
    assert all(n.est_accentue(m) for m in m1)
    assert m1[0] == "même"
    verif = n.verifier_selection(m1, texte, vus, tenus, n.N_MOTS)
    assert verif["conforme"] is True
    assert verif["aucun_vu"] and verif["aucun_tenu"]
    assert verif["mots_contenant_un_tenu"] == []
    assert verif["mots_sous_chaine_d_un_tenu"] == []
    sel = n.selection_et_verification()
    assert [x["mot"] for x in sel["mots_selectionnes"]] == m1


def test_exclusion_sous_chaines_mots_tenus():
    vus, tenus = {"étoile"}, {"forêt", "île", "tour"}
    assert n.mot_exclu("forêt", vus, tenus)
    assert n.mot_exclu("forêts", vus, tenus)
    assert n.mot_exclu("mégaforêt", vus, tenus)
    assert n.mot_exclu("îles", vus, tenus)
    assert n.mot_exclu("tournée", vus, tenus)
    assert n.mot_exclu("tou", vus, tenus)  # sous-chaîne d'un mot tenu
    assert n.mot_exclu("étoile", vus, tenus)
    assert not n.mot_exclu("même", vus, tenus)
    texte = ("forêt forêts forêtîle mégaforêt île îles tour tournée contour étoile "
             "même même modèle nœud déjà été")
    mots = n.selectionner_mots(texte, sorted(vus), sorted(tenus), 10)
    for interdit in ("forêt", "forêts", "forêtîle", "mégaforêt", "île", "îles",
                     "tour", "tournée", "contour", "étoile", "tou"):
        assert interdit not in mots
    assert "même" in mots and "modèle" in mots and "nœud" in mots
    mauvais = n.verifier_selection(["forêt", "même"], texte, sorted(vus),
                                   sorted(tenus), 2)
    assert mauvais["conforme"] is False
    assert "forêt" in mauvais["mots_contenant_un_tenu"]


def test_paires_accentuees_et_transformations():
    mots = ["même", "modèle", "nœud"]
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
    assert par_q["Mets en majuscules : même"] == "MÊME"
    assert par_q["Mets en minuscules : MÊME"] == "même"
    assert par_q["Écris trois fois : nœud"] == "nœud nœud nœud"
    assert par_q["Mets entre guillemets : modèle"] == "« modèle »"
    assert par_q["Mets entre parenthèses : MODÈLE"] == "(MODÈLE)"


def test_corpus_augmente_1264_et_fuite():
    base = n.lire_jsonl(CORPUS_N411)
    assert len(base) == 784
    sel = n.selection_et_verification()
    mots = [x["mot"] for x in sel["mots_selectionnes"]]
    tenus = g.mots_uniques(DATA_VAL)
    gen = n.generer_corpus_augmente(base, mots, tenus, 0)
    assert gen["n_base"] == 784
    assert gen["n_ajoute"] == 480
    assert gen["n_total"] == 1264
    assert gen["augmente"][:784] == base
    assert all(v == 158 for v in gen["par_regle"].values())
    assert sum(gen["par_regle"].values()) == 1264
    assert len({e["q"] for e in gen["augmente"]}) == 1264
    assert gen["fuite"]["fuite"] is False
    assert gen["fuite"]["occurrences_train"] == 0
    texte = " ".join(e["q"] + " " + e["r"] for e in gen["augmente"]).casefold()
    for t in tenus:
        assert t.casefold() not in texte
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

    pos = n.decider_verdict(e80(74), base, 0)
    assert pos["code"] == "POSITIF_N4_13" and pos["positif"] is True
    assert pos["negatif_nomme"] is None
    neg73 = n.decider_verdict(e80(73), base, 0)
    assert neg73["code"] == "NEGATIF_N4_13" and neg73["positif"] is False
    assert neg73["negatif_nomme"] == "NEGATIF_N4_13"
    neg72 = n.decider_verdict(e80(72), base, 0)
    assert neg72["code"] == "NEGATIF_N4_13" and neg72["positif"] is False
    inv_base = n.decider_verdict(e80(80), {"exact_n": 1, "n": 80}, 0)
    assert inv_base["code"] == "INVALIDE_CONTROLE_BASE" and inv_base["positif"] is False
    inv_fuite = n.decider_verdict(e80(80), base, 1)
    assert inv_fuite["code"] == "INVALIDE_FUITE" and inv_fuite["positif"] is False
    assert n.decider_verdict(e80(74), base, 1)["positif"] is False


def test_resumer_eval_par_regle():
    res = {"jeux": {"j": {"n": 3, "exact_n": 1, "prefixe_n": 2, "exact": "1/3",
                            "prefixe": "2/3", "details": [
        {"q": "Répète : forêt", "attendu": "forêt", "obtenu": "forêt",
         "prefixe": True, "exact": True},
        {"q": "Répète : désert", "attendu": "désert", "obtenu": "désert!", "prefixe": True,
         "exact": False},
        {"q": "Mets en majuscules : île", "attendu": "ÎLE", "obtenu": "ÉSLE",
         "prefixe": False, "exact": False},
    ]}}}
    r = n.resumer_eval(res, "j")
    assert r["n"] == 3 and r["exact_n"] == 1 and r["prefixe_n"] == 2
    assert r["par_regle"]["repete"]["exact_n"] == 1
    assert r["par_regle"]["repete"]["n"] == 2
    assert r["par_regle"]["maj"]["exact_n"] == 0 and r["par_regle"]["maj"]["n"] == 1
    assert len(r["echecs"]) == 2
    assert r["echecs"][1]["regle"] == "maj"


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
    corpus = r["corpus"]
    assert (corpus["n_base"], corpus["n_ajoute"], corpus["n_total"]) == (784, 480, 1264)
    assert corpus["fuite"]["fuite"] is False
    assert corpus["fuite"]["occurrences_train"] == 0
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
    assert list(e160["par_regle"]) == list(g.LIBELLES)
    assert all(v["n"] == 20 for v in e160["par_regle"].values())
    assert sum(v["exact_n"] for v in e160["par_regle"].values()) == e160["exact_n"]
    v = r["verdict"]
    assert v["exact_n"] == e80["exact_n"]
    attendu = "POSITIF_N4_13" if e80["exact_n"] > 73 else "NEGATIF_N4_13"
    assert v["code"] == attendu
    assert v["positif"] is (attendu == "POSITIF_N4_13")


def main():
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
    print(f"{len(tests)} tests OK")


if __name__ == "__main__":
    main()
