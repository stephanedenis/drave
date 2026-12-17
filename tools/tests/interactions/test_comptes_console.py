#!/usr/bin/env python3
"""test_comptes_console.py — I12 : sous-commandes console typées `comptes`.

Exerce en sous-processus `python3 -m tools.interfaces.console comptes
creer|lister|revoquer|reactiver|rotation|permissions` avec `--comptes-fichier`
et `DRAVE_COMPTES`, sortie `--json` en enveloppe `drave.reponse` (schéma
`drave.comptes`), codes 0 (succès), 3 (refus métier), 5 (usage), absence de
jeton/empreinte dans `lister`, et persistance entre appels (aucune fuite dans
stdout/stderr).

Usage : `python3 -m unittest tools.tests.interactions.test_comptes_console -v`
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
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import comptes as CPT  # noqa: E402


class TestComptesConsole(unittest.TestCase):
    def setUp(self) -> None:
        self.td = tempfile.TemporaryDirectory(prefix="drave_comptes_cli_")
        self.dossier = pathlib.Path(self.td.name)
        self.fichier = self.dossier / "comptes.json"
        self.addCleanup(self.td.cleanup)

    def _env(self, extra: dict | None = None) -> dict:
        base = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "HOME": str(self.dossier),
            "LANG": "C.UTF-8",
            "LC_ALL": "C.UTF-8",
            "PYTHONIOENCODING": "utf-8",
            "PYTHONUTF8": "1",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONPATH": str(RACINE),
        }
        if extra:
            base.update(extra)
        return base

    def _console(self, args: list[str], extra_env: dict | None = None):
        return subprocess.run(
            [sys.executable, "-m", "tools.interfaces.console", *args],
            cwd=str(RACINE), env=self._env(extra_env),
            capture_output=True, text=True, timeout=10)

    def _json(self, args: list[str], attendu: int = 0,
              extra_env: dict | None = None) -> dict:
        r = self._console(args + ["--json"], extra_env)
        self.assertEqual(r.returncode, attendu,
                         f"args={args} rc={r.returncode} stderr={r.stderr!r} "
                         f"stdout={r.stdout[:500]!r}")
        rep = json.loads(r.stdout)
        self.assertEqual(rep.get("schema"), "drave.reponse", r.stdout[:300])
        return rep

    # -- 1) cycle complet CLI --json + persistance -------------------------
    def test_01_cycle_complet_et_codes(self) -> None:
        f = str(self.fichier)
        rep = self._json(["comptes", "creer", "alice", "--role", "admin",
                          "--comptes-fichier", f], 0)
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(rep["commande"], "comptes.creer")
        self.assertEqual(rep["resultat"]["schema"], "drave.comptes")
        self.assertEqual(rep["resultat"]["nom"], "alice")
        jeton_alice = rep["resultat"]["jeton"]
        self.assertTrue(jeton_alice)

        rep = self._json(["comptes", "creer", "--nom", "bob",
                          "--role", "operateur",
                          "--permission", "lecture", "ecriture",
                          "--comptes-fichier", f], 0)
        self.assertEqual(rep["resultat"]["role"], "operateur")
        self.assertEqual(rep["resultat"]["permissions"],
                         ["ecriture", "lecture"])
        jeton_bob = rep["resultat"]["jeton"]

        # Liste via env DRAVE_COMPTES, sans secret.
        rep = self._json(["comptes", "lister"],
                         extra_env={"DRAVE_COMPTES": f})
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(rep["commande"], "comptes.lister")
        noms = [c["nom"] for c in rep["resultat"]["comptes"]]
        self.assertEqual(noms, ["alice", "bob"])
        texte = json.dumps(rep)
        self.assertNotIn(jeton_alice, texte)
        self.assertNotIn(jeton_bob, texte)
        for c in rep["resultat"]["comptes"]:
            self.assertNotIn("jeton", c)
            self.assertNotIn("sel", c)
            self.assertNotIn("empreinte_jeton", c)
        # Le fichier ne contient aucun jeton en clair.
        brut = self.fichier.read_text(encoding="utf-8")
        self.assertNotIn(jeton_alice, brut)
        self.assertNotIn(jeton_bob, brut)

        # Rotation, révocation, réactivation, permissions.
        rep = self._json(["comptes", "rotation", "bob", "--comptes-fichier", f])
        nouveau = rep["resultat"]["jeton"]
        self.assertNotEqual(nouveau, jeton_bob)
        self.assertFalse(CPT.ComptesStore(self.fichier).verifier_jeton(jeton_bob))
        self.assertTrue(CPT.ComptesStore(self.fichier).verifier_jeton(nouveau))

        rep = self._json(["comptes", "revoquer", "--nom", "bob",
                          "--comptes-fichier", f])
        self.assertFalse(rep["resultat"]["actif"])
        self.assertFalse(CPT.ComptesStore(self.fichier).verifier_jeton(nouveau))
        rep = self._json(["comptes", "reactiver", "bob",
                          "--comptes-fichier", f])
        self.assertTrue(rep["resultat"]["actif"])
        self.assertTrue(CPT.ComptesStore(self.fichier).verifier_jeton(nouveau))
        rep = self._json(["comptes", "permissions", "bob", "--role", "lecteur",
                          "--comptes-fichier", f])
        self.assertEqual(rep["resultat"]["role"], "lecteur")
        self.assertEqual(rep["resultat"]["permissions"], ["lecture"])

        # Refus métier -> code 3, enveloppe drave.reponse.
        rep = self._json(["comptes", "creer", "alice",
                          "--comptes-fichier", f], 3)
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(rep["refus"]["code"], "COMPTE_EXISTANT")
        rep = self._json(["comptes", "revoquer", "inconnu",
                          "--comptes-fichier", f], 3)
        self.assertEqual(rep["refus"]["code"], "COMPTE_INCONNU")
        rep = self._json(["comptes", "lister",
                          "--comptes-fichier",
                          str(self.dossier / "absent.json")], 0)
        self.assertEqual(rep["resultat"]["comptes"], [])

        # Fichier corrompu -> refus nommé code 3.
        corrompu = self.dossier / "corrompu.json"
        corrompu.write_text("{illisible", encoding="utf-8")
        rep = self._json(["comptes", "lister", "--comptes-fichier",
                          str(corrompu)], 3)
        self.assertEqual(rep["refus"]["code"], "COMPTES_ILLISIBLES")

    # -- 2) codes d'usage 5 ------------------------------------------------
    def test_02_codes_usage_5(self) -> None:
        # Fichier de comptes absent (ni option ni env) -> 5.
        r = self._console(["comptes", "lister", "--json"])
        self.assertEqual(r.returncode, 5, r.stderr)
        self.assertTrue(r.stderr.strip())
        # Nom manquant -> refus PARAMS_INVALIDE, code console 5.
        rep = self._json(["comptes", "creer", "--comptes-fichier",
                          str(self.fichier)], 5)
        self.assertEqual(rep["refus"]["code"], "PARAMS_INVALIDE")
        # Permissions JSON illisible -> 5.
        r = self._console(["comptes", "creer", "zoe", "--permissions", "[",
                           "--comptes-fichier", str(self.fichier), "--json"])
        self.assertEqual(r.returncode, 5, r.stderr)
        # Option inconnue -> 5 (ParserUsage).
        r = self._console(["comptes", "lister", "--inexistant"])
        self.assertEqual(r.returncode, 5, r.stderr)

    # -- 3) aide et lecture humaine sans secret ----------------------------
    def test_03_aide_et_sortie_humaine(self) -> None:
        r = self._console(["comptes", "--help"])
        self.assertEqual(r.returncode, 0, r.stderr)
        for mot in ("creer", "lister", "revoquer", "reactiver", "rotation",
                    "permissions", "--comptes-fichier", "DRAVE_COMPTES"):
            self.assertIn(mot, r.stdout, r.stdout)
        st = CPT.ComptesStore(self.fichier)
        c = st.creer("alice", role="admin")
        r = self._console(["comptes", "lister", "--comptes-fichier",
                           str(self.fichier)])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("alice", r.stdout)
        self.assertNotIn(c["jeton"], r.stdout)
        self.assertNotIn(c["jeton"], r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
