#!/usr/bin/env python3
"""test_i10b.py — A4 : parité étendue console/API et mapping des refus."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import mesure_i10b as M  # noqa: E402


class TestI10b(unittest.TestCase):
    def test_mesure_etendue(self):
        m = M.mesurer()
        ok, erreurs = M._porte(m)
        self.assertTrue(ok, erreurs)
        self.assertGreaterEqual(m["parite_total"], 20)
        self.assertGreaterEqual(m["parite_total"], 27)
        self.assertEqual(m["refus_ok"], m["refus_total"])
        self.assertTrue(m["securite_inchangee"])
        self.assertTrue(m["socle_lire"]["ok"])
        # la commande inconnue reste une erreur d'usage 400, le métier un 422, la dépendance un 503
        par_nom = {x["cas"]: x for x in m["refus"]}
        self.assertEqual(par_nom["usage_commande_inconnue"]["http"], 400)
        self.assertEqual(par_nom["metier_format_inconnu"]["http"], 422)
        self.assertEqual(par_nom["dependance_professeur"]["http"], 503)


if __name__ == "__main__":
    unittest.main(verbosity=2)
