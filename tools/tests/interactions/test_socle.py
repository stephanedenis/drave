#!/usr/bin/env python3
"""test_socle.py — I06 : fidélité, déterminisme, patchs (traces d'échec), version, refus."""
from __future__ import annotations

import copy
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import socle as S  # noqa: E402
from tools.interactions.commun import empreinte  # noqa: E402


class TestSocle(unittest.TestCase):
    def setUp(self):
        self.socle = S.Socle()

    def test_encode_decode_fidele(self):
        for t in ("Le chat dort.", "Le chien mange la souris.",
                  "Le chat dort à Paris.", "Le dragon dort."):
            r = self.socle.enregistrer(t, langue="fr")
            self.assertTrue(r["ok"], r)
            obj = r["objet"]
            self.assertEqual(obj["schema"], "drave.objet")
            self.assertEqual(obj["id"], "sha256:" + obj["sha256"])
            self.assertEqual(obj["sha256"], empreinte(obj["corps"]))
            d = self.socle.decoder(obj)
            self.assertTrue(d["ok"], d)
            self.assertEqual(d["texte"], t)
            d2 = self.socle.decoder(obj["id"])
            self.assertEqual(d2["texte"], t)
            self.assertEqual(r["patchs"], len(obj["corps"]["patchs"]))
            self.assertEqual(r["candidat"], r["patchs"] > 0)
            # déterminisme : second encodage → même id
            r2 = self.socle.enregistrer(t, langue="fr")
            self.assertEqual(r2["objet"]["id"], obj["id"])

    def test_patch_trace_et_candidats(self):
        r = self.socle.enregistrer("Le dragon dort.")
        self.assertTrue(r["ok"])
        obj = r["objet"]
        self.assertEqual(r["patchs"], 1)
        patch = obj["corps"]["patchs"][0]
        self.assertEqual(patch["ecart"], "dragon")
        self.assertEqual(patch["contenu"], {"type": "unite", "position": 2})
        self.assertTrue(r["candidat"])
        c = self.socle.candidats()
        self.assertTrue(c["ok"])
        self.assertIn(obj["id"], [x["id"] for x in c["candidats"]])
        self.assertIn("dragon", c["candidats"][0]["ecarts"])

    def test_version_et_diff(self):
        v1 = self.socle.versionner()["version_dictionnaire"]
        alt = copy.deepcopy(self.socle.dictionnaire)
        alt["nipada"]["contenus"] = alt["nipada"]["contenus"] + ["dragon"]
        v2 = self.socle.versionner(alt)["version_dictionnaire"]
        self.assertNotEqual(v1, v2)
        a = self.socle.enregistrer("Le chat dort.")["objet"]
        b = self.socle.enregistrer("Le chien dort.")["objet"]
        d = self.socle.diff(a, b)
        self.assertTrue(d["ok"])
        self.assertFalse(d["identiques"])
        self.assertTrue(d["diff"])
        self.assertTrue(self.socle.diff(a, a)["identiques"])

    def test_refus(self):
        socle = self.socle
        obj = socle.enregistrer("Le chat dort.")["objet"]
        alt = copy.deepcopy(socle.dictionnaire)
        alt["nom"] = "autre"
        alt["nipada"]["contenus"] = alt["nipada"]["contenus"] + ["dragon"]
        # hash faux
        faux = copy.deepcopy(obj)
        faux["corps"]["patchs"] = [{"position": 0, "ecart": "x", "raison": "test",
                                    "contenu": {"type": "unite", "position": 0}}]
        self.assertEqual(socle.decoder(faux)["refus"]["code"], "HASH_INVALIDE")
        # mauvaise version de dictionnaire
        self.assertEqual(socle.decoder(obj, alt)["refus"]["code"], "VERSION_DICTIONNAIRE")
        # patch supprimé mais hash recalculé → PATCH_INCONNU
        dragon = socle.enregistrer("Le dragon dort.")["objet"]
        corps = copy.deepcopy(dragon["corps"])
        corps["patchs"] = []
        sans = copy.deepcopy(dragon)
        sans["corps"] = corps
        sha = empreinte(corps)
        sans["sha256"] = sha
        sans["id"] = "sha256:" + sha
        self.assertEqual(socle.decoder(sans)["refus"]["code"], "PATCH_INCONNU")
        # patch en trop
        corps2 = copy.deepcopy(dragon["corps"])
        corps2["patchs"] = list(corps2["patchs"]) + [
            {"position": 0, "ecart": "y", "raison": "test",
             "contenu": {"type": "unite", "position": 0}}]
        extra = copy.deepcopy(dragon)
        extra["corps"] = corps2
        sha2 = empreinte(corps2)
        extra["sha256"] = sha2
        extra["id"] = "sha256:" + sha2
        self.assertEqual(socle.decoder(extra)["refus"]["code"], "PATCH_INCONNU")
        # objet inconnu / invalide / dictionnaire invalide
        self.assertEqual(socle.lire("inconnu")["refus"]["code"], "OBJET_INCONNU")
        invalide = copy.deepcopy(obj)
        invalide.pop("corps")
        self.assertEqual(socle.decoder(invalide)["refus"]["code"], "OBJET_INVALIDE")
        self.assertEqual(socle.versionner({"schema": "drave.dictionnaire"})["refus"]["code"],
                         "DICTIONNAIRE_INVALIDE")

    def test_mesure(self):
        m = S.mesurer()
        self.assertEqual(m["fidelite"], m["n_textes"])
        self.assertEqual(m["determinisme"], m["n_textes"])
        self.assertEqual(m["tracabilite"], m["n_textes"])
        self.assertEqual(m["candidats_detection_ok"], m["n_textes"])
        self.assertEqual(m["candidats_porteurs"], 2)
        self.assertTrue(all(m["refus"].values()), m["refus"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
