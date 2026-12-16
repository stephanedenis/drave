#!/usr/bin/env python3
"""test_doc_exemples.py — A35 : cohérence du guide `docs/produit/interactions.md`.

Vérifie, sans lancer de serveur persistant, que les exemples et les commandes de
vérification cités dans la notice d'usage correspondent bien au produit :

1. les commandes console `python3 -m tools.interfaces.console ...` sont extraites du
   guide et leurs sous-commandes/groupes existent dans le parseur ;
2. les commandes JSON `commande:"..."` citées existent dans `commandes.COMMANDES` ;
3. les exemples console JSON sûrs du guide sont exécutés en sous-processus (racine du
   dépôt, timeout 10 s) et rendent le code 0 avec `statut:"ok"` ;
4. les commandes de vérification citées (`tools/porte-*.sh`, tests unittest,
   `mesure_perf --porte`, `mesure_concurrence --porte`, `diagnostic --porte`) existent ;
5. des contrôles négatifs vérifient le code d'usage 5 et le refus `COMMANDE_INCONNUE`.

Le test est en bibliothèque standard uniquement, en français, et ne modifie aucun fichier.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
GUIDE = RACINE / "docs" / "produit" / "interactions.md"
MODULE_CONSOLE = "tools.interfaces.console"
MARQUEUR_CONSOLE = f"python3 -m {MODULE_CONSOLE}"
TIMEOUT_S = 10

# Groupes/sous-commandes explicitement attendus par la mission A35.
GROUPES_REQUIS = (
    "exec", "sante", "format", "action", "module", "morpion", "maths",
    "traduire", "executeur", "socle", "promotion", "session",
)

# Sous-commandes décrites dans le guide (§ 2) pour les groupes à sous-parseur.
SOUS_COMMANDES_ATTENDUES = {
    "format": ("lire", "rendre", "miroir", "detecte"),
    "action": ("interpreter",),
    "module": ("route", "substituer"),
    "interaction": ("rejouer",),
    "morpion": ("lire", "coup", "decision"),
    "maths": ("calculer", "deriver", "resoudre"),
    "executeur": ("executer",),
    "socle": ("enregistrer", "lire", "decoder", "diff", "version", "candidats"),
    "promotion": ("detecter", "promouvoir"),
    "session": ("creer", "lister", "evenement", "executer", "annuler", "audit",
                "fermer"),
}

# Exemples non exécutés comme succès JSON : serveur/REPL, ou refus documenté (§ 5).
GROUPES_NON_EXECUTES = {"serve", "shell"}
EXEMPLES_REFUS_DOCUMENTES = {"traduire"}


def _texte_guide() -> str:
    return GUIDE.read_text(encoding="utf-8")


def _lignes_console() -> list[tuple[int, str, list[str]]]:
    """Extrait les lignes du guide qui citent une commande console.

    Rend des triplets (numéro de ligne, texte de la commande, jetons shlex).
    Les commentaires `# ...` en fin de ligne et les backticks Markdown sont retirés.
    """
    lignes: list[tuple[int, str, list[str]]] = []
    for no, ligne in enumerate(_texte_guide().splitlines(), 1):
        idx = ligne.find(MARQUEUR_CONSOLE)
        if idx < 0:
            continue
        brut = ligne[idx:].strip()
        if brut.endswith("`"):
            brut = brut[:-1].strip()
        mots = shlex.split(brut, comments=True)
        lignes.append((no, brut, mots))
    return lignes


def _premier_non_option(jetons: list[str]) -> tuple[int | None, str | None]:
    """Rend (index, jeton) du premier argument qui n'est pas une option."""
    for i, jeton in enumerate(jetons):
        if not jeton.startswith("-"):
            return i, jeton
    return None, None


def _sous_commande(mots: list[str]) -> str | None:
    """Rend la sous-commande/le groupe console d'une ligne extraite."""
    if mots[:3] != ["python3", "-m", MODULE_CONSOLE]:
        return None
    return _premier_non_option(mots[3:])[1]


def _sous_sous_commande(mots: list[str]) -> str | None:
    """Rend la sous-commande de second niveau (ex. `lire` dans `format lire`)."""
    if mots[:3] != ["python3", "-m", MODULE_CONSOLE]:
        return None
    reste = mots[3:]
    idx, nom = _premier_non_option(reste)
    if idx is None or nom is None:
        return None
    return _premier_non_option(reste[idx + 1:])[1]


def _choix_sous_parseurs(parseur: argparse.ArgumentParser) -> dict[str, argparse.ArgumentParser]:
    """Rend les sous-parseurs déclarés par `add_subparsers` (inspection argparse)."""
    for action in parseur._actions:  # noqa: SLF001 — inspection voulue du parseur
        if isinstance(action, argparse._SubParsersAction):  # noqa: SLF001
            return dict(action.choices)
    return {}


class TestDocExemples(unittest.TestCase):
    """Cohérence entre `docs/produit/interactions.md` et le produit."""

    maxDiff = None

    def _lancer_console(self, args: list[str]) -> subprocess.CompletedProcess:
        env = os.environ.copy()
        # Les exemples ne doivent rien persister sur disque (socle/sessions).
        env.pop("DRAVE_SOCLE", None)
        env.pop("DRAVE_SESSIONS", None)
        env["PYTHONUTF8"] = "1"
        return subprocess.run(
            [sys.executable, "-m", MODULE_CONSOLE, *args],
            cwd=RACINE,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIMEOUT_S,
        )

    def test_guide_present_et_lignes_console_extraintes(self) -> None:
        self.assertTrue(GUIDE.is_file(), f"guide absent : {GUIDE}")
        lignes = _lignes_console()
        self.assertGreaterEqual(len(lignes), 6, "trop peu d'exemples console dans le guide")
        for no, brut, mots in lignes:
            with self.subTest(ligne=no, commande=brut):
                self.assertEqual(mots[:3], ["python3", "-m", MODULE_CONSOLE])

    def test_sous_commandes_du_guide_existent_dans_le_parseur(self) -> None:
        from tools.interfaces import console as CON

        parseur = CON.construire_parseur()
        choix = _choix_sous_parseurs(parseur)
        self.assertTrue(choix, "le parseur console n'expose aucun sous-parseur")

        for nom in GROUPES_REQUIS:
            with self.subTest(groupe=nom):
                self.assertIn(nom, choix, f"groupe/sous-commande absent du parseur : {nom}")

        for groupe, attendus in SOUS_COMMANDES_ATTENDUES.items():
            with self.subTest(groupe_sous_parseur=groupe):
                self.assertIn(groupe, choix, f"groupe absent du parseur : {groupe}")
                sous_choix = _choix_sous_parseurs(choix[groupe])
                for sous in attendus:
                    self.assertIn(sous, sous_choix,
                                  f"sous-commande absente : {groupe} {sous}")

        for no, brut, mots in _lignes_console():
            with self.subTest(ligne=no, commande=brut):
                # Vérifie aussi que la ligne complète est acceptée par argparse.
                try:
                    parseur.parse_args(mots[3:])
                except SystemExit as exc:
                    self.fail(
                        f"ligne {no} refusée par le parseur (code {exc.code}) : {brut}"
                    )
                nom = _sous_commande(mots)
                if nom is None:  # exemple sans sous-commande (ex. --version)
                    continue
                self.assertIn(nom, choix, f"ligne {no} : sous-commande inconnue {nom!r}")
                if nom in SOUS_COMMANDES_ATTENDUES:
                    sous = _sous_sous_commande(mots)
                    if sous is not None:
                        sous_choix = _choix_sous_parseurs(choix[nom])
                        self.assertIn(
                            sous, sous_choix,
                            f"ligne {no} : sous-commande inconnue {nom} {sous}",
                        )

    def test_help_console_liste_les_groupes_requis(self) -> None:
        r = self._lancer_console(["--help"])
        self.assertEqual(r.returncode, 0, msg=f"--help console a échoué : {r.stderr}")
        for nom in GROUPES_REQUIS:
            with self.subTest(groupe=nom):
                self.assertIn(nom, r.stdout, f"{nom} absent de l'aide console")

    def test_commandes_json_du_guide_existent_dans_commandes(self) -> None:
        import tools.interfaces.commandes as C

        noms = re.findall(r'"commande"\s*:\s*"([^"]+)"', _texte_guide())
        self.assertGreaterEqual(len(noms), 1,
                                "aucune commande JSON `\"commande\":\"...\"` dans le guide")
        for nom in sorted(set(noms)):
            with self.subTest(commande=nom):
                self.assertIn(nom, C.COMMANDES,
                              f"commande JSON du guide absente de C.COMMANDES : {nom}")

    def test_exemples_console_json_surs_rendent_statut_ok(self) -> None:
        commandes: list[tuple[int, str, list[str]]] = []
        for no, brut, mots in _lignes_console():
            sous = _sous_commande(mots)
            if sous is None:
                continue
            if sous in GROUPES_NON_EXECUTES:
                continue
            if sous in EXEMPLES_REFUS_DOCUMENTES:
                continue
            if "--json" not in mots:
                continue
            commandes.append((no, brut, mots))

        self.assertGreaterEqual(
            len(commandes), 6,
            "moins de 6 exemples console JSON sûrs extraits du guide",
        )

        for no, brut, mots in commandes:
            with self.subTest(ligne=no, commande=brut):
                r = self._lancer_console(mots[3:])
                self.assertEqual(
                    r.returncode, 0,
                    msg=f"ligne {no} : code {r.returncode}\n"
                        f"commande : {brut}\nstdout : {r.stdout}\nstderr : {r.stderr}",
                )
                try:
                    reponse = json.loads(r.stdout)
                except json.JSONDecodeError as exc:
                    self.fail(
                        f"ligne {no} : sortie non JSON ({exc}) pour {brut} : "
                        f"{r.stdout!r} / {r.stderr!r}"
                    )
                self.assertEqual(reponse.get("schema"), "drave.reponse",
                                 f"ligne {no} : schéma inattendu pour {brut}")
                self.assertEqual(reponse.get("statut"), "ok",
                                 f"ligne {no} : statut {reponse.get('statut')!r} "
                                 f"pour {brut} : {reponse.get('refus')}")

    def test_exemple_traduire_natif_refuse_comme_documente(self) -> None:
        exemples = [
            (no, brut, mots) for no, brut, mots in _lignes_console()
            if _sous_commande(mots) == "traduire" and "--mode" in mots
            and "natif" in mots
        ]
        if not exemples:
            self.skipTest("aucun exemple `traduire --mode natif` dans le guide")
        for no, brut, mots in exemples:
            with self.subTest(ligne=no, commande=brut):
                r = self._lancer_console(mots[3:])
                self.assertEqual(
                    r.returncode, 3,
                    msg=f"ligne {no} : refus natif attendu (code 3), obtenu {r.returncode} : "
                        f"{r.stdout} / {r.stderr}",
                )
                reponse = json.loads(r.stdout)
                self.assertEqual(reponse.get("statut"), "refus")
                self.assertEqual((reponse.get("refus") or {}).get("code"),
                                 "TRADUCTION_NON_FIDELE")

    def test_commandes_de_verification_du_guide_existent(self) -> None:
        texte = _texte_guide()
        marqueur = "## 6. Vérifier"
        self.assertIn(marqueur, texte, f"section {marqueur!r} absente du guide")
        section = texte.split(marqueur, 1)[1]

        # 1) scripts tools/porte-*.sh cités dans la boucle `for p in ...`
        trouve = re.search(r"for p in (.+?); do", section, flags=re.S)
        self.assertIsNotNone(trouve, "boucle `for p in ...` des portes absente du guide")
        noms_portes = trouve.group(1).replace("\\", " ").split()
        self.assertGreaterEqual(len(noms_portes), 1)
        for nom in noms_portes:
            chemin = RACINE / "tools" / f"porte-{nom}.sh"
            with self.subTest(porte=nom):
                self.assertTrue(chemin.is_file(), f"script de porte absent : {chemin}")

        # 2) modules lancés avec --porte
        modules_porte = re.findall(
            r"python3 -m (tools\.[A-Za-z0-9_.]+)\s+--porte", section
        )
        for attendu in ("tools.interfaces.mesure_perf",
                        "tools.interfaces.mesure_concurrence",
                        "tools.interactions.diagnostic"):
            self.assertIn(attendu, modules_porte,
                          f"module de vérification absent du guide : {attendu}")
        for module in modules_porte:
            chemin = RACINE.joinpath(*module.split(".")).with_suffix(".py")
            with self.subTest(module=module):
                self.assertTrue(chemin.is_file(), f"module de vérification absent : {chemin}")

        # 3) tests unittest cités (liste complète ou noms courts)
        noms_tests = set(re.findall(
            r"(?:tools\.tests\.interactions\.)?(test_[A-Za-z0-9_]+)", section
        ))
        self.assertGreaterEqual(len(noms_tests), 1,
                                "aucun module de test unittest cité dans la section 6")
        for nom in sorted(noms_tests):
            chemin = RACINE / "tools" / "tests" / "interactions" / f"{nom}.py"
            with self.subTest(test=nom):
                self.assertTrue(chemin.is_file(), f"module de test absent : {chemin}")

    def test_controle_negatif_sous_commande_console_inexistante(self) -> None:
        r = self._lancer_console(["--json", "inexistant"])
        self.assertEqual(r.returncode, 5,
                         f"code d'usage 5 attendu, obtenu {r.returncode}")
        sortie = (r.stderr or "") + (r.stdout or "")
        self.assertTrue(
            "usage" in sortie.lower() or "refus" in sortie.lower(),
            f"aucun message d'usage/refus clair : {sortie!r}",
        )

    def test_controle_negatif_commande_json_inconnue(self) -> None:
        requete = {
            "schema": "drave.commande",
            "version": 1,
            "commande": "commande.inexistante",
            "params": {},
        }
        r = self._lancer_console([
            "--json", "exec", "--requete", json.dumps(requete, ensure_ascii=False)
        ])
        self.assertEqual(r.returncode, 5,
                         f"code d'usage 5 attendu, obtenu {r.returncode}")
        reponse = json.loads(r.stdout)
        self.assertEqual(reponse.get("statut"), "refus")
        self.assertEqual((reponse.get("refus") or {}).get("code"), "COMMANDE_INCONNUE")


if __name__ == "__main__":
    unittest.main()
