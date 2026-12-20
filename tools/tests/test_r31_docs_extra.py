"""Tests de tools/r31_docs_extra.py (génération locale déterministe, sans collision)."""
from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import r31_docs_extra as E  # noqa: E402


class TestR31DocsExtra(unittest.TestCase):
    def test_generation_minimale_et_ecriture(self):
        res = E.generer_extra(graine=E.GRAINE_DEFAUT, documents=8)
        self.assertGreaterEqual(res["meta"]["documents_gardes"], 1)
        self.assertEqual(len(res["pos"]), 4 * res["meta"]["documents_gardes"])
        self.assertTrue(all(x["split"] == "train" for x in res["pos"] + res["neg"]))
        self.assertTrue(all(x["doc_id"].startswith("doc1") for x in res["pos"]))
        with tempfile.TemporaryDirectory() as tmp:
            base = pathlib.Path(tmp) / "train-neg.jsonl"
            E.ecrire_jsonl(base, [])
            meta = E.ecrire_sortie(res, pathlib.Path(tmp) / "out", base)
            self.assertEqual(meta["documents_gardes"], res["meta"]["documents_gardes"])
            self.assertTrue((pathlib.Path(tmp) / "out/train-neg-extra.jsonl").is_file())
            self.assertEqual(meta["collisions_codes"], 0)
            self.assertEqual(meta["collisions_maisons"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
