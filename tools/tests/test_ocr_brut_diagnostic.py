#!/usr/bin/env python3
"""test_ocr_brut_diagnostic.py — tests rapides de tools/ocr_brut_diagnostic.py (N6.7).

    python3 tools/tests/test_ocr_brut_diagnostic.py
"""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

from PIL import Image

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import ocr_brut_diagnostic as od  # noqa: E402


class TestLocalisationEtRefus(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.td.name)
        self.pdf = self.dir / "doc.pdf"
        self.pdf.write_bytes(b"%PDF-1.4\n")
        self.termes = self.dir / "termes.jsonl"
        self.index = self.dir / "index.jsonl"
        self.termes.write_text(json.dumps({
            "id": "4167db004ad76d13", "path": str(self.pdf), "relpath": "x.pdf",
            "langue": "fra", "pages": 40}) + "\n", encoding="utf-8")
        self.index.write_text(json.dumps({
            "id": "4167db004ad76d13", "hash": "a" * 64}) + "\n", encoding="utf-8")

    def tearDown(self):
        self.td.cleanup()

    def test_localiser_document_ok(self):
        doc = od.localiser_document("4167db004ad76d13", self.termes, self.index)
        self.assertEqual(doc["pdf"], self.pdf)
        self.assertEqual(doc["termes"]["pages"], 40)
        self.assertEqual(doc["index"]["hash"], "a" * 64)

    def test_id_absent_et_pdf_absent(self):
        with self.assertRaises(od.RefusDiagnostic) as ctx:
            od.localiser_document("0000000000000000", self.termes, self.index)
        self.assertEqual(ctx.exception.code, "DOCUMENT_INTROUVABLE")
        self.pdf.unlink()
        with self.assertRaises(od.RefusDiagnostic) as ctx:
            od.localiser_document("4167db004ad76d13", self.termes, self.index)
        self.assertEqual(ctx.exception.code, "PDF_ABSENT")


class TestMesuresEtPretraitements(unittest.TestCase):
    def test_mesures_et_refus_nomme(self):
        textes = ["  COOL\n", "FREE  NEW\n", "sos\n"]
        m = od.mesurer_texte(textes)
        self.assertEqual(m["caracteres_utiles"], len("COOL FREE NEW sos"))
        self.assertEqual(m["caracteres_campagne_bruts"], len("COOL FREE NEW sos"))
        self.assertEqual(m["lignes_non_vides"], 3)
        self.assertEqual(m["sha256_texte"], od._sha256("\n".join(textes)))
        m2 = od.mesurer_texte(["", "COOL\n", ""])
        self.assertEqual(m2["caracteres_campagne_bruts"], len(" COOL "))
        self.assertEqual(m2["caracteres_utiles"], 4)
        with self.assertRaises(od.RefusDiagnostic) as ctx:
            od.exiger_texte("court", "test")
        self.assertEqual(ctx.exception.code, "OCR_VIDE")
        self.assertEqual(od.exiger_texte("x" * 50, "test"), "x" * 50)

    def test_ecrire_refuse_sans_fichier(self):
        with tempfile.TemporaryDirectory() as td:
            sortie = pathlib.Path(td) / "out"
            with self.assertRaises(od.RefusDiagnostic):
                od.ecrire_texte_valide("", sortie, "negatif")
            self.assertFalse((sortie / "negatif.txt").exists())

    def test_preparer_image_binarisation_et_rotation(self):
        with tempfile.TemporaryDirectory() as td:
            td = pathlib.Path(td)
            src = td / "src.png"
            im = Image.new("L", (20, 10), 240)
            for x in range(5, 15):
                for y in range(2, 8):
                    im.putpixel((x, y), 10)
            im.save(src)
            essai_bin = {"mode": "gris", "binarisation": "mediane", "rotation": 0}
            out1 = od.preparer_image(src, essai_bin, td / "a.png")
            out2 = od.preparer_image(src, essai_bin, td / "b.png")
            self.assertEqual(out1.read_bytes(), out2.read_bytes())
            img = Image.open(out1)
            self.assertEqual(img.size, (20, 10))
            self.assertEqual(img.getpixel((0, 0)), 255)
            self.assertEqual(img.getpixel((7, 4)), 0)
            essai_rot = {"mode": "gris", "binarisation": "aucune", "rotation": 90}
            rot = Image.open(od.preparer_image(src, essai_rot, td / "r.png"))
            self.assertEqual(rot.size, (10, 20))

    def test_json_strict_refuse_nan(self):
        self.assertIn('"x": 1', od.dumps_strict({"x": 1}))
        with self.assertRaises(ValueError):
            od.dumps_strict({"x": float("nan")})


class TestEssaisEtControle(unittest.TestCase):
    def test_liste_essais_couvre_preprocessings(self):
        noms = [e["nom"] for e in od.ESSAIS]
        for attendu in ["brut_150", "brut_200", "brut_300", "gris_300_psm6",
                        "binarise_300_psm6", "binarise_600_psm6", "binarise_600_psm10",
                        "binarise_300_psm6_rot90", "binarise_300_psm6_rot180",
                        "binarise_300_psm6_rot270"]:
            self.assertIn(attendu, noms)
        self.assertEqual(od.SEUIL_SUBSTANTIEL_PAR_PAGE, 50.0)

    def test_essai_et_rejeu_identiques_ocr_factice(self):
        with tempfile.TemporaryDirectory() as td:
            td = pathlib.Path(td)
            pdf = od.creer_pdf_vide(td / "vide.pdf")
            images = od.rendre_pages(pdf, 1, 150, td / "rendu")
            essai = od.ESSAIS[0]
            premier = od.executer_essai_images(images, essai, td / "atelier")
            self.assertEqual(premier["pages"], 1)
            self.assertEqual(premier["caracteres_utiles"], 0)
            with mock.patch.object(od, "ocr_image", return_value=("A" * 12 + "\n", 0.01)):
                un = od.executer_essai(pdf, essai, 1, td / "r1", td / "a1")
                rejeu = od.rejouer_essai(pdf, essai, 1, un)
            self.assertTrue(rejeu["identique"])
            self.assertEqual(rejeu["sha256_1"], rejeu["sha256_2"])
            un["sha256_texte"] = "0" * 64
            with mock.patch.object(od, "ocr_image", return_value=("A" * 12 + "\n", 0.01)):
                faux = od.rejouer_essai(pdf, essai, 1, un)
            self.assertFalse(faux["identique"])

    @unittest.skipUnless(od.TESSERACT.is_file(), "tesseract local absent")
    def test_controle_negatif_pdf_vide(self):
        res = od.controle_negatif_pdf_vide()
        self.assertEqual(res["code_obtenu"], "OCR_VIDE")
        self.assertFalse(res["fichier_txt_ecrit"])
        self.assertTrue(res["ok"])


if __name__ == "__main__":
    unittest.main()
