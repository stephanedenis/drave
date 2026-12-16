#!/usr/bin/env python3
"""test_cli_sessions_typed.py — A148 : persistance inter-processus des sessions typées.

La console typée (`session creer|lister|evenement|executer|annuler|audit|fermer`) est
exercée dans des sous-processus distincts partageant DRAVE_SESSIONS vers un fichier temporaire.
Chaque lancement de la console est un processus neuf : la persistance est donc réellement
inter-processus, et le contrôle sans DRAVE_SESSIONS vérifie le magasin en mémoire.
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]

EVENEMENT = {"type": "demande", "surface": "jouer case:4", "format": "commande-console"}
ACTION_JOUER_0 = {
    "corps": {
        "domaine": "morpion",
        "nature": "action",
        "verbe": "jouer",
        "cible": "case:0",
        "parametres": {},
    }
}
ETAT_MORPION = {
    "jeu": "morpion",
    "nature": "etat",
    "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
}


def _cli(args: list[str], env_extra: dict | None = None) -> tuple[int, dict | None, str]:
    env = dict(os.environ)
    env.pop("DRAVE_SOCLE", None)
    env.pop("DRAVE_SESSIONS", None)
    env.pop("DRAVE_API_TOKEN", None)
    if env_extra:
        env.update(env_extra)
    cmd = [sys.executable, "-m", "tools.interfaces.console"] + args
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=20,
                       cwd=str(RACINE), env=env)
    try:
        data = json.loads(r.stdout)
    except json.JSONDecodeError:
        data = None
    return r.returncode, data, r.stderr


class TestCliSessionsTypees(unittest.TestCase):
    def test_session_interaction_cycle_complet(self):
        with tempfile.TemporaryDirectory(prefix="drave_cli_typed_int_") as d:
            chemin = pathlib.Path(d) / "sessions.json"
            env = {"DRAVE_SESSIONS": str(chemin)}

            # Processus 1 : création, fichier en 0600.
            code, rep, err = _cli(["--json", "session", "creer"], env)
            self.assertEqual(code, 0, err)
            self.assertIsNotNone(rep)
            self.assertEqual(rep["statut"], "ok")
            sid = rep["resultat"]["session_id"]
            self.assertTrue(sid)
            self.assertTrue(chemin.exists())
            self.assertEqual(chemin.stat().st_mode & 0o777, 0o600)

            # Processus 2 : la session est relue, audit vide, événement accepté.
            code2, rep2, err2 = _cli(["--json", "session", "lister"], env)
            self.assertEqual(code2, 0, err2)
            ids2 = [x["session_id"] for x in rep2["resultat"]["sessions"]]
            self.assertIn(sid, ids2)

            code2b, rep2b, err2b = _cli(
                ["--json", "session", "audit", "--session-id", sid], env)
            self.assertEqual(code2b, 0, err2b)
            self.assertEqual(rep2b["resultat"]["resultat"]["evenements"], [])

            code2c, rep2c, err2c = _cli(
                ["--json", "session", "evenement", "--session-id", sid,
                 "--evenement", json.dumps(EVENEMENT, ensure_ascii=False)], env)
            self.assertEqual(code2c, 0, err2c)
            self.assertEqual(rep2c["statut"], "ok")
            self.assertEqual(rep2c["resultat"]["etat"]["statut"], "settled")

            # Processus 3 : audit à 1 événement, session toujours listée, fermeture.
            code3, rep3, err3 = _cli(
                ["--json", "session", "audit", "--session-id", sid], env)
            self.assertEqual(code3, 0, err3)
            evenements = rep3["resultat"]["resultat"]["evenements"]
            self.assertEqual(len(evenements), 1)
            self.assertEqual(evenements[0], EVENEMENT)

            code3b, rep3b, err3b = _cli(["--json", "session", "lister"], env)
            self.assertEqual(code3b, 0, err3b)
            ids3 = [x["session_id"] for x in rep3b["resultat"]["sessions"]]
            self.assertIn(sid, ids3)

            code3c, rep3c, err3c = _cli(
                ["--json", "session", "fermer", "--session-id", sid], env)
            self.assertEqual(code3c, 0, err3c)
            self.assertEqual(rep3c["statut"], "ok")

            # Processus 4 : la session fermée est inconnue.
            code4, rep4, err4 = _cli(
                ["--json", "session", "audit", "--session-id", sid], env)
            self.assertEqual(code4, 3, err4)
            self.assertEqual(rep4["statut"], "refus")
            self.assertEqual(rep4["refus"]["code"], "SESSION_INCONNUE")

    def test_session_executeur_execution_puis_annulation(self):
        with tempfile.TemporaryDirectory(prefix="drave_cli_typed_exec_") as d:
            chemin = pathlib.Path(d) / "sessions.json"
            env = {"DRAVE_SESSIONS": str(chemin)}

            # Processus 1 : session executeur avec état morpion initial.
            code, rep, err = _cli(
                ["--json", "session", "creer", "--genre", "executeur",
                 "--permission", "partie.jouer",
                 "--etat", json.dumps(ETAT_MORPION, ensure_ascii=False)], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["statut"], "ok")
            sid = rep["resultat"]["session_id"]

            # Processus 2 : exécution de `jouer case:0`, effets vérifiés.
            code2, rep2, err2 = _cli(
                ["--json", "session", "executer", "--session-id", sid,
                 "--action", json.dumps(ACTION_JOUER_0, ensure_ascii=False)], env)
            self.assertEqual(code2, 0, err2)
            self.assertEqual(rep2["statut"], "ok")
            execution = rep2["resultat"]["resultat"]
            self.assertTrue(execution["ok"])
            execution_id = execution["execution_id"]
            self.assertTrue(execution_id)
            self.assertEqual(execution["effets"][0]["code"], "pose_symbole")
            self.assertTrue(execution["effets"][0]["verifie"])
            self.assertEqual(execution["effets"][0]["preuve"]["case"], 0)
            self.assertEqual(execution["effets"][0]["preuve"]["symbole"], "X")
            etat_apres = execution["etat_apres"]["corps"]
            self.assertEqual(etat_apres["cases"][0], "X")
            self.assertEqual(etat_apres["trait"], "O")

            # Re-exécution de la même action : refus nommé, pas une exception.
            code2b, rep2b, err2b = _cli(
                ["--json", "session", "executer", "--session-id", sid,
                 "--action", json.dumps(ACTION_JOUER_0, ensure_ascii=False)], env)
            self.assertEqual(code2b, 3, err2b)
            self.assertEqual(rep2b["statut"], "refus")
            self.assertEqual(rep2b["refus"]["code"], "PRECONDITION_FAUSSE")

            # Annulation de l'exécution.
            code2c, rep2c, err2c = _cli(
                ["--json", "session", "annuler", "--session-id", sid,
                 "--execution-id", execution_id], env)
            self.assertEqual(code2c, 0, err2c)
            self.assertEqual(rep2c["statut"], "ok")
            self.assertTrue(rep2c["resultat"]["resultat"]["ok"])
            self.assertIsNone(
                rep2c["resultat"]["resultat"]["etat_apres"]["corps"]["cases"][0])

            # Audit cohérent : succès, refus nommé, annulation.
            code2d, rep2d, err2d = _cli(
                ["--json", "session", "audit", "--session-id", sid], env)
            self.assertEqual(code2d, 0, err2d)
            journal = rep2d["resultat"]["resultat"]["journal"]
            self.assertEqual(len(journal), 3)
            self.assertTrue(journal[0]["ok"])
            self.assertEqual(journal[0]["execution_id"], execution_id)
            self.assertEqual(journal[0]["capacite"], "morpion.jouer")
            self.assertFalse(journal[1]["ok"])
            self.assertEqual(journal[1]["code"], "PRECONDITION_FAUSSE")
            self.assertTrue(journal[2]["annulation"])
            self.assertEqual(journal[2]["execution_id"], execution_id)

            # Processus 3 : le journal est relu à l'identique depuis le fichier.
            code3, rep3, err3 = _cli(
                ["--json", "session", "audit", "--session-id", sid], env)
            self.assertEqual(code3, 0, err3)
            self.assertEqual(rep3["resultat"]["resultat"]["journal"], journal)

    def test_controles_negatifs_sessions_typees(self):
        with tempfile.TemporaryDirectory(prefix="drave_cli_typed_neg_") as d:
            chemin = pathlib.Path(d) / "sessions.json"
            env = {"DRAVE_SESSIONS": str(chemin)}

            # Fichier inexistant au départ : lister ne bloque pas.
            self.assertFalse(chemin.exists())
            code, rep, err = _cli(["--json", "session", "lister"], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["statut"], "ok")
            self.assertEqual(rep["resultat"]["sessions"], [])

            # Session créée dans un processus avec persistance, puis événement sans
            # DRAVE_SESSIONS dans un processus neuf (magasin en mémoire).
            code, rep, err = _cli(["--json", "session", "creer"], env)
            self.assertEqual(code, 0, err)
            sid = rep["resultat"]["session_id"]
            code2, rep2, err2 = _cli(
                ["--json", "session", "evenement", "--session-id", sid,
                 "--evenement", json.dumps(EVENEMENT, ensure_ascii=False)])
            self.assertEqual(code2, 3, err2)
            self.assertEqual(rep2["statut"], "refus")
            self.assertEqual(rep2["refus"]["code"], "SESSION_INCONNUE")

            # Genre inconnu : refus d'usage (code 5).
            code3, rep3, err3 = _cli(
                ["--json", "session", "creer", "--genre", "inconnu"], env)
            self.assertEqual(code3, 5)
            self.assertIsNone(rep3)
            self.assertIn("genre", err3)

            # Exécution sans permission accordée : refus nommé.
            code4, rep4, err4 = _cli(
                ["--json", "session", "creer", "--genre", "executeur",
                 "--etat", json.dumps(ETAT_MORPION, ensure_ascii=False)], env)
            self.assertEqual(code4, 0, err4)
            sid_sans_perm = rep4["resultat"]["session_id"]
            code5, rep5, err5 = _cli(
                ["--json", "session", "executer", "--session-id", sid_sans_perm,
                 "--action", json.dumps(ACTION_JOUER_0, ensure_ascii=False)], env)
            self.assertEqual(code5, 3, err5)
            self.assertEqual(rep5["statut"], "refus")
            self.assertEqual(rep5["refus"]["code"], "PERMISSION_REFUSEE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
