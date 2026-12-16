#!/usr/bin/env python3
"""test_perf.py — I10c : invariants robustes du banc de performance des interfaces."""
from __future__ import annotations

import json
import math
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import mesure_perf as M  # noqa: E402

BORNE_MS = 5000.0


class TestPerf(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = M.mesurer()

    def _stats(self):
        for c in self.m["commandes"]:
            yield f"commande.{c['nom']}", c["latence_ms"]
        for nom in ("get_sante", "post_commande"):
            yield f"http.{nom}", self.m["http"][nom]["latence_ms"]
        yield "controle_negatif", self.m["controle_negatif"]["latence_ms"]

    def test_nombre_echantillons_et_cas(self):
        noms = [c["nom"] for c in self.m["commandes"]]
        for nom in M.NOMS_COMMANDES:
            self.assertIn(nom, noms)
        self.assertEqual(len(noms), len(M.NOMS_COMMANDES))
        for c in self.m["commandes"]:
            self.assertEqual(c["statut"], "ok")
            self.assertEqual(c["echecs"], 0)
            self.assertEqual(c["latence_ms"]["n"], M.ITERATIONS)
            self.assertEqual(c["echauffement"], M.ECHAUFFEMENT)
        self.assertEqual(self.m["http"]["get_sante"]["latence_ms"]["n"], M.HTTP_GET_SANTE)
        self.assertEqual(self.m["http"]["post_commande"]["latence_ms"]["n"], M.HTTP_POST_COMMANDE)
        self.assertEqual(self.m["controle_negatif"]["latence_ms"]["n"], M.ITERATIONS)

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
                self.assertGreater(st["p50"], 0.0)
                self.assertLess(st["p50"], BORNE_MS)
                self.assertLess(st["p95"], BORNE_MS)

    def test_http_ok_et_debit(self):
        for nom, attendu in (("get_sante", M.HTTP_GET_SANTE),
                             ("post_commande", M.HTTP_POST_COMMANDE)):
            h = self.m["http"][nom]
            with self.subTest(nom=nom):
                self.assertEqual(h["ok"], attendu)
                self.assertEqual(h["echecs"], 0)
                self.assertEqual(h["codes"], [200])
                self.assertTrue(math.isfinite(h["debit_req_s"]))
                self.assertGreater(h["debit_req_s"], 0.0)
                self.assertGreater(h["duree_totale_s"], 0.0)
        self.assertGreater(self.m["http"]["debit_total_req_s"], 0.0)

    def test_controle_negatif(self):
        cn = self.m["controle_negatif"]
        self.assertTrue(cn["tous_refus"])
        self.assertTrue(cn["refus_stable"])
        self.assertTrue(cn["sans_exception"])
        self.assertEqual(cn["code_http"], 400)
        self.assertEqual(cn["refus_code"], "COMMANDE_INCONNUE")
        self.assertEqual(cn["statuts"], ["refus"])
        self.assertEqual(cn["codes_http"], [400])
        self.assertEqual(cn["codes_refus"], ["COMMANDE_INCONNUE"])
        self.assertIsInstance(cn["etablit"], str)
        self.assertIn("établit", cn["etablit"])
        self.assertGreater(cn["latence_ms"]["p50"], 0.0)
        self.assertLess(cn["latence_ms"]["p50"], BORNE_MS)

    def test_serveur_arrete_proprement(self):
        s = self.m["serveur"]
        self.assertTrue(s["thread_arrete"])
        self.assertTrue(s["socket_ferme"])
        self.assertTrue(s["arret_propre"])
        self.assertEqual(s["hote"], "127.0.0.1")

    def test_limites_et_dispositif(self):
        self.assertGreaterEqual(len(self.m["limites_nommees"]), 4)
        self.assertTrue(any("charge longue" in x for x in self.m["limites_nommees"]))
        self.assertTrue(any("réseau" in x for x in self.m["limites_nommees"]))
        self.assertTrue(any("machine partagée" in x for x in self.m["limites_nommees"]))
        self.assertTrue(any("GPU" in x for x in self.m["limites_nommees"]))
        d = self.m["dispositif"]
        self.assertTrue(d["cpu_seul"])
        self.assertEqual(d["unite"], "millisecondes (ms)")
        self.assertIn("standard", d["dependances"])

    def test_porte_verte(self):
        self.assertEqual(M.verifier(self.m), [])

    def test_cli_mesure_et_porte(self):
        self.assertEqual(M.main(["--porte"]), 0)
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "perf.json"
            self.assertEqual(M.main(["--mesure", str(chemin)]), 0)
            self.assertTrue(chemin.exists())
            charge = json.loads(chemin.read_text(encoding="utf-8"))
            self.assertEqual(charge["schema"], M.SCHEMA)
            self.assertEqual(M.verifier(charge), [])
            self.assertIn("controle_negatif", charge)
            self.assertTrue(charge["controle_negatif"]["tous_refus"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
