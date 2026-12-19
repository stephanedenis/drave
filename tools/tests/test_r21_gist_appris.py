"""Tests CPU (< 20 s) de R2.1 suite n° 1 — le gist appris (tools/r21_gist_appris.py).

Couvre : structure des 30 documents, gabarits des prompts (résumés factices de contrôle),
égalité de gist_extractif/full2 avec r21_gist.py, contrôles négatifs closed_book/wrong_gist
(code cible absent sur 30/30), notation par réutilisation de r21_gist.noter, fidélité du résumé,
dry-run --unite et JSON strict, CLI sans torch. Aucun modèle n'est chargé, aucun GPU n'est touché,
rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import random
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_gist as rg  # noqa: E402
import r21_gist_appris as ga  # noqa: E402

BRAS = list(ga.BRAS)


class TestR21GistAppris(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rng = random.Random(20261203)
        cls.paras = rg.paragraphes(RACINE / "data/corpus_fr_litterature.txt")
        cls.docs = [rg.construire_document(cls.paras, i, cls.rng, 12) for i in range(30)]
        cls.unite = ga.verifier_unite(cls.docs, BRAS, 12)

    def test_gist_extractif_et_full2_identiques_a_r21_gist(self):
        doc, autre = self.docs[0], self.docs[1]
        bras = ga.construire_bras(doc, autre, ["gist_extractif", "full2"])
        ref = rg.construire_bras(doc, autre, ["gist", "full2"])
        self.assertEqual(bras["gist_extractif"], ref["gist"])
        self.assertEqual(bras["full2"], ref["full2"])

    def test_prompts_appris_et_resumes(self):
        for doc in self.docs[:3]:
            autre = self.docs[(self.docs.index(doc) + 1) % len(self.docs)]
            b = ga.construire_bras(doc, autre, BRAS)
            r_stub, rd_stub = ga.resume_stub(doc), ga.resume_derniere_stub(doc)
            n = len(doc["sections"])
            self.assertEqual(
                b["gist_appris"],
                "Texte :\n\nSection 2. " + r_stub + f"\n\nSection {n}. "
                + doc["sections"][-1] + f"\n\nQuestion : {ga.QUESTION}")
            self.assertEqual(
                b["gist_appris_plus_derniere"],
                "Texte :\n\nSection 2. " + r_stub + f"\n\nSection {n}. "
                + rd_stub + f"\n\nQuestion : {ga.QUESTION}")
            self.assertEqual(
                b["wrong_gist"],
                "Texte :\n\nSection 2. " + ga.resume_stub(autre) + f"\n\nSection {n}. "
                + doc["sections"][-1] + f"\n\nQuestion : {ga.QUESTION}")
            self.assertEqual(b["closed_book"], f"Question : {ga.QUESTION}")
            self.assertIn(doc["fait"], b["gist_appris"])
            self.assertIn(doc["fait"], b["gist_appris_plus_derniere"])
            self.assertNotIn(doc["sections"][-1], b["gist_appris_plus_derniere"])
            self.assertNotEqual(b["gist_appris"], b["gist_extractif"])
            self.assertNotEqual(b["wrong_gist"], b["gist_appris"])
            self.assertEqual(ga.prompt_resume_section(doc["sections"][1], 2),
                             "Section 2.\n" + doc["sections"][1])
            self.assertEqual(ga.prompt_resume_section(doc["sections"][-1], n),
                             f"Section {n}.\n" + doc["sections"][-1])
        self.assertIn("Garde les entités et codes exacts",
                      ga.CONSIGNE_RESUME)
        self.assertIn("2 phrases", ga.CONSIGNE_RESUME)

    def test_resumes_transmis_dans_les_prompts(self):
        doc, autre = self.docs[0], self.docs[1]
        b = ga.construire_bras(doc, autre, BRAS, resume_s2="RÉSUMÉ-S2",
                               resume_s2_autre="RÉSUMÉ-AUTRE", resume_derniere="RÉSUMÉ-DER")
        self.assertIn("Section 2. RÉSUMÉ-S2", b["gist_appris"])
        self.assertIn("Section 2. RÉSUMÉ-S2", b["gist_appris_plus_derniere"])
        self.assertIn("Section 12. RÉSUMÉ-DER", b["gist_appris_plus_derniere"])
        self.assertIn("Section 2. RÉSUMÉ-AUTRE", b["wrong_gist"])
        self.assertNotIn("RÉSUMÉ-S2", b["wrong_gist"])

    def test_controles_negatifs_et_structure(self):
        for i, doc in enumerate(self.docs):
            autre = self.docs[(i + 1) % len(self.docs)]
            b = ga.construire_bras(doc, autre, BRAS)
            self.assertNotIn(doc["fait"], b["closed_book"], doc["id"])
            self.assertNotIn(doc["fait"], b["wrong_gist"], doc["id"])
            self.assertIn(autre["fait"], b["wrong_gist"], doc["id"])
            self.assertNotEqual(doc["id"], autre["id"])
            self.assertEqual(len(doc["sections"]), 12)
            self.assertIn(doc["fait"], doc["sections"][1])

    def test_unite_verte_et_json_strict(self):
        self.assertTrue(self.unite["controles_verts"], self.unite["echecs"])
        self.assertEqual(self.unite["echecs"], [])
        self.assertEqual(self.unite["documents"], 30)
        self.assertEqual(self.unite["sections"], 12)
        self.assertEqual(self.unite["bras"], BRAS)
        self.assertIsInstance(self.unite["gist_extractif_sans_fait"], list)
        texte = json.dumps(self.unite, ensure_ascii=False, allow_nan=False)
        strict = json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
        self.assertEqual(strict["schema"], "drave.r21-gist-appris-unite")
        self.assertIn("stub CPU", strict["stubs_cpu"]["resume_s2"])

    def test_sections_notation_et_fidelite(self):
        self.assertEqual(ga.section_du_fait("gist_extractif", 12), 2)
        self.assertEqual(ga.section_du_fait("gist_appris", 12), 2)
        self.assertEqual(ga.section_du_fait("gist_appris_plus_derniere", 12), 2)
        self.assertEqual(ga.section_du_fait("full2", 12), 2)
        self.assertEqual(ga.section_du_fait("closed_book", 12), 0)
        self.assertEqual(ga.section_du_fait("wrong_gist", 12), 0)
        doc = self.docs[0]
        bon = f"Le code est {doc['fait']} (section 2)."
        n = ga.noter(bon, doc, "gist_appris", 12)
        self.assertTrue(n["correct"])
        self.assertTrue(n["citation_juste"])
        self.assertFalse(n["code_invente"])
        self.assertFalse(n["refus"])
        faux = ga.noter("Le code est ZZ-999 (section 5).", doc, "wrong_gist", 12)
        self.assertFalse(faux["correct"])
        self.assertFalse(faux["citation_juste"])
        self.assertTrue(faux["code_invente"])
        refus = ga.noter("inconnu", doc, "closed_book", 12)
        self.assertFalse(refus["correct"])
        self.assertTrue(refus["refus"])
        self.assertTrue(ga.fidele(f"Résumé : {doc['fait']}.", doc))
        self.assertFalse(ga.fidele("Résumé sans code.", doc))
        self.assertEqual(ga.codes_dans(f"AAA {doc['fait']} et ZZ-999"), sorted({doc["fait"], "ZZ-999"}))

    def test_cli_unite_json_strict_sans_torch(self):
        with tempfile.TemporaryDirectory() as d:
            sortie = pathlib.Path(d) / "unite.json"
            r = subprocess.run(
                [sys.executable, str(RACINE / "tools/r21_gist_appris.py"), "--unite",
                 "--json", str(sortie)],
                capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("contrôles : tous verts", r.stdout)
            self.assertIn("30 documents", r.stdout)
            txt = sortie.read_text(encoding="utf-8")
            res = json.loads(txt, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
            self.assertTrue(res["controles_verts"])
            self.assertEqual(res["schema"], "drave.r21-gist-appris-unite")
            self.assertEqual(res["documents"], 30)
            self.assertFalse((RACINE / "reports/r21-gist-appris.json").exists())
        code = ("import sys; sys.path.insert(0, 'tools'); import r21_gist_appris; "
                "print('torch' in sys.modules, 'transformers' in sys.modules)")
        r2 = subprocess.run([sys.executable, "-c", code], cwd=str(RACINE),
                            capture_output=True, text=True, timeout=30)
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertEqual(r2.stdout.strip(), "False False")

    def test_cli_modes_et_bras_invalide(self):
        sans = subprocess.run([sys.executable, str(RACINE / "tools/r21_gist_appris.py")],
                              capture_output=True, text=True, timeout=30)
        self.assertNotEqual(sans.returncode, 0)
        deux = subprocess.run([sys.executable, str(RACINE / "tools/r21_gist_appris.py"),
                               "--unite", "--mesure"], capture_output=True, text=True, timeout=30)
        self.assertNotEqual(deux.returncode, 0)
        invalide = subprocess.run([sys.executable, str(RACINE / "tools/r21_gist_appris.py"),
                                   "--unite", "--documents", "2",
                                   "--conditions", "gist_appris,inconnu"],
                                  capture_output=True, text=True, timeout=30)
        self.assertNotEqual(invalide.returncode, 0)
        self.assertIn("bras inconnus", invalide.stderr)


if __name__ == "__main__":
    unittest.main()
