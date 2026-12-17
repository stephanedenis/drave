#!/usr/bin/env python3
"""test_boucle_verification.py — C6b : boucle proposer → qualifier → exécuter → auditer → rejouer.

Vérifie la barrière de sûreté (aucune exécution sans qualification scellée), les refus nommés,
l'exécution via `Executeur` sur les 12 actions / 3 surfaces / 3 capacités, l'audit empreinté,
le rejeu identique/altéré et le proposeur « neural » factice à confiance faible.
"""
from __future__ import annotations

import copy
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import boucle_verification as BV  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402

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


if __name__ == "__main__":
    unittest.main()
