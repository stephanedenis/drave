#!/usr/bin/env python3
"""test_cli_persistance.py — A36 : persistance CLI inter-processus via DRAVE_SOCLE/DRAVE_SESSIONS."""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]


def _cli(args: list[str], env_extra: dict | None = None) -> tuple[int, dict | None, str]:
    env = dict(os.environ)
    env.pop("DRAVE_SOCLE", None)
    env.pop("DRAVE_SESSIONS", None)
    if env_extra:
        env.update(env_extra)
    cmd = [sys.executable, "-m", "tools.interfaces.console"] + args
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=20, cwd=str(RACINE), env=env)
    try:
        data = json.loads(r.stdout)
    except json.JSONDecodeError:
        data = None
    return r.returncode, data, r.stderr


class TestCliPersistance(unittest.TestCase):
    def test_socle_cli_deux_processus(self):
        with tempfile.TemporaryDirectory(prefix="drave_cli_socle_") as d:
            chemin = str(pathlib.Path(d) / "socle.jsonl")
            env = {"DRAVE_SOCLE": chemin}
            code, rep, err = _cli(
                ["--json", "exec", "--requete",
                 json.dumps({"commande": "socle.enregistrer",
                             "params": {"texte": "Le dragon dort.", "langue": "fr"}})],
                env)
            self.assertEqual(code, 0, err)
            oid = rep["resultat"]["objet"]["id"]
            code2, rep2, err2 = _cli(
                ["--json", "exec", "--requete",
                 json.dumps({"commande": "socle.lire", "params": {"id": oid}})], env)
            self.assertEqual(code2, 0, err2)
            self.assertEqual(rep2["statut"], "ok")
            self.assertEqual(rep2["resultat"]["objet"]["id"], oid)
            self.assertIn("dragon", json.dumps(rep2["resultat"]["objet"], ensure_ascii=False))

    def test_sessions_cli_deux_processus(self):
        with tempfile.TemporaryDirectory(prefix="drave_cli_sess_") as d:
            chemin = str(pathlib.Path(d) / "sessions.json")
            env = {"DRAVE_SESSIONS": chemin}
            code, rep, err = _cli(["--json", "session", "creer"], env)
            self.assertEqual(code, 0, err)
            sid = rep["resultat"]["session_id"]
            code2, rep2, err2 = _cli(["--json", "session", "lister"], env)
            self.assertEqual(code2, 0, err2)
            ids = [x["session_id"] for x in rep2["resultat"]["sessions"]]
            self.assertIn(sid, ids)
            self.assertEqual((pathlib.Path(chemin).stat().st_mode & 0o777), 0o600)
            # contrôle négatif : sans la variable, le processus neuf ne voit pas la session
            code3, rep3, _ = _cli(
                ["--json", "session", "audit", "--session-id", sid])
            self.assertEqual(code3, 3)
            self.assertEqual(rep3["refus"]["code"], "SESSION_INCONNUE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
