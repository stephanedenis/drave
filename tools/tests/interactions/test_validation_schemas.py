#!/usr/bin/env python3
"""test_validation_schemas.py — A15 : module de validation des schémas."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import validation as V  # noqa: E402


class TestValidationSchemas(unittest.TestCase):
    def test_chargement_et_metadata(self):
        schemas = V.charger_schemas()
        self.assertGreaterEqual(len(schemas), 15)
        for nom, d in schemas.items():
            self.assertIsInstance(d, dict, nom)
            self.assertEqual(d.get("type"), "object", nom)
            self.assertIn("required", d, nom)
            self.assertIn("properties", d, nom)

    def test_validateur_reel(self):
        s = {"type": "object", "required": ["a", "b"],
             "additionalProperties": False,
             "properties": {"a": {"type": "string", "pattern": "^[a-z]+$"},
                            "b": {"type": "integer", "minimum": 0}}}
        self.assertEqual(V.valider({"a": "abc", "b": 2}, s), [])
        self.assertTrue(V.valider({"a": "ABC", "b": 2}, s))
        self.assertTrue(V.valider({"a": "abc", "b": -1}, s))
        self.assertTrue(V.valider({"a": "abc"}, s))
        self.assertTrue(V.valider({"a": "abc", "b": 2, "c": 1}, s))
        self.assertTrue(V.valider({"a": "abc", "b": True}, s))
        self.assertTrue(V.valider({"a": "abc", "b": 2.5}, s))
        s2 = {"oneOf": [{"type": "string"}, {"type": "integer"}]}
        self.assertEqual(V.valider("x", s2), [])
        self.assertTrue(V.valider(True, s2))

    def test_cli_liste_et_fichier(self):
        import subprocess, tempfile, json
        r = subprocess.run([sys.executable, "-m", "tools.interactions.validation",
                            "--liste"], capture_output=True, text=True, timeout=20,
                           cwd=str(RACINE))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("drave.diagnostic", r.stdout)
        self.assertIn("drave.reponse", r.stdout)
        with tempfile.TemporaryDirectory() as d:
            bon = pathlib.Path(d) / "bon.json"
            bon.write_text(json.dumps({"schema": "drave.diagnostic", "version": 1,
                                       "ok": True, "controles": [], "n_ok": 0,
                                       "n_total": 1}), encoding="utf-8")
            r1 = subprocess.run([sys.executable, "-m", "tools.interactions.validation",
                                 "--fichier", str(bon)], capture_output=True, text=True,
                                timeout=20, cwd=str(RACINE))
            self.assertEqual(r1.returncode, 0, r1.stderr)
            mauvais = pathlib.Path(d) / "mauvais.json"
            mauvais.write_text(json.dumps({"schema": "inconnu"}), encoding="utf-8")
            r2 = subprocess.run([sys.executable, "-m", "tools.interactions.validation",
                                 "--fichier", str(mauvais)], capture_output=True, text=True,
                                timeout=20, cwd=str(RACINE))
            self.assertEqual(r2.returncode, 1, r2.stderr)

    def test_enveloppe_et_schema_inconnu(self):
        schemas = V.charger_schemas()
        ok, err = V.valider_enveloppe({"schema": "inconnu"}, schemas)
        self.assertFalse(ok)
        self.assertIn("inconnu", err[0])
        # versions multiples conservées et sélectionnées par le champ version
        self.assertIn("drave.annotation@1", schemas)
        self.assertIn("drave.annotation@2", schemas)
        self.assertEqual(schemas["drave.annotation"]["properties"]["version"]["const"], 2)
        # une enveloppe simple valide
        from tools.interactions import socle as S
        r = S.Socle().enregistrer("Le chat dort.", langue="fr")
        ok2, err2 = V.valider_enveloppe(r, schemas)
        self.assertTrue(ok2, err2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
