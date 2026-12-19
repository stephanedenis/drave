"""Tests rapides de A6.2 — politique apprise réentraînée sur modèle quantifié.

Couvre :
  * flux constant 727 920 o/jeton et naïf identique bit-à-bit à a62_flux_int6 ;
  * contrôle alpha=1 : écart tenseurs borné et PPL comparée à la référence naïf ;
  * déterminisme 2 passes de la quantification (naïf, clipping, asymétrique) ;
  * logique de verdict (critère conjoint EN <= 32,4768 ET FR <= 3,9899, négatif nommé) ;
  * refus nommés et JSON strict (NaN/Inf rejetés) ;
  * modèle original intact bit-à-bit ;
  * CLI borné réduit sur le petit modèle local (tmpdir, aucun fichier reports/).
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

import tools.a62_politique_quantifiee as pq  # noqa: E402
import tools.a62_int4_calibration as cal  # noqa: E402
import tools.a62_flux_int6 as f6  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402


class TestFonctions(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.modele = RACINE / "work/n2h/base-propre.drvm"
        if not cls.modele.exists():
            raise unittest.SkipTest("base-propre.drvm absent")
        cls.m = a62.ModeleDRVM.charger(cls.modele, device="cpu", verifier=False)

    def test_flux_alpha1_naif_et_original_intact(self) -> None:
        nom = "blocks.0.ffn.gate.weight"
        avant = self.m.t[nom].detach().clone()
        flux = f6.flux_groupe(self.m, pq.BITS, pq.GROUPE, 1)
        self.assertEqual(flux["octets_experts_par_jeton"], pq.FLUX_ATTENDU)
        mn, stn = cal.quantifier_modele_calibre(self.m, "naif", pq.BITS, pq.GROUPE)
        mf, stf = f6.quantifier_modele_groupes(self.m, pq.BITS, pq.GROUPE)
        self.assertEqual(pq._max_ecart_modele(mn, mf, self.m), 0.0)
        self.assertEqual(stn["n_echelles"], stf["n_echelles"])
        ma, sta = cal.quantifier_modele_calibre(
            self.m, "clipping_mse", pq.BITS, pq.GROUPE, (1.0,))
        ecart = pq._max_ecart_modele(mn, ma, self.m)
        self.assertLessEqual(ecart, 1e-6)
        self.assertEqual(sta["n_echelles"], stn["n_echelles"])
        self.assertTrue(torch.equal(self.m.t[nom], avant))

    def test_determinisme_quantification_2_passes(self) -> None:
        for meth in pq.METHODES:
            m1, s1 = cal.quantifier_modele_calibre(
                self.m, meth, pq.BITS, pq.GROUPE, pq.ALPHAS)
            m2, s2 = cal.quantifier_modele_calibre(
                self.m, meth, pq.BITS, pq.GROUPE, pq.ALPHAS)
            self.assertEqual(pq._max_ecart_modele(m1, m2, self.m), 0.0)
            self.assertEqual(s1, s2)
            self.assertEqual(s1["n_tenseurs_experts"], 30)

    def test_verdict_critere_conjoint_et_nominatif(self) -> None:
        def faux(naif_en: float, naif_fr: float, clip_en: float = 32.9,
                 clip_fr: float = 4.1) -> dict:
            def res(en: float, fr: float) -> dict:
                return {
                    "en": {"resultats": {"naif_pol_quant": {"perplexite_test": en}}},
                    "fr": {"resultats": {"naif_pol_quant": {"perplexite_test": fr}}},
                }
            r = {}
            meths = ("naif", "clipping_mse")
            for nom in ("en", "fr"):
                rr = {"resultats": {}}
                for cle, val in (
                    ("naif_pol_f32", 32.4768 if nom == "en" else 3.9899),
                    ("naif_pol_quant", naif_en if nom == "en" else naif_fr),
                    ("clipping_mse_pol_quant",
                     clip_en if nom == "en" else clip_fr),
                ):
                    rr["resultats"][cle] = {"perplexite_test": val}
                r[nom] = rr
            return pq._construire_verdict(r, True, meths)

        v = faux(32.4700, 3.9800)
        self.assertEqual(v["code"], "POSITIF_POLITIQUE_QUANTIFIEE_EN_ET_FR")
        self.assertTrue(v["positif"] and v["positif_principal"])
        v = faux(32.4800, 3.9800)
        self.assertEqual(v["code"], "NEGATIF_POLITIQUE_QUANTIFIEE_SANS_GAIN_CONJOINT")
        self.assertFalse(v["positif"])
        self.assertIn("en>32.4768", v["tableau_reentrainees"]["naif"]["seuils_manques"])
        v = faux(32.4700, 3.9900)
        self.assertIn("fr>3.9899", v["tableau_reentrainees"]["naif"]["seuils_manques"])
        v = faux(32.4800, 3.9800, clip_en=32.0000, clip_fr=3.9500)
        self.assertEqual(v["code"], "POSITIF_SECONDAIRE_SANS_PRINCIPAL")
        self.assertFalse(v["positif"])
        self.assertTrue(v["positif_secondaire"])
        v = pq._construire_verdict({}, False, ("naif",))
        self.assertEqual(v["code"], "MESURE_REDUITE_OU_INCOMPLETE_NON_CONCLUSIVE")

    def test_refus_et_json_strict(self) -> None:
        r = pq.tester_refus()
        self.assertTrue(r["refus_tous_nommes"])
        self.assertTrue(r["json_strict"]["nan_rejete"])
        self.assertTrue(r["json_strict"]["inf_rejete"])
        codes = {v["statut"] for v in r["refus"].values()}
        self.assertIn("METHODE_INVALIDE", codes)
        self.assertIn("ALPHAS_INVALIDE", codes)
        with self.assertRaises(cal.RefusQuant) as ctx:
            pq.mesurer(methodes=("inconnue",))
        self.assertEqual(ctx.exception.code, "METHODE_INVALIDE")
        with self.assertRaises(cal.RefusQuant) as ctx:
            pq.mesurer(modele_chemin=RACINE / "absent.drvm")
        self.assertEqual(ctx.exception.code, "MODELE_ABSENT")
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(cal.RefusQuant) as ctx:
                pq.mesurer(preregistrement=pathlib.Path(td) / "absent.md")
            self.assertEqual(ctx.exception.code, "PREREGISTREMENT_ABSENT")
        with self.assertRaises(ValueError):
            a62.json_strict({"x": float("nan")})


class TestCliReduit(unittest.TestCase):
    def test_cli_mesure_bornee_tmpdir(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        if not modele.exists():
            self.skipTest("base-propre.drvm absent")
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "a6.2-politique-quantifiee.json"
            cmd = [
                sys.executable, str(RACINE / "tools/a62_politique_quantifiee.py"),
                "--mesure", "--json", str(out), "--corpus", "en",
                "--n-train", "128", "--n-dev", "64", "--n-test", "64",
                "--seq", "64", "--epochs", "20", "--boot", "20",
            ]
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            texte = out.read_text(encoding="utf-8")
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)
            data = json.loads(texte)
            self.assertEqual(data["schema"], "drave.a6.2-politique-quantifiee")
            self.assertEqual(data["version"], 1)
            self.assertEqual(data["ligne"], "A6.2")
            self.assertEqual(data["verdict"]["code"],
                             "MESURE_REDUITE_OU_INCOMPLETE_NON_CONCLUSIVE")
            c = data["controles"]
            self.assertTrue(c["modele_original_intact"])
            self.assertTrue(c["modele_original_sha256_identique"])
            self.assertTrue(c["modele_original_sha256_attendu_ok"])
            self.assertTrue(c["script_a62_flux_int6_intact"])
            self.assertTrue(data["dispositif"]["preregistrement"]["identique_avant_apres"])
            self.assertTrue(c["refus_tous_nommes"])
            self.assertTrue(c["json_strict"]["nan_rejete"])
            self.assertTrue(c["json_strict"]["inf_rejete"])
            self.assertTrue(c["flux_constant"]["ok"])
            self.assertEqual(c["flux_constant"]["mesures"], {"en": 727_920})
            self.assertTrue(c["deterministe"])
            self.assertTrue(c["poids_aleatoires_chute_confirmee"])
            self.assertTrue(c["alpha1_naif"]["en"]["ppl_naif_mesure"] is not None)
            res = data["resultats_corpus"]["en"]
            self.assertEqual(res["controles"]["split"]["fuite_octets"], 0)
            self.assertEqual(set(res["politiques_reentrainees"]), set(pq.METHODES))
            for meth in pq.METHODES:
                for cle in (f"{meth}_pol_f32", f"{meth}_pol_quant"):
                    rr = res["resultats"][cle]
                    self.assertEqual(rr["octets_experts_par_jeton"], 727_920)
                    self.assertTrue(rr["flux_constant_ok"])
                self.assertTrue(res["controles"]["determinisme"][meth]["deterministe"])
            self.assertTrue(res["controles"]["naif_identique_a_a62_flux_int6"]
                            ["identique_a_a62_flux_int6"])


if __name__ == "__main__":
    unittest.main()
