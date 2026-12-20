"""Tests de tools/porte_hors_ligne.py : sockets produit et porte hors-ligne."""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import porte_hors_ligne as P  # noqa: E402


class TestPorteHorsLigne(unittest.TestCase):
    def test_sockets_produit_interdites(self):
        r = P.verifier_sockets_produit()
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["code"], 0)
        self.assertEqual(r["source"], "heuristique")
        self.assertFalse(r["deepseek"])

    def test_json_strict(self):
        tmp = pathlib.Path("/tmp/test-porte-hors-ligne.json")
        r = {"ok": True, "x": 1.5, "texte": "hors-ligne"}
        P._json_strict(tmp, r)
        self.assertEqual(json.loads(tmp.read_text(encoding="utf-8")), r)
        tmp.unlink(missing_ok=True)
        with self.assertRaises(ValueError):
            P._json_strict(tmp, {"bad": float("nan")})

    def test_porte_sans_modele(self):
        r = P.porte(sans_modele=True)
        self.assertTrue(r["ok"], json.dumps(r, ensure_ascii=False)[:1200])
        ns = r["namespace"]
        self.assertTrue(ns["ok"])
        self.assertTrue(ns["controles"]["externe_bloque"]["ok"])
        self.assertTrue(ns["controles"]["loopback"]["ok"])
        self.assertTrue(ns["controles"]["cli_produit"]["ok"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
