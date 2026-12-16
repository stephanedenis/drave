#!/usr/bin/env python3
"""test_api_executeur.py — A168 : tests HTTP d'exécution via le serveur.

Tests de contrat sur un serveur éphémère (`127.0.0.1:0`) avec jeton `tok-a168`,
socle et sessions temporaires : exécution directe par `POST /api/v1/commande`
(`executeur.executer`) pour morpion, maths et traduction (permissions,
préconditions, effets vérifiés, confirmation, idempotence, annulation), cycle
complet d'une session exécuteur (`session.executer`, `session.annuler`,
`session.audit`, rejeu idempotent, absence de permission) et contrôles négatifs
(budget 0, effet non vérifiable, aucune réponse HTTP 500 ni `Traceback`, jeton
obligatoire). Déterministe, sans réseau externe, sous quelques secondes.

Usage : `python3 -m unittest tools.tests.interactions.test_api_executeur -v`
"""
from __future__ import annotations

import copy
import http.client
import json
import pathlib
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

JETON = "tok-a168"
CTYPE_JSON = "application/json; charset=utf-8"


def _etat_morpion(cases=None, trait="X"):
    """État RSN morpion canonique, grille 3×3."""
    return {
        "jeu": "morpion",
        "nature": "etat",
        "corps": {
            "cases": list(cases) if cases is not None else [None] * 9,
            "taille": 3,
            "trait": trait,
        },
        "annotation": {
            "langue": "notation",
            "format": "canonique",
            "confiance": 1.0,
            "ambiguites": [],
            "surface": "",
        },
    }


def _action_morpion(case=0):
    return A.interpreter(f"jouer case:{case}", "commande-console")


def _action_maths(formule="1+1"):
    surface = json.dumps(
        {"domaine": "maths", "verbe": "calculer",
         "cible": f"formule:{formule}", "parametres": {}},
        ensure_ascii=False,
    )
    return A.interpreter(surface, "requete-http")


def _action_traduction(texte="Le chat dort."):
    return A.interpreter(
        f"traduire texte de=fr vers=en texte='{texte}'", "commande-console")


class Reponse:
    """Requête HTTP envoyée et réponse brute, pour des messages d'échec exacts."""

    def __init__(self, methode: str, chemin: str, port: int, entetes: dict,
                 corps_envoye, statut: int, entetes_reponse: dict,
                 octets: bytes, texte: str, obj) -> None:
        self.methode = methode
        self.chemin = chemin
        self.port = port
        self.entetes = entetes
        self.corps_envoye = corps_envoye
        self.statut = statut
        self.entetes_reponse = entetes_reponse
        self.octets = octets
        self.texte = texte
        self.json = obj

    def contexte(self) -> str:
        return (f"REQUÊTE {self.methode} http://127.0.0.1:{self.port}{self.chemin} "
                f"entetes={self.entetes} corps={self.corps_envoye!r} | "
                f"RÉPONSE HTTP {self.statut} "
                f"entetes={self.entetes_reponse} corps={self.texte[:500]!r}")


class TestApiExecuteur(unittest.TestCase):
    """Exécution HTTP (directe et session) de `tools/interactions/executeur.py`."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a168_")
        cls.socle = pathlib.Path(cls.temp.name) / "socle.jsonl"
        cls.sessions = pathlib.Path(cls.temp.name) / "sessions.json"
        C.configurer(socle_path=str(cls.socle), sessions_path=str(cls.sessions),
                     reinitialiser_store=True)
        cls.srv = S.creer_serveur("127.0.0.1", 0, jeton=JETON,
                                  socle_path=str(cls.socle),
                                  sessions_path=str(cls.sessions))
        cls.port = cls.srv.server_address[1]
        cls.auth = {"Authorization": "Bearer " + JETON}
        cls.fil = threading.Thread(target=cls.srv.serve_forever, daemon=True,
                                   name="serveur-a168-executeur")
        cls.fil.start()
        time.sleep(0.05)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.srv.shutdown()
        cls.srv.server_close()
        cls.fil.join(timeout=5)
        echec = None
        if cls.fil.is_alive():
            echec = AssertionError(
                "thread du serveur A168 encore actif après shutdown/server_close")
        try:
            C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)
        finally:
            cls.temp.cleanup()
        if echec is not None:
            raise echec

    # -- aides -------------------------------------------------------------
    def _appel(self, methode: str, chemin: str, corps=None,
               entetes: dict | None = None) -> Reponse:
        entetes_envoyes = dict(entetes or {})
        if corps is None:
            data_envoyee = None
        elif isinstance(corps, bytes):
            data_envoyee = corps
        elif isinstance(corps, str):
            data_envoyee = corps.encode("utf-8")
        else:
            data_envoyee = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            entetes_envoyes.setdefault("Content-Type", "application/json")
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            conn.request(methode, chemin, body=data_envoyee,
                         headers=entetes_envoyes)
            rep = conn.getresponse()
            brut = rep.read()
            statut = rep.status
            hs = {k.lower(): v for k, v in rep.getheaders()}
        finally:
            conn.close()
        try:
            texte = brut.decode("utf-8")
        except UnicodeDecodeError as exc:
            self.fail(
                f"REQUÊTE {methode} http://127.0.0.1:{self.port}{chemin} "
                f"entetes={entetes_envoyes} corps={corps!r} | RÉPONSE HTTP "
                f"{statut} non décodable UTF-8 strict : {exc} ; "
                f"octets={brut[:120]!r}")
        obj = self._verifier_invariants(
            methode, chemin, entetes_envoyes, corps, statut, hs, texte)
        return Reponse(methode, chemin, self.port, entetes_envoyes, corps,
                       statut, hs, brut, texte, obj)

    def _verifier_invariants(self, methode: str, chemin: str, entetes: dict,
                             corps, statut: int, hs: dict, texte: str):
        contexte = (f"REQUÊTE {methode} http://127.0.0.1:{self.port}{chemin} "
                    f"entetes={entetes} corps={corps!r} | RÉPONSE HTTP {statut} "
                    f"corps={texte[:500]!r}")
        self.assertNotEqual(statut, 500,
                            f"{contexte} — réponse HTTP 500 interdite")
        for interdit in ("Traceback", "Internal Server Error"):
            self.assertNotIn(
                interdit, texte,
                f"{contexte} — trace d'exception Python interdite : {interdit!r}")
        self.assertNotIn(JETON, texte,
                         f"{contexte} — fuite du jeton dans le corps")
        for nom, valeur in hs.items():
            self.assertNotIn(
                JETON, str(valeur),
                f"{contexte} — fuite du jeton dans l'en-tête {nom}")
        ctype = hs.get("content-type", "")
        if not ctype.startswith("application/json"):
            return None
        try:
            obj = json.loads(texte)
        except json.JSONDecodeError as exc:
            self.fail(f"{contexte} — réponse JSON invalide : {exc}")
        self.assertIsInstance(obj, dict, f"{contexte} — objet JSON attendu")
        self.assertIn("schema", obj, f"{contexte} — champ 'schema' absent")
        self.assertIn("statut", obj, f"{contexte} — champ 'statut' absent")
        self.assertIsInstance(obj["schema"], str,
                              f"{contexte} — 'schema' doit être une chaîne")
        self.assertTrue(obj["schema"], f"{contexte} — 'schema' vide")
        self.assertIsInstance(obj["statut"], str,
                              f"{contexte} — 'statut' doit être une chaîne")
        self.assertTrue(obj["statut"], f"{contexte} — 'statut' vide")
        if obj["statut"] == "refus":
            refus = obj.get("refus")
            self.assertIsInstance(
                refus, dict, f"{contexte} — refus non nommé (objet 'refus' attendu)")
            self.assertIsInstance(
                refus.get("code"), str,
                f"{contexte} — refus nommé sans 'code' chaîne")
            self.assertTrue(refus.get("code"),
                            f"{contexte} — refus nommé avec 'code' vide")
            self.assertIsInstance(
                refus.get("message"), str,
                f"{contexte} — refus nommé sans 'message' chaîne")
            self.assertTrue(refus.get("message"),
                            f"{contexte} — refus nommé avec 'message' vide")
        return obj

    def _commande(self, commande: str, params: dict,
                  entetes: dict | None = None) -> Reponse:
        requete = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": commande, "params": params}
        return self._appel("POST", "/api/v1/commande", requete,
                           entetes=self.auth if entetes is None else entetes)

    def _exiger_statut(self, rep: Reponse, attendu: int) -> None:
        self.assertEqual(
            rep.statut, attendu,
            f"{rep.contexte()} — attendu HTTP {attendu}, obtenu {rep.statut}")

    def _exiger_ok(self, rep: Reponse) -> None:
        self._exiger_statut(rep, 200)
        self.assertIsNotNone(rep.json, f"{rep.contexte()} — réponse JSON attendue")
        self.assertEqual(
            rep.json.get("statut"), "ok",
            f"{rep.contexte()} — attendu statut='ok', "
            f"obtenu {rep.json.get('statut')!r}")

    def _exiger_refus(self, rep: Reponse, statut_attendu: int,
                      code_attendu: str) -> None:
        self._exiger_statut(rep, statut_attendu)
        self.assertIsNotNone(rep.json, f"{rep.contexte()} — réponse JSON attendue")
        self.assertEqual(
            rep.json.get("statut"), "refus",
            f"{rep.contexte()} — attendu statut='refus', "
            f"obtenu {rep.json.get('statut')!r}")
        refus = rep.json.get("refus") or {}
        self.assertEqual(
            refus.get("code"), code_attendu,
            f"{rep.contexte()} — attendu refus.code={code_attendu!r}, "
            f"obtenu {refus.get('code')!r}")

    def _journal_session(self, sid: str) -> list:
        rep = self._appel("GET", f"/api/v1/sessions/{sid}/audit",
                          entetes=self.auth)
        self._exiger_ok(rep)
        env = rep.json.get("resultat") or {}
        self.assertEqual(env.get("operation"), "audit",
                         f"{rep.contexte()} — opération audit attendue")
        inner = env.get("resultat") or {}
        self.assertEqual(inner.get("schema"), "drave.execution",
                         f"{rep.contexte()} — audit d'exécution attendu")
        journal = inner.get("journal")
        self.assertIsInstance(journal, list,
                              f"{rep.contexte()} — journal d'audit liste attendue")
        return journal

    # -- 1) exécution directe morpion --------------------------------------
    def test_01_execution_directe_morpion(self) -> None:
        action = _action_morpion(0)
        etat = _etat_morpion()
        rep = self._commande(
            "executeur.executer",
            {"action": action, "etat": etat, "permissions": ["partie.jouer"]})
        self._exiger_ok(rep)
        res = rep.json.get("resultat") or {}
        self.assertEqual(res.get("capacite"), "morpion.jouer",
                         f"{rep.contexte()} — capacité morpion.jouer attendue")
        self.assertEqual(res.get("ok"), True,
                         f"{rep.contexte()} — résultat ok attendu")
        self.assertIsInstance(res.get("execution_id"), str,
                              f"{rep.contexte()} — execution_id attendu")
        self.assertTrue(res.get("execution_id"),
                        f"{rep.contexte()} — execution_id vide")
        self.assertEqual(res.get("annulable"), True,
                         f"{rep.contexte()} — morpion annulable attendu")
        self.assertIs(res.get("rejoue"), False,
                      f"{rep.contexte()} — premier passage non rejoué attendu")
        self.assertEqual(res.get("etat_avant"), etat,
                         f"{rep.contexte()} — etat_avant doit être l'état fourni")
        effets = res.get("effets")
        self.assertIsInstance(effets, list,
                              f"{rep.contexte()} — liste d'effets attendue")
        self.assertEqual(len(effets), 1,
                         f"{rep.contexte()} — un effet vérifié attendu")
        effet = effets[0]
        self.assertEqual(effet.get("code"), "pose_symbole",
                         f"{rep.contexte()} — effet pose_symbole attendu")
        self.assertIs(effet.get("verifie"), True,
                      f"{rep.contexte()} — effet non vérifié")
        preuve = effet.get("preuve") or {}
        self.assertEqual(preuve.get("case"), 0,
                         f"{rep.contexte()} — preuve case:0 attendue")
        self.assertEqual(preuve.get("symbole"), "X",
                         f"{rep.contexte()} — preuve symbole X attendu")
        etat_apres = res.get("etat_apres") or {}
        corps = etat_apres.get("corps") or {}
        cases = corps.get("cases") or []
        self.assertEqual(len(cases), 9,
                         f"{rep.contexte()} — grille de 9 cases attendue")
        self.assertEqual(cases[0], "X",
                         f"{rep.contexte()} — la case 0 doit contenir X")
        self.assertEqual(cases[1:], [None] * 8,
                         f"{rep.contexte()} — les autres cases doivent rester vides")
        self.assertEqual(corps.get("trait"), "O",
                         f"{rep.contexte()} — le trait doit passer à O")
        self.assertEqual(etat_apres.get("empreinte"),
                         preuve.get("empreinte_apres"),
                         f"{rep.contexte()} — empreinte d'état après absente ou divergente")

    def test_02_execution_directe_refus(self) -> None:
        action = _action_morpion(0)
        etat = _etat_morpion()
        # Permission absente.
        rep = self._commande(
            "executeur.executer",
            {"action": action, "etat": etat, "permissions": []})
        self._exiger_refus(rep, 422, "PERMISSION_REFUSEE")
        self.assertIs((rep.json.get("resultat") or {}).get("ok"), False,
                      f"{rep.contexte()} — résultat en refus attendu")
        # Précondition fausse : case déjà occupée.
        etat_occupe = _etat_morpion(["X"] + [None] * 8, trait="O")
        rep = self._commande(
            "executeur.executer",
            {"action": action, "etat": etat_occupe,
             "permissions": ["partie.jouer"]})
        self._exiger_refus(rep, 422, "PRECONDITION_FAUSSE")
        res = rep.json.get("resultat") or {}
        self.assertIs(res.get("ok"), False,
                      f"{rep.contexte()} — résultat en refus attendu")
        self.assertNotIn("etat_apres", res,
                         f"{rep.contexte()} — aucun état après ne doit être rendu")
        # Actions invalides.
        actions_invalides = [
            ("non_objet", "pas-une-action"),
            ("sans_corps", {"capacite": "morpion.jouer"}),
            ("capacite_inconnue", {"capacite": "inconnue", "corps": {}}),
            ("enveloppe_refus", {"ok": False, "refus": {"code": "X",
                                                        "message": "X"}}),
        ]
        for nom, action_invalide in actions_invalides:
            with self.subTest(action=nom):
                rep = self._commande(
                    "executeur.executer",
                    {"action": action_invalide, "etat": etat,
                     "permissions": ["partie.jouer"]})
                self._exiger_refus(rep, 422, "ACTION_INVALIDE")

    def test_03_idempotence_et_annulation_directe(self) -> None:
        action = _action_morpion(4)
        etat = _etat_morpion()
        params = {"action": action, "etat": etat,
                  "permissions": ["partie.jouer"]}
        rep1 = self._commande("executeur.executer", params)
        self._exiger_ok(rep1)
        res1 = rep1.json.get("resultat") or {}
        rep2 = self._commande("executeur.executer", params)
        self._exiger_ok(rep2)
        res2 = rep2.json.get("resultat") or {}
        self.assertIsInstance(res2.get("rejoue"), bool,
                              f"{rep2.contexte()} — champ rejoue booléen attendu")
        if res2.get("rejoue") is True:
            self.assertEqual(res2.get("etat_apres"), res1.get("etat_apres"),
                             f"{rep2.contexte()} — rejeu avec état différent")
            self.assertEqual(res2.get("execution_id"), res1.get("execution_id"),
                             f"{rep2.contexte()} — rejeu avec execution_id différent")
        else:
            # Écart observé : `executeur.executer` instancie un `Executeur`
            # éphémère par requête ; le rejeu direct HTTP rend `rejoue: false`.
            # L'idempotence réelle est couverte via la session exécuteur
            # (journal persistant) dans `test_06_session_executeur_cycle`.
            self.assertIs(res2.get("rejoue"), False,
                          f"{rep2.contexte()} — rejoue doit être booléen")
            self.assertEqual(res2.get("etat_apres"), res1.get("etat_apres"),
                             f"{rep2.contexte()} — l'état calculé doit être identique")
        # Il n'existe pas de commande `executeur.annuler` : l'annulation passe
        # par une session exécuteur (`session.annuler`).
        rep = self._commande(
            "executeur.annuler",
            {"execution_id": res1.get("execution_id")})
        self._exiger_refus(rep, 400, "COMMANDE_INCONNUE")

    # -- 2) capacités maths et traduction ----------------------------------
    def test_04_maths_calculer_direct(self) -> None:
        action = _action_maths("1+1")
        etat = {"jeu": "maths", "nature": "etat", "corps": {}}
        rep = self._commande(
            "executeur.executer",
            {"action": action, "etat": etat,
             "permissions": ["maths.calculer"]})
        self._exiger_ok(rep)
        res = rep.json.get("resultat") or {}
        self.assertEqual(res.get("capacite"), "maths.calculer",
                         f"{rep.contexte()} — capacité maths.calculer attendue")
        self.assertIs(res.get("rejoue"), False,
                      f"{rep.contexte()} — premier passage non rejoué attendu")
        self.assertIs(res.get("annulable"), False,
                      f"{rep.contexte()} — maths.calculer non annulable attendu")
        effets = res.get("effets") or []
        self.assertEqual(len(effets), 1,
                         f"{rep.contexte()} — un effet vérifié attendu")
        effet = effets[0]
        self.assertEqual(effet.get("code"), "resultat_calcule",
                         f"{rep.contexte()} — effet resultat_calcule attendu")
        self.assertIs(effet.get("verifie"), True,
                      f"{rep.contexte()} — effet non vérifié")
        preuve = effet.get("preuve") or {}
        self.assertEqual(preuve.get("formule"), "1+1",
                         f"{rep.contexte()} — preuve formule 1+1 attendue")
        self.assertEqual(preuve.get("resultat"), {"regime": "exact", "valeur": "2"},
                         f"{rep.contexte()} — résultat exact 2 attendu")
        etat_apres = res.get("etat_apres") or {}
        self.assertEqual(etat_apres.get("corps"), {},
                         f"{rep.contexte()} — corps d'état maths conservé attendu")
        self.assertEqual((etat_apres.get("maths") or {}).get("formule"), "1+1",
                         f"{rep.contexte()} — formule stockée dans l'état après")
        # Permission absente.
        rep = self._commande(
            "executeur.executer", {"action": action, "etat": etat,
                                   "permissions": []})
        self._exiger_refus(rep, 422, "PERMISSION_REFUSEE")
        # Formule invalide : précondition fausse nommée, pas de 500.
        action_bad = _action_maths("2+*")
        rep = self._commande(
            "executeur.executer",
            {"action": action_bad, "etat": etat,
             "permissions": ["maths.calculer"]})
        self._exiger_refus(rep, 422, "PRECONDITION_FAUSSE")

    def test_05_traduction_directe(self) -> None:
        action = _action_traduction()
        etat = {}
        # Permission absente : refus avant la confirmation.
        rep = self._commande(
            "executeur.executer", {"action": action, "etat": etat,
                                   "permissions": []})
        self._exiger_refus(rep, 422, "PERMISSION_REFUSEE")
        # Confirmation requise (absente puis explicitement fausse).
        for params in (
            {"action": action, "etat": etat,
             "permissions": ["traduction.traduire"]},
            {"action": action, "etat": etat,
             "permissions": ["traduction.traduire"], "confirmation": False},
        ):
            rep = self._commande("executeur.executer", params)
            self._exiger_refus(rep, 422, "CONFIRMATION_REQUISE")
        # Confirmation acceptée : le handler exige un client de vérification
        # d'effet, non fournissable par le contexte JSON HTTP ; refus nommé
        # explicite, aucune exécution forcée.
        rep = self._commande(
            "executeur.executer",
            {"action": action, "etat": etat,
             "permissions": ["traduction.traduire"], "confirmation": True})
        self._exiger_refus(rep, 422, "EFFET_NON_VERIFIABLE")
        res = rep.json.get("resultat") or {}
        self.assertIs(res.get("ok"), False,
                      f"{rep.contexte()} — résultat en refus attendu")
        self.assertIn("client", (rep.json.get("refus") or {}).get("message", ""),
                      f"{rep.contexte()} — refus client de vérification attendu")

    # -- 3) session exécuteur via HTTP -------------------------------------
    def test_06_session_executeur_cycle(self) -> None:
        action = _action_morpion(0)
        etat0 = _etat_morpion()
        rep = self._appel(
            "POST", "/api/v1/sessions",
            {"genre": "executeur", "permissions": ["partie.jouer"],
             "etat": etat0},
            entetes=self.auth)
        self._exiger_ok(rep)
        creation = rep.json.get("resultat") or {}
        sid = creation.get("session_id")
        self.assertIsInstance(sid, str, f"{rep.contexte()} — session_id attendu")
        self.assertTrue(sid, f"{rep.contexte()} — session_id vide")
        self.assertEqual(creation.get("genre"), "executeur",
                         f"{rep.contexte()} — genre executeur attendu")
        self.assertEqual(creation.get("permissions"), ["partie.jouer"],
                         f"{rep.contexte()} — permissions de session attendues")
        sid2 = None
        try:
            # Exécution initiale.
            rep = self._appel(
                "POST", f"/api/v1/sessions/{sid}/executer",
                {"action": action}, entetes=self.auth)
            self._exiger_ok(rep)
            env = rep.json.get("resultat") or {}
            self.assertEqual(env.get("operation"), "executer",
                             f"{rep.contexte()} — opération exécuter attendue")
            self.assertIs(env.get("ok"), True,
                          f"{rep.contexte()} — session ok attendu")
            exec1 = env.get("resultat") or {}
            self.assertIs(exec1.get("ok"), True,
                          f"{rep.contexte()} — exécution ok attendue")
            self.assertIs(exec1.get("rejoue"), False,
                          f"{rep.contexte()} — premier passage non rejoué attendu")
            exid = exec1.get("execution_id")
            self.assertIsInstance(exid, str,
                                  f"{rep.contexte()} — execution_id attendu")
            self.assertTrue(exid, f"{rep.contexte()} — execution_id vide")
            self.assertEqual(exec1.get("capacite"), "morpion.jouer",
                             f"{rep.contexte()} — capacité morpion.jouer attendue")
            effets = exec1.get("effets") or []
            self.assertEqual(len(effets), 1,
                             f"{rep.contexte()} — un effet vérifié attendu")
            self.assertEqual(effets[0].get("code"), "pose_symbole",
                             f"{rep.contexte()} — effet pose_symbole attendu")
            self.assertIs(effets[0].get("verifie"), True,
                          f"{rep.contexte()} — effet non vérifié")
            etat1 = exec1.get("etat_apres") or {}
            self.assertEqual(env.get("etat"), etat1,
                             f"{rep.contexte()} — état de session après exécution")
            self.assertEqual(((etat1.get("corps") or {}).get("cases") or [None])[0],
                             "X",
                             f"{rep.contexte()} — case 0 doit contenir X")
            # Audit après exécution.
            journal = self._journal_session(sid)
            self.assertEqual(len(journal), 1,
                             f"journal d'audit : 1 entrée attendue, obtenu {journal}")
            entree = journal[0]
            self.assertEqual(entree.get("execution_id"), exid)
            self.assertEqual(entree.get("capacite"), "morpion.jouer")
            self.assertIs(entree.get("rejoue"), False)
            self.assertIs(entree.get("ok"), True)
            # Annulation : état restauré.
            rep = self._appel(
                "POST", f"/api/v1/sessions/{sid}/annuler",
                {"execution_id": exid}, entetes=self.auth)
            self._exiger_ok(rep)
            env_ann = rep.json.get("resultat") or {}
            self.assertIs(env_ann.get("ok"), True,
                          f"{rep.contexte()} — annulation ok attendue")
            self.assertEqual(env_ann.get("etat"), etat0,
                             f"{rep.contexte()} — état initial non restauré")
            ann = env_ann.get("resultat") or {}
            self.assertIs(ann.get("ok"), True,
                          f"{rep.contexte()} — résultat d'annulation ok attendu")
            self.assertEqual(ann.get("etat_avant"), etat1,
                             f"{rep.contexte()} — etat_avant d'annulation attendu")
            self.assertEqual(ann.get("etat_apres"), etat0,
                             f"{rep.contexte()} — etat_apres d'annulation attendu")
            journal = self._journal_session(sid)
            self.assertEqual(len(journal), 2,
                             f"journal d'audit : 2 entrées attendues, obtenu {journal}")
            self.assertIs(journal[-1].get("annulation"), True)
            self.assertEqual(journal[-1].get("execution_id"), exid)
            self.assertIs(journal[-1].get("ok"), True)
            # Rejeu de la même action sur l'état restauré : idempotence.
            rep = self._appel(
                "POST", f"/api/v1/sessions/{sid}/executer",
                {"action": action}, entetes=self.auth)
            self._exiger_ok(rep)
            env2 = rep.json.get("resultat") or {}
            exec2 = env2.get("resultat") or {}
            self.assertIs(exec2.get("ok"), True,
                          f"{rep.contexte()} — rejeu ok attendu")
            self.assertIs(exec2.get("rejoue"), True,
                          f"{rep.contexte()} — rejeu idempotent attendu")
            self.assertEqual(exec2.get("execution_id"), exid,
                             f"{rep.contexte()} — execution_id rejoué attendu")
            self.assertEqual(exec2.get("etat_apres"), etat1,
                             f"{rep.contexte()} — état après rejeu divergente")
            self.assertEqual(env2.get("etat"), etat1,
                             f"{rep.contexte()} — état de session après rejeu")
            journal = self._journal_session(sid)
            self.assertEqual(len(journal), 3,
                             f"journal d'audit : 3 entrées attendues, obtenu {journal}")
            self.assertIs(journal[-1].get("rejoue"), True)
            self.assertEqual(journal[-1].get("execution_id"), exid)
            self.assertEqual(journal[-1].get("capacite"), "morpion.jouer")
            self.assertIs(journal[-1].get("ok"), True)
            # Session sans permission : refus, même si la requête tente
            # d'élargir les permissions dans le contexte.
            rep = self._appel(
                "POST", "/api/v1/sessions",
                {"genre": "executeur", "permissions": []}, entetes=self.auth)
            self._exiger_ok(rep)
            sid2 = (rep.json.get("resultat") or {}).get("session_id")
            self.assertIsInstance(sid2, str,
                                  f"{rep.contexte()} — session_id attendu")
            rep = self._appel(
                "POST", f"/api/v1/sessions/{sid2}/executer",
                {"action": action,
                 "contexte": {"permissions": ["partie.jouer"]}},
                entetes=self.auth)
            self._exiger_refus(rep, 422, "PERMISSION_REFUSEE")
            self.assertIs((rep.json.get("resultat") or {}).get("ok"), False,
                          f"{rep.contexte()} — session en refus attendue")
            journal = self._journal_session(sid2)
            self.assertEqual(len(journal), 1,
                             f"journal d'audit sid2 : 1 entrée attendue, obtenu {journal}")
            self.assertIs(journal[0].get("ok"), False)
            self.assertEqual(journal[0].get("code"), "PERMISSION_REFUSEE")
            # Annulation inconnue : refus nommé.
            rep = self._appel(
                "POST", f"/api/v1/sessions/{sid2}/annuler",
                {"execution_id": "exec-inconnue"}, entetes=self.auth)
            self._exiger_refus(rep, 422, "ANNULATION_INCONNUE")
        finally:
            for ident in (sid, sid2):
                if ident:
                    rep = self._appel("DELETE", f"/api/v1/sessions/{ident}",
                                      entetes=self.auth)
                    self._exiger_ok(rep)

    # -- 4) contrôles négatifs et jeton ------------------------------------
    def test_07_controles_negatifs(self) -> None:
        action = _action_morpion(0)
        etat = _etat_morpion()
        # Budget 0 : refus nommé.
        rep = self._commande(
            "executeur.executer",
            {"action": action, "etat": etat,
             "permissions": ["partie.jouer"], "budget": 0})
        self._exiger_refus(rep, 422, "BUDGET_DEPASSE")
        # Effet déclaré non vérifiable : refus nommé par défaut.
        action_effet = copy.deepcopy(action)
        action_effet["effets"] = [{"code": "pose_symbole", "verifiable": False}]
        rep = self._commande(
            "executeur.executer",
            {"action": action_effet, "etat": etat,
             "permissions": ["partie.jouer"]})
        self._exiger_refus(rep, 422, "EFFET_NON_VERIFIABLE")
        # Action impossible / invalide : refus nommé, pas de 500 ni de trace.
        rep = self._commande(
            "executeur.executer",
            {"action": {"capacite": "inconnue", "corps": {}},
             "etat": etat, "permissions": ["partie.jouer"]})
        self._exiger_refus(rep, 422, "ACTION_INVALIDE")
        self.assertNotEqual(rep.statut, 500,
                            f"{rep.contexte()} — HTTP 500 interdit")
        self.assertNotIn("Traceback", rep.texte,
                         f"{rep.contexte()} — Traceback interdit")
        self.assertNotIn("Internal Server Error", rep.texte,
                         f"{rep.contexte()} — erreur interne interdite")

    def test_08_jeton_requis_et_refuse(self) -> None:
        etat = _etat_morpion()
        params = {"action": _action_morpion(0), "etat": etat,
                  "permissions": ["partie.jouer"]}
        # Endpoint de commande sans jeton → 401.
        rep = self._commande("executeur.executer", params, entetes={})
        self._exiger_refus(rep, 401, "JETON_MANQUANT")
        # Mauvais jeton → 403.
        rep = self._commande(
            "executeur.executer", params,
            entetes={"Authorization": "Bearer mauvais-jeton"})
        self._exiger_refus(rep, 403, "JETON_REFUSE")
        # Endpoint de session d'exécution sans jeton → 401.
        rep = self._appel(
            "POST", "/api/v1/sessions/sess-a168/executer",
            {"action": params["action"]}, entetes={})
        self._exiger_refus(rep, 401, "JETON_MANQUANT")
        # Avec le bon jeton, l'endpoint répond normalement.
        rep = self._commande("executeur.executer", params)
        self._exiger_ok(rep)
        self.assertEqual(
            (rep.entetes_reponse or {}).get("content-type"), CTYPE_JSON,
            f"{rep.contexte()} — Content-Type JSON attendu")


if __name__ == "__main__":
    unittest.main(verbosity=2)
