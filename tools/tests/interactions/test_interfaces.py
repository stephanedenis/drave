#!/usr/bin/env python3
"""test_interfaces.py — I10 : parité console/API, refus, sécurité, UI, shell."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import mesure_interfaces as M  # noqa: E402


class TestInterfaces(unittest.TestCase):
    def test_enveloppe_et_codes(self):
        r = C.executer({"schema": "drave.commande", "version": 1, "commande": "sante",
                        "params": {}})
        self.assertEqual(r["statut"], "ok")
        self.assertEqual(C.code_console(r), 0)
        self.assertEqual(C.code_http(r), 200)
        r = C.executer({"commande": "format.lire",
                        "params": {"surface": "TITRE: x\n", "format": "inconnu"}})
        self.assertEqual(r["statut"], "refus")
        self.assertEqual(C.code_console(r), 3)
        self.assertEqual(C.code_http(r), 422)
        r = C.executer({"commande": "inconnue", "params": {}})
        self.assertEqual(C.code_console(r), 5)
        self.assertEqual(C.code_http(r), 400)
        r = C.executer({"commande": "format.lire", "params": {"surface": "x"}})
        self.assertEqual(r["statut"], "refus")

    def test_commandes_etendues(self):
        r = C.executer({"commande": "socle.enregistrer",
                        "params": {"texte": "Le dragon dort.", "langue": "fr"}})
        self.assertEqual(r["statut"], "ok", r)
        obj = r["resultat"]["objet"]
        r2 = C.executer({"commande": "socle.decoder", "params": {"objet": obj}})
        self.assertEqual(r2["statut"], "ok", r2)
        self.assertEqual(r2["resultat"]["texte"], "Le dragon dort.")
        r3 = C.executer({"commande": "promotion.detecter",
                         "params": {"textes": ["Le dragon dort.", "Le dragon mange."]}})
        self.assertEqual(r3["statut"], "ok", r3)
        self.assertIn("dragon", r3["resultat"]["eligibles"])
        r4 = C.executer({"commande": "promotion.promouvoir",
                         "params": {"textes": ["Le dragon dort.", "Le dragon mange."],
                                    "ecart": "dragon",
                                    "fait": {"porte": True, "controle_negatif": "temoin"}}})
        self.assertEqual(r4["statut"], "ok", r4)
        self.assertEqual(r4["resultat"]["patchs_resorbes"], 2)
        # exécuteur : permission requise ; sans permission → refus 422/3
        act = C.executer({"commande": "action.interpreter",
                          "params": {"surface": "jouer case:0", "format": "commande-console"}})["resultat"]
        etat = C.executer({"commande": "morpion.lire",
                           "params": {"surface": ".../.../..."}})["resultat"]["etat"]
        r5 = C.executer({"commande": "executeur.executer",
                         "params": {"action": act, "etat": etat,
                                    "permissions": ["partie.jouer"]}})
        self.assertEqual(r5["statut"], "ok", r5)
        self.assertTrue(r5["resultat"]["effets"][0]["verifie"])
        r6 = C.executer({"commande": "executeur.executer",
                         "params": {"action": act, "etat": etat, "permissions": []}})
        self.assertEqual(r6["statut"], "refus")
        self.assertEqual(r6["refus"]["code"], "PERMISSION_REFUSEE")

    def test_mesure_complete(self):
        m = M.mesurer()
        self.assertEqual(m["parite_ok"], m["parite_total"],
                         [c for c in m["parite"] if not c["ok"]])
        self.assertEqual(m["refus_ok"], m["refus_total"],
                         [c for c in m["refus"] if not c["ok"]])
        self.assertEqual(m["securite_ok"], m["securite_total"],
                         {k: v for k, v in m["securite"].items() if not v})
        self.assertTrue(m["shell"])
        self.assertGreaterEqual(m["parite_total"], 12)
        self.assertGreaterEqual(m["securite_total"], 10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
