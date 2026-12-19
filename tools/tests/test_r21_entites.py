"""Tests CPU (< 20 s) de R2.1 suite — table d'entités et de faits (tools/r21_entites.py).

Couvre : extraction compacte (6 faits, entités/codes/sections), prompts table et
table_plus_derniere, absence du code cible dans closed_book et wrong_table, égalité des bras
gist/full2 avec r21_gist.py, notation, dry-run --unite et JSON strict, CLI sans torch.
Aucun modèle n'est chargé, aucun GPU n'est touché, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_entites as re_  # noqa: E402
import r21_gist as rg  # noqa: E402

BRAS = ["table", "table_plus_derniere", "gist", "full2", "closed_book", "wrong_table"]


class TestR21Entites(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rng = __import__("random").Random(20261203)
        cls.paras = rg.paragraphes(RACINE / "data/corpus_fr_litterature.txt")
        cls.docs = [rg.construire_document(cls.paras, i, cls.rng, 12) for i in range(30)]
        cls.unite = re_.verifier_unite(cls.docs, BRAS)

    def test_tables_compactes_et_exactes(self):
        for doc in self.docs:
            tbl = re_.table(doc)
            lignes = tbl.splitlines()
            self.assertEqual(lignes[0], re_.ENTETES_TABLE)
            self.assertEqual(len(lignes), 7, doc["id"])
            self.assertEqual(len(re_.extraire_faits(doc)), 6, doc["id"])
            self.assertNotIn(". ", tbl, doc["id"])
            self.assertFalse(tbl.rstrip().endswith("."), doc["id"])
            faits = [l for l in lignes[1:] if f"| {doc['fait']} |" in l]
            self.assertEqual(len(faits), 1, doc["id"])
            self.assertTrue(faits[0].startswith("sceau de la maison | code | "), doc["id"])
            self.assertTrue(faits[0].endswith("| section 2"), doc["id"])
            entites = [f["entite"] for f in re_.extraire_faits(doc)]
            self.assertEqual(entites.count("registre"), 3, doc["id"])
            self.assertIn("sceau de la maison voisine", entites, doc["id"])
            self.assertIn("ancien sceau de la maison", entites, doc["id"])

    def test_prompts_et_controles_negatifs(self):
        for i, doc in enumerate(self.docs):
            autre = self.docs[(i + 1) % len(self.docs)]
            bras = re_.construire_bras(doc, autre, BRAS)
            self.assertIn(doc["fait"], bras["table"])
            self.assertIn(doc["fait"], bras["table_plus_derniere"])
            self.assertIn(doc["sections"][-1], bras["table_plus_derniere"])
            self.assertNotIn(doc["fait"], bras["closed_book"])
            self.assertNotIn(doc["fait"], bras["wrong_table"])
            self.assertNotEqual(bras["table"], bras["wrong_table"])
            self.assertIn(autre["fait"], bras["wrong_table"])
            self.assertNotEqual(doc["id"], autre["id"])

    def test_gist_et_full2_identiques_a_r21_gist(self):
        doc, autre = self.docs[0], self.docs[1]
        bras = re_.construire_bras(doc, autre, ["gist", "full2"])
        ref = rg.construire_bras(doc, autre, ["gist", "full2"])
        self.assertEqual(bras, ref)

    def test_unite_verte_et_json_strict(self):
        self.assertTrue(self.unite["controles_verts"], self.unite["echecs"])
        self.assertEqual(self.unite["echecs"], [])
        self.assertEqual(self.unite["documents"], 30)
        self.assertEqual(self.unite["lignes_par_document"], [6])
        tailles = self.unite["tailles_moyennes"]
        self.assertEqual(set(tailles), set(BRAS))
        self.assertGreater(tailles["table"]["jetons_estimes"], 0)
        self.assertLess(tailles["table"]["jetons_estimes"],
                        tailles["full2"]["jetons_estimes"])
        self.assertLess(self.unite["ratio_table_sur_full2_jetons_estimes"], 0.2)
        texte = json.dumps(self.unite, ensure_ascii=False, allow_nan=False)
        strict = json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
        self.assertEqual(strict["schema"], "drave.r21-entites-unite")

    def test_sections_attendues_et_notation(self):
        self.assertEqual(re_.section_du_fait("table", 12), 2)
        self.assertEqual(re_.section_du_fait("table_plus_derniere", 12), 2)
        self.assertEqual(re_.section_du_fait("gist", 12), 2)
        self.assertEqual(re_.section_du_fait("full2", 12), 2)
        self.assertEqual(re_.section_du_fait("closed_book", 12), 0)
        self.assertEqual(re_.section_du_fait("wrong_table", 12), 0)
        doc = self.docs[0]
        bon = f"Le code est {doc['fait']} (section 2)."
        n = re_.noter(bon, doc, "table", 12)
        self.assertTrue(n["correct"])
        self.assertTrue(n["citation_juste"])
        self.assertFalse(n["code_invente"])
        self.assertFalse(n["refus"])
        faux = re_.noter("Le code est ZZ-999 (section 5).", doc, "wrong_table", 12)
        self.assertFalse(faux["correct"])
        self.assertFalse(faux["citation_juste"])
        self.assertTrue(faux["code_invente"])
        refus = re_.noter("inconnu", doc, "closed_book", 12)
        self.assertFalse(refus["correct"])
        self.assertTrue(refus["refus"])

    def test_cli_unite_json_strict_sans_torch(self):
        with tempfile.TemporaryDirectory() as d:
            sortie = pathlib.Path(d) / "unite.json"
            r = subprocess.run(
                [sys.executable, str(RACINE / "tools/r21_entites.py"), "--unite",
                 "--json", str(sortie)],
                capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("contrôles : tous verts", r.stdout)
            txt = sortie.read_text(encoding="utf-8")
            res = json.loads(txt, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
            self.assertTrue(res["controles_verts"])
            self.assertEqual(res["schema"], "drave.r21-entites-unite")
        code = ("import sys; sys.path.insert(0, 'tools'); import r21_entites; "
                "print('torch' in sys.modules, 'transformers' in sys.modules)")
        r2 = subprocess.run([sys.executable, "-c", code], cwd=str(RACINE),
                            capture_output=True, text=True, timeout=30)
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertEqual(r2.stdout.strip(), "False False")

    def test_cli_modes_et_bras_invalide(self):
        sans = subprocess.run([sys.executable, str(RACINE / "tools/r21_entites.py")],
                              capture_output=True, text=True, timeout=30)
        self.assertNotEqual(sans.returncode, 0)
        deux = subprocess.run([sys.executable, str(RACINE / "tools/r21_entites.py"),
                               "--unite", "--mesure"], capture_output=True, text=True, timeout=30)
        self.assertNotEqual(deux.returncode, 0)
        invalide = subprocess.run([sys.executable, str(RACINE / "tools/r21_entites.py"),
                                   "--unite", "--documents", "2",
                                   "--conditions", "table,inconnu"],
                                  capture_output=True, text=True, timeout=30)
        self.assertNotEqual(invalide.returncode, 0)
        self.assertIn("bras inconnus", invalide.stderr)


if __name__ == "__main__":
    unittest.main()
