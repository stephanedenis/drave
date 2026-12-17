#!/usr/bin/env python3
"""contrats_modules.py — C2 : contrats fermés de modules surface / action / interaction.

Décrit les modules existants (`formats.py`, `actions.py`, `interaction.py`) par des
descripteurs fermés et versionnés, vérifie leur conformité au corpus interlingua et
le lien avec l'objet neutre (`interlingua.py`). Aucun nouveau format, aucune nouvelle
action, aucune logique métier dans les surfaces : les modules existants sont encapsulés.
"""
from __future__ import annotations

import dataclasses
import json
import pathlib
import sys
import time
from dataclasses import dataclass
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import corpus_interlingua as CI  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions import interlingua as IL  # noqa: E402
from tools.interactions.commun import Refus, canon_json  # noqa: E402

SCHEMA_CONTRATS = "drave.contrats.modules"
VERSION_CONTRATS = 1
GENRES = ("surface", "action", "interaction")
SCHEMA_DOCUMENT = {"type": "document",
                   "cles": ["liste", "paragraphes", "titre", "type"]}
CLES_DOCUMENT = frozenset(SCHEMA_DOCUMENT["cles"])
ACTES_DIALOGUE = tuple(I.TYPES_EVENEMENT)
ETATS_INTERACTION = ("ouvert", "clarification", "confirmation", "settled",
                     "interrompu", "epuise")
LIMITES = [
    "pré/postconditions déclaratives (codes) non prouvées formellement",
    "modules existants encapsulés, aucun nouveau format ni nouvelle action",
    "la conformité mesure le corpus à seed fixe (15 docs × 6 formats)",
    "les transitions d'interaction sont déclaratives et couvrent les traces du corpus",
]
INCERTITUDES = [
    "un format plus permissif pourrait rendre un corps identique sans être fidèle au sens",
    "les préconditions/effets ne sont pas exécutés : seule leur déclaration est vérifiée",
    "une trace hors corpus pourrait emprunter une transition non déclarée",
]


@dataclass(frozen=True)
class ModuleSurface:
    id: str = ""
    domaine: str = ""
    schema: Any = None
    version: int = 1
    decoder: Any = None
    encoder: Any = None
    refus: Any = ()


@dataclass(frozen=True)
class ModuleAction:
    id: str = ""
    capacite: str = ""
    action: Any = None
    domaine: str = ""
    params: Any = None
    preconditions: Any = ()
    postconditions: Any = ()
    permissions: Any = ()
    version: int = 1


@dataclass(frozen=True)
class ModuleInteraction:
    id: str = ""
    actes: Any = ()
    etats: Any = ()
    transitions: Any = ()
    version: int = 1


_CHAMPS = {ModuleSurface: ("id", "domaine", "schema", "version", "decoder", "encoder", "refus"),
           ModuleAction: ("id", "capacite", "action", "domaine", "params", "version",
                          "preconditions", "postconditions", "permissions"),
           ModuleInteraction: ("id", "actes", "etats", "transitions", "version")}


def _utf8(v: Any, code: str, msg: str) -> str:
    if not isinstance(v, str) or not v.strip():
        raise Refus(code, msg)
    try:
        v.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise Refus(code, msg + " (UTF-8 invalide)") from exc
    return v


def _champs_ouvre(module: Any, genre: str | None) -> tuple[str, dict]:
    if isinstance(module, dict):
        g = module.get("genre", genre)
        if g not in GENRES:
            raise Refus("MODULE_INVALIDE", f"genre de module inconnu : {g!r}")
        cls = {"surface": ModuleSurface, "action": ModuleAction,
               "interaction": ModuleInteraction}[g]
        attendus = set(_CHAMPS[cls])
        recus = set(module) - {"genre"}
        manquants, inconnus = attendus - recus, recus - attendus
        if manquants:
            raise Refus("MODULE_INVALIDE", f"champ(s) manquant(s) : {sorted(manquants)}")
        if inconnus:
            raise Refus("MODULE_INVALIDE", f"champ(s) inconnu(s) : {sorted(inconnus)}")
        return g, {k: module[k] for k in attendus}
    for cls, g in ((ModuleSurface, "surface"), (ModuleAction, "action"),
                   (ModuleInteraction, "interaction")):
        if isinstance(module, cls):
            if genre is not None and genre != g:
                raise Refus("MODULE_INVALIDE", f"genre attendu {genre!r}, reçu {g!r}")
            return g, {k: getattr(module, k) for k in _CHAMPS[cls]}
    raise Refus("MODULE_INVALIDE", f"descripteur de module attendu, reçu {type(module).__name__}")


def valider_module(module: Any, genre: str | None = None) -> dict:
    """Valide un descripteur fermé ; tout écart est un refus nommé."""
    g, d = _champs_ouvre(module, genre)
    mid = _utf8(d.get("id"), "MODULE_INVALIDE", "id de module requis")
    version = d.get("version")
    if isinstance(version, bool) or not isinstance(version, int) or version != 1:
        raise Refus("VERSION_INVALIDE", f"version de module inconnue : {version!r}")
    domaine = d.get("domaine")
    if g in ("surface", "action"):
        _utf8(domaine, "DOMAINE_INVALIDE", f"domaine vide ou non textuel pour {mid}")
    if g == "surface":
        schema = d.get("schema")
        if (not isinstance(schema, dict) or set(schema) != {"type", "cles"}
                or schema.get("type") != "document"
                or not isinstance(schema.get("cles"), list)
                or set(schema["cles"]) != CLES_DOCUMENT):
            raise Refus("CONTRAT_INVALIDE", f"schéma de document invalide pour {mid}")
        if not callable(d.get("decoder")) or not callable(d.get("encoder")):
            raise Refus("CONTRAT_INVALIDE", f"decoder/encoder non appelables pour {mid}")
        refus = d.get("refus")
        if (not isinstance(refus, (list, tuple)) or not refus
                or any(not isinstance(x, str) or not x for x in refus)
                or "FORMAT_INCONNU" not in refus):
            raise Refus("CONTRAT_INVALIDE", f"refus déclarés invalides pour {mid}")
    elif g == "action":
        cap_id = _utf8(d.get("capacite"), "CONTRAT_INVALIDE", f"capacité requise pour {mid}")
        if cap_id not in A.capacites_ids():
            raise Refus("CONTRAT_INVALIDE", f"capacité inconnue : {cap_id!r}")
        cap = next(c for c in A.charger_capacites() if c["id"] == cap_id)
        action = d.get("action")
        if (not isinstance(action, dict)
                or set(action) != {"domaine", "verbe", "cible", "parametres"}):
            raise Refus("CONTRAT_INVALIDE", f"action neutre invalide pour {mid}")
        if action.get("domaine") != domaine or cap["domaine"] != domaine:
            raise Refus("CONTRAT_INVALIDE", f"domaine d'action incohérent pour {mid}")
        if not isinstance(d.get("params"), dict):
            raise Refus("CONTRAT_INVALIDE", f"schéma de paramètres invalide pour {mid}")
        for cle in ("preconditions", "postconditions"):
            liste = d.get(cle)
            if (not isinstance(liste, (list, tuple)) or not liste
                    or any(not isinstance(x, dict) or not x.get("code") for x in liste)):
                raise Refus("CONTRAT_INVALIDE", f"{cle} déclaratives invalides pour {mid}")
        perms = d.get("permissions")
        if (not isinstance(perms, (list, tuple)) or not perms
                or any(not isinstance(x, str) or not x for x in perms)):
            raise Refus("CONTRAT_INVALIDE", f"permissions invalides pour {mid}")
        try:
            if A.resoudre_capacite(action["verbe"], action["cible"], domaine)["id"] != cap_id:
                raise Refus("CONTRAT_INVALIDE", f"capacité résolue différente pour {mid}")
            A.valide_parametres(cap, action["parametres"])
        except Refus as exc:
            raise Refus("CONTRAT_INVALIDE", f"{mid} : {exc.code} {exc.message}") from exc
    else:
        actes = d.get("actes")
        if (not isinstance(actes, (list, tuple)) or not actes
                or any(not isinstance(x, str) or not x for x in actes)
                or len(set(actes)) != len(actes)
                or set(actes) != set(ACTES_DIALOGUE)):
            raise Refus("CONTRAT_INVALIDE", f"actes de dialogue fermés attendus pour {mid}")
        etats = d.get("etats")
        if (not isinstance(etats, (list, tuple)) or not etats
                or any(not isinstance(x, str) or not x for x in etats)
                or len(set(etats)) != len(etats)):
            raise Refus("CONTRAT_INVALIDE", f"états fermés attendus pour {mid}")
        transitions = d.get("transitions")
        if not isinstance(transitions, (list, tuple)) or not transitions:
            raise Refus("CONTRAT_INVALIDE", f"transitions requises pour {mid}")
        for t in transitions:
            if (not isinstance(t, dict) or set(t) != {"de", "acte", "vers"}
                    or t["acte"] not in actes or t["de"] not in etats
                    or t["vers"] not in etats):
                raise Refus("CONTRAT_INVALIDE", f"transition invalide pour {mid} : {t!r}")
    return {"ok": True, "genre": g, "id": mid, "version": version,
            "domaine": domaine if g in ("surface", "action") else None}


def verifier_contrat(module: Any, genre: str | None = None,
                     id_attendu: str | None = None) -> dict:
    """Vérifie un module ; refuse si son id ne correspond pas à `id_attendu`."""
    res = valider_module(module, genre)
    if id_attendu is not None and res["id"] != id_attendu:
        raise Refus("CONTRAT_INVALIDE",
                    f"id attendu {id_attendu!r}, reçu {res['id']!r}")
    return res


def valider_registre(registre: Any) -> dict:
    """Valide le registre fermé des modules : doublons et incohérences refusés."""
    if not isinstance(registre, dict) or set(registre) != {
            "schema", "version", "surfaces", "actions", "capacites", "interaction"}:
        raise Refus("MODULE_INVALIDE", "registre : clés fermées attendues")
    if registre.get("schema") != SCHEMA_CONTRATS:
        raise Refus("CONTRAT_INVALIDE", "registre : schema inconnu")
    if (isinstance(registre.get("version"), bool) or registre.get("version") != VERSION_CONTRATS):
        raise Refus("VERSION_INVALIDE", "registre : version inconnue")
    for cle in ("surfaces", "actions"):
        if not isinstance(registre.get(cle), list):
            raise Refus("MODULE_INVALIDE", f"registre : {cle} doit être une liste")
    vus: set[str] = set()
    for sm in registre["surfaces"]:
        res = verifier_contrat(sm, "surface")
        if res["id"] in vus:
            raise Refus("MODULE_DUPLIQUE", f"surface dupliquée : {res['id']!r}")
        vus.add(res["id"])
    vus_actions: set[str] = set()
    signatures: set[str] = set()
    capacites_actions: set[str] = set()
    for ma in registre["actions"]:
        res = verifier_contrat(ma, "action")
        if res["id"] in vus_actions:
            raise Refus("MODULE_DUPLIQUE", f"action dupliquée : {res['id']!r}")
        vus_actions.add(res["id"])
        sig = canon_json({"capacite": ma.capacite, "action": ma.action})
        if sig in signatures:
            raise Refus("MODULE_DUPLIQUE", f"action neutre dupliquée : {res['id']!r}")
        signatures.add(sig)
        capacites_actions.add(ma.capacite)
    caps = registre.get("capacites")
    if (not isinstance(caps, list) or not caps
            or any(not isinstance(c, str) or not c for c in caps)
            or len(set(caps)) != len(caps)
            or set(caps) != capacites_actions):
        raise Refus("CONTRAT_INVALIDE", "capacités du registre incohérentes")
    verifier_contrat(registre.get("interaction"), "interaction")
    return {"ok": True, "surfaces": len(registre["surfaces"]),
            "actions": len(registre["actions"]), "capacites": len(caps),
            "interaction": 1}


def _transitions() -> tuple[dict, ...]:
    """Transitions déclaratives du protocole d'interaction (traces du corpus couvertes)."""
    aretes = [
        ("ouvert", "demande", ("ouvert", "clarification", "confirmation", "settled")),
        ("clarification", "choix", ("settled",)),
        ("clarification", "demande", ("clarification", "settled")),
        ("confirmation", "confirmation", ("settled", "ouvert")),
        ("ouvert", "interruption", ("interrompu",)),
        ("clarification", "interruption", ("interrompu",)),
        ("confirmation", "interruption", ("interrompu",)),
        ("interrompu", "interruption", ("interrompu",)),
        ("interrompu", "annulation", ("ouvert",)),
        ("settled", "annulation", ("ouvert",)),
        ("clarification", "annulation", ("ouvert",)),
        ("confirmation", "annulation", ("ouvert",)),
        ("ouvert", "annulation", ("ouvert",)),
    ]
    return tuple({"de": d, "acte": a, "vers": v} for d, a, cibles in aretes for v in cibles)


def registre_modules() -> dict:
    """Construit le registre fermé : 6 surfaces, 12 actions / 3 capacités, 1 interaction."""
    surfaces = []
    for f in F.charger_registre()["formats"]:
        fid = f["id"]

        def _decoder(texte: str, fid: str = fid) -> dict:
            return F.lire(texte, fid)

        def _encoder(corps: dict, fid: str = fid) -> dict:
            return F.rendre(corps, fid)

        surfaces.append(ModuleSurface(
            id=fid, domaine="document", schema=dict(SCHEMA_DOCUMENT),
            version=f["version"], decoder=_decoder, encoder=_encoder,
            refus=tuple(f["refus"])))
    actions = []
    for i, act in enumerate(A._actions_mesure()):
        cap = A.resoudre_capacite(act["verbe"], act["cible"], act["domaine"])
        actions.append(ModuleAction(
            id=f"action-{i:02d}:{cap['id']}", capacite=cap["id"],
            action=dict(act), domaine=cap["domaine"], params=dict(cap["parametres"]),
            preconditions=tuple(cap["preconditions"]),
            postconditions=tuple(cap["effets"]),
            permissions=tuple(cap["permissions"]), version=1))
    interaction = ModuleInteraction(
        id="interaction.session", actes=ACTES_DIALOGUE, etats=ETATS_INTERACTION,
        transitions=_transitions(), version=1)
    registre = {
        "schema": SCHEMA_CONTRATS, "version": VERSION_CONTRATS,
        "surfaces": surfaces, "actions": actions,
        "capacites": sorted({a.capacite for a in actions}),
        "interaction": interaction,
    }
    valider_registre(registre)
    return registre


def vers_objet_neutre(surface: ModuleSurface, texte: str, type_semantique: str = "document",
                      annotations: Any = (), provenance: Any = None) -> dict:
    """Décode une surface via son descripteur et crée l'objet interlingua + projection RSN."""
    verifier_contrat(surface, "surface")
    r = surface.decoder(texte)
    if not r.get("ok"):
        refus = r.get("refus") or {"code": "CONTRAT_INVALIDE", "message": "décodage refusé"}
        raise Refus(refus["code"], refus.get("message", ""))
    obj = IL.creer_objet(type_semantique, r["corps"], annotations,
                         provenance or {"source": f"surface:{surface.id}"}, None, 1)
    return {"objet": obj, "corps_rsn": IL.projeter_rsn(obj), "format": surface.id}


def depuis_objet_neutre(surface: ModuleSurface, corps_rsn: dict) -> str:
    """Déprojette l'objet neutre et ré-encode le corps via le descripteur de surface."""
    verifier_contrat(surface, "surface")
    corps = IL.deprojet_rsn(corps_rsn)["corps"]
    r = surface.encoder(corps)
    if not r.get("ok"):
        refus = r.get("refus") or {"code": "CONTRAT_INVALIDE", "message": "encodage refusé"}
        raise Refus(refus["code"], refus.get("message", ""))
    return r["surface"]


def _negatif(nom: str, attendu: str, fn: Callable[[], Any]) -> dict:
    obtenu = None
    try:
        r = fn()
        if isinstance(r, dict) and r.get("ok") is False and isinstance(r.get("refus"), dict):
            obtenu = r["refus"].get("code")
    except Refus as exc:
        obtenu = exc.code
    return {"nom": nom, "attendu": attendu, "obtenu": obtenu, "refuse": obtenu == attendu}


def _controles_negatifs(reg: dict) -> list[dict]:
    mauvais_json = json.dumps({
        "domaine": "traduction", "verbe": "traduire", "cible": "texte",
        "parametres": {"de": "fr", "vers": "en", "texte": "x", "mode": "bad"}},
        ensure_ascii=False)
    return [
        _negatif("format_inconnu", "FORMAT_INCONNU",
                 lambda: F.lire("{}", "format-inexistant")),
        _negatif("action_inconnue", "ACTION_INCONNUE",
                 lambda: A.interpreter("inventer chose", "commande-console")),
        _negatif("params_invalides", "PARAMETRE_INVALIDE",
                 lambda: A.interpreter(mauvais_json, "requete-http")),
        _negatif("double_module", "MODULE_DUPLIQUE",
                 lambda: valider_registre({**reg,
                                           "surfaces": reg["surfaces"] + [reg["surfaces"][0]]})),
        _negatif("version_invalide", "VERSION_INVALIDE",
                 lambda: valider_module(dataclasses.replace(reg["surfaces"][0], version=2))),
        _negatif("surface_non_utf8", "FORMAT_ILLISIBLE",
                 lambda: F.lire("\ud800", "json-rsn")),
        _negatif("surface_alteree", "FORMAT_ILLISIBLE",
                 lambda: F.lire("<h1>titre</h1><script>x</script>", "html")),
        _negatif("acte_dialogue_inconnu", "EVENEMENT_INCONNU",
                 lambda: I.Session().evenement({"type": "acte-inconnu"})),
        _negatif("domaine_vide", "DOMAINE_INVALIDE",
                 lambda: valider_module(dataclasses.replace(reg["surfaces"][0], domaine=""))),
        _negatif("champ_manquant", "MODULE_INVALIDE",
                 lambda: valider_module({"genre": "surface", "id": "x"})),
        _negatif("contrat_invalide", "CONTRAT_INVALIDE",
                 lambda: valider_module(dataclasses.replace(reg["surfaces"][0],
                                                            decoder="pas-appelable"))),
    ]


def conformite() -> dict:
    """Vérifie contrats, allers-retours, actions multi-surfaces, interaction et interlingua."""
    reg = registre_modules()
    validation = valider_registre(reg)
    docs = CI.corpus_semantique(15, seed=0)["documents"]

    par_format: dict[str, dict] = {}
    for sm in reg["surfaces"]:
        fid = sm.id
        for d in docs:
            surf = d["surfaces"][fid]
            dec = sm.decoder(surf)
            enc = sm.encoder(d["corps"])
            rdec = sm.decoder(enc["surface"]) if enc.get("ok") else {"ok": False}
            fidele = bool(dec.get("ok") and dec.get("corps") == d["corps"]
                          and enc.get("ok") and rdec.get("ok")
                          and rdec.get("corps") == d["corps"])
            par_format.setdefault(fid, {"documents": 0, "controles": 0, "fideles": 0})
            par_format[fid]["documents"] += 1
            par_format[fid]["controles"] += 1
            if fidele:
                par_format[fid]["fideles"] += 1
        fmt = par_format[fid]
        fmt["fidelite"] = fmt["fideles"] / fmt["controles"] if fmt["controles"] else 0.0
        fmt["ok"] = fmt["fideles"] == fmt["controles"]
    n_surfaces_controles = sum(v["controles"] for v in par_format.values())
    n_surfaces_fideles = sum(v["fideles"] for v in par_format.values())
    surfaces = {
        "n": len(reg["surfaces"]), "documents": len(docs),
        "controles": n_surfaces_controles, "fideles": n_surfaces_fideles,
        "fidelite": n_surfaces_fideles / n_surfaces_controles if n_surfaces_controles else 0.0,
        "par_format": par_format,
        "ok": all(v["ok"] for v in par_format.values()),
    }

    caps = {c["id"]: c for c in A.charger_capacites()}
    actions_ok = 0
    actions_controles = 0
    for ma in reg["actions"]:
        surfaces_action = A._surfaces(ma.action)
        resultats = {}
        for fid in A.FORMATS_ACTION:
            actions_controles += 1
            resultats[fid] = A.interpreter(surfaces_action[fid], fid)
        tous_ok = all(r.get("ok") for r in resultats.values())
        meme_corps = tous_ok and all(
            r["corps"] == resultats[A.FORMATS_ACTION[0]]["corps"]
            for r in resultats.values())
        meme_cap = tous_ok and all(r.get("capacite") == ma.capacite
                                   for r in resultats.values())
        params = resultats[A.FORMATS_ACTION[0]].get("corps", {}).get("parametres")
        try:
            normalises = A.valide_parametres(caps[ma.capacite], params)
            params_ok = normalises == ma.action["parametres"]
        except Refus:
            params_ok = False
        if tous_ok and meme_corps and meme_cap and params_ok:
            actions_ok += 1
    actions = {
        "n": len(reg["actions"]), "capacites": len(reg["capacites"]),
        "controles": actions_controles, "conformes": actions_ok,
        "ok": actions_ok == len(reg["actions"]),
    }

    mi = reg["interaction"]
    traces = CI.traces_interaction(5)
    details_traces = []
    for t in traces["traces"]:
        actes_ok = all(e.get("type") in mi.actes for e in t["evenements"])
        etat_ok = t.get("statut_final") in mi.etats
        rejeu_ok = bool(t["rejeu_identique"] and t["rejeu_altere_different"])
        details_traces.append({"id": t["id"], "ok": actes_ok and etat_ok and rejeu_ok})
    interaction = {
        "n": 1, "actes": len(mi.actes), "etats": len(mi.etats),
        "transitions": len(mi.transitions),
        "traces": len(details_traces),
        "rejouables": sum(1 for x in details_traces if x["ok"]),
        "actes_fermes": set(mi.actes) == set(ACTES_DIALOGUE),
        "ok": all(x["ok"] for x in details_traces),
        "details": details_traces,
    }

    il_ok = 0
    d0 = docs[0]
    for sm in reg["surfaces"]:
        annotations = [{"role": "titre", "valeur": d0["corps"]["titre"],
                        "source": "contrats", "confiance": 1.0}]
        r = vers_objet_neutre(sm, d0["surfaces"][sm.id], annotations=annotations,
                              provenance={"source": "contrats"})
        obj = IL.valider_objet(r["objet"])
        deproj = IL.deprojet_rsn(r["corps_rsn"])
        s2 = depuis_objet_neutre(sm, r["corps_rsn"])
        dec2 = sm.decoder(s2)
        if (IL.equivalents(obj, deproj) and dec2.get("ok")
                and dec2.get("corps") == d0["corps"]):
            il_ok += 1
    interlingua = {"formats": len(reg["surfaces"]), "controles": len(reg["surfaces"]),
                   "conformes": il_ok, "ok": il_ok == len(reg["surfaces"])}

    negatifs = _controles_negatifs(reg)
    refuses = sum(1 for x in negatifs if x["refuse"])
    neg_summary = {"n": len(negatifs), "attendus": len(negatifs), "refuses": refuses,
                   "taux": refuses / len(negatifs) if negatifs else 0.0,
                   "ok": refuses == len(negatifs), "details": negatifs}

    total = (n_surfaces_controles + actions_controles + len(details_traces)
             + interlingua["controles"] + len(negatifs))
    return {
        "schema": "drave.contrats.conformite", "version": 1,
        "registre": validation,
        "modules": {"surfaces": len(reg["surfaces"]), "actions": len(reg["actions"]),
                    "capacites": len(reg["capacites"]), "interaction": 1},
        "surfaces": surfaces, "actions": actions, "interaction": interaction,
        "interlingua": interlingua, "negatifs": neg_summary,
        "controles": total,
        "ok": bool(surfaces["ok"] and actions["ok"] and interaction["ok"]
                   and interlingua["ok"] and neg_summary["ok"]),
    }


def json_strict(valeur: Any) -> str:
    """JSON strict trié, sans NaN/Infinity."""
    return json.dumps(valeur, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)


def mesurer() -> dict:
    """Mesure la conformité et son temps d'exécution."""
    t0 = time.perf_counter()
    c = conformite()
    return {**c, "temps_s": round(time.perf_counter() - t0, 4),
            "contrat": {
                "module": "tools/interactions/contrats_modules.py",
                "descripteurs": ["ModuleSurface", "ModuleAction", "ModuleInteraction"],
                "schemas": [SCHEMA_CONTRATS, "drave.contrats.conformite"],
                "refus": ["MODULE_INVALIDE", "MODULE_DUPLIQUE", "DOMAINE_INVALIDE",
                          "CONTRAT_INVALIDE", "VERSION_INVALIDE"],
                "lien_interlingua": ["vers_objet_neutre", "depuis_objet_neutre"],
            },
            "limites": list(LIMITES), "incertitudes": list(INCERTITUDES)}


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    out = args[args.index("--json") + 1] if "--json" in args else None
    m = mesurer()
    texte = json_strict(m)
    if out:
        pathlib.Path(out).write_text(texte + "\n", encoding="utf-8")
    print(texte)
    return 0 if m["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
