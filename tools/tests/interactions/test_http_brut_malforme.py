#!/usr/bin/env python3
"""test_http_brut_malforme.py — A285 : robustesse aux requêtes HTTP brutes malformées.

Envoie par socket brut une vingtaine de requêtes HTTP malformées ou aux limites
(ligne de requête vide, méthode et chemin très longs, version inconnue, en-tête
sans `:`, ligne vide avant les en-têtes, CRLF/LF nus, Host absent ou invalide,
valeur d'en-tête très longue, `Transfer-Encoding: chunked` valide/invalide/tronqué,
double `Content-Length`, pipelining de deux GET santé, chemin non UTF-8 ou avec
octet NUL, URI absolue, connexion fermée brutalement) contre un serveur éphémère
`127.0.0.1:0` **sans jeton**.

Chaque cas doit répondre avec un code HTTP (jamais 500) ou fermer proprement en
moins de 5 s ; aucune trace `Traceback`/`Internal Server Error` ne doit apparaître
dans stdout/stderr capturés du serveur. Le serveur reste sain après chaque cas
(`GET /api/v1/sante` -> 200), s'arrête proprement en moins de 2 s et ne laisse
aucun thread résiduel. Un contrôle négatif nommé revérifie qu'aucune requête
malformée ne produit 500 ni blocage.

Usage : `python3 -m unittest tools.tests.interactions.test_http_brut_malforme -v`
"""
from __future__ import annotations

import contextlib
import http.client
import io
import json
import pathlib
import re
import socket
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

DELAI_CAS = 5.0
DELAI_SOCKET = 2.5
RE_STATUT = re.compile(rb"HTTP/\d\.\d (\d{3}) ")
TRACES_INTERDITES = ("Traceback", "Internal Server Error")


def _requete_chunked_valide() -> bytes:
    corps = (b'{"schema":"drave.test","version":1,'
             b'"commande":"sante","params":{}}')
    chunk = f"{len(corps):x}".encode("ascii") + b"\r\n" + corps + b"\r\n"
    return (
        b"POST /api/v1/commande HTTP/1.1\r\n"
        b"Host: 127.0.0.1\r\n"
        b"Transfer-Encoding: chunked\r\n"
        b"Connection: close\r\n\r\n"
        + chunk + b"0\r\n\r\n"
    )


# (nom, requête brute, genre) — genre "standard" ou "fermeture_brutale".
CAS_MALFORMES: list[tuple[str, bytes, str]] = [
    ("ligne_requete_vide",
     b"\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("methode_tres_longue",
     b"ME" * 5000 + b" /api/v1/sante HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("chemin_tres_long_8000",
     b"GET /" + b"a" * 7999 + b" HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("ligne_requete_tres_longue",
     b"GET /" + b"b" * 70000 + b" HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("version_http_inconnue",
     b"GET /api/v1/sante HTTP/9.9\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("entete_sans_deux_points",
     b"GET /api/v1/sante HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\n"
     b"EnteteSansDeuxPoints\r\n"
     b"Connection: close\r\n\r\n", "standard"),
    ("ligne_vide_avant_entetes",
     b"GET /api/v1/sante HTTP/1.1\r\n\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("crlf_nus_lf",
     b"GET /api/v1/sante HTTP/1.1\n"
     b"Host: 127.0.0.1\nConnection: close\n\n", "standard"),
    ("cr_isole",
     b"GET /api/v1/sante HTTP/1.1\r"
     b"Host: 127.0.0.1\rConnection: close\r\r", "standard"),
    ("host_absent",
     b"GET /api/v1/sante HTTP/1.1\r\n"
     b"Connection: close\r\n\r\n", "standard"),
    ("host_invalide",
     b"GET /api/v1/sante HTTP/1.1\r\n"
     b"Host: evil.example\r\nConnection: close\r\n\r\n", "standard"),
    ("valeur_entete_tres_longue",
     b"GET /api/v1/sante HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\nX-Long: " + b"v" * 20000 + b"\r\n"
     b"Connection: close\r\n\r\n", "standard"),
    ("chunked_valide",
     _requete_chunked_valide(), "standard"),
    ("chunked_invalide",
     b"POST /api/v1/commande HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\n"
     b"Transfer-Encoding: chunked\r\n"
     b"Connection: close\r\n\r\n"
     b"ZZZ\r\npas un chunk valide\r\n", "standard"),
    ("chunked_sans_terminateur",
     b"POST /api/v1/commande HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\n"
     b"Transfer-Encoding: chunked\r\n"
     b"Connection: close\r\n\r\n"
     b"5\r\nhello\r\n", "standard"),
    ("double_content_length",
     b"POST /api/v1/commande HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\n"
     b"Content-Type: application/json\r\n"
     b"Content-Length: 2\r\n"
     b"Content-Length: 99\r\n"
     b"Connection: close\r\n\r\n{}", "standard"),
    ("pipelining_deux_get_sante",
     b"GET /api/v1/sante HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n"
     b"GET /api/v1/sante HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("octets_non_utf8_chemin",
     b"GET /api/v1/\xff\xfe HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("octet_nul_chemin",
     b"GET /api/v1/sante\x00 HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    ("uri_absolue",
     b"GET http://127.0.0.1/api/v1/sante HTTP/1.1\r\n"
     b"Host: 127.0.0.1\r\nConnection: close\r\n\r\n", "standard"),
    # Connexion ouverte puis refermée aussitôt sans requête ni lecture.
    ("connexion_fermee_brutalement",
     b"", "fermeture_brutale"),
]


class TestHttpBrutMalforme(unittest.TestCase):
    """Robustesse HTTP brute de `tools/interfaces/serveur.py` (A285)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a285_")
        cls.socle = pathlib.Path(cls.temp.name) / "socle.jsonl"
        cls.sessions = pathlib.Path(cls.temp.name) / "sessions.json"
        C.configurer(socle_path=str(cls.socle), sessions_path=str(cls.sessions),
                     reinitialiser_store=True)
        # Jeton volontairement absent : couvre les chemins sans authentification.
        cls.srv = S.creer_serveur("127.0.0.1", 0,
                                  socle_path=str(cls.socle),
                                  sessions_path=str(cls.sessions))
        cls.port = cls.srv.server_address[1]
        cls.fil = threading.Thread(target=cls.srv.serve_forever, daemon=True,
                                   name="serveur-a285-brut")
        cls.fil.start()
        time.sleep(0.05)

    @classmethod
    def tearDownClass(cls) -> None:
        debut = time.monotonic()
        cls.srv.shutdown()
        cls.srv.server_close()
        cls.fil.join(timeout=2)
        duree = time.monotonic() - debut
        echec = None
        if cls.fil.is_alive():
            echec = AssertionError(
                "thread du serveur A285 encore actif après arrêt")
        elif duree >= 2.0:
            echec = AssertionError(
                f"arrêt du serveur A285 trop long : {duree:.3f} s")
        try:
            C.configurer(socle_path="", sessions_path="",
                         reinitialiser_store=True)
        finally:
            cls.temp.cleanup()
        if echec is not None:
            raise echec

    # -- envoi brut --------------------------------------------------------
    def _envoyer_brut(self, port: int, requete: bytes,
                      genre: str = "standard") -> dict:
        debut = time.monotonic()
        recu = b""
        timeout = False
        reinitialisee = False
        if genre == "fermeture_brutale":
            sock = socket.create_connection(("127.0.0.1", port),
                                            timeout=DELAI_SOCKET)
            try:
                sock.settimeout(DELAI_SOCKET)
                sock.sendall(requete)
                # Fermeture immédiate sans lire la réponse ni attendre le serveur.
                sock.close()
            except OSError:
                reinitialisee = True
            finally:
                try:
                    sock.close()
                except OSError:
                    pass
            return {
                "duree": time.monotonic() - debut, "recu": b"",
                "timeout": timeout, "reinitialisee": reinitialisee,
                "codes": [], "genre": genre,
            }
        with socket.create_connection(("127.0.0.1", port),
                                      timeout=DELAI_SOCKET) as sock:
            sock.settimeout(DELAI_SOCKET)
            try:
                sock.sendall(requete)
            except (BrokenPipeError, ConnectionResetError):
                reinitialisee = True
            try:
                sock.shutdown(socket.SHUT_WR)
            except OSError:
                pass
            while True:
                try:
                    morceau = sock.recv(65536)
                except socket.timeout:
                    timeout = True
                    break
                except ConnectionResetError:
                    reinitialisee = True
                    break
                if not morceau:
                    break
                recu += morceau
        codes = [int(s) for s in RE_STATUT.findall(recu)]
        return {
            "duree": time.monotonic() - debut, "recu": recu,
            "timeout": timeout, "reinitialisee": reinitialisee,
            "codes": codes, "genre": genre,
        }

    def _sante_200(self, port: int, apres: str) -> None:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
        try:
            conn.request("GET", "/api/v1/sante",
                         headers={"Host": "127.0.0.1", "Connection": "close"})
            rep = conn.getresponse()
            brut = rep.read()
            statut = rep.status
        except Exception as exc:  # noqa: BLE001 — le contrôle doit échouer proprement
            self.fail(
                f"contrôle GET /api/v1/sante {apres} : échec transport "
                f"{type(exc).__name__}: {exc}")
        finally:
            conn.close()
        self.assertEqual(
            statut, 200,
            f"contrôle GET /api/v1/sante {apres} : attendu HTTP 200, "
            f"obtenu {statut} corps={brut[:300]!r}")
        try:
            obj = json.loads(brut.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            self.fail(
                f"contrôle GET /api/v1/sante {apres} : corps JSON invalide "
                f"({exc}) : {brut[:300]!r}")
        self.assertEqual(
            obj.get("statut"), "ok",
            f"contrôle GET /api/v1/sante {apres} : statut='ok' attendu, "
            f"obtenu {obj.get('statut')!r}")

    def _attendre_fin_threads(self, avant: set[threading.Thread],
                              delai: float = 2.0) -> set[threading.Thread]:
        echeance = time.monotonic() + delai
        restants = set(threading.enumerate()) - avant
        while restants and time.monotonic() < echeance:
            time.sleep(0.01)
            restants = set(threading.enumerate()) - avant
        return restants

    def _verifier_observation(self, nom: str, obs: dict) -> None:
        ctx = f"cas {nom}"
        self.assertFalse(
            obs["timeout"],
            f"{ctx} — blocage/timeout au lieu d'une réponse ou d'une fermeture "
            f"propre ({obs['duree']:.3f} s)")
        self.assertLess(
            obs["duree"], DELAI_CAS,
            f"{ctx} — durée {obs['duree']:.3f} s >= {DELAI_CAS} s")
        recu = obs["recu"]
        if nom == "pipelining_deux_get_sante":
            self.assertEqual(
                obs["codes"], [200, 200],
                f"{ctx} — deux réponses 200 attendues, obtenu {obs['codes']} "
                f"brut={recu[:500]!r}")
        elif recu:
            self.assertTrue(
                recu.startswith(b"HTTP/"),
                f"{ctx} — réponse brute illisible : {recu[:200]!r}")
            self.assertTrue(
                obs["codes"],
                f"{ctx} — ligne de statut absente : {recu[:200]!r}")
        for code in obs["codes"]:
            self.assertNotEqual(
                code, 500, f"{ctx} — HTTP 500 interdit")
            self.assertTrue(
                100 <= code <= 599,
                f"{ctx} — code HTTP hors plage : {code}")
        texte = recu.decode("utf-8", errors="replace")
        for interdit in TRACES_INTERDITES:
            self.assertNotIn(
                interdit, texte,
                f"{ctx} — trace interdite dans la réponse : {interdit!r}")

    # -- 1) cas malformés / limites ---------------------------------------
    def test_01_cas_malformes_et_serveur_sain(self) -> None:
        self.assertGreaterEqual(
            len(CAS_MALFORMES), 20,
            f"au moins 20 cas malformés attendus, obtenu {len(CAS_MALFORMES)}")
        avant = set(threading.enumerate())
        sortie = io.StringIO()
        erreurs = io.StringIO()
        with contextlib.redirect_stdout(sortie), \
                contextlib.redirect_stderr(erreurs):
            for nom, requete, genre in CAS_MALFORMES:
                obs = self._envoyer_brut(self.port, requete, genre)
                self._verifier_observation(nom, obs)
                self._sante_200(self.port, f"après le cas {nom}")
            restants = self._attendre_fin_threads(avant)
        self.assertFalse(
            restants,
            "threads résiduels après les cas malformés : "
            f"{sorted(t.name for t in restants)}")
        capture = sortie.getvalue() + erreurs.getvalue()
        for interdit in TRACES_INTERDITES:
            self.assertNotIn(
                interdit, capture,
                f"trace interdite {interdit!r} dans stdout/stderr du serveur : "
                f"{capture[-1000:]!r}")

    # -- 2) contrôle négatif nommé ----------------------------------------
    def test_02_controle_negatif_aucun_500_ni_hang(self) -> None:
        sortie = io.StringIO()
        erreurs = io.StringIO()
        observations: list[tuple[str, dict]] = []
        with contextlib.redirect_stdout(sortie), \
                contextlib.redirect_stderr(erreurs):
            for nom, requete, genre in CAS_MALFORMES:
                observations.append(
                    (nom, self._envoyer_brut(self.port, requete, genre)))
            self._sante_200(self.port, "après le contrôle négatif")
        for nom, obs in observations:
            self._verifier_observation(nom, obs)
        codes_vus = {c for _, obs in observations for c in obs["codes"]}
        self.assertNotIn(
            500, codes_vus,
            f"contrôle négatif : HTTP 500 observé ({sorted(codes_vus)})")
        self.assertTrue(
            codes_vus,
            "contrôle négatif : aucune réponse HTTP observée sur les cas")
        self.assertTrue(
            any(400 <= c < 600 for c in codes_vus),
            f"contrôle négatif : aucun refus HTTP attendu parmi {sorted(codes_vus)}")
        capture = sortie.getvalue() + erreurs.getvalue()
        for interdit in TRACES_INTERDITES:
            self.assertNotIn(
                interdit, capture,
                f"trace interdite {interdit!r} dans stdout/stderr du serveur : "
                f"{capture[-1000:]!r}")

    # -- 3) arrêt propre et absence de thread bloqué ----------------------
    def test_03_arret_propre_sans_thread_residuel(self) -> None:
        avant = set(threading.enumerate())
        srv = S.creer_serveur(
            "127.0.0.1", 0, socle_path=str(self.socle),
            sessions_path=str(self.sessions))
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True,
                               name="serveur-a285-arret")
        fil.start()
        time.sleep(0.05)
        try:
            obs = self._envoyer_brut(
                port,
                b"GET /api/v1/sante HTTP/1.1\r\n"
                b"Host: evil.example\r\nConnection: close\r\n\r\n")
            self._verifier_observation("host_invalide_avant_arret", obs)
            self._sante_200(port, "avant arrêt propre")
        finally:
            debut = time.monotonic()
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=2)
            duree = time.monotonic() - debut
        self.assertFalse(
            fil.is_alive(),
            f"thread serveur encore actif après shutdown/server_close "
            f"({duree:.3f} s)")
        self.assertLess(
            duree, 2.0,
            f"arrêt trop long : {duree:.3f} s (limite 2 s)")
        restants = self._attendre_fin_threads(avant)
        self.assertFalse(
            restants,
            "threads encore actifs après arrêt : "
            f"{sorted(t.name for t in restants)}")

    # -- 4) fermeture sans lecture : pas de traceback serveur --------------
    def test_04_connexion_fermee_apres_requete_sans_traceback(self) -> None:
        erreurs = io.StringIO()
        with contextlib.redirect_stderr(erreurs):
            for _ in range(3):
                sock = socket.create_connection(("127.0.0.1", self.port), timeout=2)
                sock.sendall(
                    b"GET /api/v1/sante HTTP/1.1\r\nHost: 127.0.0.1\r\n"
                    b"Connection: close\r\n\r\n")
                sock.close()
            time.sleep(0.25)
        sortie = erreurs.getvalue()
        self.assertNotIn("Traceback", sortie)
        self.assertNotIn("BrokenPipeError", sortie)
        self._sante_200(self.port, "après fermeture sans lecture")


if __name__ == "__main__":
    unittest.main(verbosity=2)
