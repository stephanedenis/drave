#!/usr/bin/env python3
"""actions.py — I02 : `RSN-action`, registre de capacités et codecs d'action.

Une action est une **opération typée** : un corps `{domaine, nature, verbe, cible, parametres}`
(sans flottant), plus l'enveloppe de sa **capacité** (préconditions, effets, permissions,
confirmation, idempotence, annulation, statut, trace). Trois surfaces pilotes : commande
console, requête HTTP, événement UI. Le contrat est dans
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.2 et la
fiche [`I02-actions.md`](../../docs/pilotage/backlog/I02-actions.md).

Usage :
  python3 -m tools.interactions.actions --porte
  python3 -m tools.interactions.actions --mesure reports/i02-actions.json
  python3 -m tools.interactions.actions --demo
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import shlex
import sys
import unicodedata
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus, valide_annotation, valide_corps,
)

CAPACITES_PATH = pathlib.Path(__file__).resolve().with_name("capacites.json")
FORMATS_ACTION = ("commande-console", "requete-http", "evenement-ui")
CLES_CAPACITE = {"id", "domaine", "verbe", "synonymes", "cible", "parametres",
                 "preconditions", "effets", "permissions", "confirmation",
                 "idempotente", "annulable"}
CLES_HTTP = {"domaine", "verbe", "cible", "parametres"}
CLES_UI = {"evenement", "domaine", "verbe", "cible", "parametres"}


def _norm(s: str) -> str:
    t = unicodedata.normalize("NFKD", str(s or ""))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return t.strip()


_CAPACITES: dict | None = None


def charger_capacites() -> list[dict]:
    """Charge le registre fermé des capacités ; clé ou capacité invalide → refus nommé."""
    global _CAPACITES
    if _CAPACITES is not None:
        return _CAPACITES
    try:
        data = json.loads(CAPACITES_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise Refus("CAPACITE_ABSENTE", f"registre des capacités illisible : {exc}") from exc
    if not isinstance(data, dict) or set(data) != {"schema", "version", "capacites"}:
        raise Refus("CAPACITE_ABSENTE", "registre des capacités : clés fermées attendues")
    if data.get("schema") != "drave.capacites" or data.get("version") != 1:
        raise Refus("CAPACITE_ABSENTE", "registre des capacités : schema/version inconnus")
    if not isinstance(data["capacites"], list):
        raise Refus("CAPACITE_ABSENTE", "registre des capacités : capacites doit être une liste")
    vus: set[str] = set()
    for cap in data["capacites"]:
        if not isinstance(cap, dict) or set(cap) != CLES_CAPACITE:
            raise Refus("CAPACITE_ABSENTE", "capacité : clés fermées attendues")
        if not isinstance(cap["id"], str) or cap["id"] in vus:
            raise Refus("CAPACITE_ABSENTE", f"capacité dupliquée ou invalide : {cap.get('id')!r}")
        vus.add(cap["id"])
        try:
            re.compile(cap["cible"])
        except re.error as exc:
            raise Refus("CAPACITE_ABSENTE", f"motif de cible invalide pour {cap['id']}") from exc
        if not isinstance(cap["parametres"], dict):
            raise Refus("CAPACITE_ABSENTE", f"paramètres non objet pour {cap['id']}")
    _CAPACITES = data["capacites"]
    return _CAPACITES


def capacites_ids() -> list[str]:
    return [c["id"] for c in charger_capacites()]


def resoudre_capacite(verbe: str, cible: str, domaine: str | None = None) -> dict:
    """Résout le verbe et la cible vers une capacité ; refuse l'inconnu et l'ambigu."""
    v = _norm(verbe)
    candidats = []
    for cap in charger_capacites():
        if domaine is not None and cap["domaine"] != domaine:
            continue
        verbes = {_norm(cap["verbe"])} | {_norm(x) for x in cap["synonymes"]}
        if v in verbes:
            candidats.append(cap)
    if not candidats:
        raise Refus("ACTION_INCONNUE", f"verbe inconnu : {verbe!r}")
    if len(candidats) > 1:
        candidats = [c for c in candidats if re.fullmatch(c["cible"], cible)]
        if not candidats:
            raise Refus("CIBLE_INVALIDE", f"aucune capacité ne correspond à la cible {cible!r}")
        if len(candidats) > 1:
            raise Refus("ACTION_AMBIGUE",
                        f"plusieurs capacités pour {verbe!r} / {cible!r} : "
                        + ", ".join(c["id"] for c in candidats))
    cap = candidats[0]
    if not re.fullmatch(cap["cible"], cible):
        raise Refus("CIBLE_INVALIDE",
                    f"cible {cible!r} invalide pour {cap['id']} (motif {cap['cible']})")
    return cap


def valide_parametres(cap: dict, params: Any) -> dict:
    """Valide et normalise les paramètres selon le schéma de la capacité."""
    if params is None:
        params = {}
    if not isinstance(params, dict):
        raise Refus("PARAMETRE_INVALIDE", "parametres doit être un objet")
    declares = cap.get("parametres") or {}
    for cle in params:
        if cle not in declares:
            raise Refus("PARAMETRE_INCONNU",
                        f"paramètre inconnu pour {cap['id']} : {cle!r}")
    sortie: dict[str, Any] = {}
    for cle, schema in declares.items():
        if cle not in params:
            if schema.get("required"):
                raise Refus("PARAMETRE_MANQUANT",
                            f"paramètre manquant pour {cap['id']} : {cle!r}")
            continue
        valeur = params[cle]
        typ = schema.get("type", "str")
        if typ == "int":
            if isinstance(valeur, bool):
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être un entier")
            try:
                valeur = int(valeur) if isinstance(valeur, (int, str)) else None
            except (TypeError, ValueError) as exc:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être un entier") from exc
            if valeur is None:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être un entier")
            if "min" in schema and valeur < schema["min"]:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} < {schema['min']}")
            if "max" in schema and valeur > schema["max"]:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} > {schema['max']}")
        elif typ == "bool":
            if isinstance(valeur, bool):
                pass
            elif str(valeur).strip().lower() in ("true", "1", "oui"):
                valeur = True
            elif str(valeur).strip().lower() in ("false", "0", "non"):
                valeur = False
            else:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être un booléen")
        else:
            if not isinstance(valeur, str):
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être une chaîne")
        if "enum" in schema and valeur not in schema["enum"]:
            raise Refus("PARAMETRE_INVALIDE",
                        f"{cle} hors vocabulaire {schema['enum']} : {valeur!r}")
        sortie[cle] = valeur
    return sortie


def identifiant(corps: dict) -> str:
    """L'id stable d'une action : sha256 du corps canonique (assert idempotent)."""
    return empreinte(corps)


# --------------------------------------------------------------------------- codecs de surface

def _codec_console(surface: str) -> tuple[str, str, dict, str | None]:
    try:
        try:
            jetons = shlex.split(surface)
        except ValueError as exc:
            raise Refus("FORMAT_ILLISIBLE", f"surface console illisible : {exc}") from exc
    except ValueError as exc:
        raise Refus("FORMAT_ILLISIBLE", f"commande console illisible : {exc}") from exc
    if len(jetons) < 2:
        raise Refus("FORMAT_ILLISIBLE", "commande console : verbe et cible attendus")
    verbe, cible = jetons[0], jetons[1]
    params: dict[str, Any] = {}
    for jeton in jetons[2:]:
        if "=" not in jeton:
            raise Refus("FORMAT_ILLISIBLE", f"paramètre console sans '=' : {jeton!r}")
        cle, valeur = jeton.split("=", 1)
        if not cle:
            raise Refus("FORMAT_ILLISIBLE", "paramètre console à clé vide")
        if cle in params:
            raise Refus("PARAMETRE_INVALIDE", f"paramètre dupliqué : {cle!r}")
        params[cle] = valeur
    return verbe, cible, params, None


def _json_objet(surface: str) -> dict:
    try:
        obj = json.loads(surface)
    except (json.JSONDecodeError, ValueError) as exc:
        raise Refus("FORMAT_ILLISIBLE", f"JSON invalide : {getattr(exc, 'msg', str(exc))}") from exc
    if not isinstance(obj, dict):
        raise Refus("FORMAT_ILLISIBLE", "surface d'action : objet JSON attendu")
    return obj


def _codec_http(surface: str) -> tuple[str, str, dict, str | None]:
    obj = _json_objet(surface)
    inconnues = set(obj) - CLES_HTTP
    if inconnues:
        raise Refus("FORMAT_ILLISIBLE", f"clé(s) HTTP inconnue(s) : {sorted(inconnues)}")
    if "verbe" not in obj or "cible" not in obj:
        raise Refus("FORMAT_ILLISIBLE", "requête HTTP : verbe et cible requis")
    if not isinstance(obj["verbe"], str) or not isinstance(obj["cible"], str):
        raise Refus("FORMAT_ILLISIBLE", "requête HTTP : verbe et cible doivent être des chaînes")
    domaine = obj.get("domaine")
    if domaine is not None and not isinstance(domaine, str):
        raise Refus("FORMAT_ILLISIBLE", "requête HTTP : domaine doit être une chaîne")
    params = obj.get("parametres") or {}
    return obj["verbe"], obj["cible"], params, domaine


def _codec_ui(surface: str) -> tuple[str, str, dict, str | None]:
    obj = _json_objet(surface)
    inconnues = set(obj) - CLES_UI
    if inconnues:
        raise Refus("FORMAT_ILLISIBLE", f"clé(s) UI inconnue(s) : {sorted(inconnues)}")
    if obj.get("evenement") != "action":
        raise Refus("FORMAT_ILLISIBLE", "événement UI : type 'action' attendu")
    if "verbe" not in obj or "cible" not in obj:
        raise Refus("FORMAT_ILLISIBLE", "événement UI : verbe et cible requis")
    if not isinstance(obj["verbe"], str) or not isinstance(obj["cible"], str):
        raise Refus("FORMAT_ILLISIBLE", "événement UI : verbe et cible doivent être des chaînes")
    domaine = obj.get("domaine")
    if domaine is not None and not isinstance(domaine, str):
        raise Refus("FORMAT_ILLISIBLE", "événement UI : domaine doit être une chaîne")
    params = obj.get("parametres") or {}
    if not isinstance(params, dict):
        raise Refus("PARAMETRE_INVALIDE", "parametres doit être un objet")
    return obj["verbe"], obj["cible"], params, domaine


_CODECS = {
    "commande-console": _codec_console,
    "requete-http": _codec_http,
    "evenement-ui": _codec_ui,
}


# --------------------------------------------------------------------------- API publique

def _octets(texte: str) -> int:
    try:
        return len(texte.encode("utf-8"))
    except UnicodeEncodeError:
        return len(texte.encode("utf-8", "replace"))


def interpreter(surface: str, format_id: str, domaine: str | None = None) -> dict:
    """Interprète une surface d'action → action RSN + enveloppe de capacité, ou refus nommé."""
    format_aff = format_id if isinstance(format_id, str) else None
    if not isinstance(surface, str):
        return enveloppe_refus("drave.action", 1, "interpreter", format_aff,
                               Refus("FORMAT_ILLISIBLE", "surface non textuelle").vers_dict())
    trace: list[dict] = []
    try:
        if not isinstance(format_id, str):
            raise Refus("FORMAT_ACTION_INCONNU",
                        f"format d'action non textuel ({type(format_id).__name__})")
        if format_id not in _CODECS:
            raise Refus("FORMAT_ACTION_INCONNU", f"format d'action inconnu : {format_id!r}")
        verbe, cible, params, dom_surface = _CODECS[format_id](surface)
        trace.append({"etape": "codec", "format": format_id})
        cap = resoudre_capacite(verbe, cible, domaine or dom_surface)
        trace.append({"etape": "capacite", "id": cap["id"]})
        params_valides = valide_parametres(cap, params)
        corps = {"domaine": cap["domaine"], "nature": "action", "verbe": cap["verbe"],
                 "cible": cible, "parametres": params_valides}
        valide_corps(corps)
        annotation = {"format": format_id, "source": "codec-action", "confiance": 1.0,
                      "langue": "und", "surface_sha256": empreinte({"surface": surface})}
        valide_annotation(annotation)
        return enveloppe("drave.action", 1, "interpreter", format_id, True,
                         corps=corps, annotation=annotation, empreinte_=identifiant(corps),
                         surface=surface, trace=trace,
                         cout={"octets": _octets(surface)},
                         capacite=cap["id"], statut="hypothese",
                         preconditions=list(cap["preconditions"]),
                         effets=list(cap["effets"]), permissions=list(cap["permissions"]),
                         confirmation=bool(cap["confirmation"]),
                         idempotente=bool(cap["idempotente"]),
                         annulable=bool(cap["annulable"]))
    except Refus as exc:
        return enveloppe_refus("drave.action", 1, "interpreter", format_aff, exc.vers_dict(),
                               trace=trace, cout={"octets": _octets(surface)})


def assserer(corps: dict) -> str:
    """L'assert idempotent d'une action : même corps canonique → même identifiant."""
    valide_corps(corps)
    return identifiant(corps)


def detecte(surface: str) -> dict:
    """Détecte un format d'action de surface (commande console ou JSON)."""
    if not isinstance(surface, str):
        return enveloppe_refus("drave.action", 1, "detecte", None,
                               Refus("FORMAT_ILLISIBLE", "surface non textuelle").vers_dict())
    t = surface.lstrip()
    candidats = []
    if t.startswith("{"):
        candidats.append({"format": "requete-http", "confiance": 0.6})
        candidats.append({"format": "evenement-ui", "confiance": 0.5})
    else:
        try:
            jetons = shlex.split(surface)
        except ValueError:
            return enveloppe_refus("drave.action", 1, "detecte", None,
                                   Refus("FORMAT_ILLISIBLE",
                                         "surface console illisible").vers_dict())
        if jetons[:1]:
            candidats.append({"format": "commande-console", "confiance": 0.8})
    if not candidats:
        return enveloppe_refus("drave.action", 1, "detecte", None,
                               Refus("FORMAT_ACTION_INCONNU", "aucun format d'action reconnu").vers_dict())
    return enveloppe("drave.action", 1, "detecte", candidats[0]["format"], True,
                     candidats=candidats,
                     trace=[{"etape": "detecte", "candidats": len(candidats)}])


# --------------------------------------------------------------------------- mesure et porte

def _actions_mesure() -> list[dict]:
    """12 actions déterministes : 4 morpion, 4 maths, 4 traduction."""
    return [
        {"domaine": "morpion", "verbe": "jouer", "cible": "case:0", "parametres": {}},
        {"domaine": "morpion", "verbe": "jouer", "cible": "case:4", "parametres": {}},
        {"domaine": "morpion", "verbe": "placer", "cible": "case:8", "parametres": {}},
        {"domaine": "morpion", "verbe": "play", "cible": "case:2", "parametres": {}},
        {"domaine": "maths", "verbe": "calculer", "cible": "formule:1/3+1/6", "parametres": {}},
        {"domaine": "maths", "verbe": "calculer", "cible": "formule:2^3", "parametres": {}},
        {"domaine": "maths", "verbe": "evaluer", "cible": "formule:2^2+3*2", "parametres": {}},
        {"domaine": "maths", "verbe": "compute", "cible": "formule:\\sqrt{144}", "parametres": {}},
        {"domaine": "traduction", "verbe": "traduire", "cible": "texte",
         "parametres": {"de": "fr", "vers": "en", "texte": "Le chat dort."}},
        {"domaine": "traduction", "verbe": "traduire", "cible": "texte",
         "parametres": {"de": "en", "vers": "fr", "texte": "The cat sleeps."}},
        {"domaine": "traduction", "verbe": "translate", "cible": "texte",
         "parametres": {"de": "fr", "vers": "de", "texte": "Le chat dort.", "mode": "auto"}},
        {"domaine": "traduction", "verbe": "traduire", "cible": "texte",
         "parametres": {"de": "fr", "vers": "en", "texte": "Bonjour.", "mode": "natif"}},
    ]


def _surfaces(action: dict) -> dict[str, str]:
    ordre = ["texte", "de", "vers", "mode"]
    jetons = []
    for k in ordre:
        if k in action["parametres"]:
            v = action["parametres"][k]
            jetons.append(f"{k}={shlex.quote(str(v))}")
    console = f"{action['verbe']} {shlex.quote(action['cible'])}" + (" " + " ".join(jetons) if jetons else "")
    http = json.dumps({"domaine": action["domaine"], "verbe": action["verbe"],
                       "cible": action["cible"], "parametres": action["parametres"]},
                      ensure_ascii=False, sort_keys=True)
    ui = json.dumps({"evenement": "action", "domaine": action["domaine"],
                     "verbe": action["verbe"], "cible": action["cible"],
                     "parametres": action["parametres"]}, ensure_ascii=False, sort_keys=True)
    return {"commande-console": console, "requete-http": http, "evenement-ui": ui}


def mesurer() -> dict:
    actions = _actions_mesure()
    par_action, total, ok, parite, idem = [], 0, 0, 0, 0
    for act in actions:
        surfaces = _surfaces(act)
        emps, ids = [], []
        for fid, surface in surfaces.items():
            r = interpreter(surface, fid)
            total += 1
            if r["ok"]:
                ok += 1
                emps.append(r["empreinte"])
                r2 = interpreter(surface, fid)
                if r2["ok"] and r2["empreinte"] == r["empreinte"]:
                    idem += 1
                ids.append(identifiant(r["corps"]))
            else:
                emps.append(None)
        if emps and all(e == emps[0] for e in emps) and all(e is not None for e in emps):
            parite += 1
        par_action.append({"empreinte": emps[0] if emps else None, "formats": len(surfaces)})
    refus_cas = {
        "verbe_inconnu": ("voler case:0", "commande-console", "ACTION_INCONNUE"),
        "cible_invalide": ("jouer case:9", "commande-console", "CIBLE_INVALIDE"),
        "parametre_manquant": ("traduire texte de=fr vers=en", "commande-console", "PARAMETRE_MANQUANT"),
        "parametre_invalide": ("traduire texte de=fr vers=en texte=x mode=magique",
                               "commande-console", "PARAMETRE_INVALIDE"),
        "parametre_inconnu": ("jouer case:4 foo=1", "commande-console", "PARAMETRE_INCONNU"),
        "format_inconnu": ("jouer case:4", "inconnu", "FORMAT_ACTION_INCONNU"),
        "format_illisible": ("{", "requete-http", "FORMAT_ILLISIBLE"),
        "cle_inconnue": ('{"verbe":"jouer","cible":"case:4","x":1}', "requete-http", "FORMAT_ILLISIBLE"),
    }
    refus = {}
    for nom, (surface, fid, attendu) in refus_cas.items():
        r = interpreter(surface, fid)
        refus[nom] = bool(not r["ok"] and r.get("refus", {}).get("code") == attendu)
    return {
        "schema": "drave.mesure.actions",
        "version": 1,
        "capacites": len(charger_capacites()),
        "formats": list(FORMATS_ACTION),
        "n_actions": len(actions),
        "interpretations": total,
        "interpretations_ok": ok,
        "parite_actions": parite,
        "idempotence": idem,
        "refus": refus,
        "empreintes_uniques": len({p["empreinte"] for p in par_action if p["empreinte"]}),
    }


def porte() -> int:
    erreurs: list[str] = []
    for fid, surface in (
        ("commande-console", "jouer case:4"),
        ("requete-http", '{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}'),
        ("evenement-ui", '{"evenement":"action","domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}'),
    ):
        r = interpreter(surface, fid)
        if not r["ok"] or r["empreinte"] != empreinte(r["corps"]):
            erreurs.append(f"action simple {fid} : {r.get('refus')}")
    # même action par trois surfaces → même empreinte
    surfaces = _surfaces(_actions_mesure()[0])
    emps = {interpreter(s, f).get("empreinte") for f, s in surfaces.items()}
    if len(emps) != 1 or None in emps:
        erreurs.append(f"parité des surfaces : {emps}")
    # synonyme → même corps canonique
    r1 = interpreter("jouer case:4", "commande-console")
    r2 = interpreter("play case:4", "commande-console")
    if not (r1["ok"] and r2["ok"] and r1["empreinte"] == r2["empreinte"]):
        erreurs.append("synonyme play/jouer : corps différents")
    cas = [
        ("verbe inconnu", "voler case:0", "commande-console", "ACTION_INCONNUE"),
        ("cible invalide", "jouer case:9", "commande-console", "CIBLE_INVALIDE"),
        ("paramètre manquant", "traduire texte de=fr vers=en", "commande-console", "PARAMETRE_MANQUANT"),
        ("paramètre invalide", "traduire texte de=fr vers=en texte=x mode=magique",
         "commande-console", "PARAMETRE_INVALIDE"),
        ("format inconnu", "jouer case:4", "inconnu", "FORMAT_ACTION_INCONNU"),
        ("clé inconnue", '{"verbe":"jouer","cible":"case:4","x":1}', "requete-http", "FORMAT_ILLISIBLE"),
    ]
    for nom, surface, fid, attendu in cas:
        r = interpreter(surface, fid)
        if r["ok"] or r.get("refus", {}).get("code") != attendu:
            erreurs.append(f"refus {nom} : attendu {attendu}, obtenu {r.get('refus')}")
    if erreurs:
        for e in erreurs:
            print(f"  ❌ {e}")
        return 1
    print(f"  ✅ porte action verte : {len(charger_capacites())} capacités, "
          f"{len(FORMATS_ACTION)} surfaces, parité et refus nommés")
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
        print(f"  mesure actions : {m['n_actions']} actions × {len(m['formats'])} surfaces = "
              f"{m['interpretations']} interprétations")
        print(f"  ok {m['interpretations_ok']}/{m['interpretations']} · parité {m['parite_actions']}/{m['n_actions']}"
              f" · idempotence {m['idempotence']}/{m['interpretations']}")
        print(f"  refus justes {sum(1 for v in m['refus'].values() if v)}/{len(m['refus'])}"
              f" · empreintes uniques {m['empreintes_uniques']}/{m['n_actions']}")
        print(f"  écrit : {path}")
        return 0
    if a.demo:
        for fid, surface in (
            ("commande-console", "jouer case:4"),
            ("requete-http", '{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}'),
            ("evenement-ui", '{"evenement":"action","domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}'),
        ):
            r = interpreter(surface, fid)
            print(f"--- {fid} --- ok={r['ok']} empreinte={r['empreinte']} capacite={r.get('capacite')}")
        return 0
    print("usage : --porte | --mesure JSON | --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
