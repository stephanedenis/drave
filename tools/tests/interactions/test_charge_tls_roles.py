#!/usr/bin/env python3
"""test_charge_tls_roles.py — A272 : charge TLS multi-rôles sur serveur éphémère.

Monte un serveur `127.0.0.1:0` en TLS auto-signé (certificat `openssl` temporaire,
contexte client non vérifié) avec socle/sessions temporaires et deux jetons rôles
(`alice` : `partie.jouer` + `maths.calculer` ; `bob` : `partie.jouer`). Six threads
envoient chacun 20 requêtes HTTPS mélangées, soit 120 requêtes : santé alice/bob,
diagnostic et version alice, commandes `sante`, `format.lire` markdown,
`action.interpreter`, création de session interaction alice/bob, chemin inconnu
(404) et absence de jeton (401). Vérifie les 120 réponses, la distribution des
codes (200, 401, 404 uniquement), l'absence de 500/Traceback, les enveloppes JSON
valides, l'absence des jetons dans réponses et en-têtes, les latences p50/p95/max,
la santé après charge (200), l'arrêt propre < 2 s sans thread résiduel, et le
contrôle négatif (≥ 10 refus 401 nommés `JETON_MANQUANT`, 0 réponse 500).

Usage : `python3 -m unittest tools.tests.interactions.test_charge_tls_roles -v`
"""
from __future__ import annotations

import collections
import http.client
import json
import math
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

JETON_ALICE = "jeton-alice-a272"
JETON_BOB = "jeton-bob-a272"
JETONS = {
    JETON_ALICE: {"nom": "alice", "permissions": ["partie.jouer", "maths.calculer"]},
    JETON_BOB: {"nom": "bob", "permissions": ["partie.jouer"]},
}
AUTH_ALICE = {"Authorization": f"Bearer {JETON_ALICE}"}
AUTH_BOB = {"Authorization": f"Bearer {JETON_BOB}"}


def _requete_commande(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1,
            "commande": commande, "params": params}


REQUETE_SANTE = _requete_commande("sante", {})
REQUETE_FORMAT_MD = _requete_commande(
    "format.lire", {"format": "markdown", "surface": "# Titre"})
REQUETE_ACTION = _requete_commande(
    "action.interpreter",
    {"format": "commande-console", "surface": "jouer case:0"})
REQUETE_SESSION_INTERACTION = {"genre": "interaction"}


def _plan_charge() -> list[tuple[str, str, str, dict | None, dict, int, str]]:
    """Construit 120 requêtes = 10 cycles de 12 (90×200, 10×404, 20×401)."""
    cycle = [
        ("sante-alice", "GET", "/api/v1/sante", None, AUTH_ALICE, 200, ""),
        ("sante-bob", "GET", "/api/v1/sante", None, AUTH_BOB, 200, ""),
        ("diagnostic-alice", "GET", "/api/v1/diagnostic", None, AUTH_ALICE, 200, ""),
        ("version-alice", "GET", "/api/v1/version", None, AUTH_ALICE, 200, ""),
        ("commande-sante", "POST", "/api/v1/commande", REQUETE_SANTE,
         AUTH_ALICE, 200, ""),
        ("format-lire-markdown", "POST", "/api/v1/commande", REQUETE_FORMAT_MD,
         AUTH_ALICE, 200, ""),
        ("action-interpreter", "POST", "/api/v1/commande", REQUETE_ACTION,
         AUTH_ALICE, 200, ""),
        ("session-interaction-alice", "POST", "/api/v1/sessions",
         REQUETE_SESSION_INTERACTION, AUTH_ALICE, 200, ""),
        ("session-interaction-bob", "POST", "/api/v1/sessions",
         REQUETE_SESSION_INTERACTION, AUTH_BOB, 200, ""),
        ("chemin-inconnu", "GET", "/api/v1/inconnu", None, AUTH_ALICE, 404,
         "CHEMIN_INCONNU"),
        ("sans-jeton-sante", "GET", "/api/v1/sante", None, {}, 401,
         "JETON_MANQUANT"),
        ("sans-jeton-version", "GET", "/api/v1/version", None, {}, 401,
         "JETON_MANQUANT"),
    ]
    return [entree for _ in range(10) for entree in cycle]


def _percentile(valeurs: list[float], fraction: float) -> float:
    tri = sorted(valeurs)
    rang = max(1, math.ceil(fraction * len(tri)))
    return tri[min(rang - 1, len(tri) - 1)]


def _requete_https(ctx: ssl.SSLContext, port: int, methode: str, chemin: str,
                   corps=None, entetes: dict | None = None
                   ) -> tuple[int, str, dict | None, dict, str, float]:
    """Requête HTTPS locale non vérifiée ; renvoie statut, texte, JSON, en-têtes,
    contexte et latence en millisecondes."""
    headers = dict(entetes or {})
    body = None
    if corps is not None:
        body = json.dumps(corps, ensure_ascii=False).encode("utf-8")
        headers.setdefault("Content-Type", "application/json")
    conn = http.client.HTTPSConnection("127.0.0.1", port, timeout=5, context=ctx)
    debut = time.perf_counter()
    try:
        conn.request(methode, chemin, body=body, headers=headers)
        rep = conn.getresponse()
        data = rep.read()
        statut = rep.status
        entetes_rep = {k.lower(): v for k, v in rep.getheaders()}
    finally:
        conn.close()
        duree_ms = (time.perf_counter() - debut) * 1000.0
    texte = data.decode("utf-8", "replace")
    try:
        obj = json.loads(texte)
    except json.JSONDecodeError:
        obj = None
    contexte = (f"REQUÊTE {methode} https://127.0.0.1:{port}{chemin} "
                f"entetes={headers} corps={corps!r} | RÉPONSE HTTP {statut} "
                f"corps={texte[:300]!r}")
    return statut, texte, obj, entetes_rep, contexte, duree_ms


class TestChargeTlsRoles(unittest.TestCase):
    """A272 : 120 requêtes HTTPS concurrentes, rôles, enveloppes et arrêt propre."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.dossier_cert = tempfile.TemporaryDirectory(prefix="drave_a272_cert_")
        cls.cert = pathlib.Path(cls.dossier_cert.name) / "cert.pem"
        cls.cle = pathlib.Path(cls.dossier_cert.name) / "key.pem"
        resultat = subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
             "-keyout", str(cls.cle), "-out", str(cls.cert), "-days", "1",
             "-subj", "/CN=localhost"],
            capture_output=True, text=True, timeout=30)
        if resultat.returncode != 0:
            raise AssertionError(
                f"génération du certificat openssl échouée "
                f"(code={resultat.returncode}) : stderr={resultat.stderr!r}")
        cls.ctx_client = ssl.create_default_context()
        cls.ctx_client.check_hostname = False
        cls.ctx_client.verify_mode = ssl.CERT_NONE

    @classmethod
    def tearDownClass(cls) -> None:
        cls.dossier_cert.cleanup()

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="drave_a272_")
        self.socle = pathlib.Path(self.temp.name) / "socle.jsonl"
        self.sessions = pathlib.Path(self.temp.name) / "sessions.json"
        self.serveur = None
        self.fil = None
        self.arrete = False

    def tearDown(self) -> None:
        if self.serveur is not None and not self.arrete:
            try:
                self.serveur.shutdown()
            finally:
                self.serveur.server_close()
            if self.fil is not None:
                self.fil.join(timeout=5)
        if self.fil is not None:
            self.assertFalse(self.fil.is_alive(),
                             "thread serveur encore actif au nettoyage")
        self.temp.cleanup()

    def _verifier_reponse(self, nom: str, rep: tuple, attendu: int,
                          code_refus: str) -> tuple[int, str, str]:
        statut, texte, obj, entetes_rep, contexte, _duree = rep
        self.assertEqual(statut, attendu,
                         f"{nom} : {contexte} — attendu HTTP {attendu}, "
                         f"obtenu {statut}")
        self.assertNotIn("Traceback", texte, f"{nom} : trace Python dans {contexte}")
        self.assertNotIn("Traceback", json.dumps(entetes_rep),
                         f"{nom} : trace Python dans les en-têtes")
        self.assertNotIn("500", str(statut), f"{nom} : réponse 500 interdite")
        self.assertIsInstance(obj, dict, f"{nom} : {contexte} — JSON objet attendu")
        self.assertEqual(obj.get("schema"), C.SCHEMA_REPONSE,
                         f"{nom} : {contexte} — schéma d'enveloppe invalide")
        self.assertEqual(obj.get("version"), 1,
                         f"{nom} : {contexte} — version d'enveloppe invalide")
        self.assertIn("application/json", entetes_rep.get("content-type", ""),
                      f"{nom} : {contexte} — Content-Type JSON attendu")
        self.assertIn(obj.get("statut"), ("ok", "refus"),
                      f"{nom} : {contexte} — statut d'enveloppe invalide")
        code = ""
        if statut == 200:
            self.assertEqual(obj.get("statut"), "ok", f"{nom} : {contexte}")
            self.assertIsInstance(obj.get("resultat"), dict,
                                  f"{nom} : {contexte} — resultat objet attendu")
        else:
            self.assertEqual(obj.get("statut"), "refus", f"{nom} : {contexte}")
            refus = obj.get("refus")
            self.assertIsInstance(refus, dict,
                                  f"{nom} : {contexte} — refus objet attendu")
            code = str((refus or {}).get("code") or "")
            self.assertTrue(code, f"{nom} : {contexte} — code de refus manquant")
            if code_refus:
                self.assertEqual(code, code_refus,
                                 f"{nom} : {contexte} — code de refus inattendu")
        for jeton in (JETON_ALICE, JETON_BOB):
            self.assertNotIn(jeton, texte,
                             f"{nom} : {contexte} — jeton présent dans le corps")
            self.assertNotIn(jeton, json.dumps(obj, ensure_ascii=False),
                             f"{nom} : {contexte} — jeton présent dans le JSON")
            self.assertNotIn(jeton, json.dumps(entetes_rep),
                             f"{nom} : {contexte} — jeton présent dans les en-têtes")
        return statut, texte, code

    def test_charge_mixte_tls_roles(self) -> None:
        plan = _plan_charge()
        self.assertEqual(len(plan), 120)
        lots = [plan[i::6] for i in range(6)]
        self.assertTrue(all(len(lot) == 20 for lot in lots))

        avant = set(threading.enumerate())
        srv = S.creer_serveur(
            "127.0.0.1", 0,
            cert=str(self.cert), cle=str(self.cle),
            jetons=JETONS,
            socle_path=str(self.socle),
            sessions_path=str(self.sessions))
        self.assertTrue(srv.tls, "le serveur cert/cle doit avoir tls=True")
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        self.serveur = srv
        self.fil = fil
        port = srv.server_address[1]

        resultats: list[tuple[str, tuple, int, str]] = []
        verrou = threading.Lock()
        temps_debut = time.monotonic()

        def travailleur(index: int, lot: list) -> None:
            locaux = []
            try:
                for nom, methode, chemin, corps, entetes, attendu, code_refus in lot:
                    rep = _requete_https(
                        self.ctx_client, port, methode, chemin,
                        corps=corps, entetes=entetes)
                    locaux.append((nom, rep, attendu, code_refus))
            except Exception as exc:  # noqa: BLE001 - collecté pour assertion
                locaux.append((f"thread-{index}-exception", (
                    0, f"{type(exc).__name__}: {exc}", None, {}, str(exc), 0.0),
                    0, ""))
            with verrou:
                resultats.extend(locaux)

        fils_clients = [
            threading.Thread(target=travailleur, args=(i, lots[i]), daemon=True)
            for i in range(6)
        ]
        try:
            for f in fils_clients:
                f.start()
            for f in fils_clients:
                f.join(timeout=15)
            for i, f in enumerate(fils_clients):
                self.assertFalse(f.is_alive(), f"thread client {i} encore actif")
            rep_sante_fin = _requete_https(
                self.ctx_client, port, "GET", "/api/v1/sante",
                entetes=AUTH_ALICE)
        finally:
            debut_arret = time.monotonic()
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=2)
            duree_arret = time.monotonic() - debut_arret
            self.arrete = True

        temps_total = time.monotonic() - temps_debut
        self.assertFalse(fil.is_alive(),
                         f"thread serveur TLS encore actif après arrêt "
                         f"({duree_arret:.3f} s)")
        self.assertLess(duree_arret, 2.0,
                        f"arrêt TLS trop long : {duree_arret:.3f} s (limite 2 s)")
        echeance = time.monotonic() + 2.0
        restants = set(threading.enumerate()) - avant
        while restants and time.monotonic() < echeance:
            time.sleep(0.01)
            restants = set(threading.enumerate()) - avant
        self.assertFalse(
            restants,
            "threads encore actifs après arrêt du serveur TLS : "
            f"{sorted(getattr(t, 'name', str(t)) for t in restants)}")

        self.assertEqual(len(resultats), 120,
                         f"120 réponses attendues, obtenu {len(resultats)}")
        self.assertFalse(
            any(nom.endswith("-exception") for nom, *_ in resultats),
            f"exceptions pendant la charge : "
            f"{[(n, r[1]) for n, r, *_ in resultats if n.endswith('-exception')]}")

        distribution: collections.Counter[int] = collections.Counter()
        latences: list[float] = []
        refus_401: list[tuple[str, str]] = []
        for nom, rep, attendu, code_refus in resultats:
            statut, _texte, code = self._verifier_reponse(
                nom, rep, attendu, code_refus)
            distribution[statut] += 1
            latences.append(rep[5])
            if statut == 401:
                refus_401.append((nom, code))

        self.assertEqual(set(distribution), {200, 401, 404},
                         f"distribution inattendue : {dict(distribution)}")
        self.assertEqual(distribution[200], 90, f"distribution : {dict(distribution)}")
        self.assertEqual(distribution[404], 10, f"distribution : {dict(distribution)}")
        self.assertEqual(distribution[401], 20, f"distribution : {dict(distribution)}")
        self.assertEqual(distribution.get(500, 0), 0,
                         f"aucune réponse 500 attendue : {dict(distribution)}")
        self.assertGreaterEqual(len(refus_401), 10,
                                f"contrôle négatif : {len(refus_401)} refus 401 nommés")
        self.assertTrue(all(code == "JETON_MANQUANT" for _nom, code in refus_401),
                        f"refus 401 non nommés JETON_MANQUANT : {refus_401}")

        self._verifier_reponse("sante-apres-charge", rep_sante_fin, 200, "")

        p50 = _percentile(latences, 0.50)
        p95 = _percentile(latences, 0.95)
        maximum = max(latences)
        print(
            f"A272 charge TLS : requetes=120 "
            f"distribution={dict(sorted(distribution.items()))} "
            f"p50={p50:.1f}ms p95={p95:.1f}ms max={maximum:.1f}ms "
            f"total={temps_total:.2f}s arret={duree_arret:.3f}s "
            f"refus_401={len(refus_401)} 500={distribution.get(500, 0)}",
            flush=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
