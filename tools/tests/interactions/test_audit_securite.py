#!/usr/bin/env python3
"""test_audit_securite.py — A39 : l'audit statique + HTTP passe et son détecteur échoue sur un cas sale."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import audit_securite as A  # noqa: E402


class TestAuditSecurite(unittest.TestCase):
    def test_controles_tous_vrais(self):
        m = A.auditer()
        self.assertEqual(m["schema"], "drave.mesure.securite")
        self.assertEqual(m["version"], 1)
        self.assertGreaterEqual(m["total"], 10)
        self.assertEqual(m["ok"], m["total"])
        self.assertTrue(all(m["controles"].values()), m["controles"])
        self.assertTrue(m["controles"]["statique_serveur_sans_exec"])
        self.assertTrue(m["controles"]["http_jeton_valide_non_divulgue"])

    def test_controle_negatif_detecteur(self):
        self.assertFalse(A._serveur_sans_exec("os.system('id')"))
        self.assertFalse(A._vues_sans_dynamique("el.innerHTML = x"))
        self.assertFalse(A._vues_sans_dynamique("fetch('https://cdn.example/x')"))
        self.assertTrue(A._serveur_sans_exec("print('ok')"))

    def test_porte_et_mesure(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "mesure.json"
            rc = A.main(["--porte", "--mesure", str(p)])
            self.assertEqual(rc, 0)
            m = json.loads(p.read_text(encoding="utf-8"))
            self.assertEqual(m["schema"], "drave.mesure.securite")
            self.assertEqual(m["ok"], m["total"])
            self.assertIsInstance(m["controles"], dict)


if __name__ == "__main__":
    unittest.main()
