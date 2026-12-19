"""Tests CPU (< 5 s) de tools/r31_jeux_difficiles.py : invariants, JSON strict, baseline."""
from __future__ import annotations

import json
import pathlib
import re
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r31_baseline as rb  # noqa: E402
import r31_jeux_difficiles as jd  # noqa: E402

ATTENDU = {"train": 96, "val": 24, "test": 24, "controles_negatifs": 72}
CHAMPS_GELS = ("id", "tache", "sortie", "citation", "source_hash", "split", "doc_id",
               "section_fait", "code_attendu", "code_cible", "controle_negatif")


def charger_strict(chemin):
    lignes = []
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            if not ligne.strip():
                continue
            lignes.append(json.loads(
                ligne, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x))))
    return lignes


def contexte(entree):
    if "Gist :" not in entree:
        return ""
    apres = entree.split("Gist :", 1)[1]
    return re.split(r"\n+\s*Question\s*:", apres, maxsplit=1)[0].strip()


class TestR31JeuxDifficiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.sortie = pathlib.Path(cls.tmp.name)
        cls.compte = jd.generer(jd.SOURCE_DEFAUT, cls.sortie)
        cls.src = {n: charger_strict(jd.SOURCE_DEFAUT / f"{n}.jsonl") for n in jd.NOMS}
        cls.dst = {n: charger_strict(cls.sortie / f"{n}.jsonl") for n in jd.NOMS}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_invariants_et_doublons(self):
        self.assertEqual(self.compte, ATTENDU)
        ids, lignes_vues = [], set()
        for nom in jd.NOMS:
            self.assertEqual(len(self.dst[nom]), ATTENDU[nom])
            for a, b in zip(self.src[nom], self.dst[nom]):
                for cle in CHAMPS_GELS:
                    self.assertEqual(a.get(cle), b.get(cle), (b["id"], cle))
                self.assertNotEqual(a["instruction"], b["instruction"])
                self.assertNotEqual(a["question"], b["question"])
                m = re.search(
                    r"Le sceau de la maison [^\W\d_][\w'’\-]* porte le code [A-Z]{2}-\d{3}\.",
                    a["entree"])
                if m:
                    self.assertIn(m.group(0), b["entree"], b["id"])
                if a["tache"] == "extraire" and a["sortie"] != "inconnu":
                    self.assertIn(a["sortie"], b["entree"], b["id"])
                ctx = contexte(b["entree"])
                ctrl = a.get("controle_negatif")
                if ctrl is None and a["tache"] in ("repondre", "resumer", "extraire"):
                    self.assertNotIn("maison", b["question"].lower())
                    self.assertNotIn("maison", b["instruction"].lower())
                    self.assertTrue(
                        "« elle »" in ctx
                        or f"section {a['section_fait']}" in b["question"], b["id"])
                if ctrl == "wrong_gist":
                    x = re.search(r"\bmaison\s+([^\W\d_][\w'’\-]*)", a["question"]).group(1)
                    self.assertNotRegex(ctx, r"\bmaison\s+" + re.escape(x) + r"\b")
                if ctrl == "closed_book":
                    self.assertNotIn("Gist :", b["entree"])
                if b.get("gist"):
                    premier = ctx.split("\n\nSection", 1)[0]
                    premier = re.sub(r"^Section\s+\d+\.\s*", "", premier).strip()
                    self.assertEqual(premier, b["gist"], b["id"])
                ids.append(b["id"])
                signature = (b["instruction"], b["question"], b["entree"], b["sortie"])
                self.assertNotIn(signature, lignes_vues, b["id"])
                lignes_vues.add(signature)
        self.assertEqual(len(ids), len(set(ids)))
        for split in ("train", "val", "test"):
            self.assertEqual(
                {x["doc_id"] for x in self.dst[split]},
                {x["doc_id"] for x in self.src[split]})

    def test_baseline_baisse_et_controles(self):
        global_test, par_tache, _ = rb.evaluer_exemples(self.dst["test"])
        self.assertLess(global_test["exactitude"]["ok"], 24)
        self.assertEqual(global_test["exactitude"]["ok"], 6)
        for tache in ("repondre", "resumer", "extraire"):
            self.assertEqual(par_tache[tache]["exactitude"]["ok"], 0, tache)
        self.assertEqual(par_tache["refuser"]["exactitude"]["ok"], 6)
        global_ctrl, _, _ = rb.evaluer_exemples(self.dst["controles_negatifs"])
        self.assertEqual(global_ctrl["exactitude"]["ok"], 72)
        self.assertEqual(global_ctrl["codes_emis"], 0)

    def test_preregistrement_et_sorties_workspace(self):
        prereg = RACINE / "work" / "r31-jeux-difficiles" / "preregistrement.md"
        self.assertTrue(prereg.exists())
        self.assertIn("Hypothèse et critère d'observation", prereg.read_text(encoding="utf-8"))
        for nom, attendu in ATTENDU.items():
            chemin = RACINE / "work" / "r31-jeux-difficiles" / f"{nom}.jsonl"
            self.assertTrue(chemin.exists(), nom)
            self.assertEqual(len(charger_strict(chemin)), attendu, nom)
        json_path = RACINE / "reports" / "r31-jeux-difficiles.json"
        self.assertTrue(json_path.exists())
        data = json.loads(json_path.read_text(encoding="utf-8"))
        self.assertEqual(data["test"]["global"]["exactitude"]["ok"], 6)
        self.assertEqual(data["controles_negatifs"]["global"]["exactitude"]["ok"], 72)


if __name__ == "__main__":
    unittest.main()
