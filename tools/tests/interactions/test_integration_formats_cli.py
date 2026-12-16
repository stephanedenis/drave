#!/usr/bin/env python3
"""test_integration_formats_cli.py — A113 : intégration bout-en-bout des six formats via la console.

Vérifie, en sous-processus `python3 -m tools.interfaces.console --json ...` (timeout 10 s,
environnement sans `DRAVE_SOCLE` ni `DRAVE_SESSIONS`), que les six formats pilotes
(`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`) rendent, relisent, bouclent en
miroir et détectent un corps `document` déterministe contenant accents, guillemets, virgule,
`\\n`/`\\r`, `<html>`, `#`, `> `, `- `, un paragraphe vide et un item vide.

Contrôle aussi :
- l'auto-détection de `format.lire` sans `--format` pour les six formats ;
- la parité CLI ↔ `commandes.executer` sur `format.lire` pour un cas par format ;
- trois refus nommés : format inconnu (`FORMAT_INCONNU`), surface corrompue
  (`FORMAT_ILLISIBLE`) et corps JSON avec flottant (`CORPS_FLOTTANT`).

Le corps est choisi pour que les préfixes rendus restent distincts (`TITRE: `,
`<!doctype html>`, `{`, `# `, `<?xml`, `type,valeur`) : la détection automatique est donc non
ambiguë pour les six surfaces. Le test est en bibliothèque standard uniquement, en français,
déterministe, et ne modifie aucun fichier.
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
MODULE_CONSOLE = "tools.interfaces.console"
TIMEOUT_S = 10
FORMATS = ("console-texte", "html", "json-rsn", "markdown", "xml", "csv")

# Corps neutre déterministe : accents, guillemets, virgule, \n et \r, <html>, #, > , - ,
# paragraphe vide et item vide.
CORPS_REFERENCE = {
    "type": "document",
    "titre": 'Titre « accents » éàçù # > - "guillemets"',
    "paragraphes": [
        'Ligne 1 accents éàçù, virgule et "guillemets" <html> # > - .\nLigne 2\rRetour.',
        "",
    ],
    "liste": [
        "item # un > deux - trois",
        "",
    ],
}

CORPS_FLOTTANT = {
    "type": "document",
    "titre": "t",
    "paragraphes": [1.5],
    "liste": [],
}

_CACHE_CLI: dict[tuple[str, ...], tuple[int, dict, str]] = {}


def _sans_flottant(valeur: object) -> bool:
    """Vrai si aucune valeur flottante n'apparaît dans la structure."""
    if isinstance(valeur, float):
        return False
    if isinstance(valeur, dict):
        return all(_sans_flottant(v) for v in valeur.values())
    if isinstance(valeur, (list, tuple)):
        return all(_sans_flottant(v) for v in valeur)
    return True


def _lancer_console(args: list[str]) -> subprocess.CompletedProcess:
    env = os.environ.copy()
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


def _console_json(args: list[str]) -> tuple[int, dict, str]:
    """Exécute un appel CLI JSON (mis en cache par arguments pour éviter les doublons)."""
    cle = tuple(args)
    if cle in _CACHE_CLI:
        return _CACHE_CLI[cle]
    r = _lancer_console(args)
    try:
        reponse = json.loads(r.stdout)
    except json.JSONDecodeError as exc:
        raise AssertionError(
            f"sortie non JSON pour {args!r} : {exc}\n"
            f"code={r.returncode}\nstdout={r.stdout!r}\nstderr={r.stderr!r}"
        ) from exc
    _CACHE_CLI[cle] = (r.returncode, reponse, r.stderr)
    return _CACHE_CLI[cle]


def _args_rendre(fid: str) -> list[str]:
    return [
        "--json", "format", "rendre",
        "--corps", json.dumps(CORPS_REFERENCE, ensure_ascii=False),
        "--format", fid,
        "--langue", "fr",
    ]


def _surface_pour(fid: str) -> str:
    code, reponse, _ = _console_json(_args_rendre(fid))
    assert code == 0 and reponse.get("statut") == "ok", (
        f"rendu {fid} impossible : code={code}, statut={reponse.get('statut')}, "
        f"refus={reponse.get('refus')}"
    )
    return reponse["resultat"]["surface"]


class TestIntegrationFormatsCli(unittest.TestCase):
    """Intégration bout-en-bout des six formats via la console CLI typée."""

    maxDiff = None

    def _appel_json(self, args: list[str]) -> tuple[int, dict]:
        code, reponse, _ = _console_json(args)
        self.assertEqual(
            reponse.get("schema"), "drave.reponse",
            msg=f"schéma inattendu pour {args!r} : {reponse!r}",
        )
        return code, reponse

    def test_01_six_formats_rendre_lire_miroir_detecte(self) -> None:
        from tools.interactions import formats as F

        self.assertEqual(
            set(F.formats_ids()), set(FORMATS),
            msg=f"formats du registre {F.formats_ids()} != {list(FORMATS)}",
        )
        succes = 0
        for fid in FORMATS:
            with self.subTest(format=fid):
                # 1) rendre
                code, rep_rendre = self._appel_json(_args_rendre(fid))
                self.assertEqual(
                    code, 0,
                    msg=f"rendre {fid} : code {code}, refus {rep_rendre.get('refus')}",
                )
                self.assertEqual(
                    rep_rendre.get("statut"), "ok",
                    msg=f"rendre {fid} : statut {rep_rendre.get('statut')}, "
                        f"refus {rep_rendre.get('refus')}",
                )
                res_rendre = rep_rendre["resultat"]
                self.assertEqual(res_rendre["annotation"]["format"], fid)
                self.assertEqual(res_rendre["corps"], CORPS_REFERENCE)
                self.assertTrue(
                    _sans_flottant(res_rendre["corps"]),
                    msg=f"rendre {fid} : flottant dans le corps {res_rendre['corps']!r}",
                )
                surface = res_rendre["surface"]
                self.assertIsInstance(surface, str)
                self.assertTrue(surface)
                empreinte = res_rendre["empreinte"]
                succes += 1

                # 2) lire avec --format
                code, rep_lire = self._appel_json([
                    "--json", "format", "lire", surface, "--format", fid,
                ])
                self.assertEqual(
                    code, 0,
                    msg=f"lire {fid} : code {code}, refus {rep_lire.get('refus')}",
                )
                self.assertEqual(
                    rep_lire.get("statut"), "ok",
                    msg=f"lire {fid} : statut {rep_lire.get('statut')}, "
                        f"refus {rep_lire.get('refus')}",
                )
                res_lire = rep_lire["resultat"]
                self.assertEqual(res_lire["annotation"]["format"], fid)
                self.assertEqual(res_lire["corps"], CORPS_REFERENCE)
                self.assertEqual(res_lire["empreinte"], empreinte)
                self.assertTrue(_sans_flottant(res_lire["corps"]))
                succes += 1

                # 3) miroir avec --format
                code, rep_miroir = self._appel_json([
                    "--json", "format", "miroir", surface, "--format", fid,
                ])
                self.assertEqual(
                    code, 0,
                    msg=f"miroir {fid} : code {code}, refus {rep_miroir.get('refus')}",
                )
                self.assertEqual(
                    rep_miroir.get("statut"), "ok",
                    msg=f"miroir {fid} : statut {rep_miroir.get('statut')}, "
                        f"refus {rep_miroir.get('refus')}",
                )
                res_miroir = rep_miroir["resultat"]
                self.assertEqual(res_miroir["annotation"]["format"], fid)
                self.assertEqual(res_miroir["corps"], CORPS_REFERENCE)
                self.assertEqual(res_miroir["empreinte"], empreinte)
                self.assertTrue(res_miroir["miroir"]["exact"])
                succes += 1

                # 4) detecte
                code, rep_detecte = self._appel_json([
                    "--json", "format", "detecte", surface,
                ])
                self.assertEqual(
                    code, 0,
                    msg=f"detecte {fid} : code {code}, refus {rep_detecte.get('refus')}",
                )
                self.assertEqual(
                    rep_detecte.get("statut"), "ok",
                    msg=f"detecte {fid} : statut {rep_detecte.get('statut')}, "
                        f"refus {rep_detecte.get('refus')}",
                )
                res_detecte = rep_detecte["resultat"]
                self.assertEqual(res_detecte["format"], fid)
                self.assertEqual(res_detecte["annotation"]["format"], fid)
                succes += 1

        self.assertEqual(succes, 6 * 4)
        self.assertGreaterEqual(succes, 24)

    def test_02_auto_detection_sans_format(self) -> None:
        for fid in FORMATS:
            with self.subTest(format=fid):
                surface = _surface_pour(fid)
                code, rep = self._appel_json([
                    "--json", "format", "lire", surface,
                ])
                self.assertEqual(
                    code, 0,
                    msg=f"lire auto {fid} : code {code}, refus {rep.get('refus')}",
                )
                self.assertEqual(
                    rep.get("statut"), "ok",
                    msg=f"lire auto {fid} : statut {rep.get('statut')}, "
                        f"refus {rep.get('refus')}",
                )
                res = rep["resultat"]
                self.assertEqual(res["format"], fid)
                self.assertEqual(res["annotation"]["format"], fid)
                self.assertEqual(res["corps"], CORPS_REFERENCE)
                _, rep_rendre = self._appel_json(_args_rendre(fid))
                self.assertEqual(res["empreinte"], rep_rendre["resultat"]["empreinte"])

    def test_03_parite_cli_et_commandes_executer(self) -> None:
        from tools.interfaces import commandes as C

        for fid in FORMATS:
            with self.subTest(format=fid):
                surface = _surface_pour(fid)
                args = ["--json", "format", "lire", surface, "--format", fid]
                code, rep_cli = self._appel_json(args)
                self.assertEqual(code, 0)
                requete = {
                    "schema": "drave.commande",
                    "version": 1,
                    "commande": "format.lire",
                    "params": {"surface": surface, "niveau": 4, "format": fid},
                }
                rep_api = C.executer(requete)
                self.assertEqual(rep_api["statut"], "ok",
                                 msg=f"parité {fid} : l'API a refusé : {rep_api.get('refus')}")
                for cle in ("statut", "resultat", "refus"):
                    self.assertEqual(
                        rep_cli.get(cle), rep_api.get(cle),
                        msg=f"parité {fid} : écart sur {cle!r}",
                    )

    def test_04_controles_negatifs(self) -> None:
        # Format inconnu → code 3 + FORMAT_INCONNU.
        code, rep = self._appel_json([
            "--json", "format", "lire", "TITRE: x\n", "--format", "inconnu",
        ])
        self.assertEqual(code, 3, msg=f"format inconnu : code {code}, rep={rep!r}")
        self.assertEqual(rep.get("statut"), "refus")
        self.assertEqual((rep.get("refus") or {}).get("code"), "FORMAT_INCONNU")

        # Surface corrompue pour un format → code 3 + FORMAT_ILLISIBLE.
        surface_corrompue = "<html><body><h1>Titre</h1><x>y</x></body></html>"
        code, rep = self._appel_json([
            "--json", "format", "lire", surface_corrompue, "--format", "html",
        ])
        self.assertEqual(code, 3, msg=f"surface corrompue : code {code}, rep={rep!r}")
        self.assertEqual(rep.get("statut"), "refus")
        self.assertEqual((rep.get("refus") or {}).get("code"), "FORMAT_ILLISIBLE")

        # Corps JSON avec flottant → refus nommé (CORPS_FLOTTANT).
        code, rep = self._appel_json([
            "--json", "format", "rendre",
            "--corps", json.dumps(CORPS_FLOTTANT),
            "--format", "html",
        ])
        self.assertEqual(code, 3, msg=f"corps flottant : code {code}, rep={rep!r}")
        self.assertEqual(rep.get("statut"), "refus")
        self.assertEqual((rep.get("refus") or {}).get("code"), "CORPS_FLOTTANT")


if __name__ == "__main__":
    unittest.main()
