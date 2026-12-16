#!/usr/bin/env python3
"""test_shell_console.py — A44 : tests du REPL `shell` de la console (sous-processus).

Le shell est testé par sous-processus avec un stdin scripté, sans DRAVE_SOCLE ni
DRAVE_SESSIONS (magasin de sessions en mémoire, aucun fichier du dépôt touché).
Les tests vérifient : démarrage, lecture ligne par ligne, commandes simples,
continuité après commande inconnue ou refus, persistance en processus des sessions,
sortie propre sur `quitter` et sur EOF (Ctrl-D), et absence de fuite de jeton/secret.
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
TIMEOUT = 10


def _environnement(extra: dict[str, str] | None = None) -> dict[str, str]:
    """Environnement propre, sans configuration persistante ni secret hérité."""
    env = dict(os.environ)
    for cle in (
        "DRAVE_SOCLE",
        "DRAVE_SESSIONS",
        "DRAVE_API_TOKEN",
        "DRAVE_JETONS_FICHIER",
        "DRAVE_TLS_CERT",
        "DRAVE_TLS_KEY",
    ):
        env.pop(cle, None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if extra:
        env.update(extra)
    return env


def _lancer_shell(script: str, *, extra_env: dict[str, str] | None = None,
                  cwd: pathlib.Path | None = None) -> subprocess.CompletedProcess[str]:
    """Lance le shell de la console avec `script` sur stdin (timeout 10 s)."""
    env = _environnement(extra_env)
    if cwd is not None:
        env["PYTHONPATH"] = str(RACINE) + os.pathsep + env.get("PYTHONPATH", "")
    return subprocess.run(
        [sys.executable, "-m", "tools.interfaces.console", "shell"],
        input=script,
        text=True,
        capture_output=True,
        timeout=TIMEOUT,
        cwd=str(cwd or RACINE),
        env=env,
        check=False,
    )


def _decoder_reponses_json(texte: str) -> list[dict]:
    """Décode les réponses JSON successives imprimées par `--json`."""
    decodeur = json.JSONDecoder()
    reponses: list[dict] = []
    position = 0
    while True:
        while position < len(texte) and texte[position].isspace():
            position += 1
        if position >= len(texte):
            break
        reponse, position = decodeur.raw_decode(texte, position)
        reponses.append(reponse)
    return reponses


class TestShellConsole(unittest.TestCase):
    def test_demarre_lit_et_quitter_code_zero(self) -> None:
        """Le shell démarre, lit les lignes et `quitter` rend 0 sans bruit."""
        script = "\n".join(["sante", "version", "capacites", "quitter"]) + "\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stderr, "")
        lignes = [ligne for ligne in r.stdout.splitlines() if ligne.strip()]
        self.assertEqual(lignes, ["sante : ok", "version : ok", "capacites : ok"])

    def test_commandes_simples_non_vides(self) -> None:
        """Au moins quatre commandes simples rendent une sortie non vide."""
        commandes = [
            ("sante", "sante : ok"),
            ("version", "version : ok"),
            ("capacites", "capacites : ok"),
            ("aide", "commandes :"),
            ("format lire '<html><body><h1>T</h1><p>x</p></body></html>' --format html",
             "lire · format=html · ok=True"),
            ("action interpreter 'jouer case:4' --format commande-console", "morpion.jouer"),
            ("module route --format html", "module.route : ok"),
            ("maths calculer '2+2'", "calculer : {'regime': 'exact', 'valeur': '4'}"),
            ("exec --requete '{\"commande\":\"version\",\"params\":{}}'", "version : ok"),
        ]
        script = "\n".join([cmd for cmd, _ in commandes] + ["quitter"]) + "\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stderr, "")
        lignes = [ligne for ligne in r.stdout.splitlines() if ligne.strip()]
        self.assertGreaterEqual(len(lignes), 4)
        for attendu in (marqueur for _, marqueur in commandes):
            self.assertTrue(any(attendu in ligne for ligne in lignes),
                            f"marqueur absent : {attendu!r} dans {lignes!r}")

    def test_continue_apres_inconnue_refus_et_ligne_illisible(self) -> None:
        """Commande inconnue, refus métier et ligne shlex invalide ne tuent pas le shell."""
        script = "\n".join([
            "inconnue",
            "format lire 'TITRE: x' --format inconnu",
            'format lire "citation-non-fermee',
            "serve",
            "shell",
            "sante",
            "quitter",
        ]) + "\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, r.stderr)
        lignes = [ligne for ligne in r.stdout.splitlines() if ligne.strip()]
        self.assertEqual(lignes[-1], "sante : ok")
        self.assertIn("refus FORMAT_INCONNU", r.stderr)
        self.assertIn("invalid choice: 'inconnue'", r.stderr)
        self.assertIn("ligne illisible : No closing quotation", r.stderr)
        self.assertEqual(r.stderr.count("commande indisponible dans le shell"), 2)

    def test_groupes_etendus_et_session_persistante_en_processus(self) -> None:
        """Les groupes étendus sont acceptés ; une session créée est listée dans le même shell."""
        script = "\n".join([
            "socle version",
            "promotion detecter --texte 'chat chat' --texte 'chat chat'",
            "session creer --json",
            "session lister --json",
            "quitter",
        ]) + "\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stderr, "")
        self.assertIn("socle.version : ok", r.stdout)
        self.assertIn("promotion.detecter : ok", r.stdout)
        # Les deux réponses JSON suivent les deux lignes humaines.
        prefixe = "session.creer"
        index = r.stdout.index("{")
        reponses = _decoder_reponses_json(r.stdout[index:])
        self.assertEqual(len(reponses), 2, r.stdout)
        creer, lister = reponses
        self.assertEqual(creer["commande"], prefixe)
        self.assertEqual(creer["statut"], "ok")
        session_id = creer["resultat"]["session_id"]
        self.assertEqual(lister["commande"], "session.lister")
        self.assertEqual(lister["statut"], "ok")
        self.assertEqual(lister["resultat"]["n"], 1)
        ids = [s["session_id"] for s in lister["resultat"]["sessions"]]
        self.assertIn(session_id, ids)

    def test_eof_et_quitter_sans_blocage(self) -> None:
        """EOF (Ctrl-D) et `quitter` terminent le shell avec le code 0."""
        r_eof = _lancer_shell("sante\nversion\n")
        self.assertEqual(r_eof.returncode, 0, r_eof.stderr)
        self.assertEqual(r_eof.stderr, "")
        self.assertEqual(r_eof.stdout.splitlines(), ["sante : ok", "version : ok"])

        r_vide = _lancer_shell("")
        self.assertEqual(r_vide.returncode, 0, r_vide.stderr)
        self.assertEqual(r_vide.stdout, "")
        self.assertEqual(r_vide.stderr, "")

    def test_aucun_jeton_ni_secret_ecrit(self) -> None:
        """Le shell n'affiche aucun jeton/secret et n'écrit aucun fichier dans son cwd."""
        marqueur = "jeton-secret-A44-ne-doit-pas-fuiter"
        script = "\n".join([
            "sante",
            "aide",
            "serve",
            "session creer",
            "quitter",
        ]) + "\n"
        with tempfile.TemporaryDirectory() as tmp:
            r = _lancer_shell(
                script,
                extra_env={
                    "DRAVE_API_TOKEN": marqueur,
                    "DRAVE_JETONS_FICHIER": str(pathlib.Path(tmp) / "jetons.json"),
                },
                cwd=pathlib.Path(tmp),
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertNotIn(marqueur, r.stdout)
            self.assertNotIn(marqueur, r.stderr)
            self.assertNotIn("Bearer", r.stdout)
            self.assertNotIn("Bearer", r.stderr)
            self.assertEqual(list(pathlib.Path(tmp).iterdir()), [])
            self.assertIn("commande indisponible dans le shell", r.stderr)


if __name__ == "__main__":
    unittest.main()
