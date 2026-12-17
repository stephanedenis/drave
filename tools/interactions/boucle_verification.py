#!/usr/bin/env python3
"""boucle_verification.py — Chantier 6 : proposer → qualifier → exécuter → auditer → rejouer.

Formalise la barrière de sûreté : une proposition (symbolique ou « modèle natif » factice)
n'est **jamais** exécutée sans qualification acceptée, scellée par un jeton/empreinte de
qualification. Toute modification après qualification, toute proposition non qualifiée ou
refusée est rejetée par un refus nommé (`NON_QUALIFIEE`, `JETON_INVALIDE`,
`PROPOSITION_MODIFIEE`, `ACTION_INCONNUE`, `PARAMS_INVALIDE`, `HORS_DOMAINE`,
`PERMISSION_REFUSEE`, `PROPOSITION_INVALIDE`, `CONFIANCE_INSUFFISANTE`). L'exécution passe
par `Executeur` (I04) ; l'audit est une liste d'événements rejouables et empreintée.

Usage :
  python3 -m tools.interactions.boucle_verification --porte
  python3 -m tools.interactions.boucle_verification --mesure reports/interlingua-verification.json
  python3 -m tools.interactions.boucle_verification --demo
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import pathlib
import sys
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.cas_usage import morpion as MO  # noqa: E402
from tools.interactions import actions as A  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402
from tools.interactions.commun import (  # noqa: E402
    Refus, enveloppe, enveloppe_refus, valide_corps,
)

SURFACES = {"console": "commande-console", "api_http": "requete-http", "ui": "evenement-ui"}
FORMAT_VERS_SURFACE = {v: k for k, v in SURFACES.items()}


def client_faux(texte: str, de: str, vers: str) -> dict:
    """Client de traduction déterministe, sans réseau (même forme que la mesure I04)."""
    return {"texte": f"[{de}>{vers}] {texte}", "modele": {"nom": "faux", "version": "1"}}


CLIENTS = {"client_faux": client_faux}


def _canon_ann(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha(obj: Any) -> str:
    return hashlib.sha256(_canon_ann(obj).encode("utf-8")).hexdigest()


def _json_safe(v: Any) -> Any:
    try:
        return json.loads(json.dumps(v, ensure_ascii=False, sort_keys=True))
    except (TypeError, ValueError):
        return {"__non_serialisable__": type(v).__name__, "repr": repr(v)[:200]}


def _empreinte_proposition(prop: dict) -> str:
    return _sha({k: v for k, v in prop.items() if k != "empreinte"})


def _empreinte_qualification(v: dict) -> str:
    champs = {k: v.get(k) for k in (
        "schema", "version", "operation", "ok", "acceptee", "refus", "jeton",
        "proposition_empreinte", "proposition_source_empreinte", "confiance",
        "capacite", "domaine", "permissions_requises", "permissions_fournies",
        "seuil_confiance", "trace")}
    return _sha(_json_safe(champs))


def _format_canonique(format_id: Any) -> Any:
    if isinstance(format_id, str) and format_id in SURFACES:
        return SURFACES[format_id]
    return format_id


def _surface_label(format_id: Any) -> Any:
    if isinstance(format_id, str):
        if format_id in SURFACES:
            return format_id
        if format_id in FORMAT_VERS_SURFACE:
            return FORMAT_VERS_SURFACE[format_id]
    return None if format_id is None else str(format_id)


def _code_refus(r: Any) -> str | None:
    if not isinstance(r, dict):
        return None
    refus = r.get("refus")
    return refus.get("code") if isinstance(refus, dict) else None


def _sanitize_contexte(ctx: Any) -> Any:
    if not isinstance(ctx, dict):
        return _json_safe(ctx)
    out = {}
    for k, v in ctx.items():
        if k == "client" and callable(v):
            out[k] = {"__callable__": getattr(v, "__name__", "client")}
        else:
            out[k] = _json_safe(v)
    return out


def _restore_contexte(ctx: Any) -> Any:
    if not isinstance(ctx, dict):
        return ctx
    out = {}
    for k, v in ctx.items():
        if k == "client" and isinstance(v, dict) and "__callable__" in v:
            fn = CLIENTS.get(v.get("__callable__"))
            if fn is not None:
                out[k] = fn
        else:
            out[k] = copy.deepcopy(v)
    return out


def _resume_proposition(p: dict) -> dict:
    return {"ok": bool(p.get("ok")), "empreinte": p.get("empreinte"),
            "capacite": p.get("capacite"), "surface": p.get("surface"),
            "format": p.get("format"), "domaine": p.get("domaine"),
            "confiance": p.get("confiance"), "refus": _code_refus(p),
            "abstention": bool(p.get("abstention", False))}


def _resume_qualification(v: dict) -> dict:
    return {"ok": bool(v.get("ok")), "acceptee": bool(v.get("acceptee")),
            "code": _code_refus(v), "jeton": v.get("jeton"),
            "proposition_empreinte": v.get("proposition_empreinte"),
            "capacite": v.get("capacite"), "domaine": v.get("domaine"),
            "confiance": v.get("confiance"),
            "seuil_confiance": v.get("seuil_confiance")}


def _resume_execution(r: dict) -> dict:
    return {"ok": bool(r.get("ok")), "code": _code_refus(r),
            "execution_id": r.get("execution_id"),
            "capacite": r.get("capacite"),
            "action_empreinte": r.get("action_empreinte"),
            "effets": [e.get("code") for e in (r.get("effets") or [])
                       if isinstance(e, dict)],
            "rejoue": bool(r.get("rejoue", False)),
            "etat_apres": None if r.get("etat_apres") is None else _sha(r.get("etat_apres"))}


def _resume_annulation(r: dict) -> dict:
    return {"ok": bool(r.get("ok")), "code": _code_refus(r),
            "execution_id": r.get("execution_id"),
            "etat_apres": None if r.get("etat_apres") is None else _sha(r.get("etat_apres"))}


class BoucleVerification:
    """Boucle de vérification : proposition typée, qualification scellée, exécution auditée."""

    def __init__(self, domaines_autorises: set[str] | list[str] | None = None,
                 seuil_confiance: float = 0.5,
                 executeur: E.Executeur | None = None) -> None:
        if domaines_autorises is None:
            self._domaines = {c["domaine"] for c in A.charger_capacites()}
        else:
            self._domaines = set(domaines_autorises)
        self.seuil_confiance = float(seuil_confiance)
        self._executeur = executeur if executeur is not None else E.Executeur()
        self._journal: list[dict] = []
        self._seq = 0
        self._qualifications: dict[str, dict] = {}

    def _enregistrer(self, type_: str, rejeu: dict, resultat: dict) -> None:
        self._seq += 1
        self._journal.append({"seq": self._seq, "type": type_,
                              "rejeu": _json_safe(rejeu),
                              "resultat": _json_safe(resultat)})

    # ------------------------------------------------------------------ proposer
    def proposer(self, surface: str, format_id: str, domaine: str | None = None) -> dict:
        """Interprète une surface → proposition typée, sans exécuter."""
        fmt = _format_canonique(format_id)
        label = _surface_label(format_id)
        r = A.interpreter(surface, fmt, domaine=domaine)
        if r.get("ok"):
            corps = r.get("corps") or {}
            prop = {"schema": "drave.proposition", "version": 1, "ok": True,
                    "action": r, "capacite": r.get("capacite"),
                    "surface": label, "format": fmt,
                    "domaine": corps.get("domaine"),
                    "params": copy.deepcopy(corps.get("parametres") or {}),
                    "provenance": {"operateur": "boucle.proposer", "source": "codec",
                                   "format": fmt, "surface": label},
                    "confiance": 1.0, "refus": None, "abstention": False}
        else:
            dom_prop = domaine
            if dom_prop is None and isinstance(surface, str) and surface.lstrip().startswith("{"):
                try:
                    obj = json.loads(surface)
                    if isinstance(obj, dict) and isinstance(obj.get("domaine"), str):
                        dom_prop = obj["domaine"]
                except (json.JSONDecodeError, ValueError):
                    pass
            prop = {"schema": "drave.proposition", "version": 1, "ok": False,
                    "action": None, "capacite": None, "surface": label, "format": fmt,
                    "domaine": dom_prop if isinstance(dom_prop, str) else None,
                    "params": {},
                    "provenance": {"operateur": "boucle.proposer", "source": "codec",
                                   "format": fmt, "surface": label},
                    "confiance": 1.0, "refus": r.get("refus"), "abstention": False}
        prop["empreinte"] = _empreinte_proposition(prop)
        self._enregistrer("proposition",
                          {"op": "proposer", "surface": surface,
                           "format_id": fmt, "domaine": domaine},
                          _resume_proposition(prop))
        return prop

    def proposer_depuis_neutre(self, intention: Any, domaine: str | None = None,
                               surface: str | None = None,
                               format_id: str | None = None) -> dict:
        """Proposition depuis une intention neutre ou un proposeur « neural » factice."""
        base_prov = {"operateur": "boucle.proposer_depuis_neutre", "source": "neutre",
                     "modele": "factice"}
        abstention = False
        refus = None
        ok = True
        capacite = None
        action = None
        dom = domaine
        params: Any = {}
        confiance: Any = 0.9
        fmt = format_id
        label = surface
        if isinstance(intention, str):
            r = A.interpreter(intention, "commande-console", domaine=domaine)
            fmt = "commande-console"
            label = label or "console"
            if r.get("ok"):
                action = r
                capacite = r.get("capacite")
                corps = r.get("corps") or {}
                dom = corps.get("domaine")
                params = copy.deepcopy(corps.get("parametres") or {})
            else:
                ok, refus = False, r.get("refus")
                dom = domaine
        elif isinstance(intention, dict):
            int_ = intention
            confiance = int_.get("confiance", 0.9)
            dom = int_.get("domaine", domaine)
            fmt = int_.get("format", format_id)
            label = int_.get("surface", surface)
            if int_.get("abstention") is True:
                abstention, ok = True, False
                refus = {"code": "ABSTENTION", "message": int_.get("raison", "abstention")}
            else:
                if isinstance(int_.get("action"), dict):
                    action = int_["action"]
                elif isinstance(int_.get("corps"), dict):
                    if any(k in int_ for k in ("schema", "ok", "capacite", "empreinte")):
                        action = int_
                    else:
                        action = {"schema": "drave.action", "version": 1, "ok": True,
                                  "corps": int_["corps"],
                                  "capacite": int_.get("capacite"), "refus": None}
                else:
                    verbe = int_.get("verbe")
                    if verbe is None and isinstance(int_.get("action"), str):
                        verbe = int_.get("action")
                    cible = int_.get("cible")
                    params = int_.get("parametres", int_.get("params", {}))
                    if params is None:
                        params = {}
                    action = {"schema": "drave.action", "version": 1, "ok": True,
                              "corps": {"domaine": dom if dom is not None else "",
                                        "nature": "action",
                                        "verbe": verbe if verbe is not None else "",
                                        "cible": cible if cible is not None else "",
                                        "parametres": params},
                              "capacite": int_.get("capacite"), "refus": None}
                if isinstance(action, dict):
                    corps = action.get("corps") if isinstance(action.get("corps"), dict) else {}
                    if dom is None:
                        dom = corps.get("domaine")
                    if capacite is None:
                        capacite = action.get("capacite")
                    if "params" in int_ or "parametres" in int_:
                        params = int_.get("params", int_.get("parametres"))
                    elif "parametres" in corps:
                        params = copy.deepcopy(corps.get("parametres"))
                    if params is None:
                        params = {}
                    if action.get("ok") is False or action.get("refus"):
                        ok, refus = False, action.get("refus") or {
                            "code": "PROPOSITION_INVALIDE", "message": "action en refus"}
        else:
            ok, confiance = False, 0.0
            refus = {"code": "PROPOSITION_INVALIDE",
                     "message": "intention : objet ou texte attendu"}
        if fmt is not None:
            fmt = _format_canonique(fmt)
        if label is None and fmt is not None:
            label = _surface_label(fmt)
        if label is None:
            label = "neutre"
        if dom is None and isinstance(action, dict) and isinstance(action.get("corps"), dict):
            dom = action["corps"].get("domaine")
        prop = {"schema": "drave.proposition", "version": 1, "ok": ok,
                "action": action if ok or abstention else None,
                "capacite": capacite if ok else None,
                "surface": label, "format": fmt,
                "domaine": dom if isinstance(dom, str) else None,
                "params": params if isinstance(params, dict) else params,
                "provenance": dict(base_prov), "confiance": confiance,
                "refus": refus, "abstention": abstention}
        prop["empreinte"] = _empreinte_proposition(prop)
        self._enregistrer("proposition",
                          {"op": "proposer_depuis_neutre", "intention": intention,
                           "domaine": domaine, "surface": surface, "format_id": format_id},
                          _resume_proposition(prop))
        return prop

    # ------------------------------------------------------------------ qualifier
    def qualifier(self, proposition: Any, permissions: Any = None,
                  seuil_confiance: float | None = None,
                  domaine: str | None = None) -> dict:
        """Qualifie une proposition : verdict accepté/refusé nommé, jeton scellé."""
        trace: list[dict] = []
        if seuil_confiance is None:
            seuil_eff = self.seuil_confiance
        elif (isinstance(seuil_confiance, bool)
              or not isinstance(seuil_confiance, (int, float))):
            seuil_eff = self.seuil_confiance
        else:
            seuil_eff = float(seuil_confiance)
        payload_rejeu = {"op": "qualifier", "proposition": proposition,
                         "permissions": permissions, "seuil_confiance": seuil_eff,
                         "domaine": domaine,
                         "domaines_autorises": sorted(self._domaines)}

        def fin(code: str | None = None, message: str = "", *, acceptee: bool = False,
                prop_norm: dict | None = None, jeton: str | None = None,
                prop_emp: str | None = None, capacite: str | None = None,
                dom: str | None = None, conf: float | None = None,
                perms_req: list | None = None, perms_fourn: list | None = None) -> dict:
            verdict = {
                "schema": "drave.qualification", "version": 1, "operation": "qualifier",
                "ok": bool(acceptee), "acceptee": bool(acceptee),
                "refus": {"code": code, "message": message or code} if code else None,
                "jeton": jeton if acceptee else None,
                "proposition": prop_norm if prop_norm is not None
                else (copy.deepcopy(proposition) if isinstance(proposition, dict) else None),
                "proposition_empreinte": prop_emp if acceptee else None,
                "proposition_source_empreinte": (_empreinte_proposition(proposition)
                                                 if isinstance(proposition, dict) else None),
                "confiance": conf, "capacite": capacite if acceptee else None,
                "domaine": dom, "permissions_requises": list(perms_req or []),
                "permissions_fournies": list(perms_fourn or []), "seuil_confiance": seuil_eff,
                "trace": trace}
            if acceptee:
                verdict["qualification_empreinte"] = _empreinte_qualification(verdict)
            self._enregistrer("qualification", payload_rejeu,
                              _resume_qualification(verdict))
            return verdict

        if not isinstance(proposition, dict):
            return fin("PROPOSITION_INVALIDE", "proposition : objet attendu")
        if proposition.get("abstention") is True:
            return fin("NON_QUALIFIEE", "proposition en abstention (aucune action)")
        dom_prop = proposition.get("domaine")
        if dom_prop is not None and not isinstance(dom_prop, str):
            return fin("PROPOSITION_INVALIDE", "domaine de proposition non textuel")
        if isinstance(dom_prop, str) and dom_prop not in self._domaines:
            return fin("HORS_DOMAINE", f"domaine {dom_prop!r} hors domaines autorisés",
                       dom=dom_prop)
        if isinstance(dom_prop, str) and domaine is not None and dom_prop != domaine:
            return fin("HORS_DOMAINE", f"domaine {dom_prop!r} != domaine demandé {domaine!r}",
                       dom=dom_prop)
        if proposition.get("ok") is False or proposition.get("refus"):
            code_in = _code_refus(proposition) or "PROPOSITION_INVALIDE"
            mapping = {"ACTION_INCONNUE": "ACTION_INCONNUE",
                       "CIBLE_INVALIDE": "PARAMS_INVALIDE",
                       "ACTION_AMBIGUE": "PARAMS_INVALIDE",
                       "PARAMETRE_INVALIDE": "PARAMS_INVALIDE",
                       "PARAMETRE_INCONNU": "PARAMS_INVALIDE",
                       "PARAMETRE_MANQUANT": "PARAMS_INVALIDE",
                       "ABSTENTION": "NON_QUALIFIEE",
                       "PROPOSITION_INVALIDE": "PROPOSITION_INVALIDE"}
            mapped = mapping.get(code_in, "PROPOSITION_INVALIDE")
            return fin(mapped, f"proposition refusée en amont : {code_in}", dom=dom_prop)
        action = proposition.get("action")
        if not isinstance(action, dict) or not isinstance(action.get("corps"), dict):
            return fin("PROPOSITION_INVALIDE", "proposition : action/corps absents")
        corps = action["corps"]
        dom_corps = corps.get("domaine")
        dom = dom_prop if isinstance(dom_prop, str) else dom_corps
        if not isinstance(dom, str) or dom not in self._domaines:
            return fin("HORS_DOMAINE", f"domaine {dom!r} hors domaines autorisés",
                       dom=dom if isinstance(dom, str) else None)
        if isinstance(dom_prop, str) and dom_prop != dom_corps:
            return fin("HORS_DOMAINE", "domaine de proposition incohérent avec l'action",
                       dom=dom)
        if domaine is not None and dom != domaine:
            return fin("HORS_DOMAINE", f"domaine {dom!r} != domaine demandé {domaine!r}",
                       dom=dom)
        verbe, cible = corps.get("verbe"), corps.get("cible")
        if not isinstance(verbe, str) or not isinstance(cible, str):
            return fin("PROPOSITION_INVALIDE", "verbe et cible textuels attendus", dom=dom)
        params_prop = proposition.get("params")
        params_corps = corps.get("parametres")
        if params_prop is not None and params_corps is not None and params_prop != params_corps:
            return fin("PROPOSITION_INVALIDE", "params de proposition incohérents avec l'action",
                       dom=dom)
        params = params_prop if params_prop is not None else params_corps
        if params is None:
            params = {}
        if not isinstance(params, dict):
            return fin("PARAMS_INVALIDE", "parametres doit être un objet", dom=dom)
        confiance = proposition.get("confiance")
        if isinstance(confiance, bool) or not isinstance(confiance, (int, float)):
            return fin("PROPOSITION_INVALIDE", "confiance numérique attendue", dom=dom)
        if float(confiance) < seuil_eff:
            return fin("CONFIANCE_INSUFFISANTE",
                       f"confiance {confiance} < seuil {seuil_eff}", dom=dom,
                       conf=float(confiance))
        capacite_prop = proposition.get("capacite")
        if capacite_prop is not None and not isinstance(capacite_prop, str):
            return fin("PROPOSITION_INVALIDE", "capacité non textuelle", dom=dom)
        if isinstance(capacite_prop, str):
            cap = next((c for c in A.charger_capacites() if c["id"] == capacite_prop), None)
            if cap is None:
                return fin("ACTION_INCONNUE", f"capacité inconnue : {capacite_prop!r}",
                           dom=dom, conf=float(confiance))
            trace.append({"etape": "capacite", "id": cap["id"]})
            if cap["domaine"] != dom:
                return fin("HORS_DOMAINE",
                           f"capacité {cap['id']} hors domaine {dom!r}", dom=dom)
        else:
            try:
                cap = A.resoudre_capacite(verbe, cible, dom)
            except Refus as exc:
                mapped = "ACTION_INCONNUE" if exc.code == "ACTION_INCONNUE" else "PARAMS_INVALIDE"
                return fin(mapped, exc.message, dom=dom, conf=float(confiance))
            trace.append({"etape": "capacite", "id": cap["id"]})
        if not __import__("re").fullmatch(cap["cible"], cible):
            return fin("PARAMS_INVALIDE",
                       f"cible {cible!r} invalide pour {cap['id']}", dom=dom,
                       conf=float(confiance))
        try:
            params_valides = A.valide_parametres(cap, params)
        except Refus as exc:
            return fin("PARAMS_INVALIDE", exc.message, dom=dom, conf=float(confiance))
        trace.append({"etape": "parametres", "ok": True})

        def action_canonique() -> dict:
            action_ok = action
            corps_a = action_ok.get("corps")
            if (isinstance(action_ok.get("empreinte"), str)
                    and action_ok.get("capacite") == cap["id"]
                    and isinstance(corps_a, dict)
                    and corps_a.get("domaine") == cap["domaine"]
                    and corps_a.get("verbe") == cap["verbe"]
                    and corps_a.get("cible") == cible
                    and corps_a.get("parametres") == params_valides
                    and action_ok.get("ok") is True
                    and action_ok.get("effets") and action_ok.get("permissions")):
                try:
                    if A.identifiant(corps_a) == action_ok["empreinte"]:
                        return copy.deepcopy(action_ok)
                except Refus:
                    pass
            corps_n = {"domaine": cap["domaine"], "nature": "action", "verbe": cap["verbe"],
                       "cible": cible, "parametres": params_valides}
            valide_corps(corps_n)
            annotation = {"format": proposition.get("format") or "neutre",
                          "source": "boucle.qualifier",
                          "confiance": float(confiance), "langue": "und"}
            return enveloppe("drave.action", 1, "qualifier", proposition.get("format"), True,
                             corps=corps_n, annotation=annotation,
                             empreinte_=A.identifiant(corps_n), capacite=cap["id"],
                             statut="hypothese", preconditions=list(cap["preconditions"]),
                             effets=list(cap["effets"]), permissions=list(cap["permissions"]),
                             confirmation=bool(cap["confirmation"]),
                             idempotente=bool(cap["idempotente"]),
                             annulable=bool(cap["annulable"]))

        act_canon = action_canonique()
        if permissions is None:
            perms_fourn: list = []
        elif (not isinstance(permissions, (list, tuple))
              or any(not isinstance(p, str) for p in permissions)):
            return fin("CONFIG_INVALIDE", "permissions : liste de chaînes attendue",
                       dom=dom, conf=float(confiance),
                       perms_req=list(cap.get("permissions") or []))
        else:
            perms_fourn = list(permissions)
        perms_req = list(cap.get("permissions") or [])
        manquantes = [p for p in perms_req if p not in set(perms_fourn)]
        if manquantes:
            return fin("PERMISSION_REFUSEE",
                       f"permission(s) manquante(s) : {', '.join(manquantes)}", dom=dom,
                       conf=float(confiance), perms_req=perms_req, perms_fourn=perms_fourn)
        trace.append({"etape": "permissions", "verifiees": perms_req})
        prop_norm = {"schema": "drave.proposition", "version": 1, "ok": True,
                     "action": act_canon, "capacite": cap["id"],
                     "surface": proposition.get("surface"),
                     "format": proposition.get("format"), "domaine": cap["domaine"],
                     "params": params_valides,
                     "provenance": _json_safe(proposition.get("provenance")
                                              or {"operateur": "boucle.qualifier"}),
                     "confiance": float(confiance), "refus": None, "abstention": False}
        prop_norm["empreinte"] = _empreinte_proposition(prop_norm)
        prop_emp = prop_norm["empreinte"]
        jeton = _sha({"proposition_empreinte": prop_emp,
                      "permissions": sorted(set(perms_fourn)),
                      "seuil_confiance": seuil_eff, "capacite": cap["id"]})
        self._qualifications[jeton] = {
            "proposition": copy.deepcopy(prop_norm),
            "proposition_empreinte": prop_emp,
            "permissions": list(perms_fourn), "seuil_confiance": seuil_eff,
            "capacite": cap["id"]}
        verdict = fin(acceptee=True, prop_norm=prop_norm, jeton=jeton, prop_emp=prop_emp,
                      capacite=cap["id"], dom=cap["domaine"], conf=float(confiance),
                      perms_req=perms_req, perms_fourn=perms_fourn)
        self._qualifications[jeton]["qualification_empreinte"] = \
            verdict["qualification_empreinte"]
        return verdict

    # ------------------------------------------------------------------ executer
    def executer(self, proposition_qualifiee: Any, etat: dict | None = None,
                 contexte: dict | None = None, session: Any = None) -> dict:
        """Exécute une proposition qualifiée via Executeur ; barrière de qualification."""
        if session is not None:
            if isinstance(session, dict):
                if etat is None and isinstance(session.get("etat"), dict):
                    etat = session["etat"]
                if contexte is None:
                    contexte = {k: v for k, v in session.items()
                                if k in ("permissions", "confirmation", "client", "budget")}
            elif contexte is not None and isinstance(contexte, dict):
                contexte = dict(contexte)
                contexte.setdefault("session", str(type(session).__name__))
        etat = copy.deepcopy(etat) if isinstance(etat, dict) else {}
        if contexte is None:
            contexte = {}
        rejeu_exec = {"op": "executer", "proposition_qualifiee": proposition_qualifiee,
                      "etat": etat, "contexte": _sanitize_contexte(contexte)}

        def refuser(code: str, message: str, capacite: str | None = None) -> dict:
            r = enveloppe_refus("drave.execution", 1, "executer", None,
                                Refus(code, message).vers_dict(),
                                etat_avant=copy.deepcopy(etat), trace=[{"etape": "barriere",
                                                                       "code": code}],
                                capacite=capacite)
            self._enregistrer("execution", rejeu_exec, _resume_execution(r))
            return r

        pq = proposition_qualifiee
        if not isinstance(pq, dict):
            return refuser("PROPOSITION_INVALIDE", "proposition qualifiée : objet attendu")
        verdict = None
        if isinstance(pq.get("qualification"), dict) and "jeton" in pq:
            verdict = pq["qualification"]
        elif "jeton" in pq or "acceptee" in pq:
            verdict = pq
        if verdict is None:
            return refuser("NON_QUALIFIEE", "proposition non qualifiée : refus par défaut")
        if verdict.get("ok") is not True or verdict.get("acceptee") is not True \
                or verdict.get("refus"):
            code_in = _code_refus(verdict) or "NON_QUALIFIEE"
            return refuser("NON_QUALIFIEE",
                           f"qualification refusée ({code_in}) : exécution interdite")
        jeton = verdict.get("jeton")
        if not isinstance(jeton, str) or not jeton:
            return refuser("NON_QUALIFIEE", "jeton de qualification absent")
        enregistree = self._qualifications.get(jeton)
        if enregistree is None:
            return refuser("JETON_INVALIDE", f"jeton de qualification inconnu : {jeton[:16]}…")
        prop_embarquee = (pq.get("proposition") if p_de_dict(pq) else None)
        if prop_embarquee is None:
            prop_embarquee = verdict.get("proposition")
        if not isinstance(prop_embarquee, dict):
            return refuser("PROPOSITION_INVALIDE", "proposition qualifiée absente",
                           enregistree.get("capacite"))
        if _empreinte_proposition(prop_embarquee) != enregistree["proposition_empreinte"]:
            return refuser("PROPOSITION_MODIFIEE",
                           "proposition modifiée après qualification : refus",
                           enregistree.get("capacite"))
        if verdict.get("proposition_empreinte") not in (
                None, enregistree["proposition_empreinte"]):
            return refuser("PROPOSITION_MODIFIEE",
                           "empreinte de qualification incohérente",
                           enregistree.get("capacite"))
        if isinstance(verdict.get("proposition"), dict) and \
                _empreinte_proposition(verdict["proposition"]) != \
                enregistree["proposition_empreinte"]:
            return refuser("PROPOSITION_MODIFIEE",
                           "proposition du verdict modifiée après qualification",
                           enregistree.get("capacite"))
        sceau = enregistree.get("qualification_empreinte")
        if (sceau is None
                or verdict.get("qualification_empreinte") != sceau
                or _empreinte_qualification(verdict) != sceau):
            return refuser("QUALIFICATION_INVALIDE",
                           "qualification modifiée après qualification : refus",
                           enregistree.get("capacite"))
        if isinstance(contexte, dict) and "permissions" not in contexte:
            contexte = dict(contexte)
            contexte["permissions"] = list(enregistree["permissions"])
        action = enregistree["proposition"]["action"]
        r = self._executeur.executer(action, etat, contexte)
        r = dict(r)
        r["jeton"] = jeton
        r["proposition_empreinte"] = enregistree["proposition_empreinte"]
        r["qualification"] = {"acceptee": True,
                              "seuil_confiance": enregistree["seuil_confiance"],
                              "permissions": list(enregistree["permissions"])}
        self._enregistrer("execution", rejeu_exec, _resume_execution(r))
        return r

    def annuler(self, execution_id: str) -> dict:
        r = self._executeur.annuler(execution_id)
        self._enregistrer("annulation", {"op": "annuler", "execution_id": execution_id},
                          _resume_annulation(r))
        return r

    # ------------------------------------------------------------------ audit / rejeu
    def auditer(self) -> dict:
        journal = copy.deepcopy(self._journal)
        return {"schema": "drave.boucle.audit", "version": 1, "operation": "auditer",
                "ok": True, "journal": journal, "evenements": len(journal),
                "empreinte": _sha(journal),
                "empreinte_executeur": _sha(self._executeur.audit().get("journal", []))}

    def rejouer(self, evenements: list[dict] | None = None) -> dict:
        """Rejoue une liste d'événements sur une boucle neuve ; empreinte du journal rejoué."""
        source = copy.deepcopy(self._journal if evenements is None else evenements)
        neuve = BoucleVerification()
        resultats: list[Any] = []
        for evt in source:
            if not isinstance(evt, dict):
                resultats.append({"ok": False, "code": "EVENEMENT_INVALIDE"})
                continue
            rejeu = evt.get("rejeu") if isinstance(evt.get("rejeu"), dict) else evt
            op = rejeu.get("op")
            if op == "proposer":
                r = neuve.proposer(rejeu.get("surface"), rejeu.get("format_id"),
                                   domaine=rejeu.get("domaine"))
                resultats.append(_resume_proposition(r))
            elif op == "proposer_depuis_neutre":
                r = neuve.proposer_depuis_neutre(rejeu.get("intention"),
                                                 domaine=rejeu.get("domaine"),
                                                 surface=rejeu.get("surface"),
                                                 format_id=rejeu.get("format_id"))
                resultats.append(_resume_proposition(r))
            elif op == "qualifier":
                if isinstance(rejeu.get("domaines_autorises"), list):
                    neuve._domaines = set(rejeu["domaines_autorises"])
                v = neuve.qualifier(rejeu.get("proposition"), rejeu.get("permissions"),
                                    seuil_confiance=rejeu.get("seuil_confiance"),
                                    domaine=rejeu.get("domaine"))
                resultats.append(_resume_qualification(v))
            elif op == "executer":
                ctx = _restore_contexte(rejeu.get("contexte"))
                r = neuve.executer(rejeu.get("proposition_qualifiee"),
                                   etat=rejeu.get("etat"), contexte=ctx)
                resultats.append(_resume_execution(r))
            elif op == "annuler":
                r = neuve.annuler(rejeu.get("execution_id"))
                resultats.append(_resume_annulation(r))
            else:
                resultats.append({"ok": False, "code": "EVENEMENT_INCONNU"})
        return {"schema": "drave.boucle.rejeu", "version": 1, "operation": "rejouer",
                "ok": True, "n_evenements": len(source), "resultats": resultats,
                "journal": copy.deepcopy(neuve._journal),
                "empreinte": _sha(neuve._journal),
                "empreinte_resultats": _sha(resultats)}

    def verifier_rejeu(self, evenements: list[dict] | None = None,
                       empreinte_attendue: str | None = None) -> dict:
        source = copy.deepcopy(self._journal if evenements is None else evenements)
        attendue = (_sha(_json_safe(source)) if empreinte_attendue is None
                    else empreinte_attendue)
        rejeu = self.rejouer(source)
        identique = bool(attendue == rejeu["empreinte"])
        return {"schema": "drave.boucle.verifier_rejeu", "version": 1,
                "operation": "verifier_rejeu", "ok": identique, "identique": identique,
                "empreinte_originale": attendue, "empreinte_rejeu": rejeu["empreinte"],
                "empreinte_resultats_rejeu": rejeu["empreinte_resultats"],
                "n_evenements": len(source),
                "refus": None if identique else {
                    "code": "REJEU_DIVERGENT",
                    "message": "le rejeu ne reproduit pas le journal fourni"}}


def p_de_dict(obj: Any) -> bool:
    return isinstance(obj, dict) and "proposition" in obj


def rejouer(evenements: list[dict]) -> dict:
    return BoucleVerification().rejouer(evenements)


def verifier_rejeu(evenements: list[dict], empreinte_attendue: str | None = None) -> dict:
    return BoucleVerification().verifier_rejeu(evenements,
                                               empreinte_attendue=empreinte_attendue)


class ProposeurNeuralFactice:
    """Proposeur factice déterministe (aucun modèle réel) : refuse ou s'abstient."""

    NOM = "neural-factice"

    def __init__(self, boucle: BoucleVerification, seuil_abstention: float = 0.1) -> None:
        self.boucle = boucle
        self.seuil_abstention = float(seuil_abstention)

    def proposer(self, intention: dict) -> dict:
        int_ = dict(intention) if isinstance(intention, dict) else intention
        if isinstance(int_, dict):
            conf = int_.get("confiance")
            if (isinstance(conf, (int, float)) and not isinstance(conf, bool)
                    and float(conf) < self.seuil_abstention):
                int_ = dict(int_)
                int_["abstention"] = True
        surface = int_.get("surface", self.NOM) if isinstance(int_, dict) else self.NOM
        return self.boucle.proposer_depuis_neutre(int_, surface=surface)


# --------------------------------------------------------------------------- mesure et porte

def _requires(spec: dict) -> list[str]:
    cap = next(c for c in A.charger_capacites()
               if c["domaine"] == spec["domaine"])
    return list(cap.get("permissions") or [])


def _etat_pour(spec: dict) -> dict:
    d = spec["domaine"]
    if d == "morpion":
        return {"jeu": "morpion", "nature": "etat",
                "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"}}
    if d == "maths":
        cible = str(spec.get("cible") or "")
        formule = cible[len("formule:"):] if cible.startswith("formule:") else cible
        return {"domaine": "maths", "nature": "etat", "corps": {"formule": formule},
                "maths": {"formule": formule}}
    p = dict(spec.get("parametres") or {})
    return {"domaine": "traduction", "nature": "etat",
            "corps": {"texte": p.get("texte"), "de": p.get("de"), "vers": p.get("vers")}}


def _contexte_pour(spec: dict, permissions: list[str] | None = None) -> dict:
    ctx: dict = {"permissions": list(permissions or _requires(spec)),
                 "confirmation": True, "budget": 10}
    if spec["domaine"] == "traduction":
        ctx["client"] = client_faux
    return ctx


def _parcours_surfaces() -> tuple[dict, dict]:
    actions = A._actions_mesure()
    stats = {"propositions": 0, "qualifications_acceptees": 0,
             "qualifications_refusees": 0, "executions_ok": 0,
             "executions_refusees": 0, "effets_verifies": 0, "annulations_ok": 0,
             "rejeu_identique": 0, "rejeu_altere_detecte": 0,
             "temps_par_surface": {}, "evenements_audit": 0}
    emps_par_action: dict[int, list[str]] = {i: [] for i in range(len(actions))}
    for label, fid in SURFACES.items():
        t0 = time.perf_counter()
        b = BoucleVerification()
        premier_morpion = None
        for i, spec in enumerate(actions):
            surf = A._surfaces(spec)[fid]
            prop = b.proposer(surf, fid)
            stats["propositions"] += 1
            verdict = b.qualifier(prop, _requires(spec))
            if verdict["acceptee"]:
                stats["qualifications_acceptees"] += 1
                emps_par_action[i].append(verdict["proposition"]["action"]["empreinte"])
                r = b.executer(verdict, _etat_pour(spec), _contexte_pour(spec))
                if r["ok"]:
                    stats["executions_ok"] += 1
                    if r.get("effets") and all(e.get("verifie") for e in r["effets"]):
                        stats["effets_verifies"] += 1
                    if premier_morpion is None and spec["domaine"] == "morpion":
                        premier_morpion = (r["execution_id"], _etat_pour(spec))
                else:
                    stats["executions_refusees"] += 1
            else:
                stats["qualifications_refusees"] += 1
        if premier_morpion is not None:
            a = b.annuler(premier_morpion[0])
            if a["ok"] and a.get("etat_apres") == premier_morpion[1]:
                stats["annulations_ok"] += 1
        audit = b.auditer()
        stats["evenements_audit"] += audit["evenements"]
        if b.verifier_rejeu()["identique"]:
            stats["rejeu_identique"] += 1
        altere = copy.deepcopy(audit["journal"])
        for evt in altere:
            if evt.get("type") == "proposition" and evt.get("rejeu", {}).get("op") == "proposer":
                evt["rejeu"]["surface"] = str(evt["rejeu"].get("surface")) + " #altere"
                break
        if not b.verifier_rejeu(altere)["identique"]:
            stats["rejeu_altere_detecte"] += 1
        stats["temps_par_surface"][label] = round(time.perf_counter() - t0, 4)
    parite = sum(1 for v in emps_par_action.values()
                 if len(v) == len(SURFACES) and len(set(v)) == 1)
    stats["parite_surfaces"] = parite
    stats["parite_total"] = len(actions)
    return stats, {"actions": len(actions), "surfaces": len(SURFACES)}


def _controles_negatifs() -> dict[str, bool]:
    res: dict[str, bool] = {}

    def q_code(prop, perms, **kw):
        return _code_refus(BoucleVerification().qualifier(prop, perms, **kw))

    def e_code(prop, code_attendu, *, etat=None, ctx=None, perms=None, seuil=None):
        b = BoucleVerification()
        v = b.qualifier(prop, perms if perms is not None else ["partie.jouer"],
                        seuil_confiance=seuil)
        r = b.executer(v, etat or _etat_pour({"domaine": "morpion"}),
                       ctx if ctx is not None else {})
        res[code_attendu] = bool(_code_refus(r) == code_attendu or
                                 (_code_refus(v) == code_attendu and not v["acceptee"]))
        return b, v, r

    b0 = BoucleVerification()
    prop_m = b0.proposer("jouer case:0", "commande-console")
    v_ok = b0.qualifier(prop_m, ["partie.jouer"])
    # proposition non qualifiée
    r = b0.executer(prop_m, _etat_pour({"domaine": "morpion"}))
    res["NON_QUALIFIEE"] = bool(not r["ok"] and _code_refus(r) == "NON_QUALIFIEE")
    # proposition modifiée après qualification (jeton valide, contenu altéré)
    v_mod = copy.deepcopy(v_ok)
    v_mod["proposition"]["action"]["corps"]["cible"] = "case:1"
    r = b0.executer(v_mod, _etat_pour({"domaine": "morpion"}))
    res["PROPOSITION_MODIFIEE"] = bool(not r["ok"]
                                       and _code_refus(r) == "PROPOSITION_MODIFIEE")
    # jeton invalide
    v_jet = copy.deepcopy(v_ok)
    v_jet["jeton"] = "0" * 64
    r = b0.executer(v_jet, _etat_pour({"domaine": "morpion"}))
    res["JETON_INVALIDE"] = bool(not r["ok"] and _code_refus(r) == "JETON_INVALIDE")
    # qualification refusée → exécution interdite
    v_ref = b0.qualifier(prop_m, [])
    res["PERMISSION_REFUSEE"] = bool(not v_ref["acceptee"]
                                     and _code_refus(v_ref) == "PERMISSION_REFUSEE")
    r = b0.executer(v_ref, _etat_pour({"domaine": "morpion"}))
    res["NON_QUALIFIEE_REFUS"] = bool(not r["ok"] and _code_refus(r) == "NON_QUALIFIEE")
    # hors domaine (domaine inconnu et domaine restreint)
    n = BoucleVerification()
    p_ban = n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:0",
                                      "domaine": "banque", "capacite": "morpion.jouer"})
    res["HORS_DOMAINE"] = bool(q_code(p_ban, ["partie.jouer"]) == "HORS_DOMAINE")
    b_res = BoucleVerification(domaines_autorises={"morpion"})
    p_math = b_res.proposer(A._surfaces(A._actions_mesure()[4])["commande-console"],
                            "commande-console")
    res["HORS_DOMAINE_RESTREINT"] = bool(
        _code_refus(b_res.qualifier(p_math, ["maths.calculer"])) == "HORS_DOMAINE")
    # params invalides
    p_badp = n.proposer_depuis_neutre({"verbe": "traduire", "cible": "texte",
                                       "domaine": "traduction",
                                       "parametres": {"de": "fr", "vers": "en",
                                                      "texte": "x", "mode": "magique"}})
    res["PARAMS_INVALIDE"] = bool(
        q_code(p_badp, ["traduction.traduire"]) == "PARAMS_INVALIDE")
    # action inconnue
    p_inc = n.proposer_depuis_neutre({"verbe": "voler", "cible": "case:0",
                                      "domaine": "morpion"})
    res["ACTION_INCONNUE"] = bool(q_code(p_inc, ["partie.jouer"]) == "ACTION_INCONNUE")
    # confiance insuffisante
    p_conf = n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:0",
                                       "domaine": "morpion", "confiance": 0.2})
    res["CONFIANCE_INSUFFISANTE"] = bool(
        q_code(p_conf, ["partie.jouer"]) == "CONFIANCE_INSUFFISANTE")
    # abstention (proposeur neural factice)
    ne = ProposeurNeuralFactice(n)
    p_abs = ne.proposer({"verbe": "jouer", "cible": "case:0", "domaine": "morpion",
                         "confiance": 0.05})
    res["ABSTENTION_REFUSEE"] = bool(
        q_code(p_abs, ["partie.jouer"]) == "NON_QUALIFIEE")
    # proposition invalide
    res["PROPOSITION_INVALIDE"] = bool(q_code(None, []) == "PROPOSITION_INVALIDE")
    # action permise mais refusée par permission absente (confiance ok)
    p_val = n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:0",
                                      "domaine": "morpion", "confiance": 0.9})
    res["ACTION_PERMISE_REFUSEE"] = bool(
        q_code(p_val, []) == "PERMISSION_REFUSEE")
    # exécuteur : confirmation requise, client requis, annulations
    bt = BoucleVerification()
    pt = bt.proposer("traduire texte de=fr vers=en texte='Le chat dort.'",
                     "commande-console")
    vt = bt.qualifier(pt, ["traduction.traduire"])
    rt = bt.executer(vt, {}, {"confirmation": False})
    res["CONFIRMATION_REQUISE"] = bool(not rt["ok"]
                                       and _code_refus(rt) == "CONFIRMATION_REQUISE")
    rt2 = bt.executer(vt, {}, {"confirmation": True})
    res["EFFET_NON_VERIFIABLE"] = bool(not rt2["ok"]
                                       and _code_refus(rt2) == "EFFET_NON_VERIFIABLE")
    bm = BoucleVerification()
    pm = bm.proposer("calculer formule:1/2+1/3", "commande-console")
    vm = bm.qualifier(pm, ["maths.calculer"])
    rm = bm.executer(vm, {}, {})
    res["ANNULATION_INTERDITE"] = bool(rm["ok"] and not bm.annuler(
        rm["execution_id"])["ok"] and
        _code_refus(bm.annuler(rm["execution_id"])) == "ANNULATION_INTERDITE")
    res["ANNULATION_INCONNUE"] = bool(
        _code_refus(bm.annuler("inconnu")) == "ANNULATION_INCONNUE")
    return res


def mesurer() -> dict:
    t0 = time.perf_counter()
    actions = A._actions_mesure()
    stats, totaux = _parcours_surfaces()
    controles = _controles_negatifs()
    total = round(time.perf_counter() - t0, 4)
    refus_justes = sum(1 for v in controles.values() if v)
    ok_global = bool(
        stats["qualifications_acceptees"] == 36
        and stats["executions_ok"] == 36
        and stats["effets_verifies"] == 36
        and stats["rejeu_identique"] == 3
        and stats["rejeu_altere_detecte"] == 3
        and stats["parite_surfaces"] == len(actions)
        and refus_justes == len(controles))
    return {
        "schema": "drave.mesure.boucle_verification", "version": 1, "ok": ok_global,
        "dispositif": {
            "module": "tools/interactions/boucle_verification.py",
            "executeur": "tools/interactions/executeur.py",
            "capacites": len(A.charger_capacites()), "actions_canoniques": len(actions),
            "surfaces": dict(SURFACES), "seuil_confiance": 0.5,
            "passes": ["proposer", "qualifier", "executer", "auditer", "rejouer",
                       "verifier_rejeu"],
            "cpu_only": True, "modele_natif_branche": False,
            "client_traduction": "client_faux deterministe (sans reseau)"},
        "chiffres": {
            "actions": totaux["actions"], "surfaces": totaux["surfaces"],
            "propositions": stats["propositions"],
            "qualifications_acceptees": stats["qualifications_acceptees"],
            "qualifications_refusees_parcours": stats["qualifications_refusees"],
            "executions_ok": stats["executions_ok"],
            "executions_refusees_parcours": stats["executions_refusees"],
            "effets_verifies": stats["effets_verifies"],
            "parite_surfaces": stats["parite_surfaces"],
            "parite_total": stats["parite_total"],
            "annulations_ok": stats["annulations_ok"], "annulations_total": 3,
            "rejeu_identique": stats["rejeu_identique"], "rejeu_total": 3,
            "rejeu_altere_detecte": stats["rejeu_altere_detecte"],
            "evenements_audit": stats["evenements_audit"],
            "refus_negatifs_justes": refus_justes,
            "refus_negatifs_total": len(controles),
            "temps_s": total, "temps_par_surface_s": stats["temps_par_surface"]},
        "controles_negatifs": controles,
        "rejeu": {"identique": stats["rejeu_identique"] == 3,
                  "altere_detecte": stats["rejeu_altere_detecte"] == 3},
        "limites": [
            "qualification symbolique (registre capacites + schema), pas une preuve formelle",
            "aucun modele natif reel n'est branche ici : proposeur neural factice deterministe",
            "audit local en memoire, non signé, non persistant ; le jeton est deterministe",
            "client de traduction factice injecte, aucun appel reseau",
            "3 capacites / 12 actions / 3 surfaces seulement"],
        "ce_qui_pourrait_etre_faux": [
            "si le code appelant contourne BoucleVerification et appelle Executeur directement",
            "si un handler produit un effet non verifie independamment du handler lui-meme",
            "si l'empreinte de proposition omettait un champ modifiable apres qualification",
            "si le rejeu dependait d'un etat externe (horloge, alea, reseau) non journalise"]}


def porte() -> int:
    m = mesurer()
    erreurs: list[str] = []
    c = m["chiffres"]
    if c["qualifications_acceptees"] != 36 or c["executions_ok"] != 36:
        erreurs.append(f"parcours : {c['qualifications_acceptees']}/36 qualifiés, "
                       f"{c['executions_ok']}/36 exécutés")
    if not all(m["controles_negatifs"].values()):
        erreurs.append(f"contrôles négatifs : {m['controles_negatifs']}")
    if not m["rejeu"]["identique"] or not m["rejeu"]["altere_detecte"]:
        erreurs.append(f"rejeu : {m['rejeu']}")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print(f"  ✅ porte boucle vertе : {c['qualifications_acceptees']}/36 qualifiées, "
          f"{c['executions_ok']}/36 exécutées, {c['refus_negatifs_justes']}/"
          f"{c['refus_negatifs_total']} refus justes, rejeu identique, altéré détecté")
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
        c = m["chiffres"]
        print(f"  boucle : {c['qualifications_acceptees']}/36 qualifiées, "
              f"{c['executions_ok']}/36 exécutées, {c['effets_verifies']}/36 effets vérifiés")
        print(f"  parité {c['parite_surfaces']}/{c['parite_total']}, rejeu "
              f"{c['rejeu_identique']}/3, altéré détecté {c['rejeu_altere_detecte']}/3")
        print(f"  refus négatifs {c['refus_negatifs_justes']}/"
              f"{c['refus_negatifs_total']}, temps {c['temps_s']}s")
        print(f"  écrit : {path}")
        return 0 if m["ok"] else 1
    if a.demo:
        b = BoucleVerification()
        p = b.proposer("jouer case:0", "console")
        v = b.qualifier(p, ["partie.jouer"])
        r = b.executer(v, _etat_pour({"domaine": "morpion"}), {})
        print(json.dumps({"proposition": _resume_proposition(p),
                          "qualification": _resume_qualification(v),
                          "execution": _resume_execution(r)}, ensure_ascii=False))
        return 0
    print("usage : --porte | --mesure JSON | --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
