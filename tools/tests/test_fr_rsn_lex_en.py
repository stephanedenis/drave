#!/usr/bin/env python3
"""test_fr_rsn_lex_en.py — extension lexicale anglaise (morphologie + ridge)."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import fr_rsn  # noqa: E402
from tools import fr_rsn_lex_en as lexen  # noqa: E402


def _vec(atome_index: int):
    v = [0.0] * len(fr_rsn.ATOMES)
    v[atome_index] = 1.0
    return tuple(v)


class TestLexEn(unittest.TestCase):
    def test_morphologie_deterministe(self):
        degres = {"sleep": _vec(0), "nation": _vec(1), "study": _vec(2),
                  "run": _vec(3), "quick": _vec(4)}
        self.assertEqual(lexen.resoudre_morphologie("sleeps", degres)[1], "sleep")
        self.assertEqual(lexen.resoudre_morphologie("nations", degres)[1], "nation")
        self.assertEqual(lexen.resoudre_morphologie("studied", degres)[1], "study")
        self.assertEqual(lexen.resoudre_morphologie("running", degres)[1], "run")
        self.assertEqual(lexen.resoudre_morphologie("quickly", degres)[1], "quick")
        self.assertIsNone(lexen.resoudre_morphologie("xyzzy", degres))
        self.assertEqual(lexen.candidats_morphologiques("studies")[0], "study")
        self.assertEqual(lexen.resoudre_morphologie("sleeps", degres),
                         lexen.resoudre_morphologie("sleeps", degres))

    def test_derivation_controlee_pos(self):
        degres = {"happy": _vec(0), "beauty": _vec(1), "nature": _vec(2),
                  "govern": _vec(3), "produce": _vec(4), "effect": _vec(5)}
        self.assertEqual(lexen.resoudre_morphologie("happiness", degres, pos="NOUN")[1], "happy")
        self.assertEqual(lexen.resoudre_morphologie("beautiful", degres, pos="ADJ")[1], "beauty")
        self.assertEqual(lexen.resoudre_morphologie("natural", degres, pos="ADJ")[1], "nature")
        self.assertEqual(lexen.resoudre_morphologie("government", degres, pos="NOUN")[1], "govern")
        self.assertEqual(lexen.resoudre_morphologie("production", degres, pos="NOUN")[1], "produce")
        self.assertEqual(lexen.resoudre_morphologie("effective", degres, pos="ADJ")[1], "effect")
        # sans POS ou mauvais POS : pas de dérivation
        self.assertIsNone(lexen.resoudre_morphologie("beautiful", degres))
        self.assertIsNone(lexen.resoudre_morphologie("happiness", degres, pos="ADJ"))

    def test_ridge_petit_deterministe(self):
        degres = fr_rsn._instrument_en()["degres"]
        mots = sorted(degres)[:400]
        m1 = lexen.entrainer_ridge(degres, mots, dim=64, lam=10.0)
        m2 = lexen.entrainer_ridge(degres, mots, dim=64, lam=10.0)
        p1 = lexen.predire_ridge(m1, "nations")
        p2 = lexen.predire_ridge(m2, "nations")
        self.assertEqual(p1, p2)
        self.assertEqual(len(p1), len(fr_rsn.ATOMES))
        self.assertAlmostEqual(sum(p1), 1.0, places=6)
        self.assertTrue(all(x >= 0.0 for x in p1))

    def test_analyser_en_extension_optionnelle(self):
        texte = pathlib.Path(RACINE / "data/udhr/_eng.txt").read_text(encoding="utf-8")
        base = fr_rsn.analyser_en(texte, extension_lexicale="aucune")
        self.assertNotIn("extension_lexicale", base["annotation"])
        self.assertEqual(fr_rsn.realiser_fr(base, "complet"), texte)
        defaut = fr_rsn.analyser_en(texte)
        self.assertEqual(defaut, fr_rsn.analyser_en(texte, extension_lexicale=fr_rsn.EXTENSION_LEX_EN_DEFAUT))
        self.assertEqual(defaut["annotation"]["extension_lexicale"]["mode"], "morphologie")
        doc_m = fr_rsn.analyser_en(texte, extension_lexicale="morphologie")
        doc_mm = fr_rsn.analyser_en(texte, extension_lexicale="morphologie+modele")
        self.assertEqual(defaut, doc_m)
        for doc in (doc_m, doc_mm):
            self.assertEqual(doc["annotation"]["langue"], "eng")
            self.assertEqual(doc["annotation"]["couverture"] >= base["annotation"]["couverture"], True)
            self.assertEqual(doc["annotation"]["inconnu"] <= base["annotation"]["inconnu"], True)
            self.assertIn("extension_lexicale", doc["annotation"])
            self.assertEqual(fr_rsn.realiser_fr(doc, "complet"), texte)
            self.assertEqual(fr_rsn.analyser_en(texte, extension_lexicale=doc["annotation"]["extension_lexicale"]["mode"]), doc)
        self.assertGreaterEqual(doc_mm["annotation"]["couverture"], doc_m["annotation"]["couverture"])
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.analyser_en(texte, extension_lexicale="magique")
        self.assertEqual(cm.exception.code, "FR_RSN_EXTENSION")


if __name__ == "__main__":
    unittest.main()
