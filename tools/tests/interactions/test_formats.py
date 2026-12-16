#!/usr/bin/env python3
"""test_formats.py — I01 : contrat BlocFormat, registre, miroir, invariance, refus, sondes."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import formats as F  # noqa: E402
from tools.interactions.commun import canon_json, empreinte  # noqa: E402


class TestFormats(unittest.TestCase):
    def setUp(self):
        self.docs = F._documents_mesure()
        self.corps = [{k: v for k, v in d.items() if not k.startswith("_")}
                      for d in self.docs[:6]]

    def test_registre_ferme(self):
        self.assertEqual(F.formats_ids(),
                         ["console-texte", "html", "json-rsn", "markdown", "xml", "csv"])
        r = F.lire("TITRE: x\n", "inconnu")
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "FORMAT_INCONNU")

    def test_miroir_et_invariance(self):
        for corps in self.corps:
            emp = empreinte(corps)
            for fid in F.formats_ids():
                r = F.rendre(corps, fid, langue="fr")
                self.assertTrue(r["ok"], (fid, r))
                self.assertEqual(r["empreinte"], emp)
                self.assertEqual(r["annotation"]["format"], fid)
                self.assertNotIn(fid, canon_json(r["corps"]))
                m = F.miroir(r["surface"], fid)
                self.assertTrue(m["ok"], (fid, m))
                self.assertTrue(m["miroir"]["exact"])
                rl = F.lire(r["surface"], fid)
                self.assertEqual(rl["corps"], corps)
                self.assertEqual(rl["empreinte"], emp)

    def test_annotation_hors_empreinte(self):
        corps = self.corps[0]
        r_html = F.rendre(corps, "html", langue="fr", annotation={"langue": "en"})
        r_json = F.rendre(corps, "json-rsn", langue="fr", annotation={"langue": "de"})
        self.assertEqual(r_html["empreinte"], r_json["empreinte"])
        self.assertEqual(r_html["annotation"]["format"], "html")
        self.assertEqual(r_json["annotation"]["format"], "json-rsn")

    def test_refus_nommes(self):
        cas = [
            (lambda: F.lire("", "console-texte"), "FORMAT_ILLISIBLE"),
            (lambda: F.lire("<html><body><h1>T</h1><blink>x</blink></body></html>", "html"),
             "FORMAT_ILLISIBLE"),
            (lambda: F.lire('{"type":"document","titre":"t","paragraphes":[],"liste":[],"x":1.5}',
                            "json-rsn"), "CORPS_FLOTTANT"),
            (lambda: F.rendre({"type": "document", "titre": "t", "paragraphes": [1.5],
                               "liste": []}, "html"), "CORPS_FLOTTANT"),
            (lambda: F.rendre({"type": "document", "titre": "t", "paragraphes": [],
                               "liste": [], "x": 1}, "html"), "CORPS_INVALIDE"),
            (lambda: F.lire("TITRE: x\n", None), None),  # la détection doit réussir
        ]
        for appel, code in cas:
            r = appel()
            if code is None:
                self.assertTrue(r["ok"])
            else:
                self.assertFalse(r["ok"])
                self.assertEqual(r["refus"]["code"], code)

    def test_detection(self):
        corps = self.corps[0]
        for fid in F.formats_ids():
            surface = F.rendre(corps, fid)["surface"]
            d = F.detecte(surface)
            self.assertTrue(d["ok"], (fid, d))
            self.assertEqual(d["format"], fid)
        self.assertFalse(F.detecte("ceci n'est aucun format")["ok"])

    def test_sondes(self):
        m = F.mesurer()
        self.assertEqual(m["miroir_exacts"], m["rendus"])
        self.assertEqual(m["invariance_exacte"], m["n_documents"])
        self.assertEqual(m["fuites_format"], 0)
        self.assertEqual(m["collisions"], 0)
        # Une sonde qui ne voit que le corps ne peut pas prédire le format : hasard.
        self.assertLessEqual(m["sonde_format"]["exactitude"], 0.5)
        # La sonde de classe, elle, doit réussir.
        self.assertGreaterEqual(m["sonde_classe"]["exactitude"], 0.75)
        self.assertTrue(all(m["refus"].values()), m["refus"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
