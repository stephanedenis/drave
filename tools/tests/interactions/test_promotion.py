#!/usr/bin/env python3
"""test_promotion.py — I08 : candidats, fait, extension conservatrice, version."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import promotion as P  # noqa: E402
from tools.interactions.socle import Socle  # noqa: E402


class TestPromotion(unittest.TestCase):
    def setUp(self):
        self.socle = P._socle_mesure()
        self.fait = {"porte": True, "controle_negatif": "temoin"}

    def test_detection(self):
        d = P.detecter_candidats(self.socle)
        self.assertTrue(d["ok"])
        self.assertEqual(d["eligibles"], ["dragon"])
        par = {c["ecart"]: c for c in d["candidats"]}
        self.assertEqual(par["dragon"]["n_contenus"], 3)
        self.assertEqual(par["à"]["n_contenus"], 1)

    def test_promotion_et_conservatisme(self):
        r = P.promouvoir(self.socle, "dragon", self.fait, reference_git="ref-test")
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["patchs_avant"], 4)
        self.assertEqual(r["patchs_apres"], 1)
        self.assertEqual(r["patchs_resorbes"], 3)
        self.assertNotEqual(r["dictionnaire_avant"]["version"],
                            r["dictionnaire_apres"]["version"])
        self.assertEqual(r["reference_git"], "ref-test")
        self.assertEqual(len(r["reencodage"]), 6)
        for x in r["reencodage"]:
            self.assertTrue(x["fidele"])
            self.assertLessEqual(x["patchs_apres"], x["patchs_avant"])
            self.assertLessEqual(x["taille_apres"], x["taille_avant"])
        # le dictionnaire nouveau contient dragon et garde les anciens tokens en préfixe
        d_avant, d_apres = self.socle.dictionnaire, r["dictionnaire"]
        self.assertEqual(d_apres["nipada"]["contenus"][:len(d_avant["nipada"]["contenus"])],
                         d_avant["nipada"]["contenus"])
        self.assertIn("dragon", d_apres["nipada"]["contenus"])
        # un objet décodé avec l'ancien dictionnaire reste lisible ; avec le nouveau, version refusée
        obj = self.socle.objets()[0]
        self.assertTrue(self.socle.decoder(obj)["ok"])
        self.assertEqual(self.socle.decoder(obj, d_apres)["refus"]["code"],
                         "VERSION_DICTIONNAIRE")
        # déjà présent
        socle2 = Socle(d_apres)
        for t in P.TEXTES_MESURE:
            socle2.enregistrer(t, langue="fr")
        self.assertEqual(P.promouvoir(socle2, "dragon", self.fait)["refus"]["code"],
                         "DEJA_PRESENT")

    def test_refus(self):
        cas = [
            (lambda: P.promouvoir(self.socle, "dragon", None), "FAIT_ABSENT"),
            (lambda: P.promouvoir(self.socle, "dragon", {"porte": True}), "FAIT_INSUFFISANT"),
            (lambda: P.promouvoir(self.socle, "dragon",
                                  {"porte": False, "controle_negatif": "x"}), "FAIT_INSUFFISANT"),
            (lambda: P.promouvoir(self.socle, "à", self.fait), "CANDIDAT_UNIQUE"),
            (lambda: P.promouvoir(self.socle, "zzz", self.fait), "CANDIDAT_INCONNU"),
            (lambda: P.promouvoir(self.socle, "dragon", self.fait, cible="inconnu"),
             "CIBLE_INVALIDE"),
            (lambda: P.verifier_version(self.socle.dictionnaire, None), "VERSION_ABSENTE"),
            (lambda: P.verifier_version(self.socle.dictionnaire, "0" * 64), "VERSION_INVALIDE"),
        ]
        for appel, code in cas:
            r = appel()
            self.assertFalse(r["ok"], code)
            self.assertEqual(r["refus"]["code"], code)
        r = P.verifier_version(self.socle.dictionnaire,
                               P.version_dictionnaire(self.socle.dictionnaire))
        self.assertTrue(r["ok"], r)

    def test_mesure(self):
        m = P.mesurer()
        self.assertTrue(m["promu"])
        self.assertTrue(m["reencodage_fidele"])
        self.assertTrue(m["extension_conservatrice"])
        self.assertTrue(m["version_changee"])
        self.assertTrue(m["dragon_resorbe"])
        self.assertTrue(m["a_restant_unique"])
        self.assertTrue(m["version_valide"])
        self.assertEqual(m["patchs_resorbes"], 3)
        self.assertTrue(all(m["refus"].values()), m["refus"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
