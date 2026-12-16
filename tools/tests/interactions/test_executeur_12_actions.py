#!/usr/bin/env python3
"""test_executeur_12_actions.py — A263 : les 12 actions canoniques dans l'exécuteur (I04).

Pour chacune des 12 actions canoniques de ``actions._actions_mesure()`` (4 morpion, 4 maths,
4 traduction), construit l'action RSN et un état RSN adapté, puis vérifie l'exécution ou le
refus nommé, les refus de permission/confirmation/effet/budget, l'idempotence et les contrôles
négatifs d'action invalide.

L'API réelle de l'exécuteur est ``Executeur().executer(action, etat, contexte)`` : les permissions,
la confirmation, le budget et le client de traduction sont portés par le dictionnaire ``contexte``.
"""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402

CODES_REFUS_NOMMES = {
    "ACTION_INVALIDE",
    "ACTION_INCONNUE",
    "ACTION_AMBIGUE",
    "CIBLE_INVALIDE",
    "BUDGET_DEPASSE",
    "BUDGET_INVALIDE",
    "PERMISSION_REFUSEE",
    "CONFIRMATION_REQUISE",
    "EFFET_NON_VERIFIABLE",
    "PRECONDITION_FAUSSE",
    "CAPACITE_ABSENTE",
}


def _client_faux(texte: str, de: str, vers: str) -> dict:
    """Client de traduction déterministe, sans réseau (même forme que la mesure I04)."""
    return {"texte": f"[{de}>{vers}] {texte}", "modele": {"nom": "faux", "version": "1"}}


def _action_rsn(spec: dict) -> dict:
    """Interprète un descripteur canonique comme requête HTTP → action RSN complète."""
    surface = json.dumps(
        {"domaine": spec["domaine"], "verbe": spec["verbe"],
         "cible": spec["cible"], "parametres": spec["parametres"]},
        ensure_ascii=False,
    )
    return A.interpreter(surface, "requete-http")


def _capacite(act: dict) -> dict:
    return next(c for c in A.charger_capacites() if c["id"] == act["capacite"])


def _permissions_capacite(act: dict) -> list[str]:
    return list(_capacite(act).get("permissions") or [])


def _etat_morpion() -> dict:
    """État RSN neuf de morpion : grille 3×3 vide, trait au joueur X."""
    return {
        "jeu": "morpion",
        "nature": "etat",
        "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
    }


def _etat_maths(spec: dict) -> dict:
    cible = str(spec.get("cible") or "")
    formule = cible[len("formule:"):] if cible.startswith("formule:") else cible
    return {
        "domaine": "maths",
        "nature": "etat",
        "corps": {"formule": formule},
        "maths": {"formule": formule},
    }


def _etat_traduction(spec: dict) -> dict:
    params = dict(spec.get("parametres") or {})
    return {
        "domaine": "traduction",
        "nature": "etat",
        "corps": {
            "texte": params.get("texte"),
            "de": params.get("de"),
            "vers": params.get("vers"),
        },
    }


def _etat_pour(spec: dict) -> dict:
    domaine = spec["domaine"]
    if domaine == "morpion":
        return _etat_morpion()
    if domaine == "maths":
        return _etat_maths(spec)
    if domaine == "traduction":
        return _etat_traduction(spec)
    raise AssertionError(f"domaine canonique inconnu : {domaine!r}")


def _contexte(act: dict, *, confirmation: bool = True, budget: int = 10,
              permissions: list[str] | None = None,
              avec_client: bool = True) -> dict:
    ctx: dict = {
        "permissions": (_permissions_capacite(act) if permissions is None
                        else list(permissions)),
        "budget": budget,
    }
    if confirmation:
        ctx["confirmation"] = True
    if avec_client and act["corps"]["domaine"] == "traduction":
        ctx["client"] = _client_faux
    return ctx


class TestExecuteur12Actions(unittest.TestCase):
    def setUp(self):
        self.specs = list(A._actions_mesure())

    def _appeler(self, ex: E.Executeur, action, etat: dict, ctx: dict) -> dict:
        try:
            return ex.executer(action, etat, ctx)
        except Exception as exc:  # noqa: BLE001
            self.fail(f"exception inattendue de executer : {type(exc).__name__}: {exc}")

    def _verifier_enveloppe(self, r: dict) -> None:
        self.assertIsInstance(r, dict)
        self.assertIn("ok", r)
        self.assertIsInstance(r.get("ok"), bool)

    def _verifier_refus(self, r: dict, code: str | None = None) -> None:
        self._verifier_enveloppe(r)
        self.assertIs(r.get("ok"), False, r)
        refus = r.get("refus")
        self.assertIsInstance(refus, dict)
        self.assertIn(refus.get("code"), CODES_REFUS_NOMMES, refus)
        if code is not None:
            self.assertEqual(refus.get("code"), code, refus)

    def test_12_actions_canoniques_execution_ou_refus_nomme(self):
        self.assertEqual(len(self.specs), 12)
        for indice, spec in enumerate(self.specs, 1):
            with self.subTest(action=indice, domaine=spec["domaine"], cible=spec["cible"]):
                act = _action_rsn(spec)
                self._verifier_enveloppe(act)
                self.assertIs(act.get("ok"), True, act)
                etat = _etat_pour(spec)
                ctx = _contexte(act, confirmation=True, budget=10)
                ex = E.Executeur()
                r = self._appeler(ex, act, etat, ctx)
                self._verifier_enveloppe(r)
                if r["ok"]:
                    self.assertIsInstance(r.get("effets"), list)
                    self.assertTrue(r["effets"], "succès sans effet vérifié")
                    for effet in r["effets"]:
                        self.assertIsInstance(effet, dict)
                        self.assertIs(effet.get("verifie"), True, effet)
                    self.assertIn("etat_apres", r)
                    self.assertIsInstance(r.get("etat_apres"), dict)
                    self.assertTrue(r.get("execution_id"))
                    self.assertIsInstance(r.get("execution_id"), str)
                else:
                    self._verifier_refus(r)

    def test_12_actions_sans_permission_permission_refusee(self):
        for indice, spec in enumerate(self.specs, 1):
            with self.subTest(action=indice, domaine=spec["domaine"], cible=spec["cible"]):
                act = _action_rsn(spec)
                self.assertIs(act.get("ok"), True, act)
                etat = _etat_pour(spec)
                ctx = _contexte(act, confirmation=True, budget=10, permissions=[])
                r = self._appeler(E.Executeur(), act, etat, ctx)
                self._verifier_refus(r, "PERMISSION_REFUSEE")

    def test_sans_confirmation_si_capacite_lexige(self):
        for indice, spec in enumerate(self.specs, 1):
            with self.subTest(action=indice, domaine=spec["domaine"], cible=spec["cible"]):
                act = _action_rsn(spec)
                self.assertIs(act.get("ok"), True, act)
                cap = _capacite(act)
                etat = _etat_pour(spec)
                ctx = _contexte(act, confirmation=False, budget=10)
                r = self._appeler(E.Executeur(), act, etat, ctx)
                self._verifier_enveloppe(r)
                if cap.get("confirmation"):
                    self._verifier_refus(r, "CONFIRMATION_REQUISE")
                elif not r["ok"]:
                    self.assertNotEqual(r.get("refus", {}).get("code"),
                                        "CONFIRMATION_REQUISE", r)

    def test_12_actions_effet_non_fourni_refuse(self):
        for indice, spec in enumerate(self.specs, 1):
            with self.subTest(action=indice, domaine=spec["domaine"], cible=spec["cible"]):
                act = _action_rsn(spec)
                self.assertIs(act.get("ok"), True, act)
                act_sans_effets = dict(act, effets=[])
                etat = _etat_pour(spec)
                ctx = _contexte(act, confirmation=True, budget=10)
                r = self._appeler(E.Executeur(), act_sans_effets, etat, ctx)
                self._verifier_refus(r, "EFFET_NON_VERIFIABLE")

    def test_traduction_sans_client_refus_nomme_reel(self):
        for spec in self.specs:
            if spec["domaine"] != "traduction":
                continue
            with self.subTest(cible=spec["cible"], texte=spec["parametres"].get("texte")):
                act = _action_rsn(spec)
                self.assertIs(act.get("ok"), True, act)
                etat = _etat_pour(spec)
                ctx = _contexte(act, confirmation=True, budget=10, avec_client=False)
                r = self._appeler(E.Executeur(), act, etat, ctx)
                # Sans client, l'effet texte_cible n'est pas vérifiable : refus nommé réel.
                self._verifier_refus(r, "EFFET_NON_VERIFIABLE")
                self.assertIsNone(r.get("etat_apres"))

    def test_budget_zero_budget_depasse(self):
        for indice, spec in enumerate(self.specs, 1):
            with self.subTest(action=indice, domaine=spec["domaine"], cible=spec["cible"]):
                act = _action_rsn(spec)
                self.assertIs(act.get("ok"), True, act)
                etat = _etat_pour(spec)
                ctx = _contexte(act, confirmation=True, budget=0)
                r = self._appeler(E.Executeur(), act, etat, ctx)
                self._verifier_refus(r, "BUDGET_DEPASSE")

    def test_idempotence_rejoue_apres_succes(self):
        for indice, spec in enumerate(self.specs, 1):
            with self.subTest(action=indice, domaine=spec["domaine"], cible=spec["cible"]):
                act = _action_rsn(spec)
                self.assertIs(act.get("ok"), True, act)
                etat = _etat_pour(spec)
                ctx = _contexte(act, confirmation=True, budget=10)
                ex = E.Executeur()
                r1 = self._appeler(ex, act, etat, ctx)
                self._verifier_enveloppe(r1)
                self.assertTrue(ex.audit().get("journal"))
                r2 = self._appeler(ex, act, etat, ctx)
                self._verifier_enveloppe(r2)
                if r1["ok"]:
                    self.assertIs(r2.get("ok"), True, r2)
                    self.assertIs(r2.get("rejoue"), True, r2)
                    self.assertEqual(r2.get("execution_id"), r1.get("execution_id"))
                    self.assertEqual(r2.get("etat_apres"), r1.get("etat_apres"))
                else:
                    self._verifier_refus(r1)
                    self._verifier_refus(r2, r1["refus"]["code"])

    def test_controle_negatif_action_invalide_sans_exception(self):
        etat = _etat_morpion()
        ctx = {"permissions": ["morpion.jouer", "maths.calculer"],
               "confirmation": True, "budget": 10}
        cas = [
            None,
            "pas une action",
            {},
            {"capacite": "morpion.jouer", "corps": "corps-invalide"},
            {"capacite": "capacite.inconnue",
             "corps": {"domaine": "morpion", "verbe": "jouer",
                       "cible": "case:0", "parametres": {}}},
            {"capacite": "morpion.jouer", "ok": False,
             "corps": {"domaine": "morpion", "verbe": "jouer",
                       "cible": "case:0", "parametres": {}}},
        ]
        ex = E.Executeur()
        for action in cas:
            with self.subTest(action=action):
                r = self._appeler(ex, action, etat, ctx)
                self._verifier_refus(r, "ACTION_INVALIDE")

    def test_controle_negatif_verbe_inconnu_refus_nomme_sans_exception(self):
        # Selon l'API réelle, une capacité absente (capacite=None) résout le verbe et
        # renvoie ACTION_INCONNUE ; l'action inconnue sans capacité reste un refus nommé.
        action = {"corps": {"domaine": "morpion", "verbe": "voler",
                            "cible": "case:0", "parametres": {}}}
        r = self._appeler(E.Executeur(), action, _etat_morpion(),
                          {"permissions": ["morpion.jouer"],
                           "confirmation": True, "budget": 10})
        self._verifier_refus(r, "ACTION_INCONNUE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
