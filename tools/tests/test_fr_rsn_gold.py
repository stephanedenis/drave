#!/usr/bin/env python3
"""test_fr_rsn_gold.py — évaluateur du gold structure/style fr-RSN."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import fr_rsn_gold as gold_mod  # noqa: E402
from tools import fr_rsn_style_gold as style_mod  # noqa: E402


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

    def test_gold2_tient_a_ecart(self):
        gold = gold_mod.charger_gold(RACINE / "reports/fr-rsn-gold2.json")
        self.assertEqual(len(gold["blocs"]), 45)
        self.assertEqual(len(gold["documents"]), 3)
        res = gold_mod.evaluer(gold, permutations=20, graine=7)
        s = res["structure"]
        self.assertEqual(s["n"], 45)
        self.assertGreater(s["justesse"], 0.8)
        self.assertGreater(s["macro_f1"], 0.85)
        self.assertGreater(s["justesse"], s["baseline_majorite"])
        self.assertGreater(s["justesse"], s["hasard_stratifie"])

    def test_gold3_gold4_tiennent_a_ecart(self):
        for nom, n, seuil in (("fr-rsn-gold3.json", 45, 0.9), ("fr-rsn-gold4.json", 36, 0.9),
                              ("fr-rsn-gold5.json", 32, 0.9)):
            gold = gold_mod.charger_gold(RACINE / "reports" / nom)
            self.assertEqual(len(gold["blocs"]), n)
            res = gold_mod.evaluer(gold, permutations=20, graine=7)
            s = res["structure"]
            self.assertGreater(s["justesse"], seuil)
            self.assertGreater(s["macro_f1"], 0.9)
            self.assertGreater(s["justesse"], s["baseline_majorite"])

    def test_style_gold_elargi(self):
        gold = style_mod.charger(RACINE / "reports/fr-rsn-gold-style.json")
        self.assertEqual(len(gold["extraits"]), 28)
        res = style_mod.evaluer(gold, permutations=50, graine=7)
        self.assertEqual(res["gold"]["extraits"], 28)
        self.assertGreaterEqual(res["justesse_acceptable"], res["justesse_stricte"])
        self.assertGreaterEqual(res["top2_attendue"], res["justesse_acceptable"])
        self.assertGreater(res["justesse_stricte"], res["baseline_majorite"])
        self.assertEqual(len(res["details"]), 28)

    def test_gold_refus(self):
        with self.assertRaises(gold_mod.RefusGold) as cm:
            gold_mod.charger_gold(RACINE / "reports/absent-gold.json")
        self.assertEqual(cm.exception.code, "GOLD_ABSENT")
        with self.assertRaises(gold_mod.RefusGold) as cm:
            gold_mod.charger_gold(RACINE / "reports/fr-rsn-v1.json")
        self.assertEqual(cm.exception.code, "GOLD_SCHEMA")


if __name__ == "__main__":
    unittest.main()
