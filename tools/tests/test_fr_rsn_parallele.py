#!/usr/bin/env python3
"""test_fr_rsn_parallele.py — banc T2 parallèle : égalité stricte jobs=1 vs jobs=2."""
from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import fr_rsn_parallele as par  # noqa: E402
from tools import traduction_rsn_t2_fr_rsn as t2  # noqa: E402


class TestParallele(unittest.TestCase):
    def test_egalite_stricte_jobs_1_2(self):
        train = ["The cat sleeps on the roof. The children are playing in the garden.\n"]
        tests = [
            "The cat sleeps on the roof; the children are playing in the garden.\n",
            "A dog runs in the field and the bird flies.\n",
            "The man eats bread and the woman drinks water.\n",
            "It is a sunny day and the children are happy.\n",
        ]
        table = t2.table_depuis_textes("\n\n".join(train) + "\n", "en")
        r1 = par.evaluer_langue_parallele("en", train, tests, jobs=1, table=table, taille_bloc=2)
        r2 = par.evaluer_langue_parallele("en", train, tests, jobs=2, table=table, taille_bloc=2)
        s1 = par._scientifique(r1)
        s2 = par._scientifique(r2)
        self.assertEqual(s1, s2)
        self.assertEqual(s1["n_paragraphes_test"], 4)
        self.assertEqual(s1["analyse"]["rsn_valides"], 4)
        self.assertEqual(s1["realisation_complet"]["texte_exact"], 4)
        self.assertEqual(r1["_rendement"]["jobs"], 1)
        self.assertEqual(r2["_rendement"]["jobs"], 2)


    def test_cache_table_invalidation_code(self):
        train = "The cat sleeps on the roof. The children are playing in the garden.\n"
        texte = "\n\n".join([train]) + "\n"
        with tempfile.TemporaryDirectory() as td:
            table, info = par.table_avec_cache("en", texte, pathlib.Path(td))
            self.assertTrue(info["tables_equivalentes"])
            self.assertTrue(pathlib.Path(info["fichier"]).exists())
            self.assertEqual(info["entrees"], len(table))
            self.assertGreater(info["duree_froide_s"], 0.0)
            self.assertGreaterEqual(info["duree_chaude_s"], 0.0)
            self.assertEqual(info["sha256_code"], par._empreinte_code_tables())
            charge = pathlib.Path(info["fichier"]).read_text(encoding="utf-8")
            self.assertEqual(__import__("json").loads(charge)["sha256_code"], info["sha256_code"])
            self.assertIn("fr-rsn-table-v2", "fr-rsn-table-v2")


if __name__ == "__main__":
    unittest.main()
