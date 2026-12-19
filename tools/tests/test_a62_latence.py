"""Tests rapides (<20 s) de A6.2 — banc de latence réelle des régimes de flux.

Couvre :
  * statistiques de durée (moyenne, médiane, écart-type, étendue, ms/jeton,
    jetons/s) et corrélations descriptives (Pearson/Spearman, cas constants) ;
  * JSON strict (rejet NaN/Inf, écriture relisible) ;
  * flux des régimes alignés sur les outils existants (f32 top-1, top-2 oracle,
    dense f32, int4 G=32, int8 par tenseur, contrôle aléatoire) ;
  * mesure courte réelle sur le petit modèle : déterminisme PPL/NLL entre passes,
    contrôle négatif poids aléatoires qui change la PPL, original intact ;
  * refus nommés (device non CPU, taille non multiple de seq, protocole invalide).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import tools.a62_latence as lat  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402
import tools.a62_flux_quant as q  # noqa: E402
import tools.a62_flux_int6 as f6  # noqa: E402


def _modele_reel():
    chemin = RACINE / "work/n2h/base-propre.drvm"
    if not chemin.exists():
        return None
    return a62.ModeleDRVM.charger(chemin, device="cpu", verifier=False)


class TestStatistiquesEtCorrelation(unittest.TestCase):
    def test_statistiques_attendues(self) -> None:
        st = lat.statistiques([0.5, 1.5], 1024)
        self.assertEqual(st["n_passes"], 2)
        self.assertAlmostEqual(st["duree_moyenne_s"], 1.0, places=6)
        self.assertAlmostEqual(st["duree_mediane_s"], 1.0, places=6)
        self.assertAlmostEqual(st["etendue_s"], 1.0, places=6)
        self.assertAlmostEqual(st["ecart_type_s"], 0.707107, places=6)
        self.assertEqual(st["jetons_par_passe"], 1024)
        self.assertAlmostEqual(st["ms_par_jeton_median"], 1000.0 / 1024.0, places=3)
        self.assertAlmostEqual(st["jetons_par_s_moyen"], (2048.0 + 682.666667) / 2, places=2)
        self.assertGreater(st["ms_par_jeton_etendue"], 0.0)
        for mauvais in ([], [0.0], [-1.0], [float("nan")]):
            with self.assertRaises(lat.RefusLatence):
                lat.statistiques(mauvais, 1024)
        with self.assertRaises(lat.RefusLatence):
            lat.statistiques([1.0], 0)

    def test_correlation_descriptive(self) -> None:
        c = lat.correlation_flux_temps([1, 2, 3], [3, 2, 1])
        self.assertEqual(c["n"], 3)
        self.assertAlmostEqual(c["pearson"], -1.0, places=6)
        self.assertAlmostEqual(c["spearman"], -1.0, places=6)
        self.assertTrue(c["descriptif"])
        c2 = lat.correlation_flux_temps([1, 2, 3], [2.0, 2.0, 2.0])
        self.assertIsNone(c2["pearson"])
        self.assertIsNone(c2["spearman"])
        with self.assertRaises(lat.RefusLatence):
            lat.correlation_flux_temps([1, 2], [1.0])
        with self.assertRaises(lat.RefusLatence):
            lat.correlation_flux_temps([1.0, float("inf")], [1.0, 2.0])

    def test_json_strict_et_ecriture(self) -> None:
        texte = lat.json_strict({"ok": True, "x": 1.5, "t": [0, 1]})
        self.assertEqual(json.loads(texte)["x"], 1.5)
        for mauvais in ({"x": float("nan")}, {"x": float("inf")}, {"n": [float("-inf")]}):
            with self.assertRaises(ValueError):
                lat.json_strict(mauvais)
        with tempfile.TemporaryDirectory() as td:
            chemin = pathlib.Path(td) / "sous" / "sortie.json"
            tx = lat.ecrire_json_strict(chemin, {"a": [1, 2], "b": None})
            self.assertTrue(chemin.exists())
            self.assertEqual(json.loads(chemin.read_text(encoding="utf-8")), {"a": [1, 2], "b": None})
            self.assertTrue(tx.endswith("}"))


class TestFluxEtRegimes(unittest.TestCase):
    def test_resume_flux_filtre_les_cles(self) -> None:
        fx = {"schema": "int4_g32", "octets_experts_par_jeton": 727920,
              "champ_hors_resume": 123}
        r = lat.resume_flux(fx)
        self.assertEqual(r["octets_experts_par_jeton"], 727920)
        self.assertEqual(r["schema"], "int4_g32")
        self.assertNotIn("champ_hors_resume", r)

    def test_flux_et_regimes_sur_modele_reel(self) -> None:
        m = _modele_reel()
        if m is None:
            self.skipTest("modèle local absent")
        attendus = {
            "f32": (4658688, 9317376, 37269504),
        }
        fx1 = q.flux_quantifie(m, "f32", 1)
        fx2 = q.flux_quantifie(m, "f32", 2)
        fxd = q.flux_quantifie(m, "f32", m.ne)
        self.assertEqual(
            (fx1["octets_experts_par_jeton"], fx2["octets_experts_par_jeton"],
             fxd["octets_experts_par_jeton"]), attendus["f32"])
        fx4 = f6.flux_groupe(m, 4, 32, 1)
        fx8 = q.flux_quantifie(m, "int8_par_tenseur", 1)
        self.assertEqual(fx4["octets_experts_par_jeton"], 727920)
        self.assertEqual(fx8["octets_experts_par_jeton"], 1164792)
        pol = a62.PolitiqueApprise(
            "etat", [torch.zeros(m.d_model + 1, m.ne) for _ in range(m.nb)],
            [torch.zeros(m.ne) for _ in range(m.nb)], 128, m.ne, m.d_model,
            set(range(256)), 1.0)
        regimes = lat.construire_regimes(m, pol)
        noms = [r["nom"] for r in regimes]
        self.assertEqual(set(noms), set(lat.REGIMES_PRINCIPAUX) | {lat.REGIME_CONTROLE})
        par_nom = {r["nom"]: r for r in regimes}
        self.assertEqual(par_nom["int4_g32_appris_top1"]["flux_octets_par_jeton"], 727920)
        self.assertEqual(par_nom[lat.REGIME_CONTROLE]["flux_octets_par_jeton"], 4658688)
        self.assertTrue(par_nom[lat.REGIME_CONTROLE]["controle_negatif"])
        self.assertEqual(par_nom["dense_f32"]["k"], m.ne)


class TestMesureReelleCourte(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.modele = _modele_reel()
        if cls.modele is None:
            return
        corpus = (RACINE / "data/corpus_en_val.txt").read_bytes()
        cls.region = corpus[20000:20128]

    def setUp(self) -> None:
        if getattr(self.__class__, "modele", None) is None:
            self.skipTest("modèle local absent")

    def test_regime_deterministe_et_controle_negatif(self) -> None:
        reg = {"nom": "f32_oracle_top1_court", "modele": self.modele,
               "politique": a62.politique_oracle(1), "flux_octets_par_jeton": 4658688}
        r = lat.mesurer_regime(reg, self.region, 128, chaudes=1, repetitions=2)
        d = r["determinisme"]
        self.assertTrue(d["ppl_identique"])
        self.assertTrue(d["nll_bit_identique"])
        self.assertEqual(d["ecart_nll_max"], 0.0)
        self.assertEqual(r["mesure"]["jetons_traites_par_passe"], 128)
        self.assertEqual(r["statistiques"]["n_passes"], 2)
        self.assertGreater(r["statistiques"]["jetons_par_s_moyen"], 0.0)
        m_rand, _st = q.degrader_poids_aleatoires(self.modele)
        reg_rand = dict(reg)
        reg_rand["nom"] = "controle_aleatoire_court"
        reg_rand["modele"] = m_rand
        r_rand = lat.mesurer_regime(reg_rand, self.region, 128, chaudes=0, repetitions=1)
        self.assertNotEqual(r["perplexite_test"], r_rand["perplexite_test"])
        self.assertGreater(r_rand["perplexite_test"], r["perplexite_test"])
        self.assertTrue(lat.modele_intact(
            self.modele, RACINE / "work/n2h/base-propre.drvm"))

    def test_refus_protocole_et_region(self) -> None:
        reg = {"nom": "x", "modele": object(), "politique": object()}
        with self.assertRaises(lat.RefusLatence) as ctx:
            lat.mesurer_regime(reg, b"x" * 128, 128, chaudes=-1, repetitions=2)
        self.assertEqual(ctx.exception.code, "PROTOCOLE_INVALIDE")
        with self.assertRaises(lat.RefusLatence) as ctx:
            lat.mesurer_regime(reg, b"x" * 127, 128, chaudes=0, repetitions=1)
        self.assertEqual(ctx.exception.code, "REGION_INVALIDE")


class TestRefusCLI(unittest.TestCase):
    def test_device_non_cpu_refuse(self) -> None:
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            rc = lat.main(["--mesure", "--device", "cuda"])
        self.assertEqual(rc, 2)
        self.assertIn("DEVICE_NON_SUPPORTE", err.getvalue())

    def test_taille_non_multiple_seq_refusee(self) -> None:
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            rc = lat.main(["--mesure", "--seq", "127"])
        self.assertEqual(rc, 2)
        self.assertIn("TAILLE_NON_MULTIPLE_SEQ", err.getvalue())

    def test_seq_invalide_refusee(self) -> None:
        with self.assertRaises(lat.RefusLatence) as ctx:
            lat.mesurer(seq=0)
        self.assertEqual(ctx.exception.code, "TAILLE_INVALIDE")


if __name__ == "__main__":
    unittest.main()
