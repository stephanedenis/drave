#!/usr/bin/env python3
"""test_i07_robustesse.py — A3/I07 : 60 docs, 3 classes, 5 folds, seuils pré-enregistrés."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import corpus_interactions as C  # noqa: E402


class TestRobustesseI07(unittest.TestCase):
    def test_corpus_robuste_deterministe(self):
        a = C.documents_formats_robustes(60)
        b = C.documents_formats_robustes(60)
        self.assertEqual(a, b)
        self.assertEqual(len(a), 60)
        self.assertEqual(len({d["_classe"] for d in a}), 3)
        self.assertEqual(len({d["_fold"] for d in a}), 5)
        for f in range(5):
            self.assertEqual(sum(1 for d in a if d["_fold"] == f), 12)

    def test_mesure_robuste(self):
        m = C.mesurer_robustesse()
        self.assertEqual(m["n_docs"], 60)
        self.assertEqual(len(m["classes"]), 3)
        self.assertEqual(m["folds"], 5)
        self.assertEqual(m["controles"], {k: True for k in m["controles"]})
        r = m["agregats"]
        self.assertLessEqual(r["format_max"], C.SEUILS_ROBUSTESSE["format_max"])
        self.assertGreaterEqual(r["format_fuite_min"], C.SEUILS_ROBUSTESSE["fuite_min"])
        self.assertGreaterEqual(r["classe_min"], C.SEUILS_ROBUSTESSE["classe_min"])
        self.assertLessEqual(r["classe_melangee_max"], C.SEUILS_ROBUSTESSE["melangee_max"])
        self.assertEqual(m["invariance"], 60)
        self.assertEqual(m["collisions"], 0)
        self.assertEqual(m["actions"]["interpretations_ok"], m["actions"]["surfaces"])
        self.assertEqual(m["actions"]["parite"], m["actions"]["n"])

    def test_seuils_present(self):
        m = C.mesurer_robustesse()
        self.assertEqual(m["seuils_pre_enregistres"], C.SEUILS_ROBUSTESSE)


if __name__ == "__main__":
    unittest.main(verbosity=2)
