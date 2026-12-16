#!/usr/bin/env python3
"""test_fuzz_shell.py — A172 : robustesse du REPL `shell` de la console (fuzz déterministe).

Génère 4 scripts de 20 à 30 lignes (80 à 100 lignes au total) avec
`random.Random(20261216)`, les rejoue sur stdin de
`python3 -m tools.interfaces.console --json shell` (l'option `--json` est acceptée
avant la sous-commande `shell`), et vérifie le contrat du shell : code 0 pour
`quitter`/`exit`/`q` et EOF, continuité après une ligne invalide, messages
d'erreur lisibles sur stderr sans Traceback, aucune fuite de jeton factice et
déterminisme (même script → mêmes stdout/stderr/code).

Les scripts exercent : commandes valides (`sante`, `version`, `format lire`,
`maths calculer`, `exec --requete`), commandes inconnues, groupes sans
sous-commande, options inconnues, JSON invalide/cassé, guillemets non fermés,
lignes vides ou d'espaces, Unicode, lignes très longues (500 caractères),
`quitter`/`exit`/`q`, `aide`/`help`, `serve` et `shell`.
"""
from __future__ import annotations

import os
import pathlib
import random
import subprocess
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
TIMEOUT = 10
GRAINE = 20261216
JETON_FACTICE = "secret-A172"
SANTE = "sante : ok"
FORMAT_HTML = "format lire '<html><body><h1>T</h1><p>x</p></body></html>' --format html"
MARQUEUR_HTML = "lire · format=html · ok=True"
MARQUEUR_MATHS = "calculer : {'regime': 'exact', 'valeur': '4'}"

_VALIDES = [
    "sante",
    "version",
    FORMAT_HTML,
    "maths calculer '2+2'",
    "exec --requete '{\"commande\":\"version\",\"params\":{}}'",
]
_INCONNUES = ["inconnue", "commande_fantome", "xyzzy"]
_GROUPES = ["format", "maths", "session", "socle"]
_OPTIONS_INCONNUES = [
    "sante --option-inconnue",
    "version --zzz",
    "maths calculer '2+2' --bavard",
]
_JSON_CASSES = [
    "exec --requete '{json casse'",
    "exec --requete '{\"commande\": \"version\"'",
    "exec --requete 'pas-du-json'",
]
_GUILLEMETS_OUVERTS = [
    'format lire "citation-non-fermee',
    "maths calculer '2+2",
]
_UNICODE = ["ééé漢字 'unicode'", "santé", "commande_é_ü_🚀"]
_LONGUES = ["x" * 500, "z" * 500]
_FILLER = (
    _VALIDES
    + _INCONNUES
    + _GROUPES
    + _OPTIONS_INCONNUES
    + _JSON_CASSES
    + _GUILLEMETS_OUVERTS
    + _UNICODE
    + _LONGUES
    + ["", "   ", "\t", "aide", "help", "serve", "shell"]
)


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
    """Lance `python3 -m tools.interfaces.console --json shell` avec `script` sur stdin."""
    try:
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
    except subprocess.TimeoutExpired as exc:
        raise AssertionError(
            f"timeout du shell après {TIMEOUT} s\nscript={script!r}"
        ) from exc


def _contexte(script: str, r: subprocess.CompletedProcess[str]) -> str:
    """Contexte lisible pour un échec : script, attendu, obtenu."""
    return (
        f"attendu=code 0, sans Traceback, continuité après ligne invalide\n"
        f"script={script!r}\n"
        f"code obtenu={r.returncode}\n"
        f"stdout obtenu={r.stdout!r}\n"
        f"stderr obtenu={r.stderr!r}"
    )


def _generer_scripts() -> list[str]:
    """Génère 4 scripts déterministes de 20 à 30 lignes (80 à 100 lignes au total)."""
    rng = random.Random(GRAINE)
    terminateurs = ["quitter", "exit", "q", "quitter"]
    rng.shuffle(terminateurs)
    aides = ["aide", "help", "aide", "help"]
    rng.shuffle(aides)
    tailles = [rng.randint(22, 26) for _ in range(4)]
    while sum(tailles) > 100:
        i = rng.randrange(len(tailles))
        if tailles[i] > 20:
            tailles[i] -= 1
    while sum(tailles) < 80:
        i = rng.randrange(len(tailles))
        if tailles[i] < 30:
            tailles[i] += 1
    scripts: list[str] = []
    for indice, taille in enumerate(tailles):
        coeur = [
            *_VALIDES,
            rng.choice(_INCONNUES),
            rng.choice(_GROUPES),
            rng.choice(_OPTIONS_INCONNUES),
            rng.choice(_JSON_CASSES),
            rng.choice(_GUILLEMETS_OUVERTS),
            "",
            rng.choice(["   ", "\t", "  \t "]),
            rng.choice(_UNICODE),
            rng.choice(_LONGUES),
            aides[indice],
            "serve",
            "shell",
        ]
        rng.shuffle(coeur)
        manquants = taille - (len(coeur) + 2)  # + sentinelle `sante` + terminateur
        lignes = coeur + [rng.choice(_FILLER) for _ in range(manquants)]
        rng.shuffle(lignes)
        lignes.extend(["sante", terminateurs[indice]])
        scripts.append("\n".join(lignes) + "\n")
    return scripts


class TestFuzzShell(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.scripts = _generer_scripts()

    def test_generation_calibrage_couverture_et_determinisme(self) -> None:
        """La génération est déterministe, calibrée (4 scripts, 80–100 lignes) et couvrante."""
        self.assertEqual(self.scripts, _generer_scripts())
        self.assertEqual(len(self.scripts), 4)
        tailles = [len(script.splitlines()) for script in self.scripts]
        for indice, taille in enumerate(tailles, 1):
            self.assertTrue(20 <= taille <= 30, f"script {indice} : {taille} lignes")
        self.assertTrue(80 <= sum(tailles) <= 100, f"total : {sum(tailles)} lignes")
        lignes = [ligne for script in self.scripts for ligne in script.splitlines()]
        for marqueur in ("sante", "version", FORMAT_HTML, "maths calculer '2+2'",
                         "serve", "shell", "aide", "help", "quitter", "exit", "q"):
            self.assertIn(marqueur, lignes, f"ligne absente : {marqueur!r}")
        self.assertTrue(any(ligne.startswith("exec --requete") for ligne in lignes))
        self.assertTrue(any(ligne in _INCONNUES for ligne in lignes))
        self.assertTrue(any(ligne in _GROUPES for ligne in lignes))
        self.assertTrue(any(ligne in _OPTIONS_INCONNUES for ligne in lignes))
        self.assertTrue(any(ligne in _JSON_CASSES for ligne in lignes))
        self.assertTrue(any(ligne in _GUILLEMETS_OUVERTS for ligne in lignes))
        self.assertTrue(any(ligne in _UNICODE for ligne in lignes))
        self.assertTrue(any(len(ligne) == 500 for ligne in lignes))
        self.assertTrue(any(ligne.strip() == "" for ligne in lignes))
        self.assertTrue(any(ligne != "" and ligne.strip() == "" for ligne in lignes))

    def test_scripts_fuzz_robustesse(self) -> None:
        """Chaque script généré rend 0, continue, signale ses erreurs et ne fuit rien."""
        for indice, script in enumerate(self.scripts, 1):
            with self.subTest(script=indice):
                r = _lancer_shell(
                    script, extra_env={"DRAVE_API_TOKEN": JETON_FACTICE}
                )
                self.assertEqual(
                    r.returncode,
                    0,
                    f"code de sortie inattendu\n{_contexte(script, r)}",
                )
                sortie = r.stdout + "\n" + r.stderr
                self.assertNotIn("Traceback", sortie, _contexte(script, r))
                self.assertNotIn(JETON_FACTICE, sortie, _contexte(script, r))
                self.assertNotIn("Bearer", sortie, _contexte(script, r))
                self.assertIn(SANTE, r.stdout, _contexte(script, r))
                lignes_stdout = [
                    ligne for ligne in r.stdout.splitlines() if ligne.strip()
                ]
                self.assertTrue(lignes_stdout, _contexte(script, r))
                self.assertEqual(lignes_stdout[-1], SANTE, _contexte(script, r))
                self.assertIn("version : ok", r.stdout, _contexte(script, r))
                self.assertIn(MARQUEUR_HTML, r.stdout, _contexte(script, r))
                self.assertIn(MARQUEUR_MATHS, r.stdout, _contexte(script, r))
                self.assertIn("ligne illisible", r.stderr, _contexte(script, r))
                self.assertIn("erreur d'usage", r.stderr, _contexte(script, r))
                self.assertIn(
                    "commande indisponible dans le shell",
                    r.stderr,
                    _contexte(script, r),
                )
                self.assertGreaterEqual(
                    r.stderr.count("commande indisponible dans le shell"),
                    2,
                    _contexte(script, r),
                )

    def test_sans_quitter_eof_code_zero(self) -> None:
        """Un script sans `quitter` se termine proprement sur EOF (code 0)."""
        script = "\n".join(
            [
                "sante",
                "version",
                FORMAT_HTML,
                "maths calculer '2+2'",
                "exec --requete '{\"commande\":\"version\",\"params\":{}}'",
            ]
        ) + "\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, _contexte(script, r))
        self.assertNotIn("Traceback", r.stdout + r.stderr, _contexte(script, r))
        self.assertIn(SANTE, r.stdout, _contexte(script, r))
        self.assertIn(MARQUEUR_HTML, r.stdout, _contexte(script, r))
        self.assertIn(MARQUEUR_MATHS, r.stdout, _contexte(script, r))
        self.assertNotIn("erreur d'usage", r.stderr, _contexte(script, r))
        self.assertNotIn("ligne illisible", r.stderr, _contexte(script, r))

    def test_stdin_vide_code_zero(self) -> None:
        """Un stdin vide rend 0 sans sortie ni erreur."""
        r = _lancer_shell("")
        self.assertEqual(r.returncode, 0, _contexte("", r))
        self.assertEqual(r.stdout, "", _contexte("", r))
        self.assertEqual(r.stderr, "", _contexte("", r))
        self.assertNotIn("Traceback", r.stdout + r.stderr, _contexte("", r))

    def test_controle_negatif_inconnue_puis_quitter(self) -> None:
        """Une commande inconnue suivie de `quitter` : code 0, pas de crash, erreur lisible."""
        script = "inconnue\nquitter\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, _contexte(script, r))
        self.assertNotIn("Traceback", r.stdout + r.stderr, _contexte(script, r))
        self.assertIn("erreur d'usage", r.stderr, _contexte(script, r))
        self.assertIn("inconnue", r.stderr, _contexte(script, r))
        self.assertEqual(r.stdout, "", _contexte(script, r))

    def test_json_casse_signale_sans_quitter_le_shell(self) -> None:
        """Contrôle ciblé : un JSON cassé doit être signalé et le shell doit continuer."""
        script = "exec --requete '{json casse'\nsante\nquitter\n"
        r = _lancer_shell(script)
        self.assertEqual(r.returncode, 0, _contexte(script, r))
        self.assertNotIn("Traceback", r.stdout + r.stderr, _contexte(script, r))
        self.assertIn("requête JSON illisible", r.stderr, _contexte(script, r))
        self.assertIn(SANTE, r.stdout, _contexte(script, r))

    def test_determinisme_meme_script_memes_sorties(self) -> None:
        """Deux exécutions du même script donnent le même code, stdout et stderr."""
        script = "\n".join(
            [
                "sante",
                "inconnue",
                "format",
                "sante --option-inconnue",
                'format lire "citation-non-fermee',
                "ééé漢字 'unicode'",
                "x" * 500,
                "serve",
                "shell",
                "aide",
                "sante",
                "quitter",
            ]
        ) + "\n"
        r1 = _lancer_shell(script, extra_env={"DRAVE_API_TOKEN": JETON_FACTICE})
        r2 = _lancer_shell(script, extra_env={"DRAVE_API_TOKEN": JETON_FACTICE})
        self.assertEqual(
            (r1.returncode, r1.stdout, r1.stderr),
            (r2.returncode, r2.stdout, r2.stderr),
            f"sorties non déterministes\nr1={_contexte(script, r1)}\nr2={_contexte(script, r2)}",
        )
        self.assertEqual(r1.returncode, 0, _contexte(script, r1))
        self.assertNotIn("Traceback", r1.stdout + r1.stderr, _contexte(script, r1))
        self.assertNotIn(JETON_FACTICE, r1.stdout + r1.stderr, _contexte(script, r1))
        self.assertIn(SANTE, r1.stdout, _contexte(script, r1))
        self.assertIn("ligne illisible", r1.stderr, _contexte(script, r1))
        self.assertIn("erreur d'usage", r1.stderr, _contexte(script, r1))
        self.assertIn(
            "commande indisponible dans le shell", r1.stderr, _contexte(script, r1)
        )


if __name__ == "__main__":
    unittest.main()
