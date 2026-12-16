#!/usr/bin/env python3
"""test_api_ttl_quota.py — A226 : TTL des sessions, quota et persistance après expiration.

Tests HTTP sur serveur éphémère (`127.0.0.1:0`, sans jeton, sessions/socle
temporaires) : expiration TTL des sessions interaction et exécuteur, refus nommés,
configuration TTL invalide, réinitialisation du quota après fenêtre (avec contrôle
négatif et isolation par identité), puis purge persistée d'une session expirée et
absence de résurrection après redémarrage sur le même fichier de sessions (0600).
Déterministe, sans réseau externe, sous quelques secondes.

Usage : `python3 -m unittest tools.tests.interactions.test_api_ttl_quota -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import stat
import sys
import tempfile
import threading
import time
import unittest
from contextlib import contextmanager

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

TTL_COURT = 0.15
TTL_LONG = 3600.0
ATTENTE_EXPIRATION = 0.25
LIMITE_QUOTA = 2
FENETRE_QUOTA = 0.2
ATTENTE_FENETRE = 0.25

ETAT_MORPION = {
    "jeu": "morpion",
    "nature": "etat",
    "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
    "annotation": {"langue": "notation", "format": "canonique",
                   "confiance": 1.0, "ambiguites": [], "surface": ""},
}
ACTION_MORPION = A.interpreter("jouer case:0", "commande-console")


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


class TestApiTtlQuota(unittest.TestCase):
    """TTL de sessions, quota par fenêtre et persistance (A226)."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="drave_a226_")
        self.racine_temp = pathlib.Path(self.temp.name)

    def tearDown(self) -> None:
        try:
            C.configurer(socle_path="", sessions_path="",
                         reinitialiser_store=True)
        finally:
            self.temp.cleanup()

    # -- aides -------------------------------------------------------------
    @contextmanager
    def _serveur(self, nom: str, *, sessions_path=None, socle_path=None,
                 **options):
        sessions = (pathlib.Path(sessions_path) if sessions_path is not None
                    else self.racine_temp / f"sessions_{nom}.json")
        socle = (pathlib.Path(socle_path) if socle_path is not None
                 else self.racine_temp / f"socle_{nom}.jsonl")
        srv = S.creer_serveur("127.0.0.1", 0,
                              socle_path=str(socle),
                              sessions_path=str(sessions), **options)
        port = srv.server_address[1]
        fil = threading.Thread(
            target=lambda: srv.serve_forever(poll_interval=0.02),
            daemon=True, name=f"serveur-a226-{nom}")
        fil.start()
        time.sleep(0.05)
        try:
            yield srv, port
        finally:
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=5)
        self.assertFalse(
            fil.is_alive(),
            f"thread du serveur {nom} encore actif après arrêt")

    def _appel(self, methode: str, chemin: str, corps=None,
               entetes: dict | None = None, port: int | None = None) -> Reponse:
        if port is None:
            self.fail("_appel : port requis")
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
                f"REQUÊTE {methode} http://127.0.0.1:{port}{chemin} "
                f"entetes={entetes_envoyes} corps={corps!r} | RÉPONSE HTTP "
                f"{statut} non décodable UTF-8 strict : {exc} ; "
                f"octets={brut[:120]!r}")
        obj = self._verifier_invariants(
            methode, chemin, port, entetes_envoyes, corps, statut, hs, texte)
        return Reponse(methode, chemin, port, entetes_envoyes, corps, statut,
                       hs, brut, texte, obj)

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
        self.assertLess(
            statut, 500,
            f"{contexte} — aucune réponse 5xx/500 n'est admise")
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
        if statut >= 400 or obj["statut"] == "refus":
            self.assertEqual(
                obj.get("statut"), "refus",
                f"{contexte} — statut='refus' attendu")
            refus = obj.get("refus")
            self.assertIsInstance(
                refus, dict, f"{contexte} — refus non nommé (objet attendu)")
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
        self.assertIsNotNone(rep.json,
                             f"{rep.contexte()} — réponse JSON attendue")
        self.assertEqual(
            rep.json.get("statut"), "ok",
            f"{rep.contexte()} — attendu statut='ok', "
            f"obtenu {rep.json.get('statut')!r}")

    def _exiger_refus(self, rep: Reponse, statut_attendu: int,
                      code_attendu: str) -> None:
        self._exiger_statut(rep, statut_attendu)
        self.assertIsNotNone(rep.json,
                             f"{rep.contexte()} — réponse JSON attendue")
        self.assertEqual(
            rep.json.get("statut"), "refus",
            f"{rep.contexte()} — attendu statut='refus', "
            f"obtenu {rep.json.get('statut')!r}")
        refus = rep.json.get("refus") or {}
        self.assertEqual(
            refus.get("code"), code_attendu,
            f"{rep.contexte()} — attendu refus.code={code_attendu!r}, "
            f"obtenu {refus.get('code')!r}")

    def _commander(self, port: int, commande: str,
                   params: dict | None = None) -> Reponse:
        requete = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": commande,
                   "params": {} if params is None else params}
        return self._appel("POST", "/api/v1/commande", requete, port=port)

    def _creer_session(self, port: int, **params):
        rep = self._commander(port, "session.creer", params)
        self._exiger_ok(rep)
        resultat = rep.json.get("resultat") or {}
        sid = resultat.get("session_id")
        self.assertIsInstance(sid, str,
                              f"{rep.contexte()} — session_id attendu")
        self.assertTrue(sid, f"{rep.contexte()} — session_id vide")
        return sid, resultat

    def _lister_ids(self, port: int) -> list:
        rep = self._commander(port, "session.lister", {})
        self._exiger_ok(rep)
        sessions = (rep.json.get("resultat") or {}).get("sessions")
        self.assertIsInstance(sessions, list,
                              f"{rep.contexte()} — liste de sessions attendue")
        return [s.get("session_id") for s in sessions if isinstance(s, dict)]

    def _exiger_retry_after(self, rep: Reponse) -> None:
        valeur = rep.entetes_reponse.get("retry-after")
        self.assertIsNotNone(
            valeur, f"{rep.contexte()} — en-tête Retry-After absent")
        try:
            secondes = int(valeur)
        except (TypeError, ValueError):
            self.fail(
                f"{rep.contexte()} — Retry-After non entier : {valeur!r}")
        self.assertGreaterEqual(
            secondes, 1,
            f"{rep.contexte()} — Retry-After doit être >= 1, obtenu {valeur!r}")

    def _lire_snapshot_sessions(self, chemin: pathlib.Path) -> list:
        self.assertTrue(
            chemin.exists(),
            f"fichier de sessions absent : {chemin}")
        mode = stat.S_IMODE(chemin.stat().st_mode)
        self.assertEqual(
            mode, 0o600,
            f"permissions du fichier de sessions : attendu 0600, obtenu {mode:04o}")
        try:
            data = json.loads(chemin.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            self.fail(f"fichier de sessions illisible ({chemin}) : {exc}")
        self.assertIsInstance(data, dict,
                              "snapshot de sessions : objet JSON attendu")
        self.assertEqual(data.get("schema"), "drave.sessions",
                         "snapshot de sessions : schema inattendu")
        sessions = data.get("sessions")
        self.assertIsInstance(sessions, list,
                              "snapshot de sessions : liste 'sessions' attendue")
        return [s.get("id") for s in sessions if isinstance(s, dict)]

    # -- 1) TTL d'une session interaction ---------------------------------
    def test_01_ttl_interaction_expiration_et_lister(self) -> None:
        with self._serveur("ttl_interaction") as (_, port):
            sid_court, resultat = self._creer_session(
                port, genre="interaction", ttl_s=TTL_COURT)
            self.assertAlmostEqual(
                resultat.get("ttl_s"), TTL_COURT, places=6,
                msg="ttl_s renvoyé à la création")
            sid_long, _ = self._creer_session(
                port, genre="interaction", ttl_s=TTL_LONG)

            rep = self._commander(port, "session.audit",
                                  {"session_id": sid_court})
            self._exiger_ok(rep)

            time.sleep(ATTENTE_EXPIRATION)

            # `_get` contrôle le TTL avant de purger la liste : la première
            # opération sur une session expirée encore en mémoire rend
            # SESSION_EXPIREE (HTTP 422), puis la retire et sauvegarde. C'est
            # le code réel constaté ; une seconde opération rendrait
            # SESSION_INCONNUE.
            rep = self._commander(port, "session.audit",
                                  {"session_id": sid_court})
            self._exiger_refus(rep, 422, "SESSION_EXPIREE")

            ids = self._lister_ids(port)
            self.assertNotIn(
                sid_court, ids,
                "session interaction expirée encore présente dans session.lister")
            self.assertIn(sid_long, ids,
                          "session interaction à TTL long absente de session.lister")

            rep = self._commander(port, "session.audit",
                                  {"session_id": sid_long})
            self._exiger_ok(rep)

    # -- 2) TTL d'une session exécuteur -----------------------------------
    def test_02_ttl_executeur_executer_annuler_audit(self) -> None:
        with self._serveur("ttl_executeur") as (_, port):
            communs = {"genre": "executeur", "permissions": ["partie.jouer"],
                       "ttl_s": TTL_COURT, "etat": ETAT_MORPION}
            sid_exec, _ = self._creer_session(port, **communs)
            sid_ann, _ = self._creer_session(port, **communs)
            sid_aud, _ = self._creer_session(port, **communs)

            time.sleep(ATTENTE_EXPIRATION)

            rep = self._commander(
                port, "session.executer",
                {"session_id": sid_exec, "action": ACTION_MORPION})
            self._exiger_refus(rep, 422, "SESSION_EXPIREE")

            rep = self._commander(
                port, "session.annuler",
                {"session_id": sid_ann, "execution_id": "exec-inexistante"})
            self._exiger_refus(rep, 422, "SESSION_EXPIREE")

            rep = self._commander(port, "session.audit",
                                  {"session_id": sid_aud})
            self._exiger_refus(rep, 422, "SESSION_EXPIREE")

            ids = self._lister_ids(port)
            for sid in (sid_exec, sid_ann, sid_aud):
                self.assertNotIn(
                    sid, ids,
                    "session exécuteur expirée encore présente dans session.lister")

    # -- 3) TTL invalide ---------------------------------------------------
    def test_03_ttl_invalide_refus_nomme_sans_500(self) -> None:
        with self._serveur("ttl_invalide") as (_, port):
            cas = (("zero", 0), ("negatif", -0.1), ("enorme", 10 ** 400))
            for etiquette, ttl in cas:
                with self.subTest(ttl=etiquette):
                    rep = self._commander(port, "session.creer",
                                          {"ttl_s": ttl})
                    self.assertNotEqual(
                        rep.statut, 500,
                        f"{rep.contexte()} — 500 interdit pour ttl_s={etiquette}")
                    self.assertIn(
                        rep.statut, (400, 422),
                        f"{rep.contexte()} — refus HTTP 400/422 attendu")
                    self.assertEqual(
                        rep.json.get("statut"), "refus",
                        f"{rep.contexte()} — statut='refus' attendu")
                    code = (rep.json.get("refus") or {}).get("code")
                    self.assertIn(
                        code, ("CONFIG_INVALIDE", "PARAMS_INVALIDE"),
                        f"{rep.contexte()} — code de refus attendu "
                        "CONFIG_INVALIDE ou PARAMS_INVALIDE")
            self.assertEqual(self._lister_ids(port), [],
                             "aucune session ne doit être créée avec un TTL invalide")

    # -- 4) quota par fenêtre et par identité ------------------------------
    def test_04_quota_reset_apres_fenetre_et_identites(self) -> None:
        with self._serveur("quota", limite_requetes=LIMITE_QUOTA,
                           fenetre_s=FENETRE_QUOTA) as (_, port):
            for _ in range(LIMITE_QUOTA):
                rep = self._appel("GET", "/api/v1/sante", port=port)
                self._exiger_ok(rep)

            rep = self._appel("GET", "/api/v1/sante", port=port)
            self._exiger_refus(rep, 429, "QUOTA_DEPASSE")
            self._exiger_retry_after(rep)

            # Contrôle négatif : sans attente, le quota reste bloqué.
            rep = self._appel("GET", "/api/v1/sante", port=port)
            self._exiger_refus(rep, 429, "QUOTA_DEPASSE")
            self._exiger_retry_after(rep)

            time.sleep(ATTENTE_FENETRE)

            for _ in range(LIMITE_QUOTA):
                rep = self._appel("GET", "/api/v1/sante", port=port)
                self._exiger_ok(rep)
            rep = self._appel("GET", "/api/v1/sante", port=port)
            self._exiger_refus(rep, 429, "QUOTA_DEPASSE")
            self._exiger_retry_after(rep)

        # Sans jeton, il n'y a qu'une identité anonyme : le compteur est commun.
        # Avec jetons, deux identités derrière la même adresse restent séparées.
        jetons = {
            "jeton-alpha-a226": {"nom": "alpha", "permissions": None},
            "jeton-beta-a226": {"nom": "beta", "permissions": None},
        }
        with self._serveur("quota_identites", limite_requetes=LIMITE_QUOTA,
                           fenetre_s=5.0, jetons=jetons) as (_, port):
            alpha = {"Authorization": "Bearer jeton-alpha-a226"}
            beta = {"Authorization": "Bearer jeton-beta-a226"}
            for _ in range(LIMITE_QUOTA):
                rep = self._appel("GET", "/api/v1/sante", entetes=alpha,
                                  port=port)
                self._exiger_ok(rep)
            rep = self._appel("GET", "/api/v1/sante", entetes=alpha, port=port)
            self._exiger_refus(rep, 429, "QUOTA_DEPASSE")
            self._exiger_retry_after(rep)

            for _ in range(LIMITE_QUOTA):
                rep = self._appel("GET", "/api/v1/sante", entetes=beta,
                                  port=port)
                self._exiger_ok(rep)
            rep = self._appel("GET", "/api/v1/sante", entetes=beta, port=port)
            self._exiger_refus(rep, 429, "QUOTA_DEPASSE")
            self._exiger_retry_after(rep)

    # -- 5) persistance après expiration -----------------------------------
    def test_05_persistance_purge_et_redemarrage(self) -> None:
        fichier_sessions = self.racine_temp / "sessions_persistance.json"
        with self._serveur("persistance",
                           sessions_path=str(fichier_sessions)) as (_, port):
            sid_court, _ = self._creer_session(
                port, genre="interaction", ttl_s=TTL_COURT)
            sid_long, _ = self._creer_session(
                port, genre="interaction", ttl_s=TTL_LONG)
            ids_initiaux = self._lire_snapshot_sessions(fichier_sessions)
            self.assertIn(sid_court, ids_initiaux)
            self.assertIn(sid_long, ids_initiaux)

            time.sleep(ATTENTE_EXPIRATION)

            # Ce refus d'audit passe par `_get`, qui retire la session expirée
            # puis appelle `_sauver` : le snapshot disque est purgé.
            rep = self._commander(port, "session.audit",
                                  {"session_id": sid_court})
            self._exiger_refus(rep, 422, "SESSION_EXPIREE")
            ids_apres_purge = self._lire_snapshot_sessions(fichier_sessions)
            self.assertNotIn(
                sid_court, ids_apres_purge,
                "session expirée encore présente dans le fichier après sauvegarde")
            self.assertIn(sid_long, ids_apres_purge,
                          "session à TTL long absente du fichier après sauvegarde")

        # Après arrêt du serveur, le fichier reste en 0600 et sans l'expirée.
        ids_arret = self._lire_snapshot_sessions(fichier_sessions)
        self.assertNotIn(sid_court, ids_arret)
        self.assertIn(sid_long, ids_arret)

        # Redémarrage sur le même fichier : l'expirée n'est pas retrouvée.
        with self._serveur("persistance_redemarrage",
                           sessions_path=str(fichier_sessions)) as (_, port):
            rep = self._commander(port, "session.audit",
                                  {"session_id": sid_court})
            self._exiger_refus(rep, 422, "SESSION_INCONNUE")
            ids_redemarrage = self._lister_ids(port)
            self.assertNotIn(sid_court, ids_redemarrage)
            self.assertIn(sid_long, ids_redemarrage)
            rep = self._commander(port, "session.audit",
                                  {"session_id": sid_long})
            self._exiger_ok(rep)


if __name__ == "__main__":
    unittest.main(verbosity=2)
