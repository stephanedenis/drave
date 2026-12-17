"""Tests I12 — adaptateur fichiers (export/import déterministe du socle)."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import stat
import tempfile
import unittest
from pathlib import Path

from tools.interactions.adaptateur_fichiers import exporter, importer, mesurer
from tools.interactions.commun import Refus, canon_json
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


def _socle() -> Socle:
    s = Socle()
    for t in TEXTES:
        r = s.enregistrer(t, langue="fr", source="test")
        assert r["ok"], r
    return s


def _empreinte_arbre(racine: Path) -> dict:
    out = {}
    for p in sorted(racine.rglob("*")):
        rel = str(p.relative_to(racine))
        mode = stat.S_IMODE(p.lstat().st_mode)
        if p.is_dir():
            out[rel] = ("dir", mode)
        else:
            out[rel] = ("file", mode, hashlib.sha256(p.read_bytes()).hexdigest())
    return out


def _reecrire(chemin: Path, donnees: bytes) -> None:
    chemin.write_bytes(donnees)
    os.chmod(chemin, 0o600)


class TestAdaptateurFichiers(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="i12-fichiers-")
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        self.socle = _socle()
        self.export = self.racine / "export"
        self.res = exporter(self.socle, self.export)

    def _copie(self, nom: str) -> Path:
        dst = self.racine / nom
        shutil.copytree(self.export, dst, symlinks=True)
        return dst

    def _objet_dir(self, dossier: Path) -> Path:
        dossiers = sorted((dossier / "objets").iterdir())
        return dossiers[0]

    def _attendre_code(self, code: str, fn, *args):
        with self.assertRaises(Refus) as ctx:
            fn(*args)
        self.assertEqual(ctx.exception.code, code, str(ctx.exception))
        return ctx.exception

    # -- aller-retour, déterminisme, permissions --------------------------
    def test_aller_retour_fidele(self):
        self.assertTrue(self.res["ok"])
        self.assertEqual(self.res["nb_objets"], len(self.socle.objets()))
        imp = importer(self.export)
        self.assertEqual(imp["version_dictionnaire"], self.socle.version)
        self.assertTrue(imp["dictionnaire"]["nom"] == self.socle.dictionnaire["nom"])
        self.assertEqual(len(imp["objets"]), len(self.socle.objets()))
        self.assertEqual([o["id"] for o in imp["objets"]],
                         [o["id"] for o in self.socle.objets()])
        textes_importes = []
        for obj, obj_src in zip(imp["objets"], self.socle.objets()):
            self.assertEqual(obj, obj_src)
            d = self.socle.decoder(obj, imp["dictionnaire"])
            self.assertTrue(d["ok"], d)
            self.assertEqual(d["texte"],
                             (self.export / "objets" / obj["sha256"] / "texte.txt")
                             .read_text(encoding="utf-8"))
            textes_importes.append(d["texte"])
        self.assertEqual(sorted(textes_importes), sorted(TEXTES))
        # aucun fichier au-delà du contrat
        noms = {p.name for p in self.export.iterdir()}
        self.assertEqual(noms, {"index.json", "dictionnaire.json", "objets"})
        for p in self.export.glob("objets/*/*"):
            self.assertIn(p.name, {"corps.json", "texte.txt", "annotation.json",
                                   "provenance.json"})

    def test_determinisme_deux_exports(self):
        export2 = self.racine / "export2"
        res2 = exporter(self.socle, export2)
        self.assertEqual(res2["octets"], self.res["octets"])
        self.assertEqual(res2["nb_objets"], self.res["nb_objets"])
        self.assertEqual(_empreinte_arbre(self.export), _empreinte_arbre(export2))
        # import successif idempotent
        a = importer(self.export)
        b = importer(export2)
        self.assertEqual(a["objets"], b["objets"])
        self.assertEqual(a["index"], b["index"])

    def test_permissions_0600_0700(self):
        self.assertEqual(stat.S_IMODE(self.export.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE((self.export / "objets").stat().st_mode), 0o700)
        for p in self.export.rglob("*"):
            mode = stat.S_IMODE(p.lstat().st_mode)
            if p.is_dir():
                self.assertEqual(mode, 0o700, f"dossier {p}")
            else:
                self.assertEqual(mode, 0o600, f"fichier {p}")
        self.assertFalse(any("secret" in p.name.lower()
                             for p in self.export.rglob("*")))

    # -- refus négatifs ---------------------------------------------------
    def test_refus_dossier_absent(self):
        self._attendre_code("ADAPTATEUR_ILLISIBLE", importer, self.racine / "absent")

    def test_refus_dictionnaire_absent(self):
        d = self._copie("sans-dico")
        (d / "dictionnaire.json").unlink()
        self._attendre_code("DICTIONNAIRE_INVALIDE", importer, d)

    def test_refus_dictionnaire_invalide(self):
        d = self._copie("dico-invalide")
        _reecrire(d / "dictionnaire.json", b'{"schema":"drave.dictionnaire"}\n')
        self._attendre_code("DICTIONNAIRE_INVALIDE", importer, d)
        d2 = self._copie("dico-json-casse")
        _reecrire(d2 / "dictionnaire.json", b"{pas du json")
        self._attendre_code("DICTIONNAIRE_INVALIDE", importer, d2)

    def test_refus_index_dictionnaire_incoherent(self):
        d = self._copie("index-dico")
        idx = json.loads((d / "index.json").read_text(encoding="utf-8"))
        idx["dictionnaire"]["version"] = "0" * 64
        _reecrire(d / "index.json",
                  (canon_json(idx) + "\n").encode("utf-8"))
        self._attendre_code("DICTIONNAIRE_INVALIDE", importer, d)

    def test_refus_fichier_supplementaire(self):
        d = self._copie("extra-racine")
        p = d / "secret.txt"
        p.write_text("x", encoding="utf-8")
        os.chmod(p, 0o600)
        self._attendre_code("FICHIER_INTERDIT", importer, d)
        d2 = self._copie("extra-objet")
        p2 = self._objet_dir(d2) / "extra.json"
        p2.write_text("{}\n", encoding="utf-8")
        os.chmod(p2, 0o600)
        self._attendre_code("FICHIER_INTERDIT", importer, d2)

    def test_refus_dossier_objet_inconnu(self):
        d = self._copie("dossier-inconnu")
        extra = d / "objets" / ("a" * 64)
        extra.mkdir(mode=0o700)
        os.chmod(extra, 0o700)
        self._attendre_code("FICHIER_INTERDIT", importer, d)

    def test_refus_objet_absent(self):
        d = self._copie("objet-absent")
        shutil.rmtree(self._objet_dir(d))
        self._attendre_code("OBJET_INVALIDE", importer, d)

    def test_refus_hash_invalide(self):
        # corps modifié sans changer le sha de l'index
        d = self._copie("corps-modifie")
        p = self._objet_dir(d) / "corps.json"
        corps = json.loads(p.read_text(encoding="utf-8"))
        corps["unites"] = []
        _reecrire(p, (canon_json(corps) + "\n").encode("utf-8"))
        self._attendre_code("HASH_INVALIDE", importer, d)
        # id/sha incohérent dans l'index
        d2 = self._copie("index-id")
        p2 = d2 / "index.json"
        idx = json.loads(p2.read_text(encoding="utf-8"))
        idx["objets"][0]["id"] = "sha256:" + "0" * 64
        _reecrire(p2, (canon_json(idx) + "\n").encode("utf-8"))
        self._attendre_code("HASH_INVALIDE", importer, d2)
        # sha/dossier incohérent dans l'index
        d3 = self._copie("index-dossier")
        p3 = d3 / "index.json"
        idx3 = json.loads(p3.read_text(encoding="utf-8"))
        idx3["objets"][0]["dossier"] = "f" * 64
        _reecrire(p3, (canon_json(idx3) + "\n").encode("utf-8"))
        self._attendre_code("HASH_INVALIDE", importer, d3)

    def test_refus_texte_non_fidele(self):
        d = self._copie("texte-modifie")
        p = self._objet_dir(d) / "texte.txt"
        _reecrire(p, b"Le chat dort!")
        self._attendre_code("OBJET_INVALIDE", importer, d)

    def test_refus_json_et_annotation_invalides(self):
        d = self._copie("annotation-cassee")
        _reecrire(self._objet_dir(d) / "annotation.json", b"{cassee")
        self._attendre_code("ADAPTATEUR_ILLISIBLE", importer, d)
        d2 = self._copie("annotation-liste")
        _reecrire(self._objet_dir(d2) / "annotation.json", b"[]\n")
        self._attendre_code("ANNOTATION_INVALIDE", importer, d2)
        d3 = self._copie("provenance-cassee")
        _reecrire(self._objet_dir(d3) / "provenance.json", b"{")
        self._attendre_code("ADAPTATEUR_ILLISIBLE", importer, d3)
        d4 = self._copie("corps-casse")
        _reecrire(self._objet_dir(d4) / "corps.json", b"pas du json")
        self._attendre_code("ADAPTATEUR_ILLISIBLE", importer, d4)
        d5 = self._copie("index-casse")
        _reecrire(d5 / "index.json", b"[")
        self._attendre_code("ADAPTATEUR_ILLISIBLE", importer, d5)

    def test_refus_mode_trop_ouvert(self):
        d = self._copie("mode-index")
        os.chmod(d / "index.json", 0o644)
        self._attendre_code("FICHIER_INTERDIT", importer, d)
        d2 = self._copie("mode-dossier")
        os.chmod(self._objet_dir(d2), 0o755)
        self._attendre_code("FICHIER_INTERDIT", importer, d2)

    def test_refus_lien_symbolique(self):
        d = self._copie("lien")
        cible = d / "objets" / ("b" * 64)
        os.symlink(self._objet_dir(d), cible)
        self._attendre_code("FICHIER_INTERDIT", importer, d)

    def test_import_ne_repare_ni_ne_modifie(self):
        avant = _empreinte_arbre(self.export)
        importer(self.export)
        self.assertEqual(avant, _empreinte_arbre(self.export))
        d = self._copie("non-repare")
        p = self._objet_dir(d) / "texte.txt"
        _reecrire(p, b"altere")
        avant2 = _empreinte_arbre(d)
        self._attendre_code("OBJET_INVALIDE", importer, d)
        self.assertEqual(avant2, _empreinte_arbre(d))

    def test_export_refuse_dossier_non_vide_et_socle_invalide(self):
        d = self.racine / "non-vide"
        d.mkdir(mode=0o700)
        (d / "x").write_text("x", encoding="utf-8")
        self._attendre_code("FICHIER_INTERDIT", exporter, self.socle, d)
        self._attendre_code("ADAPTATEUR_ILLISIBLE", exporter, object(),
                            self.racine / "socle-invalide")

    def test_mesure_reproductible(self):
        m1 = mesurer()
        m2 = mesurer()
        self.assertEqual(m1["schema"], "drave.mesure.adaptateur_fichiers")
        self.assertEqual(m1["n_textes"], 10)
        self.assertEqual(m1["objets"], 10)
        self.assertEqual(m1["fideles"], 10)
        self.assertEqual(m1["objets"], m2["objets"])
        self.assertEqual(m1["fichiers"], m2["fichiers"])
        self.assertEqual(m1["octets"], m2["octets"])
        self.assertEqual(m1["octets_ecrits"], m2["octets_ecrits"])
        self.assertGreater(m1["octets"], 0)
        self.assertGreaterEqual(m1["temps_export_ms"], 0.0)
        self.assertGreaterEqual(m1["temps_import_ms"], 0.0)
        self.assertLess(m1["temps_export_ms"] + m1["temps_import_ms"], 8000.0)


if __name__ == "__main__":
    unittest.main()
