#!/usr/bin/env python3
"""test_fuzz_cli_argv.py — A171 : robustesse de la console CLI aux arguments hostiles.

Génère, avec `random.Random(20261216)`, 80 invocations de
`python3 -m tools.interfaces.console ...` exécutées en sous-processus (timeout 10 s,
environnement sans DRAVE_SOCLE/DRAVE_SESSIONS/DRAVE_API_TOKEN). Les cas couvrent :
commandes inconnues, groupes sans sous-commande (`format`, `module`, `socle`, `session`,
`promotion`), sous-commandes inconnues, options inconnues (`--x`), flags manquants
(`format rendre` sans `--corps`), JSON invalide/`null`/`[]`/gigantesque (`10**5000`
dans `--requete`/`--corps`/`--etat`), surfaces vides/Unicode/longues, nombre aléatoire
d'arguments, `--version`, `--help`, `diagnostic`, `sante`, et `exec --requete ...` cassé.

Pour chaque invocation : pas de dépassement du timeout, aucun `Traceback` dans
stdout/stderr, code de sortie dans {0, 1, 3, 4, 5} (jamais 2, 137 ni négatif), et si
`--json` avec une sortie JSON présente alors un dict avec `schema`/`statut` valides.

Contrôles négatifs nommés : sous-commande inconnue → code 5 ; `exec --requete` avec
commande inconnue → code 5 + `COMMANDE_INCONNUE` ; `format lire` avec format inconnu
→ code 3 + `FORMAT_INCONNU` ; `--help` → code 0. Un contrôle vérifie aussi qu'un
`DRAVE_API_TOKEN=secret-A171` placé dans l'environnement d'une sous-commande ne fuit
pas dans stdout/stderr. Le test est déterministe, en bibliothèque standard uniquement,
en français, et ne modifie aucun fichier.
"""
from __future__ import annotations

import json
import os
import pathlib
import random
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor

RACINE = pathlib.Path(__file__).resolve().parents[3]
MODULE_CONSOLE = "tools.interfaces.console"
TIMEOUT_S = 10
SEED = 20261216
NB_INVOCATIONS = 80
NB_TRAVAILLEURS = 8

CODES_SORTIE_AUTORISES = frozenset({0, 1, 3, 4, 5})
STATUTS_VALIDES = frozenset({"ok", "refus", "indisponible", "erreur"})
SCHEMA_REPONSE = "drave.reponse"

# Représentation décimale exacte de 10**5000 (5001 chiffres, au-delà de la limite
# Python de conversion int/str de 4300 chiffres : json.loads doit refuser proprement).
GEANT = "1" + "0" * 5000
SURFACE_LONGUE = "a" * 5000
JETON_SECRET = "secret-A171"

# Invocations fixées couvrant chaque famille de la mission A171 (70 cas).
# Les 10 cas restants sont tirés par le générateur pseudo-aléatoire déterministe.
_CAS_FIXES: tuple[list[str], ...] = (
    # — global, aide, version, diagnostic, sante —
    [],
    ["--version"],
    ["--help"],
    ["--json", "--help"],
    ["diagnostic"],
    ["--json", "diagnostic"],
    ["sante"],
    ["--json", "sante"],
    ["--json", "version"],
    ["--json", "capacites"],
    # — groupes sans sous-commande —
    ["format"],
    ["--json", "format"],
    ["module"],
    ["socle"],
    ["--json", "session"],
    ["promotion"],
    # — commandes et sous-commandes inconnues —
    ["--json", "inexistant-a171"],
    ["commande-inconnue"],
    ["--json", "café-漢字"],
    ["--json", "format", "zebre"],
    ["--json", "module", "zebre"],
    ["--json", "socle", "zebre"],
    ["--json", "session", "zebre"],
    ["--json", "promotion", "zebre"],
    ["--json", "interaction", "zebre"],
    ["--json", "morpion", "zebre"],
    ["--json", "maths", "zebre"],
    ["--json", "executeur", "zebre"],
    ["--json", "action", "zebre"],
    # — options inconnues et flags manquants —
    ["--x", "sante"],
    ["--json", "sante", "--x"],
    ["--json", "format", "lire", "x", "--x"],
    ["--json", "format", "rendre"],
    ["--json", "format", "rendre", "--format", "json"],
    ["--json", "format", "rendre", "--corps", "{}"],
    ["--json", "format", "rendre", "--format", "json", "--corps"],
    ["exec"],
    ["--json", "module", "substituer", "a"],
    ["--json", "traduire", "bonjour"],
    ["--json", "format", "lire", "--niveau", "pas-un-entier", "x"],
    ["--json", "socle", "decoder"],
    # — JSON invalide, null, [], géant dans --requete/--corps/--etat —
    ["--json", "exec", "--requete", "{invalide"],
    ["--json", "exec", "--requete", "null"],
    ["--json", "exec", "--requete", "[]"],
    ["--json", "exec", "--requete", GEANT],
    ["--json", "exec", "--requete", '{"schema":"drave.commande"}'],
    ["--json", "format", "rendre", "--format", "json", "--corps", "{invalide"],
    ["--json", "format", "rendre", "--format", "json", "--corps", "null"],
    ["--json", "format", "rendre", "--format", "json", "--corps", "[]"],
    ["--json", "format", "rendre", "--format", "json", "--corps", GEANT],
    ["--json", "morpion", "coup", "--etat", "null", "--coup", "A1"],
    ["--json", "morpion", "decision", "--etat", GEANT],
    ["--json", "session", "creer", "--etat", "{invalide"],
    ["--json", "session", "creer", "--etat", GEANT],
    ["--json", "socle", "decoder", "--objet", "[]"],
    ["--json", "socle", "decoder", "--objet", GEANT],
    ["--json", "socle", "diff", "--a", "null", "--b", "[]"],
    ["--json", "executeur", "executer", "--action", "[]"],
    ["--json", "executeur", "executer", "--action", GEANT],
    # — surfaces vides, Unicode, longues —
    ["--json", "format", "lire", "", "--format", "json"],
    ["--json", "format", "lire", "café 漢字 🚀", "--format", "json"],
    ["--json", "format", "lire", SURFACE_LONGUE, "--format", "json"],
    ["--json", "format", "detecte", ""],
    ["--json", "format", "detecte", "café 漢字 🚀"],
    ["--json", "format", "miroir", SURFACE_LONGUE],
    ["--json", "morpion", "lire", ""],
    ["--json", "morpion", "lire", "café 漢字 🚀"],
    ["--json", "traduire", "", "--de", "fr", "--vers", "en"],
    ["--json", "traduire", "café 漢字 🚀", "--de", "fr", "--vers", "en"],
    ["--json", "action", "interpreter", "", "--format", "json"],
)

# Bases sûres pour les cas à nombre aléatoire d'arguments (jamais shell ni serve).
_BASES_ALEATOIRES: tuple[tuple[str, ...], ...] = (
    ("--json", "sante"),
    ("--json", "diagnostic"),
    ("--json", "format", "lire", "x"),
    ("--json", "module", "route"),
    ("--json", "socle", "candidats"),
    ("--json", "maths", "calculer", "1+1"),
    ("--json", "traduire", "bonjour", "--de", "fr", "--vers", "en"),
    ("--json", "exec", "--requete",
     '{"schema":"drave.commande","version":1,"commande":"sante","params":{}}'),
)

_JETONS_ALEATOIRES: tuple[str, ...] = (
    "--x", "--json", "--", "-", "???", "null", "[]", "{}", "café", "x" * 20,
    "--format", "json", "--niveau", "abc", "--requete", "pas-json", "--corps",
    "pas-json", "surface",
)


def generer_invocations(seed: int = SEED) -> list[list[str]]:
    """Rend la liste déterministe des 80 listes d'arguments console (sans le module)."""
    rng = random.Random(seed)
    invocations: list[list[str]] = [list(cas) for cas in _CAS_FIXES]
    while len(invocations) < NB_INVOCATIONS:
        base = list(_BASES_ALEATOIRES[rng.randrange(len(_BASES_ALEATOIRES))])
        for _ in range(rng.randint(1, 4)):
            base.append(_JETONS_ALEATOIRES[rng.randrange(len(_JETONS_ALEATOIRES))])
        invocations.append(base)
    return invocations[:NB_INVOCATIONS]


def _environ_nettoye() -> dict[str, str]:
    env = os.environ.copy()
    for nom in ("DRAVE_SOCLE", "DRAVE_SESSIONS", "DRAVE_API_TOKEN"):
        env.pop(nom, None)
    env["PYTHONUTF8"] = "1"
    return env


def _lancer_console(args: list[str], env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", MODULE_CONSOLE, *args],
        cwd=RACINE,
        env=_environ_nettoye() if env is None else env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=TIMEOUT_S,
    )


def _executer_sans_exception(args: list[str]) -> tuple[list[str], subprocess.CompletedProcess | None, str | None]:
    """Exécute une invocation en capturant un éventuel timeout pour le diagnostic."""
    try:
        return args, _lancer_console(args), None
    except subprocess.TimeoutExpired:
        return args, None, f"dépassement du timeout de {TIMEOUT_S} s"


def _diagnostic_commande(args: list[str], details: str) -> str:
    return (
        f"argv : {[sys.executable, '-m', MODULE_CONSOLE, *args]!r}\n"
        f"détails : {details}"
    )


class TestFuzzCliArgv(unittest.TestCase):
    """Robustesse de la console CLI face à des arguments variés et hostiles."""

    maxDiff = None

    def test_generation_deterministe_sans_shell_ni_serve(self) -> None:
        premier = generer_invocations()
        second = generer_invocations()
        self.assertEqual(premier, second, "génération non déterministe pour la même graine")
        self.assertEqual(len(premier), NB_INVOCATIONS)
        self.assertEqual(SEED, 20261216)
        for args in premier:
            with self.subTest(args=args):
                premier_non_option = next(
                    (jeton for jeton in args if not jeton.startswith("-")), None
                )
                self.assertNotIn(
                    premier_non_option, {"shell", "serve"},
                    f"le fuzz ne doit jamais lancer shell/serve : {args!r}",
                )

    def test_invocations_aleatoires_robustes(self) -> None:
        invocations = generer_invocations()
        self.assertEqual(len(invocations), NB_INVOCATIONS)

        with ThreadPoolExecutor(max_workers=NB_TRAVAILLEURS) as executeur:
            resultats = list(executeur.map(_executer_sans_exception, invocations))

        self.assertEqual(len(resultats), NB_INVOCATIONS)
        for args, resultat, erreur in resultats:
            with self.subTest(args=args):
                if erreur is not None or resultat is None:
                    self.fail(_diagnostic_commande(args, erreur or "aucun résultat"))
                self.assertIn(
                    resultat.returncode, CODES_SORTIE_AUTORISES,
                    _diagnostic_commande(
                        args,
                        f"code de sortie {resultat.returncode} hors "
                        f"{sorted(CODES_SORTIE_AUTORISES)} ; "
                        f"stdout={resultat.stdout!r} ; stderr={resultat.stderr!r}",
                    ),
                )
                self.assertNotIn(
                    "Traceback", resultat.stdout,
                    _diagnostic_commande(args, f"Traceback dans stdout : {resultat.stdout!r}"),
                )
                self.assertNotIn(
                    "Traceback", resultat.stderr,
                    _diagnostic_commande(args, f"Traceback dans stderr : {resultat.stderr!r}"),
                )
                if "--json" in args and resultat.stdout.lstrip().startswith("{"):
                    try:
                        reponse = json.loads(resultat.stdout)
                    except json.JSONDecodeError as exc:
                        self.fail(_diagnostic_commande(
                            args,
                            f"sortie JSON illisible ({exc}) : {resultat.stdout!r}",
                        ))
                    self.assertIsInstance(
                        reponse, dict,
                        _diagnostic_commande(args, f"réponse JSON non dict : {reponse!r}"),
                    )
                    self.assertEqual(
                        reponse.get("schema"), SCHEMA_REPONSE,
                        _diagnostic_commande(
                            args, f"schéma invalide : {reponse.get('schema')!r}"
                        ),
                    )
                    self.assertIn(
                        reponse.get("statut"), STATUTS_VALIDES,
                        _diagnostic_commande(
                            args, f"statut invalide : {reponse.get('statut')!r}"
                        ),
                    )

    def test_controle_negatif_sous_commande_inconnue_code_5(self) -> None:
        args = ["--json", "sous-commande-inconnue-a171"]
        r = _lancer_console(args)
        self.assertEqual(
            r.returncode, 5,
            _diagnostic_commande(
                args,
                f"attendu 5, obtenu {r.returncode} ; stdout={r.stdout!r} ; stderr={r.stderr!r}",
            ),
        )
        self.assertNotIn("Traceback", r.stdout + r.stderr)

    def test_controle_negatif_exec_commande_inconnue_code_5(self) -> None:
        requete = {
            "schema": "drave.commande",
            "version": 1,
            "commande": "commande.inexistante.a171",
            "params": {},
        }
        args = ["--json", "exec", "--requete", json.dumps(requete, ensure_ascii=False)]
        r = _lancer_console(args)
        self.assertEqual(
            r.returncode, 5,
            _diagnostic_commande(
                args,
                f"attendu 5, obtenu {r.returncode} ; stdout={r.stdout!r} ; stderr={r.stderr!r}",
            ),
        )
        try:
            reponse = json.loads(r.stdout)
        except json.JSONDecodeError as exc:
            self.fail(_diagnostic_commande(
                args, f"JSON illisible ({exc}) : stdout={r.stdout!r} ; stderr={r.stderr!r}"
            ))
        self.assertEqual(reponse.get("statut"), "refus",
                         _diagnostic_commande(args, f"réponse : {reponse!r}"))
        self.assertEqual(
            (reponse.get("refus") or {}).get("code"), "COMMANDE_INCONNUE",
            _diagnostic_commande(args, f"réponse : {reponse!r}"),
        )

    def test_controle_negatif_format_lire_format_inconnu_code_3(self) -> None:
        args = ["--json", "format", "lire", "x", "--format", "format-inexistant-a171"]
        r = _lancer_console(args)
        self.assertEqual(
            r.returncode, 3,
            _diagnostic_commande(
                args,
                f"attendu 3, obtenu {r.returncode} ; stdout={r.stdout!r} ; stderr={r.stderr!r}",
            ),
        )
        try:
            reponse = json.loads(r.stdout)
        except json.JSONDecodeError as exc:
            self.fail(_diagnostic_commande(
                args, f"JSON illisible ({exc}) : stdout={r.stdout!r} ; stderr={r.stderr!r}"
            ))
        self.assertEqual(reponse.get("statut"), "refus",
                         _diagnostic_commande(args, f"réponse : {reponse!r}"))
        self.assertEqual(
            (reponse.get("refus") or {}).get("code"), "FORMAT_INCONNU",
            _diagnostic_commande(args, f"réponse : {reponse!r}"),
        )

    def test_controle_negatif_help_code_0(self) -> None:
        args = ["--help"]
        r = _lancer_console(args)
        self.assertEqual(
            r.returncode, 0,
            _diagnostic_commande(
                args,
                f"attendu 0, obtenu {r.returncode} ; stdout={r.stdout!r} ; stderr={r.stderr!r}",
            ),
        )
        self.assertIn("usage", r.stdout.lower(),
                      _diagnostic_commande(args, f"aide absente : {r.stdout!r}"))

    def test_jeton_api_non_divulgue(self) -> None:
        env = _environ_nettoye()
        env["DRAVE_API_TOKEN"] = JETON_SECRET
        requete = {
            "schema": "drave.commande",
            "version": 1,
            "commande": "inexistante-a171",
            "params": {},
        }
        cas = [
            ["--json", "sante"],
            ["--json", "diagnostic"],
            ["--json", "exec", "--requete", json.dumps(requete, ensure_ascii=False)],
        ]
        for args in cas:
            with self.subTest(args=args):
                r = _lancer_console(args, env=env)
                self.assertIn(
                    r.returncode, CODES_SORTIE_AUTORISES,
                    _diagnostic_commande(args, f"code inattendu {r.returncode}"),
                )
                self.assertNotIn(
                    JETON_SECRET, r.stdout,
                    _diagnostic_commande(args, f"fuite du jeton dans stdout : {r.stdout!r}"),
                )
                self.assertNotIn(
                    JETON_SECRET, r.stderr,
                    _diagnostic_commande(args, f"fuite du jeton dans stderr : {r.stderr!r}"),
                )

    def test_determinisme_codes_et_json(self) -> None:
        requete = {
            "schema": "drave.commande",
            "version": 1,
            "commande": "x.a171",
            "params": {},
        }
        cas = [
            ["--json", "sante"],
            ["--json", "diagnostic"],
            ["--json", "format", "lire", "x", "--format", "inconnu-a171"],
            ["--json", "exec", "--requete", json.dumps(requete, ensure_ascii=False)],
            ["--json", "format", "rendre"],
            ["--json", "inexistant-a171"],
        ]
        taches = cas + cas
        with ThreadPoolExecutor(max_workers=NB_TRAVAILLEURS) as executeur:
            resultats = list(executeur.map(_executer_sans_exception, taches))
        premiere_moitie = resultats[:len(cas)]
        seconde_moitie = resultats[len(cas):]
        for (args1, r1, e1), (args2, r2, e2) in zip(premiere_moitie, seconde_moitie):
            with self.subTest(args=args1):
                self.assertEqual(args1, args2)
                if e1 is not None or e2 is not None or r1 is None or r2 is None:
                    self.fail(_diagnostic_commande(
                        args1, f"timeout/erreur : {e1!r} / {e2!r}"
                    ))
                self.assertEqual(
                    r1.returncode, r2.returncode,
                    _diagnostic_commande(
                        args1, f"codes divergents : {r1.returncode} puis {r2.returncode}"
                    ),
                )
                self.assertEqual(
                    r1.stdout, r2.stdout,
                    _diagnostic_commande(
                        args1,
                        f"stdout divergents : {r1.stdout!r} puis {r2.stdout!r}",
                    ),
                )
                self.assertEqual(
                    r1.stderr, r2.stderr,
                    _diagnostic_commande(
                        args1,
                        f"stderr divergents : {r1.stderr!r} puis {r2.stderr!r}",
                    ),
                )


if __name__ == "__main__":
    unittest.main()
