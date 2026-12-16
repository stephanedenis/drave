#!/usr/bin/env python3
"""mesure_i10b.py — A4 : parité étendue console/API sur les commandes du programme I.

Compare, pour chaque commande **sans état** (ou avec persistance dédiée pour `socle.lire`),
la réponse de la console (`python3 -m tools.interfaces.console --json exec --requete …`) et
celle de l'API HTTP (`POST /api/v1/commande`) : mêmes `statut`, `resultat`, `refus`, `trace`,
`cout`. Vérifie aussi le **mapping des refus/dépendances** (400 usage, 422 métier, 503
indisponible) et que la sécurité I10 reste intacte (15/15). Les commandes `session.*` sont
exclues de la parité CLI↔API (elles exigent un processus persistant : mesurées par I12).

Usage :
  python3 -m tools.interfaces.mesure_i10b --porte
  python3 -m tools.interfaces.mesure_i10b --mesure reports/i10b-parite-etendue.json
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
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


def _nettoyer_env(extra: dict | None = None) -> dict:
    env = dict(os.environ)
    env.pop("DRAVE_SOCLE", None)
    env.pop("DRAVE_API_TOKEN", None)
    if extra:
        env.update(extra)
    return env


def _cli(req: dict, env_extra: dict | None = None) -> tuple[dict | None, int]:
    cmd = [sys.executable, "-m", "tools.interfaces.console", "--json", "exec",
           "--requete", json.dumps(req, ensure_ascii=False)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60, cwd=str(RACINE),
                       env=_nettoyer_env(env_extra))
    try:
        return json.loads(r.stdout), r.returncode
    except json.JSONDecodeError:
        return None, r.returncode


def _noyau(rep: dict | None) -> dict | None:
    if not isinstance(rep, dict):
        return None
    return {k: rep.get(k) for k in ("schema", "version", "commande", "statut",
                                     "resultat", "refus", "trace", "cout")}


def _demarrer(srv: S.ThreadingHTTPServer) -> tuple[int, threading.Thread]:
    port = srv.server_address[1]
    fil = threading.Thread(target=srv.serve_forever, daemon=True)
    fil.start()
    time.sleep(0.05)
    return port, fil


def _requete(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


def _api(port: int, req: dict) -> tuple[int, dict | None]:
    st, hs, brut = MI.http_req(port, "POST", "/api/v1/commande", req)
    try:
        return st, json.loads(brut)
    except json.JSONDecodeError:
        return st, None


def mesurer() -> dict:
    C.configurer(socle_path="", reinitialiser_store=True)
    doc = {"type": "document", "titre": "T", "paragraphes": ["Le chat dort."], "liste": []}
    act = C.executer(_requete("action.interpreter",
                               {"surface": "jouer case:0", "format": "commande-console"}))["resultat"]
    etat_m = C.executer(_requete("morpion.lire", {"surface": ".../.../..."}))["resultat"]["etat"]
    act_etat = {"jeu": "morpion", "nature": "etat", "corps": {"cases": [None] * 9,
                "taille": 3, "trait": "X"}, "annotation": {"langue": "notation",
                "format": "canonique", "confiance": 1.0, "ambiguites": [], "surface": ""}}
    obj = C.executer(_requete("socle.enregistrer",
                              {"texte": "Le dragon dort.", "langue": "fr"}))["resultat"]["objet"]
    obj2 = C.executer(_requete("socle.enregistrer",
                               {"texte": "Le chat mange.", "langue": "fr"}))["resultat"]["objet"]
    cas = [
        ("sante", _requete("sante", {})),
        ("version", _requete("version", {})),
        ("capacites", _requete("capacites", {})),
        ("format.lire", _requete("format.lire", {"surface": "<html><body><h1>T</h1><p>Le chat dort.</p></body></html>", "format": "html"})),
        ("format.rendre", _requete("format.rendre", {"corps": doc, "format": "console-texte"})),
        ("format.miroir", _requete("format.miroir", {"surface": "TITRE: T\nPARAGRAPHE: Le chat dort.\n", "format": "console-texte"})),
        ("format.detecte", _requete("format.detecte", {"surface": "TITRE: T\n"})),
        ("action.interpreter", _requete("action.interpreter", {"surface": "jouer case:4", "format": "commande-console"})),
        ("module.route", _requete("module.route", {"format": "html"})),
        ("module.substituer", _requete("module.substituer", {"a": "format.html", "b": "format.json-rsn"})),
        ("interaction.rejouer", _requete("interaction.rejouer", {"evenements": [{"type": "demande", "surface": "jouer case:4", "format": "commande-console"}]})),
        ("morpion.lire", _requete("morpion.lire", {"surface": "XOX/.../..."})),
        ("morpion.coup", _requete("morpion.coup", {"etat": etat_m, "coup": {"case": 4}})),
        ("morpion.decision", _requete("morpion.decision", {"etat": etat_m, "mode": "exact"})),
        ("maths.calculer", _requete("maths.calculer", {"formule": "\\frac{1}{3}+\\frac{1}{6}"})),
        ("maths.deriver", _requete("maths.deriver", {"formule": "x^2+3x", "variable": "x"})),
        ("maths.resoudre", _requete("maths.resoudre", {"equation": "2x+3=7", "variable": "x"})),
        ("traduire.natif", _requete("traduire", {"texte": "Le chat dort.", "de": "fr", "vers": "en", "mode": "natif"})),
        ("executeur.executer", _requete("executeur.executer", {"action": act, "etat": act_etat, "permissions": ["partie.jouer"]})),
        ("socle.enregistrer", _requete("socle.enregistrer", {"texte": "Le dragon dort.", "langue": "fr"})),
        ("socle.decoder", _requete("socle.decoder", {"objet": obj})),
        ("socle.diff", _requete("socle.diff", {"a": obj, "b": obj2})),
        ("socle.version", _requete("socle.version", {})),
        ("socle.candidats", _requete("socle.candidats", {"textes": ["Le dragon dort.", "Le dragon mange."]})),
        ("promotion.detecter", _requete("promotion.detecter", {"textes": ["Le dragon dort.", "Le dragon mange."]})),
        ("promotion.promouvoir", _requete("promotion.promouvoir", {"textes": ["Le dragon dort.", "Le dragon mange."], "ecart": "dragon", "fait": {"porte": True, "controle_negatif": "temoin"}})),
    ]
    C.configurer(socle_path="", reinitialiser_store=True)
    srv = S.creer_serveur("127.0.0.1", 0)
    port, fil = _demarrer(srv)
    detail = []
    try:
        for nom, req in cas:
            rep_cli, code_cli = _cli(req)
            st, rep_api = _api(port, req)
            egal = (_noyau(rep_cli) == _noyau(rep_api))
            detail.append({"cas": nom, "ok": bool(egal), "cli_code": code_cli, "http": st,
                           "statut": (rep_api or {}).get("statut")})
    finally:
        srv.shutdown()
        srv.server_close()
        fil.join(timeout=5)
    # -- socle.lire : persistance partagée CLI (DRAVE_SOCLE) ↔ API (--socle)
    temp = tempfile.TemporaryDirectory(prefix="drave_i10b_")
    socle_path = pathlib.Path(temp.name) / "socle.jsonl"
    C.configurer(socle_path=str(socle_path), reinitialiser_store=True)
    srv2 = S.creer_serveur("127.0.0.1", 0, socle_path=str(socle_path))
    port2, fil2 = _demarrer(srv2)
    try:
        req_reg = _requete("socle.enregistrer", {"texte": "Le dragon dort.", "langue": "fr"})
        _st, rep_reg = _api(port2, req_reg)
        oid = (rep_reg or {}).get("resultat", {}).get("objet", {}).get("id")
        req_lire = _requete("socle.lire", {"id": oid})
        st_l, rep_api_l = _api(port2, req_lire)
        rep_cli_l, code_cli_l = _cli(req_lire, env_extra={"DRAVE_SOCLE": str(socle_path)})
        socle_lire = {"ok": bool(_noyau(rep_cli_l) == _noyau(rep_api_l) and st_l == 200),
                      "cli_code": code_cli_l, "http": st_l, "id": oid}
    finally:
        srv2.shutdown()
        srv2.server_close()
        fil2.join(timeout=5)
        C.configurer(socle_path="", reinitialiser_store=True)
        temp.cleanup()
    # -- mapping des refus et dépendances (API)
    C.configurer(socle_path="", reinitialiser_store=True)
    srv3 = S.creer_serveur("127.0.0.1", 0)
    port3, fil3 = _demarrer(srv3)
    refus_cas = [
        ("usage_commande_inconnue", {"commande": "inconnue", "params": {}}, 400),
        ("usage_requete_invalide", {"schema": "x", "version": 9, "commande": "sante", "params": {}}, 400),
        ("usage_params_invalides", _requete("format.lire", {}), 400),
        ("metier_format_inconnu", _requete("format.lire", {"surface": "x", "format": "inexistant"}), 422),
        ("metier_traduction", _requete("traduire", {"texte": "Le chat dort.", "de": "fr", "vers": "en", "mode": "natif"}), 422),
        ("metier_socle_objet", _requete("socle.decoder", {"objet": {"x": 1}}), 422),
        ("metier_promotion_sans_fait", _requete("promotion.promouvoir", {"textes": ["Le dragon dort.", "Le dragon mange."], "ecart": "dragon", "fait": {"porte": True}}), 422),
        ("metier_session_inconnue", _requete("session.evenement", {"session_id": "sess-999", "evenement": {"type": "interruption", "surface": "x", "format": "commande-console"}}), 422),
        ("dependance_professeur", _requete("traduire", {"texte": "Le chat dort.", "de": "fr", "vers": "en", "mode": "professeur"}), 503),
    ]
    refus = []
    try:
        for nom, req, attendu in refus_cas:
            st, rep = _api(port3, req)
            code = (rep or {}).get("refus", {}).get("code") if isinstance(rep, dict) else None
            statut = (rep or {}).get("statut") if isinstance(rep, dict) else None
            refus.append({"cas": nom, "ok": st == attendu, "http": st, "attendu": attendu,
                          "statut": statut, "code": code})
    finally:
        srv3.shutdown()
        srv3.server_close()
        fil3.join(timeout=5)
    # -- sécurité I10 inchangée (re-mesure rapide)
    m10 = MI.mesurer()
    sec = m10.get("securite", {})
    sec_ok = sum(1 for v in sec.values() if v) if isinstance(sec, dict) else 0
    parite = detail + [{"cas": "socle.lire", **socle_lire}]
    return {
        "schema": "drave.mesure.i10b",
        "version": 1,
        "parite": parite,
        "parite_ok": sum(1 for x in parite if x["ok"]), "parite_total": len(parite),
        "commandes_totales": len(C.COMMANDES),
        "commandes_exclues": ["session.creer", "session.lister", "session.evenement",
                              "session.executer", "session.annuler", "session.audit",
                              "session.fermer"],
        "refus": refus,
        "refus_ok": sum(1 for x in refus if x["ok"]), "refus_total": len(refus),
        "securite_existante": {"ok": sec_ok, "total": len(sec) if isinstance(sec, dict) else 0},
        "securite_inchangee": bool(isinstance(sec, dict) and len(sec) > 0 and sec_ok == len(sec)),
        "socle_lire": socle_lire,
    }


def _porte(m: dict) -> tuple[bool, list[str]]:
    e = []
    if m["parite_ok"] != m["parite_total"] or m["parite_total"] < 20:
        e.append(f"parité {m['parite_ok']}/{m['parite_total']}")
    if m["refus_ok"] != m["refus_total"]:
        e.append(f"refus {m['refus_ok']}/{m['refus_total']}")
    if not m["securite_inchangee"]:
        e.append(f"sécurité {m['securite_existante']}")
    if not m.get("socle_lire", {}).get("ok"):
        e.append(f"socle.lire {m.get('socle_lire')}")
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
        print(f"  mesure I10b : parité {m['parite_ok']}/{m['parite_total']} sur {m['commandes_totales']} commandes"
              f" · refus/dépendances {m['refus_ok']}/{m['refus_total']}"
              f" · sécurité I10 {m['securite_existante']['ok']}/{m['securite_existante']['total']}")
        print(f"  écrit : {p}")
    if a.porte:
        if ok:
            print(f"  ✅ porte I10b verte : parité {m['parite_ok']}/{m['parite_total']}, "
                  f"refus/dépendances {m['refus_ok']}/{m['refus_total']}, "
                  f"sécurité {m['securite_existante']['ok']}/{m['securite_existante']['total']}")
        else:
            for x in erreurs:
                print("  ❌", x)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
