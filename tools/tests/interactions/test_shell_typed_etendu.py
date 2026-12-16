#!/usr/bin/env python3
"""test_shell_typed_etendu.py — A207 : tests des commandes typées dans le shell.

Le REPL est lancé en sous-processus (`--json shell`) avec un stdin scripté.
On vérifie, dans un même processus shell : `diagnostic` et son JSON, le cycle
socle/promotion (enregistrer, candidats, detecter, refus min-contenus, promotion,
version promue, re-promotion refusée DEJA_PRESENT), `executeur executer` avec une
action morpion réelle, le cycle complet des sessions en mémoire (créer, lister,
exécuter, annuler, audit, fermer), et les contrôles négatifs (JSON cassé suivi
de commandes valides, refus nommé sans arrêt du shell, `quitter` code 0).

Le socle utilise un fichier DRAVE_SOCLE temporaire (hors dépôt) pour que la
promotion soit visible d'une commande à l'autre dans le même shell. Les
sessions restent en mémoire, sans DRAVE_SESSIONS.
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

# Empreinte déterministe de l'exécution de `jouer case:0` sur l'état morpion
# vide avec le trait à X (même valeur pour `executeur.executer` et `session.executer`).
_EXECUTION_ID_JOUER_CASE_0 = (
    "ed92bdd8d224cad10a288bb629aa434e0447a97e57ec0910cebf91afc6d08c6a"
)

_ACTION_JOUER_CASE_0 = {
    "corps": {
        "domaine": "morpion",
        "nature": "action",
        "verbe": "jouer",
        "cible": "case:0",
        "parametres": {},
    }
}
_ETAT_MORPION_VIDE = {
    "jeu": "morpion",
    "nature": "etat",
    "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
}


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


def _lancer_shell(
    script: str, *, extra_env: dict[str, str] | None = None
) -> subprocess.CompletedProcess[str]:
    """Lance `python3 -m tools.interfaces.console --json shell` avec stdin scripté."""
    return subprocess.run(
        [sys.executable, "-m", "tools.interfaces.console", "--json", "shell"],
        input=script,
        text=True,
        capture_output=True,
        timeout=TIMEOUT,
        cwd=str(RACINE),
        env=_environnement(extra_env),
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


def _json_compact(valeur: object) -> str:
    return json.dumps(valeur, ensure_ascii=False, separators=(",", ":"))


class TestShellTypedEtendu(unittest.TestCase):
    def test_diagnostic_ligne_humaine_et_json_code_zero(self) -> None:
        """`diagnostic` non vide, `diagnostic --json` valide, shell continue, code 0."""
        script = "\n".join([
            "diagnostic",
            "diagnostic --json",
            "sante --json",
            "quitter",
        ]) + "\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        lignes = r.stdout.splitlines()
        self.assertTrue(lignes, "sortie vide")
        self.assertEqual(lignes[0], "diagnostic : ok")
        reponses = _decoder_reponses_json("\n".join(lignes[1:]))
        self.assertEqual(len(reponses), 2, r.stdout)
        diag, sante = reponses
        self.assertEqual(diag["commande"], "diagnostic")
        self.assertEqual(diag["statut"], "ok")
        self.assertIs(diag["resultat"]["ok"], True)
        self.assertEqual(diag["resultat"]["n_ok"], diag["resultat"]["n_total"])
        self.assertEqual(sante["commande"], "sante")
        self.assertEqual(sante["statut"], "ok")

    def test_socle_promotion_version_et_re_promotion_dans_le_shell(self) -> None:
        """Enregistrer, détecter, promouvoir, voir la version, puis refus DEJA_PRESENT."""
        fait = _json_compact({"porte": True, "controle_negatif": "temoin"})
        base_promouvoir = (
            "promotion promouvoir --texte 'dragon dragon' --texte 'dragon chat' "
            f"--ecart dragon --fait '{fait}'"
        )
        script = "\n".join([
            "socle enregistrer 'dragon dragon' --json",
            "socle candidats --texte 'dragon dragon' --texte 'dragon chat' --json",
            "promotion detecter --texte 'dragon dragon' --texte 'dragon chat' --json",
            f"{base_promouvoir} --min-contenus 3 --json",
            f"{base_promouvoir} --min-contenus 2 --json",
            "socle version --json",
            f"{base_promouvoir} --min-contenus 2 --json",
            "sante --json",
            "quitter",
        ]) + "\n"
        with tempfile.TemporaryDirectory() as tmp:
            r = _lancer_shell(
                script,
                extra_env={"DRAVE_SOCLE": str(pathlib.Path(tmp) / "socle.jsonl")},
            )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        reponses = _decoder_reponses_json(r.stdout)
        self.assertEqual(len(reponses), 8, r.stdout)
        (
            enregistrer,
            candidats,
            detecter,
            refus_min3,
            promotion,
            version,
            re_promotion,
            sante,
        ) = reponses

        self.assertEqual(enregistrer["commande"], "socle.enregistrer")
        self.assertEqual(enregistrer["statut"], "ok")

        self.assertEqual(candidats["commande"], "socle.candidats")
        self.assertEqual(candidats["statut"], "ok")
        self.assertTrue(candidats["resultat"]["candidats"])

        self.assertEqual(detecter["commande"], "promotion.detecter")
        self.assertEqual(detecter["statut"], "ok")
        self.assertIn("dragon", detecter["resultat"]["eligibles"])
        self.assertEqual(detecter["resultat"]["seuil_contenus"], 2)

        self.assertEqual(refus_min3["commande"], "promotion.promouvoir")
        self.assertEqual(refus_min3["statut"], "refus")
        self.assertEqual(refus_min3["refus"]["code"], "CANDIDAT_UNIQUE")

        self.assertEqual(promotion["commande"], "promotion.promouvoir")
        self.assertEqual(promotion["statut"], "ok", promotion)
        avant = promotion["resultat"]["dictionnaire_avant"]["version"]
        apres = promotion["resultat"]["dictionnaire_apres"]["version"]
        self.assertNotEqual(avant, apres)

        self.assertEqual(version["commande"], "socle.version")
        self.assertEqual(version["statut"], "ok")
        self.assertEqual(version["resultat"]["version_dictionnaire"], apres)

        self.assertEqual(re_promotion["commande"], "promotion.promouvoir")
        self.assertEqual(re_promotion["statut"], "refus")
        self.assertEqual(re_promotion["refus"]["code"], "DEJA_PRESENT")

        self.assertEqual(sante["commande"], "sante")
        self.assertEqual(sante["statut"], "ok")

    def test_executeur_et_session_cycle_complet_dans_le_meme_shell(self) -> None:
        """Exécuteur morpion puis sessions (créer, lister, exécuter, annuler, audit, fermer)."""
        action = _json_compact(_ACTION_JOUER_CASE_0)
        etat = _json_compact(_ETAT_MORPION_VIDE)
        script = "\n".join([
            f"executeur executer --action '{action}' --etat '{etat}' "
            "--permission partie.jouer --json",
            "session creer --genre interaction --json",
            "session lister --json",
            f"session creer --genre executeur --permission partie.jouer --etat '{etat}' --json",
            f"session executer --session-id sess-2 --action '{action}' --json",
            "session annuler --session-id sess-2 "
            f"--execution-id {_EXECUTION_ID_JOUER_CASE_0} --json",
            "session audit --session-id sess-2 --json",
            "session fermer --session-id sess-2 --json",
            "session lister --json",
            "quitter",
        ]) + "\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        reponses = _decoder_reponses_json(r.stdout)
        self.assertEqual(len(reponses), 9, r.stdout)
        (
            execution,
            creer_interaction,
            lister_initial,
            creer_executeur,
            executer_session,
            annuler,
            audit,
            fermer,
            lister_final,
        ) = reponses

        self.assertEqual(execution["commande"], "executeur.executer")
        self.assertEqual(execution["statut"], "ok", execution)
        self.assertIs(execution["resultat"]["ok"], True)
        self.assertEqual(execution["resultat"]["capacite"], "morpion.jouer")
        etat_apres = execution["resultat"]["etat_apres"]["corps"]
        self.assertEqual(etat_apres["cases"][0], "X")
        self.assertEqual(etat_apres["trait"], "O")

        self.assertEqual(creer_interaction["commande"], "session.creer")
        self.assertEqual(creer_interaction["statut"], "ok")
        self.assertEqual(creer_interaction["resultat"]["session_id"], "sess-1")
        self.assertEqual(creer_interaction["resultat"]["genre"], "interaction")

        self.assertEqual(lister_initial["commande"], "session.lister")
        self.assertEqual(lister_initial["statut"], "ok")
        self.assertEqual(lister_initial["resultat"]["n"], 1)
        self.assertEqual(
            [s["session_id"] for s in lister_initial["resultat"]["sessions"]],
            ["sess-1"],
        )

        self.assertEqual(creer_executeur["commande"], "session.creer")
        self.assertEqual(creer_executeur["statut"], "ok")
        self.assertEqual(creer_executeur["resultat"]["session_id"], "sess-2")
        self.assertEqual(creer_executeur["resultat"]["genre"], "executeur")
        self.assertEqual(creer_executeur["resultat"]["permissions"], ["partie.jouer"])

        self.assertEqual(executer_session["commande"], "session.executer")
        self.assertEqual(executer_session["statut"], "ok", executer_session)
        self.assertEqual(executer_session["resultat"]["session_id"], "sess-2")
        etat_session = executer_session["resultat"]["etat"]["corps"]
        self.assertEqual(etat_session["cases"][0], "X")
        self.assertEqual(etat_session["trait"], "O")
        execution_id = executer_session["resultat"]["resultat"]["execution_id"]
        self.assertEqual(execution_id, _EXECUTION_ID_JOUER_CASE_0)

        self.assertEqual(annuler["commande"], "session.annuler")
        self.assertEqual(annuler["statut"], "ok", annuler)
        self.assertIs(annuler["resultat"]["ok"], True)
        self.assertEqual(annuler["resultat"]["session_id"], "sess-2")
        self.assertEqual(annuler["resultat"]["etat"]["corps"]["cases"], [None] * 9)

        self.assertEqual(audit["commande"], "session.audit")
        self.assertEqual(audit["statut"], "ok")
        journal = audit["resultat"]["resultat"]["journal"]
        self.assertEqual(len(journal), 2)
        self.assertEqual(journal[0]["execution_id"], _EXECUTION_ID_JOUER_CASE_0)
        self.assertEqual(journal[0]["capacite"], "morpion.jouer")
        self.assertIs(journal[1]["annulation"], True)

        self.assertEqual(fermer["commande"], "session.fermer")
        self.assertEqual(fermer["statut"], "ok")
        self.assertEqual(fermer["resultat"]["session_id"], "sess-2")

        self.assertEqual(lister_final["commande"], "session.lister")
        self.assertEqual(lister_final["statut"], "ok")
        self.assertEqual(lister_final["resultat"]["n"], 1)
        self.assertEqual(
            [s["session_id"] for s in lister_final["resultat"]["sessions"]],
            ["sess-1"],
        )

    def test_controles_negatifs_json_casse_min_contenus_et_quitter(self) -> None:
        """JSON cassé, refus CANDIDAT_UNIQUE et quitter : le shell continue puis rend 0."""
        fait = _json_compact({"porte": True, "controle_negatif": "temoin"})
        script = "\n".join([
            "promotion promouvoir --texte 'dragon dragon' --texte 'dragon chat' "
            f"--ecart dragon --fait '{fait}' --min-contenus 3 --json",
            "executeur executer --action '{' --json",
            "socle decoder --objet '{bad' --json",
            "exec --requete '{\"commande\":' --json",
            "sante --json",
            "quitter",
        ]) + "\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        reponses = _decoder_reponses_json(r.stdout)
        self.assertEqual(len(reponses), 2, r.stdout)
        refus, sante = reponses
        self.assertEqual(refus["commande"], "promotion.promouvoir")
        self.assertEqual(refus["statut"], "refus")
        self.assertEqual(refus["refus"]["code"], "CANDIDAT_UNIQUE")
        self.assertEqual(sante["commande"], "sante")
        self.assertEqual(sante["statut"], "ok")
        self.assertIn("action JSON illisible", r.stderr)
        self.assertIn("objet JSON illisible", r.stderr)
        self.assertIn("requête JSON illisible", r.stderr)


class TestShellMemoire(unittest.TestCase):
    def test_socle_memoire_partage_dans_le_shell(self):
        """A224 : sans DRAVE_SOCLE, le socle en mémoire est partagé dans le processus."""
        import os, pathlib, subprocess, sys
        racine = pathlib.Path(__file__).resolve().parents[3]
        env = {k: v for k, v in os.environ.items()
               if k not in ("DRAVE_SOCLE", "DRAVE_SESSIONS", "DRAVE_API_TOKEN")}
        script = "\n".join([
            "socle enregistrer 'Le dragon dort.' --json",
            "socle candidats --texte 'Le dragon dort.' --texte 'Le dragon mange.' --json",
            "promotion promouvoir --texte 'Le dragon dort.' --texte 'Le dragon mange.' "
            "--ecart dragon --fait '{\"porte\":true,\"controle_negatif\":\"temoin\"}' --json",
            "socle version --json",
            "promotion promouvoir --texte 'Le dragon dort.' --texte 'Le dragon mange.' "
            "--ecart dragon --fait '{\"porte\":true,\"controle_negatif\":\"temoin\"}' --json",
            "sante --json", "quitter",
        ]) + "\n"
        r = subprocess.run([sys.executable, "-m", "tools.interfaces.console", "--json", "shell"],
                           input=script, capture_output=True, text=True, timeout=10,
                           cwd=str(racine), env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertIn('"version_dictionnaire"', r.stdout)
        self.assertIn('"DEJA_PRESENT"', r.stdout)
        self.assertIn('"statut": "ok"', r.stdout)


if __name__ == "__main__":
    unittest.main()
