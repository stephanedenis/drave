#!/usr/bin/env python3
"""test_ui_exemples.py — A32 : exemples UI, jeton non conservé, aucun externe, en-têtes sains."""
from __future__ import annotations

import http.client
import json
import pathlib
import re
import sys
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import serveur as S  # noqa: E402


class TestUiExemples(unittest.TestCase):
    def setUp(self):
        self.vues = RACINE / "tools/interfaces/vues"
        self.html = (self.vues / "index.html").read_text(encoding="utf-8")
        self.js = (self.vues / "app.js").read_text(encoding="utf-8")
        self.css = (self.vues / "style.css").read_text(encoding="utf-8")

    def test_boutons_et_exemples(self):
        ids_html = set(re.findall(r'id="([^"]+)"', self.html))
        for bid in ("exemple-format", "exemple-action", "exemple-morpion", "exemple-maths",
                    "exemple-traduction", "exemple-markdown", "exemple-socle",
                    "exemple-promotion", "exemple-session"):
            self.assertIn(bid, ids_html, bid)
            self.assertIn(f'getElementById("{bid}")', self.js, bid)
        for cmd in ("format.lire", "action.interpreter", "morpion.lire", "maths.calculer",
                    "traduire", "socle.candidats", "promotion.detecter", "session.creer"):
            self.assertIn(cmd, self.js, cmd)
        self.assertIn("markdown", self.js)
        self.assertIn('id="jeton"', self.html)
        self.assertIn('type="password"', self.html)
        self.assertIn('id="statut"', self.html)
        self.assertIn("textContent", self.js)

    def test_aucune_ressource_externe_ni_danger(self):
        for nom, contenu in (("index.html", self.html), ("app.js", self.js), ("style.css", self.css)):
            self.assertNotRegex(contenu, r"https?://", nom)
            self.assertNotIn("//cdn", contenu, nom)
        for motif in ("innerHTML", "outerHTML", "eval(", "document.write", "new Function"):
            self.assertNotIn(motif, self.js, motif)
        self.assertNotIn("localStorage", self.js)
        self.assertNotIn("sessionStorage", self.js)
        self.assertNotIn("document.cookie", self.js)
        self.assertIn("Authorization", self.js)

    def test_service_http_ui(self):
        srv = S.creer_serveur("127.0.0.1", 0)
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        try:
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", "/")
            r = conn.getresponse()
            corps = r.read().decode("utf-8")
            self.assertEqual(r.status, 200)
            self.assertIn("text/html", r.getheader("Content-Type", ""))
            self.assertIn("nosniff", r.getheader("X-Content-Type-Options", ""))
            self.assertIn("no-store", r.getheader("Cache-Control", ""))
            self.assertIn("default-src 'self'", r.getheader("Content-Security-Policy", ""))
            for bid in ("exemple-markdown", "exemple-socle", "exemple-session", "jeton", "statut"):
                self.assertIn(bid, corps)
            conn.request("GET", "/app.js")
            r2 = conn.getresponse()
            js = r2.read().decode("utf-8")
            self.assertEqual(r2.status, 200)
            self.assertIn("exemple-promotion", js)
            conn.close()
        finally:
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
