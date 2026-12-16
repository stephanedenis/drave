#!/usr/bin/env python3
"""mesure_concurrence.py — I10d / A29 : concurrence HTTP locale du serveur d'interfaces.

Mesure par de vrais appels HTTP concurrents sur un serveur éphémère (`127.0.0.1`, port 0) :
- **charge** : 8 threads × 20 requêtes (160 requêtes) `POST /api/v1/commande` sur
  `maths.calculer` (`2*x+3`, x=4) : durée totale, débit, latences par requête (p50/p95/max),
  statuts HTTP et enveloppes (160/160 `ok` attendus) ;
- **sessions** : 8 threads × 5 `session.creer` (40 sessions) dans un magasin temporaire
  `max_sessions=128` avec persistance JSON (`chemin`), sans quota : 40 identifiants uniques,
  40/40 HTTP 200, rechargement direct et reprise HTTP ;
- **contrôle négatif** : 8 threads × 5 requêtes invalides (`commande.inconnue`) → 40/40 refus
  HTTP 400 `COMMANDE_INCONNUE`, enveloppes valides, aucune exception, succès 0/40 (pas 160/160).

Les chiffres sont **indicatifs** : machine partagée, 8 threads Python (GIL), rafales courtes,
boucle locale `127.0.0.1`, latences mesurées côté client avec une connexion neuve par requête.

Usage :
  python3 -m tools.interfaces.mesure_concurrence --porte
  python3 -m tools.interfaces.mesure_concurrence --mesure reports/i10d-concurrence.json
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import platform
import sys
import tempfile
import threading
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import mesure_interfaces as MI  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402
from tools.interactions import sessions as SES  # noqa: E402

SCHEMA = "drave.mesure.concurrence"
VERSION = 1
N_THREADS = 8
REQUETES_CHARGE_PAR_THREAD = 20
REQUETES_SESSIONS_PAR_THREAD = 5
REQUETES_NEGATIF_PAR_THREAD = 5
REQUETES_CHARGE = N_THREADS * REQUETES_CHARGE_PAR_THREAD
SESSIONS_ATTENDUES = N_THREADS * REQUETES_SESSIONS_PAR_THREAD
REFUS_ATTENDUS = N_THREADS * REQUETES_NEGATIF_PAR_THREAD
MAX_SESSIONS = 128
BORNE_MS = 5000.0
COMMANDE_CHARGE = "maths.calculer"
PARAMS_CHARGE = {"formule": "2*x+3", "variables": {"x": 4}}
COMMANDE_NEGATIVE = "commande.inconnue"

LIMITES = [
    "machine partagée : latences et débits indicatifs, non comparables entre machines ni entre runs",
    "8 threads Python dans un seul processus : le GIL sérialise une partie du travail CPU, ce n'est pas un test multi-processus",
    "pas de test de charge longue : rafales courtes (160 requêtes de charge, 40 créations, 40 refus)",
    "réseau local uniquement : serveur éphémère sur 127.0.0.1 (port 0), pas de réseau réel",
    "latences côté client avec une connexion HTTP neuve par requête (pas de keep-alive), donc indicatives",
    "pic de latence max possible (~1 s) quand 8 threads ouvrent simultanément des connexions et saturent la file d'écoute par défaut (request_queue_size=5) du ThreadingHTTPServer",
    "sessions persistées : 40 écritures JSON avec fsync sous verrou, coût disque inclus dans la mesure",
    "pas de GPU : mesure CPU seul, bibliothèque standard uniquement (sans numpy)",
]

CONTROLE_NEGATIF_ETABLIT = (
    "Le contrôle négatif établit que, sur le lot concurrent de requêtes invalides, le serveur "
    "rend 40/40 réponses HTTP 400 avec une enveloppe canonique valide et le refus "
    "COMMANDE_INCONNUE, sans exception. Le compteur de succès (HTTP 200 + statut ok) vaut 0/40 "
    "et n'est donc pas 160/160 : le critère de succès nominal de la charge ne peut pas passer "
    "à tort sur ce lot, et le chemin de refus reste stable et distinguable du chemin nominal "
    "sous concurrence."
)


def _percentile(valeurs: list[float], q: float) -> float:
    """Percentile par interpolation linéaire sur échantillons triés (sans numpy)."""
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


def _demarrer(srv: S.ThreadingHTTPServer) -> tuple[int, threading.Thread]:
    port = srv.server_address[1]
    fil = threading.Thread(target=srv.serve_forever, kwargs={"poll_interval": 0.05},
                           daemon=True)
    fil.start()
    time.sleep(0.05)
    return port, fil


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


def _enveloppe_valide(reponse: Any, commande: str, statut: str) -> bool:
    """Vérifie l'enveloppe canonique drave.reponse d'une réponse de commande."""
    if not isinstance(reponse, dict):
        return False
    cles = {"schema", "version", "commande", "statut", "resultat", "rsn",
            "refus", "trace", "cout"}
    if not cles.issubset(reponse.keys()):
        return False
    if reponse.get("schema") != C.SCHEMA_REPONSE or reponse.get("version") != 1:
        return False
    if reponse.get("commande") != commande or reponse.get("statut") != statut:
        return False
    if not isinstance(reponse.get("trace"), list) or not isinstance(reponse.get("cout"), dict):
        return False
    if statut == "refus":
        refus = reponse.get("refus")
        if not isinstance(refus, dict):
            return False
        if not isinstance(refus.get("code"), str) or not isinstance(refus.get("message"), str):
            return False
    return True


def _statuts(resultats: list[dict]) -> list[str]:
    vus = set()
    for r in resultats:
        rep = r["reponse"]
        vus.add(str(rep.get("statut")) if isinstance(rep, dict) else "?")
    return sorted(vus)


def _rafale(port: int, methode: str, chemin: str, corps: Any,
            n_threads: int, n_par_thread: int) -> tuple[float, list[dict], int]:
    """Lance n_threads × n_par_thread requêtes HTTP réelles, latence par requête."""
    par_thread: list[list[dict]] = [[] for _ in range(n_threads)]
    barriere = threading.Barrier(n_threads)

    def travailleur(idx: int) -> None:
        try:
            barriere.wait(timeout=5)
        except threading.BrokenBarrierError:
            return
        local = par_thread[idx]
        for _ in range(n_par_thread):
            t0 = time.perf_counter()
            try:
                st, _hs, brut = MI.http_req(port, methode, chemin, corps)
                dt_ms = (time.perf_counter() - t0) * 1000.0
                try:
                    rep = json.loads(brut)
                except json.JSONDecodeError:
                    rep = None
                local.append({"latence_ms": dt_ms, "http": st, "reponse": rep,
                              "exception": None})
            except Exception as exc:  # noqa: BLE001 — une exception est comptée, pas levée
                dt_ms = (time.perf_counter() - t0) * 1000.0
                local.append({"latence_ms": dt_ms, "http": 0, "reponse": None,
                              "exception": f"{type(exc).__name__}: {exc}"})

    fils = [threading.Thread(target=travailleur, args=(i,), daemon=True)
            for i in range(n_threads)]
    t0 = time.perf_counter()
    for f in fils:
        f.start()
    for f in fils:
        f.join(timeout=30)
    duree_s = time.perf_counter() - t0
    restants = sum(1 for f in fils if f.is_alive())
    resultats = [r for lot in par_thread for r in lot]
    return duree_s, resultats, restants


def _mesurer_charge(port: int) -> dict[str, Any]:
    corps = _requete(COMMANDE_CHARGE, PARAMS_CHARGE)
    duree_s, res, restants = _rafale(
        port, "POST", "/api/v1/commande", corps, N_THREADS, REQUETES_CHARGE_PAR_THREAD)
    latences = [r["latence_ms"] for r in res]
    ok = 0
    enveloppes = 0
    sans_exception = True
    for r in res:
        if r["exception"] is not None:
            sans_exception = False
            continue
        rep = r["reponse"]
        valide = _enveloppe_valide(rep, COMMANDE_CHARGE, "ok")
        if valide:
            enveloppes += 1
        resultat = rep.get("resultat") if isinstance(rep, dict) else None
        if (r["http"] == 200 and valide and isinstance(resultat, dict)
                and resultat.get("ok") is True):
            ok += 1
    total = len(res)
    return {
        "commande": COMMANDE_CHARGE,
        "params": PARAMS_CHARGE,
        "threads": N_THREADS,
        "requetes_par_thread": REQUETES_CHARGE_PAR_THREAD,
        "requetes_attendues": REQUETES_CHARGE,
        "reponses": total,
        "ok": ok,
        "echecs": total - ok,
        "codes_http": sorted({r["http"] for r in res}),
        "statuts": _statuts(res),
        "enveloppes_valides": enveloppes,
        "sans_exception": sans_exception,
        "threads_restants": restants,
        "duree_totale_s": round(duree_s, 6),
        "debit_req_s": round(total / duree_s, 3) if duree_s > 0 else 0.0,
        "latence_ms": statistiques(latences),
    }


def _mesurer_sessions(port: int) -> dict[str, Any]:
    corps = {"genre": "interaction"}
    duree_s, res, restants = _rafale(
        port, "POST", "/api/v1/sessions", corps, N_THREADS, REQUETES_SESSIONS_PAR_THREAD)
    latences = [r["latence_ms"] for r in res]
    ok = 0
    enveloppes = 0
    sans_exception = True
    ids: list[str] = []
    for r in res:
        if r["exception"] is not None:
            sans_exception = False
            continue
        rep = r["reponse"]
        valide = _enveloppe_valide(rep, "session.creer", "ok")
        if valide:
            enveloppes += 1
        resultat = rep.get("resultat") if isinstance(rep, dict) else None
        sid = resultat.get("session_id") if isinstance(resultat, dict) else None
        if isinstance(sid, str) and sid:
            ids.append(sid)
        if r["http"] == 200 and valide and isinstance(sid, str) and sid:
            ok += 1
    total = len(res)
    return {
        "commande": "session.creer",
        "params": corps,
        "threads": N_THREADS,
        "creations_par_thread": REQUETES_SESSIONS_PAR_THREAD,
        "sessions_attendues": SESSIONS_ATTENDUES,
        "reponses": total,
        "ok": ok,
        "echecs": total - ok,
        "codes_http": sorted({r["http"] for r in res}),
        "statuts": _statuts(res),
        "enveloppes_valides": enveloppes,
        "ids_uniques": len(set(ids)),
        "ids": sorted(ids),
        "sans_exception": sans_exception,
        "threads_restants": restants,
        "duree_totale_s": round(duree_s, 6),
        "debit_creations_s": round(total / duree_s, 3) if duree_s > 0 else 0.0,
        "latence_ms": statistiques(latences),
    }


def _mesurer_controle_negatif(port: int) -> dict[str, Any]:
    corps = _requete(COMMANDE_NEGATIVE, {})
    duree_s, res, restants = _rafale(
        port, "POST", "/api/v1/commande", corps, N_THREADS, REQUETES_NEGATIF_PAR_THREAD)
    latences = [r["latence_ms"] for r in res]
    refus = 0
    enveloppes = 0
    sans_exception = True
    succes = 0
    codes_refus: set[str] = set()
    for r in res:
        if r["exception"] is not None:
            sans_exception = False
            continue
        rep = r["reponse"]
        if isinstance(rep, dict):
            refus_dict = rep.get("refus")
            if isinstance(refus_dict, dict):
                codes_refus.add(str(refus_dict.get("code")))
            if rep.get("statut") == "ok" and r["http"] == 200:
                succes += 1
        valide = _enveloppe_valide(rep, COMMANDE_NEGATIVE, "refus")
        if valide:
            enveloppes += 1
            if rep.get("refus", {}).get("code") == "COMMANDE_INCONNUE":
                refus += 1
    total = len(res)
    succes_est_160_sur_160 = bool(
        succes == REQUETES_CHARGE and total == REQUETES_CHARGE)
    return {
        "description": ("POST /api/v1/commande avec la commande inconnue "
                        f"{COMMANDE_NEGATIVE!r} : refus attendu, aucune exception"),
        "commande": COMMANDE_NEGATIVE,
        "params": {},
        "threads": N_THREADS,
        "requetes_par_thread": REQUETES_NEGATIF_PAR_THREAD,
        "requetes_attendues": REFUS_ATTENDUS,
        "reponses": total,
        "refus_attendus": REFUS_ATTENDUS,
        "refus": refus,
        "codes_http": sorted({r["http"] for r in res}),
        "statuts": _statuts(res),
        "codes_refus": sorted(codes_refus),
        "enveloppes_valides": enveloppes,
        "sans_exception": sans_exception,
        "threads_restants": restants,
        "succes": succes,
        "succes_total": total,
        "succes_nominal_reference": REQUETES_CHARGE,
        "succes_est_160_sur_160": succes_est_160_sur_160,
        "duree_totale_s": round(duree_s, 6),
        "debit_req_s": round(total / duree_s, 3) if duree_s > 0 else 0.0,
        "latence_ms": statistiques(latences),
        "etablit": CONTROLE_NEGATIF_ETABLIT,
    }


def _persistance_directe(sessions_path: pathlib.Path | None,
                         ids_attendus: list[str]) -> dict[str, Any]:
    p: dict[str, Any] = {
        "chemin_fourni": sessions_path is not None,
        "fichier_existe": False,
        "fichier_non_vide": False,
        "rechargement_direct_n": 0,
        "ids_recharges_identiques": False,
    }
    if sessions_path is None:
        return p
    p["fichier_existe"] = sessions_path.exists()
    p["fichier_non_vide"] = bool(
        sessions_path.exists() and sessions_path.stat().st_size > 0)
    if not sessions_path.exists():
        return p
    try:
        store_re = SES.SessionStore(max_sessions=MAX_SESSIONS, chemin=sessions_path)
        liste = store_re.lister()
        ids_re = sorted(x.get("session_id") for x in liste.get("sessions", [])
                        if isinstance(x, dict) and x.get("session_id"))
        p["rechargement_direct_n"] = len(ids_re)
        p["fichier_0600"] = bool(
            (sessions_path.stat().st_mode & 0o777) == 0o600)
        p["ids_recharges_identiques"] = sorted(ids_attendus) == ids_re
    except Exception as exc:  # noqa: BLE001 — un rechargement raté est un rapport, pas un crash
        p["erreur"] = f"{type(exc).__name__}: {exc}"
    return p


def mesurer() -> dict[str, Any]:
    """Exécute la mesure de concurrence HTTP locale (rapide : quelques secondes)."""
    ancien_socle = C._SOCLE_PATH  # noqa: SLF001 — restauré en finally
    ancien_store = C._STORE  # noqa: SLF001 — restauré en finally
    temp = tempfile.TemporaryDirectory(prefix="drave_i10d_")
    srv1: Any = None
    fil1: threading.Thread | None = None
    srv2: Any = None
    fil2: threading.Thread | None = None
    serveurs: list[dict[str, Any]] = []
    try:
        socle_path = pathlib.Path(temp.name) / "socle.jsonl"
        sessions_path = pathlib.Path(temp.name) / "sessions.json"
        store = SES.SessionStore(max_sessions=MAX_SESSIONS, chemin=sessions_path)
        C.configurer(socle_path=str(socle_path), store=store)
        srv1 = S.creer_serveur("127.0.0.1", 0, socle_path=str(socle_path))
        port1, fil1 = _demarrer(srv1)
        # -- sanity : sante et commande simple
        st_s, _hs_s, brut_s = MI.http_req(port1, "GET", "/api/v1/sante")
        try:
            rep_s = json.loads(brut_s)
        except json.JSONDecodeError:
            rep_s = None
        st_c, _hs_c, brut_c = MI.http_req(
            port1, "POST", "/api/v1/commande", _requete("sante", {}))
        try:
            rep_c = json.loads(brut_c)
        except json.JSONDecodeError:
            rep_c = None
        preliminaire = {
            "get_sante_200": bool(
                st_s == 200 and isinstance(rep_s, dict) and rep_s.get("statut") == "ok"),
            "post_commande_sante_200": bool(
                st_c == 200 and isinstance(rep_c, dict) and rep_c.get("statut") == "ok"),
        }
        # -- charge, sessions, contrôle négatif
        charge = _mesurer_charge(port1)
        sessions = _mesurer_sessions(port1)
        ids_sessions = list(sessions.pop("ids"))
        controle_negatif = _mesurer_controle_negatif(port1)
        # -- arrêt propre du premier serveur
        serveurs.append(_arreter_serveur(srv1, fil1, port1))
        srv1 = None
        fil1 = None
        # -- persistance directe et reprise HTTP depuis le fichier de sessions
        persistance = _persistance_directe(sessions_path, ids_sessions)
        persistance.update({
            "reprise_http_200": False,
            "reprise_http_n": 0,
            "reprise_http_ids_inclus": False,
        })
        store_re = SES.SessionStore(max_sessions=MAX_SESSIONS, chemin=sessions_path)
        C.configurer(store=store_re)
        srv2 = S.creer_serveur("127.0.0.1", 0, socle_path=str(socle_path))
        port2, fil2 = _demarrer(srv2)
        st_r, _hs_r, brut_r = MI.http_req(port2, "GET", "/api/v1/sessions")
        try:
            rep_r = json.loads(brut_r)
        except json.JSONDecodeError:
            rep_r = None
        resultat_r = rep_r.get("resultat") if isinstance(rep_r, dict) else None
        ids_r = []
        if isinstance(resultat_r, dict):
            ids_r = [x.get("session_id") for x in resultat_r.get("sessions", [])
                     if isinstance(x, dict) and x.get("session_id")]
        persistance["reprise_http_200"] = bool(
            st_r == 200 and isinstance(rep_r, dict) and rep_r.get("statut") == "ok")
        persistance["reprise_http_n"] = len(ids_r)
        persistance["reprise_http_ids_inclus"] = bool(
            set(ids_r) == set(ids_sessions))
        sessions["persistance"] = persistance
        serveurs.append(_arreter_serveur(srv2, fil2, port2))
        srv2 = None
        fil2 = None
        http_200_ok = charge["ok"] + sessions["ok"]
        http_200_attendus = REQUETES_CHARGE + SESSIONS_ATTENDUES
        return {
            "schema": SCHEMA,
            "version": VERSION,
            "dispositif": {
                "methode": ("requêtes HTTP réelles http.client.HTTPConnection sur serveur "
                            "éphémère 127.0.0.1:0, 8 threads Python synchronisés par barrière"),
                "hote": "127.0.0.1",
                "port": 0,
                "threads": N_THREADS,
                "requetes_par_thread": {
                    "charge": REQUETES_CHARGE_PAR_THREAD,
                    "sessions": REQUETES_SESSIONS_PAR_THREAD,
                    "controle_negatif": REQUETES_NEGATIF_PAR_THREAD,
                },
                "commande_charge": COMMANDE_CHARGE,
                "params_charge": PARAMS_CHARGE,
                "commande_simple": "sante",
                "commande_negative": COMMANDE_NEGATIVE,
                "requete_sessions": {"genre": "interaction"},
                "max_sessions": MAX_SESSIONS,
                "socle": "fichier JSONL temporaire (socle_path)",
                "persistance_sessions": "fichier JSON temporaire (SessionStore chemin=..., max_sessions=128)",
                "unite": "millisecondes (ms)",
                "horloge": "time.perf_counter",
                "percentiles": "p50/p95 par interpolation linéaire sur échantillons triés",
                "connexion_http": "http.client.HTTPConnection neuve par requête (pas de keep-alive)",
                "cpu_seul": True,
                "dependances": "bibliothèque standard uniquement (sans numpy)",
                "python": platform.python_version(),
                "plateforme": sys.platform,
                "machine": platform.machine(),
            },
            "preliminaire": preliminaire,
            "charge": charge,
            "sessions": sessions,
            "controle_negatif": controle_negatif,
            "bilan": {
                "http_200_ok": http_200_ok,
                "http_200_attendus": http_200_attendus,
                "ids_uniques": sessions["ids_uniques"],
                "refus": controle_negatif["refus"],
                "refus_attendus": controle_negatif["refus_attendus"],
            },
            "serveurs": serveurs,
            "serveurs_arretes": bool(
                len(serveurs) >= 2 and all(s.get("arret_propre") for s in serveurs)),
            "limites_nommees": list(LIMITES),
        }
    finally:
        if srv1 is not None:
            try:
                _arreter_serveur(srv1, fil1, srv1.server_address[1])  # type: ignore[arg-type]
            except Exception:  # noqa: BLE001
                pass
        if srv2 is not None:
            try:
                _arreter_serveur(srv2, fil2, srv2.server_address[1])  # type: ignore[arg-type]
            except Exception:  # noqa: BLE001
                pass
        C._SOCLE_PATH = ancien_socle  # noqa: SLF001
        C._STORE = ancien_store  # noqa: SLF001
        temp.cleanup()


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
        if valeurs["p50"] >= BORNE_MS or valeurs["p95"] >= BORNE_MS:
            erreurs.append(
                f"{contexte} : p50/p95 >= {BORNE_MS} ms (p50={valeurs['p50']}, "
                f"p95={valeurs['p95']})")


def verifier(m: dict[str, Any]) -> list[str]:
    """Vérifie les invariants de la mesure ; rend la liste des erreurs (vide = porte verte)."""
    erreurs: list[str] = []
    if m.get("schema") != SCHEMA or m.get("version") != VERSION:
        erreurs.append(f"schema/version inattendus : {m.get('schema')!r}/{m.get('version')!r}")
    pre = m.get("preliminaire")
    if not isinstance(pre, dict) or not all(
            pre.get(k) is True for k in ("get_sante_200", "post_commande_sante_200")):
        erreurs.append(f"préliminaire sante/commande faux : {pre}")
    # -- charge concurrente
    charge = m.get("charge")
    if not isinstance(charge, dict):
        erreurs.append("charge manquante")
    else:
        if charge.get("reponses") != REQUETES_CHARGE:
            erreurs.append(f"charge.reponses={charge.get('reponses')!r} au lieu de {REQUETES_CHARGE}")
        if charge.get("requetes_attendues") != REQUETES_CHARGE:
            erreurs.append(f"charge.requetes_attendues={charge.get('requetes_attendues')!r}")
        if charge.get("ok") != REQUETES_CHARGE or charge.get("echecs") != 0:
            erreurs.append(
                f"charge.ok={charge.get('ok')!r} échecs={charge.get('echecs')!r} "
                f"({REQUETES_CHARGE}/{REQUETES_CHARGE} attendus)")
        if charge.get("codes_http") != [200]:
            erreurs.append(f"charge.codes_http={charge.get('codes_http')!r} au lieu de [200]")
        if charge.get("statuts") != ["ok"]:
            erreurs.append(f"charge.statuts={charge.get('statuts')!r} au lieu de ['ok']")
        if charge.get("enveloppes_valides") != REQUETES_CHARGE:
            erreurs.append(f"charge.enveloppes_valides={charge.get('enveloppes_valides')!r}")
        if charge.get("sans_exception") is not True:
            erreurs.append(f"charge.sans_exception={charge.get('sans_exception')!r}")
        if charge.get("threads_restants") != 0:
            erreurs.append(f"charge.threads_restants={charge.get('threads_restants')!r}")
        duree = charge.get("duree_totale_s")
        if not isinstance(duree, (int, float)) or isinstance(duree, bool) or not math.isfinite(duree) or duree <= 0:
            erreurs.append(f"charge.duree_totale_s invalide : {duree!r}")
        debit = charge.get("debit_req_s")
        if not isinstance(debit, (int, float)) or isinstance(debit, bool) or not math.isfinite(debit) or debit <= 0:
            erreurs.append(f"charge.debit_req_s invalide : {debit!r}")
        _verifier_statistiques("charge.latence_ms", charge.get("latence_ms"),
                               REQUETES_CHARGE, erreurs)
    # -- sessions concurrentes
    sessions = m.get("sessions")
    if not isinstance(sessions, dict):
        erreurs.append("sessions manquantes")
    else:
        if sessions.get("reponses") != SESSIONS_ATTENDUES:
            erreurs.append(f"sessions.reponses={sessions.get('reponses')!r} au lieu de {SESSIONS_ATTENDUES}")
        if sessions.get("sessions_attendues") != SESSIONS_ATTENDUES:
            erreurs.append(f"sessions.sessions_attendues={sessions.get('sessions_attendues')!r}")
        if sessions.get("ok") != SESSIONS_ATTENDUES or sessions.get("echecs") != 0:
            erreurs.append(
                f"sessions.ok={sessions.get('ok')!r} échecs={sessions.get('echecs')!r} "
                f"({SESSIONS_ATTENDUES}/{SESSIONS_ATTENDUES} attendus)")
        if sessions.get("codes_http") != [200]:
            erreurs.append(f"sessions.codes_http={sessions.get('codes_http')!r} au lieu de [200]")
        if sessions.get("statuts") != ["ok"]:
            erreurs.append(f"sessions.statuts={sessions.get('statuts')!r} au lieu de ['ok']")
        if sessions.get("enveloppes_valides") != SESSIONS_ATTENDUES:
            erreurs.append(f"sessions.enveloppes_valides={sessions.get('enveloppes_valides')!r}")
        if sessions.get("ids_uniques") != SESSIONS_ATTENDUES:
            erreurs.append(
                f"sessions.ids_uniques={sessions.get('ids_uniques')!r} au lieu de {SESSIONS_ATTENDUES}")
        if sessions.get("sans_exception") is not True:
            erreurs.append(f"sessions.sans_exception={sessions.get('sans_exception')!r}")
        if sessions.get("threads_restants") != 0:
            erreurs.append(f"sessions.threads_restants={sessions.get('threads_restants')!r}")
        duree = sessions.get("duree_totale_s")
        if not isinstance(duree, (int, float)) or isinstance(duree, bool) or not math.isfinite(duree) or duree <= 0:
            erreurs.append(f"sessions.duree_totale_s invalide : {duree!r}")
        debit = sessions.get("debit_creations_s")
        if not isinstance(debit, (int, float)) or isinstance(debit, bool) or not math.isfinite(debit) or debit <= 0:
            erreurs.append(f"sessions.debit_creations_s invalide : {debit!r}")
        _verifier_statistiques("sessions.latence_ms", sessions.get("latence_ms"),
                               SESSIONS_ATTENDUES, erreurs)
        pers = sessions.get("persistance")
        if not isinstance(pers, dict):
            erreurs.append("sessions.persistance manquante")
        else:
            for cle in ("chemin_fourni", "fichier_existe", "fichier_non_vide",
                        "ids_recharges_identiques", "reprise_http_200",
                        "reprise_http_ids_inclus"):
                if pers.get(cle) is not True:
                    erreurs.append(f"sessions.persistance.{cle}={pers.get(cle)!r}")
            if pers.get("rechargement_direct_n") != SESSIONS_ATTENDUES:
                erreurs.append(
                    f"sessions.persistance.rechargement_direct_n="
                    f"{pers.get('rechargement_direct_n')!r}")
            if pers.get("reprise_http_n") != SESSIONS_ATTENDUES:
                erreurs.append(
                    f"sessions.persistance.reprise_http_n={pers.get('reprise_http_n')!r}")
    # -- contrôle négatif
    cn = m.get("controle_negatif")
    if not isinstance(cn, dict):
        erreurs.append("controle_negatif manquant")
    else:
        if cn.get("reponses") != REFUS_ATTENDUS:
            erreurs.append(f"controle_negatif.reponses={cn.get('reponses')!r}")
        if cn.get("requetes_attendues") != REFUS_ATTENDUS:
            erreurs.append(f"controle_negatif.requetes_attendues={cn.get('requetes_attendues')!r}")
        if cn.get("refus") != REFUS_ATTENDUS or cn.get("refus_attendus") != REFUS_ATTENDUS:
            erreurs.append(
                f"controle_negatif.refus={cn.get('refus')!r} "
                f"refus_attendus={cn.get('refus_attendus')!r}")
        if cn.get("codes_http") != [400]:
            erreurs.append(f"controle_negatif.codes_http={cn.get('codes_http')!r} au lieu de [400]")
        if cn.get("statuts") != ["refus"]:
            erreurs.append(f"controle_negatif.statuts={cn.get('statuts')!r} au lieu de ['refus']")
        if cn.get("codes_refus") != ["COMMANDE_INCONNUE"]:
            erreurs.append(f"controle_negatif.codes_refus={cn.get('codes_refus')!r}")
        if cn.get("enveloppes_valides") != REFUS_ATTENDUS:
            erreurs.append(f"controle_negatif.enveloppes_valides={cn.get('enveloppes_valides')!r}")
        if cn.get("sans_exception") is not True:
            erreurs.append(f"controle_negatif.sans_exception={cn.get('sans_exception')!r}")
        if cn.get("threads_restants") != 0:
            erreurs.append(f"controle_negatif.threads_restants={cn.get('threads_restants')!r}")
        if cn.get("succes") != 0:
            erreurs.append(f"controle_negatif.succes={cn.get('succes')!r} au lieu de 0")
        if cn.get("succes_total") != REFUS_ATTENDUS:
            erreurs.append(f"controle_negatif.succes_total={cn.get('succes_total')!r}")
        if cn.get("succes_est_160_sur_160") is not False:
            erreurs.append(
                f"contrôle négatif : succès déclaré 160/160 à tort "
                f"({cn.get('succes_est_160_sur_160')!r})")
        if not isinstance(cn.get("etablit"), str) or "établit" not in cn["etablit"]:
            erreurs.append("controle_negatif.etablit absent ou mal formé")
        duree = cn.get("duree_totale_s")
        if not isinstance(duree, (int, float)) or isinstance(duree, bool) or not math.isfinite(duree) or duree <= 0:
            erreurs.append(f"controle_negatif.duree_totale_s invalide : {duree!r}")
        debit = cn.get("debit_req_s")
        if not isinstance(debit, (int, float)) or isinstance(debit, bool) or not math.isfinite(debit) or debit <= 0:
            erreurs.append(f"controle_negatif.debit_req_s invalide : {debit!r}")
        _verifier_statistiques("controle_negatif.latence_ms", cn.get("latence_ms"),
                               REFUS_ATTENDUS, erreurs)
    # -- bilan agrégé (160 charge + 40 sessions = 200 HTTP 200 attendus)
    bilan = m.get("bilan")
    if not isinstance(bilan, dict):
        erreurs.append("bilan manquant")
    else:
        if bilan.get("http_200_ok") != REQUETES_CHARGE + SESSIONS_ATTENDUES:
            erreurs.append(f"bilan.http_200_ok={bilan.get('http_200_ok')!r}")
        if bilan.get("http_200_attendus") != REQUETES_CHARGE + SESSIONS_ATTENDUES:
            erreurs.append(f"bilan.http_200_attendus={bilan.get('http_200_attendus')!r}")
        if bilan.get("ids_uniques") != SESSIONS_ATTENDUES:
            erreurs.append(f"bilan.ids_uniques={bilan.get('ids_uniques')!r}")
        if bilan.get("refus") != REFUS_ATTENDUS or bilan.get("refus_attendus") != REFUS_ATTENDUS:
            erreurs.append(
                f"bilan.refus={bilan.get('refus')!r}/"
                f"{bilan.get('refus_attendus')!r}")
    # -- serveurs arrêtés proprement
    serveurs = m.get("serveurs")
    if not isinstance(serveurs, list) or len(serveurs) < 2:
        erreurs.append(f"serveurs : liste de >= 2 attendue, reçu {serveurs!r}")
    else:
        for i, s in enumerate(serveurs):
            if not isinstance(s, dict):
                erreurs.append(f"serveurs[{i}] invalide : {s!r}")
                continue
            if s.get("arret_propre") is not True:
                erreurs.append(f"serveurs[{i}] non arrêté proprement : {s}")
            if s.get("thread_arrete") is not True:
                erreurs.append(f"serveurs[{i}] : thread encore vivant")
            if s.get("socket_ferme") is not True:
                erreurs.append(f"serveurs[{i}] : socket encore ouvert")
            if s.get("hote") != "127.0.0.1":
                erreurs.append(f"serveurs[{i}].hote={s.get('hote')!r}")
    if m.get("serveurs_arretes") is not True:
        erreurs.append(f"serveurs_arretes={m.get('serveurs_arretes')!r}")
    # -- limites nommées
    limites = m.get("limites_nommees")
    if not isinstance(limites, list) or len(limites) < 4:
        erreurs.append("limites_nommees : au moins 4 limites attendues")
    else:
        texte = " ".join(str(x) for x in limites).lower()
        for mot in ("machine partagée", "gil", "127.0.0.1", "charge longue"):
            if mot not in texte:
                erreurs.append(f"limite nommée absente : {mot!r}")
    return erreurs


def _formater_stats(stats: dict[str, Any]) -> str:
    return (f"p50 {stats['p50']} · p95 {stats['p95']} · max {stats['max']} ms "
            f"(min {stats['min']}, moy {stats['moyenne']}, n={stats['n']})")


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
        c = m["charge"]
        s = m["sessions"]
        cn = m["controle_negatif"]
        print(f"  mesure concurrence : charge {c['ok']}/{c['reponses']} "
              f"({c['debit_req_s']} req/s, {_formater_stats(c['latence_ms'])})")
        print(f"  sessions           : {s['ok']}/{s['reponses']} · "
              f"{s['ids_uniques']} ids uniques · reprise HTTP {s['persistance']['reprise_http_n']} "
              f"({s['debit_creations_s']} créations/s, {_formater_stats(s['latence_ms'])})")
        print(f"  contrôle négatif   : {cn['refus']}/{cn['reponses']} refus "
              f"HTTP {cn['codes_http']} {cn['codes_refus']}, succès {cn['succes']}/{cn['succes_total']} "
              f"(160/160 ? {cn['succes_est_160_sur_160']}), "
              f"{_formater_stats(cn['latence_ms'])}")
        print(f"  serveurs           : arrêtés propres {m['serveurs_arretes']} "
              f"({len(m['serveurs'])} serveurs : "
              + ", ".join(f"thread {x['thread_arrete']} / socket {x['socket_ferme']}"
                          for x in m['serveurs']) + ")")
        if erreurs:
            for e in erreurs:
                print("  ❌", e)
        else:
            b = m["bilan"]
            print(f"  ✅ porte concurrence verte : HTTP 200 {b['http_200_ok']}/"
                  f"{b['http_200_attendus']} (160 charge + 40 sessions), "
                  f"{b['ids_uniques']} ids uniques, "
                  f"{b['refus']}/{b['refus_attendus']} refus, serveurs arrêtés")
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
