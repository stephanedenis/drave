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
