#!/usr/bin/env python3
"""test_proxy_v14.py — N6.6f/v14 pièce 4 : proxy bout-en-bout états → chef → calibration.

Verrouille :
  1. chargement sha256 vérifié des états, du chef sérialisé (numpy seul) et du lexique ;
     articles `_fra.txt` lignes 1–3 identiques à `articles_propres.jsonl` ;
  2. prédictions chef : 5 folds appliqués, moyenne normalisée, non triviales, déterministes ;
  3. tête de calibration : degrés normalisés, couverture/inconnu, confiance, statut Ł3 à
     τ=0,01, sur les mêmes mots ; chef vs lexique (31/11/0 vs 33/9/0, divergence №) ;
  4. paires alignées (53, 47 mots uniques) : corrélations, confiance, statut Ł3, MRR ;
  5. honnêteté : chef sous le lexique, non intégré, écart nommé ;
  6. contrôles négatifs : poids permutés/aléatoires non triviaux, texte mélangé → couverture
     0/inconnu 1, sha256 altéré refusé, déterminisme, JSON strict ;
  7. refus nommés et livrables (JSON + fiche + npz de travail).
"""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest
import subprocess

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import calibration_v14 as calib  # noqa: E402
from tools import chef_v14_serialiser as ser  # noqa: E402
from tools import proxy_v14 as proxy  # noqa: E402

JSON_DELIVRABLE = RACINE / "reports/proxy-v14-chef.json"
RAPPORT = RACINE / "reports/rapport-proxy-v14-chef.md"
WORK = RACINE / "work/proxy-v14"


class TestProxyV14(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory(prefix="proxy-v14-test-")
        cls.tmp = pathlib.Path(cls._tmp.name)
        cls.res = proxy.executer_mesure(json_path=cls.tmp / "out.json",
                                        work_dir=cls.tmp / "work")
        cls.entrees = proxy.charger_entrees()
        cls.etats = cls.entrees["etats"]
        cls.chef = cls.entrees["chef"]
        cls.instrument = cls.entrees["instrument"]
        cls.preds, cls.par_fold = proxy.predire_chef(cls.chef, cls.etats["X"])

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    # ---------------------------------------------------------------- chargements

    def test_chargements_et_sha(self):
        self.assertEqual(self.etats["X"].shape, (150, 384))
        self.assertTrue(self.chef["sha256"])
        self.assertEqual(self.chef["sha256"], self.chef["meta"]["sha256"])
        self.assertTrue(self.instrument["sha256_verifie"])
        self.assertEqual(len(self.instrument["lexique"]), 22999)
        self.assertTrue(self.entrees["corpus"]["identique_articles_propres_jsonl"])
        self.assertEqual(self.entrees["corpus"]["sha256_source"],
                         proxy.sha256_fichier(proxy.TXT_DUDH))
        self.assertEqual(len(self.entrees["articles"]), 3)

    def test_statut_meta_honnete(self):
        meta = self.chef["meta"]
        self.assertTrue(meta["sous_lexique"])
        self.assertFalse(meta["integre"])
        self.assertTrue(self.res["sous_lexique"])
        self.assertFalse(self.res["integre"])
        self.assertIn("sous le lexique", self.res["verdict"]["chiffre"])
        self.assertIn("non intégré", self.res["verdict"]["chiffre"])

    # ---------------------------------------------------------------- prédictions

    def test_predictions_chef_5_folds(self):
        self.assertEqual(self.par_fold.shape, (5, 150, 14))
        self.assertEqual(self.preds.shape, (150, 14))
        self.assertTrue(np.all(np.isfinite(self.preds)))
        self.assertTrue(np.all(self.preds >= 0.0))
        self.assertTrue(np.allclose(self.preds.sum(axis=1), 1.0, atol=1e-12))
        # moyenne des 5 folds normalisés, renormalisée
        manuel = self.par_fold.mean(axis=0)
        manuel = manuel / manuel.sum(axis=1, keepdims=True)
        self.assertTrue(np.allclose(self.preds, manuel, atol=1e-12))
        self.assertGreaterEqual(int((self.preds > 0).sum(axis=1).min()), 2)
        self.assertGreater(float(np.mean(np.std(self.preds, axis=0))), 1e-4)

    def test_predictions_deterministes(self):
        p2, f2 = proxy.predire_chef(self.chef, self.etats["X"])
        self.assertTrue(np.array_equal(self.preds, p2))
        self.assertTrue(np.array_equal(self.par_fold, f2))
        self.assertEqual(self.res["predictions_chef"]["sha256_moyenne"],
                         proxy.sha256_octets(np.ascontiguousarray(self.preds).tobytes()))
        self.assertEqual(self.res["controles_negatifs"]["determinisme"]["sha256_run1"],
                         self.res["controles_negatifs"]["determinisme"]["sha256_run2"])

    # ---------------------------------------------------------------- calibration

    def test_calibration_tete_et_memes_mots(self):
        arts = self.res["calibration"]["articles"]
        self.assertEqual(sorted(arts), ["1", "2", "3"])
        for art in ("1", "2", "3"):
            chef, lex = arts[art]["chef"], arts[art]["lexique"]
            self.assertEqual(len(chef["degres"]), 14)
            self.assertAlmostEqual(sum(chef["degres"].values()), 1.0, places=5)
            self.assertAlmostEqual(sum(lex["degres"].values()), 1.0, places=5)
            self.assertEqual(chef["couverture"], lex["couverture"])
            self.assertEqual(chef["inconnu"], lex["inconnu"])
            self.assertTrue(chef["inconnu_declare"])
            self.assertEqual(chef["tau_vrai"], 0.01)
            self.assertEqual(chef["n_mots_avec_degres"], lex["n_mots_avec_degres"])
        agg = self.res["calibration"]["agregat"]
        self.assertAlmostEqual(agg["chef"]["couverture_moyenne"], 0.805333, places=5)
        self.assertAlmostEqual(agg["chef"]["inconnu_moyen"], 0.194667, places=5)
        self.assertAlmostEqual(agg["chef"]["confiance_moyenne"], 0.234, places=4)
        self.assertAlmostEqual(agg["lexique"]["confiance_moyenne"], 0.2193, places=4)
        self.assertEqual(agg["chef"]["statut_l3_total"],
                         {"vrai": 31, "inconnu": 11, "faux": 0})
        self.assertEqual(agg["lexique"]["statut_l3_total"],
                         {"vrai": 33, "inconnu": 9, "faux": 0})
        self.assertEqual(agg["statut_l3_divergences_total"], 2)
        self.assertEqual([d["atome"] for d in agg["statut_l3_divergences"]], ["№", "№"])
        self.assertEqual(agg["statut_l3_accord_atomes"], 40)
        self.assertTrue(agg["couverture_inconnu_identiques_par_construction"])

    def test_calibration_head_directe(self):
        mappings = proxy.construire_degres_chef(self.etats, self.preds)
        texte = self.entrees["articles"][1]["texte"]
        r = calib.calibrer_texte(texte, self.instrument, degres_mots=mappings[1],
                                 langue="fra", tau=proxy.TAU)
        self.assertEqual(r["degres"], self.res["calibration"]["articles"]["1"]["chef"]["degres"])
        self.assertEqual(r["statut_l3"],
                         self.res["calibration"]["articles"]["1"]["chef"]["statut_l3"])

    # ---------------------------------------------------------------- paires

    def test_paires_alignees_et_ecart(self):
        p = self.res["comparaison_paires"]
        self.assertEqual(p["n_paires"], 53)
        self.assertEqual(p["n_mots_uniques"], 47)
        self.assertEqual(p["par_article"], {"1": 16, "2": 32, "3": 5})
        self.assertGreater(p["correlation_profil_moyenne"], 0.90)
        self.assertLess(p["correlation_centree_paires"], 0.20)
        self.assertAlmostEqual(p["mrr"]["chef"], 0.126243, places=5)
        self.assertAlmostEqual(p["mrr"]["attendu_aleatoire"], 0.094425, places=5)
        self.assertEqual(p["mrr"]["lexique_identite"], 1.0)
        self.assertEqual(p["mrr"]["n_cibles_uniques"], 47)
        self.assertEqual(p["statut_l3_chef"],
                         {"vrai": 539, "inconnu": 41, "faux": 162})
        self.assertEqual(p["statut_l3_lexique"],
                         {"vrai": 580, "inconnu": 160, "faux": 2})
        self.assertAlmostEqual(p["statut_l3_accord_taux"], 0.726415, places=5)
        ecart = self.res["ecart_au_lexique"]
        self.assertTrue(ecart["sous_lexique"])
        self.assertFalse(ecart["integre"])
        self.assertEqual(ecart["reference_entrainement"]["ecart_mrr"], 0.0053)
        self.assertEqual(ecart["proxy_dudh"]["ecart_statut_vrai"], -2)
        self.assertLess(ecart["proxy_dudh"]["correlation_centree_paires"], 0.20)
        self.assertLess(ecart["proxy_dudh"]["ecart_mrr_vs_identite_triviale"], 0.0)

    # ---------------------------------------------------------------- contrôles

    def test_controles_poids_non_triviaux(self):
        c = self.res["controles_negatifs"]
        for nom in ("poids_permutes", "poids_aleatoires"):
            bloc = c[nom]
            self.assertTrue(bloc["predictions"]["non_trivial"])
            self.assertTrue(bloc["predictions"]["non_trivial_et_divergente"])
            self.assertTrue(bloc["predictions"]["normalisees"])
            self.assertGreater(bloc["predictions"]["ecart_max_vs_reference"], 0.01)
            self.assertLess(bloc["vs_lexique_paires"]["correlation_profil_moyenne"], 0.5)
        self.assertGreater(c["poids_aleatoires"]["predictions"]["argmax_distincts"], 1)
        self.assertEqual(c["poids_permutes"]["graine"], 0)
        self.assertEqual(len(c["poids_permutes"]["permutation_atomes"]), 14)

    # ---------------------------------------------------------------- négatifs

    def test_texte_melange_couverture_zero(self):
        t = self.res["controles_negatifs"]["texte_melange"]
        self.assertEqual(t["chef"]["couverture"], 0.0)
        self.assertEqual(t["chef"]["inconnu"], 1.0)
        self.assertEqual(t["chef"]["confiance"], 0.0)
        self.assertEqual(t["chef"]["statut_l3_compte"],
                         {"vrai": 0, "inconnu": 14, "faux": 0})
        self.assertTrue(t["chef"]["inconnu_declare"])
        self.assertEqual(t["lexique"]["couverture"], 0.0)
        self.assertEqual(t["graine"], 3)

    def test_sha256_altere_refuse(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            dst = tmp / "chef.npz"
            src = RACINE / "reports/chef-v14-mlp-torch.npz"
            data = bytearray(src.read_bytes())
            data[len(data) // 2] ^= 1
            dst.write_bytes(bytes(data))
            with self.assertRaises(ser.RefusCheckpoint) as ctx:
                proxy.charger_chef(dst, RACINE / "reports/chef-v14-mlp-torch.meta.json")
            self.assertEqual(ctx.exception.code, "sha256_altere")
        self.assertEqual(self.res["controles_negatifs"]["sha256_altere_chef"],
                         {"refuse": True, "code": "sha256_altere"})
        self.assertEqual(self.res["controles_negatifs"]["sha256_altere_lexique"],
                         {"refuse": True, "code": "CALIB_LEX_SHA256"})

    def test_json_strict_et_determinisme(self):
        texte = (self.tmp / "out.json").read_text(encoding="utf-8")
        self.assertNotIn(": NaN", texte)
        self.assertNotIn(": Infinity", texte)
        relu = proxy.relire_strict(texte)
        self.assertEqual(relu["schema"], "drave.proxy-v14-chef")
        self.assertTrue(relu["controles_negatifs"]["determinisme"]["identique"])
        self.assertTrue(relu["controles_negatifs"]["json_strict"]["relecture_stricte"])
        with self.assertRaises(ValueError):
            proxy.relire_strict('{"x": NaN}')

    def test_refus_nommes(self):
        with self.assertRaises(proxy.RefusProxy) as ctx:
            proxy.charger_etats(self.tmp / "absent.npz")
        self.assertEqual(ctx.exception.code, "ETATS_ABSENTS")
        with self.assertRaises(proxy.RefusProxy) as ctx:
            proxy._normaliser_lignes(np.array([[np.nan] * 14]))
        self.assertEqual(ctx.exception.code, "PREDICTION_NON_FINIE")
        court = self.tmp / "court.txt"
        court.write_text("Un seul article.\n", encoding="utf-8")
        with self.assertRaises(proxy.RefusProxy) as ctx:
            proxy.charger_articles_dudh(court, verifier_jsonl=False)
        self.assertEqual(ctx.exception.code, "CORPUS_COURT")

    # ---------------------------------------------------------------- livrables

    def test_livrables(self):
        self.assertTrue(JSON_DELIVRABLE.is_file())
        self.assertTrue(RAPPORT.is_file())
        self.assertTrue((WORK / "predictions-chef-dudh.npz").is_file())
        self.assertTrue((WORK / "mesure-copie.json").is_file())
        d = proxy.relire_strict(JSON_DELIVRABLE.read_text(encoding="utf-8"))
        self.assertEqual(d["schema"], "drave.proxy-v14-chef")
        self.assertTrue(d["sous_lexique"])
        self.assertFalse(d["integre"])
        lignes = RAPPORT.read_text(encoding="utf-8").splitlines()[:10]
        bloc = "\n".join(lignes).lower()
        for mot in ("chiffre", "mesure", "dispositif", "contrôle", "pourrait le rendre faux"):
            self.assertIn(mot, bloc)
        with np.load(WORK / "predictions-chef-dudh.npz", allow_pickle=False) as z:
            self.assertEqual(z["moyenne"].shape, (150, 14))
            self.assertEqual(z["par_fold"].shape, (5, 150, 14))

    def test_cli_rc_et_json(self):
        cmd = [sys.executable, str(RACINE / "tools/proxy_v14.py"),
               "--json", str(self.tmp / "cli.json"), "--work", str(self.tmp / "cli-work")]
        p = subprocess.run(cmd, cwd=str(RACINE), capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        out = json.loads(p.stdout)
        self.assertEqual(out["schema"], "drave.proxy-v14-chef")
        self.assertTrue((self.tmp / "cli.json").is_file())


if __name__ == "__main__":
    unittest.main()