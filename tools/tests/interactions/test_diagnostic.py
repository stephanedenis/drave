#!/usr/bin/env python3
"""test_diagnostic.py — A26 : diagnostic de santé et contrôles négatifs."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import diagnostic as D  # noqa: E402


class TestDiagnostic(unittest.TestCase):
    def test_diagnostic_vert(self):
        d = D.diagnostic()
        self.assertEqual(d["schema"], "drave.diagnostic")
        self.assertEqual(d["version"], 1)
        self.assertTrue(d["ok"], [c for c in d["controles"] if not c["ok"]])
        self.assertGreaterEqual(d["n_total"], 12)
        self.assertEqual(d["n_ok"], d["n_total"])
        noms = {c["controle"] for c in d["controles"]}
        self.assertIn("formats_registre", noms)
        self.assertIn("dictionnaire_valide", noms)
        self.assertIn("refus_nomme_socle", noms)
        self.assertTrue(any(n.startswith("route_format:") for n in noms))
        self.assertTrue(any(n.startswith("route_action:") for n in noms))

    def test_schema_diagnostic(self):
        from tools.interactions import validation as V
        d = D.diagnostic()
        self.assertTrue(V.valider_enveloppe(d)[0], V.valider_enveloppe(d)[1])

    def test_porte(self):
        self.assertEqual(D.porte(), 0)

    def test_commande_console_diagnostic(self):
        import json, subprocess
        r = subprocess.run([sys.executable, "-m", "tools.interfaces.console", "--json",
                            "diagnostic"], capture_output=True, text=True, timeout=20,
                           cwd=str(RACINE))
        self.assertEqual(r.returncode, 0, r.stderr)
        rep = json.loads(r.stdout)
        self.assertEqual(rep["schema"], "drave.reponse")
        self.assertEqual(rep["commande"], "diagnostic")
        self.assertEqual(rep["statut"], "ok")
        self.assertTrue(rep["resultat"]["ok"])
        self.assertGreaterEqual(rep["resultat"]["n_ok"], 12)

    def test_dictionnaire_invalide_refuse(self):
        self.assertTrue(D._refus_dictionnaire_invalide())


if __name__ == "__main__":
    unittest.main(verbosity=2)
