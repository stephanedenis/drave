#!/usr/bin/env python3
"""test_socle_sidecar.py — A132 : bords du sidecar de dictionnaire actif (A123).

Le routeur `commandes` persiste le dictionnaire promu dans un fichier sidecar
`<socle>.dico.json` (mode 0600) à côté du JSONL du socle. Ces tests vérifient, en
répertoire temporaire et sans dépendance réseau :

1. sans `_SOCLE_PATH`, aucun sidecar n'est lu ni écrit et la promotion reste en mémoire ;
2. avec `_SOCLE_PATH`, une promotion de `dragon` crée un sidecar 0600 valide (D1), lu par
   `_socle()` et `socle.version`, puis refuse la re-promotion (`DEJA_PRESENT`) et le
   décodage des anciens objets D0 (`VERSION_DICTIONNAIRE`) ;
3. un sidecar corrompu (JSON invalide, dictionnaire invalide, vide) est REFUSÉ nommément
   (`DICTIONNAIRE_ACTIF_INVALIDE`) : pas de repli silencieux sur D0 (A146) ;
4. un JSONL absent ou porteur d'objets D0 avec sidecar D1 se charge sans crash, rend D1,
   `socle.lire` reste ok pour un id D0 et `socle.decoder` refuse `VERSION_DICTIONNAIRE` ;
5. `C.configurer(socle_path="", reinitialiser_store=True)` nettoie l'état global et un
   sidecar présent dans un autre répertoire n'est pas lu.
"""
from __future__ import annotations

import json
import os
import pathlib
import stat
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import socle as S  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402

# Trois contenus porteurs de `dragon` et un contenu porteur de `à` (patch unique).
TEXTES = (
    "Le dragon dort.",
    "Le dragon mange.",
    "Le dragon sur le toit.",
    "Le chat à Paris.",
)
FAIT = {"porte": True, "controle_negatif": "vérifié en porte locale"}


def _requete(commande: str, **params: object) -> dict:
    """Exécute une commande via le routeur unique du programme I."""
    return C.executer({"commande": commande, "params": params})


def _enregistrer_d0(textes: tuple[str, ...]) -> dict[str, dict]:
    """Enregistre des textes sous le dictionnaire D0 par le routeur ; rend les objets."""
    objets: dict[str, dict] = {}
    for texte in textes:
        rep = _requete("socle.enregistrer", texte=texte)
        if rep.get("statut") != "ok":
            raise AssertionError(f"enregistrement impossible pour {texte!r} : {rep}")
        objets[texte] = rep["resultat"]["objet"]
    return objets


def _promouvoir_dragon() -> dict:
    """Demande la promotion de `dragon` par le routeur."""
    return _requete(
        "promotion.promouvoir",
        textes=list(TEXTES),
        ecart="dragon",
        fait=dict(FAIT),
    )


class TestSidecarDictionnaireActif(unittest.TestCase):
    """Bords du sidecar de dictionnaire actif A123 via le routeur `commandes`."""

    def setUp(self) -> None:
        # Neutralise tout DRAVE_SOCLE hérité de l'environnement et repart d'un store neuf.
        C.configurer(socle_path="", reinitialiser_store=True)

    def tearDown(self) -> None:
        C.configurer(socle_path="", reinitialiser_store=True)

    # -- 1) sans _SOCLE_PATH ---------------------------------------------------
    def test_01_sans_socle_path_aucun_sidecar(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dossier = pathlib.Path(tmp)
            self.assertIsNone(C._chemin_dictionnaire_actif())
            self.assertIsNone(C._lire_dictionnaire_actif())
            dico_d0 = S.Socle().dictionnaire
            self.assertIsNone(C._ecrire_dictionnaire_actif(dico_d0))
            self.assertEqual(list(dossier.iterdir()), [])

            socle_defaut = C._socle()
            self.assertIsInstance(socle_defaut, S.Socle)
            self.assertIsNone(socle_defaut.chemin)
            self.assertEqual(socle_defaut.dictionnaire["nom"], "socle-v1")
            self.assertEqual(socle_defaut.version, S.version_dictionnaire(dico_d0))

            rep = _promouvoir_dragon()
            self.assertEqual(rep["statut"], "ok", rep)
            self.assertTrue(rep["resultat"]["ok"])
            self.assertEqual(rep["resultat"]["patchs_apres"], 1)
            self.assertEqual(rep["resultat"]["patchs_resorbes"], 3)
            self.assertEqual(list(dossier.iterdir()), [])
            self.assertIsNone(C._chemin_dictionnaire_actif())

    # -- 2) avec _SOCLE_PATH : promotion D1 et sidecar 0600 --------------------
    def test_02_promotion_avec_sidecar_d1(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            C.configurer(socle_path=str(chemin))

            d0 = S.version_dictionnaire(S.Socle().dictionnaire)
            objets_d0 = _enregistrer_d0(TEXTES)
            self.assertTrue(chemin.exists())
            self.assertFalse(sidecar.exists())
            self.assertEqual(
                C._chemin_dictionnaire_actif(),
                sidecar,
            )

            rep = _promouvoir_dragon()
            self.assertEqual(rep["statut"], "ok", rep)
            self.assertTrue(rep["resultat"]["ok"])
            self.assertTrue(sidecar.exists())
            self.assertEqual(stat.S_IMODE(os.stat(sidecar).st_mode), 0o600)

            d1_attendu = rep["resultat"]["dictionnaire"]
            d1_lu = json.loads(sidecar.read_text(encoding="utf-8"))
            self.assertEqual(S.valide_dictionnaire(d1_lu), d1_lu)
            self.assertEqual(d1_lu, d1_attendu)
            self.assertIn("dragon", d1_lu["nipada"]["contenus"])
            d1 = S.version_dictionnaire(d1_lu)
            self.assertEqual(d1, rep["resultat"]["dictionnaire_apres"]["version"])
            self.assertNotEqual(d1, d0)

            self.assertEqual(C._lire_dictionnaire_actif(), d1_lu)
            socle = C._socle()
            self.assertEqual(socle.version, d1)
            self.assertEqual(socle.dictionnaire, d1_lu)
            self.assertEqual(socle.chemin, chemin)

            rep_version = _requete("socle.version")
            self.assertEqual(rep_version["statut"], "ok", rep_version)
            self.assertEqual(rep_version["resultat"]["version_dictionnaire"], d1)

            avant_repromo = sidecar.read_text(encoding="utf-8")
            rep_re = _promouvoir_dragon()
            self.assertEqual(rep_re["statut"], "refus")
            self.assertFalse(rep_re["resultat"]["ok"])
            self.assertEqual(rep_re["refus"]["code"], "DEJA_PRESENT")
            self.assertEqual(sidecar.read_text(encoding="utf-8"), avant_repromo)

            ancien = objets_d0[TEXTES[0]]
            rep_dec = _requete("socle.decoder", objet=ancien)
            self.assertEqual(rep_dec["statut"], "refus")
            self.assertEqual(rep_dec["refus"]["code"], "VERSION_DICTIONNAIRE")

    # -- 3) sidecar corrompu : repli silencieux sur D0 -------------------------
    def test_03_sidecar_corrompu_refuse(self) -> None:
        """A146 : un sidecar corrompu est refusé nommément, pas de repli silencieux D0."""
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            C.configurer(socle_path=str(chemin))
            objets_d0 = _enregistrer_d0(TEXTES)
            rep = _promouvoir_dragon()
            self.assertEqual(rep["statut"], "ok", rep)
            d1 = rep["resultat"]["dictionnaire_apres"]["version"]
            d0 = S.version_dictionnaire(S.Socle().dictionnaire)
            self.assertNotEqual(d1, d0)

            cas_corrompus = (
                ("json_invalide", "{"),
                ("dictionnaire_invalide", json.dumps({"schema": "drave.dictionnaire"})),
                ("vide", ""),
            )
            for libelle, contenu in cas_corrompus:
                with self.subTest(sidecar=libelle):
                    sidecar.write_text(contenu, encoding="utf-8")
                    with self.assertRaises(Refus) as ctx:
                        C._lire_dictionnaire_actif()
                    self.assertEqual(ctx.exception.code, "DICTIONNAIRE_ACTIF_INVALIDE")
                    with self.assertRaises(Refus):
                        C._socle()
                    rep_version = _requete("socle.version")
                    self.assertEqual(rep_version["statut"], "refus", rep_version)
                    self.assertEqual(rep_version["refus"]["code"],
                                     "DICTIONNAIRE_ACTIF_INVALIDE")
                    rep_dec = _requete("socle.decoder", objet=objets_d0[TEXTES[0]])
                    self.assertEqual(rep_dec["statut"], "refus", rep_dec)
                    self.assertEqual(rep_dec["refus"]["code"],
                                     "DICTIONNAIRE_ACTIF_INVALIDE")
                    # le sidecar corrompu n'est pas réparé silencieusement
                    self.assertEqual(sidecar.read_text(encoding="utf-8"), contenu)

    # -- 4) JSONL absent ou objets D0 avec sidecar D1 --------------------------
    def test_04_jsonl_absent_et_objets_d0_avec_sidecar_d1(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            C.configurer(socle_path=str(chemin))
            objets_d0 = _enregistrer_d0(TEXTES)
            id_d0 = objets_d0[TEXTES[0]]["id"]
            self.assertEqual(len(chemin.read_text(encoding="utf-8").splitlines()),
                             len(TEXTES))
            rep = _promouvoir_dragon()
            self.assertEqual(rep["statut"], "ok", rep)
            d1 = rep["resultat"]["dictionnaire_apres"]["version"]
            self.assertTrue(sidecar.exists())
            # A177 : le JSONL est réécrit atomiquement avec les objets ré-encodés sous D1.
            lignes = chemin.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lignes), len(TEXTES))
            socle = C._socle()
            self.assertEqual(socle.version, d1)
            self.assertEqual(len(socle.objets()), len(TEXTES))
            textes_decodes = set()
            for o in socle.objets():
                d = socle.decoder(o["id"])
                self.assertTrue(d["ok"], (o["id"], d))
                textes_decodes.add(d["texte"])
            self.assertEqual(textes_decodes, set(TEXTES))
            # l'ancien id D0 (objets avec patch ré-encodés) n'est plus dans le JSONL
            r_lire = _requete("socle.lire", id=id_d0)
            self.assertEqual(r_lire["statut"], "refus", r_lire)
            self.assertEqual(r_lire["refus"]["code"], "OBJET_INCONNU")
            # un objet D0 fourni explicitement est refusé par le dictionnaire actif D1
            r_dec = _requete("socle.decoder", objet=objets_d0[TEXTES[0]])
            self.assertEqual(r_dec["statut"], "refus")
            self.assertEqual(r_dec["refus"]["code"], "VERSION_DICTIONNAIRE")
            r_version = _requete("socle.version")
            self.assertEqual(r_version["statut"], "ok", r_version)
            self.assertEqual(r_version["resultat"]["version_dictionnaire"], d1)

            # JSONL absent, sidecar D1 toujours présent : chargement vide sans crash.
            chemin.unlink()
            socle_vide = C._socle()
            self.assertEqual(socle_vide.version, d1)
            self.assertEqual(socle_vide.objets(), [])
            self.assertTrue(sidecar.exists())
            r_version_vide = _requete("socle.version")
            self.assertEqual(r_version_vide["statut"], "ok", r_version_vide)
            self.assertEqual(r_version_vide["resultat"]["version_dictionnaire"], d1)

    # -- 5) configurer nettoie l'état global ; autre répertoire ignoré ---------
    def test_05_configurer_reinitialise_et_autre_repertoire(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_a, \
                tempfile.TemporaryDirectory() as tmp_b:
            chemin_a = pathlib.Path(tmp_a) / "socle.jsonl"
            sidecar_a = pathlib.Path(str(chemin_a) + ".dico.json")
            C.configurer(socle_path=str(chemin_a))
            _enregistrer_d0(TEXTES)
            rep = _promouvoir_dragon()
            self.assertEqual(rep["statut"], "ok", rep)
            self.assertTrue(sidecar_a.exists())
            self.assertIn("dragon", json.loads(
                sidecar_a.read_text(encoding="utf-8"))["nipada"]["contenus"])

            C.configurer(socle_path="", reinitialiser_store=True)
            self.assertIsNone(C._SOCLE_PATH)
            self.assertIsNone(C._chemin_dictionnaire_actif())
            self.assertIsNone(C._lire_dictionnaire_actif())
            socle_defaut = C._socle()
            self.assertIsNone(socle_defaut.chemin)
            self.assertEqual(socle_defaut.dictionnaire["nom"], "socle-v1")
            self.assertEqual(socle_defaut.version,
                             S.version_dictionnaire(S.Socle().dictionnaire))
            self.assertTrue(sidecar_a.exists())

            # Sidecar D1 dans tmp_a, mais _SOCLE_PATH pointe dans tmp_b : rien n'est lu.
            chemin_b = pathlib.Path(tmp_b) / "socle.jsonl"
            sidecar_b = pathlib.Path(str(chemin_b) + ".dico.json")
            C.configurer(socle_path=str(chemin_b))
            self.assertEqual(C._chemin_dictionnaire_actif(), sidecar_b)
            self.assertNotEqual(C._chemin_dictionnaire_actif(), sidecar_a)
            self.assertIsNone(C._lire_dictionnaire_actif())
            socle_b = C._socle()
            self.assertEqual(socle_b.version, S.version_dictionnaire(S.Socle().dictionnaire))
            self.assertEqual(socle_b.dictionnaire["nom"], "socle-v1")
            self.assertFalse(sidecar_b.exists())
            self.assertTrue(sidecar_a.exists())


if __name__ == "__main__":
    unittest.main()
