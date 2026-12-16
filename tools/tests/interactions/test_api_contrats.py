#!/usr/bin/env python3
"""test_api_contrats.py — A42 : contrats HTTP exhaustifs de l'API locale Drave.

Tests de contrat sur un serveur éphémère (`127.0.0.1:0`) avec jeton optionnel et
socle/sessions temporaires : routes GET et en-têtes de sécurité, cycle complet des
sessions interaction et exécuteur, erreurs de chemin, méthodes et corps invalides,
sérialisation JSON (UTF-8, `schema`/`statut`, refus nommés, aucune trace d'exception,
aucune fuite du jeton) et arrêt propre sans thread bloquant. Déterministe, sans
réseau externe, sous quelques secondes.

Usage : `python3 -m unittest tools.tests.interactions.test_api_contrats -v`
"""
from __future__ import annotations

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

JETON = "jeton-contrat-a42"
CTYPE_JSON = "application/json; charset=utf-8"
CSP_ATTENDUE = ("default-src 'self'; script-src 'self'; style-src 'self'; "
                "img-src 'self'; connect-src 'self'")

ROUTES_GET = [
    ("/", "text/html; charset=utf-8", "html"),
    ("/app.js", "application/javascript; charset=utf-8", "js"),
    ("/style.css", "text/css; charset=utf-8", "css"),
    ("/api/v1/sante", CTYPE_JSON, "json"),
    ("/api/v1/version", CTYPE_JSON, "json"),
    ("/api/v1/capacites", CTYPE_JSON, "json"),
    ("/api/v1/sessions", CTYPE_JSON, "json"),
]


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


class TestApiContrats(unittest.TestCase):
    """Contrats HTTP de `tools/interfaces/serveur.py` (A42)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a42_")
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
                                   name="serveur-a42-principal")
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
                "thread du serveur principal encore actif après shutdown/server_close")
        try:
            C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)
        finally:
            cls.temp.cleanup()
        if echec is not None:
            raise echec

    # -- aides -------------------------------------------------------------
    def _appel(self, methode: str, chemin: str, corps=None, entetes: dict | None = None,
               port: int | None = None) -> Reponse:
        port = self.port if port is None else port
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
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            conn.request(methode, chemin, body=data_envoyee, headers=entetes_envoyes)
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
                f"REQUÊTE {methode} http://127.0.0.1:{port}{chemin} "
                f"entetes={entetes_envoyes} corps={corps!r} | RÉPONSE HTTP {statut} "
                f"non décodable UTF-8 strict : {exc} ; octets={brut[:120]!r}")
        obj = self._verifier_invariants(
            methode, chemin, port, entetes_envoyes, corps, statut, hs, texte)
        return Reponse(methode, chemin, port, entetes_envoyes, corps, statut, hs,
                       brut, texte, obj)

    def _verifier_invariants(self, methode: str, chemin: str, port: int,
                             entetes: dict, corps, statut: int, hs: dict,
                             texte: str):
        contexte = (f"REQUÊTE {methode} http://127.0.0.1:{port}{chemin} "
                    f"entetes={entetes} corps={corps!r} | RÉPONSE HTTP {statut} "
                    f"corps={texte[:500]!r}")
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

    def _exiger_refus(self, rep: Reponse, statut_attendu: int, code_attendu: str) -> None:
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

    # -- 1) routes GET et en-têtes ----------------------------------------
    def test_01_get_routes_et_entetes(self) -> None:
        for chemin, ctype_attendu, genre in ROUTES_GET:
            with self.subTest(route=chemin):
                entetes = self.auth if chemin.startswith("/api/") else None
                rep = self._appel("GET", chemin, entetes=entetes)
                self._exiger_statut(rep, 200)
                hs = rep.entetes_reponse
                self.assertEqual(
                    hs.get("content-type"), ctype_attendu,
                    f"{rep.contexte()} — attendu Content-Type={ctype_attendu!r}, "
                    f"obtenu {hs.get('content-type')!r}")
                self.assertIn("content-length", hs,
                              f"{rep.contexte()} — en-tête Content-Length absent")
                try:
                    longueur = int(hs["content-length"])
                except (TypeError, ValueError):
                    self.fail(
                        f"{rep.contexte()} — Content-Length non entier : "
                        f"{hs['content-length']!r}")
                self.assertEqual(
                    longueur, len(rep.octets),
                    f"{rep.contexte()} — Content-Length={longueur} "
                    f"!= {len(rep.octets)} octets")
                self.assertEqual(
                    hs.get("x-content-type-options"), "nosniff",
                    f"{rep.contexte()} — attendu X-Content-Type-Options='nosniff', "
                    f"obtenu {hs.get('x-content-type-options')!r}")
                self.assertEqual(
                    hs.get("cache-control"), "no-store",
                    f"{rep.contexte()} — attendu Cache-Control='no-store', "
                    f"obtenu {hs.get('cache-control')!r}")
                self.assertEqual(
                    hs.get("content-security-policy"), CSP_ATTENDUE,
                    f"{rep.contexte()} — attendu CSP={CSP_ATTENDUE!r}, "
                    f"obtenu {hs.get('content-security-policy')!r}")
                self.assertTrue(rep.texte, f"{rep.contexte()} — corps vide")
                if genre == "html":
                    self.assertIn("<html", rep.texte.lower(),
                                  f"{rep.contexte()} — corps HTML attendu")
                elif genre == "css":
                    self.assertIn("{", rep.texte,
                                  f"{rep.contexte()} — corps CSS attendu")
                elif genre == "json":
                    self.assertIsNotNone(rep.json, f"{rep.contexte()} — JSON attendu")
                    self.assertEqual(
                        rep.json.get("statut"), "ok",
                        f"{rep.contexte()} — attendu statut='ok', "
                        f"obtenu {rep.json.get('statut')!r}")
                    if chemin == "/api/v1/sessions":
                        self.assertIsInstance(
                            (rep.json.get("resultat") or {}).get("sessions"), list,
                            f"{rep.contexte()} — liste de sessions attendue")

    # -- 2) jeton optionnel -----------------------------------------------
    def test_02_jeton_obligatoire_et_refus(self) -> None:
        rep = self._appel("GET", "/api/v1/sessions")
        self._exiger_refus(rep, 401, "JETON_MANQUANT")
        rep = self._appel("GET", "/api/v1/sante",
                          entetes={"Authorization": "Bearer mauvais-jeton"})
        self._exiger_refus(rep, 403, "JETON_REFUSE")
        rep = self._appel("GET", "/api/v1/sante",
                          entetes={"Authorization": "Basic " + JETON})
        self._exiger_refus(rep, 401, "JETON_MANQUANT")
        rep = self._appel("GET", "/api/v1/sante", entetes=self.auth)
        self._exiger_ok(rep)
        rep = self._appel("POST", "/api/v1/sessions", {"genre": "interaction"})
        self._exiger_refus(rep, 401, "JETON_MANQUANT")
        rep = self._appel("DELETE", "/api/v1/sessions/sess-inconnue")
        self._exiger_refus(rep, 401, "JETON_MANQUANT")
        rep = self._appel("GET", "/")
        self._exiger_statut(rep, 200)

    def test_03_serveur_sans_jeton(self) -> None:
        srv = S.creer_serveur("127.0.0.1", 0)
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True,
                               name="serveur-a42-sans-jeton")
        fil.start()
        time.sleep(0.05)
        try:
            rep = self._appel("GET", "/api/v1/sante", port=port)
            self._exiger_ok(rep)
            rep = self._appel("GET", "/api/v1/sessions", port=port)
            self._exiger_ok(rep)
            rep = self._appel("POST", "/api/v1/sessions",
                              {"genre": "interaction"}, port=port)
            self._exiger_ok(rep)
            sid = (rep.json.get("resultat") or {}).get("session_id")
            self.assertIsInstance(sid, str,
                                  f"{rep.contexte()} — session_id attendu")
            rep = self._appel("DELETE", f"/api/v1/sessions/{sid}", port=port)
            self._exiger_ok(rep)
        finally:
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=5)
        self.assertFalse(fil.is_alive(),
                         "thread du serveur sans jeton encore actif après arrêt")

    # -- 3) sessions complètes --------------------------------------------
    def test_04_session_interaction_cycle_complet(self) -> None:
        rep = self._appel("POST", "/api/v1/sessions",
                          {"genre": "interaction", "max_noeuds": 10},
                          entetes=self.auth)
        self._exiger_ok(rep)
        resultat = rep.json.get("resultat") or {}
        sid = resultat.get("session_id")
        self.assertIsInstance(sid, str, f"{rep.contexte()} — session_id attendu")
        self.assertTrue(sid, f"{rep.contexte()} — session_id vide")
        self.assertEqual(resultat.get("genre"), "interaction",
                         f"{rep.contexte()} — genre interaction attendu")
        rep = self._appel(
            "POST", f"/api/v1/sessions/{sid}/evenement",
            {"type": "demande", "surface": "jouer case:4",
             "format": "commande-console"},
            entetes=self.auth)
        self._exiger_ok(rep)
        etat = (((rep.json.get("resultat") or {}).get("resultat") or {})
                .get("etat") or {})
        self.assertEqual(etat.get("statut"), "settled",
                         f"{rep.contexte()} — événement non settled")
        rep = self._appel("GET", f"/api/v1/sessions/{sid}/audit",
                          entetes=self.auth)
        self._exiger_ok(rep)
        evenements = (((rep.json.get("resultat") or {}).get("resultat") or {})
                      .get("evenements"))
        self.assertIsInstance(evenements, list,
                              f"{rep.contexte()} — liste d'événements attendue")
        self.assertEqual(len(evenements), 1,
                         f"{rep.contexte()} — 1 événement d'audit attendu, "
                         f"obtenu {len(evenements)}")
        rep = self._appel("GET", "/api/v1/sessions", entetes=self.auth)
        self._exiger_ok(rep)
        sessions = (rep.json.get("resultat") or {}).get("sessions")
        self.assertIsInstance(sessions, list,
                              f"{rep.contexte()} — liste de sessions attendue")
        ids = [s.get("session_id") for s in sessions if isinstance(s, dict)]
        self.assertIn(sid, ids,
                      f"{rep.contexte()} — session {sid} absente de la liste")
        rep = self._appel("DELETE", f"/api/v1/sessions/{sid}",
                          entetes=self.auth)
        self._exiger_ok(rep)
        rep = self._appel("POST", f"/api/v1/sessions/{sid}/evenement",
                          {"type": "interruption"}, entetes=self.auth)
        self._exiger_refus(rep, 422, "SESSION_INCONNUE")

    def test_05_session_executeur_cycle_complet(self) -> None:
        action = A.interpreter("jouer case:0", "commande-console")
        etat = {"jeu": "morpion", "nature": "etat", "corps": {
            "cases": [None] * 9, "taille": 3, "trait": "X"},
            "annotation": {"langue": "notation", "format": "canonique",
                           "confiance": 1.0, "ambiguites": [], "surface": ""}}
        rep = self._appel(
            "POST", "/api/v1/sessions",
            {"genre": "executeur", "permissions": ["partie.jouer"],
             "etat": etat},
            entetes=self.auth)
        self._exiger_ok(rep)
        resultat = rep.json.get("resultat") or {}
        sid = resultat.get("session_id")
        self.assertIsInstance(sid, str, f"{rep.contexte()} — session_id attendu")
        self.assertTrue(sid, f"{rep.contexte()} — session_id vide")
        self.assertEqual(resultat.get("permissions"), ["partie.jouer"],
                         f"{rep.contexte()} — permissions de session attendues")
        rep = self._appel("POST", f"/api/v1/sessions/{sid}/executer",
                          {"action": action, "etat": etat}, entetes=self.auth)
        self._exiger_ok(rep)
        resultat_action = (rep.json.get("resultat") or {}).get("resultat") or {}
        self.assertTrue(resultat_action.get("effets"),
                        f"{rep.contexte()} — effets d'exécution attendus")
        execution_id = resultat_action.get("execution_id")
        self.assertIsInstance(execution_id, str,
                              f"{rep.contexte()} — execution_id attendu")
        rep = self._appel("GET", f"/api/v1/sessions/{sid}/audit",
                          entetes=self.auth)
        self._exiger_ok(rep)
        journal = (((rep.json.get("resultat") or {}).get("resultat") or {})
                   .get("journal"))
        self.assertIsInstance(journal, list,
                              f"{rep.contexte()} — journal d'audit attendu")
        self.assertGreaterEqual(len(journal), 1,
                                f"{rep.contexte()} — journal d'audit vide")
        rep = self._appel("POST", f"/api/v1/sessions/{sid}/annuler",
                          {"execution_id": execution_id}, entetes=self.auth)
        self._exiger_ok(rep)
        rep = self._appel("DELETE", f"/api/v1/sessions/{sid}",
                          entetes=self.auth)
        self._exiger_ok(rep)

    def test_06_erreurs_de_chemin(self) -> None:
        cas = [
            ("GET", "/api/v1/sessions/inconnu/audit", None, 422,
             "SESSION_INCONNUE"),
            ("GET", "/api/v1/foo", None, 404, "CHEMIN_INCONNU"),
            ("DELETE", "/api/v1/foo", None, 404, "CHEMIN_INCONNU"),
            ("POST", "/api/v1/foo", {"x": 1}, 404, "CHEMIN_INCONNU"),
        ]
        for methode, chemin, corps, statut, code in cas:
            with self.subTest(methode=methode, chemin=chemin):
                rep = self._appel(methode, chemin, corps=corps,
                                  entetes=self.auth)
                self._exiger_refus(rep, statut, code)

    # -- 4) méthodes, corps et sérialisation ------------------------------
    def test_07_corps_et_methodes_invalides(self) -> None:
        cas = [
            ("commande_non_json", "/api/v1/commande", "pas du JSON",
             {"Content-Type": "text/plain"}, "REQUETE_INVALIDE"),
            ("commande_liste", "/api/v1/commande", "[]",
             {"Content-Type": "application/json"}, "REQUETE_INVALIDE"),
            ("commande_null", "/api/v1/commande", "null",
             {"Content-Type": "application/json"}, "REQUETE_INVALIDE"),
            ("commande_vide", "/api/v1/commande", b"",
             {"Content-Type": "application/json"}, "REQUETE_INVALIDE"),
            ("sessions_json_invalide", "/api/v1/sessions", '{"genre":',
             {"Content-Type": "application/json"}, "REQUETE_INVALIDE"),
        ]
        for nom, chemin, corps, entetes_sup, code in cas:
            with self.subTest(cas=nom):
                entetes = dict(self.auth)
                entetes.update(entetes_sup)
                rep = self._appel("POST", chemin, corps=corps,
                                  entetes=entetes)
                self._exiger_refus(rep, 400, code)
        requete = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": "sante", "params": {}}
        rep = self._appel("POST", "/api/v1/commande", requete,
                          entetes=self.auth)
        self._exiger_ok(rep)

    def test_08_serialisation_et_absence_de_fuite(self) -> None:
        cas = [
            ("succes", "GET", "/api/v1/sante", None, self.auth, 200),
            ("refus_auth", "GET", "/api/v1/sessions", None, None, 401),
            ("refus_chemin", "GET", "/api/v1/foo", None, self.auth, 404),
            ("erreur_json", "POST", "/api/v1/commande", "[]",
             {**self.auth, "Content-Type": "application/json"}, 400),
        ]
        for nom, methode, chemin, corps, entetes, statut in cas:
            with self.subTest(cas=nom):
                rep = self._appel(methode, chemin, corps=corps,
                                  entetes=entetes)
                self._exiger_statut(rep, statut)
                self.assertIsNotNone(rep.json,
                                     f"{rep.contexte()} — réponse JSON attendue")
                self.assertIn("schema", rep.json,
                              f"{rep.contexte()} — champ 'schema' absent")
                self.assertIn("statut", rep.json,
                              f"{rep.contexte()} — champ 'statut' absent")
                self.assertNotIn("Traceback", rep.texte,
                                 f"{rep.contexte()} — Traceback interdit")
                self.assertNotIn("Internal Server Error", rep.texte,
                                 f"{rep.contexte()} — erreur interne interdite")
                self.assertNotIn(JETON, rep.texte,
                                 f"{rep.contexte()} — fuite du jeton interdite")
                if statut >= 400:
                    self.assertEqual(
                        rep.json.get("statut"), "refus",
                        f"{rep.contexte()} — statut='refus' attendu")
                    refus = rep.json.get("refus")
                    self.assertIsInstance(refus, dict,
                                          f"{rep.contexte()} — refus nommé attendu")
                    self.assertTrue(refus.get("code"),
                                    f"{rep.contexte()} — code de refus attendu")
                    self.assertTrue(refus.get("message"),
                                    f"{rep.contexte()} — message de refus attendu")

    # -- 5) arrêt propre ---------------------------------------------------
    def test_09_arret_propre_sans_thread_bloquant(self) -> None:
        avant = set(threading.enumerate())
        srv = S.creer_serveur("127.0.0.1", 0)
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True,
                               name="serveur-a42-arret")
        fil.start()
        time.sleep(0.05)
        try:
            rep = self._appel("GET", "/api/v1/sante", port=port)
            self._exiger_ok(rep)
        finally:
            debut = time.monotonic()
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=2)
            duree = time.monotonic() - debut
        self.assertFalse(
            fil.is_alive(),
            f"thread serveur encore actif après shutdown/server_close ({duree:.3f} s)")
        self.assertLess(
            duree, 2.0,
            f"arrêt trop long : {duree:.3f} s (limite 2 s)")
        echeance = time.monotonic() + 2.0
        restants = set(threading.enumerate()) - avant
        while restants and time.monotonic() < echeance:
            time.sleep(0.01)
            restants = set(threading.enumerate()) - avant
        self.assertFalse(
            restants,
            "threads encore actifs après arrêt : "
            f"{sorted(t.name for t in restants)}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
