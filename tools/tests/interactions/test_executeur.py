#!/usr/bin/env python3
"""test_executeur.py — I04 : permissions, confirmation, effets vérifiés, audit, annulation."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402
from tools.cas_usage import morpion as MO  # noqa: E402


class TestExecuteur(unittest.TestCase):
    def setUp(self):
        self.etat = MO.lire(".../.../...")["etat"]
        self.act = A.interpreter("jouer case:0", "commande-console")
        self.perms = list(self.act["permissions"])

    def test_execution_et_effet(self):
        ex = E.Executeur()
        r = ex.executer(self.act, self.etat, {"permissions": self.perms})
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["effets"][0]["code"], "pose_symbole")
        self.assertTrue(r["effets"][0]["verifie"])
        self.assertEqual(r["etat_apres"]["corps"]["cases"][0], "X")
        self.assertTrue(r["annulable"])
        self.assertEqual(len(ex.audit()["journal"]), 1)

    def test_idempotence_et_annulation(self):
        ex = E.Executeur()
        r1 = ex.executer(self.act, self.etat, {"permissions": self.perms})
        r2 = ex.executer(self.act, self.etat, {"permissions": self.perms})
        self.assertTrue(r2["ok"])
        self.assertTrue(r2["rejoue"])
        self.assertEqual(r2["etat_apres"], r1["etat_apres"])
        a = ex.annuler(r1["execution_id"])
        self.assertTrue(a["ok"], a)
        self.assertEqual(a["etat_apres"], self.etat)
        # une action non annulable (maths)
        am = A.interpreter("calculer formule:1/2+1/3", "commande-console")
        rm = ex.executer(am, {}, {"permissions": list(am["permissions"])})
        self.assertTrue(rm["ok"])
        self.assertEqual(ex.annuler(rm["execution_id"])["refus"]["code"],
                         "ANNULATION_INTERDITE")
        self.assertEqual(ex.annuler("inconnu")["refus"]["code"], "ANNULATION_INCONNUE")

    def test_refus(self):
        ex = E.Executeur()
        cas = [
            (self.act, self.etat, {}, "PERMISSION_REFUSEE"),
            (A.interpreter("traduire texte de=fr vers=en texte='Le chat dort.'",
                           "commande-console"), {}, {"permissions": ["traduction.traduire"]},
             "CONFIRMATION_REQUISE"),
            (A.interpreter("traduire texte de=fr vers=en texte='Le chat dort.'",
                           "commande-console"), {},
             {"permissions": ["traduction.traduire"], "confirmation": True},
             "EFFET_NON_VERIFIABLE"),
            (self.act, self.etat, {"permissions": self.perms, "budget": 0}, "BUDGET_DEPASSE"),
            (self.act, MO.lire("X../.../...")["etat"], {"permissions": self.perms},
             "PRECONDITION_FAUSSE"),
        ]
        for act, etat, ctx, code in cas:
            r = ex.executer(act, etat, ctx)
            self.assertFalse(r["ok"], code)
            self.assertEqual(r["refus"]["code"], code)
        # un refus ne modifie jamais l'état
        r = ex.executer(self.act, self.etat, {"permissions": []})
        self.assertEqual(r["etat_avant"], self.etat)
        self.assertIsNone(r.get("etat_apres"))

    def test_mesure(self):
        m = E.mesurer()
        self.assertEqual(m["executions_ok"], m["executions_total"])
        self.assertEqual(m["effets_verifies"], m["executions_ok"])
        self.assertEqual(m["idempotence"], m["executions_ok"])
        self.assertEqual(m["annulations_ok"], 4)
        self.assertTrue(all(m["refus"].values()), m["refus"])
        self.assertTrue(m["rejeu"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
