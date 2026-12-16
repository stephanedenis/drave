#!/usr/bin/env python3
"""test_natif_multisurface.py — I09 (partiel) : ports N1/N2/N3, domaine D, A/B."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import natif_multisurface as N  # noqa: E402


class TestNatifMultisurface(unittest.TestCase):
    def test_ports_et_domaine(self):
        corps = {"type": "document", "titre": "x", "paragraphes": [], "liste": []}
        p = N.PortN2(["classe-a", "classe-b"]).entrainer([corps], ["classe-a"])
        self.assertEqual(p.phi(corps), p.phi(corps))
        with self.assertRaises(N.Refus) as ctx:
            N.PortN2(["classe-a"]).predire({"type": "document"})
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
        with self.assertRaises(N.Refus) as ctx2:
            p.predire({"type": "document"}, tache="autre")
        self.assertEqual(ctx2.exception.code, "HORS_DOMAINE")
        p3 = N.PortN3(["morpion.jouer"], entraine=True)
        with self.assertRaises(N.Refus) as ctx3:
            p3.predire({"corps": {}}, action="maths.calculer")
        self.assertEqual(ctx3.exception.code, "HORS_DOMAINE")

    def test_mesure_et_ab(self):
        m = N.mesurer()
        self.assertGreaterEqual(len(m["ab"]), 3)
        self.assertEqual(m["phi_invariant_format"], m["phi_total"])
        self.assertTrue(all(m["refus"].values()), m["refus"])
        self.assertFalse(m["port_natif_reel"]["entraine"])
        for x in m["ab"]:
            self.assertGreaterEqual(x["classique"], 0.9, x)
            self.assertIn(x["gagnant"], ("classique", "neuronal"))
            self.assertTrue(x["verdict"])
        # sur ces tâches, le classique atteint 1,0 : le neuronal ne peut pas le battre.
        self.assertTrue(m["classique_gagne_partout"])
        if m["drvm"]["disponible"]:
            self.assertIsNone(m["drvm"]["blocage"])
            self.assertEqual(len(m["drvm"]["ab"]), 3)
            self.assertEqual(m["drvm"]["phi_invariant_format"], m["drvm"]["phi_total"])
            self.assertTrue(all(x["gagnant"] in ("classique", "neuronal")
                                for x in m["drvm"]["ab"]))
        else:
            self.assertEqual(m["drvm"]["blocage"], "MOTEUR_DRVM_ABSENT")
        # le port DRVM réel : une extraction déterministe si le binaire/modèle existe
        d = N.PortDRVM()
        if d.disponible():
            f1 = d.caracteristiques("Le chat dort.")
            f2 = d.caracteristiques("Le chat dort.")
            self.assertEqual(f1, f2)
            self.assertIn("l0", f1)
            info = d.inspecter()
            self.assertIsNotNone(info)
            self.assertGreaterEqual(info.get("blocs", 0), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
