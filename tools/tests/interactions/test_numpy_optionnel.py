#!/usr/bin/env python3
"""test_numpy_optionnel.py — A306 : numpy absent → Refus nommé DEPENDANCE_ABSENTE.

Vérifie sans désinstaller numpy : (1) en processus, en mettant `np=None` après import,
les gardes de `drave_n0` et `natif_multisurface` rendent `DEPENDANCE_ABSENTE` ;
(2) dans un sous-processus avec un `sys.meta_path` qui bloque `numpy`, l'import de
`drave_n0`/`natif_multisurface` ne casse pas et les gardes refusent nommément ;
(3) `pyproject.toml` garde `dependencies = []` (numpy optionnel documenté).
"""
from __future__ import annotations

import pathlib
import subprocess
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import drave_n0 as D0  # noqa: E402
from tools.interactions import natif_multisurface as NAT  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402


class TestNumpyOptionnel(unittest.TestCase):
    def test_gardes_en_processus(self):
        self.assertTrue(D0.NUMPY_DISPONIBLE)
        self.assertTrue(NAT.NUMPY_DISPONIBLE)
        orig_d, orig_n = D0.np, NAT.np
        try:
            D0.np = None
            NAT.np = None
            cas = [
                lambda: D0._exige_numpy(),
                lambda: D0.MLP(2).fit([{"a": 1}], [0]),
                lambda: D0.mesurer(),
                lambda: NAT._exige_numpy(),
                lambda: NAT.SoftmaxNumpy(2),
                lambda: NAT.mesurer(),
            ]
            for appel in cas:
                with self.assertRaises(Refus) as ctx:
                    appel()
                self.assertEqual(ctx.exception.code, "DEPENDANCE_ABSENTE")
        finally:
            D0.np, NAT.np = orig_d, orig_n
        # rétabli : un petit MLP s'entraîne toujours
        m = D0.MLP(2, hidden=4, seed=1, epochs=2).fit([{"a": 1}, {"b": 1}], [0, 1])
        self.assertEqual(len(m.predict([{"a": 1}])), 1)

    def test_import_sans_numpy_dans_sous_processus(self):
        code = r'''
import sys
class Bloqueur:
    def find_spec(self, name, path=None, target=None):
        if name == "numpy" or name.startswith("numpy."):
            raise ImportError("numpy bloqué pour le test")
        return None
sys.meta_path.insert(0, Bloqueur())
sys.path.insert(0, %r)
from tools.interactions import drave_n0 as D0
from tools.interactions import natif_multisurface as NAT
from tools.interactions.commun import Refus
assert D0.NUMPY_DISPONIBLE is False
assert NAT.NUMPY_DISPONIBLE is False
for fn in (D0.mesurer, NAT.mesurer, D0._exige_numpy, NAT._exige_numpy):
    try:
        fn()
        raise SystemExit("aucun refus")
    except Refus as exc:
        assert exc.code == "DEPENDANCE_ABSENTE", exc.code
print("OK_SANS_NUMPY")
''' % str(RACINE)
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True,
                           timeout=20, cwd=str(RACINE))
        self.assertEqual(r.returncode, 0, r.stderr[-500:])
        self.assertIn("OK_SANS_NUMPY", r.stdout)

    def test_pyproject_dependances_vides(self):
        import tomllib
        with (RACINE / "pyproject.toml").open("rb") as f:
            p = tomllib.load(f)
        self.assertEqual(p["project"].get("dependencies", []), [])
        self.assertNotIn("optional-dependencies", p["project"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
