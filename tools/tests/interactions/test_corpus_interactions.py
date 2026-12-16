#!/usr/bin/env python3
"""test_corpus_interactions.py — I07 : corpus, sondes, contrôles négatifs, refus."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import corpus_interactions as C  # noqa: E402
from tools.interactions import formats as F  # noqa: E402


class TestCorpusInteractions(unittest.TestCase):
    def test_mesure_et_controles(self):
        m = C.mesurer()
        f, s, a = m["formats"], m["sondes"], m["actions"]
        self.assertEqual(f["paires_equivalentes_ok"], f["documents"])
        self.assertEqual(f["collisions"], 0)
        self.assertTrue(m["controles"]["sonde_format_au_hasard"],
                        s["format"])
        self.assertTrue(m["controles"]["sonde_format_fuite_attrapee"],
                        s["format_fuite"])
        self.assertTrue(m["controles"]["sonde_classe_reussit"], s["classe"])
        self.assertTrue(m["controles"]["sonde_classe_melangee_chute"],
                        s["classe_melangee"])
        self.assertEqual(a["interpretations_ok"], a["surfaces"])
        self.assertEqual(a["parite_actions"], a["n"])
        self.assertTrue(all(a["refus"].values()), a["refus"])

    def test_corpus_deterministe(self):
        a = C.corpus_formats()
        b = C.corpus_formats()
        self.assertEqual(a["documents"], b["documents"])
        self.assertEqual(len(a["surfaces"]), 12 * len(F.formats_ids()))
        ca = C.corpus_actions()
        self.assertEqual(len(ca["actions"]), 12)
        self.assertEqual(len(ca["surfaces"]), 36)


if __name__ == "__main__":
    unittest.main(verbosity=2)
