#!/usr/bin/env python3
"""test_actions.py — I02 : RSN-action, capacités, surfaces, refus, idempotence."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions.commun import empreinte  # noqa: E402


class TestActions(unittest.TestCase):
    def test_surfaces_meme_action(self):
        surfaces = A._surfaces(A._actions_mesure()[0])
        r = {fid: A.interpreter(s, fid) for fid, s in surfaces.items()}
        for fid, res in r.items():
            self.assertTrue(res["ok"], (fid, res))
            self.assertEqual(res["empreinte"], empreinte(res["corps"]))
            self.assertEqual(res["annotation"]["format"], fid)
        self.assertEqual(len({res["empreinte"] for res in r.values()}), 1)

    def test_synonymes_et_assert(self):
        a = A.interpreter("jouer case:4", "commande-console")
        b = A.interpreter("play case:4", "commande-console")
        c = A.interpreter("coup case:4", "commande-console")
        self.assertTrue(a["ok"] and b["ok"] and c["ok"])
        self.assertEqual(a["empreinte"], b["empreinte"])
        self.assertEqual(a["empreinte"], c["empreinte"])
        self.assertEqual(A.assserer(a["corps"]), A.assserer(b["corps"]))
        self.assertEqual(A.assserer(a["corps"]), a["empreinte"])

    def test_capacite_et_enveloppe(self):
        r = A.interpreter("traduire texte de=fr vers=en texte='Le chat dort.' mode=auto",
                          "commande-console")
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["capacite"], "traduction.traduire")
        self.assertTrue(r["confirmation"])
        self.assertEqual(r["corps"]["parametres"]["texte"], "Le chat dort.")
        self.assertEqual(r["corps"]["nature"], "action")
        self.assertEqual(r["statut"], "hypothese")

    def test_refus_nommes(self):
        cas = [
            ("voler case:0", "commande-console", "ACTION_INCONNUE"),
            ("jouer case:9", "commande-console", "CIBLE_INVALIDE"),
            ("traduire texte de=fr vers=en", "commande-console", "PARAMETRE_MANQUANT"),
            ("traduire texte de=fr vers=en texte=x mode=magique",
             "commande-console", "PARAMETRE_INVALIDE"),
            ("jouer case:4 foo=1", "commande-console", "PARAMETRE_INCONNU"),
            ("jouer case:4", "inconnu", "FORMAT_ACTION_INCONNU"),
            ("{", "requete-http", "FORMAT_ILLISIBLE"),
            ('{"verbe":"jouer","cible":"case:4","x":1}', "requete-http", "FORMAT_ILLISIBLE"),
        ]
        for surface, fid, code in cas:
            r = A.interpreter(surface, fid)
            self.assertFalse(r["ok"], (surface, fid))
            self.assertEqual(r["refus"]["code"], code, (surface, r["refus"]))

    def test_mesure(self):
        m = A.mesurer()
        self.assertEqual(m["interpretations_ok"], m["interpretations"])
        self.assertEqual(m["parite_actions"], m["n_actions"])
        self.assertEqual(m["idempotence"], m["interpretations"])
        self.assertTrue(all(m["refus"].values()), m["refus"])
        self.assertEqual(m["empreintes_uniques"], m["n_actions"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
