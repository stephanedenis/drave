#!/usr/bin/env python3
"""test_concurrence.py — I10d / A29 : invariants robustes de la mesure de concurrence HTTP."""
from __future__ import annotations

import contextlib
import io
import json
import math
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import mesure_concurrence as M  # noqa: E402

BORNE_MS = 5000.0


class TestConcurrence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = M.mesurer()

    def _stats(self):
        yield "charge", self.m["charge"]["latence_ms"]
        yield "sessions", self.m["sessions"]["latence_ms"]
        yield "controle_negatif", self.m["controle_negatif"]["latence_ms"]

    def test_preliminaire_sante_et_commande_simple(self):
        pre = self.m["preliminaire"]
        self.assertTrue(pre["get_sante_200"])
        self.assertTrue(pre["post_commande_sante_200"])

    def test_charge_concurrente(self):
        c = self.m["charge"]
        self.assertEqual(c["commande"], M.COMMANDE_CHARGE)
        self.assertEqual(c["threads"], 8)
        self.assertEqual(c["requetes_par_thread"], 20)
        self.assertEqual(c["requetes_attendues"], 160)
        self.assertEqual(c["reponses"], 160)
        self.assertEqual(c["ok"], 160)
        self.assertEqual(c["echecs"], 0)
        self.assertEqual(c["codes_http"], [200])
        self.assertEqual(c["statuts"], ["ok"])
        self.assertEqual(c["enveloppes_valides"], 160)
        self.assertTrue(c["sans_exception"])
        self.assertEqual(c["threads_restants"], 0)
        self.assertGreater(c["duree_totale_s"], 0.0)
        self.assertGreater(c["debit_req_s"], 0.0)
        self.assertTrue(math.isfinite(c["debit_req_s"]))
        self.assertEqual(c["latence_ms"]["n"], 160)

    def test_statistiques_robustes(self):
        for contexte, st in self._stats():
            with self.subTest(contexte=contexte):
                self.assertGreater(st["n"], 0)
                for cle in ("min", "moyenne", "p50", "p95", "max"):
                    v = st[cle]
                    self.assertTrue(math.isfinite(v), (contexte, cle, v))
                    self.assertGreater(v, 0.0, (contexte, cle, v))
                    self.assertLess(v, BORNE_MS, (contexte, cle, v))
                    self.assertEqual(round(v, 3), v)
                self.assertLessEqual(st["min"], st["p50"])
                self.assertLessEqual(st["p50"], st["p95"])
                self.assertLessEqual(st["p95"], st["max"])
                self.assertLessEqual(st["min"], st["moyenne"])
                self.assertLessEqual(st["moyenne"], st["max"])

    def test_sessions_concurrentes_et_persistance(self):
        s = self.m["sessions"]
        self.assertEqual(s["commande"], "session.creer")
        self.assertEqual(s["threads"], 8)
        self.assertEqual(s["creations_par_thread"], 5)
        self.assertEqual(s["sessions_attendues"], 40)
        self.assertEqual(s["reponses"], 40)
        self.assertEqual(s["ok"], 40)
        self.assertEqual(s["echecs"], 0)
        self.assertEqual(s["ids_uniques"], 40)
        self.assertEqual(s["codes_http"], [200])
        self.assertEqual(s["statuts"], ["ok"])
        self.assertEqual(s["enveloppes_valides"], 40)
        self.assertTrue(s["sans_exception"])
        self.assertEqual(s["threads_restants"], 0)
        self.assertGreater(s["duree_totale_s"], 0.0)
        self.assertGreater(s["debit_creations_s"], 0.0)
        self.assertTrue(math.isfinite(s["debit_creations_s"]))
        self.assertEqual(s["latence_ms"]["n"], 40)
        p = s["persistance"]
        self.assertTrue(p["chemin_fourni"])
        self.assertTrue(p["fichier_existe"])
        self.assertTrue(p["fichier_non_vide"])
        self.assertEqual(p["rechargement_direct_n"], 40)
        self.assertTrue(p["ids_recharges_identiques"])
        self.assertTrue(p["reprise_http_200"])
        self.assertEqual(p["reprise_http_n"], 40)
        self.assertTrue(p["reprise_http_ids_inclus"])
        self.assertTrue(p["fichier_0600"])
        self.assertNotIn("erreur", p)

    def test_controle_negatif(self):
        cn = self.m["controle_negatif"]
        self.assertEqual(cn["commande"], M.COMMANDE_NEGATIVE)
        self.assertEqual(cn["threads"], 8)
        self.assertEqual(cn["requetes_par_thread"], 5)
        self.assertEqual(cn["reponses"], 40)
        self.assertEqual(cn["refus"], 40)
        self.assertEqual(cn["refus_attendus"], 40)
        self.assertEqual(cn["codes_http"], [400])
        self.assertEqual(cn["statuts"], ["refus"])
        self.assertEqual(cn["codes_refus"], ["COMMANDE_INCONNUE"])
        self.assertEqual(cn["enveloppes_valides"], 40)
        self.assertTrue(cn["sans_exception"])
        self.assertEqual(cn["threads_restants"], 0)
        self.assertEqual(cn["succes"], 0)
        self.assertEqual(cn["succes_total"], 40)
        self.assertFalse(cn["succes_est_160_sur_160"])
        self.assertNotEqual((cn["succes"], cn["succes_total"]), (160, 160))
        self.assertGreater(cn["duree_totale_s"], 0.0)
        self.assertGreater(cn["debit_req_s"], 0.0)
        self.assertEqual(cn["latence_ms"]["n"], 40)
        self.assertIsInstance(cn["etablit"], str)
        self.assertIn("établit", cn["etablit"])
        self.assertIn("160/160", cn["etablit"])

    def test_serveurs_arretes_proprement(self):
        serveurs = self.m["serveurs"]
        self.assertGreaterEqual(len(serveurs), 2)
        for i, s in enumerate(serveurs):
            with self.subTest(serveur=i):
                self.assertTrue(s["thread_arrete"])
                self.assertTrue(s["socket_ferme"])
                self.assertTrue(s["arret_propre"])
                self.assertEqual(s["hote"], "127.0.0.1")
        self.assertTrue(self.m["serveurs_arretes"])

    def test_limites_et_dispositif(self):
        limites = self.m["limites_nommees"]
        self.assertGreaterEqual(len(limites), 4)
        texte = " ".join(limites).lower()
        self.assertIn("machine partagée", texte)
        self.assertIn("gil", texte)
        self.assertIn("127.0.0.1", texte)
        self.assertIn("charge longue", texte)
        d = self.m["dispositif"]
        self.assertEqual(d["hote"], "127.0.0.1")
        self.assertEqual(d["threads"], 8)
        self.assertEqual(d["requetes_par_thread"]["charge"], 20)
        self.assertEqual(d["requetes_par_thread"]["sessions"], 5)
        self.assertEqual(d["requetes_par_thread"]["controle_negatif"], 5)
        self.assertEqual(d["max_sessions"], 128)
        self.assertTrue(d["cpu_seul"])
        self.assertEqual(d["unite"], "millisecondes (ms)")
        self.assertIn("standard", d["dependances"])

    def test_bilan_agrege_200_sur_200(self):
        b = self.m["bilan"]
        self.assertEqual(b["http_200_ok"], 200)
        self.assertEqual(b["http_200_attendus"], 200)
        self.assertEqual(b["http_200_ok"], b["http_200_attendus"])
        self.assertEqual(b["ids_uniques"], 40)
        self.assertEqual(b["refus"], 40)
        self.assertEqual(b["refus_attendus"], 40)

    def test_porte_verte(self):
        self.assertEqual(M.verifier(self.m), [])

    def test_cli_porte(self):
        ancien = M.mesurer
        M.mesurer = lambda: self.m
        sortie = io.StringIO()
        try:
            with contextlib.redirect_stdout(sortie):
                rc = M.main(["--porte"])
        finally:
            M.mesurer = ancien
        self.assertEqual(rc, 0)
        self.assertIn("porte concurrence verte", sortie.getvalue())
        self.assertIn("HTTP 200 200/200", sortie.getvalue())

    def test_cli_mesure_json(self):
        ancien = M.mesurer
        M.mesurer = lambda: self.m
        sortie = io.StringIO()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                chemin = pathlib.Path(tmp) / "concurrence.json"
                with contextlib.redirect_stdout(sortie):
                    rc = M.main(["--mesure", str(chemin)])
                self.assertEqual(rc, 0)
                self.assertTrue(chemin.exists())
                charge = json.loads(chemin.read_text(encoding="utf-8"))
                self.assertEqual(charge, self.m)
                self.assertEqual(charge["schema"], M.SCHEMA)
                self.assertEqual(M.verifier(charge), [])
                self.assertEqual(charge["charge"]["ok"], 160)
                self.assertEqual(charge["sessions"]["ids_uniques"], 40)
                self.assertEqual(charge["controle_negatif"]["refus"], 40)
        finally:
            M.mesurer = ancien


if __name__ == "__main__":
    unittest.main(verbosity=2)
