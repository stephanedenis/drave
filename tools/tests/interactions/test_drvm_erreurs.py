#!/usr/bin/env python3
"""test_drvm_erreurs.py — A54 : robustesse du port DRVM (absent/erreur/timeout/illisible/cache)."""
from __future__ import annotations

import os
import pathlib
import stat
import sys
import tempfile
import textwrap
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import natif_multisurface as N  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402


class TestDrvmErreurs(unittest.TestCase):
    def _script(self, dossier: pathlib.Path, nom: str, contenu: str) -> pathlib.Path:
        p = dossier / nom
        p.write_text("#!/usr/bin/env python3\n" + textwrap.dedent(contenu), encoding="utf-8")
        p.chmod(p.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        return p

    def test_absent(self):
        with tempfile.TemporaryDirectory() as d:
            port = N.PortDRVM(binaire=pathlib.Path(d) / "absent",
                              modele=pathlib.Path(d) / "absent.drvm")
            self.assertFalse(port.disponible())
            self.assertIsNone(port.inspecter())
            with self.assertRaises(Refus) as ctx:
                port.caracteristiques("x")
            self.assertEqual(ctx.exception.code, "MOTEUR_DRVM_ABSENT")

    def test_timeout_et_erreur_et_illisible(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            modele = d / "m.drvm"
            modele.write_bytes(b"DRVM")
            cas = {
                "err": ("import sys; sys.stderr.write('boom'); sys.exit(3)", "MOTEUR_DRVM_ERREUR"),
                "garbage": ("print('rien de lisible')", "MOTEUR_DRVM_ERREUR"),
            }
            for nom, (code, attendu) in cas.items():
                b = self._script(d, nom, code)
                port = N.PortDRVM(binaire=b, modele=modele, timeout=2)
                self.assertTrue(port.disponible(), nom)
                with self.assertRaises(Refus) as ctx:
                    port.caracteristiques("x")
                self.assertEqual(ctx.exception.code, attendu, nom)
            b_sleep = self._script(d, "lent", "import time; time.sleep(2)")
            port = N.PortDRVM(binaire=b_sleep, modele=modele, timeout=0.15)
            with self.assertRaises(Refus) as ctx:
                port.caracteristiques("x")
            self.assertEqual(ctx.exception.code, "MOTEUR_DRVM_TIMEOUT")
            with self.assertRaises(Refus) as ctx2:
                port.caracteristiques(None)  # type: ignore[arg-type]
            self.assertEqual(ctx2.exception.code, "PROMPT_INVALIDE")

    def test_valide_et_cache(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            modele = d / "m.drvm"
            modele.write_bytes(b"DRVM")
            code = (
                'print("DRVM natif - prompt x - 7 octets")\n'
                'print("  octet  32 espace - logit 8.5")\n'
                'print("  octet  10 saut - logit 7.25")\n'
            )
            b = self._script(d, "ok", code)
            port = N.PortDRVM(binaire=b, modele=modele, timeout=2)
            f1 = port.caracteristiques("prompt")
            self.assertEqual(port.appels, 1)
            self.assertEqual(f1["octets"], 6.0)
            self.assertEqual(f1["b0"], 32.0)
            self.assertEqual(f1["l0"], 8.5)
            f2 = port.caracteristiques("prompt")
            self.assertEqual(f1, f2)
            self.assertEqual(port.appels, 1)  # cache
            self.assertIsInstance(port.inspecter(), dict)

    def test_ab_et_egalite(self):
        self.assertEqual(N._ab("t", 1.0, 1.0, 10)["gagnant"], "classique")
        self.assertEqual(N._ab("t", 1.0, 1.1, 10)["gagnant"], "neuronal")
        self.assertEqual(N._ab("t", 1.0, 0.9, 10)["gagnant"], "classique")


if __name__ == "__main__":
    unittest.main(verbosity=2)
