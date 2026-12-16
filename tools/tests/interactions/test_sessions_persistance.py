#!/usr/bin/env python3
"""test_sessions_persistance.py — A85 : snapshots de sessions (TTL, ids, permissions, corruption)."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import sessions as S  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402

ETAT = {"jeu": "morpion", "nature": "etat",
        "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
        "annotation": {"langue": "notation", "format": "canonique",
                       "confiance": 1.0, "ambiguites": [], "surface": ""}}


class TestSessionsPersistance(unittest.TestCase):
    def test_ttl_ids_permissions_et_suppression(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "sessions.json"
            t = {"t": 100.0}
            st = S.SessionStore(horloge=lambda: t["t"], ttl_s=10.0, max_sessions=3,
                                chemin=chemin)
            a = st.creer("interaction", permissions=["p.x"], ttl_s=5.0)
            b = st.creer("executeur", permissions=["partie.jouer"], etat_initial=ETAT)
            self.assertTrue(a["ok"] and b["ok"])
            self.assertEqual(a["session_id"], "sess-1")
            self.assertEqual(b["session_id"], "sess-2")
            self.assertEqual(oct(chemin.stat().st_mode & 0o777), "0o600")
            # reload : ids continuent, permissions conservées, TTL de a plus court
            t["t"] = 104.0
            st2 = S.SessionStore(horloge=lambda: t["t"], ttl_s=10.0, max_sessions=3,
                                 chemin=chemin)
            c = st2.creer("interaction")
            self.assertEqual(c["session_id"], "sess-3")
            self.assertEqual(st2.audit(a["session_id"])["resultat"]["evenements"], [])
            ex = st2.executer(b["session_id"], A.interpreter("jouer case:0", "commande-console"))
            self.assertTrue(ex["ok"], ex.get("refus"))
            ex_id = ex["resultat"]["execution_id"]
            # a expire (ttl 5s, dernier=100, t=104 -> pas encore ; t=106 -> expiré)
            t["t"] = 106.0
            r = st2.evenement(a["session_id"], {"type": "interruption"})
            self.assertEqual(r["refus"]["code"], "SESSION_EXPIREE")
            # l'expiration est persistée : un nouveau magasin ne voit plus sess-1
            st3 = S.SessionStore(horloge=lambda: t["t"], ttl_s=10.0, max_sessions=3,
                                 chemin=chemin)
            ids = [x["session_id"] for x in st3.lister()["sessions"]]
            self.assertNotIn("sess-1", ids)
            self.assertIn(b["session_id"], ids)
            self.assertIn("sess-3", ids)
            # annulation après reload de l'exécuteur
            an = st3.annuler(b["session_id"], ex_id)
            self.assertTrue(an["ok"], an.get("refus"))
            # fermeture persistée
            st3.fermer(b["session_id"])
            st4 = S.SessionStore(horloge=lambda: t["t"], chemin=chemin)
            self.assertNotIn(b["session_id"], [x["session_id"] for x in st4.lister()["sessions"]])

    def test_snapshot_corrompu_refuse(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "sessions.json"
            for contenu in ("{pas du json", "[]", json.dumps({"schema": "autre", "version": 1, "sessions": []}),
                            json.dumps({"schema": "drave.sessions", "version": 1, "sessions": [{"id": "x"}]})):
                chemin.write_text(contenu, encoding="utf-8")
                with self.assertRaises(Refus) as ctx:
                    S.SessionStore(chemin=chemin)
                self.assertEqual(ctx.exception.code, "SESSIONS_ILLISIBLE")

    def test_sans_fichier_et_ttl_borne(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "absent.json"
            st = S.SessionStore(chemin=chemin)
            self.assertEqual(st.lister()["n"], 0)
            self.assertFalse(chemin.exists())
            st.creer("interaction")
            self.assertTrue(chemin.exists())
            self.assertEqual(st.lister()["n"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
