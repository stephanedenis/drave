#!/usr/bin/env python3
"""test_catalogue.py — A61 : le catalogue agrégé `drave.catalogue` version 1.

Vérifie la structure et les compteurs, la cohérence croisée avec les registres vivants,
le déterminisme, la CLI (`--mesure` dans un fichier temporaire, `--porte` code 0, `--json`)
et les contrôles négatifs de `verifier(catalogue)` (commande absente, format inconnu,
module manquant, schémas trop peu nombreux, version de dictionnaire invalide, doublon).
"""
from __future__ import annotations

import copy
import json
import pathlib
import subprocess
import sys
import tempfile
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import socle as S  # noqa: E402
from tools.interactions import validation as V  # noqa: E402
from tools.interfaces import catalogue as CAT  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402


class TestCatalogue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.debut = time.monotonic()
        cls.catalogue = CAT.construire()

    @classmethod
    def tearDownClass(cls):
        cls.duree = time.monotonic() - cls.debut

    def _casse(self) -> dict:
        return copy.deepcopy(self.catalogue)

    def test_structure_cles_et_compteurs(self):
        c = self.catalogue
        self.assertEqual(c["schema"], "drave.catalogue")
        self.assertEqual(c["version"], 1)
        self.assertEqual(
            set(c),
            {"schema", "version", "formats", "modules", "capacites", "commandes",
             "schemas", "resume", "versions"},
        )
        r = c["resume"]
        self.assertEqual(set(r), {"n_formats", "n_modules", "n_capacites",
                                  "n_commandes", "n_schemas"})
        self.assertEqual(r["n_formats"], len(c["formats"]))
        self.assertEqual(r["n_modules"], len(c["modules"]))
        self.assertEqual(r["n_capacites"], len(c["capacites"]))
        self.assertEqual(r["n_commandes"], len(c["commandes"]))
        self.assertEqual(r["n_schemas"], len(c["schemas"]))
        self.assertEqual(r["n_formats"], len(F.formats_ids()))
        self.assertEqual(r["n_modules"], len(M.ids()))
        self.assertEqual(r["n_capacites"], 3)
        self.assertGreaterEqual(r["n_commandes"], 34)
        self.assertGreaterEqual(r["n_schemas"], 15)

        for f in c["formats"]:
            self.assertEqual(set(f), {"id", "capacites"})
            self.assertEqual(set(f["capacites"]), {"lire", "rendre", "detecte", "miroir"})
        for m in c["modules"]:
            self.assertEqual(set(m), {"id", "domaine", "regime", "ports", "schemas"})
            self.assertEqual(set(m["ports"]), {"entree", "sortie"})
        for cap in c["capacites"]:
            self.assertEqual(set(cap), {"id", "domaine", "verbe", "permissions"})
        self.assertEqual(c["commandes"], sorted(c["commandes"]))
        self.assertEqual(c["schemas"], sorted(c["schemas"]))
        self.assertIn("drave.annotation@1", c["schemas"])
        self.assertIn("drave.annotation@2", c["schemas"])
        v = c["versions"]
        self.assertEqual(len(v["dictionnaire"]), 64)
        self.assertRegex(v["dictionnaire"], r"^[0-9a-f]{64}$")

    def test_coherence_croisee_avec_les_registres(self):
        c = self.catalogue
        self.assertEqual([f["id"] for f in c["formats"]], F.formats_ids())
        self.assertEqual([m["id"] for m in c["modules"]], M.ids())
        self.assertEqual([cap["id"] for cap in c["capacites"]], A.capacites_ids())
        self.assertEqual(c["commandes"], sorted(C.COMMANDES))
        self.assertEqual(c["schemas"], sorted(V.charger_schemas()))
        self.assertEqual(len(c["commandes"]), len(C.COMMANDES))
        self.assertEqual(c["versions"]["dictionnaire"],
                         S.version_dictionnaire(S.charger_dictionnaire()))

        # Modules : tous les formats couverts, toutes les actions couvertes.
        formats_couverts: set[str] = set()
        actions_couvertes: set[str] = set()
        for m in c["modules"]:
            formats_couverts.update(m["domaine"]["formats"])
            actions_couvertes.update(m["domaine"]["actions"])
        self.assertEqual(formats_couverts, set(F.formats_ids()))
        self.assertEqual(actions_couvertes, set(A.capacites_ids()))
        self.assertTrue(formats_couverts <= {f["id"] for f in c["formats"]})
        self.assertTrue(actions_couvertes <= {cap["id"] for cap in c["capacites"]})
        # Toutes les commandes sont des callables du routeur.
        for nom in c["commandes"]:
            self.assertTrue(callable(C.COMMANDES.get(nom)), nom)
        self.assertEqual(CAT.verifier(c), [])

    def test_determinisme_et_cli(self):
        c1 = CAT.construire()
        c2 = CAT.construire()
        self.assertEqual(c1, c2)
        self.assertEqual(json.dumps(c1, ensure_ascii=False, sort_keys=True),
                         json.dumps(c2, ensure_ascii=False, sort_keys=True))
        self.assertEqual(c1, self.catalogue)

        with tempfile.TemporaryDirectory(prefix="drave_catalogue_") as tmp:
            sortie = pathlib.Path(tmp) / "catalogue.json"
            r = subprocess.run(
                [sys.executable, "-m", "tools.interfaces.catalogue", "--mesure", str(sortie)],
                cwd=str(RACINE), capture_output=True, text=True, timeout=30)
            self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
            self.assertTrue(sortie.is_file())
            ecrit = json.loads(sortie.read_text(encoding="utf-8"))
            self.assertEqual(ecrit["schema"], "drave.catalogue")
            self.assertEqual(ecrit["version"], 1)
            self.assertEqual(ecrit, self.catalogue)

            rp = subprocess.run(
                [sys.executable, "-m", "tools.interfaces.catalogue", "--porte"],
                cwd=str(RACINE), capture_output=True, text=True, timeout=30)
            self.assertEqual(rp.returncode, 0, rp.stderr + rp.stdout)
            self.assertIn("porte catalogue verte", rp.stdout)

            rj = subprocess.run(
                [sys.executable, "-m", "tools.interfaces.catalogue", "--json"],
                cwd=str(RACINE), capture_output=True, text=True, timeout=30)
            self.assertEqual(rj.returncode, 0, rj.stderr + rj.stdout)
            self.assertEqual(json.loads(rj.stdout), self.catalogue)
        self.assertEqual(CAT.main(["--porte"]), 0)

    def test_controles_negatifs_detectes(self):
        # Témoin : le catalogue sain passe.
        self.assertEqual(CAT.verifier(self.catalogue), [])

        # 1. Une commande absente.
        casse = self._casse()
        retiree = casse["commandes"].pop(0)
        casse["resume"]["n_commandes"] -= 1
        err = CAT.verifier(casse)
        self.assertTrue(any("commande" in e for e in err), err)
        self.assertFalse(any(retiree == c for c in casse["commandes"]))

        # 2. Un format inconnu.
        casse = self._casse()
        casse["formats"].append({
            "id": "format-inconnu",
            "capacites": {"lire": True, "rendre": True, "detecte": True, "miroir": True},
        })
        casse["resume"]["n_formats"] += 1
        err = CAT.verifier(casse)
        self.assertTrue(any("inconnu" in e and "format-inconnu" in e for e in err), err)

        # 3. Un module manquant : un format n'est plus couvert.
        casse = self._casse()
        casse["modules"] = [m for m in casse["modules"] if m["id"] != "format.html"]
        casse["resume"]["n_modules"] -= 1
        err = CAT.verifier(casse)
        self.assertTrue(any("ne couvrent pas" in e and "html" in e for e in err), err)

        # 4. Une commande remplacée par un nom non callable (34 conservées).
        casse = self._casse()
        casse["commandes"] = sorted(
            [x for x in casse["commandes"] if x != "sante"] + ["commande.inexistante"])
        err = CAT.verifier(casse)
        self.assertTrue(any("non callable" in e for e in err), err)

        # 5. Trop peu de schémas.
        casse = self._casse()
        casse["schemas"] = casse["schemas"][:14]
        casse["resume"]["n_schemas"] = 14
        err = CAT.verifier(casse)
        self.assertTrue(any("schémas" in e for e in err), err)

        # 6. Version de dictionnaire invalide.
        casse = self._casse()
        casse["versions"]["dictionnaire"] = "pas-un-sha256"
        err = CAT.verifier(casse)
        self.assertTrue(any("versions.dictionnaire" in e for e in err), err)

        # 7. Doublon de format.
        casse = self._casse()
        casse["formats"].append(copy.deepcopy(casse["formats"][0]))
        casse["resume"]["n_formats"] += 1
        err = CAT.verifier(casse)
        self.assertTrue(any("dupliqués" in e for e in err), err)


if __name__ == "__main__":
    unittest.main(verbosity=2)
