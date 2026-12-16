#!/usr/bin/env python3
"""test_interaction.py — I03 : états, clarification, confirmation, annulation, budget, rejeu."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402


class TestInteraction(unittest.TestCase):
    def test_demande_simple_settled(self):
        s = I.Session()
        r = s.evenement({"type": "demande", "surface": "jouer case:4",
                         "format": "commande-console"})
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["etat"]["statut"], "settled")
        self.assertTrue(r["action"])
        self.assertTrue(r["etat"]["justification"])
        self.assertEqual(r["etat"]["parent"], "s1")
        self.assertEqual(len(r["etat"]["empreinte"]), 64)

    def test_confirmation_requise_et_acceptee(self):
        s = I.Session()
        r = s.evenement({"type": "demande",
                         "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
                         "format": "commande-console"})
        self.assertTrue(r["ok"])
        self.assertEqual(r["etat"]["statut"], "confirmation")
        self.assertTrue(r["confirmation"]["requise"])
        rc = s.evenement({"type": "confirmation", "confirme": True})
        self.assertTrue(rc["ok"], rc)
        self.assertEqual(rc["etat"]["statut"], "settled")
        self.assertTrue(rc["action"])

    def test_confirmation_refusee(self):
        s = I.Session()
        s.evenement({"type": "demande",
                     "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
                     "format": "commande-console"})
        rc = s.evenement({"type": "confirmation", "confirme": False})
        self.assertFalse(rc["ok"])
        self.assertEqual(rc["refus"]["code"], "CONFIRMATION_REFUSEE")
        self.assertEqual(rc["etat"]["statut"], "ouvert")

    def test_clarification_et_choix(self):
        s = I.Session()
        ra = A.interpreter("jouer case:4", "commande-console")
        rb = A.interpreter("calculer formule:1/2", "commande-console")
        r = s.evenement({"type": "demande", "candidats": [ra, rb]})
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["etat"]["statut"], "clarification")
        self.assertEqual(len(r["clarification"]["candidats"]), 2)
        rc = s.evenement({"type": "choix", "choix": "c1"})
        self.assertTrue(rc["ok"], rc)
        self.assertEqual(rc["etat"]["statut"], "settled")
        self.assertEqual(rc["action"]["capacite"], "morpion.jouer")

    def test_annulation_et_interruption(self):
        s = I.Session()
        s.evenement({"type": "demande", "surface": "jouer case:0", "format": "commande-console"})
        r = s.evenement({"type": "annulation"})
        self.assertTrue(r["ok"])
        self.assertEqual(r["etat"]["candidats"], [])
        self.assertEqual(r["etat"]["parent"], "s1")
        s2 = I.Session()
        r2 = s2.evenement({"type": "interruption"})
        self.assertTrue(r2["ok"])
        self.assertEqual(r2["etat"]["statut"], "interrompu")
        r3 = s2.evenement({"type": "demande", "surface": "jouer case:1",
                           "format": "commande-console"})
        self.assertFalse(r3["ok"])
        self.assertEqual(r3["refus"]["code"], "SESSION_ARRETEE")

    def test_budget(self):
        s = I.Session(max_noeuds=1)
        s.evenement({"type": "demande", "surface": "jouer case:0", "format": "commande-console"})
        r = s.evenement({"type": "demande", "surface": "jouer case:1", "format": "commande-console"})
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "BUDGET_DEPASSE")
        self.assertEqual(r["etat"]["statut"], "epuise")

    def test_refus_et_rejeu(self):
        cas = [
            (I.Session(), {"type": "confirmation", "confirme": True}, "CONFIRMATION_SANS_ATTENTE"),
            (I.Session(), {"type": "choix", "choix": "c1"}, "CHOIX_SANS_ATTENTE"),
            (I.Session(), {"type": "annulation"}, "RIEN_A_ANNULER"),
            (I.Session(), {"type": "manger"}, "EVENEMENT_INCONNU"),
            (I.Session(), {"type": "demande", "surface": "voler case:0",
                           "format": "commande-console"}, "ACTION_INCONNUE"),
        ]
        for sess, evt, code in cas:
            r = sess.evenement(evt)
            self.assertFalse(r["ok"])
            self.assertEqual(r["refus"]["code"], code)
        seq = [
            {"type": "demande", "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
             "format": "commande-console"},
            {"type": "confirmation", "confirme": True},
        ]
        self.assertEqual(I.rejouer(seq), I.rejouer(seq))

    def test_mesure(self):
        m = I.mesurer()
        self.assertEqual(m["demandes"], m["actions"] * len(m["formats"]))
        self.assertEqual(m["actions_fermes"], m["actions"] * len(m["formats"]))
        self.assertEqual(m["invariance_actions"], m["actions"])
        for cle in ("clarification", "choix_ok", "annulation", "interruption", "budget", "rejeu"):
            self.assertTrue(m[cle], cle)
        self.assertTrue(all(m["refus"].values()), m["refus"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
