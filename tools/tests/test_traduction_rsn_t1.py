#!/usr/bin/env python3
"""Tests du chantier T1 (R53) : pipeline RSN/interlingua, métriques, contrôles, JSON."""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import traduction_rsn_commun as C  # noqa: E402
from tools import traduction_rsn_t1 as T  # noqa: E402


class TestPipeline(unittest.TestCase):
    def test_pipeline_fr_vers_en(self):
        o = T.executer_pipeline("Le chat dort sur le toit.", "fr", "en", langue_permutee="fr")
        self.assertFalse(o["refus"])
        self.assertGreater(o["n_candidats"], 0)
        self.assertGreater(o["n_predications"], 0)
        self.assertTrue(o["sortie_rsn"])
        self.assertTrue(o["interlingua_ok"])
        self.assertTrue(o["format_ok"])
        self.assertTrue(o["sortie_pleine"].startswith("TITRE: rsn\n"))
        self.assertIn("PARAGRAPHE:", o["sortie_pleine"])
        # la langue cible n'entre que dans l'annotation du format : la sortie ne change pas
        self.assertEqual(o["sortie_pleine"], o["sortie_permutee"])

    def test_pipeline_texte_vide_refuse(self):
        o = T.executer_pipeline("", "fr", "en")
        self.assertTrue(o["refus"])
        self.assertEqual(o["sortie_rsn"], "")
        self.assertEqual(o["sortie_pleine"], "")
        self.assertIsNone(o["interlingua_ok"])
        self.assertFalse(o["format_ok"])

    def test_pipeline_deterministe(self):
        a = T.executer_pipeline("The cat sleeps on the roof.", "en", "fr")
        b = T.executer_pipeline("The cat sleeps on the roof.", "en", "fr")
        self.assertEqual(a["sortie_rsn"], b["sortie_rsn"])
        self.assertEqual(a["sortie_pleine"], b["sortie_pleine"])


class TestMetriques(unittest.TestCase):
    def _cas(self, n=4):
        recs = [
            {"id": f"p:{i}", "unite": f"ch{i + 1}", "split": "test",
             "source": f"source unique {i} alpha", "target": f"cible unique {i} beta"}
            for i in range(n)
        ]
        return recs

    def test_copie_source_egale_plancher(self):
        recs = self._cas()
        sorties = [{
            "refus": False, "n_candidats": 3, "n_predications": 1, "n_faits": 2,
            "sortie_rsn": r["source"], "sortie_pleine": r["source"],
            "sortie_permutee": r["source"], "interlingua_ok": True,
            "format_ok": True, "format_permute_ok": True,
        } for r in recs]
        m = T.metriques_direction(recs, sorties)
        self.assertEqual(m["n"], 4)
        self.assertEqual(m["plein"]["moyenne"], m["plancher"]["moyenne"])
        self.assertEqual(m["rsn"]["moyenne"], m["plancher"]["moyenne"])
        self.assertEqual(m["plein"]["gagne_plancher"], 0)
        self.assertEqual(m["controles"]["surface_source"], m["plancher"]["moyenne"])
        self.assertEqual(m["controles"]["sortie_vide"], 0.0)
        self.assertEqual(m["controles"]["langue_cible_permutee"]["changements"], 0)
        self.assertEqual(m["controles"]["langue_cible_permutee"]["taux_changement_parmi_non_vides"], 0.0)
        self.assertEqual(m["couverture"]["interlingua_ok"], 4)
        self.assertEqual(m["couverture"]["format_ok"], 4)

    def test_sorties_vides(self):
        recs = self._cas(2)
        sorties = [{
            "refus": True, "n_candidats": 0, "n_predications": 0, "n_faits": 0,
            "sortie_rsn": "", "sortie_pleine": "", "sortie_permutee": "",
            "interlingua_ok": None, "format_ok": False, "format_permute_ok": False,
        } for _ in recs]
        m = T.metriques_direction(recs, sorties)
        self.assertEqual(m["plein"]["moyenne"], 0.0)
        self.assertEqual(m["rsn"]["moyenne"], 0.0)
        self.assertEqual(m["couverture"]["refus_rsn"], 2)
        self.assertEqual(m["couverture"]["sorties_pleines_vides"], 2)
        self.assertEqual(m["couverture"]["interlingua_null"], 2)
        self.assertEqual(m["controles"]["langue_cible_permutee"]["non_vides"], 0)

    def test_melange_change_la_reference(self):
        recs = self._cas(3)
        # sortie = la référence cible elle-même -> correct 100 ; décalé doit chuter
        sorties = [{
            "refus": False, "n_candidats": 1, "n_predications": 1, "n_faits": 0,
            "sortie_rsn": r["target"], "sortie_pleine": r["target"],
            "sortie_permutee": r["target"], "interlingua_ok": True,
            "format_ok": True, "format_permute_ok": True,
        } for r in recs]
        m = T.metriques_direction(recs, sorties)
        self.assertEqual(m["plein"]["moyenne"], 100.0)
        self.assertLess(m["controles"]["reference_decalee"], 100.0)

    def test_ic_diff_appariee(self):
        a = T.ic_diff_appariee([1.0, 2.0, 3.0], [0.0, 0.0, 0.0], 200, 0)
        b = T.ic_diff_appariee([1.0, 2.0, 3.0], [0.0, 0.0, 0.0], 200, 0)
        self.assertEqual(a, b)
        self.assertEqual(len(a), 2)
        self.assertLessEqual(a[0], a[1])


class TestRapport(unittest.TestCase):
    def test_rapport_json_si_present(self):
        chemin = RACINE / "reports" / "traduction-rsn-t1.json"
        if not chemin.exists():
            self.skipTest("rapport T1 pas encore généré")
        d = json.loads(chemin.read_text(encoding="utf-8"))
        self.assertEqual(d["schema"], "drave.traduction-rsn.t1")
        self.assertEqual(d["ligne_roadmap"], "T1 / R53")
        self.assertEqual(d["pre_enregistrement"]["marqueur"], "T1-RSN-PREREG-V1")
        self.assertEqual(len(d["pre_enregistrement"]["sha256"]), 64)
        self.assertIn(d["totaux"]["verdict"], ("negatif", "positif"))
        self.assertEqual(d["totaux"]["directions_banc_v1"], 30)
        self.assertEqual(d["totaux"]["directions_exploratoires"], 2)
        self.assertEqual(len(d["paires"]), 16)
        for pid, p in d["paires"].items():
            self.assertIn(p["statut"], ("banc_v1", "exploratoire"))
            for direction, m in p["directions"].items():
                self.assertGreater(m["n"], 0)
                self.assertIn("plancher", m)
                self.assertIn("rsn", m)
                self.assertIn("plein", m)
                self.assertIn("controles", m)
                self.assertIn("langue_cible_permutee", m["controles"])
        self.assertIn("en", d["diagnostic_langues_source"])
        self.assertIn("fr", d["diagnostic_langues_source"])
        self.assertIn("de", d["diagnostic_langues_source"])
        self.assertIn("es", d["diagnostic_langues_source"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
