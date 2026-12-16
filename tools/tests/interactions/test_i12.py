#!/usr/bin/env python3
"""test_i12.py — A1/I12 : jeton, quota, sessions, persistance, TTL."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import sessions as SES  # noqa: E402
from tools.interfaces import mesure_i12 as M  # noqa: E402


class TestI12(unittest.TestCase):
    def test_sessions_direct(self):
        h = {"t": 100.0}
        store = SES.SessionStore(horloge=lambda: h["t"], ttl_s=5.0, max_sessions=2)
        a = store.creer("interaction")
        self.assertTrue(a["ok"], a)
        sid = a["session_id"]
        r = store.evenement(sid, {"type": "demande", "surface": "jouer case:4",
                                  "format": "commande-console"})
        self.assertTrue(r["ok"], r)
        h["t"] += 6.0
        self.assertEqual(store.evenement(sid, {"type": "interruption"})["refus"]["code"],
                         "SESSION_EXPIREE")
        b = store.creer("executeur", permissions=[])
        self.assertTrue(b["ok"])
        store.creer("interaction")
        self.assertEqual(store.creer("interaction")["refus"]["code"], "TROP_DE_SESSIONS")
        self.assertEqual(store.lister()["n"], 2)

    def test_mesure_complete(self):
        m = M.mesurer()
        ok, erreurs = M._porte(m)
        self.assertTrue(ok, erreurs)
        self.assertGreaterEqual(m["jeton_total"], 5)
        self.assertGreaterEqual(m["sessions_total"], 8)
        self.assertGreaterEqual(m["persistance_total"], 4)
        self.assertTrue(m["concurrence"])
        self.assertEqual(m["persistance_sessions_ok"], m["persistance_sessions_total"])
        self.assertGreaterEqual(m["persistance_sessions_total"], 5)
        self.assertTrue(m["persistance_sessions"]["http_reprise"])
        self.assertEqual(m["multi_utilisateurs_ok"], m["multi_utilisateurs_total"])
        self.assertGreaterEqual(m["multi_utilisateurs_total"], 5)
        self.assertTrue(m["multi_utilisateurs"]["escalade_refusee_403"])
        self.assertTrue(m["multi_utilisateurs"]["sessions_concurrentes"])
        self.assertTrue(m["concurrence_socle"])
        if m["tls"].get("disponible"):
            self.assertTrue(m["tls"]["https_ok"])
            self.assertTrue(m["tls"]["http_refuse"])
            self.assertTrue(m["tls"]["config_refusee"])
        else:
            self.assertEqual(m["tls"].get("blocage"), "OPENSSL_ABSENT")


if __name__ == "__main__":
    unittest.main(verbosity=2)
