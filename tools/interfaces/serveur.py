#!/usr/bin/env python3
"""serveur.py — I10/I12 : API HTTP JSON, UI locale, jeton, quota, sessions, persistance.

Le serveur expose `GET /` (UI), `GET /app.js`, `GET /style.css`, les routes API
`/api/v1/{sante,version,capacites,commande,sessions…}`. Il appelle le **même routeur** que la
console (`commandes.executer`) et applique les garde-fous : écoute `127.0.0.1` par défaut,
`Host`/`Origin` en allowlist, corps borné (1 Mio), `Cache-Control: no-store`, `nosniff`, CSP
sans CDN, jeton **optionnel** `DRAVE_API_TOKEN` (401 manquant / 403 faux), quota de débit
optionnel (429 + `Retry-After`). Les sessions et le socle persisté (`--socle JSONL`) sont
multi-utilisateur et isolés. Aucune clé ni logique métier dans l'UI.
Guide : [`docs/produit/interactions.md`](../../docs/produit/interactions.md) ; fiche
[`I12-adaptateurs-lourds.md`](../../docs/pilotage/backlog/I12-adaptateurs-lourds.md).

Usage :
  python3 -m tools.interfaces.serveur --port 8765
  python3 -m tools.interfaces.serveur --port 8765 --jeton secret --limite-requetes 120
  python3 -m tools.interfaces.serveur --port 8765 --socle work/socle.jsonl
"""
from __future__ import annotations

import argparse
import hmac
import json
import sys
import os
import pathlib
import re
import ssl
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from tools.interfaces import commandes as C
from tools.interfaces import comptes as CPT
from tools.interfaces import tls_extra as TLSX
from tools.interactions import diagnostic as DIAG

HOSTS_AUTORISES = frozenset({"127.0.0.1", "localhost", "::1", "[::1]"})
MAX_CORPS = 1_048_576
VUES = pathlib.Path(__file__).resolve().parent / "vues"
TYPES_STATIQUES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "application/javascript; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
}
RE_SESSION = re.compile(r"^/api/v1/sessions/([^/]+)(?:/(evenement|executer|annuler|audit))?$")
RE_COMPTE = re.compile(
    r"^/api/v1/comptes(?:/([^/]+)(?:/(jeton|reactiver|permissions))?)?$")


def _nom_hote(valeur: str) -> str:
    v = (valeur or "").strip().lower()
    if not v:
        return ""
    if v.startswith("["):
        return v.split("]", 1)[0] + "]"
    return v.rsplit(":", 1)[0] if ":" in v else v


def _hote_supplementaire(valeur: Any) -> str:
    """Valide et normalise un hôte supplémentaire (nom, IP ou `[::1]`, `:port` retiré)."""
    if not isinstance(valeur, str):
        raise ValueError(f"hôte supplémentaire invalide : chaîne attendue, reçu {valeur!r}")
    if not valeur or any(c.isspace() for c in valeur):
        raise ValueError(f"hôte supplémentaire invalide : {valeur!r}")
    v = valeur.strip().lower()
    if not v:
        raise ValueError("hôte supplémentaire vide")
    if "://" in v or "/" in v:
        raise ValueError(f"hôte supplémentaire invalide : {valeur!r}")
    if v.startswith("["):
        if "]" not in v:
            raise ValueError(f"hôte supplémentaire invalide : {valeur!r}")
        apres = v.split("]", 1)[1]
        if apres and not (apres.startswith(":") and apres[1:].isdigit()):
            raise ValueError(f"hôte supplémentaire invalide : {valeur!r}")
        nom = _nom_hote(v)
    elif v.count(":") > 1:
        # IPv6 nu (sans crochets) : pas de port à retirer.
        nom = v
    else:
        if ":" in v:
            _, _, port = v.partition(":")
            if not port.isdigit():
                raise ValueError(f"port invalide dans l'hôte supplémentaire : {valeur!r}")
        nom = _nom_hote(v)
    if not nom or nom == ":":
        raise ValueError(f"hôte supplémentaire invalide : {valeur!r}")
    return nom


def _normaliser_hotes_supplementaires(
        hotes: list[str] | None) -> frozenset[str]:
    if hotes is None:
        return HOSTS_AUTORISES
    if isinstance(hotes, str) or not isinstance(hotes, (list, tuple, set, frozenset)):
        raise ValueError("hotes_supplementaires doit être une liste de chaînes")
    normalises = {_hote_supplementaire(h) for h in hotes}
    return frozenset(HOSTS_AUTORISES | normalises)


def _decouper_hotes(valeur: str | None) -> list[str] | None:
    """Découpe une liste d'hôtes séparée par des virgules (entrées vides ignorées)."""
    if valeur is None:
        return None
    return [h.strip() for h in valeur.split(",") if h.strip()]


def _refus_json(code: str, message: str, commande: str = "") -> dict:
    return {"schema": C.SCHEMA_REPONSE, "version": 1, "commande": commande,
            "statut": "refus", "resultat": None, "rsn": None,
            "refus": {"code": code, "message": message}, "trace": [], "cout": {}}


def _ok_json(commande: str, resultat: Any) -> dict:
    return {"schema": C.SCHEMA_REPONSE, "version": 1, "commande": commande,
            "statut": "ok", "resultat": resultat, "rsn": None,
            "refus": None, "trace": [], "cout": {}}


class ServeurDrave(ThreadingHTTPServer):
    def handle_error(self, request, client_address) -> None:  # noqa: ANN001
        exc = sys.exc_info()[1]
        if isinstance(exc, (BrokenPipeError, ConnectionResetError, ConnectionAbortedError)):
            return
        super().handle_error(request, client_address)

    """Serveur HTTP/1.1 multi-thread avec file d'écoute large (A110).

    `request_queue_size=5` par défaut (socketserver) provoquait un pic ~1 s sous
    rafale concurrente (A29) ; 128 absorbe les rafales locales. `daemon_threads`
    évite qu'un thread de requête bloque l'arrêt.
    """

    daemon_threads = True
    request_queue_size = 128


class Handler(BaseHTTPRequestHandler):
    server_version = "drave-interfaces/" + C.VERSION
    protocol_version = "HTTP/1.1"

    def log_message(self, *args: Any) -> None:
        pass

    # -- garde-fous --------------------------------------------------------
    def _hote_ok(self) -> bool:
        hote = self.headers.get("Host")
        if not hote:
            return False
        autorises = getattr(self.server, "hotes_autorises", HOSTS_AUTORISES)
        return _nom_hote(hote) in autorises

    def _origine_ok(self) -> bool:
        origine = self.headers.get("Origin")
        if not origine:
            return True
        try:
            u = urllib.parse.urlparse(origine)
        except ValueError:
            return False
        autorises = getattr(self.server, "hotes_autorises", HOSTS_AUTORISES)
        # A110 : un hôte autorisé est accepté en http comme en https, que le
        # serveur soit TLS ou non (UI locale servie en HTTP ou derrière TLS).
        # La frontière de sécurité reste l'allowlist d'hôtes : https://evil.example
        # est refusé comme http://evil.example.
        return u.scheme in ("http", "https") and (u.hostname or "").lower() in autorises

    def _jeton_verifie(self) -> tuple[bool, tuple[int, str, str] | None]:
        store = getattr(self.server, "comptes_store", None)
        if store is not None:
            entete = self.headers.get("Authorization")
            if not entete or not entete.startswith("Bearer "):
                return False, (401, "JETON_MANQUANT",
                               "en-tête Authorization Bearer requis")
            fourni = entete[len("Bearer "):].strip()
            if not fourni:
                return False, (401, "JETON_MANQUANT",
                               "en-tête Authorization Bearer requis")
            try:
                ident = store.authentifier(fourni)
            except CPT.Refus as exc:
                if exc.code == "COMPTES_ILLISIBLES":
                    return False, (422, "COMPTES_ILLISIBLES",
                                   "fichier de comptes illisible")
                return False, (403, "JETON_REFUSE", "jeton refusé")
            except Exception:  # noqa: BLE001 — jamais de détail secret
                return False, (422, "COMPTES_ILLISIBLES",
                               "fichier de comptes illisible")
            self._identite = ident
            return True, None
        identites = getattr(self.server, "identites", None)
        if not identites:
            self._identite = {"nom": "anonyme", "permissions": None}
            return True, None
        entete = self.headers.get("Authorization")
        if not entete or not entete.startswith("Bearer "):
            return False, (401, "JETON_MANQUANT", "en-tête Authorization Bearer requis")
        fourni = entete[len("Bearer "):].strip()
        trouve = None
        for jeton, ident in identites.items():
            if hmac.compare_digest(fourni, str(jeton)):
                trouve = ident
                break
        if trouve is None:
            return False, (403, "JETON_REFUSE", "jeton refusé")
        self._identite = trouve
        return True, None

    def _quota_verifie(self) -> tuple[bool, tuple[int, str, str, dict] | None]:
        limite = int(getattr(self.server, "limite_requetes", 0) or 0)
        if limite <= 0:
            return True, None
        fenetre = float(getattr(self.server, "fenetre_s", 60.0) or 60.0)
        ident = getattr(self, "_identite", None) or {}
        cle = ((self.client_address[0] if self.client_address else "?")
               + ":" + str(ident.get("nom") or "anonyme"))
        maintenant = float(self.server.horloge())
        verrou = self.server.verrou_comptes
        with verrou:
            debut, compte = self.server.comptes.get(cle, (maintenant, 0))
            if maintenant - debut >= fenetre:
                debut, compte = maintenant, 0
            if compte >= limite:
                retry = max(1, int(fenetre - (maintenant - debut)))
                return False, (429, "QUOTA_DEPASSE",
                               f"quota de {limite} requêtes/{int(fenetre)} s atteint",
                               {"Retry-After": str(retry)})
            self.server.comptes[cle] = (debut, compte + 1)
        return True, None

    # -- administration des comptes ----------------------------------------
    def _comptes_admin(self) -> tuple[bool, tuple[int, str, str] | None]:
        store = getattr(self.server, "comptes_store", None)
        if store is None:
            return False, (403, "PERMISSION_REFUSEE",
                           "administration des comptes indisponible")
        ident = getattr(self, "_identite", None) or {}
        if not CPT.est_admin(ident):
            return False, (403, "PERMISSION_REFUSEE",
                           "permission administrateur requise")
        return True, None

    @staticmethod
    def _statut_refus_admin(code: str) -> int:
        return {"COMPTE_INCONNU": 404, "PERMISSION_REFUSEE": 403,
                "JETON_INVALIDE": 403}.get(code, 422)

    def _refus_admin(self, commande: str, exc: CPT.Refus) -> None:
        self._send(self._statut_refus_admin(exc.code),
                   _refus_json(exc.code, exc.message, commande))

    def _pipeline_api(self) -> bool:
        ok, err = self._jeton_verifie()
        if not ok:
            code, refus_code, message = err
            self._send(code, _refus_json(refus_code, message))
            return False
        ok, err2 = self._quota_verifie()
        if not ok:
            code, refus_code, message, extra = err2
            self._send(code, _refus_json(refus_code, message), extra=extra)
            return False
        return True

    # -- envoi -------------------------------------------------------------
    def _send(self, code: int, corps: Any, ctype: str = "application/json; charset=utf-8",
              extra: dict | None = None) -> None:
        if isinstance(corps, (dict, list)):
            data = json.dumps(corps, ensure_ascii=False).encode("utf-8")
        elif isinstance(corps, str):
            data = corps.encode("utf-8")
        else:
            data = bytes(corps)
        if code >= 400:
            self.close_connection = True
        try:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy",
                             "default-src 'self'; script-src 'self'; style-src 'self'; "
                             "img-src 'self'; connect-src 'self'")
            if extra:
                for k, v in extra.items():
                    self.send_header(str(k), str(v))
            if code >= 400:
                self.send_header("Connection", "close")
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
            self.close_connection = True

    def _lire_json(self) -> tuple[dict | None, tuple[int, dict] | None]:
        try:
            longueur = int(self.headers.get("Content-Length") or "0")
        except ValueError:
            longueur = -1
        if longueur < 0:
            return None, (400, _refus_json("REQUETE_INVALIDE", "Content-Length invalide"))
        if longueur > MAX_CORPS:
            return None, (413, _refus_json("CORPS_TROP_GRAND", f"corps > {MAX_CORPS} octets"))
        if longueur == 0:
            return None, (400, _refus_json("REQUETE_INVALIDE", "corps vide"))
        try:
            brut = self.rfile.read(longueur).decode("utf-8")
            payload = json.loads(brut)
        except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
            return None, (400, _refus_json("REQUETE_INVALIDE", f"JSON illisible : {exc}"))
        if not isinstance(payload, dict):
            return None, (400, _refus_json("REQUETE_INVALIDE", "objet JSON attendu"))
        return payload, None

    def _commander(self, commande: str, params: dict) -> None:
        rep = C.executer({"schema": C.SCHEMA_REQUETE, "version": 1,
                          "commande": commande, "params": params})
        self._send(C.code_http(rep), rep)

    # -- GET ---------------------------------------------------------------
    def do_GET(self) -> None:  # noqa: N802
        if not self._hote_ok():
            self._send(403, _refus_json("HOTE_REFUSE", "en-tête Host non autorisé"))
            return
        chemin = urllib.parse.urlsplit(self.path).path
        if chemin in TYPES_STATIQUES:
            nom, ctype = TYPES_STATIQUES[chemin]
            try:
                texte = (VUES / nom).read_text(encoding="utf-8")
            except OSError:
                self._send(404, _refus_json("RESSOURCE_ABSENTE", f"fichier absent : {nom}"))
                return
            self._send(200, texte, ctype)
            return
        if not self._pipeline_api():
            return
        if chemin == "/api/v1/diagnostic":
            d = DIAG.diagnostic()
            rep = {"schema": C.SCHEMA_REPONSE, "version": 1, "commande": "diagnostic",
                   "statut": "ok" if d["ok"] else "erreur", "resultat": d,
                   "rsn": None, "refus": None, "trace": [], "cout": {}}
            self._send(200 if d["ok"] else 500, rep)
            return
        if chemin == "/api/v1/comptes":
            ok, err = self._comptes_admin()
            if not ok:
                code, refus_code, message = err
                self._send(code, _refus_json(refus_code, message,
                                             "comptes.lister"))
                return
            try:
                res = CPT.resultat_operation(
                    "lister", comptes=self.server.comptes_store.lister())
            except CPT.Refus as exc:
                self._refus_admin("comptes.lister", exc)
                return
            self._send(200, _ok_json("comptes.lister", res))
            return
        routes = {
            "/api/v1/sante": ("sante", {}),
            "/api/v1/version": ("version", {}),
            "/api/v1/capacites": ("capacites", {}),
            "/api/v1/sessions": ("session.lister", {}),
        }
        if chemin in routes:
            commande, params = routes[chemin]
            self._commander(commande, params)
            return
        m = RE_SESSION.match(chemin)
        if m and m.group(2) == "audit":
            sid = urllib.parse.unquote(m.group(1))
            self._commander("session.audit", {"session_id": sid})
            return
        self._send(404, _refus_json("CHEMIN_INCONNU", f"chemin inconnu : {chemin}"))

    # -- POST --------------------------------------------------------------
    def do_POST(self) -> None:  # noqa: N802
        if not self._hote_ok():
            self._send(403, _refus_json("HOTE_REFUSE", "en-tête Host non autorisé"))
            return
        if not self._origine_ok():
            self._send(403, _refus_json("ORIGINE_REFUSEE", "en-tête Origin non autorisé"))
            return
        if not self._pipeline_api():
            return
        chemin = urllib.parse.urlsplit(self.path).path
        m_compte = RE_COMPTE.match(chemin)
        if chemin == "/api/v1/comptes" or m_compte:
            longueur = (self.headers.get("Content-Length") or "0").strip()
            if longueur == "0":
                payload, err = {}, None
            else:
                payload, err = self._lire_json()
            if err is not None:
                self._send(err[0], err[1])
                return
            if chemin == "/api/v1/comptes":
                ok, err_adm = self._comptes_admin()
                if not ok:
                    code, refus_code, message = err_adm
                    self._send(code, _refus_json(refus_code, message,
                                                 "comptes.creer"))
                    return
                try:
                    res = self.server.comptes_store.creer(
                        payload.get("nom"), role=payload.get("role", "operateur"),
                        permissions=payload.get("permissions"),
                        actif=payload.get("actif", True),
                        jeton=payload.get("jeton"))
                except CPT.Refus as exc:
                    self._refus_admin("comptes.creer", exc)
                    return
                self._send(200, _ok_json(
                    "comptes.creer",
                    CPT.resultat_operation("creer", res)))
                return
            if m_compte.group(1) and m_compte.group(2):
                nom = urllib.parse.unquote(m_compte.group(1))
                action = m_compte.group(2)
                commandes_admin = {
                    "jeton": ("comptes.rotation", "rotation"),
                    "reactiver": ("comptes.reactiver", "reactiver"),
                    "permissions": ("comptes.permissions", "permissions"),
                }
                commande, operation = commandes_admin[action]
                ok, err_adm = self._comptes_admin()
                if not ok:
                    code, refus_code, message = err_adm
                    self._send(code, _refus_json(refus_code, message,
                                                 commande))
                    return
                try:
                    store = self.server.comptes_store
                    if action == "jeton":
                        res = store.rotation(nom)
                    elif action == "reactiver":
                        res = store.reactiver(nom)
                    else:
                        if ("permissions" not in payload
                                and "role" not in payload):
                            raise CPT.Refus(
                                "PARAMS_INVALIDE",
                                "permissions ou rôle requis")
                        res = store.permissions(
                            nom, permissions=payload.get("permissions"),
                            role=payload.get("role"))
                except CPT.Refus as exc:
                    self._refus_admin(commande, exc)
                    return
                self._send(200, _ok_json(
                    commande, CPT.resultat_operation(operation, res)))
                return
            self._send(404, _refus_json("CHEMIN_INCONNU",
                                        f"chemin inconnu : {chemin}"))
            return
        payload, err = self._lire_json()
        if err is not None:
            self._send(err[0], err[1])
            return
        if chemin == "/api/v1/commande":
            rep = C.executer(payload)
            self._send(C.code_http(rep), rep)
            return
        if chemin == "/api/v1/sessions":
            ident = getattr(self, "_identite", None) or {}
            role_perms = ident.get("permissions")
            if role_perms is not None:
                payload = dict(payload)
                demande = payload.get("permissions", list(role_perms))
                if not isinstance(demande, list) or any(not isinstance(x, str) for x in demande):
                    self._send(400, _refus_json("PARAMS_INVALIDE",
                                                "permissions : liste de chaînes attendue"))
                    return
                if not set(demande) <= set(role_perms):
                    self._send(403, _refus_json("PERMISSION_REFUSEE",
                                                "permissions demandées hors du rôle"))
                    return
                payload["permissions"] = demande
            self._commander("session.creer", payload)
            return
        m = RE_SESSION.match(chemin)
        if m and m.group(2) in ("evenement", "executer", "annuler"):
            sid = urllib.parse.unquote(m.group(1))
            action = m.group(2)
            if action == "evenement":
                evt = payload.get("evenement", payload)
                self._commander("session.evenement", {"session_id": sid, "evenement": evt})
                return
            if action == "executer":
                params = {"session_id": sid, "action": payload.get("action")}
                if "contexte" in payload:
                    params["contexte"] = payload["contexte"]
                self._commander("session.executer", params)
                return
            if action == "annuler":
                self._commander("session.annuler",
                                {"session_id": sid,
                                 "execution_id": payload.get("execution_id")})
                return
        self._send(404, _refus_json("CHEMIN_INCONNU", f"chemin inconnu : {chemin}"))

    # -- DELETE ------------------------------------------------------------
    def do_DELETE(self) -> None:  # noqa: N802
        if not self._hote_ok():
            self._send(403, _refus_json("HOTE_REFUSE", "en-tête Host non autorisé"))
            return
        if not self._origine_ok():
            self._send(403, _refus_json("ORIGINE_REFUSEE", "en-tête Origin non autorisé"))
            return
        if not self._pipeline_api():
            return
        chemin = urllib.parse.urlsplit(self.path).path
        m_compte = RE_COMPTE.match(chemin)
        if m_compte and m_compte.group(1) and m_compte.group(2) is None:
            ok, err = self._comptes_admin()
            if not ok:
                code, refus_code, message = err
                self._send(code, _refus_json(refus_code, message,
                                             "comptes.revoquer"))
                return
            nom = urllib.parse.unquote(m_compte.group(1))
            try:
                res = self.server.comptes_store.revoquer(nom)
            except CPT.Refus as exc:
                self._refus_admin("comptes.revoquer", exc)
                return
            self._send(200, _ok_json(
                "comptes.revoquer",
                CPT.resultat_operation("revoquer", res)))
            return
        m = RE_SESSION.match(chemin)
        if m and m.group(2) is None:
            sid = urllib.parse.unquote(m.group(1))
            self._commander("session.fermer", {"session_id": sid})
            return
        self._send(404, _refus_json("CHEMIN_INCONNU", f"chemin inconnu : {chemin}"))


def creer_serveur(hote: str = "127.0.0.1", port: int = 0, jeton: str | None = None,
                  limite_requetes: int = 0, fenetre_s: float = 60.0,
                  socle_path: str | None = None, sessions_path: str | None = None,
                  jetons: dict | None = None, cert: str | None = None,
                  cle: str | None = None,
                  horloge: Any = None,
                  hotes_supplementaires: list[str] | None = None,
                  comptes_fichier: str | pathlib.Path | None = None,
                  comptes: Any = None,
                  ca_clients: str | pathlib.Path | None = None,
                  crl: str | pathlib.Path | None = None) -> ServeurDrave:
    """Crée un serveur (port 0 = éphémère) avec jeton/quota/socle/sessions/TLS optionnels.

    `hotes_supplementaires` enrichit l'allowlist `Host`/`Origin` (noms, IP ou `[::1]`) ;
    `None` laisse exactement `HOSTS_AUTORISES`. `comptes_fichier` (ou un `ComptesStore`
    via `comptes`) active l'authentification Bearer par comptes persistants ; il est
    exclusif avec `jeton`/`jetons`.
    """
    if (cert is None) != (cle is None):
        raise ValueError("cert et cle doivent être fournis ensemble")
    if (ca_clients is not None or crl is not None) and (cert is None or cle is None):
        raise ValueError("ca_clients/crl exigent cert et cle")
    if comptes_fichier is not None and comptes is not None:
        raise ValueError("comptes_fichier et comptes sont exclusifs")
    if (comptes_fichier is not None or comptes is not None) and (
            jeton is not None or jetons is not None):
        raise ValueError(
            "comptes_fichier est exclusif avec jeton et jetons")
    comptes_store = None
    if comptes_fichier is not None:
        comptes_store = CPT.ComptesStore(chemin=comptes_fichier)
    elif comptes is not None:
        if isinstance(comptes, CPT.ComptesStore):
            comptes_store = comptes
        elif isinstance(comptes, (str, pathlib.Path)):
            comptes_store = CPT.ComptesStore(chemin=comptes)
        else:
            raise ValueError("comptes doit être un ComptesStore ou un chemin")
    hotes_autorises = _normaliser_hotes_supplementaires(hotes_supplementaires)
    if socle_path is not None:
        C.configurer(socle_path=socle_path)
    if sessions_path is not None:
        C.configurer(sessions_path=sessions_path)
    srv = ServeurDrave((hote, port), Handler)
    srv.hotes_autorises = hotes_autorises
    srv.tls = False
    srv.mtls = False
    srv.crl = False
    if cert is not None and cle is not None:
        ctx = TLSX.creer_contexte_tls(cert, cle, ca_clients=ca_clients, crl=crl)
        srv.socket = ctx.wrap_socket(srv.socket, server_side=True)
        srv.tls = True
        srv.mtls = ca_clients is not None
        srv.crl = crl is not None
    identites = None
    if comptes_store is not None:
        identites = None
    elif jetons is not None:
        if not isinstance(jetons, dict):
            raise ValueError("jetons doit être un objet {jeton: {nom, permissions}}")
        identites = {}
        for j, ident in jetons.items():
            if not isinstance(j, str) or not j or not isinstance(ident, dict):
                raise ValueError("entrée de jeton invalide")
            perms = ident.get("permissions")
            if perms is not None:
                if not isinstance(perms, list) or any(not isinstance(p, str) for p in perms):
                    raise ValueError("permissions de rôle : liste de chaînes attendue")
                perms = sorted(set(perms))
            identites[j] = {"nom": str(ident.get("nom") or "utilisateur"),
                            "permissions": perms}
    elif jeton:
        identites = {str(jeton): {"nom": "operateur", "permissions": None}}
    srv.identites = identites
    srv.comptes_store = comptes_store
    srv.jeton = jeton or None
    srv.limite_requetes = int(limite_requetes or 0)
    srv.fenetre_s = float(fenetre_s or 60.0)
    srv.comptes = {}
    srv.verrou_comptes = threading.Lock()
    srv.horloge = horloge or time.time
    srv.daemon_threads = True
    return srv


def servir(hote: str = "127.0.0.1", port: int = 8765, jeton: str | None = None,
           limite_requetes: int = 0, fenetre_s: float = 60.0,
           socle_path: str | None = None, sessions_path: str | None = None,
           jetons_fichier: str | None = None, cert: str | None = None,
           cle: str | None = None,
           hotes_supplementaires: list[str] | None = None,
           comptes_fichier: str | None = None,
           ca_clients: str | None = None, crl: str | None = None) -> None:
    if jeton is None:
        jeton = os.environ.get("DRAVE_API_TOKEN") or None
    if socle_path is None:
        socle_path = os.environ.get("DRAVE_SOCLE") or None
    if sessions_path is None:
        sessions_path = os.environ.get("DRAVE_SESSIONS") or None
    if jetons_fichier is None:
        jetons_fichier = os.environ.get("DRAVE_JETONS_FICHIER") or None
    if comptes_fichier is None:
        comptes_fichier = os.environ.get("DRAVE_COMPTES") or None
    if hotes_supplementaires is None:
        hotes_supplementaires = _decouper_hotes(os.environ.get("DRAVE_HOTES"))
    if comptes_fichier and (jeton is not None or jetons_fichier):
        raise ValueError(
            "--comptes-fichier est exclusif avec --jeton et --jetons-fichier")
    jetons = None
    if jetons_fichier:
        if jeton is not None:
            raise ValueError("--jeton et --jetons-fichier sont exclusifs")
        try:
            jetons = json.loads(pathlib.Path(jetons_fichier).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            raise ValueError(f"fichier de jetons illisible : {exc}") from exc
    if cert is None:
        cert = os.environ.get("DRAVE_TLS_CERT") or None
    if cle is None:
        cle = os.environ.get("DRAVE_TLS_KEY") or None
    if ca_clients is None:
        ca_clients = os.environ.get("DRAVE_CA_CLIENTS") or None
    if crl is None:
        crl = os.environ.get("DRAVE_CRL") or None
    s = creer_serveur(hote, port, jeton=jeton, limite_requetes=limite_requetes,
                      fenetre_s=fenetre_s, socle_path=socle_path,
                      sessions_path=sessions_path, jetons=jetons, cert=cert, cle=cle,
                      hotes_supplementaires=hotes_supplementaires,
                      comptes_fichier=comptes_fichier or None,
                      ca_clients=ca_clients or None, crl=crl or None)
    schema = "https" if s.tls else "http"
    hotes_actifs = getattr(s, "hotes_autorises", HOSTS_AUTORISES)
    print(f"drave-interfaces sur {schema}://{hote}:{s.server_address[1]} · API /api/v1 · UI /"
          + (" · jeton requis" if (jeton or jetons or comptes_fichier) else "")
          + (" · comptes" if comptes_fichier else "")
          + (" · TLS" if s.tls else "")
          + (" · mTLS" if getattr(s, "mtls", False) else "")
          + (" · CRL" if getattr(s, "crl", False) else "")
          + (" · hôtes+" + ",".join(sorted(hotes_actifs - HOSTS_AUTORISES))
             if hotes_actifs - HOSTS_AUTORISES else ""), flush=True)
    try:
        s.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        s.server_close()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--hote", default="127.0.0.1",
                    help="adresse d'écoute (défaut 127.0.0.1)")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--hotes", default=None,
                    help="hôtes supplémentaires acceptés dans Host/Origin, séparés par des "
                         "virgules (ex. « a.local,b.local ») ; ou DRAVE_HOTES")
    ap.add_argument("--jeton", default=None, help="jeton Bearer (ou DRAVE_API_TOKEN)")
    ap.add_argument("--limite-requetes", type=int, default=0,
                    help="quota par fenêtre et par client (0 = illimité)")
    ap.add_argument("--fenetre", type=float, default=60.0, help="fenêtre du quota en secondes")
    ap.add_argument("--socle", default=None, help="fichier JSONL du socle (ou DRAVE_SOCLE)")
    ap.add_argument("--sessions", default=None,
                    help="fichier JSON des sessions persistées (ou DRAVE_SESSIONS)")
    ap.add_argument("--jetons-fichier", default=None,
                    help="JSON {jeton: {nom, permissions}} (ou DRAVE_JETONS_FICHIER)")
    ap.add_argument("--comptes-fichier", default=None,
                    help="JSON des comptes persistants (ou DRAVE_COMPTES), exclusif "
                         "avec --jeton/--jetons-fichier")
    ap.add_argument("--cert", default=None, help="certificat TLS PEM (ou DRAVE_TLS_CERT)")
    ap.add_argument("--cle", default=None, help="clé TLS PEM (ou DRAVE_TLS_KEY)")
    ap.add_argument("--ca-clients", default=None,
                    help="CA clients PEM pour mTLS (ou DRAVE_CA_CLIENTS)")
    ap.add_argument("--crl", default=None,
                    help="CRL PEM de révocation, exige --ca-clients (ou DRAVE_CRL)")
    a = ap.parse_args(argv)
    hotes = _decouper_hotes(a.hotes)
    servir(a.hote, a.port, jeton=a.jeton, limite_requetes=a.limite_requetes,
           fenetre_s=a.fenetre, socle_path=a.socle, sessions_path=a.sessions,
           jetons_fichier=a.jetons_fichier, cert=a.cert, cle=a.cle,
           hotes_supplementaires=hotes, comptes_fichier=a.comptes_fichier,
           ca_clients=a.ca_clients, crl=a.crl)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
