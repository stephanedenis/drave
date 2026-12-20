"""Tests du banc harnais local hors-ligne (tâches sandbox, oracle, baseline vide)."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import banc_harnais_local as B  # noqa: E402


class TestBancHarnaisLocal(unittest.TestCase):
    def test_oracle_passe_toutes_les_taches(self):
        d = B.executer_banc("oracle")
        self.assertEqual(d["n"], 12)
        self.assertEqual(d["reussis"], 12, d)
        self.assertEqual(d["taux"], 1.0)

    def test_vide_echoue_toutes_les_taches(self):
        d = B.executer_banc("vide")
        self.assertEqual(d["n"], 12)
        self.assertEqual(d["reussis"], 0, d)
        self.assertEqual(d["taux"], 0.0)

    def test_taches_uniques_et_en_allowlist(self):
        ts = B.taches()
        noms = [t["nom"] for t in ts]
        self.assertEqual(len(noms), len(set(noms)))
        self.assertTrue(all(t["nom"] for t in ts))
        self.assertTrue(all(t["oracle"] for t in ts))


if __name__ == "__main__":
    unittest.main(verbosity=2)
