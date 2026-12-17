#!/usr/bin/env python3
"""test_fuzz_formats_lire_surfaces.py — A296 : surfaces malformées lues par les 6 formats.

120 surfaces déterministes (seed 20261217 : surrogates isolés, NUL, contrôles, JSON cassé,
XML/CSV/Markdown/HTML/console, Unicode long) ; `F.lire`, `F.miroir`, `F.detecte` ne lèvent
jamais d'exception, rendent une enveloppe `ok` booléen + refus nommé si faux, sont
déterministes ; contrôle négatif 15 surfaces invalides ; contrôle positif 6 formats canoniques.
"""
from __future__ import annotations

import json
import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import formats as F  # noqa: E402

SEED = 20261217
GEANT = "1" + "0" * 5000


def _surfaces() -> list[str]:
    rng = random.Random(SEED)
    fixes = [
        "", " ", "\x00", "x\ud800y", "\udfff", "TITRE: \ud800\n",
        "<html><p>\ud800</p></html>", "type,valeur\nTITRE,\ud800\n", "# \ud800",
        '{"a":\ud800}', '{"a":' + GEANT + '}', "<?xml version=\"1.0\"?><document>"
        "<titre>\ud800</titre><paragraphes/><liste/></document>",
        "TITRE: x\nPARAGRAPHE: y\n", "type,valeur\nTITRE,x\n", "# titre\n\ntexte\n",
        "<!DOCTYPE html><html><body><h1>x</h1></body></html>",
        "<!DOCTYPE document><document><titre>T</titre><paragraphes/><liste/></document>",
        "\ud800" * 2000, "\x00" * 100, "a" * 5000,
    ]
    pieces = ["\ud800", "\udfff", "\x00", "\x01", "TITRE: ", "type,valeur\n", "# ", "<p>",
              "{", "\"a\":", ",", "\r\n", "é", "😀", "a" * 50, GEANT]
    out = list(fixes)
    while len(out) < 120:
        n = rng.randint(0, 4)
        out.append("".join(rng.choice(pieces) for _ in range(n)))
    return out


class TestFuzzFormatsLireSurfaces(unittest.TestCase):
    def test_surfaces_malformees_sans_exception(self):
        for i, s in enumerate(_surfaces()):
            for nom, appel in (
                ("lire", lambda s=s: F.lire(s)),
                ("miroir", lambda s=s: F.miroir(s)),
                ("detecte", lambda s=s: F.detecte(s)),
                ("lire-xml", lambda s=s: F.lire(s, "xml")),
                ("lire-csv", lambda s=s: F.lire(s, "csv")),
            ):
                with self.subTest(i=i, appel=nom):
                    try:
                        r = appel()
                    except Exception as exc:  # noqa: BLE001
                        self.fail(f"{nom} sur {s!r} : exception {type(exc).__name__}: {exc}")
                    self.assertIsInstance(r, dict)
                    self.assertIs(type(r.get("ok")), bool, r)
                    if not r["ok"]:
                        refus = r.get("refus")
                        self.assertIsInstance(refus, dict)
                        self.assertIsInstance(refus.get("code"), str)
                        self.assertTrue(refus["code"])
                        self.assertIsInstance(refus.get("message"), str)
                        self.assertTrue(refus["message"])
                    # déterminisme
                    self.assertEqual(r, appel())

    def test_controle_negatif_surfaces_invalides(self):
        invalides = ["", "x", "\x00", "\ud800", "x\ud800y", "TITRE: \ud800\n",
                     "type,valeur\nTITRE,\ud800\n", '{"a":\ud800}', "{\"a\":1}",
                     "<html><p>\ud800</p></html>", "# \ud800", "\ud800" * 100,
                     "<document><titre>\ud800</titre></document>", "a" * 10000,
                     "<?xml version=\"1.0\"?><document><titre>x</titre></document>"]
        self.assertEqual(len(invalides), 15)
        for s in invalides:
            for fn, args in ((F.lire, (s,)), (F.lire, (s, "html")), (F.miroir, (s,))):
                r = fn(*args)
                self.assertIsInstance(r, dict)
                self.assertIs(type(r.get("ok")), bool)

    def test_controle_positif_six_formats(self):
        corps = {"type": "document", "titre": "T", "paragraphes": ["p"], "liste": ["l"]}
        for fid in F.formats_ids():
            r = F.rendre(corps, fid)
            self.assertTrue(r["ok"], (fid, r))
            rl = F.lire(r["surface"], fid)
            self.assertTrue(rl["ok"], (fid, rl))
            self.assertEqual(rl["corps"], corps, fid)
            rd = F.detecte(r["surface"])
            self.assertTrue(rd["ok"], (fid, rd))
            self.assertEqual(rd["format"], fid, (fid, rd))


if __name__ == "__main__":
    unittest.main(verbosity=2)
