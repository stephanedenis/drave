#!/usr/bin/env python3
"""test_api_enveloppes_valides.py — A248 : toutes les réponses HTTP JSON sont conformes.

Sur un serveur éphémère (`127.0.0.1:0`, jeton `tok-a248`, socle et sessions temporaires),
vérifie via `validation.valider_enveloppe` que chaque réponse JSON du serveur est une
enveloppe `drave.reponse` valide, que les refus sont nommés (`code` + `message`), que les
réponses intérieures portant un `schema` `drave.*` sont valides, et qu'aucune réponse ne
contient de 500 ni de trace d'exception. Couvre les routes GET, toutes les commandes POST
demandées, les routes REST de sessions, les contrôles négatifs d'authentification/requête
et les contrôles négatifs du validateur (dont A228 : `true` booléen refusé pour `version`).

Déterministe, sans réseau externe, sous quelques secondes.

Usage : `python3 -m unittest tools.tests.interactions.test_api_enveloppes_valides -v`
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

from tools.interactions import validation as V  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

JETON = "tok-a248"
AUTH = {"Authorization": "Bearer " + JETON}
SURFACE_MARKDOWN = "# Titre\n\n> Un paragraphe\n"
CORPS_MARKDOWN = {"type": "document", "titre": "T", "paragraphes": ["x"], "liste": []}
ETAT_MORPION = {
    "jeu": "morpion",
    "nature": "etat",
    "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
    "annotation": {"langue": "notation", "format": "canonique",
                   "confiance": 1.0, "ambiguites": [], "surface": ""},
}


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


class TestApiEnveloppesValides(unittest.TestCase):
    """Conformité JSON Schema de toutes les réponses HTTP de l'API locale (A248)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a248_")
        cls.socle = pathlib.Path(cls.temp.name) / "socle.jsonl"
        cls.sessions = pathlib.Path(cls.temp.name) / "sessions.json"
        C.configurer(socle_path=str(cls.socle), sessions_path=str(cls.sessions),
                     reinitialiser_store=True)
        cls.srv = S.creer_serveur("127.0.0.1", 0, jeton=JETON,
                                  socle_path=str(cls.socle),
                                  sessions_path=str(cls.sessions))
        cls.port = cls.srv.server_address[1]
        cls.schemas = V.charger_schemas()
        cls.fil = threading.Thread(target=cls.srv.serve_forever, daemon=True,
                                   name="serveur-a248-enveloppes")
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
                "thread du serveur encore actif après shutdown/server_close")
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
            data = None
        elif isinstance(corps, bytes):
            data = corps
        elif isinstance(corps, str):
            data = corps.encode("utf-8")
        else:
            data = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            entetes_envoyes.setdefault("Content-Type", "application/json")
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            conn.request(methode, chemin, body=data, headers=entetes_envoyes)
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
                f"entetes={entetes_envoyes} corps={corps!r} | RÉPONSE HTTP {statut} "
                f"non décodable UTF-8 strict : {exc} ; octets={brut[:120]!r}")
        obj = None
        if hs.get("content-type", "").startswith("application/json"):
            try:
                obj = json.loads(texte)
            except json.JSONDecodeError as exc:
                self.fail(
                    f"REQUÊTE {methode} http://127.0.0.1:{self.port}{chemin} "
                    f"entetes={entetes_envoyes} corps={corps!r} | RÉPONSE HTTP {statut} "
                    f"JSON invalide : {exc} ; corps={texte[:500]!r}")
        return Reponse(methode, chemin, self.port, entetes_envoyes, corps, statut,
                       hs, brut, texte, obj)

    def _verifier_objets_imbriques(self, valeur, chemin: str, ctx: str) -> None:
        """Valide tout objet portant un `schema` drave.*, où qu'il soit dans la réponse."""
        if isinstance(valeur, dict):
            schema = valeur.get("schema")
            if isinstance(schema, str) and schema.startswith("drave."):
                ok, erreurs = V.valider_enveloppe(valeur, self.schemas)
                with self.subTest(schema=schema, chemin=chemin):
                    self.assertTrue(
                        ok,
                        f"{ctx} — objet imbriqué {chemin} (schema={schema!r}) "
                        f"invalide : {' ; '.join(erreurs)}")
            for cle, sous_valeur in valeur.items():
                self._verifier_objets_imbriques(sous_valeur, f"{chemin}.{cle}", ctx)
        elif isinstance(valeur, list):
            for indice, sous_valeur in enumerate(valeur):
                self._verifier_objets_imbriques(sous_valeur,
                                                f"{chemin}[{indice}]", ctx)

    def _verifier_enveloppe(self, rep: Reponse, statut_attendu: int | None = None,
                            statut_json: str | None = None,
                            code_refus: str | None = None) -> dict:
        ctx = rep.contexte()
        if statut_attendu is not None:
            self.assertEqual(
                rep.statut, statut_attendu,
                f"{ctx} — attendu HTTP {statut_attendu}, obtenu {rep.statut}")
        self.assertNotEqual(rep.statut, 500, f"{ctx} — HTTP 500 interdit")
        for interdit in ("Traceback", "Internal Server Error"):
            self.assertNotIn(
                interdit, rep.texte,
                f"{ctx} — trace d'exception interdite : {interdit!r}")
        self.assertIsInstance(rep.json, dict, f"{ctx} — enveloppe JSON objet attendue")
        ok, erreurs = V.valider_enveloppe(rep.json, self.schemas)
        self.assertTrue(
            ok, f"{ctx} — enveloppe drave.reponse invalide : {' ; '.join(erreurs)}")
        if statut_json is not None:
            self.assertEqual(
                rep.json.get("statut"), statut_json,
                f"{ctx} — attendu statut={statut_json!r}, "
                f"obtenu {rep.json.get('statut')!r}")
        refus = rep.json.get("refus")
        if rep.json.get("statut") == "refus":
            self.assertIsInstance(
                refus, dict, f"{ctx} — refus nommé (objet) attendu")
            self.assertIsInstance(
                refus.get("code"), str, f"{ctx} — refus sans code chaîne")
            self.assertTrue(refus.get("code"), f"{ctx} — refus avec code vide")
            self.assertIsInstance(
                refus.get("message"), str, f"{ctx} — refus sans message chaîne")
            self.assertTrue(refus.get("message"), f"{ctx} — refus avec message vide")
            if code_refus is not None:
                self.assertEqual(
                    refus.get("code"), code_refus,
                    f"{ctx} — attendu refus.code={code_refus!r}, "
                    f"obtenu {refus.get('code')!r}")
        else:
            self.assertIsNone(
                refus,
                f"{ctx} — refus doit être null pour statut "
                f"{rep.json.get('statut')!r}")
        self._verifier_objets_imbriques(rep.json, "$", ctx)
        return rep.json

    def _poster_commande(self, commande: str, params: dict,
                         statut_attendu: int = 200,
                         statut_json: str = "ok",
                         code_refus: str | None = None) -> dict:
        corps = {"schema": C.SCHEMA_REQUETE, "version": 1,
                 "commande": commande, "params": params}
        rep = self._appel("POST", "/api/v1/commande", corps, entetes=AUTH)
        return self._verifier_enveloppe(rep, statut_attendu, statut_json, code_refus)

    def _action_morpion(self) -> dict:
        corps = {"schema": C.SCHEMA_REQUETE, "version": 1,
                 "commande": "action.interpreter",
                 "params": {"surface": "jouer case:4",
                            "format": "commande-console"}}
        rep = self._appel("POST", "/api/v1/commande", corps, entetes=AUTH)
        obj = self._verifier_enveloppe(rep, 200, "ok")
        return obj["resultat"]

    # -- 1) routes GET -----------------------------------------------------
    def test_01_get_routes_json_et_html(self) -> None:
        for chemin in ("/api/v1/sante", "/api/v1/version",
                       "/api/v1/capacites", "/api/v1/diagnostic"):
            with self.subTest(route=chemin):
                rep = self._appel("GET", chemin, entetes=AUTH)
                obj = self._verifier_enveloppe(rep, 200, "ok")
                if chemin == "/api/v1/diagnostic":
                    self.assertEqual(
                        (obj.get("resultat") or {}).get("schema"),
                        "drave.diagnostic",
                        f"{rep.contexte()} — résultat drave.diagnostic attendu")
        rep = self._appel("GET", "/")
        self.assertEqual(rep.statut, 200, rep.contexte())
        ctype = rep.entetes_reponse.get("content-type", "")
        self.assertNotIn("application/json", ctype,
                         f"{rep.contexte()} — GET / doit rester du HTML non JSON")
        self.assertIn("text/html", ctype,
                      f"{rep.contexte()} — Content-Type HTML attendu")
        self.assertIn("<html", rep.texte.lower(),
                      f"{rep.contexte()} — corps HTML attendu")
        rep = self._appel("GET", "/inconnu", entetes=AUTH)
        self._verifier_enveloppe(rep, 404, "refus", "CHEMIN_INCONNU")

    # -- 2) commandes POST -------------------------------------------------
    def test_02_post_commandes_enveloppes(self) -> None:
        self._poster_commande("sante", {})
        self._poster_commande("version", {})
        self._poster_commande(
            "format.lire",
            {"surface": SURFACE_MARKDOWN, "format": "markdown"})
        self._poster_commande(
            "format.rendre", {"corps": CORPS_MARKDOWN, "format": "markdown"})
        action = self._action_morpion()
        self._poster_commande("module.route", {"format": "markdown"})
        self._poster_commande("socle.enregistrer", {"texte": "dragon"})
        self._poster_commande("socle.enregistrer", {"texte": "le dragon"})
        self._poster_commande(
            "promotion.detecter", {"textes": ["dragon", "le dragon"]})
        self._poster_commande(
            "promotion.promouvoir",
            {"textes": ["dragon", "le dragon"], "ecart": "dragon",
             "fait": {"porte": True, "controle_negatif": True}})
        obj = self._poster_commande("session.creer", {})
        sid = obj["resultat"]["session_id"]
        self._poster_commande(
            "session.evenement",
            {"session_id": sid,
             "evenement": {"type": "demande", "surface": "jouer case:4",
                           "format": "commande-console"}})
        self._poster_commande("session.lister", {})
        obj = self._poster_commande(
            "session.creer",
            {"genre": "executeur", "permissions": ["partie.jouer"],
             "etat": ETAT_MORPION})
        sid_exec = obj["resultat"]["session_id"]
        obj = self._poster_commande(
            "session.executer",
            {"session_id": sid_exec, "action": action})
        execution_id = obj["resultat"]["resultat"]["execution_id"]
        self._poster_commande(
            "session.annuler",
            {"session_id": sid_exec, "execution_id": execution_id})
        self._poster_commande("session.audit", {"session_id": sid_exec})
        self._poster_commande("session.fermer", {"session_id": sid_exec})
        self._poster_commande(
            "executeur.executer",
            {"action": action, "etat": ETAT_MORPION,
             "permissions": ["partie.jouer"]})

    # -- 3) routes REST de sessions ---------------------------------------
    def test_03_routes_sessions_rest_enveloppes(self) -> None:
        rep = self._appel(
            "POST", "/api/v1/sessions",
            {"genre": "interaction", "max_noeuds": 10}, entetes=AUTH)
        obj = self._verifier_enveloppe(rep, 200, "ok")
        sid = obj["resultat"]["session_id"]
        rep = self._appel(
            "POST", f"/api/v1/sessions/{sid}/evenement",
            {"type": "demande", "surface": "jouer case:4",
             "format": "commande-console"}, entetes=AUTH)
        self._verifier_enveloppe(rep, 200, "ok")
        rep = self._appel("GET", f"/api/v1/sessions/{sid}/audit",
                          entetes=AUTH)
        self._verifier_enveloppe(rep, 200, "ok")
        rep = self._appel("DELETE", f"/api/v1/sessions/{sid}",
                          entetes=AUTH)
        self._verifier_enveloppe(rep, 200, "ok")
        action = self._action_morpion()
        rep = self._appel(
            "POST", "/api/v1/sessions",
            {"genre": "executeur", "permissions": ["partie.jouer"],
             "etat": ETAT_MORPION}, entetes=AUTH)
        obj = self._verifier_enveloppe(rep, 200, "ok")
        sid_exec = obj["resultat"]["session_id"]
        rep = self._appel(
            "POST", f"/api/v1/sessions/{sid_exec}/executer",
            {"action": action}, entetes=AUTH)
        obj = self._verifier_enveloppe(rep, 200, "ok")
        execution_id = obj["resultat"]["resultat"]["execution_id"]
        rep = self._appel(
            "POST", f"/api/v1/sessions/{sid_exec}/annuler",
            {"execution_id": execution_id}, entetes=AUTH)
        self._verifier_enveloppe(rep, 200, "ok")
        rep = self._appel("GET", f"/api/v1/sessions/{sid_exec}/audit",
                          entetes=AUTH)
        self._verifier_enveloppe(rep, 200, "ok")
        rep = self._appel("DELETE", f"/api/v1/sessions/{sid_exec}",
                          entetes=AUTH)
        self._verifier_enveloppe(rep, 200, "ok")

    # -- 4) contrôles négatifs HTTP ---------------------------------------
    def test_04_controles_negatifs_http(self) -> None:
        cas = [
            ("sans_jeton_get", "GET", "/api/v1/sante", None, None,
             401, "JETON_MANQUANT"),
            ("sans_jeton_post", "POST", "/api/v1/sessions",
             {"genre": "interaction"}, None, 401, "JETON_MANQUANT"),
            ("mauvais_jeton", "GET", "/api/v1/sante", None,
             {"Authorization": "Bearer mauvais-a248"}, 403, "JETON_REFUSE"),
            ("commande_inconnue", "POST", "/api/v1/commande",
             {"schema": C.SCHEMA_REQUETE, "version": 1,
              "commande": "commande.inconnue.a248", "params": {}},
             AUTH, 400, "COMMANDE_INCONNUE"),
            ("params_invalides", "POST", "/api/v1/commande",
             {"schema": C.SCHEMA_REQUETE, "version": 1,
              "commande": "format.lire", "params": {}},
             AUTH, 400, "PARAMS_INVALIDE"),
            ("json_casse", "POST", "/api/v1/commande", '{"commande":',
             {**AUTH, "Content-Type": "application/json"},
             400, "REQUETE_INVALIDE"),
            ("route_inconnue_get", "GET", "/api/v1/inconnu", None, AUTH,
             404, "CHEMIN_INCONNU"),
            ("route_inconnue_delete", "DELETE", "/api/v1/inconnu", None,
             AUTH, 404, "CHEMIN_INCONNU"),
            ("session_inconnue_audit", "GET",
             "/api/v1/sessions/session-a248-inconnue/audit", None, AUTH,
             422, "SESSION_INCONNUE"),
            ("session_inconnue_evenement", "POST",
             "/api/v1/sessions/session-a248-inconnue/evenement",
             {"type": "interruption"}, AUTH, 422, "SESSION_INCONNUE"),
        ]
        for nom, methode, chemin, corps, entetes, statut, code in cas:
            with self.subTest(cas=nom):
                rep = self._appel(methode, chemin, corps=corps,
                                  entetes=entetes)
                self._verifier_enveloppe(rep, statut, "refus", code)

    # -- 5) contrôles négatifs du validateur ------------------------------
    def test_05_validateur_controles_negatifs(self) -> None:
        rep = self._appel("GET", "/api/v1/sante", entetes=AUTH)
        self.assertIsInstance(rep.json, dict, rep.contexte())
        enveloppe = rep.json
        ok, erreurs = V.valider_enveloppe(enveloppe, self.schemas)
        self.assertTrue(ok, f"enveloppe réelle invalide : {erreurs}")

        corrompue = copy.deepcopy(enveloppe)
        corrompue["statut"] = "statut-inconnu"
        ok, erreurs = V.valider_enveloppe(corrompue, self.schemas)
        self.assertFalse(ok, "statut inconnu accepté par valider_enveloppe")

        corrompue = copy.deepcopy(enveloppe)
        corrompue["statut"] = "refus"
        corrompue.pop("refus", None)
        ok, erreurs = V.valider_enveloppe(corrompue, self.schemas)
        self.assertFalse(ok, "refus absent accepté par valider_enveloppe")

        corrompue = copy.deepcopy(enveloppe)
        corrompue["version"] = True
        ok, erreurs = V.valider_enveloppe(corrompue, self.schemas)
        self.assertFalse(
            ok, "A228 : version=true (booléen) doit être rejeté pour version=1")
        self.assertTrue(
            any("version" in e for e in erreurs),
            f"A228 : erreur attendue sur version, obtenu {erreurs}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
