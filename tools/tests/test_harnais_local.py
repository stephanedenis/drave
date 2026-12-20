"""Tests du harnais local hors-ligne (backend scripté, sandbox, refus, trace)."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import harnais_local as H  # noqa: E402


class TestHarnaisLocal(unittest.TestCase):
    def test_boucle_outils_et_trace(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = pathlib.Path(tmp) / "sandbox"
            racine.mkdir()
            (racine / "doc.md").write_text("Bonjour le monde.\n", encoding="utf-8")
            (racine / "verifier.py").write_text(
                "import pathlib\nassert 'Univers' in pathlib.Path('doc.md').read_text()\nprint('OK')\n",
                encoding="utf-8")
            reponses = [
                {"outil": "lire", "args": {"chemin": "doc.md"}},
                {"outil": "remplacer", "args": {"chemin": "doc.md", "ancien": "monde", "nouveau": "Univers"}},
                {"outil": "commande", "args": {"nom": "verifier"}},
                {"final": "Document mis à jour et vérifié."},
            ]
            backend = H.BackendScript(reponses)
            r = H.executer("Remplace monde par Univers dans doc.md puis vérifie.",
                           racine, backend, {"verifier": [sys.executable, "verifier.py"]})
            self.assertTrue(r["ok"], r)
            self.assertEqual(r["raison"], "final")
            self.assertEqual(r["etapes"], 4)
            self.assertIn("Univers", (racine / "doc.md").read_text(encoding="utf-8"))
            self.assertEqual(len(r["trace"]), 4)
            self.assertEqual(len(r["trace_sha256"]), 64)

    def test_refus_hors_sandbox_et_outil_inconnu(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = pathlib.Path(tmp) / "sandbox"
            racine.mkdir()
            backend = H.BackendScript([
                {"outil": "lire", "args": {"chemin": "../secret.txt"}},
                {"outil": "inconnu", "args": {}},
                {"final": "rien"},
            ])
            r = H.executer("test refus", racine, backend)
            self.assertTrue(r["ok"])
            self.assertTrue(r["trace"][0]["observation"]["erreur"].startswith("CHEMIN_REFUSE"))
            self.assertTrue(r["trace"][1]["observation"]["erreur"].startswith("OUTIL_INCONNU"))

    def test_commande_non_autorisee(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = pathlib.Path(tmp) / "sandbox"
            racine.mkdir()
            backend = H.BackendScript([
                {"outil": "commande", "args": {"nom": "rm"}},
                {"final": "ok"},
            ])
            r = H.executer("test", racine, backend, {})
            self.assertIn("COMMANDE_NON_AUTORISEE", r["trace"][0]["observation"]["erreur"])

    def test_backend_loopback_seulement(self):
        with self.assertRaises(H.RefusHarnais):
            H.BackendLlamaLocal("http://example.com:8000")
        with self.assertRaises(H.RefusHarnais):
            H.BackendLlamaLocal("https://127.0.0.1:8000")
        b = H.BackendLlamaLocal("http://127.0.0.1:8000")
        self.assertTrue(b.endpoint.endswith("/v1/chat/completions"))

    def test_extraction_json_tolere(self):
        self.assertEqual(H.extraire_json('```json\n{"final":"ok"}\n```'), {"final": "ok"})
        self.assertEqual(H.extraire_json('bla {"outil":"lire","args":{}} bla'), {"outil": "lire", "args": {}})
        self.assertIsNone(H.extraire_json("pas de json"))

    def test_plusieurs_actions_dans_une_reponse(self):
        self.assertEqual(
            H.extraire_jsons('{"outil":"ecrire","args":{}}\n{"outil":"commande","args":{}}'),
            [{"outil": "ecrire", "args": {}}, {"outil": "commande", "args": {}}])
        with tempfile.TemporaryDirectory() as tmp:
            racine = pathlib.Path(tmp) / "sandbox"
            racine.mkdir()
            (racine / "verifier.py").write_text(
                "import pathlib\nassert pathlib.Path('r.txt').read_text()=='42'\nprint('OK')\n",
                encoding="utf-8")
            reponse = ('{"outil":"ecrire","args":{"chemin":"r.txt","contenu":"42"}}\n'
                       '{"outil":"commande","args":{"nom":"verifier"}}')
            r = H.executer("t", racine, H.BackendScript([reponse, '{"final":"fait"}']),
                           {"verifier": [sys.executable, "verifier.py"]})
            self.assertTrue(r["ok"], r)
            self.assertEqual([t.get("outil") for t in r["trace"] if t.get("outil")],
                             ["ecrire", "commande"])
            self.assertTrue(r["trace"][1]["observation"]["ok"])

    def test_serveur_llama_refuse_modele_absent(self):
        with self.assertRaises(H.RefusHarnais):
            with H.ServeurLlamaLocal("/tmp/modele-absent-xyz.gguf"):
                pass

    def test_script_epuise_et_etapes(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = pathlib.Path(tmp) / "sandbox"
            racine.mkdir()
            r = H.executer("test", racine, H.BackendScript([]))
            self.assertFalse(r["ok"])
            self.assertEqual(r["raison"], "erreur_backend")
            r2 = H.executer("test", racine, H.BackendScript([{"outil": "lister", "args": {}}]),
                            max_etapes=1)
            self.assertFalse(r2["ok"])
            self.assertEqual(r2["raison"], "max_etapes")


if __name__ == "__main__":
    unittest.main(verbosity=2)
