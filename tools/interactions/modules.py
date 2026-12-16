#!/usr/bin/env python3
"""modules.py — I05 : manifeste de module, domaine de validité `D` et routage.

Chaque module (format, action, exécuteur, encodeur) déclare un **manifeste fermé** : ports,
schémas, régime (`neuronal`, `flou`, `noyau`), permissions, coût, domaine de validité `D`,
refus, dépendances. Le routeur choisit par format, action, domaine et régime ; un module
inconnu, une clé inconnue ou un module hors de son domaine `D` est **refusé**. Deux modules de
même signature et de même contrat (ports + schémas) sont **substituables**.
Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md)
§ 2, 3.4 ; fiche [`I05-modules.md`](../../docs/pilotage/backlog/I05-modules.md).

Usage :
  python3 -m tools.interactions.modules --porte
  python3 -m tools.interactions.modules --mesure reports/i05-modules.json
  python3 -m tools.interactions.modules --demo
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus, enveloppe, enveloppe_refus  # noqa: E402

MODULES_PATH = pathlib.Path(__file__).resolve().with_name("modules.json")
REGIMES = ("neuronal", "flou", "noyau")
CLES_MODULE = {"id", "version", "ports", "schemas", "regime", "permissions", "cout",
               "domaine", "refus", "dependances"}
CLES_PORTS = {"entree", "sortie"}
CLES_DOMAINE = {"id", "formats", "actions"}
CLES_COUT = {"unite", "modele"}
CLES_REQUETE = {"format", "action", "domaine", "regime"}


def _valide_module(m: Any, vus: set[str]) -> None:
    if not isinstance(m, dict) or set(m) != CLES_MODULE:
        raise Refus("MODULE_INVALIDE", "module : clés fermées attendues")
    mid = m["id"]
    if not isinstance(mid, str) or not mid or mid in vus:
        raise Refus("MODULE_INVALIDE", f"identifiant de module dupliqué ou invalide : {mid!r}")
    vus.add(mid)
    if not isinstance(m["version"], int) or isinstance(m["version"], bool):
        raise Refus("MODULE_INVALIDE", f"{mid} : version entière attendue")
    if not isinstance(m["ports"], dict) or set(m["ports"]) != CLES_PORTS:
        raise Refus("MODULE_INVALIDE", f"{mid} : ports fermés attendus")
    for cote in ("entree", "sortie"):
        if not isinstance(m["ports"][cote], list) or any(not isinstance(x, str) for x in m["ports"][cote]):
            raise Refus("MODULE_INVALIDE", f"{mid} : ports {cote} = liste de chaînes")
    if not isinstance(m["schemas"], list) or any(not isinstance(x, str) for x in m["schemas"]):
        raise Refus("MODULE_INVALIDE", f"{mid} : schemas = liste de chaînes")
    if m["regime"] not in REGIMES:
        raise Refus("MODULE_INVALIDE", f"{mid} : régime inconnu {m['regime']!r}")
    if not isinstance(m["permissions"], list) or any(not isinstance(x, str) for x in m["permissions"]):
        raise Refus("MODULE_INVALIDE", f"{mid} : permissions = liste de chaînes")
    if not isinstance(m["cout"], dict) or set(m["cout"]) != CLES_COUT:
        raise Refus("MODULE_INVALIDE", f"{mid} : coût fermé attendu")
    if not isinstance(m["domaine"], dict) or set(m["domaine"]) != CLES_DOMAINE:
        raise Refus("MODULE_INVALIDE", f"{mid} : domaine fermé attendu")
    if not isinstance(m["domaine"]["id"], str) or not m["domaine"]["id"]:
        raise Refus("MODULE_INVALIDE", f"{mid} : domaine.id non vide attendu")
    for cle in ("formats", "actions"):
        valeur = m["domaine"][cle]
        if not isinstance(valeur, list) or any(not isinstance(x, str) for x in valeur):
            raise Refus("MODULE_INVALIDE", f"{mid} : domaine.{cle} = liste de chaînes")
    for cle in ("refus", "dependances"):
        if not isinstance(m[cle], list) or any(not isinstance(x, str) for x in m[cle]):
            raise Refus("MODULE_INVALIDE", f"{mid} : {cle} = liste de chaînes")


_MODULES: dict | None = None


def charger_modules() -> list[dict]:
    """Charge le registre fermé des modules ; clé, régime ou module inconnu → refus."""
    global _MODULES
    if _MODULES is not None:
        return _MODULES
    try:
        data = json.loads(MODULES_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise Refus("MODULE_INCONNU", f"registre des modules illisible : {exc}") from exc
    if not isinstance(data, dict) or set(data) != {"schema", "version", "modules"}:
        raise Refus("MODULE_INVALIDE", "registre des modules : clés fermées attendues")
    if data.get("schema") != "drave.modules" or data.get("version") != 1:
        raise Refus("MODULE_INCONNU", "registre des modules : schema/version inconnus")
    if not isinstance(data["modules"], list):
        raise Refus("MODULE_INVALIDE", "registre des modules : modules doit être une liste")
    vus: set[str] = set()
    for m in data["modules"]:
        _valide_module(m, vus)
    _MODULES = data["modules"]
    return _MODULES


def _court(valeur: object, limite: int = 80) -> str:
    try:
        texte = repr(valeur)
    except Exception:  # noqa: BLE001 — ex. entier géant
        return f"<{type(valeur).__name__}>"
    return texte if len(texte) <= limite else texte[:limite - 3] + "..."


def ids() -> list[str]:
    return [m["id"] for m in charger_modules()]


def manifeste(module_id: str) -> dict:
    """Rend le manifeste d'un module ; un module inconnu est refusé."""
    for m in charger_modules():
        if m["id"] == module_id:
            return enveloppe("drave.module", 1, "manifeste", module_id, True,
                             manifeste=m, module=module_id,
                             trace=[{"etape": "manifeste", "id": module_id}])
    return enveloppe_refus("drave.module", 1, "manifeste", module_id,
                           Refus("MODULE_INCONNU", f"module inconnu : {module_id!r}").vers_dict(),
                           module=None)


def route(requete: dict) -> dict:
    """Route par format, action, domaine `D` et régime ; refuse l'inconnu, l'ambigu et hors `D`."""
    trace: list[dict] = []
    try:
        if not isinstance(requete, dict):
            raise Refus("REQUETE_INVALIDE", "requête : objet attendu")
        inconnues = set(requete) - CLES_REQUETE
        if inconnues:
            cles = sorted((_court(k) for k in inconnues))
            raise Refus("REQUETE_INVALIDE", f"clé(s) de requête inconnue(s) : {cles}")
        format_ = requete.get("format")
        action = requete.get("action")
        domaine = requete.get("domaine")
        regime = requete.get("regime")
        if format_ is None and action is None:
            raise Refus("REQUETE_INVALIDE", "requête : format ou action attendu")
        if regime is not None and regime not in REGIMES:
            raise Refus("REQUETE_INVALIDE", f"régime inconnu : {regime!r}")
        pre = []
        for m in charger_modules():
            if format_ is not None and format_ not in m["domaine"]["formats"]:
                continue
            if action is not None and action not in m["domaine"]["actions"]:
                continue
            if regime is not None and m["regime"] != regime:
                continue
            pre.append(m)
        if not pre:
            raise Refus("MODULE_INCONNU", "aucun module pour cette requête")
        if domaine is not None:
            filtres = [m for m in pre if m["domaine"]["id"] == domaine]
            if not filtres:
                raise Refus("HORS_DOMAINE",
                            f"aucun module de domaine {domaine!r} pour {format_ or action!r}")
            pre = filtres
        if len(pre) > 1:
            return enveloppe_refus("drave.module", 1, "route", None,
                                   Refus("MODULE_AMBIGU", "plusieurs modules possibles").vers_dict(),
                                   candidats=[m["id"] for m in pre], trace=trace,
                                   module=None)
        m = pre[0]
        trace.append({"etape": "route", "module": m["id"],
                      "format": format_, "action": action, "domaine": domaine, "regime": regime})
        return enveloppe("drave.module", 1, "route", m["id"], True,
                         manifeste=m, module=m["id"], trace=trace)
    except Refus as exc:
        return enveloppe_refus("drave.module", 1, "route", None, exc.vers_dict(),
                               trace=trace, module=None)


def verifier_domaine(module_id: str, format_: str | None = None,
                     action: str | None = None) -> dict:
    """Vérifie qu'un format ou une action appartient au domaine `D` déclaré du module."""
    trace: list[dict] = []
    try:
        if format_ is None and action is None:
            raise Refus("REQUETE_INVALIDE", "format ou action attendu")
        m = next((x for x in charger_modules() if x["id"] == module_id), None)
        if m is None:
            raise Refus("MODULE_INCONNU", f"module inconnu : {module_id!r}")
        if format_ is not None and format_ not in m["domaine"]["formats"]:
            raise Refus("HORS_DOMAINE", f"format {format_!r} hors du domaine de {module_id}")
        if action is not None and action not in m["domaine"]["actions"]:
            raise Refus("HORS_DOMAINE", f"action {action!r} hors du domaine de {module_id}")
        trace.append({"etape": "domaine", "module": module_id,
                      "format": format_, "action": action})
        return enveloppe("drave.module", 1, "domaine", module_id, True,
                         manifeste=m, module=module_id, trace=trace)
    except Refus as exc:
        return enveloppe_refus("drave.module", 1, "domaine", module_id, exc.vers_dict(),
                               trace=trace, module=None)


def substituer(id_a: str, id_b: str) -> dict:
    """Deux modules de même signature et de même contrat (ports + schémas) sont substituables."""
    trace: list[dict] = []
    try:
        modules = {m["id"]: m for m in charger_modules()}
        for mid in (id_a, id_b):
            if not isinstance(mid, str) or mid not in modules:
                raise Refus("MODULE_INCONNU", f"module inconnu : {_court(mid)}")
        a, b = modules[id_a], modules[id_b]
        same_ports = a["ports"] == b["ports"]
        same_schemas = sorted(a["schemas"]) == sorted(b["schemas"])
        if not (same_ports and same_schemas):
            raise Refus("CONTRAT_DIFFERENT",
                        f"{id_a} et {id_b} n'ont pas la même signature/contrat")
        trace.append({"etape": "substitution", "a": id_a, "b": id_b})
        return enveloppe("drave.module", 1, "substituer", id_a, True,
                         manifeste=a, module=id_a, trace=trace, substituable=True)
    except Refus as exc:
        return enveloppe_refus("drave.module", 1, "substituer", id_a, exc.vers_dict(),
                               trace=trace, substituable=False, module=None)


# --------------------------------------------------------------------------- mesure et porte

def mesurer() -> dict:
    modules = charger_modules()
    formats = [f for m in modules for f in m["domaine"]["formats"]]
    actions = [a for m in modules for a in m["domaine"]["actions"]]
    routes_ok = 0
    routes_total = 0
    for fid in formats:
        routes_total += 1
        r = route({"format": fid})
        routes_ok += int(bool(r["ok"] and r["module"]))
    for act in actions:
        routes_total += 1
        r = route({"action": act})
        routes_ok += int(bool(r["ok"] and r["module"]))
    domaines_ok = 0
    for m in modules:
        for fid in m["domaine"]["formats"]:
            r = route({"format": fid, "domaine": m["domaine"]["id"]})
            domaines_ok += int(bool(r["ok"] and r["module"] == m["id"]))
        for act in m["domaine"]["actions"]:
            r = route({"action": act, "domaine": m["domaine"]["id"]})
            domaines_ok += int(bool(r["ok"] and r["module"] == m["id"]))
    hors = {
        "format_hors_domaine": route({"format": "html", "domaine": "presentation.console-texte"}),
        "action_hors_domaine": route({"action": "morpion.jouer", "domaine": "maths"}),
    }
    hors_ok = sum(1 for r in hors.values()
                  if not r["ok"] and r.get("refus", {}).get("code") == "HORS_DOMAINE")
    # substitution : les modules de même contrat (tous les formats entre eux, toutes les actions entre eux)
    formats_ids = [m["id"] for m in modules if m["domaine"]["formats"]]
    actions_ids = [m["id"] for m in modules if m["domaine"]["actions"]]
    subs_ok = subs_total = 0
    for groupe in (formats_ids, actions_ids):
        for i in range(len(groupe)):
            for j in range(i + 1, len(groupe)):
                subs_total += 1
                r = substituer(groupe[i], groupe[j])
                subs_ok += int(bool(r["ok"] and r.get("substituable")))
    diff_ok = 0
    if formats_ids and actions_ids:
        r = substituer(formats_ids[0], actions_ids[0])
        diff_ok = int(not r["ok"] and r.get("refus", {}).get("code") == "CONTRAT_DIFFERENT")
    refus_cas = {
        "module_inconnu": manifeste("inconnu"),
        "requete_cle_inconnue": route({"format": "html", "x": 1}),
        "requete_sans_cible": route({}),
        "action_inconnue": route({"action": "voler.faire"}),
        "regime_inconnu": route({"format": "html", "regime": "magique"}),
        "domaine_hors_format": verifier_domaine("format.html", format_="console-texte"),
        "substitution_inconnue": substituer("format.html", "inconnu"),
    }
    refus = {nom: bool(not r["ok"] and r.get("refus")) for nom, r in refus_cas.items()}
    return {
        "schema": "drave.mesure.modules",
        "version": 1,
        "n_modules": len(modules),
        "n_formats": len(formats),
        "n_actions": len(actions),
        "routes_ok": routes_ok,
        "routes_total": routes_total,
        "domaines_ok": domaines_ok,
        "domaines_total": sum(len(m["domaine"]["formats"]) + len(m["domaine"]["actions"])
                              for m in modules),
        "hors_domaine_ok": hors_ok,
        "hors_domaine_total": len(hors),
        "substituables_ok": subs_ok,
        "substituables_total": subs_total,
        "contrat_different_ok": diff_ok,
        "refus": refus,
    }


def porte() -> int:
    erreurs: list[str] = []
    if len(ids()) != 9:
        erreurs.append(f"9 modules attendus, obtenu {len(ids())}")
    for fid in ("console-texte", "html", "json-rsn", "markdown", "xml", "csv"):
        r = route({"format": fid})
        if not (r["ok"] and r["module"]):
            erreurs.append(f"route format {fid} : {r.get('refus')}")
    for act in ("morpion.jouer", "maths.calculer", "traduction.traduire"):
        r = route({"action": act})
        if not (r["ok"] and r["module"]):
            erreurs.append(f"route action {act} : {r.get('refus')}")
    r = route({"format": "html", "domaine": "presentation.console-texte"})
    if r["ok"] or r.get("refus", {}).get("code") != "HORS_DOMAINE":
        erreurs.append(f"hors domaine attendu : {r}")
    r = substituer("format.console-texte", "format.html")
    if not (r["ok"] and r.get("substituable")):
        erreurs.append(f"substitution format : {r.get('refus')}")
    r = substituer("format.html", "action.morpion")
    if r["ok"] or r.get("refus", {}).get("code") != "CONTRAT_DIFFERENT":
        erreurs.append(f"contrat différent attendu : {r}")
    for appel, code in (
        (lambda: manifeste("inconnu"), "MODULE_INCONNU"),
        (lambda: route({"format": "html", "x": 1}), "REQUETE_INVALIDE"),
        (lambda: route({"action": "voler.faire"}), "MODULE_INCONNU"),
    ):
        r = appel()
        if r["ok"] or r.get("refus", {}).get("code") != code:
            erreurs.append(f"refus {code} : {r.get('refus')}")
    if erreurs:
        for e in erreurs:
            print(f"  ❌ {e}")
        return 1
    print(f"  ✅ porte modules verte : {len(ids())} modules, domaine D, routage et substitution")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--mesure", metavar="JSON", default=None)
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    if a.mesure:
        m = mesurer()
        path = pathlib.Path(a.mesure)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  mesure modules : {m['n_modules']} modules ({m['n_formats']} formats, {m['n_actions']} actions)")
        print(f"  routes {m['routes_ok']}/{m['routes_total']} · domaines {m['domaines_ok']}/{m['domaines_total']}"
              f" · hors domaine {m['hors_domaine_ok']}/{m['hors_domaine_total']}")
        print(f"  substituables {m['substituables_ok']}/{m['substituables_total']}"
              f" · contrat différent {m['contrat_different_ok']}/1"
              f" · refus justes {sum(1 for v in m['refus'].values() if v)}/{len(m['refus'])}")
        print(f"  écrit : {path}")
        return 0
    if a.demo:
        for req in ({"format": "console-texte"}, {"action": "morpion.jouer"},
                    {"format": "html", "domaine": "presentation.html"}):
            r = route(req)
            print(json.dumps({"requete": req, "ok": r["ok"], "module": r.get("module"),
                              "refus": r.get("refus")}, ensure_ascii=False))
        return 0
    print("usage : --porte | --mesure JSON | --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
