#!/usr/bin/env python3
"""executeur.py — I04 : l'exécuteur d'actions (permissions, effets vérifiés, audit, annulation).

Une action RSN interprétée (I02) n'est **pas** exécutée par l'interprète. L'exécuteur vérifie,
dans cet ordre : budget, permissions, confirmation, préconditions (dans le handler), effets
déclarés **vérifiables** ; il applique alors le handler et **vérifie l'effet observé** ; en cas
d'échec, l'état n'est **jamais** modifié. Il journalise (audit), rend l'exécution idempotente
(même action sur le même état → même résultat, `rejoue: true`) et permet l'annulation si la
capacité l'autorise. Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
fiche [`I04-executeur.md`](../../docs/pilotage/backlog/I04-executeur.md).

Usage :
  python3 -m tools.interactions.executeur --porte
  python3 -m tools.interactions.executeur --mesure reports/i04-executeur.json
  python3 -m tools.interactions.executeur --demo
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import pathlib
import sys
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.cas_usage import maths as MA  # noqa: E402
from tools.cas_usage import morpion as MO  # noqa: E402
from tools.cas_usage import traduction as TR  # noqa: E402
from tools.interactions import actions as A  # noqa: E402
from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus,
)


def _canon_json_ann(obj: Any) -> str:
    """JSON canonique tolérant aux flottants d'annotation (journal/état)."""
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _empreinte_etat(etat: Any) -> str:
    """Empreinte d'un état d'exécution : tolère les flottants d'annotation (état, pas corps)."""
    return hashlib.sha256(_canon_json_ann(etat).encode("utf-8")).hexdigest()


def _court(valeur: Any, limite: int = 80) -> str:
    try:
        texte = repr(valeur)
    except Exception:  # noqa: BLE001 — entier géant
        return f"<{type(valeur).__name__}>"
    return texte if len(texte) <= limite else texte[:limite - 3] + "..."


def _capacite_sure(action: Any) -> str | None:
    if isinstance(action, dict) and isinstance(action.get("capacite"), str):
        return action["capacite"]
    return None


def _empreinte_execution(action: dict, etat: dict) -> str:
    base = {"action": action.get("empreinte"), "etat": _empreinte_etat(etat),
            "capacite": action.get("capacite")}
    return hashlib.sha256(_canon_json_ann(base).encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- handlers par capacité

def _handler_morpion(action: dict, etat: dict, contexte: dict) -> dict:
    corps = action["corps"]
    cible = str(corps.get("cible", ""))
    if not cible.startswith("case:") or not cible[5:].isdigit():
        raise Refus("PRECONDITION_FAUSSE", f"cible morpion invalide : {cible!r}")
    i = int(cible[5:])
    avant = etat.get("corps", {}).get("cases") if isinstance(etat, dict) else None
    if not isinstance(avant, list):
        raise Refus("PRECONDITION_FAUSSE", "état morpion absent ou invalide")
    trait = etat.get("corps", {}).get("trait")
    r = MO.coup(etat, {"case": i})
    if not r["ok"]:
        raise Refus("PRECONDITION_FAUSSE", r.get("refus", {}).get("message", "coup invalide"))
    apres = r["etat"]
    cases_apres = apres.get("corps", {}).get("cases", [])
    verifie = (0 <= i < len(cases_apres) and cases_apres[i] == trait)
    if not verifie:
        raise Refus("EFFET_NON_VERIFIABLE", "le symbole n'est pas dans la case après le coup")
    return {
        "etat_apres": apres,
        "effets": [{"code": "pose_symbole", "verifie": True,
                    "preuve": {"case": i, "symbole": trait,
                               "empreinte_apres": apres.get("empreinte")}}],
    }


def _handler_maths(action: dict, etat: dict, contexte: dict) -> dict:
    corps = action["corps"]
    cible = str(corps.get("cible", ""))
    if not cible.startswith("formule:") or len(cible) <= len("formule:"):
        raise Refus("PRECONDITION_FAUSSE", f"cible maths invalide : {cible!r}")
    formule = cible[len("formule:"):]
    variables = (corps.get("parametres") or {}).get("variables")
    r = MA.calculer(formule, variables=variables)
    if not r["ok"]:
        raise Refus("PRECONDITION_FAUSSE", r.get("refus", {}).get("message", "formule refusée"))
    apres = copy.deepcopy(etat) if isinstance(etat, dict) else {}
    apres["maths"] = {"formule": formule, "resultat": r["resultat"],
                      "empreinte": r.get("empreinte")}
    return {
        "etat_apres": apres,
        "effets": [{"code": "resultat_calcule", "verifie": True,
                    "preuve": {"formule": formule, "resultat": r["resultat"],
                               "empreinte": r.get("empreinte")}}],
    }


def _handler_traduction(action: dict, etat: dict, contexte: dict) -> dict:
    client = contexte.get("client")
    if client is None:
        raise Refus("EFFET_NON_VERIFIABLE",
                    "traduction : aucun client pour vérifier l'effet texte_cible")
    p = action["corps"].get("parametres") or {}
    texte, de, vers = p.get("texte"), p.get("de"), p.get("vers")
    if not (isinstance(texte, str) and isinstance(de, str) and isinstance(vers, str)):
        raise Refus("PRECONDITION_FAUSSE", "paramètres de traduction incomplets")
    r = TR.traduire(texte, de, vers, mode="professeur", client=client)
    if not r["ok"]:
        raise Refus("PRECONDITION_FAUSSE", r.get("refus", {}).get("message", "traduction refusée"))
    cible = r.get("texte_cible")
    if not isinstance(cible, str) or not cible:
        raise Refus("EFFET_NON_VERIFIABLE", "texte cible absent ou vide")
    apres = copy.deepcopy(etat) if isinstance(etat, dict) else {}
    apres["traduction"] = {"texte_source": texte, "texte_cible": cible, "de": de, "vers": vers}
    return {
        "etat_apres": apres,
        "effets": [{"code": "texte_cible", "verifie": True,
                    "preuve": {"de": de, "vers": vers, "longueur": len(cible)}}],
    }


HANDLERS: dict[str, Callable[[dict, dict, dict], dict]] = {
    "morpion.jouer": _handler_morpion,
    "maths.calculer": _handler_maths,
    "traduction.traduire": _handler_traduction,
}


# --------------------------------------------------------------------------- l'exécuteur

class Executeur:
    """Exécuteur à journal en mémoire : audit, idempotence, annulation."""

    def __init__(self, handlers: dict[str, Callable] | None = None) -> None:
        self.handlers = dict(HANDLERS)
        if handlers:
            self.handlers.update(handlers)
        self._journal: dict[str, dict] = {}
        self._audit: list[dict] = []

    def _action_complete(self, action: Any) -> dict:
        if not isinstance(action, dict):
            raise Refus("ACTION_INVALIDE", "action : objet RSN-action attendu")
        if action.get("ok") is False or action.get("refus"):
            raise Refus("ACTION_INVALIDE", "action : enveloppe en refus")
        if not isinstance(action.get("corps"), dict):
            raise Refus("ACTION_INVALIDE", "action : corps absent")
        cap_id = action.get("capacite")
        if cap_id is not None and not isinstance(cap_id, str):
            raise Refus("ACTION_INVALIDE",
                        f"capacité non textuelle : {_court(cap_id)}")
        if cap_id is None:
            corps = action["corps"]
            verbe, cible = corps.get("verbe"), corps.get("cible")
            domaine = corps.get("domaine")
            if (not isinstance(verbe, str) or not isinstance(cible, str)
                    or (domaine is not None and not isinstance(domaine, str))):
                raise Refus("ACTION_INVALIDE", "action : verbe/cible/domaine textuels attendus")
            cap = A.resoudre_capacite(verbe, cible, domaine=domaine)
            cap_id = cap["id"]
        try:
            cap = next(c for c in A.charger_capacites() if c["id"] == cap_id)
        except StopIteration as exc:
            raise Refus("ACTION_INVALIDE", f"capacité inconnue : {_court(cap_id)}") from exc
        out = dict(action)
        out["capacite"] = cap_id
        for cle in ("preconditions", "effets", "permissions", "confirmation",
                    "idempotente", "annulable"):
            out.setdefault(cle, cap.get(cle))
        return out

    def executer(self, action: Any, etat: dict | None = None,
                 contexte: dict | None = None) -> dict:
        """Exécute une action ; toute vérification échouée est un refus, l'état ne bouge pas."""
        etat = copy.deepcopy(etat) if isinstance(etat, dict) else {}
        trace: list[dict] = []
        try:
            if contexte is None:
                contexte = {}
            if not isinstance(contexte, dict):
                raise Refus("CONFIG_INVALIDE", "contexte : objet attendu")
            contexte = dict(contexte)
            act = self._action_complete(action)
            cap_id = act["capacite"]
            if cap_id not in self.handlers:
                raise Refus("EFFET_NON_VERIFIABLE", f"aucun handler pour {cap_id!r}")
            # 1. budget
            budget = contexte.get("budget", 1)
            if not isinstance(budget, int) or isinstance(budget, bool):
                raise Refus("BUDGET_INVALIDE", "budget : entier attendu")
            if budget < 1:
                raise Refus("BUDGET_DEPASSE", "budget d'exécution épuisé")
            if budget > 1_000_000:
                raise Refus("BUDGET_INVALIDE", "budget trop grand")
            # 2. permissions
            perms_act = act.get("permissions")
            if perms_act is None:
                perms_act = []
            if (not isinstance(perms_act, list)
                    or any(not isinstance(x, str) for x in perms_act)):
                raise Refus("ACTION_INVALIDE", "permissions d'action : liste de chaînes attendue")
            requises = list(perms_act)
            perms_ctx = contexte.get("permissions")
            if perms_ctx is None:
                perms_ctx = []
            if (not isinstance(perms_ctx, list)
                    or any(not isinstance(x, str) for x in perms_ctx)):
                raise Refus("CONFIG_INVALIDE",
                            "permissions de contexte : liste de chaînes attendue")
            fournies = set(perms_ctx)
            manquantes = [p for p in requises if p not in fournies]
            if manquantes:
                raise Refus("PERMISSION_REFUSEE",
                            f"permission(s) manquante(s) : {', '.join(manquantes)}")
            trace.append({"etape": "permissions", "verifiees": requises})
            # 3. confirmation
            if act.get("confirmation") and not contexte.get("confirmation", False):
                raise Refus("CONFIRMATION_REQUISE", f"{cap_id} exige une confirmation explicite")
            if act.get("confirmation"):
                trace.append({"etape": "confirmation", "recue": True})
            # 4. effets déclarés vérifiables
            effets = act.get("effets")
            if not isinstance(effets, list) or not effets:
                raise Refus("EFFET_NON_VERIFIABLE", "aucun effet déclaré : refus par défaut")
            for e in effets:
                if (not isinstance(e, dict) or not isinstance(e.get("code"), str)
                        or not e.get("code") or not e.get("verifiable")):
                    raise Refus("EFFET_NON_VERIFIABLE",
                                f"effet non vérifiable déclaré : {_court(e)}")
            # 5. idempotence : même action sur le même état → même résultat
            try:
                execution_id = _empreinte_execution(act, etat)
            except (TypeError, ValueError, OverflowError) as exc:
                raise Refus("ACTION_INVALIDE",
                            "action ou état non sérialisable pour l'empreinte") from exc
            if execution_id in self._journal:
                entree = self._journal[execution_id]
                trace.append({"etape": "idempotence", "rejoue": True})
                trace += entree["trace"]
                self._auditer({"execution_id": execution_id, "capacite": cap_id,
                               "rejoue": True, "ok": True})
                return enveloppe("drave.execution", 1, "executer", None, True,
                                 execution_id=execution_id, capacite=cap_id,
                                 action_empreinte=act.get("empreinte"),
                                 etat_avant=copy.deepcopy(etat), etat_apres=entree["etat_apres"],
                                 effets=entree["effets"], permissions=requises,
                                 confirmation_requise=bool(act.get("confirmation")),
                                 rejoue=True, annulable=entree["annulable"],
                                 trace=trace, cout={"etapes": 1, "budget_restant": budget - 1})
            # 6. préconditions + application (handler)
            try:
                r = self.handlers[cap_id](act, etat, contexte)
            except Refus:
                raise
            except Exception as exc:  # noqa: BLE001
                raise Refus("PRECONDITION_FAUSSE",
                            f"handler {cap_id} en échec : {type(exc).__name__}") from exc
            trace.append({"etape": "preconditions", "ok": True})
            etat_apres = r.get("etat_apres")
            if not isinstance(etat_apres, dict):
                raise Refus("EFFET_NON_VERIFIABLE", "handler sans état après")
            observes = r.get("effets") or []
            # 7. vérification des effets : chaque effet déclaré a une preuve vérifiée
            par_code = {e.get("code"): e for e in observes if isinstance(e, dict)}
            verifies = []
            for e in effets:
                obs = par_code.get(e["code"])
                if not obs or not obs.get("verifie") or "preuve" not in obs:
                    raise Refus("EFFET_NON_VERIFIABLE",
                                f"effet {e['code']} non vérifié après exécution")
                verifies.append(obs)
            trace.append({"etape": "effets", "verifies": [e["code"] for e in verifies]})
            annulable = bool(act.get("annulable", False))
            entree = {"etat_avant": copy.deepcopy(etat), "etat_apres": etat_apres,
                      "effets": verifies, "annulable": annulable, "trace": trace}
            self._journal[execution_id] = entree
            self._auditer({"execution_id": execution_id, "capacite": cap_id,
                           "rejoue": False, "ok": True})
            return enveloppe("drave.execution", 1, "executer", None, True,
                             execution_id=execution_id, capacite=cap_id,
                             action_empreinte=act.get("empreinte"),
                             etat_avant=copy.deepcopy(etat), etat_apres=copy.deepcopy(etat_apres),
                             effets=verifies, permissions=requises,
                             confirmation_requise=bool(act.get("confirmation")),
                             rejoue=False, annulable=annulable,
                             trace=trace, cout={"etapes": 1, "budget_restant": budget - 1})
        except Refus as exc:
            cap_aff = _capacite_sure(action)
            self._auditer({"capacite": cap_aff,
                           "rejoue": False, "ok": False, "code": exc.code})
            return enveloppe_refus("drave.execution", 1, "executer", None, exc.vers_dict(),
                                   etat_avant=copy.deepcopy(etat), trace=trace,
                                   capacite=cap_aff)

    def annuler(self, execution_id: str) -> dict:
        """Annule une exécution annulable : rend l'état d'avant et trace l'annulation."""
        if not isinstance(execution_id, str):
            return enveloppe_refus("drave.execution", 1, "annuler", None,
                                   Refus("ANNULATION_INCONNUE",
                                         "exécution inconnue : id non textuel").vers_dict())
        entree = self._journal.get(execution_id)
        if entree is None:
            return enveloppe_refus("drave.execution", 1, "annuler", None,
                                   Refus("ANNULATION_INCONNUE",
                                         f"exécution inconnue : {execution_id!r}").vers_dict())
        if not entree.get("annulable"):
            return enveloppe_refus("drave.execution", 1, "annuler", None,
                                   Refus("ANNULATION_INTERDITE",
                                         "cette action n'est pas annulable").vers_dict(),
                                   execution_id=execution_id)
        self._auditer({"execution_id": execution_id, "annulation": True, "ok": True})
        return enveloppe("drave.execution", 1, "annuler", None, True,
                         execution_id=execution_id, etat_avant=entree["etat_apres"],
                         etat_apres=entree["etat_avant"], annulable=False, rejoue=False,
                         trace=[{"etape": "annulation", "execution_id": execution_id}])

    def _auditer(self, entree: dict) -> None:
        self._audit.append(dict(entree))

    def audit(self) -> dict:
        return enveloppe("drave.execution", 1, "audit", None, True,
                         journal=list(self._audit), trace=[{"etape": "audit"}],
                         cout={"entrees": len(self._audit)})


# --------------------------------------------------------------------------- mesure et porte

def _perms(action: dict) -> list[str]:
    return list(action.get("permissions") or [])


def _action_morpion(case: int) -> dict:
    return A.interpreter(f"jouer case:{case}", "commande-console")


def _action_maths(formule: str) -> dict:
    surface = json.dumps({"domaine": "maths", "verbe": "calculer",
                          "cible": f"formule:{formule}", "parametres": {}},
                         ensure_ascii=False)
    return A.interpreter(surface, "requete-http")


def _action_trad(texte: str = "Le chat dort.") -> dict:
    return A.interpreter(f"traduire texte de=fr vers=en texte='{texte}'", "commande-console")


def mesurer() -> dict:
    etat_morpion = MO.lire(".../.../...")["etat"]
    exec_ = Executeur()
    morpion_ok = effets_ok = idem_ok = annul_ok = 0
    for case in (0, 2, 4, 8):
        act = _action_morpion(case)
        r = exec_.executer(act, etat_morpion, {"permissions": _perms(act)})
        if r["ok"]:
            morpion_ok += 1
            effets_ok += int(bool(r["effets"] and r["effets"][0]["verifie"]))
            r2 = exec_.executer(act, etat_morpion, {"permissions": _perms(act)})
            idem_ok += int(bool(r2["ok"] and r2.get("rejoue")
                                and r2["etat_apres"] == r["etat_apres"]))
            a = exec_.annuler(r["execution_id"])
            annul_ok += int(bool(a["ok"] and a["etat_apres"] == etat_morpion))
    maths_ok = 0
    for formule in (r"\frac{1}{3}+\frac{1}{6}", "2^{-3}", r"\sqrt{144}", r"\pi"):
        act = _action_maths(formule)
        r = exec_.executer(act, {}, {"permissions": _perms(act)})
        if r["ok"]:
            maths_ok += 1
            effets_ok += int(bool(r["effets"] and r["effets"][0]["verifie"]))
            r2 = exec_.executer(act, {}, {"permissions": _perms(act)})
            idem_ok += int(bool(r2["ok"] and r2.get("rejoue")
                                and r2["etat_apres"] == r["etat_apres"]))
    faux = lambda t, de, v: {"texte": f"[{de}>{v}] {t}", "modele": {"nom": "faux", "version": "1"}}
    trad_ok = 0
    for texte in ("Le chat dort.", "The cat sleeps."):
        act = _action_trad(texte)
        r = exec_.executer(act, {}, {"permissions": _perms(act), "confirmation": True,
                                     "client": faux})
        if r["ok"]:
            trad_ok += 1
            effets_ok += int(bool(r["effets"] and r["effets"][0]["verifie"]))
            r2 = exec_.executer(act, {}, {"permissions": _perms(act), "confirmation": True,
                                           "client": faux})
            idem_ok += int(bool(r2["ok"] and r2.get("rejoue")
                                and r2["etat_apres"] == r["etat_apres"]))
    # refus
    e2 = Executeur()
    act_m = _action_morpion(0)
    act_t = _action_trad()
    act_x = _action_maths("1+1")
    refus_cas = {
        "permission_absente": (act_m, etat_morpion, {}),
        "confirmation_requise": (act_t, {}, {"permissions": _perms(act_t)}),
        "effet_non_verifiable": (act_t, {}, {"permissions": _perms(act_t), "confirmation": True}),
        "budget_depasse": (act_x, {}, {"permissions": _perms(act_x), "budget": 0}),
        "precondition_fausse": (act_m, MO.lire("X../.../...")["etat"], {"permissions": _perms(act_m)}),
    }
    refus = {}
    for nom, (act, etat, ctx) in refus_cas.items():
        r = e2.executer(act, etat, ctx)
        attendu = {"permission_absente": "PERMISSION_REFUSEE",
                   "confirmation_requise": "CONFIRMATION_REQUISE",
                   "effet_non_verifiable": "EFFET_NON_VERIFIABLE",
                   "budget_depasse": "BUDGET_DEPASSE",
                   "precondition_fausse": "PRECONDITION_FAUSSE"}[nom]
        refus[nom] = bool(not r["ok"] and r.get("refus", {}).get("code") == attendu)
    # annulation interdite (maths) et inconnue
    r_m = e2.executer(act_x, {}, {"permissions": _perms(act_x)})
    ann_interdite = e2.annuler(r_m["execution_id"])
    refus["annulation_interdite"] = bool(not ann_interdite["ok"]
                                          and ann_interdite["refus"]["code"] == "ANNULATION_INTERDITE")
    ann_inconnue = e2.annuler("inconnu")
    refus["annulation_inconnue"] = bool(not ann_inconnue["ok"]
                                         and ann_inconnue["refus"]["code"] == "ANNULATION_INCONNUE")
    # audit + rejeu : même séquence sur deux exécuteurs neufs
    def sequence(ex: Executeur) -> list[dict]:
        out = []
        for case in (0, 4):
            a = _action_morpion(case)
            out.append(ex.executer(a, etat_morpion, {"permissions": _perms(a)}))
        return out
    rejeu = bool(_canon_json_ann(sequence(Executeur())) == _canon_json_ann(sequence(Executeur())))
    return {
        "schema": "drave.mesure.executeur",
        "version": 1,
        "morpion_ok": morpion_ok, "morpion_total": 4,
        "maths_ok": maths_ok, "maths_total": 4,
        "traduction_ok": trad_ok, "traduction_total": 2,
        "executions_ok": morpion_ok + maths_ok + trad_ok,
        "executions_total": 10,
        "effets_verifies": effets_ok,
        "idempotence": idem_ok,
        "annulations_ok": annul_ok,
        "refus": refus,
        "rejeu": rejeu,
        "audit_entrees": len(e2.audit()["journal"]),
    }


def porte() -> int:
    erreurs: list[str] = []
    etat = MO.lire(".../.../...")["etat"]
    ex = Executeur()
    act = _action_morpion(0)
    r = ex.executer(act, etat, {"permissions": _perms(act)})
    if not (r["ok"] and r["effets"] and r["effets"][0]["verifie"] and r.get("annulable")):
        erreurs.append(f"exécution morpion : {r}")
    else:
        r2 = ex.executer(act, etat, {"permissions": _perms(act)})
        if not (r2["ok"] and r2.get("rejoue") and r2["etat_apres"] == r["etat_apres"]):
            erreurs.append("idempotence : rejeu différent")
        a = ex.annuler(r["execution_id"])
        if not (a["ok"] and a["etat_apres"] == etat):
            erreurs.append(f"annulation : {a.get('refus')}")
    act_x = _action_maths("1+1")
    rm = ex.executer(act_x, {}, {"permissions": _perms(act_x)})
    if not rm["ok"]:
        erreurs.append(f"maths : {rm.get('refus')}")
    if ex.annuler(rm["execution_id"])["ok"]:
        erreurs.append("annulation d'une action non annulable acceptée")
    act_t = _action_trad()
    for nom, a, etat_, ctx, code in (
        ("permission", act_t, {}, {}, "PERMISSION_REFUSEE"),
        ("confirmation", act_t, {}, {"permissions": _perms(act_t)}, "CONFIRMATION_REQUISE"),
        ("effet non vérifiable", act_t, {}, {"permissions": _perms(act_t), "confirmation": True},
         "EFFET_NON_VERIFIABLE"),
        ("précondition", act, MO.lire("X../.../...")["etat"], {"permissions": _perms(act)},
         "PRECONDITION_FAUSSE"),
    ):
        rr = ex.executer(a, etat_, ctx)
        if rr["ok"] or rr.get("refus", {}).get("code") != code:
            erreurs.append(f"refus {nom} : attendu {code}, obtenu {rr.get('refus')}")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print("  ✅ porte exécuteur verte : permissions, confirmation, effets vérifiés, audit, idempotence, annulation")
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
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  mesure exécuteur : {m['executions_ok']}/{m['executions_total']} exécutions, "
              f"effets vérifiés {m['effets_verifies']}/{m['executions_ok']}, "
              f"idempotence {m['idempotence']}/{m['executions_ok']}, annulations {m['annulations_ok']}/4")
        print(f"  refus justes {sum(1 for v in m['refus'].values() if v)}/{len(m['refus'])}"
              f" · rejeu {m['rejeu']} · audit {m['audit_entrees']} entrées")
        print(f"  écrit : {p}")
        return 0
    if a.demo:
        etat = MO.lire(".../.../...")["etat"]
        act = _action_morpion(0)
        ex = Executeur()
        r = ex.executer(act, etat, {"permissions": _perms(act)})
        print(json.dumps({"ok": r["ok"], "effets": r.get("effets"),
                          "etat_apres": r.get("etat_apres")}, ensure_ascii=False))
        return 0
    print("usage : --porte | --mesure JSON | --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
