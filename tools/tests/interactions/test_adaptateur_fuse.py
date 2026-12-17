"""Tests I12 — adaptateur FUSE noyau (lecture seule) du socle."""
from __future__ import annotations

import errno
import json
import os
import platform
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from tools.interactions.adaptateur_fichiers import exporter
from tools.interactions.adaptateur_fuse import (
    FUSE_INDISPONIBLE,
    FUSE_NON_SUPPORTE,
    _candidats_libfuse,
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


def _env_sans_drave(**valeurs: str):
    """Contexte patchant os.environ sans aucune variable DRAVE_* héritée."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("DRAVE_")}
    env.update(valeurs)
    return mock.patch.dict(os.environ, env, clear=True)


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

    # -- portabilité : diagnostic enrichi, env, multi-chemins, arch ------
    def test_probe_diagnostic_enrichi(self):
        p = probe()
        for cle in ("os", "machine", "libfuse", "libfuse_version", "dev_fuse",
                    "dev_fuse_chemin", "acces_dev_fuse", "fusermount",
                    "chemins_testes", "preuve"):
            self.assertIn(cle, p)
        self.assertTrue(p["os"])
        self.assertEqual(p["machine"], platform.machine())
        self.assertIsInstance(p["chemins_testes"], list)
        self.assertTrue(p["chemins_testes"])
        for entree in p["chemins_testes"]:
            self.assertIn("candidat", entree)
            self.assertIn("ok", entree)
            self.assertIn("erreur", entree)
        if p["disponible"]:
            self.assertTrue(p["libfuse"])
            self.assertIsNotNone(p["libfuse_version"])
            self.assertRegex(p["libfuse_version"], r"^\d+\.\d+")
            self.assertTrue(p["chemins_testes"][-1]["ok"])

    def test_candidats_multi_chemins_et_priorite_env(self):
        with _env_sans_drave():
            with mock.patch(
                "tools.interactions.adaptateur_fuse.ctypes.util.find_library",
                return_value=None,
            ):
                cands, source, err = _candidats_libfuse()
        self.assertIsNone(err)
        self.assertIn("multi-chemins", source)
        for attendu in (
            "/usr/lib64/libfuse3.so.4",
            "/usr/lib/x86_64-linux-gnu/libfuse3.so.4",
            "/lib/x86_64-linux-gnu/libfuse3.so.4",
            "/usr/local/lib/libfuse3.so.4",
            "libfuse3.so.4",
            "libfuse3.so.3",
            "libfuse3.so",
        ):
            self.assertIn(attendu, cands)

        with _env_sans_drave():
            with mock.patch(
                "tools.interactions.adaptateur_fuse.ctypes.util.find_library",
                return_value="libfuse3.so.4",
            ):
                cands, source, err = _candidats_libfuse()
        self.assertEqual(cands[0], "libfuse3.so.4")
        self.assertIn("find_library", source)

        with _env_sans_drave(DRAVE_LIBFUSE3="/x/libfuse3.so.4"):
            cands, source, err = _candidats_libfuse()
            self.assertEqual(cands, ["/x/libfuse3.so.4"])
            self.assertEqual(source, "env DRAVE_LIBFUSE3")
            self.assertIsNone(err)
            # l'argument explicite prime sur l'environnement
            cands, source, err = _candidats_libfuse("/y/libfuse3.so.4")
            self.assertEqual(cands, ["/y/libfuse3.so.4"])
            self.assertIsNone(err)

    def test_probe_env_lib_absente_ou_invalide(self):
        absent = "/chemin/inexistant/libfuse3.so.4"
        with _env_sans_drave(DRAVE_LIBFUSE3=absent):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertIn(absent, p["preuve"])
            self.assertEqual(len(p["chemins_testes"]), 1)
            self.assertFalse(p["chemins_testes"][0]["ok"])
            self.assertEqual(p["chemins_testes"][0]["erreur"], "absent")
            with self.assertRaises(Refus) as ctx:
                monter(self.socle, self.point, timeout=1.0)
            self.assertEqual(ctx.exception.code, FUSE_INDISPONIBLE)
            self.assertFalse(_est_monte(self.point))

        # répertoire au lieu d'une bibliothèque : refus nommé sans crash
        with _env_sans_drave(DRAVE_LIBFUSE3=str(self.racine)):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertIn(str(self.racine), p["preuve"])

        # fichier non ELF : refus nommé sans crash
        faux = self.racine / "fausse_libfuse3.so"
        faux.write_bytes(b"pas une bibliotheque")
        with _env_sans_drave(DRAVE_LIBFUSE3=str(faux)):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertTrue(p["chemins_testes"][0]["erreur"])

        # variable vide : refus nommé sans crash
        with _env_sans_drave(DRAVE_LIBFUSE3=""):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertIn("vide", p["preuve"])

        # argument explicite valide prioritaire sur un env invalide
        p_reel = probe()
        if p_reel["disponible"]:
            with _env_sans_drave(DRAVE_LIBFUSE3=absent):
                p = probe(libfuse=p_reel["libfuse"])
                self.assertTrue(p["disponible"])

    def test_probe_env_fusermount_et_dev_invalides(self):
        mauvais_fm = "/chemin/inexistant/fusermount3"
        with _env_sans_drave(DRAVE_FUSERMOUNT=mauvais_fm):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertIsNone(p["fusermount"])
            self.assertIn(mauvais_fm, p["preuve"])
        non_exec = self.racine / "fusermount3"
        non_exec.write_text("x", encoding="utf-8")
        with _env_sans_drave(DRAVE_FUSERMOUNT=str(non_exec)):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertIn("non exécutable", p["preuve"])
        with _env_sans_drave(DRAVE_FUSERMOUNT=""):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertIn("vide", p["preuve"])
        mauvais_dev = "/chemin/inexistant/fuse"
        with _env_sans_drave(DRAVE_FUSE_DEV=mauvais_dev):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertFalse(p["dev_fuse"])
            self.assertFalse(p["acces_dev_fuse"])
            self.assertEqual(p["dev_fuse_chemin"], mauvais_dev)
            self.assertIn(mauvais_dev, p["preuve"])
        with _env_sans_drave(DRAVE_FUSE_DEV=""):
            p = probe()
            self.assertFalse(p["disponible"])
            self.assertEqual(p["code"], FUSE_INDISPONIBLE)
            self.assertIn("vide", p["preuve"])

    def test_probe_architecture_non_x86_64_refus_nomme(self):
        with mock.patch(
            "tools.interactions.adaptateur_fuse.platform.machine",
            return_value="aarch64",
        ):
            p = probe()
        self.assertFalse(p["disponible"])
        self.assertEqual(p["code"], FUSE_NON_SUPPORTE)
        self.assertEqual(p["machine"], "aarch64")
        self.assertIn("aarch64", p["preuve"])
        self.assertIn("ABI struct stat", p["preuve"])
        self.assertIn("non fournie", p["preuve"])
        with mock.patch(
            "tools.interactions.adaptateur_fuse.platform.machine",
            return_value="aarch64",
        ):
            with self.assertRaises(Refus) as ctx:
                monter(self.socle, self.point, timeout=1.0)
        self.assertEqual(ctx.exception.code, FUSE_NON_SUPPORTE)
        self.assertFalse(_est_monte(self.point))

    def test_tous_candidats_echouent_preuve_chaque_echec(self):
        faux = (
            "/chemin/absent/un/libfuse3.so.4",
            "/chemin/absent/deux/libfuse3.so.3",
            "libfuse3_factice.so.4",
        )
        with _env_sans_drave():
            with mock.patch(
                "tools.interactions.adaptateur_fuse.ctypes.util.find_library",
                return_value=None,
            ):
                with mock.patch(
                    "tools.interactions.adaptateur_fuse.LIBFUSE_CANDIDATS", faux
                ):
                    p = probe()
        self.assertFalse(p["disponible"])
        self.assertEqual(p["code"], FUSE_INDISPONIBLE)
        self.assertEqual([c["candidat"] for c in p["chemins_testes"]], list(faux))
        self.assertTrue(all((not c["ok"]) and c["erreur"] for c in p["chemins_testes"]))
        for chemin in faux:
            self.assertIn(chemin, p["preuve"])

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
