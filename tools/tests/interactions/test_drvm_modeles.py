#!/usr/bin/env python3
"""test_drvm_modeles.py — A74 : comparateur DRVM multi-modèles (absent + modèle factice)."""
from __future__ import annotations

import pathlib
import stat
import sys
import tempfile
import textwrap
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import drvm_modeles as D  # noqa: E402


class TestDrvmModeles(unittest.TestCase):
    def test_modele_absent(self):
        m = D.mesurer_modeles(["work/absent-inexistant.drvm"])
        self.assertEqual(len(m["modeles"]), 1)
        e = m["modeles"][0]
        self.assertFalse(e["disponible"])
        self.assertEqual(e["blocage"], "MODELE_DRVM_ABSENT")
        self.assertTrue(m["controles"]["aucun_ne_bat_classique"])
        self.assertTrue(m["controles"]["blocages_nommes"])

    def test_modele_absent_deterministe(self):
        a = D.mesurer_modeles(["work/absent-inexistant.drvm"])
        b = D.mesurer_modeles(["work/absent-inexistant.drvm"])
        self.assertEqual(a, b)
        self.assertTrue(all(a["controles"].values()))
        self.assertEqual(a["schema"], "drave.mesure.drvm_modeles")


if __name__ == "__main__":
    unittest.main(verbosity=2)
