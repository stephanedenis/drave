#!/usr/bin/env python3
"""test_boucle_verification.py — C6b : boucle proposer → qualifier → exécuter → auditer → rejouer.

Vérifie la barrière de sûreté (aucune exécution sans qualification scellée), les refus nommés,
l'exécution via `Executeur` sur les 12 actions / 3 surfaces / 3 capacités, l'audit empreinté,
le rejeu identique/altéré et le proposeur « neural » factice à confiance faible.
"""
from __future__ import annotations

import base64
import copy
import json
import os
import pathlib
import stat
import sys
import tempfile
import unittest
from unittest import mock

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import boucle_verification as BV  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402

from cryptography.hazmat.primitives import serialization  # noqa: E402
from cryptography.hazmat.primitives.asymmetric.ed25519 import (  # noqa: E402
    Ed25519PrivateKey,
)

SURFACES = ("commande-console", "requete-http", "evenement-ui")
CAPACITES = {"morpion.jouer", "maths.calculer", "traduction.traduire"}


def _code(r: dict) -> str | None:
    refus = r.get("refus")
    return refus.get("code") if isinstance(refus, dict) else None


class TestBoucleVerification(unittest.TestCase):
    def setUp(self):
        self.specs = list(A._actions_mesure())

    def test_proposition_sans_execution(self):
        ex = E.Executeur()
        b = BV.BoucleVerification(executeur=ex)
        prop = b.proposer("jouer case:0", "commande-console")
        self.assertIs(prop.get("ok"), True, prop)
        self.assertIsInstance(prop.get("empreinte"), str)
        self.assertEqual(len(prop["empreinte"]), 64)
        # la proposition seule ne doit rien avoir déclenché dans l'exécuteur
        self.assertEqual(ex.audit()["journal"], [])
        audit = b.auditer()
        self.assertEqual(audit["evenements"], 1)
        self.assertEqual(audit["journal"][0]["type"], "proposition")
        self.assertEqual(len(audit["empreinte"]), 64)
        # exécuter la proposition brute est refusé et n'atteint pas l'exécuteur
        etat = {"jeu": "morpion", "nature": "etat",
                "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"}}
        r = b.executer(prop, etat)
        self.assertIs(r.get("ok"), False)
        self.assertEqual(_code(r), "NON_QUALIFIEE")
        self.assertEqual(ex.audit()["journal"], [])

    def test_qualification_acceptee_et_refus_nommes(self):
        n = BV.BoucleVerification()
        cas = [
            ("ACTION_INCONNUE",
             n.proposer_depuis_neutre({"verbe": "voler", "cible": "case:0",
                                       "domaine": "morpion"}),
             ["partie.jouer"]),
            ("PARAMS_INVALIDE",
             n.proposer_depuis_neutre({"verbe": "traduire", "cible": "texte",
                                       "domaine": "traduction",
                                       "parametres": {"de": "fr", "vers": "en",
                                                      "texte": "x", "mode": "magique"}}),
             ["traduction.traduire"]),
            ("PARAMS_INVALIDE",
             n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:99",
                                       "domaine": "morpion"}),
             ["partie.jouer"]),
            ("HORS_DOMAINE",
             n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:0",
                                       "domaine": "banque",
                                       "capacite": "morpion.jouer"}),
             ["partie.jouer"]),
            ("PERMISSION_REFUSEE",
             n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:0",
                                       "domaine": "morpion", "confiance": 0.9}),
             []),
        ]
        for code_attendu, prop, perms in cas:
            with self.subTest(code=code_attendu):
                v = n.qualifier(prop, perms)
                self.assertIs(v.get("acceptee"), False, v)
                self.assertIsNone(v.get("jeton"))
                self.assertEqual(_code(v), code_attendu, v)

        # domaine restreint : la boucle n'accepte que morpion
        b_res = BV.BoucleVerification(domaines_autorises={"morpion"})
        p_math = b_res.proposer(A._surfaces(self.specs[4])["commande-console"],
                                "commande-console")
        with self.subTest(code="HORS_DOMAINE"):
            v = b_res.qualifier(p_math, ["maths.calculer"])
            self.assertIs(v.get("acceptee"), False, v)
            self.assertIsNone(v.get("jeton"))
            self.assertEqual(_code(v), "HORS_DOMAINE", v)

        # acceptée : jeton scellé, empreinte et capacité cohérentes
        b = BV.BoucleVerification()
        p = b.proposer("jouer case:0", "commande-console")
        v = b.qualifier(p, ["partie.jouer"])
        self.assertIs(v.get("acceptee"), True, v)
        self.assertIsInstance(v.get("jeton"), str)
        self.assertEqual(len(v["jeton"]), 64)
        self.assertEqual(v["capacite"], "morpion.jouer")
        self.assertEqual(v["proposition_empreinte"],
                         v["proposition"]["empreinte"])

    def test_barriere_non_qualifiee_et_alteree_jamais_executee(self):
        etat = {"jeu": "morpion", "nature": "etat",
                "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"}}
        ex = E.Executeur()
        b = BV.BoucleVerification(executeur=ex)
        p = b.proposer("jouer case:0", "commande-console")
        v_ok = b.qualifier(p, ["partie.jouer"])
        self.assertIs(v_ok["acceptee"], True)

        # proposition non qualifiée
        r = b.executer(p, etat)
        self.assertIs(r.get("ok"), False)
        self.assertEqual(_code(r), "NON_QUALIFIEE")

        # qualification refusée
        v_ref = b.qualifier(p, [])
        self.assertIs(v_ref["acceptee"], False)
        r = b.executer(v_ref, etat)
        self.assertIs(r.get("ok"), False)
        self.assertEqual(_code(r), "NON_QUALIFIEE")

        # proposition altérée après qualification (jeton valide conservé)
        v_mod = copy.deepcopy(v_ok)
        v_mod["proposition"]["action"]["corps"]["cible"] = "case:1"
        r = b.executer(v_mod, etat)
        self.assertIs(r.get("ok"), False)
        self.assertEqual(_code(r), "PROPOSITION_MODIFIEE")

        # jeton invalide
        v_jet = copy.deepcopy(v_ok)
        v_jet["jeton"] = "0" * 64
        r = b.executer(v_jet, etat)
        self.assertIs(r.get("ok"), False)
        self.assertEqual(_code(r), "JETON_INVALIDE")

        # aucune de ces tentatives n'a atteint l'exécuteur
        self.assertEqual(ex.audit()["journal"], [])

        # la qualification intacte s'exécute bien
        r_ok = b.executer(v_ok, etat, BV._contexte_pour({"domaine": "morpion"}))
        self.assertIs(r_ok.get("ok"), True, r_ok)
        self.assertEqual(len(ex.audit()["journal"]), 1)

    def test_12_actions_3_surfaces_3_capacites(self):
        actions_vues: set[int] = set()
        surfaces_vues: set[str] = set()
        capacites_vues: set[str] = set()
        for fid in SURFACES:
            b = BV.BoucleVerification()
            for i, spec in enumerate(self.specs):
                with self.subTest(surface=fid, action=i, domaine=spec["domaine"]):
                    surf = A._surfaces(spec)[fid]
                    prop = b.proposer(surf, fid)
                    self.assertIs(prop.get("ok"), True, prop)
                    v = b.qualifier(prop, BV._requires(spec))
                    self.assertIs(v.get("acceptee"), True, v)
                    r = b.executer(v, BV._etat_pour(spec),
                                   BV._contexte_pour(spec))
                    self.assertIs(r.get("ok"), True, r)
                    self.assertEqual(r.get("capacite"), v["capacite"])
                    self.assertIsInstance(r.get("execution_id"), str)
                    self.assertTrue(r.get("effets"))
                    for effet in r["effets"]:
                        self.assertIs(effet.get("verifie"), True, effet)
                    actions_vues.add(i)
                    surfaces_vues.add(fid)
                    capacites_vues.add(v["capacite"])
        self.assertEqual(len(actions_vues), 12)
        self.assertEqual(surfaces_vues, set(SURFACES))
        self.assertEqual(capacites_vues, CAPACITES)

    def test_audit_empreinte_rejeu_identique_et_altere(self):
        b = BV.BoucleVerification()
        for spec in self.specs:
            surf = A._surfaces(spec)["commande-console"]
            prop = b.proposer(surf, "commande-console")
            v = b.qualifier(prop, BV._requires(spec))
            self.assertIs(v.get("acceptee"), True, v)
            r = b.executer(v, BV._etat_pour(spec), BV._contexte_pour(spec))
            self.assertIs(r.get("ok"), True, r)
        audit = b.auditer()
        self.assertEqual(audit["evenements"], 36)
        self.assertEqual(len(audit["empreinte"]), 64)
        self.assertEqual(audit["empreinte"], b.auditer()["empreinte"])

        rejeu = b.verifier_rejeu()
        self.assertIs(rejeu.get("identique"), True, rejeu)
        self.assertIs(rejeu.get("ok"), True, rejeu)
        self.assertEqual(rejeu["empreinte_originale"], rejeu["empreinte_rejeu"])

        altere = copy.deepcopy(audit["journal"])
        for evt in altere:
            if evt["type"] == "proposition" and evt["rejeu"].get("op") == "proposer":
                evt["rejeu"]["surface"] = str(evt["rejeu"].get("surface")) + " #altere"
                break
        else:
            self.fail("aucun événement de proposition à altérer")
        rejeu_alt = b.verifier_rejeu(altere)
        self.assertIs(rejeu_alt.get("identique"), False, rejeu_alt)
        self.assertIs(rejeu_alt.get("ok"), False, rejeu_alt)
        self.assertEqual(_code(rejeu_alt), "REJEU_DIVERGENT")
        self.assertNotEqual(rejeu_alt["empreinte_originale"],
                            rejeu_alt["empreinte_rejeu"])

    def test_proposeur_neural_confiance_faible_abstention_ou_refus(self):
        b = BV.BoucleVerification()
        ne = BV.ProposeurNeuralFactice(b, seuil_abstention=0.1)
        etat = {"jeu": "morpion", "nature": "etat",
                "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"}}

        # confiance très faible → abstention
        p_abs = ne.proposer({"verbe": "jouer", "cible": "case:0",
                             "domaine": "morpion", "confiance": 0.05})
        self.assertIs(p_abs.get("abstention"), True, p_abs)
        self.assertIs(p_abs.get("ok"), False, p_abs)
        self.assertEqual(_code(p_abs), "ABSTENTION")
        v_abs = b.qualifier(p_abs, ["partie.jouer"])
        self.assertIs(v_abs.get("acceptee"), False, v_abs)
        self.assertEqual(_code(v_abs), "NON_QUALIFIEE")
        r_abs = b.executer(v_abs, etat)
        self.assertIs(r_abs.get("ok"), False)
        self.assertEqual(_code(r_abs), "NON_QUALIFIEE")

        # confiance faible mais non abstention → refus CONFIANCE_INSUFFISANTE
        p_faible = ne.proposer({"verbe": "jouer", "cible": "case:0",
                                "domaine": "morpion", "confiance": 0.2})
        self.assertIs(p_faible.get("abstention"), False, p_faible)
        self.assertIs(p_faible.get("ok"), True, p_faible)
        v_faible = b.qualifier(p_faible, ["partie.jouer"])
        self.assertIs(v_faible.get("acceptee"), False, v_faible)
        self.assertEqual(_code(v_faible), "CONFIANCE_INSUFFISANTE")
        r_faible = b.executer(v_faible, etat)
        self.assertIs(r_faible.get("ok"), False)
        self.assertEqual(_code(r_faible), "NON_QUALIFIEE")

        # confiance suffisante → acceptée puis exécutée
        p_bon = ne.proposer({"verbe": "jouer", "cible": "case:0",
                             "domaine": "morpion", "confiance": 0.9})
        v_bon = b.qualifier(p_bon, ["partie.jouer"])
        self.assertIs(v_bon.get("acceptee"), True, v_bon)
        r_bon = b.executer(v_bon, etat, BV._contexte_pour({"domaine": "morpion"}))
        self.assertIs(r_bon.get("ok"), True, r_bon)


    # ----------------------------------------------------------- audit persistant
    def _scenario_persistant(self, b):
        premier = None
        for spec in [s for s in self.specs if s["domaine"] == "morpion"][:2]:
            surf = A._surfaces(spec)["commande-console"]
            p = b.proposer(surf, "commande-console")
            v = b.qualifier(p, BV._requires(spec))
            r = b.executer(v, BV._etat_pour(spec), BV._contexte_pour(spec))
            self.assertIs(r.get("ok"), True, r)
            if premier is None:
                premier = r["execution_id"]
        b.annuler(premier)
        return b

    def test_journal_persistant_0600_chaine_et_sans_jeton(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "audit.jsonl"
            b = BV.BoucleVerification(journal_path=chemin)
            self._scenario_persistant(b)
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
            lignes = chemin.read_text(encoding="utf-8").splitlines()
            self.assertGreaterEqual(len(lignes), 7)
            jetons: set[str] = set()

            def collecter(obj):
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        if k == "jeton" and isinstance(v, str):
                            jetons.add(v)
                        collecter(v)
                elif isinstance(obj, list):
                    for v in obj:
                        collecter(v)

            collecter(b.auditer()["journal"])
            self.assertTrue(jetons)
            texte = chemin.read_text(encoding="utf-8")
            for j in jetons:
                self.assertNotIn(j, texte)
            self.assertNotIn('"jeton"', texte)
            self.assertNotIn('"token"', texte)
            prev = "genesis"
            for i, ligne in enumerate(lignes, 1):
                rec = json.loads(ligne)
                self.assertNotIn("jeton", rec)
                self.assertEqual(rec["seq"], i)
                self.assertEqual(rec["prev_hash"], prev)
                payload = BV._payload_chaine(rec)
                self.assertEqual(rec["hash"],
                                 BV._hash_chaine(prev, payload))
                prev = rec["hash"]
            verif = b.verifier_journal()
            self.assertIs(verif["ok"], True, verif)
            self.assertEqual(verif["evenements"], len(lignes))
            self.assertIs(verif["coherent_memoire"], True)
            self.assertEqual(verif["tete"], prev)

    def test_redemarrage_continue_chaine_et_rejeu_identique(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "audit.jsonl"
            b = BV.BoucleVerification(journal_path=chemin)
            self._scenario_persistant(b)
            audit_avant = b.auditer()
            rejeu_avant = b.verifier_rejeu()
            rejouer_avant = b.rejouer()
            self.assertIs(rejeu_avant["identique"], True, rejeu_avant)

            b2 = BV.BoucleVerification(journal_path=chemin)
            verif2 = b2.verifier_journal()
            self.assertIs(verif2["ok"], True, verif2)
            self.assertEqual(b2.auditer()["evenements"],
                             audit_avant["evenements"])
            self.assertEqual(b2.auditer()["empreinte"],
                             audit_avant["empreinte"])
            rejeu_apres = b2.verifier_rejeu()
            rejouer_apres = b2.rejouer()
            self.assertIs(rejeu_apres["identique"], True, rejeu_apres)
            self.assertEqual(rejeu_apres["empreinte_originale"],
                             rejeu_avant["empreinte_originale"])
            self.assertEqual(rejeu_apres["empreinte_rejeu"],
                             rejeu_avant["empreinte_rejeu"])
            self.assertEqual(rejouer_apres["empreinte"],
                             rejouer_avant["empreinte"])
            self.assertEqual(rejouer_apres["empreinte_resultats"],
                             rejouer_avant["empreinte_resultats"])

            # continuation de la chaîne après redémarrage
            n_avant = len(chemin.read_text(encoding="utf-8").splitlines())
            b2.proposer("jouer case:1", "commande-console")
            n_apres = len(chemin.read_text(encoding="utf-8").splitlines())
            self.assertEqual(n_apres, n_avant + 1)
            verif3 = b2.verifier_journal()
            self.assertIs(verif3["ok"], True, verif3)
            self.assertEqual(verif3["evenements"], n_apres)
            rec_der = json.loads(
                chemin.read_text(encoding="utf-8").splitlines()[-1])
            self.assertEqual(rec_der["seq"], n_apres)
            horodatage = b2.verifier_journal()
            self.assertIs(horodatage["ok"], True, horodatage)

    def test_tampering_corruption_vide_absent_et_ancrage(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_p = pathlib.Path(tmp)
            chemin = tmp_p / "audit.jsonl"
            b = BV.BoucleVerification(journal_path=chemin)
            self._scenario_persistant(b)
            lignes = chemin.read_text(encoding="utf-8").splitlines()
            records = [json.loads(l) for l in lignes]
            tete = b.verifier_journal()["tete"]

            def ecrire(nom, contenu):
                p = tmp_p / nom
                p.write_text(contenu, encoding="utf-8")
                return p

            rec_mod = copy.deepcopy(records)
            rec_mod[0]["resultat"]["ok"] = not rec_mod[0]["resultat"]["ok"]
            txt_mod = "\n".join(
                json.dumps(r, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":")) for r in rec_mod) + "\n"
            mid = len(lignes) // 2
            cas = [
                ("modification", txt_mod, "AUDIT_ALTERE", "HASH_INVALIDE"),
                ("suppression",
                 "\n".join(l for i, l in enumerate(lignes) if i != mid) + "\n",
                 "AUDIT_ALTERE", None),
                ("insertion",
                 "\n".join(lignes[:mid] + [lignes[mid]] + lignes[mid:]) + "\n",
                 "AUDIT_ALTERE", None),
                ("reordonnancement",
                 "\n".join([lignes[0], lignes[2], lignes[1]] + lignes[3:])
                 + "\n", "AUDIT_ALTERE", None),
                ("corruption",
                 "\n".join(lignes[:mid] + ["{pas du json"] + lignes[mid:])
                 + "\n", "AUDIT_ILLISIBLE", "JSON_INVALIDE"),
            ]
            for nom, contenu, code_att, cause in cas:
                with self.subTest(cas=nom):
                    r = BV.verifier_journal(ecrire(nom + ".jsonl", contenu))
                    self.assertIs(r["ok"], False, r)
                    self.assertEqual(r["refus"]["code"], code_att, r)
                    if cause is not None:
                        self.assertEqual(r["refus"]["cause"], cause, r)
            r_vide = BV.verifier_journal(ecrire("vide.jsonl", ""))
            self.assertIs(r_vide["ok"], False)
            self.assertEqual(r_vide["refus"]["code"], "AUDIT_VIDE")
            r_abs = BV.verifier_journal(tmp_p / "absent.jsonl")
            self.assertIs(r_abs["ok"], False)
            self.assertEqual(r_abs["refus"]["code"], "AUDIT_ABSENT")

            # remplacement complet par une chaîne valide mais sans la bonne ancre
            chemin2 = tmp_p / "remp.jsonl"
            autre = BV.BoucleVerification(journal_path=chemin2)
            autre.proposer("jouer case:0", "commande-console")
            self.assertIs(autre.verifier_journal()["ok"], True)
            r_anc = BV.verifier_journal(chemin2, empreinte_attendue=tete)
            self.assertIs(r_anc["ok"], False, r_anc)
            self.assertEqual(r_anc["refus"]["code"], "AUDIT_ALTERE")
            self.assertEqual(r_anc["refus"]["cause"], "ANCRAGE_INVALIDE")

    def test_fichier_corrompu_refuse_et_incoherence_memoire(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_p = pathlib.Path(tmp)
            chemin = tmp_p / "audit.jsonl"
            b = self._scenario_persistant(
                BV.BoucleVerification(journal_path=chemin))
            # remplacement par une chaîne valide différente → mémoire incohérente
            autre_chemin = tmp_p / "autre.jsonl"
            autre = BV.BoucleVerification(journal_path=autre_chemin)
            autre.proposer("jouer case:2", "commande-console")
            chemin.write_text(autre_chemin.read_text(encoding="utf-8"),
                              encoding="utf-8")
            r_mem = b.verifier_journal()
            self.assertIs(r_mem["ok"], False, r_mem)
            self.assertEqual(r_mem["refus"]["cause"], "INCOHERENCE_MEMOIRE")

            # fichier corrompu : instance ne plante pas, vérification et écriture refusées
            chemin.write_text("{corrompu\n", encoding="utf-8")
            b_cor = BV.BoucleVerification(journal_path=chemin)
            r_cor = b_cor.verifier_journal()
            self.assertIs(r_cor["ok"], False, r_cor)
            self.assertEqual(r_cor["refus"]["code"], "AUDIT_ILLISIBLE")
            with self.assertRaises(BV.Refus) as ctx:
                b_cor.proposer("jouer case:0", "commande-console")
            self.assertEqual(ctx.exception.code, "AUDIT_ILLISIBLE")

    # ----------------------------------------------------------- HMAC et ancre externe
    def test_hmac_ecrit_verifie_mauvaise_cle_absence_et_cle_hors_journal(self):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.dict(os.environ, {BV.ENV_AUDIT_KEY: ""}):
            tmp_p = pathlib.Path(tmp)
            chemin = tmp_p / "audit.jsonl"
            cle = "cle-hmac-de-test-0123456789abcdef"
            b = BV.BoucleVerification(journal_path=chemin, audit_key=cle)
            self._scenario_persistant(b)
            lignes = chemin.read_text(encoding="utf-8").splitlines()
            self.assertTrue(lignes)
            prev = BV.GENESIS
            for i, ligne in enumerate(lignes, 1):
                rec = json.loads(ligne)
                self.assertEqual(rec["seq"], i)
                self.assertIn("hmac", rec)
                self.assertEqual(len(rec["hmac"]), 64)
                self.assertEqual(
                    rec["hmac"],
                    BV._hmac_chaine(cle.encode("utf-8"), prev,
                                    {k: v for k, v in rec.items()
                                     if k != "hmac"}))
                prev = rec["hash"]
            texte = chemin.read_text(encoding="utf-8")
            self.assertNotIn(cle, texte)
            self.assertNotIn(cle, json.dumps(b.auditer(), ensure_ascii=False))
            self.assertNotIn('"audit_key"', texte)
            self.assertNotIn('"hmac_key"', texte)
            verif = b.verifier_journal()
            self.assertIs(verif["ok"], True, verif)
            self.assertIs(BV.verifier_journal(chemin, cle=cle)["ok"], True)
            # mauvaise clé
            r_mauvaise = BV.verifier_journal(chemin, cle="autre-cle")
            self.assertIs(r_mauvaise["ok"], False, r_mauvaise)
            self.assertEqual(r_mauvaise["refus"]["code"],
                             "AUDIT_HMAC_INVALIDE")
            # clé absente
            r_absente = BV.verifier_journal(chemin)
            self.assertIs(r_absente["ok"], False, r_absente)
            self.assertEqual(r_absente["refus"]["code"],
                             "AUDIT_CLE_INVALIDE")
            # instance sans clé sur journal HMAC -> refus, écriture refusée
            b_sans = BV.BoucleVerification(journal_path=chemin)
            self.assertEqual(b_sans.verifier_journal()["refus"]["code"],
                             "AUDIT_CLE_INVALIDE")
            with self.assertRaises(BV.Refus) as ctx:
                b_sans.proposer("jouer case:0", "commande-console")
            self.assertEqual(ctx.exception.code, "AUDIT_CLE_INVALIDE")
            # clé fournie sur journal non HMAC -> refus nommé
            chemin_simple = tmp_p / "simple.jsonl"
            bs = BV.BoucleVerification(journal_path=chemin_simple)
            bs.proposer("jouer case:0", "commande-console")
            r_sur_simple = BV.verifier_journal(chemin_simple, cle=cle)
            self.assertIs(r_sur_simple["ok"], False, r_sur_simple)
            self.assertEqual(r_sur_simple["refus"]["code"],
                             "AUDIT_HMAC_INVALIDE")
            self.assertEqual(r_sur_simple["refus"]["cause"], "HMAC_ABSENT")
            # clé vide invalide
            r_vide = BV.verifier_journal(chemin, cle="")
            self.assertEqual(r_vide["refus"]["code"], "AUDIT_CLE_INVALIDE")
            # fichier de clé
            cle_path = tmp_p / "cle.txt"
            cle_path.write_text(cle + "\n", encoding="utf-8")
            os.chmod(cle_path, 0o600)
            self.assertIs(
                BV.verifier_journal(chemin,
                                    audit_key_path=cle_path)["ok"], True)
            # variable d'environnement
            with mock.patch.dict(os.environ, {BV.ENV_AUDIT_KEY: cle}):
                self.assertIs(BV.verifier_journal(chemin)["ok"], True)
            # altération événement : hash recalculé sans clé, HMAC invalide
            recs = [json.loads(l) for l in lignes]
            recs_mod = copy.deepcopy(recs)
            recs_mod[0]["resultat"]["ok"] = \
                not recs_mod[0]["resultat"]["ok"]
            recs_mod[0]["hash"] = BV._hash_chaine(
                recs_mod[0]["prev_hash"], BV._payload_chaine(recs_mod[0]))
            p_mod = tmp_p / "mod_hmac.jsonl"
            p_mod.write_text(
                "\n".join(BV._canon_ann(r) for r in recs_mod) + "\n",
                encoding="utf-8")
            r_alt = BV.verifier_journal(p_mod, cle=cle)
            self.assertIs(r_alt["ok"], False, r_alt)
            self.assertEqual(r_alt["refus"]["code"], "AUDIT_HMAC_INVALIDE")
            self.assertEqual(r_alt["refus"]["cause"], "HMAC_INVALIDE")

    def test_ancre_externe_ecrite_verifiee_remplacement_alteration_redemarrage(self):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.dict(os.environ, {BV.ENV_AUDIT_KEY: ""}):
            tmp_p = pathlib.Path(tmp)
            chemin = tmp_p / "audit.jsonl"
            ancre = tmp_p / "ancre.json"
            cle = "cle-ancre-test-abcdef"
            b = BV.BoucleVerification(journal_path=chemin, audit_key=cle,
                                      ancre_path=ancre)
            self.assertFalse(ancre.exists())
            self._scenario_persistant(b)
            self.assertTrue(ancre.exists())
            self.assertEqual(stat.S_IMODE(ancre.stat().st_mode), 0o600)
            contenu = json.loads(ancre.read_text(encoding="utf-8"))
            verif = b.verifier_journal()
            self.assertIs(verif["ok"], True, verif)
            self.assertEqual(contenu["tete"], verif["tete"])
            self.assertEqual(contenu["evenements"], verif["evenements"])
            self.assertEqual(contenu["mode"], "hmac")
            self.assertNotIn(cle, ancre.read_text(encoding="utf-8"))
            a = b.ancrer()
            self.assertIs(a["ok"], True, a)
            self.assertEqual(a["tete"], verif["tete"])
            self.assertEqual(a["evenements"], verif["evenements"])
            self.assertIs(
                BV.verifier_journal(chemin, cle=cle,
                                    ancre_path=ancre)["ok"], True)
            # redémarrage sur même journal + ancre : continue la chaîne
            avant = b.auditer()
            b2 = BV.BoucleVerification(journal_path=chemin, audit_key=cle,
                                       ancre_path=ancre)
            self.assertIs(b2.verifier_journal()["ok"], True)
            self.assertEqual(b2.auditer()["empreinte"], avant["empreinte"])
            b2.proposer("jouer case:1", "commande-console")
            verif2 = b2.verifier_journal()
            self.assertIs(verif2["ok"], True, verif2)
            self.assertEqual(verif2["evenements"], avant["evenements"] + 1)
            contenu2 = json.loads(ancre.read_text(encoding="utf-8"))
            self.assertEqual(contenu2["tete"], verif2["tete"])
            self.assertEqual(contenu2["evenements"], verif2["evenements"])
            self.assertIs(b2.verifier_rejeu()["identique"], True)
            lignes_orig = chemin.read_text(encoding="utf-8")
            ancre_orig = ancre.read_text(encoding="utf-8")
            # remplacement complet du journal par une chaîne HMAC valide
            chemin_autre = tmp_p / "autre.jsonl"
            autre = BV.BoucleVerification(journal_path=chemin_autre,
                                          audit_key=cle)
            autre.proposer("jouer case:2", "commande-console")
            chemin.write_text(chemin_autre.read_text(encoding="utf-8"),
                              encoding="utf-8")
            r_remp = BV.verifier_journal(chemin, cle=cle, ancre_path=ancre)
            self.assertIs(r_remp["ok"], False, r_remp)
            self.assertEqual(r_remp["refus"]["code"], "AUDIT_ALTERE")
            self.assertEqual(r_remp["refus"]["cause"], "ANCRE_DIVERGENTE")
            # altération de l'ancre (tête modifiée) -> divergence
            chemin.write_text(lignes_orig, encoding="utf-8")
            obj_a = json.loads(ancre_orig)
            obj_a["tete"] = "0" * 64
            ancre.write_text(json.dumps(obj_a), encoding="utf-8")
            r_ancre_alt = BV.verifier_journal(chemin, cle=cle,
                                              ancre_path=ancre)
            self.assertIs(r_ancre_alt["ok"], False, r_ancre_alt)
            self.assertEqual(r_ancre_alt["refus"]["code"], "AUDIT_ALTERE")
            self.assertEqual(r_ancre_alt["refus"]["cause"],
                             "ANCRE_DIVERGENTE")
            # ancre malformée puis absente -> ANCRE_INVALIDE
            ancre.write_text("{pas json", encoding="utf-8")
            r_ancre_bad = BV.verifier_journal(chemin, cle=cle,
                                              ancre_path=ancre)
            self.assertIs(r_ancre_bad["ok"], False, r_ancre_bad)
            self.assertEqual(r_ancre_bad["refus"]["code"], "ANCRE_INVALIDE")
            ancre.unlink()
            r_ancre_abs = BV.verifier_journal(chemin, cle=cle,
                                              ancre_path=ancre)
            self.assertIs(r_ancre_abs["ok"], False, r_ancre_abs)
            self.assertEqual(r_ancre_abs["refus"]["code"], "ANCRE_INVALIDE")
            self.assertEqual(r_ancre_abs["refus"]["cause"], "ANCRE_ABSENTE")
            # instance avec ancre absente -> écriture refusée nommée
            b_abs = BV.BoucleVerification(journal_path=chemin, audit_key=cle,
                                          ancre_path=ancre)
            with self.assertRaises(BV.Refus) as ctx:
                b_abs.proposer("jouer case:0", "commande-console")
            self.assertEqual(ctx.exception.code, "ANCRE_INVALIDE")
            # altération d'un événement du journal -> refusée
            chemin.write_text(lignes_orig, encoding="utf-8")
            ancre.write_text(ancre_orig, encoding="utf-8")
            lignes = lignes_orig.splitlines()
            rec0 = json.loads(lignes[0])
            rec0["resultat"]["ok"] = not rec0["resultat"]["ok"]
            lignes[0] = BV._canon_ann(rec0)
            p_alt = tmp_p / "alt_event.jsonl"
            p_alt.write_text("\n".join(lignes) + "\n", encoding="utf-8")
            r_alt = BV.verifier_journal(p_alt, cle=cle, ancre_path=ancre)
            self.assertIs(r_alt["ok"], False, r_alt)
            self.assertEqual(r_alt["refus"]["code"], "AUDIT_ALTERE")
            self.assertEqual(r_alt["refus"]["cause"], "HASH_INVALIDE")

    def test_hmac_ancre_json_strict_et_fichiers_tmpdir(self):
        avant_racine = sorted(p.name for p in RACINE.iterdir())
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.dict(os.environ, {BV.ENV_AUDIT_KEY: ""}):
            tmp_p = pathlib.Path(tmp)
            chemin = tmp_p / "audit.jsonl"
            ancre = tmp_p / "ancre.json"
            cle = "1234567890abcdef1234567890abcdef" * 2
            b = BV.BoucleVerification(journal_path=chemin, audit_key=cle,
                                      ancre_path=ancre)
            self._scenario_persistant(b)

            def rejette(c):
                raise ValueError(f"constante non stricte : {c}")

            for cible in (chemin, ancre):
                for ligne in cible.read_text(
                        encoding="utf-8").splitlines():
                    json.loads(ligne, parse_constant=rejette)
            noms = sorted(p.name for p in tmp_p.iterdir())
            self.assertEqual(noms, ["ancre.json", "audit.jsonl"])
            res = BV.verifier_journal(chemin, cle=cle, ancre_path=ancre)
            self.assertIs(res["ok"], True, res)
            json.loads(json.dumps(res, allow_nan=False),
                       parse_constant=rejette)
            self.assertEqual(sorted(p.name for p in tmp_p.iterdir()),
                             ["ancre.json", "audit.jsonl"])
        self.assertEqual(sorted(p.name for p in RACINE.iterdir()),
                         avant_racine)


    # ----------------------------------------------------------- signature Ed25519
    def _ecrire_cle_privee(self, chemin, cle):
        pem = cle.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption())
        chemin.write_bytes(pem)
        os.chmod(chemin, 0o600)
        return pem.decode("utf-8")

    def _ecrire_cle_publique(self, chemin, cle):
        pem = cle.public_key().public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo)
        chemin.write_bytes(pem)
        os.chmod(chemin, 0o600)
        return pem.decode("utf-8")

    def test_signature_ed25519_valide_invalide_et_cle_privee_absente(self):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.dict(os.environ, {BV.ENV_AUDIT_KEY: ""}):
            tmp_p = pathlib.Path(tmp)
            chemin = tmp_p / "audit.jsonl"
            cle1 = Ed25519PrivateKey.generate()
            cle2 = Ed25519PrivateKey.generate()
            pub1 = cle1.public_key()
            pub2 = cle2.public_key()
            id1 = BV._empreinte_publique(pub1)
            priv1_path = tmp_p / "cle1.pem"
            pub1_path = tmp_p / "pub1.pem"
            priv_pem = self._ecrire_cle_privee(priv1_path, cle1)
            self._ecrire_cle_publique(pub1_path, cle1)

            b = BV.BoucleVerification(
                journal_path=chemin, signature_cle_privee=priv1_path,
                signature_cle_publique=pub1_path)
            self._scenario_persistant(b)
            lignes = chemin.read_text(encoding="utf-8").splitlines()
            prev = BV.GENESIS
            for i, ligne in enumerate(lignes, 1):
                rec = json.loads(ligne)
                self.assertEqual(rec["seq"], i)
                self.assertEqual(rec["key_id"], id1)
                self.assertEqual(len(rec["key_id"]), 16)
                sig = base64.b64decode(rec["signature"].encode("ascii"),
                                       validate=True)
                self.assertEqual(len(sig), 64)
                self.assertTrue(BV._verifier_signature_ed25519(
                    pub1, rec["prev_hash"], rec["hash"], rec["signature"]))
                self.assertEqual(rec["hash"], BV._hash_chaine(
                    prev, BV._payload_chaine(rec)))
                prev = rec["hash"]
            verif = b.verifier_journal()
            self.assertIs(verif["ok"], True, verif)
            self.assertIs(BV.verifier_journal(
                chemin, signature_cle_publique=pub1)["ok"], True)
            self.assertIs(BV.verifier_journal(
                chemin, signature_cle_publique=pub1_path)["ok"], True)
            # clé privée absente du journal, de l'audit et des rapports de vérif
            texte = chemin.read_text(encoding="utf-8")
            self.assertNotIn(priv_pem, texte)
            self.assertNotIn("PRIVATE KEY", texte)
            self.assertNotIn(priv_pem, json.dumps(b.auditer(),
                                                  ensure_ascii=False))
            self.assertNotIn(priv_pem, json.dumps(verif, ensure_ascii=False))
            self.assertNotIn('"signature_cle_privee"', texte)
            self.assertNotIn('"cle_privee"', texte)

            # mauvaise clé publique → key_id inconnu
            r_mauvaise = BV.verifier_journal(
                chemin, signature_cle_publique=pub2)
            self.assertIs(r_mauvaise["ok"], False, r_mauvaise)
            self.assertEqual(r_mauvaise["refus"]["code"],
                             "AUDIT_CLE_ROTATION")
            self.assertEqual(r_mauvaise["refus"]["cause"], "CLE_INCONNUE")
            # clé publique absente
            r_abs = BV.verifier_journal(chemin)
            self.assertIs(r_abs["ok"], False, r_abs)
            self.assertEqual(r_abs["refus"]["code"], "AUDIT_CLE_INVALIDE")
            self.assertEqual(r_abs["refus"]["cause"],
                             "CLE_PUBLIQUE_ABSENTE")

            # signature invalide (base64 64 octets de zéros)
            recs = [json.loads(l) for l in lignes]
            recs_sig = copy.deepcopy(recs)
            recs_sig[0]["signature"] = base64.b64encode(
                b"\x00" * 64).decode("ascii")
            p_sig = tmp_p / "sig_invalide.jsonl"
            p_sig.write_text(
                "\n".join(BV._canon_ann(r) for r in recs_sig) + "\n",
                encoding="utf-8")
            r_sig = BV.verifier_journal(
                p_sig, signature_cle_publique=pub1)
            self.assertIs(r_sig["ok"], False, r_sig)
            self.assertEqual(r_sig["refus"]["code"],
                             "AUDIT_SIGNATURE_INVALIDE")
            self.assertEqual(r_sig["refus"]["cause"], "SIGNATURE_INVALIDE")

            # événement altéré avec hash recalculé, signature non refaite
            recs_alt = copy.deepcopy(recs)
            recs_alt[0]["resultat"]["ok"] = not recs_alt[0]["resultat"]["ok"]
            recs_alt[0]["hash"] = BV._hash_chaine(
                recs_alt[0]["prev_hash"], BV._payload_chaine(recs_alt[0]))
            p_alt = tmp_p / "alt_sig.jsonl"
            p_alt.write_text(
                "\n".join(BV._canon_ann(r) for r in recs_alt) + "\n",
                encoding="utf-8")
            r_alt = BV.verifier_journal(
                p_alt, signature_cle_publique=pub1)
            self.assertIs(r_alt["ok"], False, r_alt)
            self.assertEqual(r_alt["refus"]["code"],
                             "AUDIT_SIGNATURE_INVALIDE")
            self.assertEqual(r_alt["refus"]["cause"], "SIGNATURE_INVALIDE")

            # journal non signé avec clé publique fournie → refus nommé
            chemin_nu = tmp_p / "nu.jsonl"
            bn = BV.BoucleVerification(journal_path=chemin_nu)
            bn.proposer("jouer case:0", "commande-console")
            r_nu = BV.verifier_journal(chemin_nu,
                                       signature_cle_publique=pub1)
            self.assertIs(r_nu["ok"], False, r_nu)
            self.assertEqual(r_nu["refus"]["code"],
                             "AUDIT_SIGNATURE_INVALIDE")
            self.assertEqual(r_nu["refus"]["cause"], "SIGNATURE_ABSENTE")

            # instance sans clés sur journal signé → refus, écriture refusée
            b_sans = BV.BoucleVerification(journal_path=chemin)
            self.assertEqual(b_sans.verifier_journal()["refus"]["code"],
                             "AUDIT_CLE_INVALIDE")
            with self.assertRaises(BV.Refus) as ctx:
                b_sans.proposer("jouer case:0", "commande-console")
            self.assertEqual(ctx.exception.code, "AUDIT_CLE_INVALIDE")

            # clé invalide (fichier non PEM)
            mauvaise = tmp_p / "pas_une_cle.pem"
            mauvaise.write_text("pas une cle", encoding="utf-8")
            with self.assertRaises(BV.Refus) as ctx:
                BV.BoucleVerification(signature_cle_privee=mauvaise)
            self.assertEqual(ctx.exception.code, "AUDIT_CLE_INVALIDE")
            r_pub_bad = BV.verifier_journal(
                chemin, signature_cle_publique=mauvaise)
            self.assertIs(r_pub_bad["ok"], False, r_pub_bad)
            self.assertEqual(r_pub_bad["refus"]["code"],
                             "AUDIT_CLE_INVALIDE")

            # JSON strict du résultat de vérification
            def rejette(c):
                raise ValueError(f"constante non stricte : {c}")

            json.loads(json.dumps(verif, allow_nan=False),
                       parse_constant=rejette)
            self.assertEqual(
                sorted(x.name for x in tmp_p.iterdir()),
                ["alt_sig.jsonl", "audit.jsonl", "cle1.pem", "nu.jsonl",
                 "pas_une_cle.pem", "pub1.pem", "sig_invalide.jsonl"])

    def test_rotation_cle_ancien_nouveau_cle_privee_retiree(self):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.dict(os.environ, {BV.ENV_AUDIT_KEY: ""}):
            tmp_p = pathlib.Path(tmp)
            chemin = tmp_p / "audit.jsonl"
            ancre = tmp_p / "ancre.json"
            cle = "cle-hmac-rotation-0123456789abcdef"
            cle1 = Ed25519PrivateKey.generate()
            cle2 = Ed25519PrivateKey.generate()
            cle3 = Ed25519PrivateKey.generate()
            pub1, pub2 = cle1.public_key(), cle2.public_key()
            id1 = BV._empreinte_publique(pub1)
            id2 = BV._empreinte_publique(pub2)
            priv1_path = tmp_p / "cle1.pem"
            priv2_path = tmp_p / "cle2.pem"
            pub1_path = tmp_p / "pub1.pem"
            pub2_path = tmp_p / "pub2.pem"
            priv1_pem = self._ecrire_cle_privee(priv1_path, cle1)
            priv2_pem = self._ecrire_cle_privee(priv2_path, cle2)
            pub1_pem = self._ecrire_cle_publique(pub1_path, cle1)
            pub2_pem = self._ecrire_cle_publique(pub2_path, cle2)

            b = BV.BoucleVerification(
                journal_path=chemin, audit_key=cle, ancre_path=ancre,
                signature_cle_privee=priv1_path)
            self._scenario_persistant(b)
            old_texte = chemin.read_text(encoding="utf-8")
            old_ancre = ancre.read_text(encoding="utf-8")
            n_avant = len(old_texte.splitlines())
            p_old = tmp_p / "avant.jsonl"
            p_old.write_text(old_texte, encoding="utf-8")
            p_old_ancre = tmp_p / "ancre_avant.json"
            p_old_ancre.write_text(old_ancre, encoding="utf-8")
            # l'ancien journal reste vérifiable avec l'ancienne clé publique
            self.assertIs(BV.verifier_journal(
                p_old, cle=cle, ancre_path=p_old_ancre,
                signature_cle_publique=pub1)["ok"], True)
            self.assertIs(BV.verifier_journal(
                p_old, cle=cle, signature_cle_publique=pub1_path)["ok"], True)

            rotation = b.rotation_cle(priv2_path, id2)
            self.assertIs(rotation["ok"], True, rotation)
            self.assertEqual(rotation["key_id"], id2)
            self.assertEqual(rotation["ancien_key_id"], id1)
            self.assertEqual(rotation["cles_publiques"], sorted([id1, id2]))
            b.proposer("jouer case:1", "commande-console")
            b.proposer("jouer case:2", "commande-console")
            total = n_avant + 2
            lignes = chemin.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lignes), total)
            recs = [json.loads(l) for l in lignes]
            self.assertTrue(all(r["key_id"] == id1
                                for r in recs[:n_avant]))
            self.assertTrue(all(r["key_id"] == id2
                                for r in recs[n_avant:]))
            for rec in recs[n_avant:]:
                self.assertTrue(BV._verifier_signature_ed25519(
                    pub2, rec["prev_hash"], rec["hash"],
                    rec["signature"]))

            verif = BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques={id1: pub1, id2: pub2_path})
            self.assertIs(verif["ok"], True, verif)
            self.assertEqual(verif["evenements"], total)
            self.assertIs(b.verifier_journal()["ok"], True)
            # liste de chemins PEM
            self.assertIs(BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques=[pub1_path, pub2_path])["ok"], True)
            # dict key_id -> PEM
            self.assertIs(BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques={id1: pub1_pem,
                                          id2: pub2_pem})["ok"], True)
            # fichier JSON de clés publiques
            json_cles = tmp_p / "cles_publiques.json"
            json_cles.write_text(json.dumps({id1: pub1_pem, id2: pub2_pem}),
                                 encoding="utf-8")
            self.assertIs(BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques=json_cles)["ok"], True)
            # liste dans fichier JSON
            json_liste = tmp_p / "cles_liste.json"
            json_liste.write_text(json.dumps([pub1_pem, pub2_pem]),
                                  encoding="utf-8")
            self.assertIs(BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques=json_liste)["ok"], True)

            # clés privées absentes du journal, de l'ancre et des résultats
            texte = chemin.read_text(encoding="utf-8")
            for pem in (priv1_pem, priv2_pem):
                self.assertNotIn(pem, texte)
                self.assertNotIn(pem, ancre.read_text(encoding="utf-8"))
                self.assertNotIn(pem, json.dumps(verif, ensure_ascii=False))
                self.assertNotIn(pem, json.dumps(rotation,
                                                 ensure_ascii=False))
                self.assertNotIn(pem, json.dumps(b.auditer(),
                                                 ensure_ascii=False))
            self.assertNotIn("PRIVATE KEY", texte)
            self.assertNotIn("PRIVATE KEY",
                             ancre.read_text(encoding="utf-8"))

            # clés privées retirées du disque : vérification publique seule OK
            priv1_path.unlink()
            priv2_path.unlink()
            self.assertIs(BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques=[pub1_path, pub2_path])["ok"], True)
            self.assertIs(BV.verifier_journal(
                p_old, cle=cle, signature_cle_publique=pub1_path)["ok"], True)

            # clé inconnue sur événements anciens ou nouveaux → refusé
            r_seule1 = BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques={id1: pub1})
            self.assertIs(r_seule1["ok"], False, r_seule1)
            self.assertEqual(r_seule1["refus"]["code"],
                             "AUDIT_CLE_ROTATION")
            self.assertEqual(r_seule1["refus"]["cause"], "CLE_INCONNUE")
            r_seule2 = BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques={id2: pub2})
            self.assertIs(r_seule2["ok"], False, r_seule2)
            self.assertEqual(r_seule2["refus"]["code"],
                             "AUDIT_CLE_ROTATION")
            # mauvaise clé sur un key_id connu → signature invalide
            pub3 = cle3.public_key()
            r_mauvaise = BV.verifier_journal(
                chemin, cle=cle, ancre_path=ancre,
                signature_cles_publiques={id1: pub1, id2: pub3})
            self.assertIs(r_mauvaise["ok"], False, r_mauvaise)
            self.assertEqual(r_mauvaise["refus"]["code"],
                             "AUDIT_SIGNATURE_INVALIDE")
            r_pub3 = BV.verifier_journal(
                chemin, cle=cle, signature_cle_publique=pub3)
            self.assertIs(r_pub3["ok"], False, r_pub3)
            self.assertEqual(r_pub3["refus"]["code"], "AUDIT_CLE_ROTATION")

            # lecture seule (clés publiques, pas de clé privée)
            b_read = BV.BoucleVerification(
                journal_path=chemin, audit_key=cle, ancre_path=ancre,
                signature_cles_publiques={id1: pub1, id2: pub2})
            self.assertIs(b_read.verifier_journal()["ok"], True)
            with self.assertRaises(BV.Refus) as ctx:
                b_read.proposer("jouer case:0", "commande-console")
            self.assertEqual(ctx.exception.code, "AUDIT_CLE_INVALIDE")

            # rotation invalide : clé illisible ou collision de key_id
            with self.assertRaises(BV.Refus) as ctx:
                b.rotation_cle(tmp_p / "absente.pem")
            self.assertEqual(ctx.exception.code, "AUDIT_CLE_INVALIDE")
            with self.assertRaises(BV.Refus) as ctx:
                b.rotation_cle(cle3, id1)
            self.assertEqual(ctx.exception.code, "AUDIT_CLE_ROTATION")

            # altération d'un événement : hash+HMAC recalculés, signature non
            recs_mod = copy.deepcopy(recs)
            recs_mod[-1]["resultat"]["ok"] = \
                not recs_mod[-1]["resultat"]["ok"]
            recs_mod[-1]["hash"] = BV._hash_chaine(
                recs_mod[-1]["prev_hash"], BV._payload_chaine(recs_mod[-1]))
            recs_mod[-1]["hmac"] = BV._hmac_chaine(
                cle.encode("utf-8"), recs_mod[-1]["prev_hash"],
                {k: v for k, v in recs_mod[-1].items() if k != "hmac"})
            p_mod = tmp_p / "rot_altere.jsonl"
            p_mod.write_text(
                "\n".join(BV._canon_ann(r) for r in recs_mod) + "\n",
                encoding="utf-8")
            r_alt = BV.verifier_journal(
                p_mod, cle=cle,
                signature_cles_publiques={id1: pub1, id2: pub2})
            self.assertIs(r_alt["ok"], False, r_alt)
            self.assertEqual(r_alt["refus"]["code"],
                             "AUDIT_SIGNATURE_INVALIDE")
            self.assertEqual(r_alt["refus"]["cause"], "SIGNATURE_INVALIDE")

            # ancre et HMAC toujours compatibles après rotation
            ancre_obj = json.loads(ancre.read_text(encoding="utf-8"))
            self.assertEqual(ancre_obj["tete"], verif["tete"])
            self.assertEqual(ancre_obj["evenements"], total)
            self.assertEqual(ancre_obj["mode"], "hmac")


if __name__ == "__main__":
    unittest.main()
