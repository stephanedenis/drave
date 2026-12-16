#!/usr/bin/env python3
"""test_artefacts_socle.py — A206 : artefacts et permissions du socle persisté.

Vérifie, via le routeur `commandes` et en répertoire temporaire, les fichiers laissés par :
1. `socle.enregistrer` : JSONL du socle en 0600, verrou `.lock` créé uniquement par la
   mutation verrouillée et en 0600, aucun sidecar ni résidu `.tmp.*` ;
2. `promotion.promouvoir` : JSONL, sidecar `socle.jsonl.dico.json` et `.lock` en 0600,
   aucun résidu `.tmp.*`, y compris après une seconde promotion vers un autre token ;
3. `C.configurer(socle_path=...)` vers un autre répertoire : l'ancien répertoire n'est rien
   modifié et son sidecar n'est pas lu ; `configurer(socle_path="", reinitialiser_store=True)`
   ne crée aucun fichier dans le cwd ;
4. le refus d'une promotion sans fait valide : instantané complet (noms/octets/modes) du
   répertoire inchangé avant/après ;
5. le contrôle négatif d'un sidecar corrompu : aucun `.tmp.*` résiduel et aucun mode
   différent de 0600 après l'échec.
"""
from __future__ import annotations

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
from tools.interfaces import commandes as C  # noqa: E402

TEXTES_DRAGON = (
    "Le dragon dort.",
    "Le dragon mange.",
    "Le dragon sur le toit.",
)
TEXTES_RENARD = (
    "Le renard dort.",
    "Le renard mange.",
    "Le renard sur le toit.",
)
FAIT = {"porte": True, "controle_negatif": "vérifié en porte locale"}


def _requete(commande: str, **params: object) -> dict:
    """Exécute une commande via le routeur unique du programme I."""
    return C.executer({"commande": commande, "params": params})


def _enregistrer(textes: tuple[str, ...]) -> None:
    """Enregistre des textes par le routeur sous le dictionnaire actif."""
    for texte in textes:
        rep = _requete("socle.enregistrer", texte=texte)
        if rep.get("statut") != "ok":
            raise AssertionError(f"enregistrement impossible pour {texte!r} : {rep}")


def _promouvoir(textes: tuple[str, ...], ecart: str, fait: dict | None = None) -> dict:
    """Demande une promotion par le routeur."""
    return _requete(
        "promotion.promouvoir",
        textes=list(textes),
        ecart=ecart,
        fait=dict(FAIT if fait is None else fait),
    )


def _instantane(dossier: pathlib.Path) -> dict[str, tuple[int, bytes | None]]:
    """Ensemble des fichiers d'un répertoire : nom -> (mode, octets)."""
    etat: dict[str, tuple[int, bytes | None]] = {}
    for p in sorted(dossier.iterdir()):
        st = p.lstat()
        contenu = p.read_bytes() if stat.S_ISREG(st.st_mode) else None
        etat[p.name] = (stat.S_IMODE(st.st_mode), contenu)
    return etat


def _residus_tmp(dossier: pathlib.Path) -> list[str]:
    """Noms des fichiers temporaires résiduels (`.tmp.*` ou `.tmp.*.`)."""
    return sorted(p.name for p in dossier.iterdir()
                  if ".tmp" in p.name or p.name.startswith(".tmp"))


def _mode_0600(dossier: pathlib.Path, noms: tuple[str, ...] | list[str]) -> None:
    """Contrôle que chaque fichier attendu existe et est exactement en 0600."""
    for nom in noms:
        p = dossier / nom
        if not p.is_file():
            raise AssertionError(
                f"scénario=artefacts du socle : fichier attendu {nom!r} absent ; "
                f"présents={sorted(x.name for x in dossier.iterdir())}")
        mode = stat.S_IMODE(p.stat().st_mode)
        if mode != 0o600:
            raise AssertionError(
                f"scénario=artefacts du socle, fichier {nom!r} : attendu 0600, "
                f"obtenu {oct(mode)}")


class TestArtefactsSocle(unittest.TestCase):
    """Artefacts et permissions des mutations persistées du socle."""

    def setUp(self) -> None:
        C.configurer(socle_path="", reinitialiser_store=True)

    def tearDown(self) -> None:
        C.configurer(socle_path="", reinitialiser_store=True)

    def test_01_enregistrer_jsonl_et_verrou_0600(self) -> None:
        """Après enregistrer : JSONL et .lock en 0600, pas de sidecar ni de .tmp.*."""
        with tempfile.TemporaryDirectory() as tmp:
            dossier = pathlib.Path(tmp)
            chemin = dossier / "socle.jsonl"
            C.configurer(socle_path=str(chemin), reinitialiser_store=True)

            # Une lecture seule ne crée ni JSONL, ni .lock, ni sidecar.
            rep_version = _requete("socle.version")
            self.assertEqual(rep_version["statut"], "ok", rep_version)
            self.assertEqual(_instantane(dossier), {},
                             f"scénario=lecture seule : attendu aucun fichier, "
                             f"obtenu {_instantane(dossier)}")

            # La mutation verrouillée crée le JSONL 0600 et son .lock 0600.
            rep = _requete("socle.enregistrer", texte=TEXTES_DRAGON[0])
            self.assertEqual(rep["statut"], "ok", rep)
            noms = sorted(p.name for p in dossier.iterdir())
            self.assertEqual(noms, ["socle.jsonl", "socle.jsonl.lock"],
                             f"scénario=après enregistrer : attendu JSONL + .lock, "
                             f"obtenu {noms}")
            _mode_0600(dossier, noms)
            self.assertFalse((dossier / "socle.jsonl.dico.json").exists(),
                             "scénario=après enregistrer : aucun sidecar attendu")
            self.assertEqual(_residus_tmp(dossier), [],
                             f"scénario=après enregistrer : attendu aucun .tmp.*, "
                             f"obtenu {_residus_tmp(dossier)}")
            self.assertTrue(chemin.read_bytes(),
                            "scénario=après enregistrer : JSONL vide")

    def test_02_promotions_successives_artefacts_0600(self) -> None:
        """Deux promotions : JSONL, sidecar et .lock en 0600, aucun .tmp.* résiduel."""
        with tempfile.TemporaryDirectory() as tmp:
            dossier = pathlib.Path(tmp)
            chemin = dossier / "socle.jsonl"
            C.configurer(socle_path=str(chemin), reinitialiser_store=True)
            _enregistrer(TEXTES_DRAGON)

            rep1 = _promouvoir(TEXTES_DRAGON, "dragon")
            self.assertEqual(rep1["statut"], "ok", rep1)
            self.assertTrue(rep1["resultat"]["ok"])
            noms1 = ["socle.jsonl", "socle.jsonl.dico.json", "socle.jsonl.lock"]
            self.assertEqual(sorted(p.name for p in dossier.iterdir()), noms1,
                             f"scénario=promotion dragon : attendu {noms1}, "
                             f"obtenu {sorted(p.name for p in dossier.iterdir())}")
            _mode_0600(dossier, noms1)
            self.assertEqual(_residus_tmp(dossier), [],
                             f"scénario=promotion dragon : attendu aucun .tmp.*, "
                             f"obtenu {_residus_tmp(dossier)}")

            # Seconde promotion vers un autre token : mêmes garanties, aucun résidu.
            rep2 = _promouvoir(TEXTES_RENARD, "renard")
            self.assertEqual(rep2["statut"], "ok", rep2)
            self.assertTrue(rep2["resultat"]["ok"])
            noms2 = sorted(p.name for p in dossier.iterdir())
            self.assertEqual(noms2, noms1,
                             f"scénario=seconde promotion : attendu {noms1}, "
                             f"obtenu {noms2}")
            _mode_0600(dossier, noms2)
            self.assertEqual(_residus_tmp(dossier), [],
                             f"scénario=seconde promotion : attendu aucun .tmp.*, "
                             f"obtenu {_residus_tmp(dossier)}")

            sidecar = dossier / "socle.jsonl.dico.json"
            self.assertEqual(stat.S_IMODE(sidecar.stat().st_mode), 0o600)
            dico = S.charger_dictionnaire(sidecar)
            contenus = dico["nipada"]["contenus"]
            self.assertIn("dragon", contenus)
            self.assertIn("renard", contenus)
            lignes = chemin.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lignes), len(TEXTES_DRAGON) + len(TEXTES_RENARD),
                             f"scénario=seconde promotion : attendu 6 lignes JSONL, "
                             f"obtenu {len(lignes)}")

    def test_03_autre_repertoire_sans_ecriture_ni_lecture_ancien_sidecar(self) -> None:
        """Configurer un autre répertoire n'écrit rien dans l'ancien et ignore son sidecar."""
        with tempfile.TemporaryDirectory() as tmp_a, \
                tempfile.TemporaryDirectory() as tmp_b:
            dossier_a = pathlib.Path(tmp_a)
            chemin_a = dossier_a / "socle.jsonl"
            C.configurer(socle_path=str(chemin_a), reinitialiser_store=True)
            _enregistrer(TEXTES_DRAGON)
            rep = _promouvoir(TEXTES_DRAGON, "dragon")
            self.assertEqual(rep["statut"], "ok", rep)
            self.assertTrue((dossier_a / "socle.jsonl.dico.json").exists())
            avant_a = _instantane(dossier_a)

            dossier_b = pathlib.Path(tmp_b)
            chemin_b = dossier_b / "socle.jsonl"
            C.configurer(socle_path=str(chemin_b), reinitialiser_store=True)

            # Le sidecar D1 de tmp_a n'est pas lu : le dictionnaire actif reste D0.
            d0 = S.version_dictionnaire(S.Socle().dictionnaire)
            rep_version = _requete("socle.version")
            self.assertEqual(rep_version["statut"], "ok", rep_version)
            self.assertEqual(rep_version["resultat"]["version_dictionnaire"], d0,
                             f"scénario=autre répertoire : le sidecar de l'ancien "
                             f"répertoire ne doit pas être lu ; obtenu "
                             f"{rep_version['resultat']}")
            self.assertEqual(_instantane(dossier_a), avant_a,
                             "scénario=autre répertoire (lecture) : l'ancien "
                             "répertoire ne doit pas être modifié")

            # Une mutation dans tmp_b écrit uniquement dans tmp_b (D0, dragon en patch).
            rep_enr = _requete("socle.enregistrer", texte="Le dragon dort.")
            self.assertEqual(rep_enr["statut"], "ok", rep_enr)
            self.assertEqual(rep_enr["resultat"]["patchs"], 1,
                             f"scénario=autre répertoire : dragon doit être un patch "
                             f"sous D0 ; obtenu {rep_enr['resultat'].get('patchs')}")
            self.assertEqual(_instantane(dossier_a), avant_a,
                             "scénario=autre répertoire (écriture) : l'ancien "
                             "répertoire ne doit pas être modifié")
            noms_b = sorted(p.name for p in dossier_b.iterdir())
            self.assertEqual(noms_b, ["socle.jsonl", "socle.jsonl.lock"],
                             f"scénario=autre répertoire : attendu JSONL + .lock, "
                             f"obtenu {noms_b}")
            _mode_0600(dossier_b, noms_b)
            self.assertEqual(_residus_tmp(dossier_b), [],
                             f"scénario=autre répertoire : attendu aucun .tmp.*, "
                             f"obtenu {_residus_tmp(dossier_b)}")

    def test_04_configurer_vide_ne_cree_rien_dans_cwd(self) -> None:
        """configurer(socle_path="", reinitialiser_store=True) ne crée rien dans le cwd."""
        with tempfile.TemporaryDirectory() as tmp_socle, \
                tempfile.TemporaryDirectory() as tmp_cwd:
            C.configurer(socle_path=str(pathlib.Path(tmp_socle) / "socle.jsonl"),
                         reinitialiser_store=True)
            ancien_cwd = os.getcwd()
            os.chdir(tmp_cwd)
            try:
                C.configurer(socle_path="", reinitialiser_store=True)
                self.assertIsNone(C._SOCLE_PATH)
                self.assertIsNone(C._chemin_dictionnaire_actif())
                self.assertEqual(_instantane(pathlib.Path(tmp_cwd)), {},
                                 "scénario=configurer vide : le cwd doit rester vide")

                rep_enr = _requete("socle.enregistrer", texte=TEXTES_DRAGON[0])
                self.assertEqual(rep_enr["statut"], "ok", rep_enr)
                rep_pro = _promouvoir(TEXTES_DRAGON, "dragon")
                self.assertEqual(rep_pro["statut"], "ok", rep_pro)

                self.assertEqual(_instantane(pathlib.Path(tmp_cwd)), {},
                                 "scénario=configurer vide + commandes : attendu "
                                 "aucun fichier dans le cwd, obtenu "
                                 f"{_instantane(pathlib.Path(tmp_cwd))}")
                self.assertEqual(_instantane(pathlib.Path(tmp_socle)), {},
                                 "scénario=configurer vide : aucun fichier dans "
                                 "l'ancien répertoire non plus")
            finally:
                os.chdir(ancien_cwd)

    def test_05_refus_promotion_sans_fait_valide_aucune_ecriture(self) -> None:
        """Une promotion sans fait valide ne modifie ni ne crée aucun fichier."""
        with tempfile.TemporaryDirectory() as tmp:
            dossier = pathlib.Path(tmp)
            chemin = dossier / "socle.jsonl"
            C.configurer(socle_path=str(chemin), reinitialiser_store=True)
            _enregistrer(TEXTES_DRAGON)
            avant = _instantane(dossier)

            for libelle, fait in (("vide", {}),
                                  ("sans_controle", {"porte": True}),
                                  ("porte_fausse", {"porte": False,
                                                    "controle_negatif": "x"})):
                with self.subTest(fait=libelle):
                    rep = _promouvoir(TEXTES_DRAGON, "dragon", fait=fait)
                    self.assertEqual(rep["statut"], "refus", rep)
                    self.assertEqual(rep["refus"]["code"], "FAIT_INSUFFISANT", rep)
                    apres = _instantane(dossier)
                    self.assertEqual(
                        apres, avant,
                        f"scénario=refus promotion ({libelle}) : attendu aucune "
                        f"écriture (noms/octets/modes inchangés), avant="
                        f"{sorted(avant)}, après={sorted(apres)}")
                    self.assertEqual(_residus_tmp(dossier), [],
                                     f"scénario=refus promotion ({libelle}) : "
                                     f"attendu aucun .tmp.*, obtenu "
                                     f"{_residus_tmp(dossier)}")
                    _mode_0600(dossier, sorted(avant))

    def test_06_controle_negatif_sidecar_corrompu_sans_residu(self) -> None:
        """Après un sidecar corrompu : refus nommé, aucun .tmp.*, tout en 0600."""
        with tempfile.TemporaryDirectory() as tmp:
            dossier = pathlib.Path(tmp)
            chemin = dossier / "socle.jsonl"
            sidecar = dossier / "socle.jsonl.dico.json"
            C.configurer(socle_path=str(chemin), reinitialiser_store=True)
            _enregistrer(TEXTES_DRAGON)
            rep = _promouvoir(TEXTES_DRAGON, "dragon")
            self.assertEqual(rep["statut"], "ok", rep)

            sidecar.write_text("{", encoding="utf-8")
            os.chmod(sidecar, 0o600)
            avant = _instantane(dossier)

            rep_enr = _requete("socle.enregistrer", texte="Le chat dort.")
            self.assertEqual(rep_enr["statut"], "refus", rep_enr)
            self.assertEqual(rep_enr["refus"]["code"], "DICTIONNAIRE_ACTIF_INVALIDE")

            rep_pro = _promouvoir(TEXTES_RENARD, "renard")
            self.assertEqual(rep_pro["statut"], "refus", rep_pro)
            self.assertEqual(rep_pro["refus"]["code"], "DICTIONNAIRE_ACTIF_INVALIDE")

            apres = _instantane(dossier)
            self.assertEqual(
                apres, avant,
                "scénario=sidecar corrompu : attendu aucun changement du "
                f"répertoire, avant={sorted(avant)}, après={sorted(apres)}")
            self.assertEqual(_residus_tmp(dossier), [],
                             f"scénario=sidecar corrompu : attendu aucun .tmp.*, "
                             f"obtenu {_residus_tmp(dossier)}")
            _mode_0600(dossier, sorted(avant))


if __name__ == "__main__":
    unittest.main()
