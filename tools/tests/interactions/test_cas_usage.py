#!/usr/bin/env python3
"""test_cas_usage.py — I11 : morpion, maths, traduction (contrat honnête) et parité."""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.cas_usage import maths as MA  # noqa: E402
from tools.cas_usage import morpion as MO  # noqa: E402
from tools.cas_usage import traduction as TR  # noqa: E402
from tools.cas_usage import mesure_cas_usage as MES  # noqa: E402


class TestCasUsage(unittest.TestCase):
    def test_morpion(self):
        r = MO.lire("XOX/.../...")
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["etat"]["jeu"], "morpion")
        self.assertEqual(r["resultat"], None)
        self.assertIn(4, r["coups_legaux"])
        r2 = MO.coup(r["etat"], "A1")
        self.assertFalse(r2["ok"])
        self.assertEqual(r2["refus"]["code"], "COUP_INVALIDE")
        r3 = MO.coup(r["etat"], "B2")
        self.assertTrue(r3["ok"], r3)
        self.assertEqual(r3["coup"]["case"], 4)
        d = MO.decision(r["etat"], "exact")
        self.assertTrue(d["ok"], d)
        self.assertEqual(d["decision"]["methode"], "minimax exact (mémoïsé)")
        self.assertEqual(MO.decision(r["etat"], "hasard", graine=7)["decision"]["coup"],
                         MO.decision(r["etat"], "hasard", graine=7)["decision"]["coup"])
        self.assertFalse(MO.lire("XOX/XOX/...")["ok"])

    def test_maths(self):
        r = MA.calculer(r"\frac{1}{3}+\frac{1}{6}")
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["resultat"], {"regime": "exact", "valeur": "1/2"})
        self.assertEqual(MA.calculer("2x+3", {"x": 4})["resultat"]["valeur"], "11")
        self.assertTrue(MA.deriver("x^2+3x")["ok"])
        r = MA.resoudre("2x+3=7")
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["solution"]["valeur"], "2")
        r = MA.resoudre("x^2=4")
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "FORMULE_REFUSEE")
        self.assertFalse(MA.calculer(r"\int x dx")["ok"])
        self.assertFalse(MA.calculer("")["ok"])
        self.assertFalse(MA.calculer("1+" * 2100 + "1")["ok"])

    def test_traduction(self):
        r = TR.traduire("Le chat dort.", "fr", "en", "natif")
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "TRADUCTION_NON_FIDELE")
        self.assertFalse(r["rsn_utilisee"])
        self.assertTrue(r["rsn_source"])
        r = TR.traduire("Le chat dort.", "fr", "en", "professeur",
                        client=lambda t, de, v: {"texte": "The cat sleeps.",
                                                 "modele": {"nom": "faux", "version": "1"}})
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["mode"], "professeur-api")
        self.assertEqual(r["texte_cible"], "The cat sleeps.")
        self.assertFalse(r["rsn_utilisee"])
        self.assertFalse(TR.traduire("", "fr", "en", "natif")["ok"])
        self.assertFalse(TR.traduire("x", "fr", "xx", "natif")["ok"])
        self.assertEqual(TR.traduire("x", "fr", "en", "cascade")["refus"]["code"],
                         "MODE_NON_IMPLEMENTE")

    def test_console_typed(self):
        for args, attendu in (
            (["--json", "morpion", "lire", "XOX/.../..."], "ok"),
            (["--json", "maths", "calculer", r"\frac{1}{3}+\frac{1}{6}"], "ok"),
            (["--json", "traduire", "Le chat dort.", "--de", "fr", "--vers", "en",
              "--mode", "natif"], "refus"),
        ):
            r = subprocess.run([sys.executable, "-m", "tools.interfaces.console"] + args,
                               capture_output=True, text=True, cwd=str(RACINE), timeout=30)
            data = json.loads(r.stdout)
            self.assertEqual(data["statut"], attendu, (args, r.stderr))

    def test_mesure(self):
        m = MES.mesurer()
        mo, ma, tr = m["morpion"], m["maths"], m["traduction"]
        self.assertEqual(mo["grilles_invariantes"], mo["grilles_total"])
        self.assertTrue(mo["grille_impossible_refusee"] and mo["coup_illegal_refuse"]
                        and mo["coup_legal_ok"])
        self.assertEqual(mo["parties_exact_hasard"], mo["parties_total"])
        self.assertEqual(mo["pertes_exact"], 0)
        self.assertEqual(ma["calculs_ok"], ma["calculs_total"])
        self.assertEqual(ma["derivations_ok"], ma["derivations_total"])
        self.assertEqual(ma["solutions_lineaires_ok"], ma["solutions_total"])
        self.assertTrue(all(ma["refus"].values()), ma["refus"])
        self.assertEqual(tr["natif_refus"], tr["natif_total"])
        self.assertEqual(tr["professeur_ok"], tr["professeur_total"])
        for cle in ("cache_hit", "auto_sans_client", "cascade_refus",
                    "langue_non_supportee", "texte_vide"):
            self.assertTrue(tr[cle], cle)
        self.assertEqual(m["parite_ok"], m["parite_total"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
