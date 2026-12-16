#!/usr/bin/env python3
"""test_serveur_ameliorations.py — A110 : file d'écoute large et Origin HTTPS/TLS.

Vérifie que `ServeurDrave.request_queue_size >= 128` (file d'écoute élargie),
qu'une rafale concurrente de 8 threads × 10 GET `/api/v1/sante` donne 80/80
HTTP 200, qu'un serveur TLS (certificat auto-signé généré par `openssl`) accepte
les `Origin` `https://` et `http://` sur hôte autorisé et refuse
`https://evil.example` (403), que le serveur non-TLS applique le même choix
(http et https sur hôte autorisé acceptés, hôte inconnu refusé), et que le
serveur démarre/s'arrête proprement sans thread bloquant. Serveur éphémère
`127.0.0.1:0`, déterministe, sans réseau externe.

Usage : `python3 -m unittest tools.tests.interactions.test_serveur_ameliorations -v`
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
from concurrent.futures import ThreadPoolExecutor

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

REQUETE_SANTE = {"schema": C.SCHEMA_REQUETE, "version": 1,
                 "commande": "sante", "params": {}}


def _requete(port: int, methode: str, chemin: str, corps=None,
             entetes: dict | None = None, tls: bool = False) -> tuple[int, str, dict | None, str]:
    """Envoie une requête HTTP(S) locale et renvoie (statut, texte, JSON, contexte)."""
    headers = dict(entetes or {})
    body = None
    if corps is not None:
        body = json.dumps(corps, ensure_ascii=False).encode("utf-8")
        headers.setdefault("Content-Type", "application/json")
    if tls:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        conn: http.client.HTTPConnection = http.client.HTTPSConnection(
            "127.0.0.1", port, timeout=5, context=ctx)
    else:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    try:
        conn.request(methode, chemin, body=body, headers=headers)
        rep = conn.getresponse()
        data = rep.read()
        statut = rep.status
    finally:
        conn.close()
    texte = data.decode("utf-8", "replace")
    try:
        obj = json.loads(texte)
    except json.JSONDecodeError:
        obj = None
    schema = "https" if tls else "http"
    contexte = (f"REQUÊTE {methode} {schema}://127.0.0.1:{port}{chemin} "
                f"entetes={headers} corps={corps!r} | RÉPONSE HTTP {statut} "
                f"corps={texte[:300]!r}")
    return statut, texte, obj, contexte


class TestServeurAmeliorations(unittest.TestCase):
    """A110 : file d'écoute (`ServeurDrave`) et Origin HTTPS avec TLS."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a110_")
        cls.cert = pathlib.Path(cls.temp.name) / "cert.pem"
        cls.cle = pathlib.Path(cls.temp.name) / "key.pem"
        r = subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
             "-keyout", str(cls.cle), "-out", str(cls.cert), "-days", "1",
             "-subj", "/CN=localhost"],
            capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            raise AssertionError(
                f"génération du certificat openssl échouée (code={r.returncode}) : "
                f"stderr={r.stderr!r}")
        cls.serveurs: list = []
        cls.fils: list[threading.Thread] = []
        cls.port_clair, cls.srv_clair = cls._demarrer()
        cls.port_tls, cls.srv_tls = cls._demarrer(tls=True)

    @classmethod
    def _demarrer(cls, tls: bool = False) -> tuple[int, object]:
        kwargs = {}
        if tls:
            kwargs["cert"] = str(cls.cert)
            kwargs["cle"] = str(cls.cle)
        srv = S.creer_serveur("127.0.0.1", 0, **kwargs)
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        cls.serveurs.append(srv)
        cls.fils.append(fil)
        return srv.server_address[1], srv

    @classmethod
    def tearDownClass(cls) -> None:
        for srv in cls.serveurs:
            srv.shutdown()
            srv.server_close()
        for fil in cls.fils:
            fil.join(timeout=5)
        cls.temp.cleanup()

    def _exiger_statut(self, rep: tuple, attendu: int) -> dict | None:
        statut, _texte, obj, contexte = rep
        self.assertEqual(statut, attendu,
                         f"{contexte} — attendu HTTP {attendu}, obtenu {statut}")
        return obj

    def _exiger_ok(self, rep: tuple) -> None:
        obj = self._exiger_statut(rep, 200)
        self.assertIsInstance(obj, dict, f"{rep[3]} — réponse JSON attendue")
        self.assertEqual((obj or {}).get("statut"), "ok", rep[3])

    def _exiger_refus(self, rep: tuple, code: str) -> None:
        obj = self._exiger_statut(rep, 403)
        self.assertIsInstance(obj, dict, f"{rep[3]} — réponse JSON attendue")
        refus = (obj or {}).get("refus") or {}
        self.assertEqual(refus.get("code"), code,
                         f"{rep[3]} — attendu refus.code={code!r}, "
                         f"obtenu {refus.get('code')!r}")

    # -- 1) file d'écoute --------------------------------------------------
    def test_01_classe_serveur_file_ecoute_large(self) -> None:
        self.assertTrue(issubclass(S.ServeurDrave, S.ThreadingHTTPServer),
                        "ServeurDrave doit hériter de ThreadingHTTPServer")
        self.assertGreaterEqual(
            S.ServeurDrave.request_queue_size, 128,
            f"request_queue_size={S.ServeurDrave.request_queue_size} < 128")
        self.assertTrue(S.ServeurDrave.daemon_threads,
                        "daemon_threads doit être True sur ServeurDrave")
        for nom, srv in (("clair", self.srv_clair), ("tls", self.srv_tls)):
            with self.subTest(serveur=nom):
                self.assertIsInstance(srv, S.ServeurDrave)
                self.assertGreaterEqual(srv.request_queue_size, 128)
                self.assertTrue(srv.daemon_threads)

    # -- 2) rafale concurrente --------------------------------------------
    def test_02_rafale_concurrente_80_sur_80(self) -> None:
        nb_threads, par_thread = 8, 10
        barriere = threading.Barrier(nb_threads)

        def travail(_indice: int) -> list[tuple]:
            barriere.wait(timeout=5)
            return [_requete(self.port_clair, "GET", "/api/v1/sante")
                    for _ in range(par_thread)]

        with ThreadPoolExecutor(max_workers=nb_threads) as ex:
            lots = list(ex.map(travail, range(nb_threads)))
        reps = [rep for lot in lots for rep in lot]
        self.assertEqual(len(reps), nb_threads * par_thread)
        echecs = [(i, rep[3]) for i, rep in enumerate(reps)
                  if rep[0] != 200 or (rep[2] or {}).get("statut") != "ok"]
        self.assertEqual(
            len(echecs), 0,
            f"rafale : {len(reps) - len(echecs)}/{len(reps)} 200 attendus ; "
            f"premiers échecs={echecs[:3]}")

    # -- 3) TLS : GET et Origin https/http ---------------------------------
    def test_03_tls_get_sante_200(self) -> None:
        self.assertTrue(self.srv_tls.tls, "le serveur cert/cle doit avoir tls=True")
        self.assertFalse(self.srv_clair.tls)
        rep = _requete(self.port_tls, "GET", "/api/v1/sante", tls=True)
        self._exiger_ok(rep)

    def test_04_tls_origin_https_et_http_hote_autorise_acceptes(self) -> None:
        origines = (
            f"https://127.0.0.1:{self.port_tls}",
            "https://localhost",
            "https://localhost:8080",
            f"http://127.0.0.1:{self.port_tls}",
            "http://localhost:8080",
        )
        for origine in origines:
            with self.subTest(origine=origine):
                rep = _requete(self.port_tls, "POST", "/api/v1/commande",
                               corps=REQUETE_SANTE,
                               entetes={"Origin": origine}, tls=True)
                self.assertEqual(
                    rep[0], 200,
                    f"{rep[3]} — Origin {origine!r} sur hôte autorisé doit être "
                    f"accepté (pas 403)")
                self._exiger_ok(rep)

    def test_05_tls_origin_evil_refuse(self) -> None:
        for origine in ("https://evil.example", "http://evil.example",
                        "https://127.0.0.1.evil.example", "null"):
            with self.subTest(origine=origine):
                rep = _requete(self.port_tls, "POST", "/api/v1/commande",
                               corps=REQUETE_SANTE,
                               entetes={"Origin": origine}, tls=True)
                self._exiger_refus(rep, "ORIGINE_REFUSEE")

    # -- 4) non-TLS : choix documenté --------------------------------------
    def test_06_non_tls_http_et_https_hote_autorise(self) -> None:
        for origine in (f"http://127.0.0.1:{self.port_clair}",
                        "http://localhost:8080",
                        f"https://127.0.0.1:{self.port_clair}",
                        "https://localhost"):
            with self.subTest(origine=origine):
                rep = _requete(self.port_clair, "POST", "/api/v1/commande",
                               corps=REQUETE_SANTE,
                               entetes={"Origin": origine})
                self.assertEqual(
                    rep[0], 200,
                    f"{rep[3]} — Origin {origine!r} sur hôte autorisé doit être "
                    f"accepté (http et https, choix A110)")
                self._exiger_ok(rep)
        for origine in ("https://evil.example", "http://evil.example"):
            with self.subTest(origine=origine):
                rep = _requete(self.port_clair, "POST", "/api/v1/commande",
                               corps=REQUETE_SANTE,
                               entetes={"Origin": origine})
                self._exiger_refus(rep, "ORIGINE_REFUSEE")

    # -- 5) démarrage / arrêt propre ---------------------------------------
    def test_07_demarrage_et_arret_propre(self) -> None:
        for nom, tls in (("clair", False), ("tls", True)):
            with self.subTest(serveur=nom):
                avant = set(threading.enumerate())
                kwargs = {"cert": str(self.cert), "cle": str(self.cle)} if tls else {}
                srv = S.creer_serveur("127.0.0.1", 0, **kwargs)
                port = srv.server_address[1]
                fil = threading.Thread(target=srv.serve_forever, daemon=True)
                fil.start()
                time.sleep(0.05)
                try:
                    rep = _requete(port, "GET", "/api/v1/sante", tls=tls)
                    self._exiger_ok(rep)
                finally:
                    debut = time.monotonic()
                    srv.shutdown()
                    srv.server_close()
                    fil.join(timeout=2)
                    duree = time.monotonic() - debut
                self.assertFalse(
                    fil.is_alive(),
                    f"thread serveur {nom} encore actif après arrêt ({duree:.3f} s)")
                self.assertLess(duree, 2.0,
                                f"arrêt {nom} trop long : {duree:.3f} s (limite 2 s)")
                echeance = time.monotonic() + 2.0
                restants = set(threading.enumerate()) - avant
                while restants and time.monotonic() < echeance:
                    time.sleep(0.01)
                    restants = set(threading.enumerate()) - avant
                self.assertFalse(restants,
                                 f"threads encore actifs après arrêt ({nom}) : "
                                 f"{sorted(getattr(t, 'name', str(t)) for t in restants)}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
