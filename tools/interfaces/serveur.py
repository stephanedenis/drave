#!/usr/bin/env python3
"""serveur.py — I10 : l'API HTTP JSON et l'UI locale (bibliothèque standard).

Le serveur expose `GET /` (UI), `GET /app.js`, `GET /style.css`, `GET /api/v1/{sante,version,
capacites}` et `POST /api/v1/commande`. Il appelle le **même routeur** que la console
(`commandes.executer`) et applique les garde-fous : écoute sur `127.0.0.1` par défaut, `Host` et
`Origin` en allowlist, corps borné (1 Mio), `Cache-Control: no-store`, `nosniff`, CSP sans CDN.
Aucune clé ni logique métier dans l'UI.
Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).

Usage :
  python3 -m tools.interfaces.serveur --port 8765
  curl -s http://127.0.0.1:8765/api/v1/sante
  curl -s -X POST http://127.0.0.1:8765/api/v1/commande \
       -H 'Content-Type: application/json' \
       -d '{"commande":"sante","params":{}}'
"""
from __future__ import annotations

import argparse
import json
import pathlib
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from tools.interfaces import commandes as C

HOSTS_AUTORISES = frozenset({"127.0.0.1", "localhost", "::1", "[::1]"})
MAX_CORPS = 1_048_576
VUES = pathlib.Path(__file__).resolve().parent / "vues"
TYPES_STATIQUES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "application/javascript; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
}


def _nom_hote(valeur: str) -> str:
    v = (valeur or "").strip().lower()
    if not v:
        return ""
    if v.startswith("["):
        return v.split("]", 1)[0] + "]"
    return v.rsplit(":", 1)[0] if ":" in v else v


def _refus_json(code: str, message: str) -> dict:
    return {"schema": C.SCHEMA_REPONSE, "version": 1, "commande": "",
            "statut": "refus", "resultat": None, "rsn": None,
            "refus": {"code": code, "message": message}, "trace": [], "cout": {}}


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
        return _nom_hote(hote) in HOSTS_AUTORISES

    def _origine_ok(self) -> bool:
        origine = self.headers.get("Origin")
        if not origine:
            return True
        try:
            u = urllib.parse.urlparse(origine)
        except ValueError:
            return False
        return u.scheme == "http" and (u.hostname or "").lower() in HOSTS_AUTORISES

    # -- envoi -------------------------------------------------------------
    def _send(self, code: int, corps: Any, ctype: str = "application/json; charset=utf-8") -> None:
        if isinstance(corps, (dict, list)):
            data = json.dumps(corps, ensure_ascii=False).encode("utf-8")
        elif isinstance(corps, str):
            data = corps.encode("utf-8")
        else:
            data = bytes(corps)
        if code >= 400:
            self.close_connection = True
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; script-src 'self'; style-src 'self'; "
                         "img-src 'self'; connect-src 'self'")
        if code >= 400:
            self.send_header("Connection", "close")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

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
        routes = {
            "/api/v1/sante": "sante",
            "/api/v1/version": "version",
            "/api/v1/capacites": "capacites",
        }
        if chemin in routes:
            rep = C.executer({"schema": C.SCHEMA_REQUETE, "version": 1,
                              "commande": routes[chemin], "params": {}})
            self._send(C.code_http(rep), rep)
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
        chemin = urllib.parse.urlsplit(self.path).path
        if chemin != "/api/v1/commande":
            self._send(404, _refus_json("CHEMIN_INCONNU", f"chemin inconnu : {chemin}"))
            return
        try:
            longueur = int(self.headers.get("Content-Length") or "0")
        except ValueError:
            longueur = -1
        if longueur < 0:
            self._send(400, _refus_json("REQUETE_INVALIDE", "Content-Length invalide"))
            return
        if longueur > MAX_CORPS:
            self._send(413, _refus_json("CORPS_TROP_GRAND",
                                        f"corps > {MAX_CORPS} octets"))
            return
        if longueur == 0:
            self._send(400, _refus_json("REQUETE_INVALIDE", "corps vide"))
            return
        try:
            brut = self.rfile.read(longueur).decode("utf-8")
            payload = json.loads(brut)
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            self._send(400, _refus_json("REQUETE_INVALIDE", f"JSON illisible : {exc}"))
            return
        if not isinstance(payload, dict):
            self._send(400, _refus_json("REQUETE_INVALIDE", "objet JSON attendu"))
            return
        rep = C.executer(payload)
        self._send(C.code_http(rep), rep)


def creer_serveur(hote: str = "127.0.0.1", port: int = 0) -> ThreadingHTTPServer:
    """Crée un serveur (port 0 = port éphémère) ; l'appelant le démarre et l'arrête."""
    return ThreadingHTTPServer((hote, port), Handler)


def servir(hote: str = "127.0.0.1", port: int = 8765) -> None:
    s = creer_serveur(hote, port)
    print(f"drave-interfaces sur http://{hote}:{s.server_address[1]} · API /api/v1 · UI /",
          flush=True)
    try:
        s.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        s.server_close()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--hote", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8765)
    a = ap.parse_args(argv)
    servir(a.hote, a.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
