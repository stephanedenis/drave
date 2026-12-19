"""Tests rapides de A6.2 — calibration déterministe des échelles int4 G=32.

Couvre :
  * naïf identique bit-à-bit à a62_flux_int6.quantifier_groupes_1d ;
  * clipping MSE par groupe (échelles = alpha*max_abs/7, MSE <= naïf) ;
  * asymétrique min/max sans zéro-point (niveaux -8..7, une échelle/groupe) ;
  * déterminisme (2 passes) et groupes partiels/zeros ;
  * refus nommés et JSON strict ;
  * original intact bit-à-bit et flux constant 727 920 o/jeton ;
  * CLI borné réduit sur le petit modèle local (tmpdir, aucun fichier reports/).
"""
from __future__ import annotations

import json
import math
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

import tools.a62_int4_calibration as cal  # noqa: E402
import tools.a62_flux_int6 as f6  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402


class TestQuantificationCalibree(unittest.TestCase):
    def setUp(self) -> None:
        g = torch.Generator().manual_seed(1234)
        self.x = torch.randn(100, generator=g, dtype=torch.float32) * 1.5
        self.x[:7] = 0.0
        self.x[65:] = 0.0  # dernier groupe partiel (100 % 32 = 4) avec zéros

    def test_naif_identique_a_a62_flux_int6(self) -> None:
        d1, e1 = cal.quantifier_groupes_1d_calibre(self.x, 4, 32, "naif")
        d2, e2 = f6.quantifier_groupes_1d(self.x, 4, 32, nom="test")
        self.assertTrue(torch.equal(d1, d2))
        self.assertEqual(e1, e2)
        self.assertEqual(len(e1), 4)  # ceil(100/32)

    def test_clipping_mse_reduit_mse_et_deterministe(self) -> None:
        dn, en = cal.quantifier_groupes_1d_calibre(self.x, 4, 32, "naif")
        dc, ec = cal.quantifier_groupes_1d_calibre(self.x, 4, 32, "clipping_mse")
        dc2, ec2 = cal.quantifier_groupes_1d_calibre(self.x, 4, 32, "clipping_mse")
        self.assertTrue(torch.equal(dc, dc2))
        self.assertEqual(ec, ec2)
        self.assertEqual(len(ec), 4)
        mse_n = float(((dn - self.x) ** 2).mean().item())
        mse_c = float(((dc - self.x) ** 2).mean().item())
        self.assertLessEqual(mse_c, mse_n + 1e-9)
        # chaque échelle est alpha * max_abs / 7 avec alpha dans ALPHAS
        for i, ech in enumerate(ec):
            morceau = self.x[i * 32:(i + 1) * 32]
            mx = float(morceau.abs().max().item())
            if mx == 0.0:
                self.assertEqual(ech, 0.0)
            else:
                alpha = ech * 7.0 / mx
                self.assertTrue(any(abs(alpha - a) < 1e-5 for a in cal.ALPHAS))
        _, _, meta = cal._quantifier_groupes_1d(self.x, 4, 32, "clipping_mse",
                                                cal.ALPHAS, nom="test")
        self.assertEqual(sum(meta["alpha_counts"].values()), 4)

    def test_asymetrique_sans_zero_niveaux_et_echelle(self) -> None:
        da, ea = cal.quantifier_groupes_1d_calibre(self.x, 4, 32,
                                                   "asymetrique_sans_zero")
        da2, ea2 = cal.quantifier_groupes_1d_calibre(self.x, 4, 32,
                                                     "asymetrique_sans_zero")
        self.assertTrue(torch.equal(da, da2))
        self.assertEqual(ea, ea2)
        self.assertEqual(len(ea), 4)
        w = torch.tensor([-1.0] + [7.0] * 31)
        d, e = cal.quantifier_groupes_1d_calibre(w, 4, 32,
                                                 "asymetrique_sans_zero")
        self.assertAlmostEqual(e[0], 1.0, places=6)
        self.assertLessEqual(float(d.max().item()), 7.0 + 1e-5)
        self.assertGreaterEqual(float(d.min().item()), -8.0 - 1e-5)
        wp = torch.linspace(0.1, 3.2, 32)
        dp, ep = cal.quantifier_groupes_1d_calibre(wp, 4, 32,
                                                   "asymetrique_sans_zero")
        self.assertAlmostEqual(ep[0], 3.2 / 7.0, places=6)
        self.assertGreaterEqual(float(dp.min().item()), -1e-6)

    def test_refus_nommes_et_json_strict(self) -> None:
        r = cal.tester_refus()
        self.assertTrue(r["refus_tous_nommes"])
        self.assertTrue(r["json_strict"]["nan_rejete"])
        self.assertTrue(r["json_strict"]["inf_rejete"])
        codes = {v["statut"] for v in r["refus"].values()}
        for attendu in ("METHODE_INVALIDE", "ALPHAS_INVALIDE", "BITS_INVALIDE",
                        "GROUPE_INVALIDE", "VALEUR_NON_FINIE", "TENSEUR_VIDE",
                        "NE_INVALIDE", "DIVISIBILITE_EXPERT", "AXE_EXPERT_INCONNU"):
            self.assertIn(attendu, codes)
        with self.assertRaises(cal.RefusQuant) as ctx:
            cal.quantifier_modele_calibre(None, "inconnue")  # refus avant copie
        self.assertEqual(ctx.exception.code, "METHODE_INVALIDE")
        with self.assertRaises(cal.RefusQuant) as ctx:
            cal.quantifier_groupes_1d_calibre(torch.ones(4), 4, 32,
                                              "clipping_mse", (1.0, 1.0))
        self.assertEqual(ctx.exception.code, "ALPHAS_INVALIDE")
        self.assertEqual(len(cal.valider_alphas((1.0, 0.9, 0.95))), 3)
        self.assertEqual(cal.valider_alphas((1.0, 0.9, 0.95)),
                         (0.9, 0.95, 1.0))


class TestModeleEtFlux(unittest.TestCase):
    def test_modele_original_intact_et_flux_constant(self) -> None:
        chemin = RACINE / "work/n2h/base-propre.drvm"
        if not chemin.exists():
            self.skipTest("base-propre.drvm absent")
        modele = a62.ModeleDRVM.charger(chemin, device="cpu", verifier=False)
        nom = "blocks.0.ffn.gate.weight"
        avant = modele.t[nom].detach().clone()
        flux = f6.flux_groupe(modele, 4, 32, 1)["octets_experts_par_jeton"]
        self.assertEqual(flux, 727_920)
        for meth in cal.METHODES:
            m, stats = cal.quantifier_modele_calibre(modele, meth, 4, 32)
            self.assertEqual(stats["n_tenseurs_experts"], 30)
            self.assertTrue(all(bool(torch.isfinite(t).all()) for t in m.t.values()))
            self.assertTrue(torch.equal(modele.t[nom], avant))
            if meth == "naif":
                m_f6, st_f6 = f6.quantifier_modele_groupes(modele, 4, 32)
                ecart = max(float((m.t[n] - m_f6.t[n]).abs().max().item())
                            for n in m.t if n.endswith("weight")
                            and any(s in n for s in ("gate", "up", "down")))
                self.assertEqual(ecart, 0.0)
                self.assertEqual(stats["n_echelles"], st_f6["n_echelles"])
            if meth == "clipping_mse":
                self.assertEqual(sum(stats["alpha_counts"].values()),
                                 stats["n_echelles"])
            # déterminisme 2 passes sur un tenseur
            t = modele.t[nom]
            d1, s1, _ = cal.quantifier_tenseur_calibre(t, 4, 32, meth, cal.ALPHAS,
                                                       nom=nom, ne=modele.ne)
            d2, s2, _ = cal.quantifier_tenseur_calibre(t, 4, 32, meth, cal.ALPHAS,
                                                       nom=nom, ne=modele.ne)
            self.assertTrue(torch.equal(d1, d2))
            self.assertEqual(s1, s2)


class TestCliMesure(unittest.TestCase):
    def test_cli_mesure_bornee_tmpdir(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        if not modele.exists():
            self.skipTest("base-propre.drvm absent")
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "a6.2-int4-calibration.json"
            cmd = [
                sys.executable, str(RACINE / "tools/a62_int4_calibration.py"),
                "--mesure", "--json", str(out), "--corpus", "en",
                "--n-train", "128", "--n-dev", "64", "--n-test", "64",
                "--seq", "64", "--epochs", "20", "--boot", "20",
            ]
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            texte = out.read_text(encoding="utf-8")
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)
            data = json.loads(texte)
            self.assertEqual(data["schema"], "drave.a6.2-int4-calibration")
            self.assertEqual(data["version"], 1)
            self.assertEqual(data["ligne"], "A6.2")
            c = data["controles"]
            self.assertTrue(c["modele_original_intact"])
            self.assertTrue(c["modele_original_sha256_identique"])
            self.assertTrue(c["modele_original_sha256_attendu_ok"])
            self.assertTrue(c["script_a62_flux_int6_intact"])
            self.assertTrue(c["refus_tous_nommes"])
            self.assertTrue(c["json_strict"]["nan_rejete"])
            self.assertTrue(c["json_strict"]["inf_rejete"])
            self.assertTrue(c["json_strict"]["serialisation_stricte"])
            self.assertTrue(c["flux_constant"]["ok"])
            self.assertEqual(c["flux_constant"]["mesures"], {"en": 727_920})
            self.assertTrue(c["deterministe"])
            res = data["resultats_corpus"]["en"]
            split = res["controles"]["split"]
            self.assertEqual(split["fuite_octets"], 0)
            for meth in cal.METHODES:
                rr = res["resultats"][meth]
                self.assertEqual(rr["octets_experts_par_jeton"], 727_920)
                self.assertTrue(rr["flux_constant_ok"])
                self.assertTrue(res["controles"]["determinisme"][meth]["deterministe"])
            self.assertTrue(res["controles"]["naif_identique_a_a62_flux_int6"]
                            ["identique_a_a62_flux_int6"])
            self.assertTrue(res["controles"]["poids_aleatoires"]["chute_confirmee"])
            self.assertEqual(data["verdict"]["code"],
                             "MESURE_REDUITE_OU_INCOMPLETE_NON_CONCLUSIVE")


if __name__ == "__main__":
    unittest.main()
