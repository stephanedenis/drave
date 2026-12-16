#!/usr/bin/env python3
"""interaction.py — I03 : le protocole d'interaction (état + événement → état/action/refus).

Un **état** est une RSN plurielle : des candidats (corps canonique, annotation, statut,
provenance, score), un parent, une profondeur, un budget, un statut et une empreinte (hash des
empreintes des candidats triées). Un **événement** est typé : `demande`, `choix`,
`confirmation`, `interruption`, `annulation`. Le protocole tient la clarification,
la confirmation, l'arrêt explicite, l'historique et le rejeu ; il ne dépend d'aucun transport.
Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md)
§ 3.3 ; fiche [`I03-interaction.md`](../../docs/pilotage/backlog/I03-interaction.md).

Usage :
  python3 -m tools.interactions.interaction --porte
  python3 -m tools.interactions.interaction --mesure reports/i03-interaction.json
  python3 -m tools.interactions.interaction --demo
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus, valide_annotation, valide_corps,
)

STATUTS = ("ouvert", "settled", "contradictoire", "epuise", "clarification",
           "confirmation", "interrompu")
TYPES_EVENEMENT = ("demande", "choix", "confirmation", "interruption", "annulation")
CLES_EVENEMENT = {
    "demande": {"type", "surface", "format", "candidats", "domaine"},
    "choix": {"type", "choix"},
    "confirmation": {"type", "confirme"},
    "interruption": {"type"},
    "annulation": {"type"},
}


def empreinte_etat(candidats: list[dict]) -> str:
    """L'empreinte d'un état : le hash des empreintes des candidats, triées."""
    return hashlib.sha256("".join(sorted(c["empreinte"] for c in candidats)).encode("utf-8")).hexdigest()


def _candidat(action: dict, indice: int) -> dict:
    """Un candidat à partir d'une action interprétée (enveloppe `drave.action`)."""
    corps = action.get("corps")
    if not isinstance(corps, dict):
        raise Refus("CANDIDAT_INVALIDE", "candidat sans corps d'action")
    valide_corps(corps)
    annotation = valide_annotation(action.get("annotation"))
    annotation = dict(annotation)
    annotation["capacite"] = action.get("capacite")
    return {
        "id": f"c{indice}",
        "corps": corps,
        "empreinte": empreinte(corps),
        "annotation": annotation,
        "statut": "hypothese",
        "provenance": {"operateur": "interaction.demande", "capacite": action.get("capacite"),
                       "format": action.get("format")},
        "score": 0.5,
        "capacite": action.get("capacite"),
        "confirmation": bool(action.get("confirmation")),
        "action": {
            "corps": corps,
            "empreinte": action.get("empreinte") or empreinte(corps),
            "annotation": annotation,
            "capacite": action.get("capacite"),
            "statut": action.get("statut", "hypothese"),
            "preconditions": action.get("preconditions", []),
            "effets": action.get("effets", []),
            "permissions": action.get("permissions", []),
            "confirmation": bool(action.get("confirmation")),
            "idempotente": action.get("idempotente"),
            "annulable": action.get("annulable"),
        },
    }


class Session:
    """Une session d'interaction : un état courant, une pile d'états, un budget."""

    def __init__(self, max_noeuds: int = 50) -> None:
        if not isinstance(max_noeuds, int) or max_noeuds < 1:
            raise Refus("BUDGET_INVALIDE", "max_noeuds doit être un entier >= 1")
        self.max_noeuds = int(max_noeuds)
        self._seq = 0
        self._etats: dict[str, dict] = {}
        self._pile: list[str] = []
        etat = self._nouvel_etat(None, [], "ouvert", 0, [], "racine")
        self._courant = etat["id"]
        self._pile.append(self._courant)

    def _nouvel_etat(self, parent: str | None, candidats: list[dict], statut: str,
                     profondeur: int, justification: list[str], origine: str) -> dict:
        self._seq += 1
        sid = f"s{self._seq}"
        self._etats[sid] = {
            "id": sid, "parent": parent, "profondeur": int(profondeur),
            "budget": {"noeuds": min(self._seq - 1, self.max_noeuds), "max": self.max_noeuds},
            "statut": statut, "candidats": candidats,
            "frontiere": [sid], "justification": list(justification),
            "empreinte": empreinte_etat(candidats),
            "origine": origine,
        }
        return self._etats[sid]

    def courant(self) -> dict:
        return json.loads(json.dumps(self._etats[self._courant], ensure_ascii=False))

    def _refus(self, code: str, message: str, trace: list[dict], cout: dict | None = None) -> dict:
        return enveloppe_refus("drave.interaction", 1, "evenement", None,
                               Refus(code, message).vers_dict(), trace=trace, cout=cout,
                               etat=self.courant(), sequence=self._seq)

    def _action_de(self, cand: dict) -> dict:
        return json.loads(json.dumps(cand["action"], ensure_ascii=False))

    def evenement(self, evt: dict) -> dict:
        """Traite un événement typé ; rend l'enveloppe de transition (jamais d'exception)."""
        trace: list[dict] = []
        try:
            if not isinstance(evt, dict) or "type" not in evt:
                raise Refus("EVENEMENT_INVALIDE", "événement : objet avec champ type attendu")
            typ = evt["type"]
            if typ not in TYPES_EVENEMENT:
                raise Refus("EVENEMENT_INCONNU", f"type d'événement inconnu : {typ!r}")
            inconnues = set(evt) - CLES_EVENEMENT[typ]
            if inconnues:
                raise Refus("EVENEMENT_INVALIDE", f"clé(s) d'événement inconnue(s) : {sorted(inconnues)}")
            courant = self._etats[self._courant]
            if courant["statut"] in ("epuise", "interrompu") and typ != "annulation":
                raise Refus("SESSION_ARRETEE", f"session {courant['statut']} : plus d'événement")
            if courant["budget"]["noeuds"] >= self.max_noeuds:
                self._courant = self._nouvel_etat(courant["id"], courant["candidats"],
                                                  "epuise", courant["profondeur"],
                                                  courant["justification"] + ["budget depasse"],
                                                  "budget")["id"]
                self._pile.append(self._courant)
                raise Refus("BUDGET_DEPASSE", f"budget de {self.max_noeuds} nœuds atteint")
            if typ == "demande":
                return self._demande(evt, trace)
            if typ == "choix":
                return self._choix(evt, trace)
            if typ == "confirmation":
                return self._confirmation(evt, trace)
            if typ == "interruption":
                etat = self._nouvel_etat(courant["id"], courant["candidats"], "interrompu",
                                         courant["profondeur"] + 1,
                                         courant["justification"] + ["interruption"],
                                         "interruption")
                self._courant = etat["id"]
                self._pile.append(etat["id"])
                return enveloppe("drave.interaction", 1, "evenement", None, True,
                                 etat=self.courant(), trace=trace + [{"etape": "interruption"}],
                                 sequence=self._seq)
            if typ == "annulation":
                if courant["parent"] is None:
                    raise Refus("RIEN_A_ANNULER", "l'état racine n'a pas de parent")
                parent = self._etats[courant["parent"]]
                etat = self._nouvel_etat(parent["id"], parent["candidats"], "ouvert",
                                         parent["profondeur"],
                                         parent["justification"] + [f"annulation de {courant['id']}"],
                                         "annulation")
                self._courant = etat["id"]
                self._pile.append(etat["id"])
                return enveloppe("drave.interaction", 1, "evenement", None, True,
                                 etat=self.courant(),
                                 trace=trace + [{"etape": "annulation", "de": courant["id"],
                                                 "vers": parent["id"]}],
                                 sequence=self._seq)
            raise Refus("EVENEMENT_INCONNU", f"type d'événement inconnu : {typ!r}")
        except Refus as exc:
            return self._refus(exc.code, exc.message, trace)
        except (ValueError, TypeError, KeyError) as exc:
            return self._refus("EVENEMENT_INVALIDE", f"événement invalide : {exc}", trace)

    def _demande(self, evt: dict, trace: list[dict]) -> dict:
        courant = self._etats[self._courant]
        if "candidats" in evt:
            bruts = evt["candidats"]
            if not isinstance(bruts, list) or not bruts:
                raise Refus("CANDIDAT_INVALIDE", "candidats doit être une liste non vide")
            actions_res = []
            for b in bruts:
                if not isinstance(b, dict) or not b.get("ok", False):
                    raise Refus("CANDIDAT_INVALIDE", "candidat : enveloppe d'action valide attendue")
                actions_res.append(b)
            trace.append({"etape": "demande", "source": "candidats", "n": len(actions_res)})
        else:
            if "surface" not in evt or "format" not in evt:
                raise Refus("EVENEMENT_INVALIDE", "demande : surface et format, ou candidats")
            r = A.interpreter(evt["surface"], evt["format"], domaine=evt.get("domaine"))
            if not r["ok"]:
                raise Refus(r["refus"]["code"], r["refus"]["message"])
            actions_res = [r]
            trace.append({"etape": "demande", "source": "surface", "format": evt["format"]})
        # dédoublonne par empreinte d'action ; l'ordre est stable
        vus, uniques = set(), []
        for r in actions_res:
            e = r.get("empreinte") or empreinte(r["corps"])
            if e not in vus:
                vus.add(e)
                uniques.append(r)
        candidats = [_candidat(r, i + 1) for i, r in enumerate(uniques)]
        if len(candidats) > 1:
            etat = self._nouvel_etat(courant["id"], candidats, "clarification",
                                     courant["profondeur"] + 1,
                                     courant["justification"] + ["ambiguite:clarification"],
                                     "demande")
            self._courant = etat["id"]
            self._pile.append(etat["id"])
            clarification = {
                "question": "plusieurs actions possibles : choisir un candidat",
                "candidats": [{"id": c["id"], "capacite": c["capacite"],
                               "corps": c["corps"], "empreinte": c["empreinte"]}
                              for c in candidats],
            }
            return enveloppe("drave.interaction", 1, "evenement", None, True,
                             etat=self.courant(), clarification=clarification,
                             trace=trace + [{"etape": "clarification", "n": len(candidats)}],
                             sequence=self._seq)
        cand = candidats[0]
        if cand["confirmation"]:
            etat = self._nouvel_etat(courant["id"], [cand], "confirmation",
                                     courant["profondeur"] + 1,
                                     courant["justification"] + ["confirmation requise"],
                                     "demande")
            self._courant = etat["id"]
            self._pile.append(etat["id"])
            return enveloppe("drave.interaction", 1, "evenement", None, True,
                             etat=self.courant(),
                             confirmation={"requise": True, "capacite": cand["capacite"],
                                           "corps": cand["corps"],
                                           "message": "confirmer l'action avant exécution"},
                             trace=trace + [{"etape": "confirmation_requise"}],
                             sequence=self._seq)
        etat = self._nouvel_etat(courant["id"], [cand], "settled",
                                 courant["profondeur"] + 1,
                                 courant["justification"] + ["candidat unique", "capacite resolue"],
                                 "demande")
        self._courant = etat["id"]
        self._pile.append(etat["id"])
        return enveloppe("drave.interaction", 1, "evenement", None, True,
                         etat=self.courant(), action=self._action_de(cand),
                         trace=trace + [{"etape": "settled", "capacite": cand["capacite"]}],
                         sequence=self._seq)

    def _choix(self, evt: dict, trace: list[dict]) -> dict:
        courant = self._etats[self._courant]
        if courant["statut"] != "clarification":
            raise Refus("CHOIX_SANS_ATTENTE", "aucune clarification en attente")
        choix = evt.get("choix")
        if not isinstance(choix, str):
            raise Refus("EVENEMENT_INVALIDE", "choix doit être un identifiant de candidat")
        cand = next((c for c in courant["candidats"] if c["id"] == choix), None)
        if cand is None:
            raise Refus("CHOIX_INCONNU", f"candidat inconnu : {choix!r}")
        trace.append({"etape": "choix", "id": choix})
        if cand["confirmation"]:
            etat = self._nouvel_etat(courant["id"], [cand], "confirmation",
                                     courant["profondeur"] + 1,
                                     courant["justification"] + [f"choix:{choix}", "confirmation requise"],
                                     "choix")
            self._courant = etat["id"]
            self._pile.append(etat["id"])
            return enveloppe("drave.interaction", 1, "evenement", None, True,
                             etat=self.courant(),
                             confirmation={"requise": True, "capacite": cand["capacite"],
                                           "corps": cand["corps"]},
                             trace=trace + [{"etape": "confirmation_requise"}],
                             sequence=self._seq)
        etat = self._nouvel_etat(courant["id"], [cand], "settled",
                                 courant["profondeur"] + 1,
                                 courant["justification"] + [f"choix:{choix}"],
                                 "choix")
        self._courant = etat["id"]
        self._pile.append(etat["id"])
        return enveloppe("drave.interaction", 1, "evenement", None, True,
                         etat=self.courant(), action=self._action_de(cand),
                         trace=trace + [{"etape": "settled", "capacite": cand["capacite"]}],
                         sequence=self._seq)

    def _confirmation(self, evt: dict, trace: list[dict]) -> dict:
        courant = self._etats[self._courant]
        if courant["statut"] != "confirmation":
            raise Refus("CONFIRMATION_SANS_ATTENTE", "aucune confirmation en attente")
        confirme = evt.get("confirme")
        if not isinstance(confirme, bool):
            raise Refus("EVENEMENT_INVALIDE", "confirme doit être un booléen")
        cand = courant["candidats"][0]
        if confirme:
            etat = self._nouvel_etat(courant["id"], [cand], "settled",
                                     courant["profondeur"] + 1,
                                     courant["justification"] + ["confirmation acceptee"],
                                     "confirmation")
            self._courant = etat["id"]
            self._pile.append(etat["id"])
            return enveloppe("drave.interaction", 1, "evenement", None, True,
                             etat=self.courant(), action=self._action_de(cand),
                             trace=trace + [{"etape": "confirmation", "acceptee": True}],
                             sequence=self._seq)
        etat = self._nouvel_etat(courant["id"], [cand], "ouvert",
                                 courant["profondeur"] + 1,
                                 courant["justification"] + ["confirmation refusee"],
                                 "confirmation")
        self._courant = etat["id"]
        self._pile.append(etat["id"])
        return enveloppe_refus("drave.interaction", 1, "evenement", None,
                               Refus("CONFIRMATION_REFUSEE", "confirmation refusée").vers_dict(),
                               trace=trace + [{"etape": "confirmation", "acceptee": False}],
                               etat=self.courant(), sequence=self._seq)


def rejouer(evenements: list[dict], max_noeuds: int = 50) -> list[dict]:
    """Rejoue une séquence d'événements sur une session neuve (déterminisme)."""
    s = Session(max_noeuds=max_noeuds)
    return [s.evenement(e) for e in evenements]


# --------------------------------------------------------------------------- mesure et porte

def _actions_mesure() -> list[dict]:
    return A._actions_mesure()


def mesurer() -> dict:
    actions = _actions_mesure()
    surfaces_formats = A.FORMATS_ACTION
    demandes = fermes = confirmations = 0
    invariance = 0
    par_action = []
    for act in actions:
        surfaces = A._surfaces(act)
        emps = []
        for fid in surfaces_formats:
            s = Session()
            r = s.evenement({"type": "demande", "surface": surfaces[fid], "format": fid})
            demandes += 1
            if not r["ok"] or r["etat"]["statut"] != "confirmation" and r["etat"]["statut"] != "settled":
                continue
            if r["etat"]["statut"] == "confirmation":
                confirmations += 1
                rc = s.evenement({"type": "confirmation", "confirme": True})
                if not rc["ok"] or rc["etat"]["statut"] != "settled":
                    continue
                action = rc["action"]
            else:
                action = r["action"]
            if action:
                emps.append(action["empreinte"])
                fermes += 1
        if len(emps) == len(surfaces_formats) and len(set(emps)) == 1:
            invariance += 1
        par_action.append({"empreinte": emps[0] if emps else None})
    # clarification : deux candidats distincts
    ra = A.interpreter("jouer case:4", "commande-console")
    rb = A.interpreter("calculer formule:1/2+1/3", "commande-console")
    s = Session()
    r = s.evenement({"type": "demande", "candidats": [ra, rb]})
    clarification = bool(r["ok"] and r["etat"]["statut"] == "clarification"
                         and r.get("clarification"))
    choix = s.evenement({"type": "choix", "choix": "c1"})
    choix_ok = bool(choix["ok"] and choix["etat"]["statut"] == "settled" and choix.get("action"))
    # annulation
    s2 = Session()
    s2.evenement({"type": "demande", "surface": "jouer case:0", "format": "commande-console"})
    av = s2.courant()
    ann = s2.evenement({"type": "annulation"})
    annulation = bool(ann["ok"] and ann["etat"]["parent"] == av["parent"]
                      and ann["etat"]["candidats"] == [])
    # interruption
    s3 = Session()
    int_ = s3.evenement({"type": "interruption"})
    interruption = bool(int_["ok"] and int_["etat"]["statut"] == "interrompu")
    # budget
    s4 = Session(max_noeuds=1)
    s4.evenement({"type": "demande", "surface": "jouer case:0", "format": "commande-console"})
    bud = s4.evenement({"type": "demande", "surface": "jouer case:1", "format": "commande-console"})
    budget_ok = bool(not bud["ok"] and bud.get("refus", {}).get("code") == "BUDGET_DEPASSE")
    # refus
    refus_cas = {
        "evenement_inconnu": (Session(), {"type": "manger"}, "EVENEMENT_INCONNU"),
        "evenement_invalide": (Session(), {"type": "demande"}, "EVENEMENT_INVALIDE"),
        "confirmation_sans_attente": (Session(), {"type": "confirmation", "confirme": True}, "CONFIRMATION_SANS_ATTENTE"),
        "choix_sans_attente": (Session(), {"type": "choix", "choix": "c1"}, "CHOIX_SANS_ATTENTE"),
        "annulation_racine": (Session(), {"type": "annulation"}, "RIEN_A_ANNULER"),
        "action_invalide": (Session(), {"type": "demande", "surface": "voler case:0", "format": "commande-console"}, "ACTION_INCONNUE"),
    }
    refus = {}
    for nom, (sess, evt, attendu) in refus_cas.items():
        r = sess.evenement(evt)
        refus[nom] = bool(not r["ok"] and r.get("refus", {}).get("code") == attendu)
    # rejeu : sequence fixe sur deux sessions
    seq = [
        {"type": "demande", "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
         "format": "commande-console"},
        {"type": "confirmation", "confirme": True},
    ]
    r1 = rejouer(seq)
    r2 = rejouer(seq)
    rejeu = bool(json.dumps(r1, ensure_ascii=False, sort_keys=True)
                 == json.dumps(r2, ensure_ascii=False, sort_keys=True))
    return {
        "schema": "drave.mesure.interaction",
        "version": 1,
        "actions": len(actions),
        "formats": list(surfaces_formats),
        "demandes": demandes,
        "actions_fermes": fermes,
        "confirmations_requises": confirmations,
        "invariance_actions": invariance,
        "clarification": clarification,
        "choix_ok": choix_ok,
        "annulation": annulation,
        "interruption": interruption,
        "budget": budget_ok,
        "refus": refus,
        "rejeu": rejeu,
    }


def porte() -> int:
    erreurs: list[str] = []
    # demande simple → settled avec action
    s = Session()
    r = s.evenement({"type": "demande", "surface": "jouer case:4", "format": "commande-console"})
    if not (r["ok"] and r["etat"]["statut"] == "settled" and r.get("action")):
        erreurs.append(f"demande simple : {r}")
    elif r["etat"]["justification"] == []:
        erreurs.append("état settled sans justification")
    # confirmation puis acceptation
    s2 = Session()
    r = s2.evenement({"type": "demande", "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
                      "format": "commande-console"})
    if not (r["ok"] and r["etat"]["statut"] == "confirmation" and r.get("confirmation")):
        erreurs.append(f"confirmation requise : {r}")
    else:
        rc = s2.evenement({"type": "confirmation", "confirme": True})
        if not (rc["ok"] and rc["etat"]["statut"] == "settled" and rc.get("action")):
            erreurs.append(f"confirmation acceptée : {rc}")
    # clarification par deux candidats puis choix
    s3 = Session()
    ra = A.interpreter("jouer case:4", "commande-console")
    rb = A.interpreter("calculer formule:1/2", "commande-console")
    r = s3.evenement({"type": "demande", "candidats": [ra, rb]})
    if not (r["ok"] and r["etat"]["statut"] == "clarification" and r.get("clarification")):
        erreurs.append(f"clarification : {r}")
    else:
        rc = s3.evenement({"type": "choix", "choix": "c1"})
        if not (rc["ok"] and rc["etat"]["statut"] == "settled"):
            erreurs.append(f"choix : {rc}")
    # annulation
    s4 = Session()
    s4.evenement({"type": "demande", "surface": "jouer case:0", "format": "commande-console"})
    r = s4.evenement({"type": "annulation"})
    if not (r["ok"] and r["etat"]["candidats"] == []):
        erreurs.append(f"annulation : {r}")
    # interruption
    s5 = Session()
    r = s5.evenement({"type": "interruption"})
    if not (r["ok"] and r["etat"]["statut"] == "interrompu"):
        erreurs.append(f"interruption : {r}")
    # refus
    for sess, evt, code in (
        (Session(), {"type": "confirmation", "confirme": True}, "CONFIRMATION_SANS_ATTENTE"),
        (Session(), {"type": "choix", "choix": "c1"}, "CHOIX_SANS_ATTENTE"),
        (Session(), {"type": "annulation"}, "RIEN_A_ANNULER"),
        (Session(), {"type": "manger"}, "EVENEMENT_INCONNU"),
        (Session(), {"type": "demande", "surface": "voler case:0", "format": "commande-console"}, "ACTION_INCONNUE"),
    ):
        r = sess.evenement(evt)
        if r["ok"] or r.get("refus", {}).get("code") != code:
            erreurs.append(f"refus {code} : {r.get('refus')}")
    if erreurs:
        for e in erreurs:
            print(f"  ❌ {e}")
        return 1
    print("  ✅ porte interaction verte : états, clarification, confirmation, annulation, interruption, refus")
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
        print(f"  mesure interaction : {m['demandes']} demandes, {m['actions_fermes']} actions, "
              f"{m['confirmations_requises']} confirmations, invariance {m['invariance_actions']}/{m['actions']}")
        print(f"  clarification {m['clarification']} · choix {m['choix_ok']} · annulation {m['annulation']}"
              f" · interruption {m['interruption']} · budget {m['budget']} · rejeu {m['rejeu']}")
        print(f"  refus justes {sum(1 for v in m['refus'].values() if v)}/{len(m['refus'])}")
        print(f"  écrit : {path}")
        return 0
    if a.demo:
        s = Session()
        for evt in (
            {"type": "demande", "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
             "format": "commande-console"},
            {"type": "confirmation", "confirme": True},
        ):
            r = s.evenement(evt)
            print(json.dumps({"ok": r["ok"], "statut": r["etat"]["statut"],
                              "refus": r.get("refus"), "action": (r.get("action") or {}).get("corps")},
                             ensure_ascii=False))
        return 0
    print("usage : --porte | --mesure JSON | --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
