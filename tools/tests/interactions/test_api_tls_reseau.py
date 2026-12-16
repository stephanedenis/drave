#!/usr/bin/env python3
"""test_api_tls_reseau.py — A187 : intégration TLS, rôles, allowlist et quota.

Vérifie sur un serveur éphémère `127.0.0.1:0` en TLS (certificat auto-signé
généré par `openssl`, contexte client non vérifié), avec multi-jetons
(`tok-a` alice `partie.jouer`, `tok-b` bob `maths.calculer`), allowlist
`hotes_supplementaires=["exemple.local"]` et socle/sessions temporaires :
1) l'authentification HTTPS (`/api/v1/sante` 401/403/200, `/api/v1/diagnostic`
   alice 200 schéma `drave.diagnostic` 16/16, UI `GET /` 200 sans jeton) ;
2) `Host`/`Origin` via TLS (hôte/origine déclarés acceptés, inconnus refusés) ;
3) les rôles par session (permissions héritées du jeton, escalade refusée) et
   le quota par identité (`limite_requetes=2`, alice 429 `QUOTA_DEPASSE` +
   `Retry-After`, bob 200) ;
4) les contrôles négatifs (HTTP en clair sur le port TLS échoue, mauvais `Host`
   403, aucun jeton dans les réponses, arrêt propre du serveur TLS < 2 s sans
   thread résiduel). Déterministe, sans réseau externe.

Usage : `python3 -m unittest tools.tests.interactions.test_api_tls_reseau -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

REQUETE_SANTE = {"schema": C.SCHEMA_REQUETE, "version": 1,
                 "commande": "sante", "params": {}}
JETONS = {
    "tok-a": {"nom": "alice", "permissions": ["partie.jouer"]},
    "tok-b": {"nom": "bob", "permissions": ["maths.calculer"]},
}
AUTH_ALICE = {"Authorization": "Bearer tok-a"}
AUTH_BOB = {"Authorization": "Bearer tok-b"}


def _requete(port: int, methode: str, chemin: str, corps=None,
             entetes: dict | None = None) -> tuple[int, str, dict | None, dict, str]:
    """Envoie une requête HTTPS locale non vérifiée et renvoie statut, texte, JSON,
    en-têtes (clés minuscules) et contexte."""
    headers = dict(entetes or {})
    body = None
    if corps is not None:
        body = json.dumps(corps, ensure_ascii=False).encode("utf-8")
        headers.setdefault("Content-Type", "application/json")
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    conn = http.client.HTTPSConnection("127.0.0.1", port, timeout=5, context=ctx)
    try:
        conn.request(methode, chemin, body=body, headers=headers)
        rep = conn.getresponse()
        data = rep.read()
        statut = rep.status
        entetes_rep = {k.lower(): v for k, v in rep.getheaders()}
    finally:
        conn.close()
    texte = data.decode("utf-8", "replace")
    try:
        obj = json.loads(texte)
    except json.JSONDecodeError:
        obj = None
    contexte = (f"REQUÊTE {methode} https://127.0.0.1:{port}{chemin} "
                f"entetes={headers} corps={corps!r} | RÉPONSE HTTP {statut} "
                f"corps={texte[:300]!r}")
    return statut, texte, obj, entetes_rep, contexte


class TestApiTlsReseau(unittest.TestCase):
    """A187 : intégration TLS + rôles multi-jetons + allowlist + quota."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.dossier_cert = tempfile.TemporaryDirectory(prefix="drave_a187_cert_")
        cls.cert = pathlib.Path(cls.dossier_cert.name) / "cert.pem"
        cls.cle = pathlib.Path(cls.dossier_cert.name) / "key.pem"
        r = subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
             "-keyout", str(cls.cle), "-out", str(cls.cert), "-days", "1",
             "-subj", "/CN=localhost"],
            capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            raise AssertionError(
                f"génération du certificat openssl échouée (code={r.returncode}) : "
                f"stderr={r.stderr!r}")

    @classmethod
    def tearDownClass(cls) -> None:
        cls.dossier_cert.cleanup()

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="drave_a187_")
        self.socle = pathlib.Path(self.temp.name) / "socle.jsonl"
        self.sessions = pathlib.Path(self.temp.name) / "sessions.json"
        self.serveurs: list = []
        self.fils: list[threading.Thread] = []

    def tearDown(self) -> None:
        for srv in self.serveurs:
            srv.shutdown()
            srv.server_close()
        for fil in self.fils:
            fil.join(timeout=5)
        for fil in self.fils:
            self.assertFalse(fil.is_alive(), "thread serveur encore actif au nettoyage")
        self.temp.cleanup()

    def _demarrer(self, limite_requetes: int = 0) -> tuple[object, int, threading.Thread]:
        srv = S.creer_serveur(
            "127.0.0.1", 0,
            cert=str(self.cert), cle=str(self.cle),
            jetons=JETONS,
            hotes_supplementaires=["exemple.local"],
            limite_requetes=limite_requetes,
            socle_path=str(self.socle),
            sessions_path=str(self.sessions))
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        self.serveurs.append(srv)
        self.fils.append(fil)
        return srv, srv.server_address[1], fil

    def _exiger_statut(self, rep: tuple, attendu: int) -> dict | None:
        statut, _texte, obj, _entetes, contexte = rep
        self.assertEqual(statut, attendu,
                         f"{contexte} — attendu HTTP {attendu}, obtenu {statut}")
        return obj

    def _exiger_ok(self, rep: tuple) -> dict:
        obj = self._exiger_statut(rep, 200)
        self.assertIsInstance(obj, dict, f"{rep[4]} — réponse JSON attendue")
        self.assertEqual((obj or {}).get("statut"), "ok", rep[4])
        return obj

    def _exiger_refus(self, rep: tuple, statut: int, code: str) -> None:
        obj = self._exiger_statut(rep, statut)
        self.assertIsInstance(obj, dict, f"{rep[4]} — réponse JSON attendue")
        refus = (obj or {}).get("refus") or {}
        self.assertEqual(refus.get("code"), code,
                         f"{rep[4]} — attendu refus.code={code!r}, "
                         f"obtenu {refus.get('code')!r}")

    def _sans_jeton(self, rep: tuple) -> None:
        statut, texte, _obj, entetes_rep, contexte = rep
        self.assertNotIn("tok-a", texte, f"{contexte} — jeton tok-a présent")
        self.assertNotIn("tok-b", texte, f"{contexte} — jeton tok-b présent")
        self.assertNotIn("tok-a", json.dumps(entetes_rep),
                         f"HTTP {statut} — jeton tok-a présent dans les en-têtes")
        self.assertNotIn("tok-b", json.dumps(entetes_rep),
                         f"HTTP {statut} — jeton tok-b présent dans les en-têtes")

    # -- 1) HTTPS : authentification, diagnostic, UI ----------------------
    def test_01_https_auth_diagnostic_ui(self) -> None:
        srv, port, _fil = self._demarrer()
        self.assertTrue(srv.tls, "le serveur cert/cle doit avoir tls=True")

        rep = _requete(port, "GET", "/api/v1/sante")
        self._exiger_refus(rep, 401, "JETON_MANQUANT")
        self._sans_jeton(rep)

        rep = _requete(port, "GET", "/api/v1/sante",
                       entetes={"Authorization": "Bearer tok-inconnu"})
        self._exiger_refus(rep, 403, "JETON_REFUSE")
        self._sans_jeton(rep)

        rep = _requete(port, "GET", "/api/v1/sante", entetes=AUTH_ALICE)
        self._exiger_ok(rep)
        self._sans_jeton(rep)

        rep = _requete(port, "GET", "/api/v1/diagnostic", entetes=AUTH_ALICE)
        obj = self._exiger_statut(rep, 200)
        self.assertIsInstance(obj, dict, f"{rep[4]} — réponse JSON attendue")
        self.assertEqual(obj.get("schema"), "drave.reponse", rep[4])
        self.assertEqual(obj.get("commande"), "diagnostic", rep[4])
        self.assertEqual(obj.get("statut"), "ok", rep[4])
        resultat = obj.get("resultat") or {}
        self.assertEqual(resultat.get("schema"), "drave.diagnostic", rep[4])
        self.assertEqual(resultat.get("version"), 1, rep[4])
        self.assertTrue(resultat.get("ok"), rep[4])
        self.assertEqual(resultat.get("n_total"), 16, rep[4])
        self.assertEqual(resultat.get("n_ok"), 16, rep[4])
        controles = resultat.get("controles") or []
        self.assertEqual(len(controles), 16, rep[4])
        self.assertTrue(all(c.get("ok") is True for c in controles),
                        f"contrôles en échec : "
                        f"{[c for c in controles if c.get('ok') is not True]}")
        self._sans_jeton(rep)

        rep = _requete(port, "GET", "/")
        self._exiger_statut(rep, 200)
        self.assertIn("text/html", rep[3].get("content-type", ""),
                      f"{rep[4]} — l'UI doit être servie en HTML")
        self.assertTrue(rep[1], "l'UI ne doit pas être vide")
        self._sans_jeton(rep)

    # -- 2) Host / Origin via TLS -----------------------------------------
    def test_02_tls_host_et_origin_allowlist(self) -> None:
        _srv, port, _fil = self._demarrer()
        entetes = dict(AUTH_ALICE)
        entetes["Host"] = "exemple.local"
        rep = _requete(port, "GET", "/api/v1/sante", entetes=entetes)
        self._exiger_ok(rep)
        self._sans_jeton(rep)

        entetes = dict(AUTH_ALICE)
        entetes["Host"] = "evil.example"
        rep = _requete(port, "GET", "/api/v1/sante", entetes=entetes)
        self._exiger_refus(rep, 403, "HOTE_REFUSE")
        self._sans_jeton(rep)

        entetes = dict(AUTH_ALICE)
        entetes["Origin"] = "https://exemple.local"
        rep = _requete(port, "POST", "/api/v1/commande",
                       corps=REQUETE_SANTE, entetes=entetes)
        self._exiger_ok(rep)
        self._sans_jeton(rep)

        entetes = dict(AUTH_ALICE)
        entetes["Origin"] = "https://evil.example"
        rep = _requete(port, "POST", "/api/v1/commande",
                       corps=REQUETE_SANTE, entetes=entetes)
        self._exiger_refus(rep, 403, "ORIGINE_REFUSEE")
        self._sans_jeton(rep)

    # -- 3) rôles : permissions de session --------------------------------
    def test_03_roles_permissions_sessions(self) -> None:
        _srv, port, _fil = self._demarrer()

        rep = _requete(port, "POST", "/api/v1/sessions",
                       corps={"genre": "executeur"}, entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        resultat = obj.get("resultat") or {}
        self.assertEqual(resultat.get("permissions"), ["partie.jouer"], rep[4])
        self._sans_jeton(rep)

        rep = _requete(
            port, "POST", "/api/v1/sessions",
            corps={"genre": "executeur",
                   "permissions": ["partie.jouer", "maths.calculer"]},
            entetes=AUTH_ALICE)
        self._exiger_refus(rep, 403, "PERMISSION_REFUSEE")
        self._sans_jeton(rep)

        rep = _requete(
            port, "POST", "/api/v1/sessions",
            corps={"genre": "executeur", "permissions": ["maths.calculer"]},
            entetes=AUTH_BOB)
        obj = self._exiger_ok(rep)
        resultat = obj.get("resultat") or {}
        self.assertEqual(resultat.get("permissions"), ["maths.calculer"], rep[4])
        self._sans_jeton(rep)

    # -- 4) quota par identité --------------------------------------------
    def test_04_quota_par_identite(self) -> None:
        _srv, port, _fil = self._demarrer(limite_requetes=2)
        for i in range(2):
            with self.subTest(requete=i + 1):
                rep = _requete(port, "GET", "/api/v1/sante", entetes=AUTH_ALICE)
                self._exiger_ok(rep)
                self._sans_jeton(rep)

        rep = _requete(port, "GET", "/api/v1/sante", entetes=AUTH_ALICE)
        self._exiger_refus(rep, 429, "QUOTA_DEPASSE")
        retry = rep[3].get("retry-after")
        self.assertIsNotNone(retry, f"{rep[4]} — en-tête Retry-After manquant")
        self.assertGreaterEqual(int(retry), 1,
                                f"{rep[4]} — Retry-After={retry!r} invalide")
        self._sans_jeton(rep)

        rep = _requete(port, "GET", "/api/v1/sante", entetes=AUTH_BOB)
        self._exiger_ok(rep)
        self._sans_jeton(rep)

    # -- 5) contrôles négatifs --------------------------------------------
    def test_05_http_clair_sur_port_tls_echoue_et_mauvais_host(self) -> None:
        _srv, port, _fil = self._demarrer()
        statut = None
        erreur = None
        conn: http.client.HTTPConnection | None = None
        try:
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", "/api/v1/sante", headers=AUTH_ALICE)
            rep = conn.getresponse()
            rep.read()
            statut = rep.status
        except (OSError, http.client.HTTPException) as exc:
            erreur = exc
        finally:
            if conn is not None:
                conn.close()
        if erreur is None:
            self.assertNotEqual(
                statut, 200,
                f"HTTP en clair sur le port TLS a répondu {statut} (200 interdit)")

        entetes = dict(AUTH_ALICE)
        entetes["Host"] = "evil.example"
        rep = _requete(port, "GET", "/api/v1/sante", entetes=entetes)
        self._exiger_refus(rep, 403, "HOTE_REFUSE")
        self._sans_jeton(rep)

    def test_06_arret_propre_serveur_tls(self) -> None:
        avant = set(threading.enumerate())
        _srv, port, fil = self._demarrer()
        try:
            rep = _requete(port, "GET", "/api/v1/sante", entetes=AUTH_ALICE)
            self._exiger_ok(rep)
        finally:
            debut = time.monotonic()
            _srv.shutdown()
            _srv.server_close()
            fil.join(timeout=2)
            duree = time.monotonic() - debut
            self.serveurs.remove(_srv)
            self.fils.remove(fil)
        self.assertFalse(fil.is_alive(),
                         f"thread serveur TLS encore actif après arrêt ({duree:.3f} s)")
        self.assertLess(duree, 2.0,
                        f"arrêt TLS trop long : {duree:.3f} s (limite 2 s)")
        echeance = time.monotonic() + 2.0
        restants = set(threading.enumerate()) - avant
        while restants and time.monotonic() < echeance:
            time.sleep(0.01)
            restants = set(threading.enumerate()) - avant
        self.assertFalse(
            restants,
            "threads encore actifs après arrêt du serveur TLS : "
            f"{sorted(getattr(t, 'name', str(t)) for t in restants)}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
