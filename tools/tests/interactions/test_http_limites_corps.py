#!/usr/bin/env python3
"""test_http_limites_corps.py — A252 : limites de corps HTTP de `tools/interfaces/serveur.py`.

Un serveur éphémère `127.0.0.1:0` **sans jeton** reçoit des POST `/api/v1/commande`
via `http.client` et sockets bruts : `Content-Length` absent, `0`, corps vide,
JSON invalide, corps valide `{"commande":"sante","params":{}}`, corps déclaré
au-delà de la limite (`1 Mio + 1`, `2 Mio`, `10 Mio`, sans envoyer tout le corps),
`Content-Length` énorme sans corps puis fermeture, et contrôles négatifs
`Content-Length` négatif/non numérique.

Pour chaque cas : réponse HTTP nommée (400/413/200 attendus, jamais 500 ni
`Traceback`/`Internal Server Error`), pas de blocage ni de timeout (chaque requête
< 5 s), et serveur sain après coup (`GET /api/v1/sante` -> 200). Un dernier test
vérifie l'arrêt propre du serveur en moins de 2 s sans thread résiduel.

Usage : `python3 -m unittest tools.tests.interactions.test_http_limites_corps -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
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

CHEMIN = "/api/v1/commande"
STATUTS_ATTENDUS = frozenset({200, 400, 413, 422})
REPONSES_INTERDITES = ("Traceback", "Internal Server Error")
DELAI_MAX_REQUETE = 5.0


class Resultat:
    """Réponse observée (statut, corps, durée, blocage éventuel)."""

    def __init__(self, *, nom: str, statut: int | None = None,
                 texte: str = "", entetes: dict | None = None,
                 duree: float = 0.0, bloque: bool = False,
                 erreur: str | None = None) -> None:
        self.nom = nom
        self.statut = statut
        self.texte = texte
        self.entetes = entetes or {}
        self.duree = duree
        self.bloque = bloque
        self.erreur = erreur

    def contexte(self) -> str:
        if self.bloque:
            reponse = f"BLOCAGE/TIMEOUT ({self.erreur})"
        elif self.erreur is not None:
            reponse = f"ERREUR ({self.erreur})"
        elif self.statut is None:
            reponse = "AUCUNE RÉPONSE HTTP"
        else:
            reponse = f"HTTP {self.statut} corps={self.texte[:300]!r}"
        return (f"cas {self.nom!r} : {reponse} "
                f"(durée {self.duree:.3f} s)")


def _construire_brut(entetes: dict[str, str], corps: bytes = b"") -> bytes:
    lignes = [f"POST {CHEMIN} HTTP/1.1"]
    lignes += [f"{nom}: {valeur}" for nom, valeur in entetes.items()]
    return ("\r\n".join(lignes) + "\r\n\r\n").encode("latin-1") + corps


def _parser_reponse(donnees: bytes, nom: str, duree: float) -> Resultat:
    if not donnees:
        return Resultat(nom=nom, duree=duree, erreur="connexion fermée sans réponse")
    fin = donnees.find(b"\r\n\r\n")
    if fin < 0:
        return Resultat(nom=nom, duree=duree,
                        erreur=f"réponse sans fin d'en-têtes : {donnees[:200]!r}")
    lignes = donnees[:fin].split(b"\r\n")
    try:
        morceaux = lignes[0].decode("latin-1").split(" ", 2)
        if len(morceaux) < 2 or not morceaux[0].startswith("HTTP/"):
            raise ValueError(f"ligne de statut invalide : {lignes[0]!r}")
        statut = int(morceaux[1])
        entetes = {}
        for ligne in lignes[1:]:
            if b":" in ligne:
                cle, valeur = ligne.split(b":", 1)
                entetes[cle.decode("latin-1").strip().lower()] = (
                    valeur.decode("latin-1").strip())
    except (UnicodeDecodeError, ValueError) as exc:
        return Resultat(nom=nom, duree=duree,
                        erreur=f"réponse HTTP illisible : {exc}")
    return Resultat(nom=nom, statut=statut,
                    texte=donnees[fin + 4:].decode("utf-8", errors="replace"),
                    entetes=entetes, duree=duree)


class TestHttpLimitesCorps(unittest.TestCase):
    """Limites de corps HTTP de `tools/interfaces/serveur.py` (A252)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a252_")
        cls.socle = pathlib.Path(cls.temp.name) / "socle.jsonl"
        cls.sessions = pathlib.Path(cls.temp.name) / "sessions.json"
        C.configurer(socle_path=str(cls.socle), sessions_path=str(cls.sessions),
                     reinitialiser_store=True)
        # Jeton volontairement absent : on teste le chemin sans authentification.
        cls.srv = S.creer_serveur("127.0.0.1", 0,
                                  socle_path=str(cls.socle),
                                  sessions_path=str(cls.sessions))
        cls.port = cls.srv.server_address[1]
        cls.fil = threading.Thread(target=cls.srv.serve_forever, daemon=True,
                                   name="serveur-a252-limites")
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
                "thread du serveur A252 encore actif après shutdown/server_close")
        try:
            C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)
        finally:
            cls.temp.cleanup()
        if echec is not None:
            raise echec

    # -- transports --------------------------------------------------------
    def _brut(self, nom: str, entetes: dict[str, str],
              corps: bytes = b"", timeout: float = 2.0,
              port: int | None = None) -> Resultat:
        port_cible = self.port if port is None else port
        brut = _construire_brut(entetes, corps)
        debut = time.monotonic()
        donnees = b""
        try:
            with socket.create_connection(("127.0.0.1", port_cible),
                                          timeout=timeout) as sock:
                sock.settimeout(timeout)
                sock.sendall(brut)
                try:
                    sock.shutdown(socket.SHUT_WR)
                except OSError:
                    pass
                while True:
                    try:
                        morceau = sock.recv(65536)
                    except (TimeoutError, socket.timeout) as exc:
                        return Resultat(nom=nom, duree=time.monotonic() - debut,
                                        bloque=True,
                                        erreur=f"{type(exc).__name__}: {exc}")
                    if not morceau:
                        break
                    donnees += morceau
        except (TimeoutError, socket.timeout) as exc:
            return Resultat(nom=nom, duree=time.monotonic() - debut,
                            bloque=True, erreur=f"{type(exc).__name__}: {exc}")
        except OSError as exc:
            return Resultat(nom=nom, duree=time.monotonic() - debut,
                            erreur=f"{type(exc).__name__}: {exc}")
        return _parser_reponse(donnees, nom, time.monotonic() - debut)

    def _http(self, nom: str, corps: bytes | None,
              entetes: dict[str, str] | None = None,
              timeout: float = 2.0) -> Resultat:
        debut = time.monotonic()
        base = {"Host": "127.0.0.1", "Connection": "close",
                "Content-Type": "application/json"}
        if entetes:
            base.update(entetes)
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=timeout)
        try:
            conn.request("POST", CHEMIN, body=corps, headers=base)
            rep = conn.getresponse()
            brut = rep.read()
            hs = {k.lower(): v for k, v in rep.getheaders()}
            return Resultat(nom=nom, statut=rep.status, texte=brut.decode(
                "utf-8", errors="replace"), entetes=hs,
                duree=time.monotonic() - debut)
        except (TimeoutError, socket.timeout) as exc:
            return Resultat(nom=nom, duree=time.monotonic() - debut,
                            bloque=True, erreur=f"{type(exc).__name__}: {exc}")
        except (OSError, http.client.HTTPException, ValueError) as exc:
            return Resultat(nom=nom, duree=time.monotonic() - debut,
                            erreur=f"{type(exc).__name__}: {exc}")
        finally:
            conn.close()

    # -- contrôles ---------------------------------------------------------
    def _verifier_sain(self, res: Resultat) -> None:
        ctx = res.contexte()
        self.assertFalse(res.bloque, f"{ctx} — blocage/timeout interdit")
        self.assertIsNone(res.erreur, f"{ctx} — erreur de transport inattendue")
        self.assertIsNotNone(res.statut, f"{ctx} — statut HTTP absent")
        self.assertNotEqual(res.statut, 500, f"{ctx} — HTTP 500 interdit")
        self.assertIn(res.statut, STATUTS_ATTENDUS,
                      f"{ctx} — statut hors {sorted(STATUTS_ATTENDUS)}")
        self.assertLess(res.duree, DELAI_MAX_REQUETE,
                        f"{ctx} — requête trop lente (limite {DELAI_MAX_REQUETE} s)")
        for interdit in REPONSES_INTERDITES:
            self.assertNotIn(interdit, res.texte,
                             f"{ctx} — trace interne interdite : {interdit!r}")

    def _verifier_refus(self, res: Resultat, statut_attendu: int,
                        code_attendu: str) -> None:
        ctx = res.contexte()
        self._verifier_sain(res)
        self.assertEqual(res.statut, statut_attendu,
                         f"{ctx} — attendu HTTP {statut_attendu}")
        try:
            obj = json.loads(res.texte)
        except json.JSONDecodeError as exc:
            self.fail(f"{ctx} — réponse JSON invalide ({exc})")
        refus = obj.get("refus") if isinstance(obj, dict) else None
        self.assertIsInstance(refus, dict,
                              f"{ctx} — refus nommé attendu, obtenu {obj!r}")
        self.assertEqual(refus.get("code"), code_attendu,
                         f"{ctx} — code de refus attendu {code_attendu!r}, "
                         f"obtenu {refus.get('code')!r}")

    def _sante_200(self, port: int, apres: str) -> None:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
        try:
            conn.request("GET", "/api/v1/sante",
                         headers={"Host": "127.0.0.1", "Connection": "close"})
            rep = conn.getresponse()
            brut = rep.read()
            statut = rep.status
        except Exception as exc:  # noqa: BLE001
            self.fail(f"GET /api/v1/sante {apres} : échec transport "
                      f"{type(exc).__name__}: {exc}")
        finally:
            conn.close()
        self.assertEqual(statut, 200,
                         f"GET /api/v1/sante {apres} : attendu 200, "
                         f"obtenu {statut} corps={brut[:300]!r}")
        try:
            obj = json.loads(brut.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            self.fail(f"GET /api/v1/sante {apres} : JSON invalide ({exc})")
        self.assertEqual(obj.get("statut"), "ok",
                         f"GET /api/v1/sante {apres} : statut='ok' attendu")

    # -- 1) Content-Length absent, zéro, corps vide ------------------------
    def test_01_content_length_absent_zero_et_corps_vide(self) -> None:
        cas = [
            ("cl_absent", {"Host": "127.0.0.1", "Connection": "close",
                           "Content-Type": "application/json"}, b""),
            ("cl_zero", {"Host": "127.0.0.1", "Connection": "close",
                         "Content-Type": "application/json",
                         "Content-Length": "0"}, b""),
        ]
        for nom, entetes, corps in cas:
            res = self._brut(nom, entetes, corps)
            self._verifier_refus(res, 400, "REQUETE_INVALIDE")
        # Via http.client : corps vide/None -> Content-Length: 0 automatique.
        for nom, corps in (("http_corps_none", None),
                           ("http_corps_vide", b"")):
            res = self._http(nom, corps)
            self._verifier_refus(res, 400, "REQUETE_INVALIDE")
        self._sante_200(self.port, "après CL absent/0/corps vide")

    # -- 2) JSON invalide et corps valide ----------------------------------
    def test_02_json_invalide_et_valide(self) -> None:
        for nom, corps in (
            ("json_invalide_accolade", b'{"commande":'),
            ("json_invalide_texte", b"pas du JSON"),
            ("json_liste", b"[]"),
        ):
            res = self._http(nom, corps)
            self._verifier_refus(res, 400, "REQUETE_INVALIDE")
        valide = json.dumps({"commande": "sante", "params": {}},
                            ensure_ascii=False).encode("utf-8")
        res = self._http("corps_valide_sante", valide)
        self._verifier_sain(res)
        self.assertEqual(res.statut, 200,
                         f"{res.contexte()} — sante valide attendue en 200")
        obj = json.loads(res.texte)
        self.assertEqual(obj.get("statut"), "ok",
                         f"{res.contexte()} — statut='ok' attendu")
        self._sante_200(self.port, "après JSON invalide/valide")

    # -- 3) corps déclarés au-delà de la limite, sans envoi complet --------
    def test_03_corps_superieurs_limite_sans_envoi_complet(self) -> None:
        tailles = [
            ("cl_limite_plus_1", S.MAX_CORPS + 1),
            ("cl_2_mio", 2 * 1024 * 1024),
            ("cl_10_mio", 10 * 1024 * 1024),
        ]
        for nom, taille in tailles:
            # On n'envoie que l'en-tête : le serveur doit refuser avant lecture.
            res = self._brut(nom, {
                "Host": "127.0.0.1", "Connection": "close",
                "Content-Type": "application/json",
                "Content-Length": str(taille),
            })
            self._verifier_refus(res, 413, "CORPS_TROP_GRAND")
        self._sante_200(self.port, "après corps > limite déclarés")

    # -- 4) Content-Length énorme sans corps puis fermeture -----------------
    def test_04_content_length_enorme_sans_corps_puis_fermeture(self) -> None:
        res = self._brut("cl_enorme_sans_corps", {
            "Host": "127.0.0.1", "Connection": "close",
            "Content-Type": "application/json",
            "Content-Length": "999999999999",
        })
        self._verifier_refus(res, 413, "CORPS_TROP_GRAND")
        self.assertLess(res.duree, DELAI_MAX_REQUETE,
                        f"{res.contexte()} — fermeture/lenteur inattendue")
        self._sante_200(self.port, "après CL énorme sans corps")

    # -- 5) contrôles négatifs : Content-Length négatif/non numérique ------
    def test_05_content_length_negatif_et_non_numerique(self) -> None:
        cas = [
            ("cl_negatif", "-1"),
            ("cl_non_numerique", "abc"),
            ("cl_decimal", "12.5"),
        ]
        for nom, valeur in cas:
            res = self._brut(nom, {
                "Host": "127.0.0.1", "Connection": "close",
                "Content-Type": "application/json",
                "Content-Length": valeur,
            })
            self._verifier_refus(res, 400, "REQUETE_INVALIDE")
        self._sante_200(self.port, "après CL négatif/non numérique")

    # -- 6) serveur sain et arrêt propre < 2 s -----------------------------
    def test_06_serveur_sain_et_arret_propre(self) -> None:
        self._sante_200(self.port, "avant arrêt propre")
        avant = set(threading.enumerate())
        srv = S.creer_serveur("127.0.0.1", 0, socle_path=str(self.socle),
                              sessions_path=str(self.sessions))
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True,
                               name="serveur-a252-arret")
        fil.start()
        time.sleep(0.05)
        try:
            res = self._brut("arret_cl_trop_grand", {
                "Host": "127.0.0.1", "Connection": "close",
                "Content-Type": "application/json",
                "Content-Length": str(10 * 1024 * 1024),
            }, port=port)
            self._verifier_refus(res, 413, "CORPS_TROP_GRAND")
            self._sante_200(port, "avant arrêt propre du serveur secondaire")
        finally:
            debut = time.monotonic()
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=2)
            duree = time.monotonic() - debut
        self.assertFalse(fil.is_alive(),
                         f"thread serveur encore actif après arrêt ({duree:.3f} s)")
        self.assertLess(duree, 2.0,
                        f"arrêt trop long : {duree:.3f} s (limite 2 s)")
        restants = set(threading.enumerate()) - avant
        self.assertFalse(restants,
                         f"threads encore actifs après arrêt : "
                         f"{sorted(t.name for t in restants)}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
