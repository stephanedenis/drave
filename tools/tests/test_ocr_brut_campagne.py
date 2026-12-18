#!/usr/bin/env python3
"""test_ocr_brut_campagne.py — tests rapides de tools/ocr_brut_campagne.py (N6.7).

Sans lancer l'OCR complet : sélection 76 ids uniques / déduplication par hash /
représentant = plus petit id ; manifeste agrégé strict (documents + refus + workers) via
un runner factice ; refus sans `.txt` fantôme ; contrôle négatif réel (id absent, PDF
inexistant) ; bornes workers ≤ 8.

    python3 tools/tests/test_ocr_brut_campagne.py
    python3 -m pytest tools/tests/test_ocr_brut_campagne.py
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import ocr_brut as ob  # noqa: E402
from tools import ocr_brut_campagne as oc  # noqa: E402


def _fake_runner(cmd, timeout, env):
    """Simule ocr_brut.py --id : succès déterministe, refus, ou sha256 incohérent."""
    xid = cmd[cmd.index("--id") + 1]
    sortie = pathlib.Path(cmd[cmd.index("--sortie") + 1])
    if xid.startswith("refus"):
        return subprocess.CompletedProcess(
            cmd, 1, "", f"REFUS {xid} PDF_ABSENT: PDF introuvable\n")
    texte = f"Texte OCR factice pour {xid}. " * 4
    data = texte.encode("utf-8")
    sha = hashlib.sha256(data).hexdigest()
    if xid.startswith("corrupt"):
        sha = "0" * 64
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / f"{xid}.txt").write_bytes(data)
    out = (f"OK {xid} pages=2 octets={len(data)} caracteres={len(texte)} "
           f"duree_s=0.123 sha256={sha}\n"
           f"termine: 1 ok, 0 refus, duree_totale_s=0.2 · sortie={sortie}\n")
    return subprocess.CompletedProcess(cmd, 0, out, "")


def _doc(xid, pages=2, path=None):
    return {"id": xid, "langue": "fra", "pages": pages,
            "path": path or f"/tmp/{xid}.pdf", "relpath": f"{xid}.pdf",
            "source": "test"}


class TestSelection(unittest.TestCase):
    def test_selection_synthetique_dedup_plus_petit_id(self):
        with tempfile.TemporaryDirectory(prefix="ocr-campagne-test-") as td:
            td = pathlib.Path(td)
            entree = td / "termes.jsonl"
            index = td / "ocr-index.jsonl"
            lignes = [
                {"id": "b", "langue": "fra", "pages": 3, "path": "/b.pdf"},
                {"id": "a", "langue": "fra", "pages": 1, "path": "/a.pdf"},
                {"id": "d", "langue": "fra", "pages": 2, "path": "/d.pdf"},
                {"id": "c", "langue": "fra", "pages": 2, "path": "/c.pdf"},
                {"id": "e", "langue": "eng", "pages": 1, "path": "/e.pdf"},
                {"id": "../x", "langue": "fra", "pages": 1, "path": "/x.pdf"},
            ]
            entree.write_text("".join(
                json.dumps(x) + "\n" for x in lignes), encoding="utf-8")
            hashes = [
                {"id": "a", "hash": "h1"}, {"id": "b", "hash": "h1"},
                {"id": "c", "hash": "h2"}, {"id": "d", "hash": "h2"},
                {"id": "e", "hash": "h3"},
            ]
            index.write_text("".join(
                json.dumps(x) + "\n" for x in hashes), encoding="utf-8")
            docs, resume = oc.preparer_selection(entree, index, attendu=2)
            self.assertEqual([x["id"] for x in docs], ["a", "c"])
            self.assertEqual(resume["n_documents_fra"], 4)
            self.assertEqual(resume["n_hash_uniques"], 2)
            self.assertEqual(resume["n_selectionnes"], 2)
            self.assertTrue(resume["conforme_attendu"])
            self.assertEqual(resume["pages_declarees_total"], 3)
            with self.assertRaises(oc.RefusCampagne) as cm:
                oc.preparer_selection(entree, index, attendu=3)
            self.assertEqual(cm.exception.code, "SELECTION_INATTENDUE")

    def test_selection_reelle_76_ids_uniques(self):
        if not ob.TERMES_DEFAUT.is_file() or not ob.OCR_INDEX_DEFAUT.is_file():
            self.skipTest("termes-ocr.jsonl ou ocr-index.jsonl absent")
        docs, resume = oc.preparer_selection(attendu=76)
        self.assertEqual(len(docs), 76)
        self.assertEqual(resume["n_selectionnes"], 76)
        self.assertEqual(resume["n_hash_uniques"], 76)
        self.assertEqual(resume["n_documents_fra"], 186)
        self.assertEqual(len({x["id"] for x in docs}), 76)
        self.assertEqual([x["id"] for x in docs], sorted(x["id"] for x in docs))
        self.assertTrue(all(x["langue"] == "fra" for x in docs))
        self.assertTrue(resume["conforme_attendu"])
        # Même sélection que ocr_brut.py --campagne (même fonction importée).
        lignes = ob.lire_jsonl(ob.TERMES_DEFAUT)
        hashes = ob.charger_hashes(ob.OCR_INDEX_DEFAUT)
        ref = ob.selectionner_campagne(lignes, hashes)
        self.assertEqual([x["id"] for x in docs], [x["id"] for x in ref])
        self.assertTrue(all(oc.id_valide(x["id"]) for x in docs))


class TestManifesteEtControle(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory(prefix="ocr-campagne-test-")
        self.dir = pathlib.Path(self._td.name)

    def tearDown(self):
        self._td.cleanup()

    def _run(self, docs, **kw):
        opts = dict(sortie=self.dir / "sortie", workers=3, tmp_root=self.dir / "tmp",
                    controle=False, runner=_fake_runner)
        opts.update(kw)
        return oc.executer_campagne(docs, **opts)

    def test_manifeste_strict_ok_et_refus_sans_txt(self):
        docs = [_doc("aaa0000000000001", 1), _doc("refus0000000002", 2)]
        man = self._run(docs, rejeu=1)
        self.assertEqual(man["statut"], "termine_avec_refus")
        self.assertEqual(man["chiffre"]["documents_selection"], 2)
        self.assertEqual(man["chiffre"]["documents_ok"], 1)
        self.assertEqual(man["chiffre"]["refus"], 1)
        self.assertEqual(man["chiffre"]["pages"], 2)
        self.assertGreater(man["chiffre"]["octets"], 0)
        ids = [r["id"] for r in man["documents"]]
        self.assertEqual(ids, ["aaa0000000000001", "refus0000000002"])
        ok = man["documents"][0]
        refus = man["documents"][1]
        for cle in ("id", "sha256", "octets", "pages", "duree_s", "source", "ok"):
            self.assertIn(cle, ok)
            self.assertIn(cle, refus)
        self.assertTrue(ok["ok"])
        self.assertFalse(refus["ok"])
        self.assertEqual(refus["code"], "PDF_ABSENT")
        self.assertIsNone(refus["sha256"])
        self.assertEqual(refus["fichier"], None)
        self.assertEqual(len(man["refus"]), 1)
        sortie = self.dir / "sortie"
        self.assertTrue((sortie / "aaa0000000000001.txt").is_file())
        self.assertFalse((sortie / "refus0000000002.txt").exists())
        # Aucun .txt fantôme pour le refus, ni dans la sortie, ni dans les workers.
        self.assertEqual([p.name for p in sortie.glob("*.txt")],
                         ["aaa0000000000001.txt"])
        texte_json = (sortie / "manifeste.json").read_text(encoding="utf-8")
        obj = json.loads(texte_json)
        json.dumps(obj, ensure_ascii=False, allow_nan=False)
        self.assertEqual(len(obj["workers"]), 2)
        self.assertEqual(sum(w["n_traites"] for w in obj["workers"]), 2)
        self.assertEqual(sum(w["n_ok"] for w in obj["workers"]), 1)
        self.assertEqual(sum(w["n_refus"] for w in obj["workers"]), 1)
        for w in obj["workers"]:
            self.assertGreaterEqual(w["duree_totale_s"], 0.0)
            self.assertGreaterEqual(w["somme_durees_documents_s"], 0.0)
        self.assertIsNotNone(obj["stabilite"])
        self.assertTrue(obj["stabilite"]["tous_identiques"])
        self.assertEqual(obj["stabilite"]["n"], 1)

    def test_sha_incoherent_ne_copie_pas_de_txt_final(self):
        docs = [_doc("corrupt000000001", 1)]
        man = self._run(docs)
        self.assertEqual(man["statut"], "termine_avec_refus")
        self.assertEqual(man["chiffre"]["documents_ok"], 0)
        self.assertEqual(man["refus"][0]["code"], "INCOHERENCE_SORTIE")
        self.assertFalse((self.dir / "sortie" / "corrupt000000001.txt").exists())

    def test_bornes_workers_et_pages(self):
        with self.assertRaises(oc.RefusCampagne) as cm:
            self._run([_doc("a1", 1)], workers=9)
        self.assertEqual(cm.exception.code, "WORKERS_INVALIDE")
        with self.assertRaises(oc.RefusCampagne) as cm:
            self._run([_doc("a1", 1)], pages_max=0)
        self.assertEqual(cm.exception.code, "PAGES_MAX_INVALIDE")
        with self.assertRaises(oc.RefusCampagne) as cm:
            self._run([])
        self.assertEqual(cm.exception.code, "SELECTION_VIDE")

    def test_controle_negatif_reel_id_absent_et_pdf_absent(self):
        if not ob.TERMES_DEFAUT.is_file() or not ob.OCR_INDEX_DEFAUT.is_file():
            self.skipTest("termes-ocr.jsonl ou ocr-index.jsonl absent")
        res = oc.controle_negatif(tmp_root=self.dir / "tmpneg")
        self.assertTrue(res["ok"])
        self.assertTrue(res["id_absent"]["conforme"])
        self.assertTrue(res["pdf_absent"]["conforme"])
        self.assertEqual(res["id_absent"]["code"], "DOCUMENT_INTROUVABLE")
        self.assertEqual(res["pdf_absent"]["code"], "PDF_ABSENT")
        self.assertEqual(res["txt_crees_total"], 0)
        self.assertNotEqual(res["id_absent"]["rc"], 0)
        self.assertNotEqual(res["pdf_absent"]["rc"], 0)


if __name__ == "__main__":
    unittest.main()
