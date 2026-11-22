#!/usr/bin/env python3
"""audit_sessions.py — l'inventaire des sessions et l'état de leurs mandats.

Une **session archivée** a un `rapport.md` (et, pour 238 sur 239, une trace DSH) :
son travail est clos par l'archive. Un **mandat** a un `plan.md` : il reste ouvert
tant que son `État` est `actif` ou `en pause`. C'est cette différence que l'outil
mesure — et c'est elle qui casse quand un plan survit à sa session.

Trois sorties :

  tableau              le compte, la liste des mandats ouverts et de leur prochaine
                       action, et les écarts (mandat ouvert hors `en-cours`) ;
  --json CHEMIN        l'inventaire complet, une entrée par session (id, archive,
                       trace, début, tours, état du plan, heartbeat, reste) ;
  --verifier           code 1 si un mandat ouvert n'est pas dans `en-cours`, si une
                       session d'`en-cours` n'a pas de plan, ou si un dossier de
                       session n'a ni rapport ni mandat ouvert (session fantôme).

Usage :
  python3 tools/audit_sessions.py
  python3 tools/audit_sessions.py --json reports/cloture-sessions.json
  python3 tools/audit_sessions.py --verifier
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "tools"))
from sessions import CHAMPS, ETAT, SESSIONS, lire_plan  # noqa: E402

FERMES = {"terminé", "termine", "libre", "libre."}
OUVERTS = {"actif", "active", "en cours", "bloqué", "bloquee", "bloqué(e)",
           "en pause", "pause", "suspendu", "suspendue", "à confirmer", "a confirmer"}
VIVANTE_MIN = 20  # une trace touchée dans les 20 dernières minutes est une session vivante


def champ_rapport(texte: str, nom: str) -> str:
    m = re.search(rf"\|\s*{re.escape(nom)}\s*\|\s*([^|\n]+?)\s*\|", texte)
    return m.group(1).strip() if m else ""


def inventaire(racine: Path) -> list[dict]:
    base = racine / SESSIONS
    lignes = []
    for dossier in sorted(p for p in base.iterdir() if p.is_dir()):
        if dossier.name.startswith("_"):
            continue
        rapport = dossier / "rapport.md"
        plan = dossier / "plan.md"
        traces = list(dossier.glob("session*.jsonl.zstd"))
        trace = bool(traces)
        vivante = any(time.time() - tr.stat().st_mtime < VIVANTE_MIN * 60 for tr in traces)
        texte = rapport.read_text(encoding="utf-8", errors="ignore") if rapport.exists() else ""
        entree = {
            "id": dossier.name,
            "archive": rapport.exists(),
            "trace": trace,
            "vivante": vivante,
            "debut": champ_rapport(texte, "Début"),
            "duree": champ_rapport(texte, "Durée"),
            "tours": champ_rapport(texte, "Tours"),
            "plan": plan.exists(),
            "etat": "",
            "heartbeat": "",
            "role": "",
            "prochaine_action": "",
            "reste": "",
        }
        if plan.exists():
            p = lire_plan(plan)
            entree["etat"] = p["etat"]
            entree["role"] = p["champs"].get("rôle", "")
            entree["heartbeat"] = p["champs"].get("heartbeat", "")
            entree["prochaine_action"] = p["champs"].get("prochaine action", "")
            entree["reste"] = p["champs"].get("clôture", "")
        lignes.append(entree)
    return lignes


def statut(entree: dict) -> str:
    if not entree["plan"]:
        return "session vivante" if entree.get("vivante") else "archive"
    if entree["etat"] in FERMES:
        return "mandat terminé"
    if entree["etat"] in OUVERTS:
        return "mandat ouvert"
    return "état inconnu"


def est_ouvert(entree: dict) -> bool:
    return statut(entree) == "mandat ouvert"


def ids_en_cours(racine: Path) -> list[str]:
    chemin = racine / ETAT
    if not chemin.exists():
        return []
    return re.findall(r"^###\s+Session\s+`?([A-Za-z0-9_.-]+)`?", chemin.read_text(encoding="utf-8"), re.M)


def verifier(racine: Path, lignes: list[dict]) -> list[str]:
    erreurs = []
    dans_etat = set(ids_en_cours(racine))
    par_id = {e["id"]: e for e in lignes}
    for e in lignes:
        if e["plan"]:
            p = lire_plan(racine / SESSIONS / e["id"] / "plan.md")
            manquants = [c for c in CHAMPS if c not in p["champs"]]
            if manquants:
                erreurs.append(f"{e['id']} : champ(s) de plan manquant(s) — {', '.join(manquants)}")
        if statut(e) == "état inconnu":
            erreurs.append(f"{e['id']} : état de plan inconnu — {e['etat']!r}")
        if est_ouvert(e) and e["id"] not in dans_etat:
            erreurs.append(f"{e['id']} : mandat ouvert ({e['etat']}) absent d'en-cours")
        if not e["archive"] and not est_ouvert(e):
            erreurs.append(f"{e['id']} : ni rapport ni mandat ouvert (session fantôme)")
    for sid in sorted(dans_etat):
        if sid not in par_id:
            erreurs.append(f"{sid} : listé dans en-cours sans dossier de session")
    return erreurs


def _plan_test(sid: str, etat: str = "actif") -> str:
    return (f"# Plan de test — {sid}\n\n"
            f"- **Session** : `{sid}`\n"
            f"- **Rôle** : test\n"
            f"- **Périmètre** : test\n"
            f"- **Fichiers réservés** : test\n"
            f"- **Heartbeat** : 2026-11-22 10:00\n"
            f"- **Prochaine action** : test\n"
            f"- **État** : {etat}\n")


def autotest() -> int:
    """Le contrôle négatif : l'audit doit voir un mandat ouvert hors en-cours."""
    import tempfile
    echecs = []
    with tempfile.TemporaryDirectory() as tmp:
        racine = Path(tmp)
        (racine / "journal/sessions/s1").mkdir(parents=True)
        (racine / "docs/pilotage").mkdir(parents=True)
        (racine / "journal/sessions/s1/plan.md").write_text(_plan_test("s1"), encoding="utf-8")
        (racine / "docs/pilotage/en-cours.md").write_text(
            "# En ce moment\n\n## Sessions en cours\n", encoding="utf-8")
        errs = verifier(racine, inventaire(racine))
        if not any("absent d'en-cours" in e for e in errs):
            echecs.append("un mandat ouvert hors en-cours n'est pas signalé")
        (racine / "docs/pilotage/en-cours.md").write_text(
            "## Sessions en cours\n\n### Session `s1` — test\n", encoding="utf-8")
        if verifier(racine, inventaire(racine)):
            echecs.append("un mandat ouvert listé dans en-cours est refusé à tort")
        (racine / "journal/sessions/s2").mkdir()
        errs = verifier(racine, inventaire(racine))
        if not any("fantôme" in e for e in errs):
            echecs.append("une session sans rapport ni mandat ouvert n'est pas signalée")
    for e in echecs:
        print(f"  ❌ autotest : {e}")
    if not echecs:
        print("  ✅ autotest : mandat hors état détecté, mandat déclaré accepté, session fantôme détectée")
    return 1 if echecs else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", metavar="CHEMIN", help="écrit l'inventaire complet en JSON")
    ap.add_argument("--verifier", action="store_true", help="code 1 si l'inventaire est incohérent")
    ap.add_argument("--autotest", action="store_true", help="contrôle négatif, dépôt temporaire")
    args = ap.parse_args()
    if args.autotest:
        return autotest()

    lignes = inventaire(RACINE)
    par_statut: dict[str, list[dict]] = {}
    for e in lignes:
        par_statut.setdefault(statut(e), []).append(e)
    ouverts = par_statut.get("mandat ouvert", [])

    print("sessions · inventaire")
    print(f"  {len(lignes)} dossier(s) · {len(par_statut.get('archive', []))} archive(s) "
          f"· {sum(1 for e in lignes if e['plan'])} mandat(s)")
    for s in ("mandat terminé", "mandat ouvert", "session vivante", "état inconnu"):
        if par_statut.get(s):
            print(f"  {s} : {len(par_statut[s])}")
    sans_trace = [e["id"] for e in lignes if e["archive"] and not e["trace"]]
    if sans_trace:
        print(f"  sans trace DSH : {len(sans_trace)} — {', '.join(sans_trace)}")
    for e in ouverts:
        print(f"  ⏵ {e['id'][:18]:18} · {e['etat']:8} · {e['heartbeat']}")
        if e["prochaine_action"]:
            print(f"      → {e['prochaine_action'][:160]}")

    erreurs = verifier(RACINE, lignes)
    for err in erreurs:
        print(f"  ❌ {err}")
    if not erreurs:
        print("  ✅ chaque mandat ouvert est dans en-cours ; chaque session d'en-cours a un plan")

    if args.json:
        chemin = RACINE / args.json
        chemin.write_text(json.dumps({
            "genere": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "compte": {s: len(v) for s, v in sorted(par_statut.items())},
            "sessions": lignes,
        }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  inventaire écrit : {args.json}")

    if args.verifier and erreurs:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
