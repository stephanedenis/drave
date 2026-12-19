"""Tests légers de A6.2 — compromis par alpha fixe de clipping int4 G=32.

Couvre :
  * échelle exacte alpha*max_abs/7 par groupe et convention de quantification ;
  * alpha=1.00 identique bit-à-bit au naïf a62_flux_int6 (vecteur et modèle) ;
  * alpha<1 réduit l'échelle et borne les niveaux, groupes partiels et zéros ;
  * déterminisme 2 passes ; refus nommés ; JSON strict ;
  * flux constant 727 920 o/jeton et original intact ;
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

import tools.a62_int4_alpha as alpha  # noqa: E402
import tools.a62_flux_int6 as f6  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402


class TestQuantificationAlpha(unittest.TestCase):
    def setUp(self) -> None:
        g = torch.Generator().manual_seed(1234)
        self.x = torch.randn(100, generator=g, dtype=torch.float32) * 1.5
        self.x[:7] = 0.0
        self.x[65:] = 0.0  # dernier groupe partiel (100 % 32 = 4) avec zéros

    def test_echelle_alpha_et_niveaux(self) -> None:
        for a in alpha.ALPHAS:
            d, e = alpha.quantifier_groupes_1d_alpha(self.x, 4, 32, a, nom="t")
            d2, e2 = alpha.quantifier_groupes_1d_alpha(self.x, 4, 32, a, nom="t")
            self.assertTrue(torch.equal(d, d2))
            self.assertEqual(e, e2)
            self.assertEqual(len(e), 4)  # ceil(100/32)
            self.assertTrue(bool(torch.isfinite(d).all()))
            self.assertLessEqual(float(d.abs().max().item()), float(self.x.abs().max().item()) + 1e-5)
            for i, ech in enumerate(e):
                morceau = self.x[i * 32:(i + 1) * 32]
                mx = float(morceau.abs().max().item())
                self.assertAlmostEqual(ech, a * mx / 7.0, places=5)

    def test_alpha_1_identique_naif_vecteur(self) -> None:
        d1, e1 = alpha.quantifier_groupes_1d_alpha(self.x, 4, 32, 1.0, nom="t")
        d2, e2 = f6.quantifier_groupes_1d(self.x, 4, 32, nom="t")
        self.assertTrue(torch.equal(d1, d2))
        self.assertEqual(e1, e2)

    def test_alpha_inferieur_reduit_echelles(self) -> None:
        _, e1 = alpha.quantifier_groupes_1d_alpha(self.x, 4, 32, 1.0)
        for a in alpha.CANDIDATS:
            _, ea = alpha.quantifier_groupes_1d_alpha(self.x, 4, 32, a)
            for s1, sa in zip(e1, ea):
                self.assertAlmostEqual(sa, a * s1, places=6)
        w = torch.tensor([1.0] + [0.0] * 31)
        d, e = alpha.quantifier_groupes_1d_alpha(w, 4, 32, 0.8)
        self.assertAlmostEqual(e[0], 0.8 / 7.0, places=6)
        self.assertAlmostEqual(float(d[0].item()), 0.8, places=6)

    def test_refus_nommes_et_json_strict(self) -> None:
        r = alpha.tester_refus()
        self.assertTrue(r["refus_tous_nommes"])
        self.assertTrue(r["json_strict"]["nan_rejete"])
        self.assertTrue(r["json_strict"]["inf_rejete"])
        codes = {v["statut"] for v in r["refus"].values()}
        self.assertEqual(codes, {"REFUS"})
        noms = {v["code"] for v in r["refus"].values()}
        for attendu in ("ALPHA_INVALIDE", "BITS_INVALIDE", "GROUPE_INVALIDE",
                        "TYPE_INVALIDE", "TENSEUR_VIDE", "VALEUR_NON_FINIE",
                        "NE_INVALIDE", "DIVISIBILITE_EXPERT", "AXE_EXPERT_INCONNU"):
            self.assertIn(attendu, noms)
        for a in (0.0, -0.1, 1.01, float("nan"), float("inf"), True, None):
            with self.assertRaises(alpha.RefusQuant) as ctx:
                alpha.valider_alpha(a)
            self.assertEqual(ctx.exception.code, "ALPHA_INVALIDE")
        self.assertEqual(alpha.cle_alpha(0.8), "alpha_0.80")


class TestModeleAlpha(unittest.TestCase):
    def setUp(self) -> None:
        self.chemin = RACINE / "work/n2h/base-propre.drvm"
        if not self.chemin.exists():
            self.skipTest("base-propre.drvm absent")
        self.modele = a62.ModeleDRVM.charger(self.chemin, device="cpu", verifier=False)

    def test_alpha_1_identique_modele_naif_et_original_intact(self) -> None:
        nom = "blocks.0.ffn.gate.weight"
        avant = self.modele.t[nom].detach().clone()
        flux = f6.flux_groupe(self.modele, 4, 32, 1)["octets_experts_par_jeton"]
        self.assertEqual(flux, 727_920)
        m_naif, st_naif = f6.quantifier_modele_groupes(self.modele, 4, 32)
        m1, st1 = alpha.quantifier_modele_alpha(self.modele, 1.0, 4, 32)
        self.assertEqual(st1["n_tenseurs_experts"], 30)
        self.assertEqual(st1["n_echelles"], st_naif["n_echelles"])
        ecart = max(float((m1.t[n] - m_naif.t[n]).abs().max().item())
                    for n in m_naif.t)
        self.assertEqual(ecart, 0.0)
        for a in alpha.CANDIDATS:
            ma, sta = alpha.quantifier_modele_alpha(self.modele, a, 4, 32)
            self.assertEqual(sta["n_tenseurs_experts"], 30)
            self.assertTrue(all(bool(torch.isfinite(t).all()) for t in ma.t.values()))
            self.assertLessEqual(sta["echelle_moyenne"],
                                 st_naif["echelle_moyenne"] + 1e-9)
        self.assertTrue(torch.equal(self.modele.t[nom], avant))

    def test_determinisme_deux_passes(self) -> None:
        nom = "blocks.0.ffn.gate.weight"
        t = self.modele.t[nom]
        for a in alpha.ALPHAS:
            d1, s1 = alpha.quantifier_tenseur_alpha(t, 4, 32, a, nom=nom,
                                                    ne=self.modele.ne)
            d2, s2 = alpha.quantifier_tenseur_alpha(t, 4, 32, a, nom=nom,
                                                    ne=self.modele.ne)
            self.assertTrue(torch.equal(d1, d2))
            self.assertEqual(s1, s2)


class TestCliAlpha(unittest.TestCase):
    def test_cli_mesure_bornee_tmpdir(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        if not modele.exists():
            self.skipTest("base-propre.drvm absent")
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "a6.2-int4-alpha.json"
            cmd = [
                sys.executable, str(RACINE / "tools/a62_int4_alpha.py"),
                "--mesure", "--json", str(out), "--corpus", "en",
                "--n-train", "128", "--n-dev", "64", "--n-test", "64",
                "--seq", "64", "--epochs", "20",
            ]
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            texte = out.read_text(encoding="utf-8")
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)
            data = json.loads(texte)
            self.assertEqual(data["schema"], "drave.a6.2-int4-alpha")
            self.assertEqual(data["version"], 1)
            self.assertEqual(data["ligne"], "A6.2")
            self.assertEqual(data["dispositif"]["alphas"],
                             list(alpha.ALPHAS))
            c = data["controles"]
            self.assertTrue(c["modele_original_intact"])
            self.assertTrue(c["modele_original_sha256_identique"])
            self.assertTrue(c["modele_original_sha256_attendu_ok"])
            self.assertTrue(c["script_a62_flux_int6_intact"])
            self.assertTrue(c["script_a62_int4_calibration_intact"])
            self.assertTrue(c["preregistrement_intact"])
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
            self.assertTrue(res["controles"]["naif_identique_a_a62_flux_int6"]
                            ["identique_a_a62_flux_int6"])
            a1 = res["controles"]["alpha_1_00_reproduit_naif"]
            self.assertEqual(a1["ecart_ppl_vs_naif_mesure"], 0.0)
            self.assertTrue(a1["identique_bit_a_bit_a62_flux_int6"])
            self.assertTrue(res["controles"]["poids_aleatoires"]["chute_confirmee"])
            for cle in [alpha.cle_alpha(a) for a in alpha.ALPHAS]:
                rr = res["resultats"][cle]
                self.assertEqual(rr["octets_experts_par_jeton"], 727_920)
                self.assertTrue(rr["flux_constant_ok"])
                self.assertTrue(res["controles"]["determinisme"][cle]["deterministe"])
            self.assertEqual(data["verdict"]["code"],
                             "MESURE_REDUITE_OU_INCOMPLETE_NON_CONCLUSIVE")


if __name__ == "__main__":
    unittest.main()
