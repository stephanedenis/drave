"""Tests rapides de tools.interactions.parcours_interlingua (I-7)."""
import json
import unittest

from tools.interactions import parcours_interlingua as P


class TestParcoursInterlingua(unittest.TestCase):
    def test_parcours_complet_6_chantiers(self):
        p = P.parcours_integral()
        self.assertTrue(p["ok"])
        self.assertEqual(p["schema"], "drave.parcours.interlingua")
        self.assertEqual(len(p["etapes"]), 6)
        self.assertTrue(all(e["ok"] for e in p["etapes"]))
        noms = {e["nom"][:2] for e in p["etapes"]}
        self.assertEqual(noms, {"C1", "C2", "C3", "C4", "C5", "C6"})
        c = p["chiffres"]
        self.assertGreaterEqual(c["nb_objets"], 2)
        self.assertGreaterEqual(c["nb_annotations"], 4)
        self.assertEqual(c["nb_formats"], 6)
        self.assertEqual(c["nb_projections_c2"], 12)
        self.assertEqual(c["nb_surfaces_action"], 3)
        self.assertEqual(c["nb_actions_executees"], 3)
        self.assertEqual(c["nb_refus_obtenus"], c["nb_refus_attendus"])
        for valeur in p["fidelites"].values():
            self.assertEqual(valeur, 1.0)
        # JSON strict sans NaN
        texte = P.json_strict(p)
        self.assertNotIn("NaN", texte)
        self.assertEqual(json.loads(texte)["ok"], True)

    def test_determinisme_et_temps(self):
        m = P.mesurer()
        self.assertTrue(m["ok"])
        self.assertEqual(m["determinisme"], {"runs": 2, "identiques": True})
        self.assertLess(m["temps_s"], 12.0)
        self.assertEqual(len(m["etapes"]), 6)
        self.assertEqual(m["chiffres"]["nb_refus_obtenus"], 13)
        m2 = P.mesurer()
        self.assertTrue(m2["determinisme"]["identiques"])
        a = {k: v for k, v in m.items() if k not in ("temps_s", "temps_run_s")}
        b = {k: v for k, v in m2.items() if k not in ("temps_s", "temps_run_s")}
        self.assertEqual(P.json_strict(a), P.json_strict(b))

    def test_controles_negatifs_nommes(self):
        p = P.parcours_integral()
        par_nom = {c["nom"]: c for c in p["controles_negatifs"]}
        attendus = {
            "format_inconnu": "FORMAT_INCONNU",
            "annotation_invalide": "ANNOTATION_INVALIDE",
            "annotation_conflit": "ANNOTATION_CONFLIT",
            "action_hors_domaine": "HORS_DOMAINE",
            "action_params_invalides": "PARAMS_INVALIDE",
            "objet_altere": "HASH_INCOHERENT",
            "index_corrompu": "INDEX_INVALIDE",
            "proposition_non_qualifiee": "NON_QUALIFIEE",
            "proposition_modifiee": "PROPOSITION_MODIFIEE",
            "abstention_refusee": "NON_QUALIFIEE",
            "export_import_altere": "ADAPTATEUR_ILLISIBLE",
            "rejeu_altere": "REJEU_DIVERGENT",
            "encodeur_hors_domaine": "HORS_DOMAINE",
        }
        for nom, code in attendus.items():
            self.assertIn(nom, par_nom)
            self.assertTrue(par_nom[nom]["refuse"], nom)
            self.assertEqual(par_nom[nom]["attendu"], code)
            self.assertEqual(par_nom[nom]["obtenu"], code)
        self.assertTrue(all(c["refuse"] for c in p["controles_negatifs"]))


if __name__ == "__main__":
    unittest.main()
