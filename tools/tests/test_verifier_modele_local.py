"""Tests du vérificateur de manifeste des modèles locaux."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import verifier_modele_local as V  # noqa: E402


class TestVerifierModeleLocal(unittest.TestCase):
    def test_manifeste_temporaire_present_absent(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = pathlib.Path(tmp)
            gguf = t / "m.gguf"
            gguf.write_bytes(b"abc")
            backend = t / "llama-server"
            backend.write_bytes(b"x")
            manifeste = t / "m.json"
            manifeste.write_text(json.dumps({
                "schema": "drave.modeles-locaux", "version": 1,
                "modeles": [{
                    "nom": "m", "chemin": str(gguf), "octets": 3,
                    "sha256": V.sha256_fichier(gguf), "licence": "Apache-2.0",
                }],
                "backend": {"llama_server": str(backend), "host": "127.0.0.1"},
            }), encoding="utf-8")
            r = V.verifier(manifeste, avec_sha=True)
            self.assertTrue(r["ok"], r)
            self.assertEqual(r["modeles"][0]["sha_ok"], True)
            gguf.write_bytes(b"abcd")
            r2 = V.verifier(manifeste)
            self.assertFalse(r2["ok"])
            self.assertFalse(r2["modeles"][0]["taille_ok"])

    def test_manifeste_reel_sans_sha(self):
        r = V.verifier(avec_sha=False)
        self.assertIn("modeles", r)
        self.assertTrue(r["backend_present"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
