#!/usr/bin/env python3
"""test_boucle_verification.py — C6b : boucle proposer → qualifier → exécuter → auditer → rejouer.

Vérifie la barrière de sûreté (aucune exécution sans qualification scellée), les refus nommés,
l'exécution via `Executeur` sur les 12 actions / 3 surfaces / 3 capacités, l'audit empreinté,
le rejeu identique/altéré et le proposeur « neural » factice à confiance faible.
"""
from __future__ import annotations

import copy
import json
import pathlib
import stat
import sys
import tempfile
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


if __name__ == "__main__":
    unittest.main()
