#!/usr/bin/env python3
"""test_comptes_pbkdf2.py — I12 : PBKDF2 renforcé/configurable et mise à niveau.

Vérifie `tools/interfaces/comptes.py` : défaut renforcé (50 000 itérations),
configuration par constructeur ou `DRAVE_PBKDF2_ITERATIONS` (validation),
compatibilité ascendante des comptes historiques (10 000 itérations ou champ
`iterations` absent), mise à niveau à la rotation **et** à la première
authentification réussie (nouveau sel, nouvelle empreinte, `iterations` cible,
réécriture atomique sous verrou, mode `0600`, aucun clair ni hash dans les
identités/listes), compte inactif non mis à niveau, format de fichier inchangé
et fichier corrompu refusé sans réécriture, et coût PBKDF2 mesuré.

Usage : `python3 -m unittest tools.tests.interactions.test_comptes_pbkdf2 -v`
"""
from __future__ import annotations

import json
import os
import pathlib
import stat
import sys
import tempfile
import time
import unittest
from unittest import mock

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import comptes as CPT  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402

CLES_COMPTE = {
    "nom", "role", "permissions", "actif", "sel", "empreinte_jeton",
    "algorithme", "iterations", "cree", "modifie",
}


class TestComptesPbkdf2(unittest.TestCase):
    def setUp(self) -> None:
        self.td = tempfile.TemporaryDirectory(prefix="drave_comptes_pbkdf2_")
        self.dossier = pathlib.Path(self.td.name)
        self.chemin = self.dossier / "comptes.json"
        self.addCleanup(self.td.cleanup)
        # Isole des variables d'environnement de la session.
        self._env = mock.patch.dict(os.environ, {}, clear=False)
        self._env.start()
        os.environ.pop(CPT.ENV_ITERATIONS, None)
        self.addCleanup(self._env.stop)

    def _ivre(self) -> dict:
        return json.loads(self.chemin.read_text(encoding="utf-8"))

    def _refus(self, code: str, fn, *args, **kwargs) -> Refus:
        with self.assertRaises(Refus) as ctx:
            fn(*args, **kwargs)
        self.assertEqual(ctx.exception.code, code, str(ctx.exception))
        return ctx.exception

    def _compte_historique(self, nom: str = "legacy",
                           jeton: str = "jeton-historique-0123456789") -> dict:
        ancien = CPT.ComptesStore(chemin=self.chemin,
                                  iterations=CPT.ITERATIONS_HISTORIQUE)
        return ancien.creer(nom, role="operateur", jeton=jeton)

    # -- 1) compte historique 10k : vérifié puis mis à niveau à l'auth -------
    def test_01_ancien_10k_verifie_et_mis_a_niveau_a_l_auth(self) -> None:
        self.assertEqual(CPT.ITERATIONS, 50_000)
        cree = self._compte_historique("alice")
        jeton = cree["jeton"]
        avant = self._ivre()["comptes"][0]
        self.assertEqual(avant["iterations"], 10_000)
        self.assertEqual(stat.S_IMODE(self.chemin.stat().st_mode), 0o600)
        self.assertNotIn(jeton, self.chemin.read_text(encoding="utf-8"))

        st = CPT.ComptesStore(chemin=self.chemin)
        self.assertEqual(st.iterations, CPT.ITERATIONS)
        identite = st.authentifier(jeton)
        self.assertEqual(identite, {
            "nom": "alice", "role": "operateur",
            "permissions": ["ecriture", "lecture", "sessions"],
            "actif": True,
        })
        self.assertNotIn("jeton", identite)
        self.assertNotIn("sel", identite)
        self.assertNotIn("empreinte_jeton", identite)

        data = self._ivre()
        self.assertEqual(data["schema"], "drave.comptes")
        self.assertEqual(data["version"], 1)
        apres = data["comptes"][0]
        self.assertEqual(set(apres), CLES_COMPTE)
        self.assertEqual(apres["iterations"], CPT.ITERATIONS)
        self.assertNotEqual(apres["sel"], avant["sel"])
        self.assertNotEqual(apres["empreinte_jeton"], avant["empreinte_jeton"])
        self.assertEqual(apres["algorithme"], "pbkdf2_hmac_sha256")
        self.assertEqual(stat.S_IMODE(self.chemin.stat().st_mode), 0o600)
        brut = self.chemin.read_text(encoding="utf-8")
        self.assertNotIn(jeton, brut)
        self.assertNotIn(avant["empreinte_jeton"], brut)
        # Identité inchangée après mise à niveau, jeton toujours valable.
        self.assertEqual(st.authentifier(jeton), identite)
        self.assertTrue(st.verifier_jeton(jeton))
        # Une seconde authentification ne réécrit plus rien.
        self.assertEqual(self.chemin.read_text(encoding="utf-8"), brut)

    # -- 2) verifier_jeton déclenche aussi la mise à niveau ; champ absent ----
    def test_02_champ_iterations_absent_10k_et_mise_a_niveau(self) -> None:
        cree = self._compte_historique("bob")
        jeton = cree["jeton"]
        data = self._ivre()
        rec = data["comptes"][0]
        rec.pop("iterations")  # format historique (avant champ explicite)
        sel_avant, hash_avant = rec["sel"], rec["empreinte_jeton"]
        self.chemin.write_text(json.dumps(data), encoding="utf-8")
        content_avant = self.chemin.read_text(encoding="utf-8")

        st = CPT.ComptesStore(chemin=self.chemin)
        self.assertFalse(st.verifier_jeton("mauvais-jeton"))
        self.assertEqual(self.chemin.read_text(encoding="utf-8"), content_avant,
                         "un jeton refusé ne doit pas réécrire le fichier")
        self.assertTrue(st.verifier_jeton(jeton))
        apres = self._ivre()["comptes"][0]
        self.assertEqual(set(apres), CLES_COMPTE)
        self.assertEqual(apres["iterations"], CPT.ITERATIONS)
        self.assertNotEqual(apres["sel"], sel_avant)
        self.assertNotEqual(apres["empreinte_jeton"], hash_avant)
        self.assertEqual(self._ivre()["comptes"][0]["iterations"],
                         CPT.ITERATIONS)
        self.assertTrue(st.authentifier(jeton)["actif"])

    # -- 3) nouveau compte au défaut ; rotation met à niveau ----------------
    def test_03_nouveau_compte_et_rotation_aux_nouvelles_iterations(self) -> None:
        st = CPT.ComptesStore(chemin=self.chemin)
        neuf = st.creer("neuf", role="admin")
        rec = self._ivre()["comptes"][0]
        self.assertEqual(set(rec), CLES_COMPTE)
        self.assertEqual(rec["iterations"], CPT.ITERATIONS)
        self.assertEqual(st.authentifier(neuf["jeton"])["nom"], "neuf")

        # Compte historique puis rotation avec le magasin au défaut.
        cree = self._compte_historique("bob", jeton="jeton-bob-0123456789")
        avant = [r for r in self._ivre()["comptes"]
                 if r["nom"] == "bob"][0]
        self.assertEqual(avant["iterations"], 10_000)
        st2 = CPT.ComptesStore(chemin=self.chemin)
        tour = st2.rotation("bob")
        self.assertNotEqual(tour["jeton"], cree["jeton"])
        apres = [r for r in self._ivre()["comptes"]
                 if r["nom"] == "bob"][0]
        self.assertEqual(apres["iterations"], CPT.ITERATIONS)
        self.assertNotEqual(apres["sel"], avant["sel"])
        self.assertNotEqual(apres["empreinte_jeton"], avant["empreinte_jeton"])
        self.assertFalse(st2.verifier_jeton(cree["jeton"]))
        self.assertEqual(st2.authentifier(tour["jeton"])["nom"], "bob")
        self.assertEqual(stat.S_IMODE(self.chemin.stat().st_mode), 0o600)
        brut = self.chemin.read_text(encoding="utf-8")
        for jeton in (neuf["jeton"], cree["jeton"], tour["jeton"]):
            self.assertNotIn(jeton, brut)
        # Listes publiques sans jeton, sel ni empreinte.
        texte_liste = json.dumps(st2.lister(), ensure_ascii=False)
        self.assertNotIn("empreinte_jeton", texte_liste)
        self.assertNotIn('"sel"', texte_liste)
        self.assertNotIn(tour["jeton"], texte_liste)

    # -- 4) configuration par env/constructeur et validation ----------------
    def test_04_configuration_env_constructeur_et_invalide(self) -> None:
        self.assertEqual(CPT.ComptesStore().iterations, CPT.ITERATIONS)
        with mock.patch.dict(os.environ,
                             {CPT.ENV_ITERATIONS: "20000"}):
            self.assertEqual(CPT.ComptesStore().iterations, 20_000)
            st = CPT.ComptesStore(chemin=self.chemin)
            cree = st.creer("env", role="lecteur")
            self.assertEqual(self._ivre()["comptes"][0]["iterations"], 20_000)
            self.assertTrue(st.verifier_jeton(cree["jeton"]))
            # Argument explicite prioritaire sur l'environnement.
            self.assertEqual(CPT.ComptesStore(
                iterations=30_000).iterations, 30_000)
        for valeur in ("abc", "0", "-5", "1.5"):
            with self.subTest(valeur=valeur):
                with mock.patch.dict(os.environ,
                                     {CPT.ENV_ITERATIONS: valeur}):
                    self._refus("PARAMS_INVALIDE", CPT.ComptesStore)
        for valeur in ("", "   "):
            with self.subTest(valeur=valeur):
                with mock.patch.dict(os.environ,
                                     {CPT.ENV_ITERATIONS: valeur}):
                    # Chaîne blanche traitée comme absente.
                    self.assertEqual(CPT.ComptesStore().iterations,
                                     CPT.ITERATIONS)
        for valeur in (0, -1, True, 1.5, "10000"):
            with self.subTest(arg=valeur):
                self._refus("PARAMS_INVALIDE", CPT.ComptesStore,
                            iterations=valeur)

    # -- 5) compte inactif refusé, aucune mise à niveau ---------------------
    def test_05_compte_inactif_refuse_sans_mise_a_niveau(self) -> None:
        cree = self._compte_historique("inactif")
        ancien = CPT.ComptesStore(chemin=self.chemin,
                                  iterations=CPT.ITERATIONS_HISTORIQUE)
        ancien.revoquer("inactif")
        avant_texte = self.chemin.read_text(encoding="utf-8")
        avant = self._ivre()["comptes"][0]
        st = CPT.ComptesStore(chemin=self.chemin)
        self.assertFalse(st.verifier_jeton(cree["jeton"]))
        self._refus("JETON_INVALIDE", st.authentifier, cree["jeton"])
        self.assertEqual(self.chemin.read_text(encoding="utf-8"), avant_texte,
                         "un compte révoqué ne doit pas être réécrit")
        apres = self._ivre()["comptes"][0]
        self.assertEqual(apres["iterations"], 10_000)
        self.assertEqual(apres["sel"], avant["sel"])
        self.assertEqual(apres["empreinte_jeton"], avant["empreinte_jeton"])

    # -- 6) format inchangé et fichiers corrompus refusés -------------------
    def test_06_format_inchange_et_fichier_corrompu(self) -> None:
        st = CPT.ComptesStore(chemin=self.chemin)
        cree = st.creer("alice", role="admin")
        data = self._ivre()
        self.assertEqual(data["schema"], "drave.comptes")
        self.assertEqual(data["version"], 1)
        self.assertEqual(set(data), {"schema", "version", "comptes"})
        self.assertEqual(set(data["comptes"][0]), CLES_COMPTE)
        for contenu in (
            "{pas du json",
            '{"schema":"drave.comptes","version":2,"comptes":[]}',
            '{"schema":"drave.comptes","version":1,"comptes":'
            '[{"nom":"x","role":"lecteur","permissions":[],"actif":true,'
            '"sel":"00","empreinte_jeton":"00","cree":1,"modifie":1,'
            '"iterations":0}]}',
        ):
            with self.subTest(contenu=contenu[:32]):
                f = self.dossier / "corrompu.json"
                f.write_text(contenu, encoding="utf-8")
                self._refus("COMPTES_ILLISIBLES", CPT.ComptesStore, chemin=f)
                self._refus("COMPTES_ILLISIBLES", CPT.ComptesStore,
                            chemin=f, iterations=10_000)
                self.assertEqual(f.read_text(encoding="utf-8"), contenu)
        # Corruption après ouverture : l'authentification refuse sans réécrire.
        self.chemin.write_text("{corrompu", encoding="utf-8")
        self._refus("COMPTES_ILLISIBLES", st.authentifier, cree["jeton"])
        self.assertEqual(self.chemin.read_text(encoding="utf-8"), "{corrompu")
        self.assertEqual(stat.S_IMODE(self.chemin.stat().st_mode), 0o600)

    # -- 7) coût PBKDF2 mesuré (défaut >= 50k et >= 2,5x l'historique) -------
    def test_07_cout_pbkdf2_mesure(self) -> None:
        sel = os.urandom(CPT.TAILLE_SEL)
        jeton = "mesure-timing-jeton"
        self.assertGreaterEqual(CPT.ITERATIONS, 50_000)
        self.assertGreater(CPT.ITERATIONS, CPT.ITERATIONS_HISTORIQUE)

        def _mediane(iterations: int) -> float:
            temps = []
            for _ in range(3):
                t0 = time.perf_counter()
                CPT._hacher(jeton, sel, iterations)
                temps.append(time.perf_counter() - t0)
            temps.sort()
            return temps[1]

        t_hist = _mediane(CPT.ITERATIONS_HISTORIQUE)
        t_def = _mediane(CPT.ITERATIONS)
        self.assertGreater(t_hist, 0.0)
        # Coût par défaut de l'ordre de quelques ms à dizaines de ms.
        self.assertGreaterEqual(t_def, 0.002,
                                f"défaut trop rapide : {t_def * 1000:.2f} ms")
        self.assertGreaterEqual(
            t_def / t_hist, 2.5,
            f"ratio attendu >= 2,5 (5x théorique), mesuré {t_def / t_hist:.2f} "
            f"(hist={t_hist * 1000:.2f} ms, def={t_def * 1000:.2f} ms)")
        self.assertNotEqual(
            CPT._hacher(jeton, sel, CPT.ITERATIONS),
            CPT._hacher(jeton, sel, CPT.ITERATIONS_HISTORIQUE))


if __name__ == "__main__":
    unittest.main(verbosity=2)
