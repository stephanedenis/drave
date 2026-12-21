#!/usr/bin/env python3
"""test_traduction_rsn_t2_fr_rsn.py — modules langue T2 fr/en portés par fr-RSN."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import fr_rsn  # noqa: E402
from tools import rsn_codec  # noqa: E402
from tools import traduction_rsn_t2_fr_rsn as t2  # noqa: E402


class TestT2FrRSN(unittest.TestCase):
    def test_fr_et_en_aller_retour(self):
        for langue, chemin, ann in (("fr", "data/udhr/_fra.txt", "fra"),
                                    ("en", "data/udhr/_eng.txt", "eng")):
            texte = (RACINE / chemin).read_text(encoding="utf-8")
            doc = t2.analyser(texte, langue)
            self.assertEqual(rsn_codec.verifier(doc), [])
            self.assertEqual(doc["annotation"]["langue"], ann)
            self.assertEqual(t2.realiser(doc, "complet"), texte)
            self.assertEqual(t2.realiser(doc, "sans_structure").count("\n") <= 5, True)

    def test_semantique_et_refus_langues(self):
        texte = "The cat sleeps on the roof. The children are playing in the garden.\n"
        table = t2.table_depuis_textes(texte, "en")
        self.assertTrue(table)
        doc = t2.analyser(texte, "en")
        sem = t2.realiser(doc, "semantique", table=table)
        self.assertNotEqual(sem, texte)
        self.assertTrue(sem.strip())
        self.assertIn(("∃", "NOUN"), table)
        nu = t2.realiser(doc, "semantique_nu", table=table)
        self.assertGreater(fr_rsn.chrf(sem, texte), fr_rsn.chrf(nu, texte))
        for langue in ("de", "es", "it"):
            with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
                t2.analyser("text", langue)
            self.assertEqual(cm.exception.code, "FR_RSN_LANGUE")
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            t2.realiser({"annotation": {"langue": "deu"}}, "complet")
        self.assertEqual(cm.exception.code, "FR_RSN_LANGUE")
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            t2.realiser(doc, "mode_inexistant")
        self.assertEqual(cm.exception.code, "FR_RSN_MODE")


if __name__ == "__main__":
    unittest.main()
