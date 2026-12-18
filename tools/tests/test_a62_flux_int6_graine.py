"""Tests rapides (<30 s) de A6.2 — int4 G=32 à la graine réelle.

Couvre :
  * initialisation aléatoire de la politique linéaire : déterminisme par graine,
    variabilité entre graines, différence avec l'init zéro de a62, refus nommés ;
  * flux int4 G=32 du modèle local (727 920 o/jeton) ;
  * contrôles refus/JSON strict ;
  * CLI borné sur le petit modèle local (taille réduite, tmpdir, 3 graines).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import tools.a62_flux_int6_graine as g  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402


class TestEntrainementGraine(unittest.TestCase):
    def test_init_aleatoire_determinisme_et_variabilite(self) -> None:
        torch.manual_seed(123)
        X = torch.randn(32, 5, dtype=torch.float32)
        cibles = torch.softmax(torch.randn(32, 3, dtype=torch.float32), dim=-1)
        W1, b1 = g.entrainer_lineaire_graine(X, cibles, 1e-4, 25, 0.05, 7)
        W2, b2 = g.entrainer_lineaire_graine(X, cibles, 1e-4, 25, 0.05, 7)
        W3, b3 = g.entrainer_lineaire_graine(X, cibles, 1e-4, 25, 0.05, 8)
        self.assertTrue(torch.equal(W1, W2))
        self.assertTrue(torch.equal(b1, b2))
        self.assertGreater(float((W1 - W3).abs().max()), 0.0)
        self.assertTrue(torch.isfinite(W1).all())
        self.assertTrue(torch.isfinite(b1).all())
        # l'init aléatoire se distingue de l'init zéro de a62.entrainer_lineaire
        Wz, bz = a62.entrainer_lineaire(X, cibles, 1e-4, 25, 0.05, 7)
        self.assertGreater(float((W1 - Wz).abs().max()), 0.0)
        self.assertGreater(float((b1 - bz).abs().max()), 0.0)

    def test_refus_hors_plan(self) -> None:
        X = torch.randn(8, 3)
        cibles = torch.softmax(torch.randn(8, 2), dim=-1)
        with self.assertRaises(g.RefusGraine) as cm:
            g.entrainer_lineaire_graine(X, cibles, 1e-4, 0, 0.05, 0)
        self.assertEqual(cm.exception.code, "HYPERPARAM_INVALIDE")
        with self.assertRaises(g.RefusGraine) as cm:
            g.entrainer_lineaire_graine(X, cibles, 1e-4, 5, 0.05, 0, -0.01)
        self.assertEqual(cm.exception.code, "INIT_INVALIDE")
        with self.assertRaises(g.RefusGraine) as cm:
            g.valider_seeds([0, 0])
        self.assertEqual(cm.exception.code, "SEEDS_DUPLIQUES")
        with self.assertRaises(g.RefusGraine) as cm:
            g.valider_seeds([])
        self.assertEqual(cm.exception.code, "SEEDS_VIDES")
        with self.assertRaises(g.RefusGraine) as cm:
            g.valider_seeds([True])
        self.assertEqual(cm.exception.code, "SEED_INVALIDE")

    def test_pre_enregistrement_et_controles(self) -> None:
        pre = g.pre_enregistrement((0, 1, 2))
        self.assertEqual(pre["seuil_flux_octets_par_jeton"], 931_737.6)
        self.assertEqual(pre["seuil_relatif_qualite"], 0.01)
        self.assertEqual(pre["graines_prevues"], [0, 1, 2])
        self.assertIn("3/3", pre["positif_si"])
        refus = g.controler_refus()
        self.assertTrue(refus["tous_nommes"])
        codes = {v["code"] for v in refus["refus"].values()}
        for attendu in ("SEEDS_VIDES", "SEEDS_DUPLIQUES", "SEED_INVALIDE",
                        "INIT_INVALIDE", "TAILLE_NON_MULTIPLE_SEQ",
                        "TAILLE_INVALIDE", "HYPERPARAM_INVALIDE"):
            self.assertIn(attendu, codes)
        strict = g.controler_json_strict()
        self.assertTrue(strict["nan_rejete"])
        self.assertTrue(strict["inf_rejete"])
        self.assertTrue(strict["serialisation_stricte"])


class TestFluxEtCli(unittest.TestCase):
    def test_flux_int4_g32_modele_reel(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        if not modele.exists():
            self.skipTest("base-propre.drvm absent")
        m = a62.ModeleDRVM.charger(modele, device="cpu", verifier=False)
        fx = g.flux_int4_g32(m)
        self.assertEqual(fx["octets_experts_par_jeton"], 727_920)
        self.assertEqual(fx["reduction_flux_vs_top2_f32"], 12.8)
        self.assertEqual(fx["reduction_flux_vs_dense_f32"], 51.2)

    def test_cli_mesure_bornee_tmpdir(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        corpus = RACINE / "data/corpus_en_val.txt"
        if not modele.exists() or not corpus.exists():
            self.skipTest("modèle ou corpus absents")
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "a6.2-int4-graine-reelle.json"
            cmd = [
                sys.executable, str(RACINE / "tools/a62_flux_int6_graine.py"),
                "--mesure", "--json", str(out),
                "--n-train", "128", "--n-dev", "64", "--n-test", "64",
                "--seq", "64", "--epochs", "10",
            ]
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            texte = out.read_text(encoding="utf-8")
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)
            data = json.loads(texte)
            self.assertEqual(data["schema"], "drave.a6.2-int4-graine-reelle")
            self.assertEqual(data["version"], 1)
            self.assertEqual(data["ligne"], "A6.2")
            res = data["resultats_par_graine"]
            self.assertEqual([x["seed"] for x in res], [0, 1, 2])
            for x in res:
                self.assertEqual(x["flux_int4_g32_par_jeton"], 727_920)
                self.assertTrue(x["porte_flux_div10_vs_top2_f32"])
                self.assertEqual(
                    x["porte_atteinte_qualite_et_flux"],
                    bool(x["qualite_int4_ok_vs_f32_meme_seed"]
                         and x["porte_flux_div10_vs_top2_f32"]))
                self.assertEqual(
                    x["qualite_int4_ok_vs_f32_meme_seed"],
                    bool(x["ppl_test_int4_g32"]
                         <= x["seuil_qualite_1_01_f32_meme_seed"] + 1e-9))
                self.assertEqual(
                    x["seuil_qualite_1_01_f32_meme_seed"],
                    round(x["ppl_test_f32"] * 1.01, 6))
                self.assertGreater(x["fidelite_test_top1"]["exactitude_top1"], 0.0)
            c = data["controles"]
            self.assertEqual(c["split"]["fuite_octets"], 0)
            self.assertTrue(c["determinisme"]["deterministe"])
            self.assertEqual(c["determinisme"]["ecart_max_poids"], 0.0)
            self.assertEqual(c["determinisme"]["ecart_ppl_f32"], 0.0)
            self.assertTrue(c["modele_original_intact"])
            self.assertTrue(c["refus"]["tous_nommes"])
            self.assertTrue(all(c["json_strict"].values()))
            self.assertTrue(c["mesure_sur_taille_reduite"])
            self.assertEqual(c["flux_int4_g32"]["octets_experts_par_jeton"],
                             727_920)
            self.assertTrue(c["flux_int4_g32"]["flux_conforme_attendu"])
            self.assertTrue(
                c["controle_negatif_int2_g32"]["chute_confirmee_toutes_graines"])
            self.assertTrue(
                c["controle_negatif_etiquettes_permutees"]["echec_confirme"])
            synthese = data["synthese"]
            attendu = [x["seed"] for x in res
                       if x["porte_atteinte_qualite_et_flux"]]
            self.assertEqual(synthese["graines_porte_atteinte"], attendu)
            self.assertEqual(synthese["taux_reussite"], f"{len(attendu)}/3")
            self.assertTrue(synthese["verdict_nomme"].startswith(
                "POSITIF_GRAINE_" if len(attendu) == 3 else "NEGATIF_"))
            self.assertEqual(
                synthese["variabilite_graine"]["graines_poids_distincts"], 3)
            self.assertTrue(
                synthese["variabilite_graine"]["init_aleatoire_non_nulle"])


if __name__ == "__main__":
    unittest.main()
