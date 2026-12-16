#!/usr/bin/env python3
"""test_fuzz_http.py — A92 : robustesse HTTP par fuzzing déterministe.

Génère 80 requêtes aléatoires reproductibles (`random.Random(20261216)`) contre un
serveur éphémère `127.0.0.1:0` **sans jeton** : méthodes variées (GET/POST/DELETE/
PUT/PATCH/OPTIONS/HEAD/XYZ), chemins normaux, inconnus, sessions, `%`, `..`, très
long (500 caractères) et `//`, en-têtes `Content-Length` bizarres (`-1`, `abc`, `0`,
`1048577` sans corps), corps JSON aléatoires, invalides ou tronqués (jamais > 1 Mio
réellement envoyés), `Content-Type` varié, `Host: 127.0.0.1`.

Pour chaque requête : réponse HTTP valide sans 500 ni `Traceback`/`Internal Server
Error`, ou connexion fermée sans blocage ; le serveur reste vivant (`GET
/api/v1/sante` -> 200) et aucun thread/résidu ne subsiste après arrêt propre. Trois
contrôles négatifs nommés vérifient Host invalide -> 403, JSON invalide -> 400 et
chemin inconnu -> 404.

Usage : `python3 -m unittest tools.tests.interactions.test_fuzz_http -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import random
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

SEED = 20261216
NB_REQUETES = 80
METHODES = ("GET", "POST", "DELETE", "PUT", "PATCH", "OPTIONS", "HEAD", "XYZ")
STATUTS_ACCEPTES = frozenset({200, 400, 401, 403, 404, 405, 413, 422, 429, 501})
CTYPES = (
    "application/json",
    "application/json; charset=utf-8",
    "text/plain",
    "application/xml",
    "application/octet-stream",
    "text/html",
    None,
)
REPONSES_INTERDITES = ("Traceback", "Internal Server Error")


class Resultat:
    """Réponse observée (ou fermeture/échec) avec le contexte exact de la requête."""

    def __init__(self, *, mode: str, methode: str, chemin: str, port: int,
                 entetes: dict, corps, requete_brute: bytes | None,
                 statut: int | None = None, entetes_reponse: dict | None = None,
                 octets: bytes = b"", ferme_sans_reponse: bool = False,
                 bloque: bool = False, erreur: str | None = None) -> None:
        self.mode = mode
        self.methode = methode
        self.chemin = chemin
        self.port = port
        self.entetes = entetes
        self.corps = corps
        self.requete_brute = requete_brute
        self.statut = statut
        self.entetes_reponse = entetes_reponse or {}
        self.octets = octets
        self.ferme_sans_reponse = ferme_sans_reponse
        self.bloque = bloque
        self.erreur = erreur

    @property
    def texte(self) -> str:
        return self.octets.decode("utf-8", errors="replace")

    def contexte(self) -> str:
        if self.requete_brute is not None:
            requete = f"BRUT {self.requete_brute[:2000]!r}"
        else:
            requete = (
                f"{self.methode} http://127.0.0.1:{self.port}{self.chemin} "
                f"entetes={self.entetes} corps={self.corps!r}")
        if self.bloque:
            reponse = f"BLOCAGE/TIMEOUT ({self.erreur})"
        elif self.erreur is not None:
            reponse = f"ERREUR ({self.erreur})"
        elif self.ferme_sans_reponse:
            reponse = "AUCUNE RÉPONSE HTTP (connexion fermée)"
        else:
            reponse = (
                f"HTTP {self.statut} entetes={self.entetes_reponse} "
                f"corps={self.texte[:500]!r}")
        return f"REQUÊTE {requete} | RÉPONSE {reponse}"


def _texte_aleatoire(rng: random.Random, longueur: int) -> str:
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_.~"
    return "".join(rng.choice(alphabet) for _ in range(longueur))


def _corps_json_aleatoire(rng: random.Random) -> bytes:
    choix = rng.randrange(5)
    if choix == 0:
        obj = {
            "genre": rng.choice(["interaction", "executeur", "inconnu",
                                 "x" * rng.randint(1, 20)]),
            "valeur": rng.randint(-5, 1000),
            "texte": "é" * rng.randint(0, 30),
        }
    elif choix == 1:
        obj = {
            "schema": "drave.fuzz", "version": rng.randint(0, 3),
            "commande": rng.choice(["sante", "inconnue", "", "session.lister"]),
            "params": {"a": [1, 2, rng.randint(0, 9)]},
        }
    elif choix == 2:
        obj = {f"cle_{rng.randint(0, 999)}": rng.random()}
    elif choix == 3:
        obj = {
            "type": rng.choice(["demande", "interruption", "zzz"]),
            "surface": "jouer case:" + str(rng.randint(0, 8)),
        }
    else:
        obj = {
            "action": {"jeu": "morpion", "champ": "x" * rng.randint(0, 40)},
            "contexte": {"permissions": []},
        }
    return json.dumps(obj, ensure_ascii=False).encode("utf-8")


def _generer_requetes() -> list[dict]:
    """Génère exactement 80 requêtes déterministes à partir de `SEED`."""
    rng = random.Random(SEED)

    methodes = [m for m in METHODES for _ in range(10)]
    rng.shuffle(methodes)

    chemins: list[str] = []
    chemins += ["/"] * 4
    chemins += ["/api/v1/sante"] * 4
    chemins += ["/api/v1/version"] * 3
    chemins += ["/api/v1/capacites"] * 3
    chemins += ["/api/v1/sessions"] * 3
    chemins += ["/api/v1/commande"] * 3
    for _ in range(12):
        chemins.append("/api/v1/" + _texte_aleatoire(rng, rng.randint(1, 12)))
    actions = ("evenement", "executer", "annuler", "audit", "inconnu", "")
    for _ in range(16):
        sid = _texte_aleatoire(rng, rng.randint(1, 16))
        action = rng.choice(actions)
        chemins.append(
            f"/api/v1/sessions/{sid}/{action}" if action
            else f"/api/v1/sessions/{sid}")
    pourcents = (
        "/api/v1/sessions/%ZZ/audit",
        "/api/v1/%2e%2e/%2e%2e/etc/passwd",
        "/api/v1/sante%00",
        "/%",
        "/api/v1/sessions/100%25/audit",
        "/api/v1/%",
        "/api/v1/sessions/%2F/evenement",
        "/api/v10%sante",
    )
    for _ in range(10):
        chemins.append(rng.choice(pourcents))
    remontees = (
        "/api/v1/../api/v1/sante",
        "/../etc/passwd",
        "/api/v1/sessions/../sante",
        "/api/v1/./sante",
        "/api/v1/sessions/../../secret/audit",
        "/..",
    )
    for _ in range(8):
        chemins.append(rng.choice(remontees))
    long_chemin = "/api/v1/" + "a" * (500 - len("/api/v1/"))
    chemins += [long_chemin] * 6
    chemins += ["//"] * 8
    assert len(chemins) == NB_REQUETES, len(chemins)
    rng.shuffle(chemins)

    profils = (
        ["json_aleatoire"] * 16
        + ["json_invalide"] * 12
        + ["sans_corps"] * 8
        + ["cl_negatif"] * 8
        + ["cl_abc"] * 8
        + ["cl_zero"] * 8
        + ["cl_trop_grand"] * 8
        + ["corps_tronque"] * 12
    )
    assert len(profils) == NB_REQUETES, len(profils)
    rng.shuffle(profils)

    invalides = (
        b'{"genre":',
        b"pas du JSON",
        b"{",
        b"[]",
        b"null",
        b"123",
        b'{"x": 1,,}',
        b'{"a": "\xff"}',
        b'"texte"',
        b'{"a": [1, 2',
    )

    requetes: list[dict] = []
    for i, (methode, chemin, profil) in enumerate(
            zip(methodes, chemins, profils), 1):
        entetes = {"Host": "127.0.0.1", "Connection": "close"}
        ctype = rng.choice(CTYPES)
        if ctype is not None:
            entetes["Content-Type"] = ctype
        req = {"indice": i, "methode": methode, "chemin": chemin,
               "profil": profil, "entetes": entetes, "mode": "http",
               "corps": None, "requete_brute": None}
        if profil == "json_aleatoire":
            req["corps"] = _corps_json_aleatoire(rng)
            entetes["Content-Type"] = rng.choice(
                [c for c in CTYPES if c is not None])
        elif profil == "json_invalide":
            req["corps"] = rng.choice(invalides)
        elif profil == "sans_corps":
            req["corps"] = None
        elif profil in ("cl_negatif", "cl_abc", "cl_zero", "cl_trop_grand"):
            req["mode"] = "brut"
            valeur = {
                "cl_negatif": "-1",
                "cl_abc": "abc",
                "cl_zero": "0",
                "cl_trop_grand": str(S.MAX_CORPS + 1),
            }[profil]
            entetes["Content-Length"] = valeur
            req["corps"] = b""
        else:  # corps_tronque
            req["mode"] = "brut"
            complet = json.dumps(
                {"texte": "x" * rng.randint(20, 80),
                 "n": rng.randint(0, 9)},
                ensure_ascii=False).encode("utf-8")
            entetes["Content-Length"] = str(len(complet))
            req["corps"] = complet[:max(1, len(complet) // 2)]
        requetes.append(req)
    return requetes


def _construire_brut(methode: str, chemin: str, entetes: dict,
                     corps: bytes) -> bytes:
    lignes = [f"{methode} {chemin} HTTP/1.1"]
    lignes += [f"{nom}: {valeur}" for nom, valeur in entetes.items()]
    return ("\r\n".join(lignes) + "\r\n\r\n").encode("latin-1") + corps


class TestFuzzHttp(unittest.TestCase):
    """Robustesse HTTP de `tools/interfaces/serveur.py` (A92)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a92_")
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
                                   name="serveur-a92-fuzz")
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
                "thread du serveur A92 encore actif après shutdown/server_close")
        try:
            C.configurer(socle_path="", sessions_path="",
                         reinitialiser_store=True)
        finally:
            cls.temp.cleanup()
        if echec is not None:
            raise echec

    # -- envoi -------------------------------------------------------------
    def _envoyer_http(self, req: dict, port: int) -> Resultat:
        corps = req["corps"]
        entetes = dict(req["entetes"])
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
        try:
            conn.request(req["methode"], req["chemin"], body=corps,
                         headers=entetes)
            rep = conn.getresponse()
            brut = rep.read()
            hs = {k.lower(): v for k, v in rep.getheaders()}
            return Resultat(
                mode="http", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=entetes, corps=corps,
                requete_brute=None, statut=rep.status, entetes_reponse=hs,
                octets=brut)
        except TimeoutError as exc:
            return Resultat(
                mode="http", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=entetes, corps=corps, requete_brute=None,
                bloque=True, erreur=f"{type(exc).__name__}: {exc}")
        except (http.client.RemoteDisconnected, ConnectionResetError,
                BrokenPipeError) as exc:
            return Resultat(
                mode="http", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=entetes, corps=corps, requete_brute=None,
                ferme_sans_reponse=True,
                erreur=f"{type(exc).__name__}: {exc}")
        except (OSError, http.client.HTTPException, ValueError) as exc:
            return Resultat(
                mode="http", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=entetes, corps=corps, requete_brute=None,
                erreur=f"{type(exc).__name__}: {exc}")
        finally:
            conn.close()

    def _envoyer_brut(self, req: dict, port: int) -> Resultat:
        corps = req["corps"] or b""
        brut = _construire_brut(req["methode"], req["chemin"], req["entetes"],
                                corps)
        donnees = b""
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=3) as sock:
                sock.settimeout(3)
                sock.sendall(brut)
                try:
                    sock.shutdown(socket.SHUT_WR)
                except OSError:
                    pass
                while True:
                    morceau = sock.recv(65536)
                    if not morceau:
                        break
                    donnees += morceau
        except (TimeoutError, socket.timeout) as exc:
            return Resultat(
                mode="brut", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=req["entetes"], corps=corps,
                requete_brute=brut, bloque=True,
                erreur=f"{type(exc).__name__}: {exc}")
        except (ConnectionResetError, BrokenPipeError) as exc:
            if not donnees:
                return Resultat(
                    mode="brut", methode=req["methode"], chemin=req["chemin"],
                    port=port, entetes=req["entetes"], corps=corps,
                    requete_brute=brut, ferme_sans_reponse=True,
                    erreur=f"{type(exc).__name__}: {exc}")
            return Resultat(
                mode="brut", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=req["entetes"], corps=corps,
                requete_brute=brut, erreur=f"{type(exc).__name__}: {exc}")
        except OSError as exc:
            return Resultat(
                mode="brut", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=req["entetes"], corps=corps,
                requete_brute=brut, erreur=f"{type(exc).__name__}: {exc}")
        if not donnees:
            return Resultat(
                mode="brut", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=req["entetes"], corps=corps,
                requete_brute=brut, ferme_sans_reponse=True)
        fin = donnees.find(b"\r\n\r\n")
        if fin < 0:
            return Resultat(
                mode="brut", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=req["entetes"], corps=corps,
                requete_brute=brut,
                erreur=f"réponse tronquée/sans fins d'en-têtes : {donnees[:200]!r}")
        lignes = donnees[:fin].split(b"\r\n")
        try:
            ligne_statut = lignes[0].decode("latin-1")
            morceaux = ligne_statut.split(" ", 2)
            if len(morceaux) < 2 or not morceaux[0].startswith("HTTP/"):
                raise ValueError(f"ligne de statut invalide : {ligne_statut!r}")
            statut = int(morceaux[1])
            hs = {}
            for ligne in lignes[1:]:
                if b":" in ligne:
                    nom, valeur = ligne.split(b":", 1)
                    hs[nom.decode("latin-1").strip().lower()] = (
                        valeur.decode("latin-1").strip())
        except (UnicodeDecodeError, ValueError) as exc:
            return Resultat(
                mode="brut", methode=req["methode"], chemin=req["chemin"],
                port=port, entetes=req["entetes"], corps=corps,
                requete_brute=brut,
                erreur=f"réponse HTTP brute illisible : {exc} ; {donnees[:200]!r}")
        return Resultat(
            mode="brut", methode=req["methode"], chemin=req["chemin"],
            port=port, entetes=req["entetes"], corps=corps,
            requete_brute=brut, statut=statut, entetes_reponse=hs,
            octets=donnees[fin + 4:])

    def _envoyer(self, req: dict, port: int) -> Resultat:
        if req["mode"] == "brut":
            return self._envoyer_brut(req, port)
        return self._envoyer_http(req, port)

    # -- contrôles ---------------------------------------------------------
    def _verifier_sain(self, res: Resultat) -> None:
        ctx = res.contexte()
        self.assertFalse(
            res.bloque, f"{ctx} — blocage/timeout au lieu d'une réponse ou "
                        f"d'une fermeture propre")
        self.assertIsNone(
            res.erreur, f"{ctx} — erreur de transport/réponse inattendue")
        if res.ferme_sans_reponse:
            return
        self.assertIsNotNone(res.statut, f"{ctx} — statut HTTP absent")
        self.assertNotEqual(
            res.statut, 500,
            f"{ctx} — HTTP 500 interdit (aucune erreur interne attendue)")
        self.assertIn(
            res.statut, STATUTS_ACCEPTES,
            f"{ctx} — statut HTTP {res.statut} hors ensemble accepté "
            f"{sorted(STATUTS_ACCEPTES)}")
        texte = res.texte
        for interdit in REPONSES_INTERDITES:
            self.assertNotIn(
                interdit, texte,
                f"{ctx} — trace d'exception/erreur interne interdite : "
                f"{interdit!r}")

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

    # -- 1) fuzzing 80 requêtes -------------------------------------------
    def test_01_fuzz_80_requetes_et_serveur_vivant(self) -> None:
        requetes = _generer_requetes()
        self.assertEqual(len(requetes), NB_REQUETES,
                         f"{NB_REQUETES} requêtes attendues, "
                         f"obtenu {len(requetes)}")
        methodes_vues = {r["methode"] for r in requetes}
        self.assertTrue(
            set(METHODES) <= methodes_vues,
            f"méthodes manquantes dans la génération : "
            f"{sorted(set(METHODES) - methodes_vues)}")
        profils_vus = {r["profil"] for r in requetes}
        self.assertEqual(
            len(profils_vus), 8,
            f"profils de corps manquants : {sorted(profils_vus)}")
        avant = set(threading.enumerate())
        for req in requetes:
            res = self._envoyer(req, self.port)
            contexte = (f"requête #{req['indice']} profil={req['profil']} "
                        f"{res.contexte()}")
            try:
                self._verifier_sain(res)
            except AssertionError as exc:
                self.fail(f"{contexte} — {exc}")
            self._sante_200(
                self.port,
                f"après requête #{req['indice']} {req['methode']} "
                f"{req['chemin']!r} (profil {req['profil']})")
        restants = self._attendre_fin_threads(avant)
        self.assertFalse(
            restants,
            "threads résiduels après le fuzzing : "
            f"{sorted(t.name for t in restants)}")

    # -- 2) contrôles négatifs nommés -------------------------------------
    def test_02_controles_negatifs_nommes(self) -> None:
        cas = [
            (
                "host_invalide",
                {"methode": "GET", "chemin": "/api/v1/sante", "mode": "http",
                 "entetes": {"Host": "evil.example", "Connection": "close"},
                 "corps": None, "profil": "negatif_host"},
                403, "HOTE_REFUSE",
            ),
            (
                "json_invalide",
                {"methode": "POST", "chemin": "/api/v1/commande",
                 "mode": "http", "profil": "negatif_json",
                 "entetes": {"Host": "127.0.0.1", "Connection": "close",
                             "Content-Type": "application/json"},
                 "corps": b'{"schema": '},
                400, "REQUETE_INVALIDE",
            ),
            (
                "chemin_inconnu",
                {"methode": "GET", "chemin": "/api/v1/chemin-inconnu-a92",
                 "mode": "http", "profil": "negatif_chemin",
                 "entetes": {"Host": "127.0.0.1", "Connection": "close"},
                 "corps": None},
                404, "CHEMIN_INCONNU",
            ),
        ]
        self.assertGreaterEqual(len(cas), 3)
        for indice, (nom, req, statut_attendu, code_attendu) in enumerate(
                cas, 1):
            res = self._envoyer(req, self.port)
            ctx = (f"contrôle négatif #{indice} {nom} {res.contexte()} — "
                   f"attendu HTTP {statut_attendu} refus {code_attendu!r}")
            try:
                self._verifier_sain(res)
            except AssertionError as exc:
                self.fail(f"{ctx} : {exc}")
            self.assertIsNotNone(res.statut, f"{ctx}, aucune réponse HTTP")
            self.assertEqual(res.statut, statut_attendu, ctx)
            try:
                obj = json.loads(res.texte)
            except json.JSONDecodeError as exc:
                self.fail(f"{ctx} : réponse JSON invalide ({exc}) : "
                          f"{res.texte[:300]!r}")
            refus = obj.get("refus") if isinstance(obj, dict) else None
            self.assertIsInstance(
                refus, dict, f"{ctx} : refus nommé attendu, obtenu {obj!r}")
            self.assertEqual(
                refus.get("code"), code_attendu,
                f"{ctx} : code de refus attendu {code_attendu!r}, "
                f"obtenu {refus.get('code')!r}")
            self._sante_200(
                self.port, f"après contrôle négatif #{indice} {nom}")

    # -- 3) arrêt propre et absence de thread bloqué ----------------------
    def test_03_arret_propre_sans_thread_bloquant(self) -> None:
        avant = set(threading.enumerate())
        srv = S.creer_serveur(
            "127.0.0.1", 0, socle_path=str(self.socle),
            sessions_path=str(self.sessions))
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True,
                               name="serveur-a92-arret")
        fil.start()
        time.sleep(0.05)
        try:
            req = {
                "indice": 0, "methode": "POST", "chemin": "/api/v1/commande",
                "profil": "arret", "mode": "http",
                "entetes": {"Host": "127.0.0.1", "Connection": "close",
                            "Content-Type": "application/json"},
                "corps": b'{"invalide":', "requete_brute": None,
            }
            res = self._envoyer(req, port)
            try:
                self._verifier_sain(res)
            except AssertionError as exc:
                self.fail(f"requête de vivacité avant arrêt : {exc}")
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
