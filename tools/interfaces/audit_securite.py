#!/usr/bin/env python3
"""audit_securite.py — A39 : audit statique + HTTP réel des garde-fous I10/I12.

Vérifie par contrôles booléens nommés : absence de motifs d'exécution dynamique et
présence des garde-fous dans `serveur.py` et les vues, permissions `0600` des sessions
et du socle, en-têtes/refus/jeton/quota/corps/route sur un serveur éphémère
`127.0.0.1:0`, et non-divulgation du jeton dans les réponses et les fichiers persistés.

Usage :
  python3 -m tools.interfaces.audit_securite --porte
  python3 -m tools.interfaces.audit_securite --mesure reports/i10e-securite.json
"""
from __future__ import annotations

import argparse
import http.client
import json
import pathlib
import socket
import stat
import sys
import tempfile
import threading
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

SERVEUR_PY = RACINE / "tools" / "interfaces" / "serveur.py"
VUES = RACINE / "tools" / "interfaces" / "vues"
SESSIONS_PY = RACINE / "tools" / "interactions" / "sessions.py"
SOCLE_PY = RACINE / "tools" / "interactions" / "socle.py"

JETON = "secret-audit"
MOTIFS_EXEC = ("shell=True", "os.system", "eval(", "exec(")
MOTIFS_VUES_INTERDITS = (
    "innerHTML", "eval(", "document.write", "localStorage",
    "http://", "https://", "//cdn",
)


def _serveur_sans_exec(texte: str) -> bool:
    return not any(m in texte for m in MOTIFS_EXEC)


def _vues_sans_dynamique(texte: str) -> bool:
    return not any(m in texte for m in MOTIFS_VUES_INTERDITS)


def _http(port: int, methode: str, chemin: str, corps: Any = None,
          entetes: dict | None = None,
          reponses: list[str] | None = None) -> tuple[int, dict, str]:
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    headers = dict(entetes or {})
    body = None
    if corps is not None:
        if isinstance(corps, (dict, list)):
            body = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            headers.setdefault("Content-Type", "application/json")
        elif isinstance(corps, str):
            body = corps.encode("utf-8")
        else:
            body = bytes(corps)
    try:
        conn.request(methode, chemin, body=body, headers=headers)
        r = conn.getresponse()
        data = r.read()
        hs = {k.lower(): v for k, v in r.getheaders()}
        status = r.status
    finally:
        conn.close()
    texte = data.decode("utf-8", "replace")
    if reponses is not None:
        reponses.append(texte + "\n" + json.dumps(hs, ensure_ascii=False))
    return status, hs, texte


def _demarrer(**kwargs: Any) -> tuple[Any, int, threading.Thread]:
    srv = S.creer_serveur("127.0.0.1", 0, **kwargs)
    fil = threading.Thread(target=srv.serve_forever, kwargs={"poll_interval": 0.05},
                           daemon=True)
    fil.start()
    return srv, srv.server_address[1], fil


def _arreter(srv: Any, fil: threading.Thread) -> None:
    srv.shutdown()
    srv.server_close()
    fil.join(timeout=5)


def _refus(texte: str, code: str | None = None) -> bool:
    try:
        data = json.loads(texte)
    except (ValueError, json.JSONDecodeError):
        return False
    if not isinstance(data, dict) or not isinstance(data.get("refus"), dict):
        return False
    return code is None or data["refus"].get("code") == code


def _statique(controles: dict[str, bool]) -> None:
    serveur = SERVEUR_PY.read_text(encoding="utf-8")
    vues = ((VUES / "index.html").read_text(encoding="utf-8") + "\n"
            + (VUES / "app.js").read_text(encoding="utf-8"))
    sessions = SESSIONS_PY.read_text(encoding="utf-8")
    socle = SOCLE_PY.read_text(encoding="utf-8")

    controles["statique_serveur_sans_exec"] = _serveur_sans_exec(serveur)
    controles["statique_serveur_garde_fous"] = all(m in serveur for m in (
        "hmac.compare_digest", "MAX_CORPS", "nosniff", "no-store",
        "default-src 'self'", "_hote_ok", "_origine_ok",
    ))
    controles["statique_vues_sures"] = (
        _vues_sans_dynamique(vues)
        and 'type="password"' in (VUES / "index.html").read_text(encoding="utf-8")
        and "Authorization" in (VUES / "app.js").read_text(encoding="utf-8")
    )
    controles["statique_perm_0600"] = (
        "0o600" in sessions and ("0o600" in socle or "0600" in socle)
    )


def _http_controles(controles: dict[str, bool]) -> None:
    reponses: list[str] = []
    tmp = tempfile.TemporaryDirectory(prefix="audit-sec-")
    racine_tmp = pathlib.Path(tmp.name)
    sessions_path = racine_tmp / "sessions.json"
    socle_path = racine_tmp / "socle.jsonl"
    srv = fil = srv_q = fil_q = None
    try:
        srv, port, fil = _demarrer(
            jeton=JETON, limite_requetes=0,
            sessions_path=str(sessions_path), socle_path=str(socle_path))
        auth = {"Authorization": "Bearer " + JETON}

        st, hs, _ = _http(port, "GET", "/", reponses=reponses)
        controles["http_ui_200_entetes"] = (
            st == 200
            and hs.get("x-content-type-options") == "nosniff"
            and hs.get("cache-control") == "no-store"
            and "default-src 'self'" in hs.get("content-security-policy", "")
        )

        st_h, _, corps_h = _http(port, "GET", "/api/v1/sante",
                                 entetes={"Host": "evil.example"},
                                 reponses=reponses)
        st_o, _, corps_o = _http(port, "POST", "/api/v1/commande",
                                 {"schema": C.SCHEMA_REQUETE, "version": 1,
                                  "commande": "sante", "params": {}},
                                 entetes={"Origin": "http://evil.example"},
                                 reponses=reponses)
        controles["http_hote_et_origine_refuses"] = (
            st_h == 403 and _refus(corps_h, "HOTE_REFUSE")
            and st_o == 403 and _refus(corps_o, "ORIGINE_REFUSEE")
        )

        st, _, corps = _http(port, "GET", "/api/v1/sante", reponses=reponses)
        controles["http_jeton_manquant_401"] = (
            st == 401 and _refus(corps, "JETON_MANQUANT"))

        st, _, corps = _http(port, "GET", "/api/v1/sante",
                             entetes={"Authorization": "Bearer mauvais"},
                             reponses=reponses)
        controles["http_jeton_refuse_403"] = (
            st == 403 and _refus(corps, "JETON_REFUSE"))

        st, _, corps = _http(port, "GET", "/api/v1/sante", entetes=auth,
                             reponses=reponses)
        controles["http_jeton_valide_non_divulgue"] = (
            st == 200 and not any(JETON in r for r in reponses))

        st_json, _, corps_json = _http(port, "POST", "/api/v1/commande",
                                       "{pas du json", entetes=auth,
                                       reponses=reponses)
        # 413 : en-tête Content-Length > 1 Mio seul, sans corps (pas de BrokenPipe)
        avec = socket.create_connection(("127.0.0.1", port), timeout=5)
        try:
            avec.sendall(
                b"POST /api/v1/commande HTTP/1.1\r\nHost: 127.0.0.1\r\n"
                b"Content-Type: application/json\r\n"
                + f"Authorization: Bearer {JETON}\r\n".encode()
                + f"Content-Length: {S.MAX_CORPS + 1}\r\n\r\n".encode())
            donnees = b""
            while True:
                bloc = avec.recv(4096)
                if not bloc:
                    break
                donnees += bloc
        finally:
            avec.close()
        try:
            st413 = int(donnees.split(b" ", 2)[1])
        except (IndexError, ValueError):
            st413 = 0
        controles["http_corps_invalide_ou_trop_grand"] = (
            st_json == 400 and _refus(corps_json, "REQUETE_INVALIDE")
            and st413 == 413)

        st, _, corps = _http(port, "GET", "/api/v1/foo", entetes=auth,
                             reponses=reponses)
        controles["http_route_inconnue_404"] = (
            st == 404 and _refus(corps, "CHEMIN_INCONNU"))

        srv_q, port_q, fil_q = _demarrer(
            jeton=JETON, limite_requetes=1, fenetre_s=60.0)
        st1, _, _ = _http(port_q, "GET", "/api/v1/sante", entetes=auth,
                          reponses=reponses)
        st2, hs2, corps2 = _http(port_q, "GET", "/api/v1/sante", entetes=auth,
                                 reponses=reponses)
        controles["http_quota_429_retry_after"] = (
            st1 == 200 and st2 == 429
            and _refus(corps2, "QUOTA_DEPASSE")
            and bool(hs2.get("retry-after")))

        # Création de session et du socle via HTTP, puis examen des fichiers.
        st_s, _, _ = _http(port, "POST", "/api/v1/sessions",
                           {"genre": "interaction"}, entetes=auth,
                           reponses=reponses)
        st_so, _, _ = _http(port, "POST", "/api/v1/commande",
                            {"schema": C.SCHEMA_REQUETE, "version": 1,
                             "commande": "socle.enregistrer",
                             "params": {"texte": "Le chat dort."}},
                            entetes=auth, reponses=reponses)

        def _fichier_propre(p: pathlib.Path) -> bool:
            if not p.exists():
                return True
            return (stat.S_IMODE(p.stat().st_mode) == 0o600
                    and JETON not in p.read_text(encoding="utf-8", errors="replace"))

        sessions_propres = (
            st_s == 200 and sessions_path.exists()
            and stat.S_IMODE(sessions_path.stat().st_mode) == 0o600
            and JETON not in sessions_path.read_text(encoding="utf-8", errors="replace")
        )
        controles["secret_non_ecrit_fichiers"] = (
            sessions_propres and st_so == 200 and _fichier_propre(socle_path)
            and not any(JETON in r for r in reponses))
    finally:
        for s, f in ((srv, fil), (srv_q, fil_q)):
            if s is not None and f is not None:
                _arreter(s, f)
        tmp.cleanup()
        C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)


def auditer() -> dict:
    controles: dict[str, bool] = {}
    _statique(controles)
    _http_controles(controles)
    ok = sum(1 for v in controles.values() if v)
    total = len(controles)
    return {
        "schema": "drave.mesure.securite",
        "version": 1,
        "controles": controles,
        "ok": ok,
        "total": total,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true", help="exige tous les contrôles vrais")
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    m = auditer()
    if a.mesure:
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n",
                     encoding="utf-8")
    tous_vrais = m["ok"] == m["total"]
    print(f"  audit sécurité : {m['ok']}/{m['total']}")
    for nom, val in m["controles"].items():
        if not val:
            print(f"  ❌ {nom}")
    if a.mesure:
        print(f"  écrit : {a.mesure}")
    if a.porte and not tous_vrais:
        return 1
    if a.mesure and not tous_vrais:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
