#!/usr/bin/env python3
"""mesure_i12.py — A1/I12 : jeton, quota, sessions isolées, persistance du socle.

Mesure par de vrais appels HTTP sur un serveur éphémère (`127.0.0.1`, port 0) : jeton
(401/403/200, aucune fuite), quota (429 + `Retry-After`, reset de fenêtre), sessions
(interaction et exécuteur, isolation, permissions non élargissables, rejeu, annulation,
audit, fermeture, TTL direct sur `SessionStore`), persistance JSONL du socle (rechargement
fidèle, candidats), concurrence (5 requêtes simultanées).

Usage :
  python3 -m tools.interfaces.mesure_i12 --porte
  python3 -m tools.interfaces.mesure_i12 --mesure reports/i12-adaptateurs.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import tempfile
import threading
import time

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import mesure_interfaces as MI  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402
from tools.interactions import actions as A  # noqa: E402
from tools.interactions import sessions as SES  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402


def _req(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


def _demarrer(srv: S.ThreadingHTTPServer) -> tuple[int, threading.Thread]:
    port = srv.server_address[1]
    fil = threading.Thread(target=srv.serve_forever, daemon=True)
    fil.start()
    time.sleep(0.05)
    return port, fil


def mesurer() -> dict:
    temp = tempfile.TemporaryDirectory(prefix="drave_i12_")
    socle_path = pathlib.Path(temp.name) / "socle.jsonl"
    jeton = "jeton-test-123"
    C.configurer(socle_path=str(socle_path), reinitialiser_store=True)
    srv = S.creer_serveur("127.0.0.1", 0, jeton=jeton, socle_path=str(socle_path))
    port, fil = _demarrer(srv)
    try:
        auth = {}
        st, hs, brut = MI.http_req(port, "GET", "/api/v1/sante")
        auth["sans_jeton_401"] = st == 401 and json.loads(brut)["refus"]["code"] == "JETON_MANQUANT"
        st, hs, brut = MI.http_req(port, "GET", "/api/v1/sante",
                                   entetes={"Authorization": "Bearer mauvais"})
        auth["mauvais_jeton_403"] = st == 403 and json.loads(brut)["refus"]["code"] == "JETON_REFUSE"
        st, hs, brut = MI.http_req(port, "GET", "/api/v1/sante",
                                   entetes={"Authorization": "Bearer " + jeton})
        auth["bon_jeton_200"] = st == 200 and json.loads(brut)["statut"] == "ok"
        auth["jeton_non_divulgue"] = jeton not in brut
        st, hs, brut = MI.http_req(port, "GET", "/")
        auth["ui_statique_sans_jeton"] = st == 200 and "text/html" in hs.get("content-type", "")
        h = {"Authorization": "Bearer " + jeton}
        # -- sessions interaction : création, événement, isolation, fermeture
        st, hs, brut = MI.http_req(port, "POST", "/api/v1/sessions",
                                    {"genre": "interaction", "max_noeuds": 10}, entetes=h)
        sess1 = json.loads(brut)
        sid1 = sess1.get("resultat", {}).get("session_id") if sess1.get("statut") == "ok" else None
        sessions_ok = {}
        sessions_ok["creation"] = bool(sid1)
        if sid1:
            st, hs, brut = MI.http_req(
                port, "POST", f"/api/v1/sessions/{sid1}/evenement",
                {"type": "demande", "surface": "jouer case:4", "format": "commande-console"},
                entetes=h)
            r1 = json.loads(brut)
            sessions_ok["evenement_settled"] = bool(
                r1.get("statut") == "ok"
                and r1.get("resultat", {}).get("resultat", {}).get("etat", {}).get("statut") == "settled")
            st, hs, brut = MI.http_req(port, "POST", "/api/v1/sessions",
                                        {"genre": "interaction"}, entetes=h)
            sid2 = json.loads(brut).get("resultat", {}).get("session_id")
            st, hs, brut = MI.http_req(
                port, "POST", f"/api/v1/sessions/{sid2}/evenement",
                {"type": "interruption"}, entetes=h)
            sessions_ok["isolation_2"] = json.loads(brut).get("statut") == "ok"
            st, hs, brut = MI.http_req(port, "GET", f"/api/v1/sessions/{sid1}/audit", entetes=h)
            ev1 = json.loads(brut).get("resultat", {}).get("resultat", {}).get("evenements", [])
            sessions_ok["audit_isole"] = len(ev1) == 1
            st, hs, brut = MI.http_req(port, "DELETE", f"/api/v1/sessions/{sid2}", entetes=h)
            sessions_ok["fermeture"] = json.loads(brut).get("statut") == "ok"
            st, hs, brut = MI.http_req(
                port, "POST", f"/api/v1/sessions/{sid2}/evenement",
                {"type": "interruption"}, entetes=h)
            sessions_ok["fermee_refusee"] = json.loads(brut).get("refus", {}).get("code") == "SESSION_INCONNUE"
        # -- session exécuteur : permission, rejeu, annulation, audit, non-élévation
        act = A.interpreter("jouer case:0", "commande-console")
        etat = {"jeu": "morpion", "nature": "etat", "corps": {
            "cases": [None] * 9, "taille": 3, "trait": "X"},
            "annotation": {"langue": "notation", "format": "canonique",
                           "confiance": 1.0, "ambiguites": [], "surface": ""}}
        st, hs, brut = MI.http_req(port, "POST", "/api/v1/sessions",
                                    {"genre": "executeur", "permissions": ["partie.jouer"],
                                     "etat": etat}, entetes=h)
        sidx = json.loads(brut).get("resultat", {}).get("session_id")
        st, hs, brut = MI.http_req(
            port, "POST", f"/api/v1/sessions/{sidx}/executer",
            {"action": act, "etat": etat}, entetes=h)
        r = json.loads(brut)
        sessions_ok["executeur_ok"] = bool(
            r.get("statut") == "ok"
            and r.get("resultat", {}).get("resultat", {}).get("effets"))
        # rejeu : une seconde session créée au même état initial rend le même état après
        st, hs, brut = MI.http_req(port, "POST", "/api/v1/sessions",
                                    {"genre": "executeur", "permissions": ["partie.jouer"],
                                     "etat": etat}, entetes=h)
        sid_rej = json.loads(brut).get("resultat", {}).get("session_id")
        st, hs, brut = MI.http_req(
            port, "POST", f"/api/v1/sessions/{sid_rej}/executer",
            {"action": act}, entetes=h)
        r2 = json.loads(brut)
        etat1 = r.get("resultat", {}).get("etat")
        etat2 = r2.get("resultat", {}).get("etat")
        sessions_ok["executeur_rejoue"] = bool(
            r2.get("statut") == "ok" and etat1 == etat2
            and r.get("resultat", {}).get("resultat", {}).get("execution_id")
            == r2.get("resultat", {}).get("resultat", {}).get("execution_id"))
        ex_id = r.get("resultat", {}).get("resultat", {}).get("execution_id")
        st, hs, brut = MI.http_req(
            port, "POST", f"/api/v1/sessions/{sidx}/annuler",
            {"execution_id": ex_id}, entetes=h)
        sessions_ok["annulation"] = json.loads(brut).get("statut") == "ok"
        st, hs, brut = MI.http_req(port, "GET", f"/api/v1/sessions/{sidx}/audit", entetes=h)
        sessions_ok["audit_executeur"] = json.loads(brut).get("statut") == "ok"
        # non-élévation : une session sans permission ne peut pas exécuter
        st, hs, brut = MI.http_req(port, "POST", "/api/v1/sessions",
                                    {"genre": "executeur", "permissions": [],
                                     "etat": etat}, entetes=h)
        sid0 = json.loads(brut).get("resultat", {}).get("session_id")
        st, hs, brut = MI.http_req(
            port, "POST", f"/api/v1/sessions/{sid0}/executer",
            {"action": act, "contexte": {"permissions": ["partie.jouer"]}}, entetes=h)
        sessions_ok["permissions_non_elargies"] = bool(
            json.loads(brut).get("refus", {}).get("code") == "PERMISSION_REFUSEE")
        # -- persistance du socle (JSONL)
        st, hs, brut = MI.http_req(port, "POST", "/api/v1/commande",
                                    _req("socle.enregistrer",
                                         {"texte": "Le dragon dort.", "langue": "fr"}),
                                    entetes=h)
        obj = json.loads(brut).get("resultat", {}).get("objet")
        oid = obj.get("id") if isinstance(obj, dict) else None
        persistance: dict[str, bool] = {"enregistrer": oid is not None}
        if oid:
            st, hs, brut = MI.http_req(port, "POST", "/api/v1/commande",
                                        _req("socle.lire", {"id": oid}), entetes=h)
            persistance["lire_http"] = json.loads(brut).get("statut") == "ok"
            socle2 = SOC.Socle(chemin=socle_path)
            d = socle2.decoder(oid)
            persistance["rechargement_fidele"] = bool(d["ok"] and d["texte"] == "Le dragon dort.")
            c = socle2.candidats()
            persistance["candidats_recharges"] = c["n"] == 1 and c["candidats"][0]["id"] == oid
            persistance["fichier_non_vide"] = bool(socle_path.exists() and socle_path.stat().st_size > 0)
        # -- concurrence : 5 requêtes simultanées
        resultats = []
        def _appel():
            st_, _, _ = MI.http_req(port, "GET", "/api/v1/sante", entetes=h)
            resultats.append(st_)
        fils = [threading.Thread(target=_appel) for _ in range(5)]
        for f in fils:
            f.start()
        for f in fils:
            f.join(timeout=10)
        concurrence = len(resultats) == 5 and all(x == 200 for x in resultats)
    finally:
        srv.shutdown()
        srv.server_close()
        fil.join(timeout=5)
    # -- quota : serveur séparé, limite 2 / 60 s, horloge injectée
    horloge = {"t": 1000.0}
    srv_q = S.creer_serveur("127.0.0.1", 0, limite_requetes=2, fenetre_s=60.0,
                            horloge=lambda: horloge["t"])
    port_q, fil_q = _demarrer(srv_q)
    try:
        st1, _, _ = MI.http_req(port_q, "GET", "/api/v1/sante")
        st2, _, _ = MI.http_req(port_q, "GET", "/api/v1/sante")
        st3, hs3, brut3 = MI.http_req(port_q, "GET", "/api/v1/sante")
        quota = {"deux_ok": st1 == 200 and st2 == 200,
                 "troisieme_429": st3 == 429
                 and json.loads(brut3)["refus"]["code"] == "QUOTA_DEPASSE",
                 "retry_after": bool(hs3.get("retry-after"))}
        horloge["t"] += 61.0
        st4, _, _ = MI.http_req(port_q, "GET", "/api/v1/sante")
        quota["reset_fenetre"] = st4 == 200
    finally:
        srv_q.shutdown()
        srv_q.server_close()
        fil_q.join(timeout=5)
    # -- TTL direct (SessionStore, horloge injectée)
    h2 = {"t": 500.0}
    st = SES.SessionStore(horloge=lambda: h2["t"], ttl_s=10.0, max_sessions=2)
    s_ttl = st.creer("interaction")
    sid = s_ttl.get("session_id")
    h2["t"] += 11.0
    ttl = {"expiree": bool(st.evenement(sid, {"type": "interruption"})
                           .get("refus", {}).get("code") == "SESSION_EXPIREE")}
    st2 = SES.SessionStore(horloge=lambda: h2["t"], ttl_s=10.0, max_sessions=2)
    st2.creer("interaction"); st2.creer("interaction")
    ttl["borne_sessions"] = bool(st2.creer("interaction").get("refus", {}).get("code")
                                 == "TROP_DE_SESSIONS")
    C.configurer(socle_path="", reinitialiser_store=True)
    temp.cleanup()
    return {
        "schema": "drave.mesure.i12",
        "version": 1,
        "jeton": auth,
        "jeton_ok": sum(1 for v in auth.values() if v), "jeton_total": len(auth),
        "quota": quota,
        "quota_ok": sum(1 for v in quota.values() if v), "quota_total": len(quota),
        "sessions": sessions_ok,
        "sessions_ok": sum(1 for v in sessions_ok.values() if v), "sessions_total": len(sessions_ok),
        "persistance": persistance,
        "persistance_ok": sum(1 for v in persistance.values() if v),
        "persistance_total": len(persistance),
        "ttl": ttl,
        "ttl_ok": sum(1 for v in ttl.values() if v), "ttl_total": len(ttl),
        "concurrence": concurrence,
    }


def _porte(m: dict) -> tuple[bool, list[str]]:
    e = []
    for cle in ("jeton", "quota", "sessions", "persistance", "ttl"):
        for nom, val in m[cle].items():
            if not val:
                e.append(f"{cle}.{nom} faux")
    if not m["concurrence"]:
        e.append("concurrence HTTP fausse")
    return not e, e


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if not a.porte and not a.mesure:
        print("usage : --porte | --mesure JSON")
        return 5
    m = mesurer()
    ok, erreurs = _porte(m)
    if a.mesure:
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  mesure I12 : jeton {m['jeton_ok']}/{m['jeton_total']} · quota {m['quota_ok']}/{m['quota_total']}"
              f" · sessions {m['sessions_ok']}/{m['sessions_total']}"
              f" · persistance {m['persistance_ok']}/{m['persistance_total']}"
              f" · TTL {m['ttl_ok']}/{m['ttl_total']} · concurrence {m['concurrence']}")
        print(f"  écrit : {p}")
    if a.porte:
        if ok:
            print(f"  ✅ porte I12 verte : jeton {m['jeton_ok']}/{m['jeton_total']}, "
                  f"quota {m['quota_ok']}/{m['quota_total']}, sessions {m['sessions_ok']}/{m['sessions_total']}, "
                  f"persistance {m['persistance_ok']}/{m['persistance_total']}, TTL {m['ttl_ok']}/{m['ttl_total']}")
        else:
            for x in erreurs:
                print("  ❌", x)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
