#!/usr/bin/env python3
"""test_ocr_brut.py — tests rapides de tools/ocr_brut.py (limite N6.7).

Couvre :
  * sélection échantillon déterministe (fra, 1..5 pages, unique par id, tri par id) ;
  * sélection campagne = 76 contenus uniques (hash ocr-index), sans lancer d'OCR ;
  * refus nommés : PDF absent, langue non fra, pages 0, PDF sans pages, OCR vide ;
  * contrôle négatif : un fichier texte/non-PDF ou vide n'écrit aucun .txt et sort en
    erreur (manifeste en refus, pas de succès silencieux) ;
  * manifeste JSON strict (sha256, octets, pages, durée, source) et stabilité au rejeu ;
  * un OCR réel d'un document de l'échantillon (1 page, ~3 s) rejoué à l'identique.

    python3 tools/tests/test_ocr_brut.py
    python3 -m pytest tools/tests/test_ocr_brut.py
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import ocr_brut as ob  # noqa: E402

OUTIL = RACINE / "tools/ocr_brut.py"


def _json_strict(texte: str):
    obj = json.loads(texte)
    json.dumps(obj, ensure_ascii=False, allow_nan=False)
    return obj


def _ecrire_jsonl(chemin: pathlib.Path, lignes: list[dict]) -> None:
    chemin.write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in lignes),
        encoding="utf-8",
    )


class TestSelection(unittest.TestCase):
    def test_echantillon_deterministe_synthetique(self):
        lignes = [
            {"id": "b", "langue": "fra", "pages": 2, "path": "/x/b.pdf"},
            {"id": "a", "langue": "fra", "pages": 5, "path": "/x/a.pdf"},
            {"id": "a", "langue": "fra", "pages": 1, "path": "/x/a_doublon.pdf"},
            {"id": "c", "langue": "eng", "pages": 1, "path": "/x/c.pdf"},
            {"id": "d", "langue": "fra", "pages": 0, "path": "/x/d.pdf"},
            {"id": "e", "langue": "fra", "pages": 6, "path": "/x/e.pdf"},
            {"id": "f", "langue": "fra", "pages": 1, "path": "/x/f.pdf"},
        ]
        sel = ob.selectionner_echantillon(lignes, 2)
        self.assertEqual([x["id"] for x in sel], ["a", "b"])
        self.assertEqual(len({x["id"] for x in sel}), 2)
        self.assertTrue(all(x["langue"] == "fra" and 1 <= x["pages"] <= 5 for x in sel))
        # L'ordre d'entrée ne change pas la sélection.
        sel_inv = ob.selectionner_echantillon(list(reversed(lignes)), 2)
        self.assertEqual([x["id"] for x in sel_inv], ["a", "b"])
        with self.assertRaises(ob.RefusOCR) as cm:
            ob.selectionner_echantillon(lignes, 10)
        self.assertEqual(cm.exception.code, "ECHANTILLON_INSUFFISANT")
        with self.assertRaises(ob.RefusOCR) as cm:
            ob.selectionner_echantillon(lignes, 0)
        self.assertEqual(cm.exception.code, "ECHANTILLON_INVALIDE")

    def test_echantillon_reel_3_documents(self):
        if not ob.TERMES_DEFAUT.is_file():
            self.skipTest("termes-ocr.jsonl absent")
        lignes = ob.lire_jsonl(ob.TERMES_DEFAUT)
        sel = ob.selectionner_echantillon(lignes, 3)
        self.assertEqual([x["id"] for x in sel],
                         ["00ef43742237f5ce", "01ddd1cb88a1ef00", "045fff6a8cfbf10d"])
        self.assertEqual([x["pages"] for x in sel], [1, 4, 4])
        self.assertTrue(all(x["langue"] == "fra" for x in sel))

    def test_campagne_76_contenus_uniques(self):
        if not ob.TERMES_DEFAUT.is_file() or not ob.OCR_INDEX_DEFAUT.is_file():
            self.skipTest("termes-ocr.jsonl ou ocr-index.jsonl absent")
        lignes = ob.lire_jsonl(ob.TERMES_DEFAUT)
        hashes = ob.charger_hashes(ob.OCR_INDEX_DEFAUT)
        fra = [x for x in lignes if x.get("langue") == "fra"]
        docs = ob.selectionner_campagne(lignes, hashes)
        self.assertEqual(len(fra), 186)
        self.assertEqual(len(docs), 76)
        self.assertEqual(len({x["id"] for x in docs}), 76)
        self.assertEqual(len({hashes[x["id"]] for x in docs}), 76)
        self.assertTrue(all(x["langue"] == "fra" for x in docs))
        self.assertEqual([x["id"] for x in docs], sorted(x["id"] for x in docs))
        # Le représentant est le plus petit id de chaque groupe de hash.
        for h in {hashes[x["id"]] for x in docs}:
            ids = sorted(x["id"] for x in fra if hashes.get(x["id"]) == h)
            self.assertEqual(ids[0], next(x["id"] for x in docs if hashes[x["id"]] == h))


class TestRefusEtControleNegatif(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory(prefix="ocr-brut-test-")
        self.dir = pathlib.Path(self._td.name)

    def tearDown(self):
        self._td.cleanup()

    def test_refus_nommes(self):
        existant = self.dir / "present.pdf"
        existant.write_bytes(b"%PDF-1.4\n")
        sortie = self.dir / "sortie"
        appels = []

        def ocr_interdit(pdf, max_pages):
            appels.append((pdf, max_pages))
            raise AssertionError("OCR ne doit pas être appelé sur un refus de validation")

        cas = [
            ({"id": "absent", "langue": "fra", "pages": 1,
              "path": str(self.dir / "manquant.pdf")}, "PDF_ABSENT"),
            ({"id": "anglais", "langue": "eng", "pages": 1,
              "path": str(existant)}, "LANGUE_NON_FRA"),
            ({"id": "zero", "langue": "fra", "pages": 0,
              "path": str(existant)}, "PAGES_ZERO"),
        ]
        for ligne, code in cas:
            with self.subTest(code=code):
                with self.assertRaises(ob.RefusOCR) as cm:
                    ob.traiter_document(ligne, sortie, ocr_fn=ocr_interdit)
                self.assertEqual(cm.exception.code, code)
        self.assertEqual(appels, [])
        self.assertFalse(list(sortie.glob("*.txt")) if sortie.exists() else [])

    def test_controle_negatif_non_pdf_vide_et_ocr_vide(self):
        faux_pdf = self.dir / "texte.pdf"
        faux_pdf.write_text("ceci n'est pas un PDF\n", encoding="utf-8")
        vide = self.dir / "vide.pdf"
        vide.write_bytes(b"")
        sortie = self.dir / "sortie"
        for xid, chemin in (("nonpdf", faux_pdf), ("vide", vide)):
            with self.subTest(id=xid):
                ligne = {"id": xid, "langue": "fra", "pages": 1, "path": str(chemin)}
                with self.assertRaises(ob.RefusOCR) as cm:
                    ob.traiter_document(ligne, sortie, ocr_fn=ob.ocr_defaut)
                self.assertEqual(cm.exception.code, "PDF_SANS_PAGES")
                self.assertFalse((sortie / f"{xid}.txt").exists())
        # PDF avec une page mais OCR blanc : refus OCR_VIDE, jamais de succès silencieux.
        with self.assertRaises(ob.RefusOCR) as cm:
            ob.traiter_document(
                {"id": "blanc", "langue": "fra", "pages": 1, "path": str(faux_pdf)},
                sortie, ocr_fn=lambda p, m: ("   ", 1))
        self.assertEqual(cm.exception.code, "OCR_VIDE")
        self.assertFalse((sortie / "blanc.txt").exists())

    def test_cli_non_pdf_echec_non_silencieux(self):
        faux_pdf = self.dir / "texte.pdf"
        faux_pdf.write_text("pas un pdf\n", encoding="utf-8")
        entree = self.dir / "entree.jsonl"
        _ecrire_jsonl(entree, [{"id": "nonpdf", "langue": "fra", "pages": 1,
                                "path": str(faux_pdf)}])
        sortie = self.dir / "sortie"
        r = subprocess.run(
            [sys.executable, str(OUTIL), "--id", "nonpdf", "--entree", str(entree),
             "--sortie", str(sortie)],
            capture_output=True, text=True, timeout=30)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("REFUS nonpdf PDF_SANS_PAGES", r.stderr)
        self.assertFalse((sortie / "nonpdf.txt").exists())
        manifeste = _json_strict((sortie / "manifeste.json").read_text(encoding="utf-8"))
        self.assertEqual(manifeste["documents"], [])
        self.assertEqual(len(manifeste["refus"]), 1)
        self.assertEqual(manifeste["refus"][0]["code"], "PDF_SANS_PAGES")
        self.assertEqual(manifeste["statut"], "termine_avec_refus")


class TestEcritureEtStabilite(unittest.TestCase):
    def test_manifeste_champs_et_rejeu_identique(self):
        with tempfile.TemporaryDirectory(prefix="ocr-brut-test-") as td:
            d = pathlib.Path(td)
            src = d / "source.pdf"
            src.write_bytes(b"%PDF-1.4\n")
            entree = d / "entree.jsonl"
            _ecrire_jsonl(entree, [{
                "id": "doc-test", "langue": "fra", "pages": 2, "path": str(src),
                "relpath": "x/doc.pdf", "source": "CollectionTest",
            }])
            texte_attendu = "Texte OCR stable pour le test. " * 4
            appels = []

            def faux_ocr(pdf, max_pages):
                appels.append((str(pdf), max_pages))
                return texte_attendu, 2

            out1 = d / "out1"
            out2 = d / "out2"
            m1 = ob.executer("id", entree=entree, sortie=out1, id_cible="doc-test",
                             max_pages=7, ocr_fn=faux_ocr)
            m2 = ob.executer("id", entree=entree, sortie=out2, id_cible="doc-test",
                             max_pages=7, ocr_fn=faux_ocr)
            self.assertEqual(appels, [(str(src), 7), (str(src), 7)])
            self.assertEqual(m1["statut"], "termine")
            self.assertEqual(m1["refus"], [])
            doc = m1["documents"][0]
            txt1 = out1 / "doc-test.txt"
            txt2 = out2 / "doc-test.txt"
            octets1 = txt1.read_bytes()
            self.assertEqual(octets1, texte_attendu.encode("utf-8"))
            self.assertEqual(octets1, txt2.read_bytes())
            self.assertEqual(doc["sha256"], hashlib.sha256(octets1).hexdigest())
            self.assertEqual(doc["sha256"], m2["documents"][0]["sha256"])
            self.assertEqual(doc["octets"], len(octets1))
            self.assertEqual(doc["caracteres"], len(texte_attendu))
            self.assertEqual(doc["pages"], 2)
            self.assertEqual(doc["pages_declarees"], 2)
            self.assertEqual(doc["source"], str(src))
            self.assertEqual(doc["relpath"], "x/doc.pdf")
            self.assertEqual(doc["source_collection"], "CollectionTest")
            self.assertEqual(doc["fichier"], "doc-test.txt")
            self.assertTrue(math.isfinite(doc["duree_s"]) and doc["duree_s"] >= 0)
            self.assertEqual(sorted(p.name for p in out1.iterdir()),
                             ["doc-test.txt", "manifeste.json"])
            manifeste = _json_strict((out1 / "manifeste.json").read_text(encoding="utf-8"))
            self.assertEqual(manifeste["selection"]["ids"], ["doc-test"])
            self.assertEqual(manifeste["selection"]["n_selectionnes"], 1)

    def test_ocr_reel_echantillon_et_rejeu(self):
        if not ob.TERMES_DEFAUT.is_file():
            self.skipTest("termes-ocr.jsonl absent")
        lignes = ob.lire_jsonl(ob.TERMES_DEFAUT)
        doc = ob.selectionner_echantillon(lignes, 1)[0]
        if not pathlib.Path(doc["path"]).is_file():
            self.skipTest(f"PDF échantillon absent : {doc['path']}")
        with tempfile.TemporaryDirectory(prefix="ocr-brut-test-") as td:
            d = pathlib.Path(td)
            out1, out2 = d / "out1", d / "out2"
            m1 = ob.executer("id", entree=ob.TERMES_DEFAUT, sortie=out1,
                             id_cible=doc["id"], max_pages=5)
            m2 = ob.executer("id", entree=ob.TERMES_DEFAUT, sortie=out2,
                             id_cible=doc["id"], max_pages=5)
            self.assertEqual(m1["statut"], "termine")
            self.assertEqual(len(m1["documents"]), 1)
            self.assertEqual(m1["refus"], [])
            d1 = m1["documents"][0]
            self.assertEqual(d1["pages"], doc["pages"])
            self.assertGreaterEqual(d1["caracteres"], ob.MIN_CARACTERES)
            self.assertEqual(d1["sha256"], m2["documents"][0]["sha256"])
            b1 = (out1 / f"{doc['id']}.txt").read_bytes()
            b2 = (out2 / f"{doc['id']}.txt").read_bytes()
            self.assertEqual(b1, b2)
            self.assertEqual(hashlib.sha256(b1).hexdigest(), d1["sha256"])
            self.assertEqual(sorted(p.name for p in out1.iterdir()),
                             [f"{doc['id']}.txt", "manifeste.json"])
            manifeste = _json_strict((out1 / "manifeste.json").read_text(encoding="utf-8"))
            self.assertEqual(manifeste["documents"][0]["source"], doc["path"])


if __name__ == "__main__":
    unittest.main()
