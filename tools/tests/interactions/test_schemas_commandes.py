#!/usr/bin/env python3
"""test_schemas_commandes.py — A24 : les réponses de `commandes.executer` valident `drave.reponse`.

Construit une requête valide (cas `ok`) pour le maximum des 34 commandes de
`tools.interfaces.commandes.executer` — y compris les 7 `session.*` dans le même processus
avec un magasin et un socle configurables — et vérifie que :

- l'enveloppe extérieure `drave.reponse` valide le schéma `drave.reponse` ;
- les réponses intérieures qui portent un champ `schema` valident leur propre schéma quand il
  existe dans `charger_schemas()` (`drave.format`, `drave.action`, `drave.module`,
  `drave.socle`, `drave.promotion`, `drave.session`, `drave.execution`, `drave.interaction`,
  `drave.objet`) ;
- les contrôles négatifs (commande inconnue, params manquants, format inconnu, mauvais
  schéma/version, session inconnue, dépendance professeur) rendent une enveloppe valide avec
  `statut` refus/indisponible et `refus.code` nommé ;
- le validateur rejette une enveloppe volontairement cassée.

Couverture : 33/34 commandes en `ok`. `traduire` est exercée en refus honnête (mode `natif`,
`TRADUCTION_NON_FIDELE`), car aucun décodeur natif fidèle n'existe et le client professeur
n'est pas injectable via `commandes.executer` : une requête `ok` est impossible en un appel.
"""
from __future__ import annotations

import copy
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interactions import validation as V  # noqa: E402


def _req(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


class TestSchemasCommandes(unittest.TestCase):
    def setUp(self):
        self._temp = tempfile.TemporaryDirectory(prefix="drave_schemas_commandes_")
        self.socle_path = pathlib.Path(self._temp.name) / "socle.jsonl"
        C.configurer(socle_path=str(self.socle_path), reinitialiser_store=True)
        self.schemas = V.charger_schemas()

    def tearDown(self):
        C.configurer(socle_path="", reinitialiser_store=True)
        self._temp.cleanup()

    def _verifier_interieurs(self, rep: dict, commande: str) -> set[str]:
        """Valide les réponses intérieures (résultat, résultats, objet) au schéma connu."""
        vus: set[str] = set()
        erreurs: list[str] = []

        def parcourir(x, chemin: str) -> None:
            if isinstance(x, dict):
                nom = x.get("schema")
                if isinstance(nom, str) and nom in self.schemas:
                    vus.add(nom)
                    erreurs.extend(f"{chemin} ({nom}) : {e}"
                                   for e in V.valider(x, self.schemas[nom], chemin))
                for cle in ("resultat", "resultats", "objet"):
                    if cle in x:
                        parcourir(x[cle], f"{chemin}.{cle}")
            elif isinstance(x, list):
                for i, v in enumerate(x):
                    parcourir(v, f"{chemin}[{i}]")

        if isinstance(rep, dict) and "resultat" in rep:
            parcourir(rep["resultat"], f"{commande}.resultat")
        self.assertEqual(erreurs, [],
                         f"{commande} : schémas intérieurs invalides : {erreurs}")
        return vus

    def _verifier_enveloppe(self, rep: dict, commande: str) -> set[str]:
        self.assertEqual(rep.get("schema"), C.SCHEMA_REPONSE, commande)
        ok, erreurs = V.valider_enveloppe(rep, self.schemas)
        self.assertTrue(ok, f"{commande} : enveloppe invalide : {erreurs}")
        erreurs_directes = V.valider(rep, self.schemas[C.SCHEMA_REPONSE], commande)
        self.assertEqual(erreurs_directes, [], f"{commande} : {erreurs_directes}")
        return self._verifier_interieurs(rep, commande)

    def _executer_ok(self, commande: str, params: dict, couvertes: set[str],
                     vus: set[str]) -> dict:
        rep = C.executer(_req(commande, params))
        self.assertEqual(rep.get("statut"), "ok",
                         f"{commande} : statut inattendu : {rep.get('refus')}")
        vus |= self._verifier_enveloppe(rep, commande)
        couvertes.add(commande)
        return rep

    def test_requetes_valides_et_schemas_des_34_commandes(self):
        self.assertEqual(len(C.COMMANDES), 34)

        # -- fixtures partagées (même processus, même socle temporaire) --------
        rep_act = C.executer(_req("action.interpreter",
                                  {"surface": "jouer case:4", "format": "commande-console"}))
        self.assertEqual(rep_act["statut"], "ok", rep_act.get("refus"))
        act = rep_act["resultat"]
        rep_morpion = C.executer(_req("morpion.lire", {"surface": ".../.../..."}))
        self.assertEqual(rep_morpion["statut"], "ok", rep_morpion.get("refus"))
        etat_morpion = rep_morpion["resultat"]["etat"]
        etat_session = {
            "jeu": "morpion", "nature": "etat",
            "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
            "annotation": {"langue": "notation", "format": "canonique",
                           "confiance": 1.0, "ambiguites": [], "surface": ""},
        }
        rep_obj = C.executer(_req("socle.enregistrer",
                                  {"texte": "Le dragon dort.", "langue": "fr"}))
        self.assertEqual(rep_obj["statut"], "ok", rep_obj.get("refus"))
        obj = rep_obj["resultat"]["objet"]
        rep_obj2 = C.executer(_req("socle.enregistrer",
                                   {"texte": "Le chat mange.", "langue": "fr"}))
        self.assertEqual(rep_obj2["statut"], "ok", rep_obj2.get("refus"))
        obj2 = rep_obj2["resultat"]["objet"]

        doc = {"type": "document", "titre": "T", "paragraphes": ["Le chat dort."], "liste": []}
        couvertes: set[str] = set()
        vus: set[str] = set()

        # -- les 26 commandes sans session, cas ok -----------------------------
        cas: list[tuple[str, dict]] = [
            ("sante", {}),
            ("version", {}),
            ("capacites", {}),
            ("format.lire", {"surface": "<html><body><h1>T</h1><p>Le chat dort.</p></body></html>",
                             "format": "html"}),
            ("format.rendre", {"corps": doc, "format": "console-texte"}),
            ("format.miroir", {"surface": "TITRE: T\nPARAGRAPHE: Le chat dort.\n",
                               "format": "console-texte"}),
            ("format.detecte", {"surface": "TITRE: T\n"}),
            ("action.interpreter", {"surface": "jouer case:4", "format": "commande-console"}),
            ("module.route", {"format": "html"}),
            ("module.substituer", {"a": "format.html", "b": "format.json-rsn"}),
            ("interaction.rejouer", {"evenements": [{"type": "demande", "surface": "jouer case:4",
                                                     "format": "commande-console"}]}),
            ("morpion.lire", {"surface": "XOX/.../..."}),
            ("morpion.coup", {"etat": etat_morpion, "coup": {"case": 4}}),
            ("morpion.decision", {"etat": etat_morpion, "mode": "exact"}),
            ("maths.calculer", {"formule": "\\frac{1}{3}+\\frac{1}{6}"}),
            ("maths.deriver", {"formule": "x^2+3x", "variable": "x"}),
            ("maths.resoudre", {"equation": "2x+3=7", "variable": "x"}),
            ("executeur.executer", {"action": act, "etat": etat_session,
                                    "permissions": ["partie.jouer"]}),
            ("socle.enregistrer", {"texte": "Le dragon dort.", "langue": "fr"}),
            ("socle.decoder", {"objet": obj}),
            ("socle.diff", {"a": obj, "b": obj2}),
            ("socle.version", {}),
            ("socle.candidats", {"textes": ["Le dragon dort.", "Le dragon mange."]}),
            ("socle.lire", {"id": obj["id"]}),
            ("promotion.detecter", {"textes": ["Le dragon dort.", "Le dragon mange."]}),
            ("promotion.promouvoir",
             {"textes": ["Le dragon dort.", "Le dragon mange."], "ecart": "dragon",
              "fait": {"porte": True, "controle_negatif": "temoin"}}),
        ]
        self.assertEqual(len(cas), 26)
        for commande, params in cas:
            self._executer_ok(commande, params, couvertes, vus)

        # -- les 7 session.* dans le même processus ----------------------------
        rep_si = self._executer_ok("session.creer", {"genre": "interaction"},
                                   couvertes, vus)
        sid_interaction = rep_si["resultat"]["session_id"]
        self.assertIsInstance(sid_interaction, str)

        rep_evt = self._executer_ok(
            "session.evenement",
            {"session_id": sid_interaction,
             "evenement": {"type": "demande", "surface": "jouer case:4",
                           "format": "commande-console"}},
            couvertes, vus)
        self.assertTrue(rep_evt["resultat"]["ok"])

        rep_se = self._executer_ok(
            "session.creer",
            {"genre": "executeur", "permissions": ["partie.jouer"], "etat": etat_session},
            couvertes, vus)
        sid_executeur = rep_se["resultat"]["session_id"]
        self.assertIsInstance(sid_executeur, str)

        rep_exec = self._executer_ok("session.executer",
                                     {"session_id": sid_executeur, "action": act},
                                     couvertes, vus)
        self.assertTrue(rep_exec["resultat"]["ok"])
        execution_id = rep_exec["resultat"]["resultat"]["execution_id"]
        self.assertIsInstance(execution_id, str)

        rep_ann = self._executer_ok("session.annuler",
                                    {"session_id": sid_executeur,
                                     "execution_id": execution_id},
                                    couvertes, vus)
        self.assertTrue(rep_ann["resultat"]["ok"])

        self._executer_ok("session.audit", {"session_id": sid_executeur}, couvertes, vus)
        self._executer_ok("session.audit", {"session_id": sid_interaction}, couvertes, vus)
        self._executer_ok("session.lister", {}, couvertes, vus)
        self._executer_ok("session.fermer", {"session_id": sid_interaction}, couvertes, vus)
        self._executer_ok("session.fermer", {"session_id": sid_executeur}, couvertes, vus)

        # -- compte exact : 33/34 en ok ; seul `traduire` reste hors ok -------
        attendues = set(C.COMMANDES) - {"traduire"}
        self.assertEqual(couvertes, attendues)
        self.assertEqual(len(couvertes), 33)
        self.assertEqual(sorted(set(C.COMMANDES) - couvertes), ["traduire"])

        schemas_interieurs_attendus = {
            "drave.action", "drave.execution", "drave.format", "drave.interaction",
            "drave.module", "drave.objet", "drave.promotion", "drave.session",
            "drave.socle",
        }
        self.assertTrue(schemas_interieurs_attendus <= vus,
                        f"schémas intérieurs manquants : {schemas_interieurs_attendus - vus}")

    def test_traduire_refus_honnete_sans_ok_en_un_appel(self):
        # `traduire` ne peut pas rendre `ok` en un appel hors client professeur injecté.
        rep = C.executer(_req("traduire", {"texte": "Le chat dort.", "de": "fr",
                                           "vers": "en", "mode": "natif"}))
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(rep["refus"]["code"], "TRADUCTION_NON_FIDELE")
        vus = self._verifier_enveloppe(rep, "traduire")
        # Le schéma intérieur `drave.traduction` n'existe pas dans `charger_schemas()`.
        self.assertNotIn("drave.traduction", self.schemas)
        self.assertEqual(vus, set())

    def test_controles_negatifs(self):
        cas = [
            ("commande_inconnue",
             {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": "inconnue", "params": {}},
             "refus", {"COMMANDE_INCONNUE"}),
            ("params_manquants",
             _req("format.lire", {}),
             "refus", {"PARAMS_INVALIDE"}),
            ("format_inconnu",
             _req("format.lire", {"surface": "x", "format": "inexistant"}),
             "refus", {"FORMAT_INCONNU"}),
            ("mauvais_schema_version",
             {"schema": "drave.commande.v9", "version": 9,
              "commande": "sante", "params": {}},
             "refus", {"REQUETE_INVALIDE"}),
            ("session_inconnue",
             _req("session.evenement",
                  {"session_id": "sess-999",
                   "evenement": {"type": "interruption", "surface": "x",
                                 "format": "commande-console"}}),
             "refus", {"SESSION_INCONNUE"}),
            ("dependance_professeur",
             _req("traduire", {"texte": "Le chat dort.", "de": "fr",
                               "vers": "en", "mode": "auto"}),
             "indisponible", {"PROFESSEUR_INDISPONIBLE", "CLE_ABSENTE"}),
        ]
        self.assertGreaterEqual(len(cas), 5)
        for nom, req, statut_attendu, codes_attendus in cas:
            with self.subTest(cas=nom):
                rep = C.executer(req)
                self.assertEqual(rep.get("statut"), statut_attendu)
                self.assertIsInstance(rep.get("refus"), dict)
                self.assertIn(rep["refus"].get("code"), codes_attendus)
                self.assertIsInstance(rep["refus"].get("message"), str)
                self._verifier_enveloppe(rep, nom)

    def test_validateur_rejette_enveloppe_cassee(self):
        rep = C.executer(_req("sante", {}))
        ok, err = V.valider_enveloppe(rep, self.schemas)
        self.assertTrue(ok, err)

        # 1. champ requis retiré
        cassee = copy.deepcopy(rep)
        del cassee["statut"]
        ok, err = V.valider_enveloppe(cassee, self.schemas)
        self.assertFalse(ok)
        self.assertTrue(any("statut" in e for e in err), err)

        # 2. schéma inconnu
        inconnue = copy.deepcopy(rep)
        inconnue["schema"] = "drave.inconnu"
        ok, err = V.valider_enveloppe(inconnue, self.schemas)
        self.assertFalse(ok)
        self.assertTrue(any("inconnu" in e for e in err), err)

        # 3. mauvaise version
        mauvaise_version = copy.deepcopy(rep)
        mauvaise_version["version"] = 2
        err = V.valider(mauvaise_version, self.schemas[C.SCHEMA_REPONSE], C.SCHEMA_REPONSE)
        self.assertTrue(any("version" in e for e in err), err)

        # 4. clé supplémentaire interdite
        en_trop = copy.deepcopy(rep)
        en_trop["champ_en_trop"] = 1
        err = V.valider(en_trop, self.schemas[C.SCHEMA_REPONSE], C.SCHEMA_REPONSE)
        self.assertTrue(any("supplémentaire interdite" in e for e in err), err)


if __name__ == "__main__":
    unittest.main(verbosity=2)
