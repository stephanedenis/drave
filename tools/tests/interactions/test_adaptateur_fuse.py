"""Tests I12 — adaptateur FUSE noyau (lecture seule) du socle."""
from __future__ import annotations

import errno
import json
import os
import tempfile
import time
import unittest
from pathlib import Path

from tools.interactions.adaptateur_fichiers import exporter
from tools.interactions.adaptateur_fuse import (
    FUSE_INDISPONIBLE,
    FUSE_NON_SUPPORTE,
    _est_monte,
    monter,
    probe,
)
from tools.interactions.commun import Refus
from tools.interactions.socle import Socle

TEXTES = [
    "Le chat dort.",
    "Le chien mange la souris.",
    "La souris dort sur le toit.",
    "Le chat mange.",
    "Il dort.",
    "Le chien et le chat.",
    "Le chat de la maison.",
    "La maison est sur le toit.",
    "Le dragon dort.",
    "Le chat dort à Paris.",
]
ATTENDUS_RACINE = {"index.json", "dictionnaire.json", "objets"}
ATTENDUS_OBJET = {"corps.json", "texte.txt", "annotation.json", "provenance.json"}


def _socle() -> Socle:
    s = Socle()
    for t in TEXTES:
        r = s.enregistrer(t, langue="fr", source="test-fuse")
        assert r["ok"], r
    return s


class TestAdaptateurFuse(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="i12-fuse-test-")
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        self.socle = _socle()
        self.point = self.racine / "mnt"
        self.point.mkdir()

    # -- sonde nommée -----------------------------------------------------
    def test_probe_nomme_et_preuve(self):
        p = probe()
        self.assertEqual(p["schema"], "drave.adaptateur.fuse")
        self.assertIn("preuve", p)
        self.assertTrue(p["preuve"])
        if p["disponible"]:
            self.assertIsNone(p["code"])
            self.assertIsNotNone(p["libfuse"])
            self.assertIsNotNone(p["fusermount"])
        else:
            self.assertIn(p["code"], (FUSE_INDISPONIBLE, FUSE_NON_SUPPORTE))

    def test_probe_lib_absente_nomme_indisponible(self):
        p = probe(libfuse="/chemin/inexistant/libfuse3.so.4")
        self.assertFalse(p["disponible"])
        self.assertEqual(p["code"], FUSE_INDISPONIBLE)
        self.assertIn("libfuse3", p["preuve"])
        with self.assertRaises(Refus) as ctx:
            monter(self.socle, self.point,
                   libfuse="/chemin/inexistant/libfuse3.so.4", timeout=2.0)
        self.assertEqual(ctx.exception.code, FUSE_INDISPONIBLE)
        self.assertFalse(_est_monte(self.point))

    # -- montage réel, ou blocage nommé sans hang ------------------------
    def test_montage_reel_ou_nomme(self):
        p = probe()
        if not p["disponible"]:
            t0 = time.perf_counter()
            with self.assertRaises(Refus) as ctx:
                monter(self.socle, self.point, timeout=2.0)
            self.assertEqual(ctx.exception.code, p["code"])
            self.assertTrue(ctx.exception.message)
            self.assertLess(time.perf_counter() - t0, 4.0)
            self.assertFalse(_est_monte(self.point))
            return

        t0 = time.perf_counter()
        montage = monter(self.socle, self.point, timeout=5.0)
        temps_monte_ms = round((time.perf_counter() - t0) * 1000.0, 3)
        self.assertTrue(_est_monte(self.point))
        self.assertLess(temps_monte_ms, 6000.0)
        dem = None
        try:
            # arborescence exacte (root, objets, chaque objet)
            self.assertEqual(set(os.listdir(self.point)), ATTENDUS_RACINE)
            shas = sorted(os.listdir(self.point / "objets"))
            self.assertEqual(len(shas), len(self.socle.objets()))
            index = json.loads((self.point / "index.json").read_text(encoding="utf-8"))
            self.assertEqual(index["schema"], "drave.adaptateur.fichiers.index")
            self.assertEqual([e["sha256"] for e in index["objets"]],
                             [o["sha256"] for o in self.socle.objets()])
            dico = json.loads((self.point / "dictionnaire.json").read_text(
                encoding="utf-8"))
            self.assertEqual(dico, self.socle.dictionnaire)

            # contenus identiques octet pour octet à l'export de référence
            ref = self.racine / "ref"
            exp = exporter(self.socle, ref)
            self.assertEqual(exp["nb_objets"], len(shas))
            lus = 0
            for sha in shas:
                monte_obj = self.point / "objets" / sha
                self.assertEqual(set(os.listdir(monte_obj)), ATTENDUS_OBJET)
                for nom in sorted(ATTENDUS_OBJET):
                    a = (monte_obj / nom).read_bytes()
                    b = (ref / "objets" / sha / nom).read_bytes()
                    self.assertEqual(a, b, f"{sha}/{nom}")
                    lus += 1
            self.assertEqual((self.point / "index.json").read_bytes(),
                             (ref / "index.json").read_bytes())
            self.assertEqual((self.point / "dictionnaire.json").read_bytes(),
                             (ref / "dictionnaire.json").read_bytes())
            lus += 2
            self.assertEqual(lus, 4 * len(shas) + 2)

            # décodage fidèle via texte.txt monté
            for obj in self.socle.objets():
                sha = obj["sha256"]
                texte = (self.point / "objets" / sha / "texte.txt").read_text(
                    encoding="utf-8")
                d = self.socle.decoder(obj)
                self.assertTrue(d["ok"], d)
                self.assertEqual(texte, d["texte"])
                self.assertIn(texte, TEXTES)

            # contrôle négatif : fichier/objet inconnu -> ENOENT
            with self.assertRaises(FileNotFoundError):
                (self.point / "inconnu.txt").read_text()
            with self.assertRaises(FileNotFoundError):
                (self.point / "objets" / ("0" * 64) / "texte.txt").read_text()
            with self.assertRaises(FileNotFoundError):
                os.listdir(self.point / "objets" / ("0" * 64))

            # contrôle négatif : écritures → EROFS
            sha0 = shas[0]
            with self.assertRaises(OSError) as cx:
                (self.point / "objets" / sha0 / "texte.txt").write_text("x")
            self.assertEqual(cx.exception.errno, errno.EROFS)
            with self.assertRaises(OSError) as cx:
                (self.point / "nouveau.txt").write_text("x")
            self.assertEqual(cx.exception.errno, errno.EROFS)
            with self.assertRaises(OSError) as cx:
                (self.point / "objets" / sha0 / "provenance.json").unlink()
            self.assertEqual(cx.exception.errno, errno.EROFS)
            with self.assertRaises(OSError) as cx:
                os.mkdir(self.point / "dossier")
            self.assertEqual(cx.exception.errno, errno.EROFS)
            with self.assertRaises(OSError) as cx:
                os.rename(self.point / "index.json", self.point / "x.json")
            self.assertEqual(cx.exception.errno, errno.EROFS)
            # et le contenu n'a pas bougé
            self.assertEqual(
                (self.point / "objets" / sha0 / "texte.txt").read_text(
                    encoding="utf-8"),
                self.socle.decoder(self.socle.lire(
                    "sha256:" + sha0)["objet"])["texte"])
        finally:
            dem = montage.demonter()

        # démontage propre, sans montage ni processus résiduel
        self.assertTrue(dem["ok"], dem)
        self.assertFalse(dem["residuel"])
        self.assertFalse(_est_monte(self.point))
        self.assertIsNotNone(montage.proc.poll())
        self.assertFalse(Path(montage.infos["dossier_export"]).exists())
        # démontage idempotent
        dem2 = montage.demonter()
        self.assertTrue(dem2.get("ok"))

    def test_point_montage_invalide_refus_nomme(self):
        p = probe()
        if not p["disponible"]:
            self.skipTest(f"FUSE indisponible : {p['code']}")
        t0 = time.perf_counter()
        with self.assertRaises(Refus) as ctx:
            monter(self.socle, self.racine / "absent", timeout=1.0)
        self.assertEqual(ctx.exception.code, FUSE_NON_SUPPORTE)
        self.assertLess(time.perf_counter() - t0, 2.0)
        with self.assertRaises(Refus) as ctx:
            monter(self.socle, self.point, timeout=0)
        self.assertEqual(ctx.exception.code, FUSE_NON_SUPPORTE)
        self.assertFalse(_est_monte(self.point))

    def test_timeout_borne_et_demonter_sur_montage_reel(self):
        p = probe()
        if not p["disponible"]:
            self.skipTest(f"FUSE indisponible : {p['code']}")
        montage = monter(self.socle, self.point, timeout=5.0)
        try:
            self.assertTrue(_est_monte(self.point))
            # un second montage sur le même point est refusé nommément
            with self.assertRaises(Refus) as ctx:
                monter(self.socle, self.point, timeout=1.0)
            self.assertEqual(ctx.exception.code, FUSE_NON_SUPPORTE)
        finally:
            dem = montage.demonter()
        self.assertTrue(dem["ok"], dem)
        self.assertFalse(_est_monte(self.point))


if __name__ == "__main__":
    unittest.main()
