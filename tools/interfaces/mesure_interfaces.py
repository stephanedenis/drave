#!/usr/bin/env python3
"""mesure_interfaces.py — I10 : parité console/API, refus, sécurité et UI.

Mesure le contrat de I10 par des appels **réels** : sous-processus de la console et requêtes
HTTP à un serveur éphémère (`127.0.0.1`, port 0). Les deux adaptateurs appellent le même
routeur `commandes.executer` ; la mesure vérifie que la réponse canonique est identique.
Usage : `python3 -m tools.interfaces.mesure_interfaces --mesure reports/i10-interfaces.json`.
"""
from __future__ import annotations

import argparse
import http.client
import json
import pathlib
import socket
import subprocess
import sys
import threading
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402


def _canon(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def http_req(port: int, methode: str, chemin: str, corps: Any = None,
         entetes: dict | None = None) -> tuple[int, dict, str]:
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
    conn.request(methode, chemin, body=body, headers=headers)
    r = conn.getresponse()
    data = r.read()
    hs = {k.lower(): v for k, v in r.getheaders()}
    status = r.status
    conn.close()
    return status, hs, data.decode("utf-8", "replace")


def cli(args: list[str], stdin: str | None = None) -> tuple[int, str, str]:
    r = subprocess.run([sys.executable, "-m", "tools.interfaces.console"] + args,
                       input=stdin, capture_output=True, text=True, cwd=str(RACINE),
                       timeout=30)
    return r.returncode, r.stdout, r.stderr


def _requete(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


def _cas_parite() -> list[tuple[str, list[str], dict]]:
    surface_html = "<html><body><h1>Titre</h1><p>Le chat dort.</p></body></html>"
    corps = {"type": "document", "titre": "Titre", "paragraphes": ["Le chat dort."],
             "liste": ["chat"]}
    action_json = json.dumps({"domaine": "morpion", "verbe": "jouer", "cible": "case:4",
                              "parametres": {}}, ensure_ascii=False, sort_keys=True)
    evts = [{"type": "demande", "surface": "jouer case:4", "format": "commande-console"}]
    return [
        ("sante", ["--json", "sante"], _requete("sante", {})),
        ("version", ["--json", "version"], _requete("version", {})),
        ("capacites", ["--json", "capacites"], _requete("capacites", {})),
        ("format.lire", ["--json", "format", "lire", surface_html, "--format", "html"],
         _requete("format.lire", {"surface": surface_html, "format": "html", "niveau": 4})),
        ("format.rendre", ["--json", "format", "rendre", "--corps", json.dumps(corps),
                           "--format", "html", "--langue", "fr"],
         _requete("format.rendre", {"corps": corps, "format": "html", "langue": "fr"})),
        ("format.miroir", ["--json", "format", "miroir", surface_html, "--format", "html"],
         _requete("format.miroir", {"surface": surface_html, "format": "html"})),
        ("format.detecte", ["--json", "format", "detecte", "TITRE: x\n"],
         _requete("format.detecte", {"surface": "TITRE: x\n"})),
        ("action.console", ["--json", "action", "interpreter", "jouer case:4",
                            "--format", "commande-console"],
         _requete("action.interpreter", {"surface": "jouer case:4", "format": "commande-console"})),
        ("action.http", ["--json", "action", "interpreter", action_json,
                         "--format", "requete-http"],
         _requete("action.interpreter", {"surface": action_json, "format": "requete-http"})),
        ("module.route", ["--json", "module", "route", "--format", "html"],
         _requete("module.route", {"format": "html"})),
        ("module.substituer", ["--json", "module", "substituer", "format.html", "format.json-rsn"],
         _requete("module.substituer", {"a": "format.html", "b": "format.json-rsn"})),
        ("interaction.rejouer", ["--json", "interaction", "rejouer", "--evenements",
                                 json.dumps(evts)],
         _requete("interaction.rejouer", {"evenements": evts, "max_noeuds": 50})),
    ]


def mesurer() -> dict:
    srv = S.creer_serveur("127.0.0.1", 0)
    srv.daemon_threads = True
    port = srv.server_address[1]
    fil = threading.Thread(target=srv.serve_forever, daemon=True)
    fil.start()
    time.sleep(0.05)
    try:
        parite = []
        for nom, args, requete in _cas_parite():
            rc, out, err = cli(args)
            try:
                rep_cli = json.loads(out)
            except json.JSONDecodeError:
                rep_cli = None
            st, hs, brut = http_req(port, "POST", "/api/v1/commande", requete)
            try:
                rep_http = json.loads(brut)
            except json.JSONDecodeError:
                rep_http = None
            ok = (rc == 0 and st == 200 and rep_cli is not None and rep_http is not None
                  and _canon(rep_cli) == _canon(rep_http))
            parite.append({"cas": nom, "ok": ok, "cli_code": rc, "http": st})
        # refus : console 3↔422, 5↔400
        refus = []
        cas_refus = [
            ("usage_sans_cible", ["--json", "module", "route"],
             _requete("module.route", {}), 5, 400),
            ("format_inconnu", ["--json", "format", "lire", "TITRE: x\n", "--format", "inconnu"],
             _requete("format.lire", {"surface": "TITRE: x\n", "format": "inconnu",
                                      "niveau": 4}), 3, 422),
            ("hors_domaine", ["--json", "module", "route", "--format", "html",
                              "--domaine", "presentation.console-texte"],
             _requete("module.route", {"format": "html", "domaine": "presentation.console-texte"}),
             3, 422),
            ("commande_inconnue", ["--json", "exec", "--requete",
                                   '{"commande":"inconnue","params":{}}'],
             {"commande": "inconnue", "params": {}}, 5, 400),
        ]
        for nom, args, req, code_cli, code_http in cas_refus:
            rc, out, err = cli(args)
            st, hs, brut = http_req(port, "POST", "/api/v1/commande", req)
            refus.append({"cas": nom, "ok": rc == code_cli and st == code_http,
                          "cli_code": rc, "http": st})
        # securite
        securite: dict[str, bool] = {}
        st, hs, brut = http_req(port, "GET", "/")
        securite["ui_200"] = st == 200 and "text/html" in hs.get("content-type", "")
        securite["ui_sans_externe"] = "http://" not in brut and "https://" not in brut
        securite["ui_appelle_api"] = "/app.js" in brut
        securite["cache_no_store"] = hs.get("cache-control") == "no-store"
        securite["nosniff"] = hs.get("x-content-type-options") == "nosniff"
        securite["csp_locale"] = "default-src 'self'" in hs.get("content-security-policy", "")
        st, hs, app = http_req(port, "GET", "/app.js")
        securite["js_ok"] = st == 200 and "/api/v1/commande" in app
        securite["js_sans_innerhtml"] = "innerHTML" not in app and "textContent" in app
        st, hs, brut = http_req(port, "GET", "/api/v1/sante")
        securite["sante_200"] = st == 200 and json.loads(brut)["statut"] == "ok"
        st, hs, brut = http_req(port, "GET", "/chemin/inconnu")
        securite["get_404"] = st == 404 and json.loads(brut)["refus"]["code"] == "CHEMIN_INCONNU"
        st, hs, brut = http_req(port, "POST", "/api/v1/inconnu", {"x": 1})
        securite["post_404"] = st == 404
        st, hs, brut = http_req(port, "GET", "/api/v1/sante", entetes={"Host": "evil.example"})
        securite["host_refuse"] = st == 403
        st, hs, brut = http_req(port, "POST", "/api/v1/commande",
                            _requete("sante", {}), entetes={"Origin": "http://evil.example"})
        securite["origine_refusee"] = st == 403
        # 413 : on annonce un Content-Length > limite sans envoyer le corps (pas de BrokenPipe)
        avec = socket.create_connection(("127.0.0.1", port), timeout=5)
        avec.sendall(
            b"POST /api/v1/commande HTTP/1.1\r\nHost: 127.0.0.1\r\n"
            b"Content-Type: application/json\r\n"
            + f"Content-Length: {S.MAX_CORPS + 1}\r\n\r\n".encode())
        donnees = b""
        try:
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
        securite["corps_413"] = st413 == 413
        st, hs, brut = http_req(port, "GET", "/api/v1/sante")
        securite["api_no_store"] = hs.get("cache-control") == "no-store"
        # shell
        rc, out, err = cli(["shell"], stdin="sante\nquitter\n")
        shell_ok = rc == 0 and "sante : ok" in out
        return {
            "schema": "drave.mesure.interfaces",
            "version": 1,
            "parite": parite,
            "parite_ok": sum(1 for p in parite if p["ok"]),
            "parite_total": len(parite),
            "refus": refus,
            "refus_ok": sum(1 for r in refus if r["ok"]),
            "refus_total": len(refus),
            "securite": securite,
            "securite_ok": sum(1 for v in securite.values() if v),
            "securite_total": len(securite),
            "shell": shell_ok,
        }
    finally:
        srv.shutdown()
        srv.server_close()
        fil.join(timeout=5)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if not a.mesure:
        print("usage : --mesure JSON")
        return 5
    m = mesurer()
    p = pathlib.Path(a.mesure)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"  mesure interfaces : parité {m['parite_ok']}/{m['parite_total']} · "
          f"refus {m['refus_ok']}/{m['refus_total']} · sécurité {m['securite_ok']}/{m['securite_total']}"
          f" · shell {m['shell']}")
    if m["parite_ok"] != m["parite_total"]:
        for c in m["parite"]:
            if not c["ok"]:
                print("  ❌ parité", c)
    if m["refus_ok"] != m["refus_total"]:
        for c in m["refus"]:
            if not c["ok"]:
                print("  ❌ refus", c)
    if m["securite_ok"] != m["securite_total"]:
        for k, v in m["securite"].items():
            if not v:
                print("  ❌ sécurité", k)
    print(f"  écrit : {p}")
    ok = (m["parite_ok"] == m["parite_total"] and m["refus_ok"] == m["refus_total"]
          and m["securite_ok"] == m["securite_total"] and m["shell"])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
