#!/usr/bin/env python3
"""test_fr_rsn_gold.py — évaluateur du gold structure/style fr-RSN."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import fr_rsn_gold as gold_mod  # noqa: E402


class TestGold(unittest.TestCase):
    def test_gold_fichier_et_evaluation(self):
        gold = gold_mod.charger_gold(RACINE / "reports/fr-rsn-gold.json")
        self.assertGreaterEqual(len(gold["blocs"]), 88)
        self.assertEqual(len(gold.get("style", [])), 16)
        res = gold_mod.evaluer(gold, permutations=50, graine=7)
        s = res["structure"]
        self.assertEqual(s["n"], len(gold["blocs"]))
        self.assertGreater(s["justesse"], s["baseline_majorite"])
        self.assertGreaterEqual(s["justesse"], 0.0)
        self.assertLessEqual(s["justesse"], 1.0)
        self.assertEqual(s["controle_permutations"]["permutations"], 50)
        self.assertGreaterEqual(s["controle_permutations"]["p"], 0.0)
        self.assertLessEqual(s["controle_permutations"]["p"], 1.0)
        self.assertIn("macro_f1", s)
        self.assertIn("matrice_confusion", s)
        st = res["style"]
        self.assertEqual(st["n"], 16)
        self.assertGreater(st["justesse"], st["baseline_majorite"])
        self.assertEqual(len(st["details"]), 16)

    def test_gold_refus(self):
        with self.assertRaises(gold_mod.RefusGold) as cm:
            gold_mod.charger_gold(RACINE / "reports/absent-gold.json")
        self.assertEqual(cm.exception.code, "GOLD_ABSENT")
        with self.assertRaises(gold_mod.RefusGold) as cm:
            gold_mod.charger_gold(RACINE / "reports/fr-rsn-v1.json")
        self.assertEqual(cm.exception.code, "GOLD_SCHEMA")


if __name__ == "__main__":
    unittest.main()
