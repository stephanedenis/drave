#!/usr/bin/env python3
"""test_api_diagnostic.py — A141 : route GET /api/v1/diagnostic (auth, quota, contenu)."""
from __future__ import annotations

import http.client
import json
import pathlib
import sys
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import serveur as S  # noqa: E402


def _get(port: int, chemin: str, entetes: dict | None = None) -> tuple[int, dict | None]:
    c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    c.request("GET", chemin, headers=entetes or {})
    r = c.getresponse()
    brut = r.read().decode("utf-8")
    c.close()
    try:
        return r.status, json.loads(brut)
    except json.JSONDecodeError:
        return r.status, None


class TestApiDiagnostic(unittest.TestCase):
    def _serveur(self, **kw):
        srv = S.creer_serveur("127.0.0.1", 0, **kw)
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        return srv, port, fil

    def test_diagnostic_sans_jeton_et_avec_jeton(self):
        srv, port, fil = self._serveur(jeton="tok-diag")
        try:
            st, _ = _get(port, "/api/v1/diagnostic")
            self.assertEqual(st, 401)
            st, rep = _get(port, "/api/v1/diagnostic",
                           {"Authorization": "Bearer tok-diag"})
            self.assertEqual(st, 200, rep)
            self.assertEqual(rep["schema"], "drave.reponse")
            self.assertEqual(rep["commande"], "diagnostic")
            self.assertEqual(rep["statut"], "ok")
            self.assertEqual(rep["resultat"]["schema"], "drave.diagnostic")
            self.assertEqual(rep["resultat"]["version"], 1)
            self.assertTrue(rep["resultat"]["ok"])
            self.assertGreaterEqual(rep["resultat"]["n_total"], 12)
            self.assertEqual(rep["resultat"]["n_ok"], rep["resultat"]["n_total"])
            self.assertNotIn("tok-diag", json.dumps(rep))
        finally:
            srv.shutdown(); srv.server_close(); fil.join(timeout=5)

    def test_diagnostic_sans_jeton_serveur_local(self):
        srv, port, fil = self._serveur()
        try:
            st, rep = _get(port, "/api/v1/diagnostic")
            self.assertEqual(st, 200)
            self.assertTrue(rep["resultat"]["ok"])
            self.assertIn("formats_registre", {c["controle"] for c in rep["resultat"]["controles"]})
        finally:
            srv.shutdown(); srv.server_close(); fil.join(timeout=5)

    def test_diagnostic_quota(self):
        srv, port, fil = self._serveur(limite_requetes=1, fenetre_s=60)
        try:
            st1, _ = _get(port, "/api/v1/diagnostic")
            st2, rep2 = _get(port, "/api/v1/diagnostic")
            self.assertEqual(st1, 200)
            self.assertEqual(st2, 429)
            self.assertEqual(rep2["refus"]["code"], "QUOTA_DEPASSE")
        finally:
            srv.shutdown(); srv.server_close(); fil.join(timeout=5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
