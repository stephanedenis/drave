#!/usr/bin/env python3
"""test_hotes_reseau.py — A65 : allowlist d'hôtes supplémentaires (Host/Origin).

Vérifie que l'allowlist par défaut reste stricte (`127.0.0.1`, `localhost`, `::1`),
que `hotes_supplementaires` élargit `Host` et `Origin` sans ouvrir à tous, que les
entrées invalides sont refusées par `ValueError`, que `DRAVE_HOTES` est lu par
`servir`, et que les CLI `serveur --help` et console `serve --help` exposent
`--hotes`. Serveur éphémère `127.0.0.1:0`, déterministe, sans réseau externe.

Usage : `python3 -m unittest tools.tests.interactions.test_hotes_reseau -v`
"""
from __future__ import annotations

import http.client
import json
import os
import pathlib
import subprocess
import sys
import threading
import time
import unittest
from unittest import mock

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import console as CONSOLE  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

REQUETE_SANTE = {"schema": C.SCHEMA_REQUETE, "version": 1,
                 "commande": "sante", "params": {}}


def _requete(port: int, methode: str, chemin: str, corps=None,
             entetes: dict | None = None) -> tuple[int, str, dict | None, str]:
    """Envoie une requête HTTP locale et renvoie (statut, texte, JSON, contexte)."""
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    headers = dict(entetes or {})
    body = None
    if corps is not None:
        if isinstance(corps, dict):
            body = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            headers.setdefault("Content-Type", "application/json")
        elif isinstance(corps, str):
            body = corps.encode("utf-8")
        else:
            body = bytes(corps)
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
    contexte = (f"REQUÊTE {methode} http://127.0.0.1:{port}{chemin} "
                f"entetes={headers} corps={corps!r} | RÉPONSE HTTP {statut} "
                f"corps={texte[:300]!r}")
    return statut, texte, obj, contexte


class TestHotesReseau(unittest.TestCase):
    """A65 : allowlist d'hôtes supplémentaires du serveur local."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.serveurs: list = []
        cls.fils: list[threading.Thread] = []
        cls.port_defaut = cls._demarrer(None)
        cls.port_allow = cls._demarrer(["exemple.local", "10.0.0.5"])

    @classmethod
    def _demarrer(cls, hotes: list[str] | None) -> int:
        srv = S.creer_serveur("127.0.0.1", 0, hotes_supplementaires=hotes)
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        cls.serveurs.append(srv)
        cls.fils.append(fil)
        return srv.server_address[1]

    @classmethod
    def tearDownClass(cls) -> None:
        for srv in cls.serveurs:
            srv.shutdown()
            srv.server_close()
        for fil in cls.fils:
            fil.join(timeout=5)

    def _exiger_statut(self, rep: tuple, attendu: int) -> dict | None:
        statut, _texte, obj, contexte = rep
        self.assertEqual(statut, attendu,
                         f"{contexte} — attendu HTTP {attendu}, obtenu {statut}")
        return obj

    def _exiger_refus(self, rep: tuple, code: str) -> None:
        obj = self._exiger_statut(rep, 403)
        self.assertIsInstance(obj, dict, f"{rep[3]} — réponse JSON attendue")
        refus = obj.get("refus") or {}
        self.assertEqual(refus.get("code"), code,
                         f"{rep[3]} — attendu refus.code={code!r}, "
                         f"obtenu {refus.get('code')!r}")

    # -- 1) comportement par défaut ---------------------------------------
    def test_01_defaut_refuse_hote_et_origine_inconnus(self) -> None:
        self.assertEqual(self.serveurs[0].hotes_autorises, S.HOSTS_AUTORISES,
                         "l'allowlist par défaut doit rester exactement HOSTS_AUTORISES")
        self._exiger_refus(
            _requete(self.port_defaut, "GET", "/api/v1/sante",
                     entetes={"Host": "evil.example"}),
            "HOTE_REFUSE")
        self._exiger_refus(
            _requete(self.port_defaut, "POST", "/api/v1/commande",
                     corps=REQUETE_SANTE,
                     entetes={"Origin": "http://evil.example"}),
            "ORIGINE_REFUSEE")

    # -- 2) allowlist supplémentaire --------------------------------------
    def test_02_allowlist_accepte_hotes_declares(self) -> None:
        for hote in ("exemple.local", "exemple.local:8765", "10.0.0.5"):
            with self.subTest(hote=hote):
                rep = _requete(self.port_allow, "GET", "/api/v1/sante",
                               entetes={"Host": hote})
                obj = self._exiger_statut(rep, 200)
                self.assertEqual((obj or {}).get("statut"), "ok", rep[3])

    def test_03_allowlist_accepte_origines_declarees(self) -> None:
        for origine in ("http://exemple.local", "http://exemple.local:8080"):
            with self.subTest(origine=origine):
                rep = _requete(self.port_allow, "POST", "/api/v1/commande",
                               corps=REQUETE_SANTE,
                               entetes={"Origin": origine})
                obj = self._exiger_statut(rep, 200)
                self.assertEqual((obj or {}).get("statut"), "ok", rep[3])

    def test_04_allowlist_garde_les_refus(self) -> None:
        self._exiger_refus(
            _requete(self.port_allow, "GET", "/api/v1/sante",
                     entetes={"Host": "evil.example"}),
            "HOTE_REFUSE")
        self._exiger_refus(
            _requete(self.port_allow, "GET", "/api/v1/sante",
                     entetes={"Host": "evil.example:8765"}),
            "HOTE_REFUSE")
        self._exiger_refus(
            _requete(self.port_allow, "POST", "/api/v1/commande",
                     corps=REQUETE_SANTE,
                     entetes={"Origin": "http://evil.example"}),
            "ORIGINE_REFUSEE")

    # -- 3) loopback toujours accepté -------------------------------------
    def test_05_loopback_toujours_accepte(self) -> None:
        for port in (self.port_defaut, self.port_allow):
            for hote in ("127.0.0.1", "localhost", "127.0.0.1:8765", "localhost:8765"):
                with self.subTest(port=port, hote=hote):
                    rep = _requete(port, "GET", "/api/v1/sante",
                                   entetes={"Host": hote})
                    obj = self._exiger_statut(rep, 200)
                    self.assertEqual((obj or {}).get("statut"), "ok", rep[3])
            for origine in ("http://127.0.0.1", "http://localhost:8080"):
                with self.subTest(port=port, origine=origine):
                    rep = _requete(port, "POST", "/api/v1/commande",
                                   corps=REQUETE_SANTE,
                                   entetes={"Origin": origine})
                    obj = self._exiger_statut(rep, 200)
                    self.assertEqual((obj or {}).get("statut"), "ok", rep[3])

    # -- 4) validation et normalisation -----------------------------------
    def test_06_entrees_invalides_levent_valueerror(self) -> None:
        for entree in ("", "http://x", "a/b", "a b"):
            with self.subTest(entree=entree):
                with self.assertRaises(ValueError):
                    S.creer_serveur("127.0.0.1", 0,
                                    hotes_supplementaires=[entree])

    def test_07_normalisation_et_fusion(self) -> None:
        srv = S.creer_serveur(
            "127.0.0.1", 0,
            hotes_supplementaires=["EXEMPLE.local", "10.0.0.5:8765", "[::1]"])
        try:
            self.assertEqual(
                srv.hotes_autorises,
                S.HOSTS_AUTORISES | {"exemple.local", "10.0.0.5", "[::1]"})
        finally:
            srv.server_close()

    # -- 5) environnement et CLI ------------------------------------------
    def test_08_env_drave_hotes_est_lu(self) -> None:
        capture: dict = {}

        class FauxServeur:
            tls = False
            server_address = ("127.0.0.1", 12345)
            hotes_autorises = S.HOSTS_AUTORISES

            def serve_forever(self) -> None:
                return

            def server_close(self) -> None:
                return

        def faux_creer(*args, **kwargs):
            capture["kwargs"] = kwargs
            return FauxServeur()

        with mock.patch.dict(os.environ, {"DRAVE_HOTES": "a.local, ,b.local,"},
                             clear=True):
            with mock.patch.object(S, "creer_serveur", side_effect=faux_creer):
                S.servir("127.0.0.1", 0)
        self.assertEqual(capture["kwargs"].get("hotes_supplementaires"),
                         ["a.local", "b.local"])

    def test_09_cli_serveur_help_mentionne_hotes(self) -> None:
        r = subprocess.run([sys.executable, "-m", "tools.interfaces.serveur", "--help"],
                           cwd=str(RACINE), capture_output=True, text=True, timeout=30)
        self.assertEqual(r.returncode, 0,
                         f"serveur --help code={r.returncode} stderr={r.stderr!r}")
        self.assertIn("--hotes", r.stdout,
                      f"option --hotes absente de l'aide serveur : {r.stdout!r}")
        self.assertIn("--hote", r.stdout,
                      f"option --hote absente de l'aide serveur : {r.stdout!r}")
        self.assertIn("DRAVE_HOTES", r.stdout,
                      f"DRAVE_HOTES absent de l'aide serveur : {r.stdout!r}")

    def test_10_console_serve_expose_hotes(self) -> None:
        parseur = CONSOLE.construire_parseur()
        args = parseur.parse_args(["serve", "--hotes", "a.local,b.local"])
        self.assertEqual(args.hotes, "a.local,b.local")
        self.assertEqual(args.hote, "127.0.0.1")
        self.assertIsNone(parseur.parse_args(["serve"]).hotes)
        r = subprocess.run(
            [sys.executable, "-m", "tools.interfaces.console", "serve", "--help"],
            cwd=str(RACINE), capture_output=True, text=True, timeout=30)
        self.assertEqual(r.returncode, 0,
                         f"console serve --help code={r.returncode} stderr={r.stderr!r}")
        self.assertIn("--hotes", r.stdout,
                      f"option --hotes absente de l'aide console serve : {r.stdout!r}")
        r2 = subprocess.run(
            [sys.executable, "-m", "tools.interfaces.console", "--help"],
            cwd=str(RACINE), capture_output=True, text=True, timeout=30)
        self.assertEqual(r2.returncode, 0,
                         f"console --help code={r2.returncode} stderr={r2.stderr!r}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
