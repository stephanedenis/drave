#!/usr/bin/env python3
"""test_corpus_interlingua.py — C3b : corpus/gold interlingua (sémantique, actions, traces)."""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import corpus_interlingua as CI  # noqa: E402
from tools.interactions import formats as F  # noqa: E402


class TestCorpusInterlingua(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mesure = CI.mesurer(seeds=(0, 1, 2))

    def test_determinisme_deux_appels(self):
        a = CI.corpus_semantique(30, seed=1)
        b = CI.corpus_semantique(30, seed=1)
        self.assertEqual(a, b)
        self.assertNotEqual(a["documents"][0]["corps"],
                            CI.corpus_semantique(30, seed=2)["documents"][0]["corps"])
        ca1, ca2 = CI.corpus_actions(), CI.corpus_actions()
        self.assertEqual(ca1, ca2)
        t1 = CI.traces_interaction(5)
        t2 = CI.traces_interaction(5)
        self.assertEqual(t1, t2)

    def test_surfaces_6_formats_et_labels(self):
        cs = CI.corpus_semantique(30, seed=0)
        self.assertEqual(cs["n_docs"], 30)
        self.assertEqual(len(cs["formats"]), 6)
        self.assertEqual(set(cs["formats"]), set(F.formats_ids()))
        for d in cs["documents"]:
            self.assertEqual(set(d["surfaces"]), set(F.formats_ids()))
            self.assertEqual(d["label"]["type"], "document")
            self.assertIn(d["label"]["classe"], CI.CLASSES)
            self.assertIn(d["fold"], range(CI.NB_FOLDS))
        self.assertEqual(cs["tailles"]["surfaces"], 30 * 6)

    def test_folds_disjoints_fuite_zero(self):
        m = self.mesure["semantique"]
        self.assertEqual(m["fuite"], 0)
        self.assertTrue(m["controles"]["fuite_zero"])
        self.assertTrue(m["controles"]["folds_disjoints"])
        for s in m["par_seed"]:
            self.assertEqual(s["folds"], 5)
            self.assertEqual(s["fuite"], 0)
            for f in s["par_fold"]:
                self.assertEqual(f["fuite"], 0)
                self.assertEqual(f["n_train"] + f["n_test"], 60 * 6)

    def test_controles_negatifs_chutent(self):
        m = self.mesure["semantique"]
        self.assertGreaterEqual(m["classe_min"], CI.CLASSE_MIN)
        self.assertGreaterEqual(m["chute_etiquettes_permutees"], CI.CHUTE_MIN)
        self.assertGreaterEqual(m["chute_corpus_permute"], CI.CHUTE_MIN)
        self.assertGreaterEqual(m["chute_unigramme"], CI.CHUTE_MIN)
        self.assertTrue(all(m["controles"].values()), m["controles"])

    def test_actions_12x3_et_negatifs(self):
        ca = CI.corpus_actions()
        self.assertEqual(ca["n_actions"], 12)
        self.assertEqual(ca["n_surfaces"], 36)
        self.assertEqual(len(ca["exemples"]), 12 * 3)
        self.assertEqual([len(ca["splits"][k]) for k in ("train", "dev", "test")],
                         [8, 2, 2])
        self.assertTrue(ca["disjoints"])
        formats = {e["format"] for e in ca["exemples"]}
        self.assertEqual(len(formats), 3)
        for e in ca["exemples"]:
            self.assertTrue(e["capacite"].startswith(("morpion.", "maths.", "traduction.")),
                            e["capacite"])
            self.assertTrue(e["neutre"])
        self.assertTrue(all(ca["negatifs"].values()), ca["negatifs"])
        self.assertIn("T15/B13", ca["gold"]["limite"])

    def test_traces_rejouables_et_alterees(self):
        ti = CI.traces_interaction(15)
        self.assertEqual(ti["n"], 15)
        self.assertTrue(ti["rejeu_identique"])
        self.assertTrue(ti["rejeu_altere_different"])
        self.assertEqual(set(ti["tailles"]["par_famille"]), set(CI.FAMILLES))
        for t in ti["traces"]:
            self.assertTrue(t["rejeu_identique"], t["id"])
            self.assertTrue(t["rejeu_altere_different"], t["id"])
            self.assertGreaterEqual(len(t["evenements"]), 1)

    def test_mesure_json_strict_et_tailles(self):
        m = self.mesure
        texte = json.dumps(m, allow_nan=False, ensure_ascii=False)
        self.assertNotIn("NaN", texte)
        self.assertNotIn("Infinity", texte)
        self.assertTrue(all(m["controles"].values()), m["controles"])
        self.assertEqual(m["semantique"]["n_surfaces_total"], 1080)
        self.assertEqual(m["actions"]["n_surfaces"], 36)
        self.assertEqual(m["traces"]["n"], 30)
        self.assertGreater(m["temps_s"], 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
