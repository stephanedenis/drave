#!/usr/bin/env python3
"""test_comptes_magasin.py — I12 : magasin de comptes persistants et sécurité.

Vérifie le magasin `tools/interfaces/comptes.py` : création/liste/rotation/
révocation/réactivation/permissions, jetons **jamais en clair** (PBKDF2-HMAC-SHA256
salé, `hmac.compare_digest`), fichier atomique en mode `0600`, persistance après
réouverture, fichier corrompu refusé (`COMPTES_ILLISIBLES`) sans réécriture,
refus nommés (`COMPTE_EXISTANT`, `COMPTE_INCONNU`, `JETON_INVALIDE`,
`PARAMS_INVALIDE`) et aucune fuite de jeton/empreinte dans les listes.

Usage : `python3 -m unittest tools.tests.interactions.test_comptes_magasin -v`
"""
from __future__ import annotations

import json
import pathlib
import stat
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import comptes as CPT  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402


class TestComptesMagasin(unittest.TestCase):
    def setUp(self) -> None:
        self.td = tempfile.TemporaryDirectory(prefix="drave_comptes_")
        self.dossier = pathlib.Path(self.td.name)
        self.chemin = self.dossier / "comptes.json"
        self.addCleanup(self.td.cleanup)

    def _refus(self, code: str, fn, *args, **kwargs) -> Refus:
        with self.assertRaises(Refus) as ctx:
            fn(*args, **kwargs)
        self.assertEqual(ctx.exception.code, code, str(ctx.exception))
        return ctx.exception

    # -- 1) cycle de vie complet -------------------------------------------
    def test_01_creation_liste_rotation_revocation_reactivation(self) -> None:
        st = CPT.ComptesStore(chemin=self.chemin)
        admin = st.creer("alice", role="admin")
        op = st.creer("bob", role="operateur")
        lecteur = st.creer("claire", role="lecteur")
        self.assertEqual(admin["role"], "admin")
        self.assertIn("jeton", admin)
        self.assertTrue(admin["jeton"])
        self.assertTrue(op["jeton"])
        self.assertTrue(lecteur["jeton"])

        liste = st.lister()
        self.assertEqual([c["nom"] for c in liste], ["alice", "bob", "claire"])
        for public in liste:
            self.assertNotIn("jeton", public)
            self.assertNotIn("sel", public)
            self.assertNotIn("empreinte_jeton", public)
            self.assertTrue(public["actif"])

        self.assertEqual(st.authentifier(lecteur["jeton"])["nom"], "claire")
        self.assertTrue(st.verifier_jeton(op["jeton"]))
        self.assertFalse(st.verifier_jeton("jeton-inconnu"))

        # Rotation : ancien jeton refusé, nouveau accepté.
        tour = st.rotation("bob")
        self.assertNotEqual(tour["jeton"], op["jeton"])
        self.assertFalse(st.verifier_jeton(op["jeton"]))
        self.assertEqual(st.authentifier(tour["jeton"])["nom"], "bob")

        # Révocation : jeton refusé ; réactivation : jeton de nouveau accepté.
        revoque = st.revoquer("bob")
        self.assertFalse(revoque["actif"])
        self._refus("JETON_INVALIDE", st.authentifier, tour["jeton"])
        reactive = st.reactiver("bob")
        self.assertTrue(reactive["actif"])
        self.assertEqual(st.authentifier(tour["jeton"])["nom"], "bob")

        # Permissions / rôle personnalisé.
        mod = st.permissions("claire", permissions=["lecture", "rapport"])
        self.assertEqual(mod["permissions"], ["lecture", "rapport"])
        self.assertEqual(st.authentifier(lecteur["jeton"])["permissions"],
                         ["lecture", "rapport"])
        mod = st.permissions("claire", role="operateur")
        self.assertEqual(mod["role"], "operateur")
        self.assertIn("ecriture", mod["permissions"])
        custom = st.creer("dave", role="auditeur", permissions=["audit"])
        self.assertEqual(custom["permissions"], ["audit"])

    # -- 2) aucun jeton en clair, empreinte salée, mode 0600 ---------------
    def test_02_jeton_non_clair_empreinte_et_mode_0600(self) -> None:
        st = CPT.ComptesStore(chemin=self.chemin)
        jeton = "jeton-tres-secret-0123456789"
        st.creer("alice", role="admin", jeton=jeton)
        self.assertTrue(self.chemin.is_file())
        self.assertEqual(stat.S_IMODE(self.chemin.stat().st_mode), 0o600)
        brut = self.chemin.read_text(encoding="utf-8")
        self.assertNotIn(jeton, brut)
        data = json.loads(brut)
        self.assertEqual(data["schema"], "drave.comptes")
        self.assertEqual(data["version"], 1)
        rec = data["comptes"][0]
        for cle in ("nom", "role", "permissions", "actif", "sel",
                    "empreinte_jeton", "cree", "modifie"):
            self.assertIn(cle, rec)
        self.assertTrue(rec["sel"])
        self.assertTrue(rec["empreinte_jeton"])
        self.assertNotEqual(rec["empreinte_jeton"], jeton)
        self.assertEqual(rec["algorithme"], "pbkdf2_hmac_sha256")
        self.assertGreater(rec["iterations"], 0)
        # Deux comptes au même jeton auraient des sels différents (salage).
        st.creer("bob", role="operateur", jeton=jeton)
        data2 = json.loads(self.chemin.read_text(encoding="utf-8"))
        sels = [r["sel"] for r in data2["comptes"]]
        self.assertEqual(len(set(sels)), len(sels))
        # Les listes ne divulguent ni jeton ni empreinte.
        texte_liste = json.dumps(st.lister(), ensure_ascii=False)
        self.assertNotIn(jeton, texte_liste)
        self.assertNotIn(rec["empreinte_jeton"], texte_liste)

    # -- 3) persistance après réouverture ----------------------------------
    def test_03_persistance_apres_reouverture(self) -> None:
        st = CPT.ComptesStore(chemin=self.chemin)
        alice = st.creer("alice", role="admin")
        bob = st.creer("bob", role="lecteur")
        st.revoquer("bob")
        st2 = CPT.ComptesStore(chemin=self.chemin)
        self.assertEqual([c["nom"] for c in st2.lister()], ["alice", "bob"])
        self.assertEqual(st2.authentifier(alice["jeton"])["nom"], "alice")
        self.assertFalse(st2.verifier_jeton(bob["jeton"]))
        self.assertEqual(stat.S_IMODE(self.chemin.stat().st_mode), 0o600)

    # -- 4) fichier corrompu refusé sans réécriture ------------------------
    def test_04_fichier_corrompu_refuse(self) -> None:
        for contenu in ("{pas du json", "[]", '{"schema":"autre","version":1,"comptes":[]}',
                        '{"schema":"drave.comptes","version":1,"comptes":[{"nom":"x"}]}'):
            with self.subTest(contenu=contenu[:30]):
                f = self.dossier / "corrompu.json"
                f.write_text(contenu, encoding="utf-8")
                self._refus("COMPTES_ILLISIBLES", CPT.ComptesStore, chemin=f)
                self.assertEqual(f.read_text(encoding="utf-8"), contenu,
                                 "un fichier corrompu ne doit jamais être réécrit")
        # Corruption après ouverture : refusée aussi, sans écraser.
        st = CPT.ComptesStore(chemin=self.chemin)
        st.creer("alice", role="admin")
        self.chemin.write_text("{corrompu", encoding="utf-8")
        self._refus("COMPTES_ILLISIBLES", st.lister)
        self._refus("COMPTES_ILLISIBLES", st.creer, "bob")
        self.assertEqual(self.chemin.read_text(encoding="utf-8"), "{corrompu")

    # -- 5) refus nommés ---------------------------------------------------
    def test_05_refus_nommes(self) -> None:
        st = CPT.ComptesStore(chemin=self.chemin)
        st.creer("alice", role="admin")
        self._refus("COMPTE_EXISTANT", st.creer, "alice")
        self._refus("COMPTE_INCONNU", st.revoquer, "inconnu")
        self._refus("COMPTE_INCONNU", st.reactiver, "inconnu")
        self._refus("COMPTE_INCONNU", st.rotation, "inconnu")
        self._refus("COMPTE_INCONNU", st.permissions, "inconnu",
                    permissions=["lecture"])
        self._refus("PARAMS_INVALIDE", st.creer, "nom invalide")
        self._refus("PARAMS_INVALIDE", st.creer, "bob", role="")
        self._refus("PARAMS_INVALIDE", st.creer, "bob", permissions="lecture")
        self._refus("PARAMS_INVALIDE", st.permissions, "alice")
        self._refus("JETON_INVALIDE", st.creer, "bob", jeton="")
        self._refus("JETON_INVALIDE", st.authentifier, "")
        self.assertRaises(Refus, CPT.exiger_admin,
                          {"nom": "u", "role": "operateur", "permissions": []})


if __name__ == "__main__":
    unittest.main(verbosity=2)
