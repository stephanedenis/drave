#!/usr/bin/env python3
"""test_modules.py — I05 : manifeste fermé, domaine D, routage, substitution, refus."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import modules as M  # noqa: E402


class TestModules(unittest.TestCase):
    def test_registre_et_manifestes(self):
        self.assertEqual(len(M.ids()), 9)
        for mid in M.ids():
            r = M.manifeste(mid)
            self.assertTrue(r["ok"], mid)
            self.assertEqual(r["manifeste"]["id"], mid)
            self.assertIn(r["manifeste"]["regime"], M.REGIMES)
            self.assertIn("domaine", r["manifeste"])

    def test_routage(self):
        for fid in ("console-texte", "html", "json-rsn", "markdown", "xml", "csv"):
            r = M.route({"format": fid})
            self.assertTrue(r["ok"], (fid, r))
            self.assertEqual(r["module"], f"format.{fid}")
        for act, mid in (("morpion.jouer", "action.morpion"),
                         ("maths.calculer", "action.maths"),
                         ("traduction.traduire", "action.traduction")):
            r = M.route({"action": act})
            self.assertTrue(r["ok"], (act, r))
            self.assertEqual(r["module"], mid)
        r = M.route({"format": "html", "domaine": "presentation.html", "regime": "noyau"})
        self.assertTrue(r["ok"], r)

    def test_hors_domaine(self):
        r = M.route({"format": "html", "domaine": "presentation.console-texte"})
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "HORS_DOMAINE")
        r = M.route({"action": "morpion.jouer", "domaine": "maths"})
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "HORS_DOMAINE")
        r = M.verifier_domaine("action.morpion", action="maths.calculer")
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "HORS_DOMAINE")
        r = M.verifier_domaine("action.morpion", action="morpion.jouer")
        self.assertTrue(r["ok"])

    def test_substitution(self):
        r = M.substituer("format.console-texte", "format.html")
        self.assertTrue(r["ok"], r)
        self.assertTrue(r["substituable"])
        r = M.substituer("format.html", "format.json-rsn")
        self.assertTrue(r["ok"])
        r = M.substituer("format.csv", "format.xml")
        self.assertTrue(r["ok"], r)
        self.assertTrue(r["substituable"])
        r = M.substituer("format.html", "action.morpion")
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "CONTRAT_DIFFERENT")
        self.assertFalse(r["substituable"])

    def test_refus_nommes(self):
        cas = [
            (lambda: M.manifeste("inconnu"), "MODULE_INCONNU"),
            (lambda: M.route({"format": "html", "x": 1}), "REQUETE_INVALIDE"),
            (lambda: M.route({}), "REQUETE_INVALIDE"),
            (lambda: M.route({"action": "voler.faire"}), "MODULE_INCONNU"),
            (lambda: M.route({"format": "html", "regime": "magique"}), "REQUETE_INVALIDE"),
            (lambda: M.substituer("format.html", "inconnu"), "MODULE_INCONNU"),
        ]
        for appel, code in cas:
            r = appel()
            self.assertFalse(r["ok"])
            self.assertEqual(r["refus"]["code"], code)

    def test_mesure(self):
        m = M.mesurer()
        self.assertEqual(m["routes_ok"], m["routes_total"])
        self.assertEqual(m["domaines_ok"], m["domaines_total"])
        self.assertEqual(m["hors_domaine_ok"], m["hors_domaine_total"])
        self.assertEqual(m["substituables_ok"], m["substituables_total"])
        self.assertEqual(m["contrat_different_ok"], 1)
        self.assertTrue(all(m["refus"].values()), m["refus"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
