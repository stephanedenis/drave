#!/usr/bin/env python3
"""mesure_perf.py — I10c : banc de performance reproductible des interfaces du programme I.

Mesure, en CPU seul et sans dépendance externe :
- la latence **en processus** de sept commandes du routeur `commandes.executer`
  (`sante`, `format.lire` html, `action.interpreter`, `maths.calculer`,
  `socle.enregistrer`, `promotion.detecter`, `session.creer`) ;
- la latence HTTP locale sur un serveur éphémère (`127.0.0.1`, port 0) :
  `GET /api/v1/sante` et `POST /api/v1/commande` simple, avec débit approximatif ;
- un **contrôle négatif** : commande inconnue refusée (`COMMANDE_INCONNUE`, code HTTP 400)
  sans exception, mesurée comme les autres appels.

Chaque cas est précédé d'un échauffement et rend `min`, `moyenne`, `p50`, `p95`, `max` en
millisecondes (`time.perf_counter`, arrondi 3 décimales), avec le nombre d'échantillons.

Usage :
  python3 -m tools.interfaces.mesure_perf --porte
  python3 -m tools.interfaces.mesure_perf --mesure reports/i10c-performance.json
"""
from __future__ import annotations

import argparse
import http.client
import json
import math
import pathlib
import platform
import sys
import threading
import time
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402
from tools.interactions import sessions as SES  # noqa: E402

SCHEMA = "drave.mesure.perf"
VERSION = 1
ITERATIONS = 50
ECHAUFFEMENT = 5
HTTP_GET_SANTE = 30
HTTP_POST_COMMANDE = 20
SEUIL_P95_MS = 5000.0
NOMS_COMMANDES = (
    "sante",
    "format.lire",
    "action.interpreter",
    "maths.calculer",
    "socle.enregistrer",
    "promotion.detecter",
    "session.creer",
)
HTML_SIMPLE = "<html><body><h1>Titre</h1><p>Le chat dort.</p></body></html>"
LIMITES = [
    "pas de test de charge longue : rafales courtes (50 appels routeur, 30 GET et 20 POST HTTP)",
    "pas de réseau : serveur éphémère sur 127.0.0.1 uniquement (boucle locale)",
    "machine partagée : latences indicatives, non comparables entre machines",
    "pas de GPU : mesures CPU seul",
    "pas de cache chaud/froid séparé : même processus et même état mémoire après échauffement",
]
CONTROLE_NEGATIF_ETABLIT = (
    "La commande inconnue rend un refus COMMANDE_INCONNUE (statut refus, code HTTP 400) "
    "sans lever d'exception sur tous les échantillons. Le contrôle établit que le chronomètre "
    "mesure bien un appel réel du routeur, que le chemin de refus est stable et borné, et "
    "qu'une réponse de refus reste distinguable en coût des commandes utiles."
)


def _percentile(valeurs: list[float], q: float) -> float:
    """Percentile par interpolation linéaire (même convention que numpy, sans numpy)."""
    tries = sorted(valeurs)
    if not tries:
        return 0.0
    k = (len(tries) - 1) * q
    bas = math.floor(k)
    haut = math.ceil(k)
    if bas == haut:
        return tries[int(k)]
    return tries[bas] + (tries[haut] - tries[bas]) * (k - bas)


def statistiques(latences_ms: list[float]) -> dict[str, float | int]:
    """min / moyenne / p50 / p95 / max en ms, arrondis 3 décimales."""
    n = len(latences_ms)
    if n == 0:
        return {"n": 0, "min": 0.0, "moyenne": 0.0, "p50": 0.0, "p95": 0.0, "max": 0.0}
    return {
        "n": n,
        "min": round(min(latences_ms), 3),
        "moyenne": round(sum(latences_ms) / n, 3),
        "p50": round(_percentile(latences_ms, 0.50), 3),
        "p95": round(_percentile(latences_ms, 0.95), 3),
        "max": round(max(latences_ms), 3),
    }


def _requete(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


def _cas_commandes() -> list[tuple[str, Callable[[int], dict]]]:
    return [
        ("sante", lambda i: _requete("sante", {})),
        ("format.lire", lambda i: _requete("format.lire", {
            "surface": HTML_SIMPLE, "format": "html", "niveau": 4})),
        ("action.interpreter", lambda i: _requete("action.interpreter", {
            "surface": "jouer case:4", "format": "commande-console"})),
        ("maths.calculer", lambda i: _requete("maths.calculer", {
            "formule": "2*x+3", "variables": {"x": 4}})),
        ("socle.enregistrer", lambda i: _requete("socle.enregistrer", {
            "texte": f"Le chat observe le ciel numéro {i}.", "langue": "fr"})),
        ("promotion.detecter", lambda i: _requete("promotion.detecter", {
            "textes": ["Le dragon dort.", "Le dragon mange."]})),
        ("session.creer", lambda i: _requete("session.creer", {
            "genre": "interaction", "permissions": []})),
    ]


def _mesurer_routeur(nom: str, fabrique: Callable[[int], dict],
                     iterations: int = ITERATIONS,
                     echauffement: int = ECHAUFFEMENT) -> dict[str, Any]:
    for i in range(echauffement):
        C.executer(fabrique(i))
    latences: list[float] = []
    statuts: list[str] = []
    echecs = 0
    for i in range(iterations):
        requete = fabrique(i)
        t0 = time.perf_counter()
        reponse = C.executer(requete)
        dt = (time.perf_counter() - t0) * 1000.0
        latences.append(dt)
        statut = reponse.get("statut") if isinstance(reponse, dict) else None
        statuts.append(str(statut))
        if statut != "ok":
            echecs += 1
    return {
        "nom": nom,
        "echauffement": echauffement,
        "statut": "ok" if echecs == 0 else "echec",
        "echecs": echecs,
        "latence_ms": statistiques(latences),
    }


def _http_req(port: int, methode: str, chemin: str,
              corps: Any = None) -> tuple[int, bytes]:
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        entetes: dict[str, str] = {}
        body = None
        if corps is not None:
            body = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            entetes["Content-Type"] = "application/json"
        conn.request(methode, chemin, body=body, headers=entetes)
        r = conn.getresponse()
        return r.status, r.read()
    finally:
        conn.close()


def _mesurer_http(port: int, nom: str, methode: str, chemin: str,
                  corps: Any, iterations: int,
                  echauffement: int = ECHAUFFEMENT) -> dict[str, Any]:
    for _ in range(echauffement):
        _http_req(port, methode, chemin, corps)
    latences: list[float] = []
    ok = 0
    codes: set[int] = set()
    for _ in range(iterations):
        t0 = time.perf_counter()
        try:
            code, brut = _http_req(port, methode, chemin, corps)
            json.loads(brut.decode("utf-8"))
        except Exception:  # noqa: BLE001 — un échec HTTP est compté, pas levé
            code = 0
        dt = (time.perf_counter() - t0) * 1000.0
        latences.append(dt)
        codes.add(code)
        if code == 200:
            ok += 1
    total_s = sum(latences) / 1000.0
    debit = (iterations / total_s) if total_s > 0 else 0.0
    return {
        "nom": nom,
        "methode": methode,
        "chemin": chemin,
        "echauffement": echauffement,
        "ok": ok,
        "echecs": iterations - ok,
        "codes": sorted(codes),
        "latence_ms": statistiques(latences),
        "duree_totale_s": round(total_s, 6),
        "debit_req_s": round(debit, 3),
    }


def _mesurer_controle_negatif(iterations: int = ITERATIONS,
                              echauffement: int = ECHAUFFEMENT) -> dict[str, Any]:
    requete = _requete("commande.inconnue", {})
    for _ in range(echauffement):
        C.executer(requete)
    latences: list[float] = []
    statuts: set[str] = set()
    codes_http: set[int] = set()
    codes_refus: set[str] = set()
    sans_exception = True
    for _ in range(iterations):
        t0 = time.perf_counter()
        try:
            reponse = C.executer(requete)
            dt = (time.perf_counter() - t0) * 1000.0
            statuts.add(str(reponse.get("statut")))
            codes_http.add(C.code_http(reponse))
            refus = reponse.get("refus") or {}
            codes_refus.add(str(refus.get("code"))) if isinstance(refus, dict) else codes_refus.add("?")
        except Exception:  # noqa: BLE001 — le contrôle exige l'absence d'exception
            dt = (time.perf_counter() - t0) * 1000.0
            sans_exception = False
        latences.append(dt)
    tous_refus = statuts == {"refus"} and codes_http == {400} and codes_refus == {"COMMANDE_INCONNUE"}
    return {
        "nom": "commande_inconnue",
        "description": "C.executer({'commande':'commande.inconnue','params':{}}) : refus attendu, pas d'exception",
        "echauffement": echauffement,
        "statuts": sorted(statuts),
        "codes_http": sorted(codes_http),
        "codes_refus": sorted(codes_refus),
        "tous_refus": tous_refus,
        "code_http": 400 if codes_http == {400} else None,
        "refus_code": "COMMANDE_INCONNUE" if codes_refus == {"COMMANDE_INCONNUE"} else None,
        "refus_stable": tous_refus and len(codes_http) == 1 and len(codes_refus) == 1,
        "sans_exception": sans_exception,
        "latence_ms": statistiques(latences),
        "etablit": CONTROLE_NEGATIF_ETABLIT,
    }


def _arreter_serveur(srv: Any, fil: threading.Thread, port: int) -> dict[str, Any]:
    srv.shutdown()
    srv.server_close()
    fil.join(timeout=5)
    try:
        socket_ferme = srv.socket.fileno() == -1
    except Exception:  # noqa: BLE001 — socket absent/fermé
        socket_ferme = True
    thread_arrete = not fil.is_alive()
    return {
        "hote": "127.0.0.1",
        "port": port,
        "thread_arrete": thread_arrete,
        "socket_ferme": socket_ferme,
        "arret_propre": bool(thread_arrete and socket_ferme),
    }


def mesurer() -> dict[str, Any]:
    """Exécute le banc complet (rapide : quelques centaines de millisecondes)."""
    ancien_socle = C._SOCLE_PATH  # noqa: SLF001 — restauré en finally
    ancien_store = C._STORE  # noqa: SLF001
    # Isolation : socle en mémoire (aucun fichier) et magasin de sessions neuf,
    # dimensionné pour que les 55 créations (échauffement + échantillons) n'atteignent
    # pas la borne par défaut (32) et ne soient pas refusées.
    C.configurer(socle_path="")
    C.configurer(store=SES.SessionStore(max_sessions=ITERATIONS + ECHAUFFEMENT + 8))
    srv = None
    fil = None
    serveur: dict[str, Any] = {}
    try:
        commandes = [_mesurer_routeur(nom, fabrique) for nom, fabrique in _cas_commandes()]
        controle_negatif = _mesurer_controle_negatif()
        srv = S.creer_serveur("127.0.0.1", 0)
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        get_sante = _mesurer_http(
            port, "get_sante", "GET", "/api/v1/sante", None, HTTP_GET_SANTE)
        post_commande = _mesurer_http(
            port, "post_commande", "POST", "/api/v1/commande",
            _requete("sante", {}), HTTP_POST_COMMANDE)
        serveur = _arreter_serveur(srv, fil, port)
        srv = None
        fil = None
        return {
            "schema": SCHEMA,
            "version": VERSION,
            "dispositif": {
                "methode": "appels directs en processus à commandes.executer ; requêtes "
                           "http.client.HTTPConnection sur serveur éphémère 127.0.0.1:0",
                "unite": "millisecondes (ms)",
                "horloge": "time.perf_counter",
                "iterations_commandes": ITERATIONS,
                "echauffement": ECHAUFFEMENT,
                "iterations_http": {"get_sante": HTTP_GET_SANTE,
                                    "post_commande": HTTP_POST_COMMANDE},
                "percentiles": "p50/p95 par interpolation linéaire sur échantillons triés",
                "sessions": "magasin en mémoire neuf, max_sessions=128 (borne par défaut 32 < 55 créations)",
                "cpu_seul": True,
                "dependances": "bibliothèque standard uniquement (sans numpy)",
                "python": platform.python_version(),
                "plateforme": sys.platform,
                "machine": platform.machine(),
            },
            "commandes": commandes,
            "http": {
                "get_sante": get_sante,
                "post_commande": post_commande,
                "debit_total_req_s": round(
                    get_sante["debit_req_s"] + post_commande["debit_req_s"], 3),
            },
            "controle_negatif": controle_negatif,
            "serveur": serveur,
            "limites_nommees": list(LIMITES),
        }
    finally:
        if srv is not None:
            try:
                srv.shutdown()
            except Exception:  # noqa: BLE001
                pass
            try:
                srv.server_close()
            except Exception:  # noqa: BLE001
                pass
        if fil is not None and fil.is_alive():
            fil.join(timeout=5)
        C._SOCLE_PATH = ancien_socle  # noqa: SLF001
        C._STORE = ancien_store  # noqa: SLF001


def _verifier_statistiques(contexte: str, stats: Any, attendu_n: int,
                           erreurs: list[str]) -> None:
    if not isinstance(stats, dict):
        erreurs.append(f"{contexte} : statistiques absentes")
        return
    if stats.get("n") != attendu_n:
        erreurs.append(f"{contexte} : n={stats.get('n')!r} au lieu de {attendu_n}")
    valeurs: dict[str, float] = {}
    for cle in ("min", "moyenne", "p50", "p95", "max"):
        v = stats.get(cle)
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v) or v <= 0:
            erreurs.append(f"{contexte}.{cle} non fini ou non positif : {v!r}")
        else:
            valeurs[cle] = float(v)
    if len(valeurs) == 5:
        if not (valeurs["min"] <= valeurs["p50"] <= valeurs["p95"] <= valeurs["max"]):
            erreurs.append(f"{contexte} : ordre min <= p50 <= p95 <= max non respecté : {stats}")
        if not (valeurs["min"] <= valeurs["moyenne"] <= valeurs["max"]):
            erreurs.append(f"{contexte} : moyenne hors [min, max] : {stats}")
        if valeurs["p50"] >= SEUIL_P95_MS or valeurs["p95"] >= SEUIL_P95_MS:
            erreurs.append(
                f"{contexte} : p50/p95 >= {SEUIL_P95_MS} ms (p50={valeurs['p50']}, "
                f"p95={valeurs['p95']})")


def verifier(m: dict[str, Any]) -> list[str]:
    """Vérifie les invariants de la mesure ; rend la liste des erreurs (vide = porte verte)."""
    erreurs: list[str] = []
    if m.get("schema") != SCHEMA or m.get("version") != VERSION:
        erreurs.append(f"schema/version inattendus : {m.get('schema')!r}/{m.get('version')!r}")
    commandes = m.get("commandes")
    if not isinstance(commandes, list):
        erreurs.append("commandes : liste attendue")
        commandes = []
    par_nom = {c.get("nom"): c for c in commandes if isinstance(c, dict)}
    for nom in NOMS_COMMANDES:
        c = par_nom.get(nom)
        if c is None:
            erreurs.append(f"commande manquante : {nom}")
            continue
        if c.get("statut") != "ok" or c.get("echecs") != 0:
            erreurs.append(f"{nom} : échecs={c.get('echecs')!r} statut={c.get('statut')!r}")
        _verifier_statistiques(f"{nom}.latence_ms", c.get("latence_ms"), ITERATIONS, erreurs)
    http = m.get("http") if isinstance(m.get("http"), dict) else {}
    for nom, attendu_n in (("get_sante", HTTP_GET_SANTE),
                           ("post_commande", HTTP_POST_COMMANDE)):
        h = http.get(nom)
        if not isinstance(h, dict):
            erreurs.append(f"http.{nom} manquant")
            continue
        if h.get("ok") != attendu_n or h.get("echecs") != 0:
            erreurs.append(f"http.{nom} : ok={h.get('ok')!r} échecs={h.get('echecs')!r}")
        _verifier_statistiques(f"http.{nom}.latence_ms", h.get("latence_ms"), attendu_n, erreurs)
        debit = h.get("debit_req_s")
        if not isinstance(debit, (int, float)) or not math.isfinite(debit) or debit <= 0:
            erreurs.append(f"http.{nom}.debit_req_s non fini/positif : {debit!r}")
    cn = m.get("controle_negatif")
    if not isinstance(cn, dict):
        erreurs.append("controle_negatif manquant")
    else:
        if cn.get("tous_refus") is not True:
            erreurs.append(f"contrôle négatif : tous_refus={cn.get('tous_refus')!r}")
        if cn.get("refus_stable") is not True:
            erreurs.append(f"contrôle négatif : refus_stable={cn.get('refus_stable')!r}")
        if cn.get("sans_exception") is not True:
            erreurs.append(f"contrôle négatif : sans_exception={cn.get('sans_exception')!r}")
        if cn.get("code_http") != 400:
            erreurs.append(f"contrôle négatif : code_http={cn.get('code_http')!r}")
        if cn.get("refus_code") != "COMMANDE_INCONNUE":
            erreurs.append(f"contrôle négatif : refus_code={cn.get('refus_code')!r}")
        _verifier_statistiques(
            "controle_negatif.latence_ms", cn.get("latence_ms"), ITERATIONS, erreurs)
    serveur = m.get("serveur")
    if not isinstance(serveur, dict):
        erreurs.append("serveur manquant")
    else:
        if serveur.get("arret_propre") is not True:
            erreurs.append(f"serveur non arrêté proprement : {serveur}")
        if serveur.get("thread_arrete") is not True:
            erreurs.append("thread du serveur encore vivant")
        if serveur.get("socket_ferme") is not True:
            erreurs.append("socket du serveur encore ouvert")
    return erreurs


def _formater_stats(stats: dict[str, Any]) -> str:
    return (f"min {stats['min']} · moy {stats['moyenne']} · p50 {stats['p50']} · "
            f"p95 {stats['p95']} · max {stats['max']} ms (n={stats['n']})")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true",
                    help="vérifie les invariants de la mesure")
    ap.add_argument("--mesure", metavar="JSON", default=None,
                    help="écrit la mesure dans un fichier JSON")
    a = ap.parse_args(argv)
    if not a.porte and not a.mesure:
        print("usage : --porte | --mesure JSON")
        return 5
    m = mesurer()
    erreurs = verifier(m)
    if a.porte or not erreurs:
        print(f"  mesure perf : {len(m['commandes'])} commandes × {ITERATIONS} "
              f"(échauffement {ECHAUFFEMENT}) · HTTP GET {HTTP_GET_SANTE} / POST "
              f"{HTTP_POST_COMMANDE} · contrôle négatif × {ITERATIONS}")
        for c in m["commandes"]:
            print(f"  {c['nom']:<18} : {_formater_stats(c['latence_ms'])}")
        for nom in ("get_sante", "post_commande"):
            h = m["http"][nom]
            print(f"  http {nom:<13} : {_formater_stats(h['latence_ms'])} · "
                  f"débit {h['debit_req_s']} req/s")
        cn = m["controle_negatif"]
        print(f"  contrôle négatif   : {cn['latence_ms']['n']} appels, statuts "
              f"{cn['statuts']}, HTTP {cn['codes_http']}, refus {cn['codes_refus']}, "
              f"sans exception {cn['sans_exception']} · {_formater_stats(cn['latence_ms'])}")
        print(f"  serveur            : arrêt propre {m['serveur'].get('arret_propre')} "
              f"(thread arrêté {m['serveur'].get('thread_arrete')}, "
              f"socket fermé {m['serveur'].get('socket_ferme')})")
        if erreurs:
            for e in erreurs:
                print("  ❌", e)
        else:
            print("  ✅ porte perf verte : nombres finis/positifs, p95 raisonnable, "
                  "refus stable, serveur arrêté proprement")
    else:
        for e in erreurs:
            print("  ❌", e)
    if a.mesure:
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  écrit : {p}")
    if erreurs:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
