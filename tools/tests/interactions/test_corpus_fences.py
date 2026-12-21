"""Tests du filtre de blocs de code markdown dans le corpus réel interlingua."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import corpus_reel_interlingua as M  # noqa: E402


class TestCorpusFences(unittest.TestCase):
    def test_blocs_code_markdown_ignores(self):
        lignes = [
            (1, 0, "```bash"),
            (2, 0, "cd /tmp/projet && python3 outils/truc.py --option valeur \\"),
            (3, 0, "    --autre chose"),
            (4, 0, "```"),
            (5, 0, "Le texte réel du paragraphe doit rester présent dans le corpus."),
        ]
        paras = M._paragraphes(lignes, markdown=True)
        textes = [p["texte"] for p in paras]
        self.assertTrue(any("texte réel" in t for t in textes), textes)
        self.assertFalse(any("cd /tmp" in t for t in textes), textes)
        self.assertFalse(any("--autre" in t for t in textes), textes)
        paras2 = M._paragraphes([(1, 0, "cd /x && \\"), (2, 0, "Texte")], markdown=False)
        self.assertTrue(any("cd /x" in p["texte"] for p in paras2))

    def test_corpus_reel_extraits_plus_de_15_mots(self):
        cr = M.corpus_reel(90, 0)
        self.assertEqual(len(cr["documents"]), 90)
        for d in cr["documents"]:
            texte = d["corps"]["paragraphes"][0]
            self.assertGreater(len(texte.split()), 15, d["provenance"])


if __name__ == "__main__":
    unittest.main()
