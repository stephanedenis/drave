"""Tests CPU (< 20 s) de R2.1 suite n° 3 — concurrents séparés, longueur constante.

Couvre : construction des 30 documents, fait toujours en section 2, positions des deux
quasi-appariements (`adjacent`, `separes_d3`, `separes_d6`, `separes_d10`), lointains fixes,
longueur constante en sections/mots/caractères, contrôles négatifs `closed_book`/`wrong_gist`,
héritage exact des prompts `gist`/`closed_book`/`wrong_gist` et de la notation de `r21_gist.py`,
dry-run `--unite` et JSON strict, CLI sans torch, garde du pré-enregistrement.
Aucun modèle n'est chargé, aucun GPU n'est touché, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import random
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_concurrents as rc  # noqa: E402
import r21_gist as rg  # noqa: E402

BRAS = ["adjacent", "separes_d3", "separes_d6", "separes_d10", "gist",
        "closed_book", "wrong_gist"]


def charger_strict(texte: str):
    return json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))


class TestR21Concurrents(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paras = rg.paragraphes(RACINE / "data/corpus_fr_litterature.txt")
        cls.rng = random.Random(20261203)
        cls.docs = [rc.construire_document(cls.paras, i, cls.rng, 12) for i in range(30)]
        cls.unite = rc.verifier_unite(cls.docs, BRAS)

    def test_documents_fait_lointains_positions_et_longueur(self):
        self.assertEqual(len(self.docs), 30)
        for doc in self.docs:
            self.assertEqual(len(doc["sections"]), 12)
            self.assertEqual(len(doc["blocs"]), 36)
            self.assertEqual(len(set([doc["fait"]] + doc["distracteurs"])), 6)
            self.assertEqual(rc._sections_contenant(doc["sections"], doc["phrase_fait"]), [2])
            self.assertEqual(rc._sections_contenant(doc["sections"], doc["fait"]), [2])
            longueurs = {}
            for nom in rc.BRAS_CONTENU:
                sections = rc.sections_contenu(doc, nom)
                self.assertEqual(len(sections), 12)
                self.assertTrue(all(s.strip() for s in sections), doc["id"])
                self.assertEqual(rc._sections_contenant(sections, doc["phrase_fait"]), [2])
                self.assertEqual(rc._sections_contenant(sections, doc["fait"]), [2])
                for sec, phrase in zip(rc.LOINTAINS_SECTIONS, doc["phrases_lointaines"]):
                    self.assertEqual(rc._sections_contenant(sections, phrase), [sec])
                vus_voisin = rc._sections_contenant(sections, doc["phrase_voisin"])
                vus_ancien = rc._sections_contenant(sections, doc["phrase_ancien"])
                if nom == "adjacent":
                    self.assertEqual(vus_voisin, [2])
                    self.assertEqual(vus_ancien, [2])
                    self.assertIn(f"{doc['phrase_fait']} {doc['phrase_voisin']} "
                                  f"{doc['phrase_ancien']}", sections[1])
                else:
                    s1, s2 = rc.POSITIONS_CONCURRENTS[nom]
                    self.assertEqual(vus_voisin, [s1])
                    self.assertEqual(vus_ancien, [s2])
                    self.assertNotIn(doc["phrase_voisin"], sections[1])
                    self.assertNotIn(doc["phrase_ancien"], sections[1])
                for c in [doc["fait"]] + doc["distracteurs"]:
                    self.assertEqual(sum(s.count(c) for s in sections), 1)
                longueurs[nom] = (len(sections), sum(len(s.split()) for s in sections),
                                  sum(len(s) for s in sections))
            self.assertEqual(len(set(longueurs.values())), 1, (doc["id"], longueurs))

    def test_prompts_controles_et_heritage_r21_gist(self):
        rng_ref = random.Random(20261203)
        refs = [rg.construire_document(self.paras, i, rng_ref, 12) for i in range(30)]
        for i, doc in enumerate(self.docs):
            ref = refs[i]
            self.assertEqual(doc["fait"], ref["fait"])
            self.assertEqual(doc["distracteurs"], ref["distracteurs"])
            self.assertEqual(doc["sections"][1], ref["sections"][1])
            self.assertEqual(doc["sections"][-1], ref["sections"][-1])
            autre = self.docs[(i + 1) % len(self.docs)]
            ref_autre = refs[(i + 1) % len(self.docs)]
            bras = rc.construire_bras(doc, autre, BRAS)
            ref_bras = rg.construire_bras(ref, ref_autre, ["gist", "closed_book", "wrong_gist"])
            for nom in ("gist", "closed_book", "wrong_gist"):
                self.assertEqual(bras[nom], ref_bras[nom], (doc["id"], nom))
            for nom in rc.BRAS_CONTENU:
                self.assertIn(doc["fait"], bras[nom])
                self.assertEqual(bras[nom].count("\n\nSection "), 12)
            self.assertNotIn(doc["fait"], bras["closed_book"])
            self.assertNotIn(doc["fait"], bras["wrong_gist"])
            self.assertIn("Section 2.", bras["gist"])
            self.assertNotEqual(bras["gist"], bras["wrong_gist"])

    def test_notation_heritee(self):
        for nom in rc.BRAS_CONNUS:
            attendu = 2 if nom in rc.BRAS_CONTENU or nom == "gist" else 0
            self.assertEqual(rc.section_du_fait(nom, 12), attendu)
        doc = self.docs[0]
        for nom in list(rc.BRAS_CONTENU) + ["gist"]:
            phrase = f"Le code est {doc['fait']} (section 2)."
            note = rc.noter_bras(phrase, doc, nom, 12)
            self.assertEqual(note, rg.noter(phrase, doc, "full2", 12))
            self.assertTrue(note["correct"])
            self.assertTrue(note["citation_juste"])
            self.assertFalse(note["code_invente"])
            self.assertFalse(note["refus"])
        faux = rc.noter_bras("Le code est ZZ-999 (section 5).", doc, "adjacent", 12)
        self.assertFalse(faux["correct"])
        self.assertFalse(faux["citation_juste"])
        self.assertTrue(faux["code_invente"])
        self.assertFalse(faux["refus"])
        autre = self.docs[1]
        faux2 = rc.noter_bras(f"Le code est {autre['fait']} (section 2).",
                              doc, "wrong_gist", 12)
        self.assertFalse(faux2["correct"])
        self.assertFalse(faux2["citation_juste"])
        self.assertTrue(faux2["code_invente"])
        refus = rc.noter_bras("inconnu", doc, "closed_book", 12)
        self.assertFalse(refus["correct"])
        self.assertTrue(refus["refus"])
        with self.assertRaises(ValueError):
            rc.noter_bras("x", doc, "inconnu", 12)

    def test_unite_verte_et_json_strict(self):
        res = self.unite
        self.assertTrue(res["controles_verts"], res["echecs"])
        self.assertEqual(res["echecs"], [])
        self.assertEqual(res["documents"], 30)
        self.assertEqual(res["sections"], 12)
        self.assertEqual(res["positions_attendues"], {
            "adjacent": [2, 2], "separes_d3": [3, 4],
            "separes_d6": [6, 7], "separes_d10": [10, 11]})
        for cle in ("fait_en_section_2", "positions_concurrents", "longueur_constante",
                    "code_cible_absent_closed_book", "code_cible_absent_wrong_gist"):
            self.assertEqual(res["controles"][cle], 30, cle)
        lm = res["longueurs_moyennes"]
        ref = lm["adjacent"]
        for nom in rc.BRAS_CONTENU:
            self.assertEqual(lm[nom], ref, nom)
        self.assertLess(lm["gist"]["mots"], lm["adjacent"]["mots"])
        self.assertGreater(lm["closed_book"]["mots"], 0)
        texte = json.dumps(res, ensure_ascii=False, allow_nan=False)
        strict = charger_strict(texte)
        self.assertEqual(strict["schema"], "drave.r21-concurrents-unite")

    def test_controles_negatifs_cpu(self):
        faux = dict(self.docs[0])
        faux["phrase_fait"] = "phrase de fait absente du document."
        res = rc.verifier_unite([faux], BRAS)
        self.assertFalse(res["controles_verts"])
        self.assertEqual(res["controles"]["fait_en_section_2"], 0)
        faux = dict(self.docs[0])
        faux["phrase_voisin"] = "phrase voisine absente du document."
        res = rc.verifier_unite([faux], BRAS)
        self.assertFalse(res["controles_verts"])
        self.assertEqual(res["controles"]["positions_concurrents"], 0)
        orig = rc.sections_contenu

        def asym(doc, nom):
            secs = list(orig(doc, nom))
            if nom == "separes_d6":
                secs[0] = secs[0] + " mot"
            return secs

        with mock.patch.object(rc, "sections_contenu", side_effect=asym):
            res = rc.verifier_unite([self.docs[0]], BRAS)
        self.assertFalse(res["controles_verts"])
        self.assertEqual(res["controles"]["longueur_constante"], 0)
        with mock.patch.object(rc, "QUESTION", rg.QUESTION + " " + self.docs[0]["fait"]):
            res = rc.verifier_unite([self.docs[0]], BRAS)
        self.assertFalse(res["controles_verts"])
        self.assertEqual(res["controles"]["code_cible_absent_closed_book"], 0)
        self.assertEqual(res["controles"]["code_cible_absent_wrong_gist"], 0)

    def test_preregistrement_et_garde_mesure(self):
        self.assertTrue(rc.PREREGISTREMENT.is_file())
        texte = rc.PREREGISTREMENT.read_text(encoding="utf-8")
        for attendu in ("Question", "Attendu", "Contrôle négatif",
                        "CUDA_VISIBLE_DEVICES=1", "reports/r21-concurrents.json"):
            self.assertIn(attendu, texte)
        with tempfile.TemporaryDirectory() as d:
            with mock.patch.object(rc, "PREREGISTREMENT", pathlib.Path(d) / "absent.md"):
                with self.assertRaises(SystemExit):
                    rc.mode_mesure(types.SimpleNamespace())

    def test_cli_unite_json_strict_sans_torch(self):
        with tempfile.TemporaryDirectory() as d:
            sortie = pathlib.Path(d) / "unite.json"
            r = subprocess.run(
                [sys.executable, str(RACINE / "tools/r21_concurrents.py"), "--unite",
                 "--json", str(sortie)],
                capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("contrôles : tous verts", r.stdout)
            res = charger_strict(sortie.read_text(encoding="utf-8"))
            self.assertTrue(res["controles_verts"])
            self.assertEqual(res["schema"], "drave.r21-concurrents-unite")
            self.assertEqual(res["documents"], 30)
        code = ("import sys; sys.path.insert(0, 'tools'); import r21_concurrents; "
                "print('torch' in sys.modules, 'transformers' in sys.modules)")
        r2 = subprocess.run([sys.executable, "-c", code], cwd=str(RACINE),
                            capture_output=True, text=True, timeout=30)
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertEqual(r2.stdout.strip(), "False False")

    def test_cli_modes_et_bras_invalide(self):
        script = str(RACINE / "tools/r21_concurrents.py")
        sans = subprocess.run([sys.executable, script], capture_output=True, text=True,
                              timeout=30)
        self.assertNotEqual(sans.returncode, 0)
        deux = subprocess.run([sys.executable, script, "--unite", "--mesure"],
                              capture_output=True, text=True, timeout=30)
        self.assertNotEqual(deux.returncode, 0)
        invalide = subprocess.run(
            [sys.executable, script, "--unite", "--documents", "2",
             "--conditions", "adjacent,inconnu"],
            capture_output=True, text=True, timeout=30)
        self.assertNotEqual(invalide.returncode, 0)
        self.assertIn("bras inconnus", invalide.stderr)
        trop_court = subprocess.run(
            [sys.executable, script, "--unite", "--documents", "2", "--sections", "11"],
            capture_output=True, text=True, timeout=30)
        self.assertNotEqual(trop_court.returncode, 0)
        self.assertIn("sections", trop_court.stderr)


if __name__ == "__main__":
    unittest.main()
