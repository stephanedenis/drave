#!/usr/bin/env python3
"""test_consignes_analogie.py — verrouille le corpus d'analogie N4.9.

Vérifie : format JSONL (`q`, `r`, `regle`), comptes (9 règles × 98 formes = 882),
absence des règles d'évaluation (`crochets`, `trois_fois`), bons mots (49 mots vus,
aucun mot tenu), transformations correctes dans les deux casses, déterminisme du CLI.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = RACINE / "tools" / "generer_consignes_analogie.py"
DATA_TRAIN = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL = RACINE / "data" / "consignes_val.jsonl"

ATTENDU_REGLE = {
    "repete": ("Répète", lambda m: m),
    "maj": ("Mets en majuscules", lambda m: m.upper()),
    "min": ("Mets en minuscules", lambda m: m.lower()),
    "deux": ("Écris deux fois", lambda m: f"{m} {m}"),
    "parentheses": ("Mets entre parenthèses", lambda m: f"({m})"),
    "guillemets": ("Mets entre guillemets", lambda m: f"« {m} »"),
    "accolades": ("Mets entre accolades", lambda m: "{" + m + "}"),
    "quatre": ("Écris quatre fois", lambda m: " ".join([m] * 4)),
    "cinq": ("Écris cinq fois", lambda m: " ".join([m] * 5)),
}


def mots_de(chemin: pathlib.Path) -> set[str]:
    return {
        json.loads(l)["q"].split(" : ", 1)[1].lower()
        for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()
    }


class TestConsignesAnalogie(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = tempfile.TemporaryDirectory()
        cls.chemin = pathlib.Path(cls.tmp.name) / "analogie.jsonl"
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--sortie", str(cls.chemin)],
            capture_output=True, text=True, cwd=str(RACINE),
        )
        if r.returncode != 0:
            raise AssertionError(f"CLI en échec : {r.stderr}")
        cls.lignes = cls.chemin.read_text(encoding="utf-8").splitlines()
        cls.rows = [json.loads(l) for l in cls.lignes if l.strip()]

    @classmethod
    def tearDownClass(cls) -> None:
        cls.tmp.cleanup()

    def test_format(self) -> None:
        self.assertTrue(self.lignes)
        for row in self.rows:
            self.assertEqual(set(row), {"q", "r", "regle"})
            self.assertIn(row["regle"], ATTENDU_REGLE)
            libelle, _ = ATTENDU_REGLE[row["regle"]]
            self.assertTrue(row["q"].startswith(libelle + " : "))
            self.assertTrue(row["r"])
            self.assertIsInstance(row["r"], str)

    def test_comptes(self) -> None:
        self.assertEqual(len(self.rows), 882)
        par_regle: dict[str, int] = {}
        for row in self.rows:
            par_regle[row["regle"]] = par_regle.get(row["regle"], 0) + 1
        self.assertEqual(set(par_regle), set(ATTENDU_REGLE))
        for regle, n in par_regle.items():
            self.assertEqual(n, 98, regle)
        majuscules = sum(1 for r in self.rows if r["q"].split(" : ", 1)[1].isupper())
        minuscules = sum(1 for r in self.rows if r["q"].split(" : ", 1)[1].islower())
        self.assertEqual(majuscules, 9 * 49)
        self.assertEqual(minuscules, 9 * 49)

    def test_aucune_regle_eval_dans_train(self) -> None:
        interdit = ("crochets", "trois fois", "trois_fois")
        for row in self.rows:
            texte = (row["q"] + " " + row["regle"]).lower()
            for mot in interdit:
                self.assertNotIn(mot, texte, row)
        self.assertNotIn("crochets", ATTENDU_REGLE)
        self.assertNotIn("trois_fois", ATTENDU_REGLE)

    def test_mots_et_transformations(self) -> None:
        vus = mots_de(DATA_TRAIN)
        tenus = mots_de(DATA_VAL)
        self.assertEqual(len(vus), 49)
        self.assertEqual(vus & tenus, set())
        attendus: set[tuple[str, str]] = set()
        for regle, (libelle, transfo) in ATTENDU_REGLE.items():
            for mot in vus:
                for forme in (mot, mot.upper()):
                    attendus.add((f"{libelle} : {forme}", str(transfo(forme))))
        obtenus = {(r["q"], r["r"]) for r in self.rows}
        self.assertEqual(len(obtenus), len(self.rows))
        self.assertEqual(obtenus, attendus)
        # Aucun mot tenu dans une entrée.
        for row in self.rows:
            forme = row["q"].split(" : ", 1)[1].lower()
            self.assertNotIn(forme, tenus)

    def test_determinisme(self) -> None:
        autre = pathlib.Path(self.tmp.name) / "analogie2.jsonl"
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--sortie", str(autre)],
            capture_output=True, text=True, cwd=str(RACINE),
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.chemin.read_bytes(), autre.read_bytes())
        self.assertTrue(self.chemin.read_text(encoding="utf-8").endswith("\n"))


if __name__ == "__main__":
    unittest.main()
