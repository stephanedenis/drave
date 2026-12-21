#!/usr/bin/env python3
"""test_fr_rsn_lex_fr.py — extension morphologique française opt-in (F7)."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import fr_rsn  # noqa: E402
from tools import fr_rsn_lex_fr as lexfr  # noqa: E402


class TestLexFr(unittest.TestCase):
    def test_morphologie_fr_filtree_pos(self):
        degres = fr_rsn._instrument()["degres"]
        for mot, pos in (("libertés", "NOUN"), ("froidement", "ADV"),
                         ("dormait", "VERB"), ("partit", "VERB"),
                         ("étonné", "ADJ"), ("sociale", "NOUN")):
            r = lexfr.resoudre_morphologie_fr(mot, degres, pos=pos)
            self.assertIsNotNone(r, mot)
            self.assertIn(r[1], degres)
        self.assertIsNone(lexfr.resoudre_morphologie_fr("quelque", degres, pos="NOUN"))
        self.assertIsNone(lexfr.resoudre_morphologie_fr("sans", degres, pos="PREP"))
        self.assertIsNone(lexfr.resoudre_morphologie_fr("xyzzy", degres, pos="NOUN"))
        self.assertIsNone(lexfr.resoudre_morphologie_fr("mangeant", degres, pos="VERB"))

    def test_extension_fr_optionnelle(self):
        texte = (RACINE / "data/udhr/_fra.txt").read_text(encoding="utf-8")
        base = fr_rsn.analyser_fr(texte)
        self.assertEqual(base, fr_rsn.analyser_fr(texte, extension_lexicale_fr="aucune"))
        self.assertNotIn("extension_lexicale_fr", base["annotation"])
        self.assertEqual(fr_rsn.realiser_fr(base, "complet"), texte)
        ext = fr_rsn.analyser_fr(texte, extension_lexicale_fr="morphologie")
        self.assertEqual(ext, fr_rsn.analyser_fr(texte, extension_lexicale_fr="morphologie"))
        self.assertIn("extension_lexicale_fr", ext["annotation"])
        self.assertEqual(ext["annotation"]["extension_lexicale_fr"]["mode"], "morphologie")
        self.assertGreaterEqual(ext["annotation"]["couverture"], base["annotation"]["couverture"])
        self.assertEqual(fr_rsn.realiser_fr(ext, "complet"), texte)
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.analyser_fr(texte, extension_lexicale_fr="magique")
        self.assertEqual(cm.exception.code, "FR_RSN_EXTENSION")


if __name__ == "__main__":
    unittest.main()
