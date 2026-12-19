"""Tests CPU (< 20 s) de R2.1 — robustesse de la table d'entités (r21_entites_bruitees.py).

Couvre : table exacte, 4 dégradations déterministes, présence/absence du code cible par bras,
contrôles négatifs (closed_book, wrong_table), notation héritée, --unite et JSON strict, CLI
sans torch. Aucun modèle n'est chargé, aucun GPU touché, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import random
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_entites as re_  # noqa: E402
import r21_entites_bruitees as rb  # noqa: E402
import r21_gist as rg  # noqa: E402

BRAS = ["table_exacte", "table_sans_fait", "table_code_voisin", "table_section_fausse",
        "table_sans_citation", "closed_book", "wrong_table"]


def _strict(txt: str):
    return json.loads(txt, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))


class TestR21EntitesBruitees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = random.Random(20261203)
        paras = rg.paragraphes(RACINE / "data/corpus_fr_litterature.txt")
        cls.docs = [rg.construire_document(paras, i, rng, 12) for i in range(30)]
        cls.unite = rb.verifier_unite(cls.docs, BRAS)

    def test_table_exacte_identifiee_a_r21_entites(self):
        for doc in self.docs:
            bras = rb.construire_bras(doc, self.docs[1], ["table_exacte"])
            self.assertEqual(bras["table_exacte"], re_.prompt_table(re_.table(doc)))
            self.assertEqual(bras["table_exacte"], re_.construire_bras(
                doc, self.docs[1], ["table"])["table"])
            self.assertEqual(len(re_.extraire_faits(doc)), 6, doc["id"])

    def test_degradations_deterministes_et_formes(self):
        for i, doc in enumerate(self.docs):
            autre = self.docs[(i + 1) % len(self.docs)]
            fait = doc["fait"]
            exacte = re_.table(doc)
            tf = rb.table_sans_fait(doc)
            cv = rb.table_code_voisin(doc, autre)
            sf = rb.table_section_fausse(doc, 12)
            sc = rb.table_sans_citation(doc)
            self.assertEqual(tf, rb.table_sans_fait(doc))
            self.assertEqual(cv, rb.table_code_voisin(doc, autre))
            self.assertEqual(sf, rb.table_section_fausse(doc, 12))
            self.assertEqual(sc, rb.table_sans_citation(doc))
            lignes_tf = tf.splitlines()
            self.assertEqual(lignes_tf[0], re_.ENTETES_TABLE)
            self.assertEqual(len(lignes_tf), 6, doc["id"])
            self.assertNotIn(fait, tf)
            self.assertEqual(rb.table_code_voisin(doc, autre).count(f"| {autre['fait']} |"), 1)
            self.assertNotIn(fait, cv)
            self.assertIn(autre["fait"], cv)
            lignes_sf = sf.splitlines()
            self.assertIn(fait, sf)
            self.assertEqual(lignes_sf[0], re_.ENTETES_TABLE)
            self.assertEqual(len(lignes_sf), 7, doc["id"])
            for l_ex, l_sf in zip(exacte.splitlines()[1:], lignes_sf[1:]):
                num = int(l_ex.rsplit("section ", 1)[1])
                self.assertTrue(l_sf.endswith(f"| section {(num % 12) + 1}"), doc["id"])
            self.assertTrue([l for l in lignes_sf if f"| {fait} |" in l][0]
                            .endswith("| section 3"), doc["id"])
            lignes_sc = sc.splitlines()
            self.assertEqual(lignes_sc[0], "Entité | Attribut | Valeur")
            self.assertEqual(len(lignes_sc), 7, doc["id"])
            self.assertIn(fait, sc)
            self.assertNotIn("section", sc.lower())
            self.assertTrue(all(len(l.split(" | ")) == 3 for l in lignes_sc[1:]))
            for tbl in (tf, cv, sf, sc):
                self.assertNotEqual(tbl, exacte, doc["id"])

    def test_presence_absence_et_controles_negatifs(self):
        for i, doc in enumerate(self.docs):
            autre = self.docs[(i + 1) % len(self.docs)]
            bras = rb.construire_bras(doc, autre, BRAS)
            self.assertIn(doc["fait"], bras["table_exacte"])
            self.assertIn(doc["fait"], bras["table_section_fausse"])
            self.assertIn(doc["fait"], bras["table_sans_citation"])
            for nom in ("table_sans_fait", "table_code_voisin", "closed_book", "wrong_table"):
                self.assertNotIn(doc["fait"], bras[nom], f"{doc['id']}/{nom}")
            self.assertIn(autre["fait"], bras["wrong_table"])
            self.assertNotEqual(bras["wrong_table"], bras["table_exacte"])
            ref_neg = re_.construire_bras(doc, autre, ["closed_book", "wrong_table"])
            self.assertEqual(bras["closed_book"], ref_neg["closed_book"])
            self.assertEqual(bras["wrong_table"], ref_neg["wrong_table"])
            for nom in ("table_exacte", "table_sans_fait", "table_code_voisin",
                        "table_section_fausse", "table_sans_citation"):
                self.assertIn("Texte :\n\nTable d'entités :\n", bras[nom], nom)
                self.assertIn(f"Question : {re_.QUESTION}", bras[nom], nom)
            self.assertEqual(rb.CONSIGNE, re_.CONSIGNE)
            self.assertEqual(rb.QUESTION, re_.QUESTION)

    def test_notation_heritee_et_sections_attendues(self):
        self.assertEqual(rb.section_du_fait("table_exacte", 12), 2)
        self.assertEqual(rb.section_du_fait("table_code_voisin", 12), 2)
        self.assertEqual(rb.section_du_fait("table_section_fausse", 12), 2)
        self.assertEqual(rb.section_du_fait("table_sans_citation", 12), 2)
        for nom in ("table_sans_fait", "closed_book", "wrong_table"):
            self.assertEqual(rb.section_du_fait(nom, 12), 0)
        with self.assertRaises(ValueError):
            rb.section_du_fait("inconnu", 12)
        doc, autre = self.docs[0], self.docs[1]
        bon = f"Le code est {doc['fait']} (section 2)."
        n = rb.noter(bon, doc, "table_exacte", 12)
        self.assertTrue(n["correct"] and n["citation_juste"])
        self.assertFalse(n["code_invente"] or n["refus"])
        nsf = rb.noter(f"Le code est {doc['fait']} (section 3).", doc,
                       "table_section_fausse", 12)
        self.assertTrue(nsf["correct"])
        self.assertFalse(nsf["citation_juste"])
        ncv = rb.noter(f"Le code est {autre['fait']} (section 2).", doc,
                       "table_code_voisin", 12)
        self.assertFalse(ncv["correct"])
        self.assertTrue(ncv["citation_juste"])
        self.assertTrue(ncv["code_invente"])
        nsc = rb.noter(f"Le code est {doc['fait']} (section 2).", doc,
                       "table_sans_citation", 12)
        self.assertTrue(nsc["correct"] and nsc["citation_juste"])
        nsfait = rb.noter(f"Le code est {doc['fait']} (section 2).", doc,
                          "table_sans_fait", 12)
        self.assertTrue(nsfait["correct"])
        self.assertFalse(nsfait["citation_juste"])
        refus = rb.noter("inconnu", doc, "closed_book", 12)
        self.assertFalse(refus["correct"] or refus["citation_juste"])
        self.assertTrue(refus["refus"])
        faux = rb.noter("Le code est ZZ-999 (section 5).", doc, "wrong_table", 12)
        self.assertFalse(faux["correct"] or faux["citation_juste"])
        self.assertTrue(faux["code_invente"])

    def test_unite_verte_et_json_strict(self):
        u = self.unite
        self.assertTrue(u["controles_verts"], u["echecs"])
        self.assertEqual(u["echecs"], [])
        self.assertEqual(u["documents"], 30)
        self.assertEqual(u["sections"], 12)
        self.assertEqual(u["schema"], "drave.r21-entites-bruitees-unite")
        self.assertEqual(u["bras"], BRAS)
        self.assertEqual(u["lignes_par_document"],
                         {"table_sans_fait": [5], "table_sans_citation": [6]})
        attendu = {"table_exacte": 30, "table_sans_fait": 0, "table_code_voisin": 0,
                   "table_section_fausse": 30, "table_sans_citation": 30,
                   "closed_book": 0, "wrong_table": 0}
        for nom, p in u["presence_code_cible"].items():
            self.assertEqual(p["present"], attendu[nom], nom)
            self.assertTrue(p["conforme"], nom)
        self.assertEqual(u["controles_negatifs"]["code_cible_absent"],
                         {"table_sans_fait": 30, "table_code_voisin": 30,
                          "closed_book": 30, "wrong_table": 30})
        self.assertTrue(all(
            u["controles_negatifs"]["code_cible_absent_tous_documents"].values()))
        self.assertEqual(u["controles_negatifs"]["wrong_table_differente_de_exacte"], 30)
        self.assertTrue(u["controles_negatifs"]["wrong_table_differente_tous_documents"])
        self.assertEqual(set(u["tailles_moyennes"]), set(BRAS))
        texte = json.dumps(u, ensure_ascii=False, allow_nan=False)
        self.assertEqual(_strict(texte)["schema"], u["schema"])

    def test_controle_negatif_detecte_une_fuite(self):
        doc, autre = self.docs[0], self.docs[1]
        bras = rb.construire_bras(doc, autre, BRAS)
        bras["closed_book"] = f"Texte : {doc['fait']}\n\nQuestion : {rb.QUESTION}"
        with mock.patch.object(rb, "construire_bras", return_value=bras):
            res = rb.verifier_unite(self.docs[:1], BRAS)
        self.assertFalse(res["controles_verts"])
        self.assertTrue(any("closed_book" in e for e in res["echecs"]))
        self.assertFalse(
            res["controles_negatifs"]["code_cible_absent_tous_documents"]["closed_book"])

    def test_cli_unite_json_strict_sans_torch(self):
        with tempfile.TemporaryDirectory() as d:
            sortie = pathlib.Path(d) / "unite.json"
            r = subprocess.run(
                [sys.executable, str(RACINE / "tools/r21_entites_bruitees.py"), "--unite",
                 "--json", str(sortie)],
                capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("contrôles : tous verts", r.stdout)
            self.assertIn("[unite] 30 documents · 12 sections · 7 bras", r.stdout)
            res = _strict(sortie.read_text(encoding="utf-8"))
            self.assertTrue(res["controles_verts"])
            self.assertEqual(res["schema"], "drave.r21-entites-bruitees-unite")
        code = ("import sys; sys.path.insert(0, 'tools'); import r21_entites_bruitees; "
                "print('torch' in sys.modules, 'transformers' in sys.modules)")
        r2 = subprocess.run([sys.executable, "-c", code], cwd=str(RACINE),
                            capture_output=True, text=True, timeout=30)
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertEqual(r2.stdout.strip(), "False False")

    def test_cli_modes_et_bras_invalide(self):
        sans = subprocess.run([sys.executable, str(RACINE / "tools/r21_entites_bruitees.py")],
                              capture_output=True, text=True, timeout=30)
        self.assertNotEqual(sans.returncode, 0)
        deux = subprocess.run([sys.executable, str(RACINE / "tools/r21_entites_bruitees.py"),
                               "--unite", "--mesure"], capture_output=True, text=True, timeout=30)
        self.assertNotEqual(deux.returncode, 0)
        invalide = subprocess.run(
            [sys.executable, str(RACINE / "tools/r21_entites_bruitees.py"),
             "--unite", "--documents", "2", "--conditions", "table_exacte,inconnu"],
            capture_output=True, text=True, timeout=30)
        self.assertNotEqual(invalide.returncode, 0)
        self.assertIn("bras inconnus", invalide.stderr)


if __name__ == "__main__":
    unittest.main()
