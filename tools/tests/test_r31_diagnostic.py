"""Test léger de tools/r31_diagnostic.py (unitaire synthétique + intégration réelle)."""
from __future__ import annotations

import importlib.util
import json
import pathlib

import pytest

TOOLS = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("r31_diagnostic", TOOLS / "r31_diagnostic.py")
diag = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(diag)


def _ex(tache: str, entree: str, sortie: str, **kw) -> dict:
    base = {
        "id": kw.get("id", f"d-{tache}"), "tache": tache,
        "instruction": "Instruction.", "entree": entree, "sortie": sortie,
        "citation": kw.get("citation", "aucune"), "question": kw.get("question", "Q ?"),
        "doc_id": kw.get("doc_id", "docX"), "code_attendu": kw.get("code_attendu"),
        "section_fait": 1, "controle_negatif": kw.get("controle_negatif"),
        "code_cible": kw.get("code_cible"),
    }
    return base


def test_extraire_gist_et_longueurs():
    ex = _ex("repondre", "Gist :\n\nSection 2. Le sceau de la maison A porte le code AB-123.\n\nQuestion : Q ?",
             "Le sceau de la maison A porte le code AB-123. (section 2)")
    assert "AB-123" in diag.extraire_gist(ex["entree"])
    assert "Question" not in diag.extraire_gist(ex["entree"])
    assert len(diag.prompt_octets(ex)) == len(("Q: Instruction.\n" + ex["entree"] + "\nR:").encode())
    assert len(diag.cible_octets(ex)) == len((" " + ex["sortie"] + "\n").encode())
    assert diag.premier_code("code ZZ310 puis AB-123") == "AB-123"
    assert diag.normaliser_question("Quel code pour la maison Dorval à la section 7 ?") == \
        "Quel code pour la maison H à la section N ?"


def test_classement_echecs_synthetiques():
    ex_res = _ex("resumer", "Gist :\n\nSection 1. x", "y" * 102)
    e = {"tache": "resumer", "nb_octets": 96, "arret_newline": False, "format": False,
         "contenu": False, "citation": False, "refus_inconnu": False, "obtenu": "y" * 96}
    assert diag.classer_echec_test(e, ex_res, 96) == "troncature_generation"

    gist = "Gist :\n\nSection 1. Le sceau de la maison A porte le code AB-123.\n\nQuestion : Q ?"
    ex_ext = _ex("extraire", gist, "Le sceau de la maison A porte le code AB-123.", citation="(section 1)")
    e2 = {"tache": "extraire", "nb_octets": 52, "arret_newline": True, "format": False,
          "contenu": False, "citation": False, "refus_inconnu": False,
          "obtenu": "Le sceau de la maison A porte le code CD-999."}
    assert diag.classer_echec_test(e2, ex_ext, 96) == "span_hors_contexte"

    ex_rep = _ex("repondre", gist, "Le sceau de la maison A porte le code AB-123. (section 1)",
                 citation="(section 1)", code_attendu="AB-123")
    e3 = {"tache": "repondre", "nb_octets": 62, "arret_newline": True, "format": True,
          "contenu": False, "citation": False, "refus_inconnu": False,
          "obtenu": "Le sceau de la maison A porte le code CD-999. (section 2)"}
    assert diag.classer_echec_test(e3, ex_rep, 96) == "contenu"
    e4 = dict(e3, contenu=True, citation=False)
    assert diag.classer_echec_test(e4, ex_rep, 96) == "citation_seule"

    ex_ctrl = _ex("repondre", gist, "inconnu", controle_negatif="wrong_gist", code_cible="AB-123")
    e5 = {"tache": "repondre", "nb_octets": 62, "arret_newline": True, "format": True,
          "contenu": False, "citation": False, "refus_inconnu": False,
          "obtenu": "Le sceau de la maison A porte le code AB-123. (section 1)"}
    assert diag.classer_echec_test(e5, ex_ctrl, 96) == "controle_non_inconnu"
    e6 = dict(e5, format=False)
    assert diag.classer_echec_test(e6, ex_ctrl, 96) == "format_controle"


def test_ecrire_json_strict_rejette_nan(tmp_path):
    with pytest.raises(ValueError):
        diag.ecrire_json_strict(tmp_path / "x.json", {"x": float("nan")})


def test_integration_donnees_reelles(tmp_path):
    pj, pm = tmp_path / "diag.json", tmp_path / "diag.md"
    args = ["--sortie-json", str(pj), "--sortie-md", str(pm)]
    assert diag.main(args) == 0
    d = json.loads(pj.read_text(encoding="utf-8"), parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    assert d["schema"] == "drave.r31-diagnostic"
    rg = d["faits_verifies"]["rapports_par_graine"]
    assert rg["1"]["test"]["exactitude"]["ok"] == 8 and rg["1"]["controles"]["exactitude"]["ok"] == 62
    assert rg["2"]["test"]["exactitude"]["ok"] == 8 and rg["2"]["controles"]["exactitude"]["ok"] == 70
    assert rg["1"]["controles"]["code_cible_emis"] == 3 and rg["2"]["controles"]["code_cible_emis"] == 1
    assert d["faits_verifies"]["donnees_courtes"]["resumer_cible_octets"]["n_gt_max_octets_96"] == 36
    assert d["faits_verifies"]["donnees_courtes"]["longueurs"]["train"]["troncatures_prompt_plus_cible"]["n"] == 10
    cas = d["faits_verifies"]["cas_controles_persistants"]
    assert cas["doc012-neg-wrong-gist"]["sorties_par_graine"]["1"] == cas["doc012-neg-wrong-gist"]["sorties_par_graine"]["2"]
    assert "TG-967" in cas["doc012-neg-wrong-gist"]["sorties_par_graine"]["2"]
    assert "LE-633" in cas["doc030-neg-wrong-gist"]["sorties_par_graine"]["2"]
    assert "LA-306" in cas["doc030-neg-wrong-gist"]["sorties_par_graine"]["1"]
    assert len(d["hypotheses"]) == 3 and [h["rang"] for h in d["hypotheses"]] == [1, 2, 3]
    assert len(d["recommandation_relance"]["etapes"]) == 3
    assert len(d["tableau_echecs"]) == 44
    lignes = pm.read_text(encoding="utf-8").splitlines()
    assert len(lignes) >= 10
    for mot in ("**Chiffre**", "**Mesure**", "**Dispositif**", "**Contrôle négatif**",
                "**Ce qui pourrait le rendre faux**"):
        assert any(mot in l for l in lignes[:10]), mot
    assert sum("**Chiffre**" in l for l in lignes[:10]) == 1
