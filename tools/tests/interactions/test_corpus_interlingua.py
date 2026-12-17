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
        self.assertEqual(m["traces"]["n"], 60)
        self.assertGreater(m["temps_s"], 0.0)

    def test_actions_stratifiees_disjointes_toutes_actions(self):
        e1 = CI.exemples_actions_stratifies()
        e2 = CI.exemples_actions_stratifies()
        self.assertEqual(e1, e2)
        self.assertEqual(e1["n_actions"], 12)
        self.assertEqual(e1["n_exemples"], 84)
        for split in ("train", "dev", "test"):
            self.assertEqual(e1["splits"][split], list(range(12)))
            self.assertEqual(e1["tailles"]["par_split"][split], 28)
        self.assertEqual(e1["fuite"], 0)
        self.assertEqual(e1["fuite_ids"], 0)
        self.assertEqual(e1["doublons"], 0)
        self.assertTrue(e1["disjoints"])
        cles = {s: {(e["surface"], e["format"]) for e in e1["exemples"]
                    if e["split"] == s} for s in ("train", "dev", "test")}
        self.assertFalse(cles["train"] & cles["dev"])
        self.assertFalse(cles["train"] & cles["test"])
        self.assertFalse(cles["dev"] & cles["test"])
        for e in e1["exemples"]:
            self.assertTrue({"action", "capacite", "params"} <= set(e))
            self.assertIn(e["capacite"], ("morpion.jouer", "maths.calculer",
                                          "traduction.traduire"))
        self.assertGreater(e1["tailles"]["par_variante"]["surface"], 0)
        self.assertGreater(e1["tailles"]["par_variante"]["params"], 0)
        self.assertEqual(e1["tailles"]["par_variante"],
                         {"base": 36, "surface": 36, "params": 12})
        self.assertTrue(all(e1["negatifs"].values()), e1["negatifs"])
        self.assertTrue(all(e1["controles"].values()), e1["controles"])
        self.assertEqual(e1["exactitude_capacite"], 1.0)
        self.assertGreaterEqual(e1["chute_etiquettes_permutees"], CI.CHUTE_MIN)

    def test_ambiguite_bruit_gold_conserve_et_negatifs(self):
        a1 = CI.corpus_semantique_bruite(30, seed=1)
        a2 = CI.corpus_semantique_bruite(30, seed=1)
        self.assertEqual(a1, a2)
        self.assertTrue(a1["gold_conserve"])
        self.assertTrue(a1["variantes_distinctes"])
        self.assertEqual(a1["fuite"], 0)
        self.assertEqual(a1["tailles"]["variantes_surfaces"], 30 * 6)
        for v in a1["variantes"]:
            self.assertIn(v["classe"], CI.CLASSES)
            self.assertTrue(v["synonymes"])
        self.assertTrue(all(a1["controles"].values()), a1["controles"])
        self.assertGreaterEqual(a1["chute_etiquettes_permutees"], CI.CHUTE_MIN)
        b1 = CI.corpus_actions_bruitees()
        b2 = CI.corpus_actions_bruitees()
        self.assertEqual(b1, b2)
        self.assertEqual(b1["n_base"], 36)
        self.assertEqual(b1["n_variantes"], 72)
        self.assertTrue(b1["gold_conserve"])
        self.assertEqual(b1["gold_conserve_n"], b1["n_variantes"])
        self.assertEqual(b1["tailles"]["par_type"], {"synonyme": 36, "surface": 36})
        self.assertTrue(all(b1["negatifs"].values()), b1["negatifs"])
        self.assertTrue(all(b1["controles"].values()), b1["controles"])

    def test_traces_60_actes_equilibres_et_rejouables(self):
        t1 = CI.traces_interaction(60)
        t2 = CI.traces_interaction(60)
        self.assertEqual(t1, t2)
        self.assertEqual(t1, CI.traces_interaction())
        self.assertEqual(t1["n"], 60)
        self.assertEqual(set(t1["actes_couverts"]), set(CI.ACTES_TRACE))
        self.assertEqual(set(t1["tailles"]["par_famille"]), set(CI.FAMILLES))
        vals = list(t1["tailles"]["par_famille"].values())
        self.assertLessEqual(max(vals) - min(vals), 1)
        self.assertTrue(all(t1["controles"].values()), t1["controles"])
        self.assertEqual(t1["tailles"]["par_acte"]["demande"], 60)
        for t in t1["traces"]:
            self.assertTrue(t["rejeu_identique"], t["id"])
            self.assertTrue(t["rejeu_altere_different"], t["id"])
            self.assertGreaterEqual(len(t["evenements"]), 1)
            self.assertTrue(set(t["actes"]) <= set(CI.ACTES_TRACE))

    def test_mesure_nouvelles_sections_et_json_strict(self):
        m = self.mesure
        for section in ("semantique", "actions", "actions_stratifiees",
                        "ambiguite", "traces"):
            self.assertIn(section, m)
        self.assertTrue(all(m["controles"].values()), m["controles"])
        self.assertEqual(m["traces"]["n"], 60)
        self.assertEqual(m["actions_stratifiees"]["fuite"], 0)
        self.assertEqual(m["actions_stratifiees"]["tailles"]["par_split"],
                         {"train": 28, "dev": 28, "test": 28})
        self.assertEqual(m["actions_stratifiees"]["tailles"]["par_variante"],
                         {"base": 36, "surface": 36, "params": 12})
        self.assertTrue(m["ambiguite"]["semantique"]["gold_conserve"])
        self.assertEqual(m["ambiguite"]["semantique"]["n_variantes_total"], 1080)
        self.assertTrue(m["ambiguite"]["actions"]["gold_conserve"])
        self.assertEqual(m["ambiguite"]["actions"]["n_variantes"], 72)
        self.assertEqual(set(m["traces"]["actes_couverts"]), set(CI.ACTES_TRACE))
        self.assertTrue(all(m["traces"]["controles"].values()))
        self.assertTrue(any("T15/B13" in x for x in m["limites"]))
        self.assertTrue(any("gold" in x for x in m["limites"]))
        texte = json.dumps(m, allow_nan=False, ensure_ascii=False)
        self.assertNotIn("NaN", texte)
        self.assertNotIn("Infinity", texte)


if __name__ == "__main__":
    unittest.main(verbosity=2)
