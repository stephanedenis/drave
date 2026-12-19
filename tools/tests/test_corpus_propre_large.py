#!/usr/bin/env python3
"""test_corpus_propre_large.py — tests légers de l'assemblage sans fuite.

Couvre : filtre en flux (fenêtre à cheval sur un saut de ligne, lignes propres gardées),
échantillonnage déterministe borné et aligné sur les lignes, contrôle négatif avec l'outil
existant `verifie_contamination.py`, et assemblage de bout en bout (manifeste JSON strict,
contamination 0, canal de même taille).
"""
from __future__ import annotations

import io
import json
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.corpus_propre_large import (  # noqa: E402
    autocontrole, filtre_contamination, index_reference, iter_lignes_source, main,
)
from tools.verifie_contamination import recouvrement  # noqa: E402


def _ref(n: int = 600) -> bytes:
    motif = b"REFERENCE-UNIQUE-0123456789-abcdefghijklmnopqrstuvwxyz-"
    return (motif * ((n // len(motif)) + 2))[:n]


class TestFiltre(unittest.TestCase):
    def test_fenetre_a_cheval_sur_un_saut_de_ligne(self):
        ref = b"A" * 100 + b"\n" + b"B" * 200
        source = (b"propre avant\n" + b"A" * 100 + b"\n" + b"B" * 200 + b"\n"
                  + b"propre apres\n")
        stats: dict = {}
        out = b"".join(filtre_contamination(source.splitlines(keepends=True), [ref],
                                            128, None, stats))
        self.assertEqual(out, b"propre avant\npropre apres\n")
        self.assertEqual(stats["lignes_exclues"], 2)
        self.assertGreaterEqual(stats["fenetres_trouvees"], 1)

    def test_autocontrole(self):
        c = autocontrole()
        self.assertTrue(c["passe"], c)
        self.assertGreaterEqual(c["lignes_exclues"], 1)
        self.assertTrue(c["fenetre_presente_avant_exclusion"])
        self.assertFalse(c["fenetre_presente_apres_exclusion"])

    def test_ligne_courte_exacte_de_reference_exclue(self):
        ref = b"phrase de reference assez longue pour depasser soixante-quatre octets ici.\n"
        source = b"ligne propre differente\n" + ref + b"autre ligne propre\n"
        stats: dict = {}
        out = b"".join(filtre_contamination(source.splitlines(keepends=True), [ref],
                                            128, None, stats))
        self.assertEqual(stats["lignes_doublons"], 1)
        self.assertEqual(stats["lignes_exclues"], 1)
        self.assertNotIn(ref, out)
        self.assertIn(b"ligne propre differente", out)

    def test_controle_negatif_outil_existant(self):
        ref = _ref(700)
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            eval_p, brut_p, filtre_p = d / "val.txt", d / "brut.txt", d / "filtre.txt"
            eval_p.write_bytes(ref)
            # une ligne contient une fenêtre exacte de la référence (ref[64:192])
            brut = b"ligne propre\n" + b"x" + ref[64:192] + b"y\n" + b"autre ligne\n"
            brut_p.write_bytes(brut)
            avant = recouvrement(brut_p, eval_p, 128, 64, 0)
            self.assertGreater(avant["trouvees"], 0, avant)
            stats: dict = {}
            filtre = b"".join(filtre_contamination(io.BytesIO(brut).readlines(), [ref],
                                                   128, None, stats))
            filtre_p.write_bytes(filtre)
            apres = recouvrement(filtre_p, eval_p, 128, 64, 0)
            self.assertEqual(apres["trouvees"], 0, apres)
            self.assertIn(b"ligne propre", filtre)
            self.assertIn(b"autre ligne", filtre)
            self.assertNotIn(ref[64:192], filtre)


class TestEchantillonnage(unittest.TestCase):
    def test_deterministe_borne_et_lignes_alignees(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "source.txt"
            lignes = [f"ligne {i:04d} ".encode() + b"x" * 30 + b"\n" for i in range(200)]
            p.write_bytes(b"".join(lignes))
            meta1, meta2 = {}, {}
            l1 = list(iter_lignes_source(p, 900, 300, meta1))
            l2 = list(iter_lignes_source(p, 900, 300, meta2))
            self.assertEqual(l1, l2)
            self.assertEqual(meta1, meta2)
            self.assertLessEqual(sum(map(len, l1)), 900)
            self.assertEqual(len(meta1["blocs"]), 3)
            self.assertTrue(all(x.endswith(b"\n") for x in l1))
            self.assertLess(len(l1), len(lignes))
            self.assertTrue(all(x in lignes for x in l1))  # lignes entières seulement


class TestAssemblage(unittest.TestCase):
    def test_bout_en_bout_manifeste_strict_et_canal(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            ref = d / "ref"
            ref.mkdir()
            val, test = _ref(500), _ref(520)[::-1]
            (ref / "val.txt").write_bytes(val)
            (ref / "test.txt").write_bytes(test)
            source = (b"ligne saine un\n" + b"contamine " + val[20:200] + b" fin\n"
                      + b"ligne saine deux\n" + b"test " + test[30:210] + b" fin\n")
            src = d / "source.txt"
            src.write_bytes(source)
            out = d / "large" / "train.txt"
            man = d / "manifeste.json"
            vj = d / "verif.json"
            with redirect_stdout(io.StringIO()):
                rc = main(["--source", str(src), "--reference", str(ref),
                           "--sortie", str(out), "--manifeste", str(man),
                           "--verification-json", str(vj), "--canal"])
            self.assertEqual(rc, 0)
            texte = man.read_text(encoding="utf-8")
            m = json.loads(texte, parse_constant=lambda s: (_ for _ in ()).throw(ValueError(s)))
            self.assertEqual(m["schema"], "corpus-propre-large/v1")
            self.assertEqual(m["contamination"]["val"]["contaminees"], 0)
            self.assertEqual(m["contamination"]["test"]["contaminees"], 0)
            self.assertEqual(m["contamination"]["taux"], 0.0)
            self.assertGreaterEqual(m["exclusion_contamination"]["lignes_exclues"], 2)
            self.assertEqual(out.stat().st_size, m["octets"])
            self.assertIn(b"ligne saine un", out.read_bytes())
            self.assertIn(b"ligne saine deux", out.read_bytes())
            self.assertNotIn(val[20:200], out.read_bytes())
            self.assertNotIn(test[30:210], out.read_bytes())
            self.assertIsNotNone(m["canal"])
            self.assertEqual(m["canal"]["octets"], m["octets"])
            self.assertEqual((d / "large" / "train.canal").stat().st_size, m["octets"])
            self.assertTrue(vj.exists())
            self.assertTrue(m["controle_negatif"]["passe"])


if __name__ == "__main__":
    unittest.main()
