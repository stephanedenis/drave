#!/usr/bin/env python3
"""test_fuzz_executeur.py — A278 : fuzz de l'exécuteur (200 combinaisons, contrôles)."""
from __future__ import annotations

import copy
import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.cas_usage import morpion as MO  # noqa: E402
from tools.interactions import actions as A  # noqa: E402
from tools.interactions import executeur as EX  # noqa: E402

_ABSENT = object()


def _avec(base, **champs):
    out = copy.deepcopy(base)
    for cle, valeur in champs.items():
        if valeur is _ABSENT:
            out.pop(cle, None)
        else:
            out[cle] = copy.deepcopy(valeur)
    return out


def _tronquer(texte, maxi=140):
    texte = str(texte)
    return texte if len(texte) <= maxi else texte[: maxi - 3] + "..."


def _court(valeur):
    """Résumé sûr (sans repr d'un entier géant)."""
    if valeur is None:
        return "None"
    if isinstance(valeur, bool):
        return "bool"
    if isinstance(valeur, int):
        return "int(geant)" if valeur.bit_length() > 1000 else f"int({valeur})"
    if isinstance(valeur, float):
        return "float"
    if isinstance(valeur, str):
        return "str(" + _tronquer(repr(valeur), 30) + ")"
    if isinstance(valeur, list):
        return f"list[{len(valeur)}]"
    if isinstance(valeur, dict):
        return f"dict[{len(valeur)}]"
    return type(valeur).__name__


def _json_like(valeur):
    """Types JSON (entiers arbitraires compris, y compris 10**5000)."""
    if valeur is None or isinstance(valeur, (bool, int, float, str)):
        return True
    if isinstance(valeur, list):
        return all(_json_like(x) for x in valeur)
    if isinstance(valeur, dict):
        return all(isinstance(k, str) and _json_like(x) for k, x in valeur.items())
    return False


class TestFuzzExecuteur(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.etat_morpion = MO.lire(".../.../...")["etat"]
        cls.etat_occupe = MO.lire("X../.../...")["etat"]
        cls.act_morpion = A.interpreter("jouer case:0", "commande-console")
        cls.act_maths = A.interpreter("calculer formule:1/2+1/3", "commande-console")
        cls.act_trad = A.interpreter(
            "traduire texte de=fr vers=en texte='Le chat dort.'", "commande-console")
        cls.perms_morpion = list(cls.act_morpion["permissions"])
        cls.perms_maths = list(cls.act_maths["permissions"])
        cls.perms_trad = list(cls.act_trad["permissions"])

    def _cas_cibles(self):
        etat_m, etat_o = self.etat_morpion, self.etat_occupe
        act_m, act_x, act_t = self.act_morpion, self.act_maths, self.act_trad
        pm, px, pt = self.perms_morpion, self.perms_maths, self.perms_trad
        geant = 10**5000
        return [
            ("action_none", None, etat_m, {"permissions": pm}),
            ("action_chaine", "pas une action", etat_m, {"permissions": pm}),
            ("action_liste", [1, 2], etat_m, {"permissions": pm}),
            ("action_entier_geant", geant, etat_m, {}),
            ("action_dict_vide", {}, etat_m, {}),
            ("action_corps_none", {"corps": None}, etat_m, {}),
            ("action_corps_chaine", {"corps": "x"}, etat_m, {}),
            ("action_corps_liste", {"corps": []}, etat_m, {}),
            ("capacite_inconnue", _avec(act_m, capacite="capacite.inconnue"), etat_m,
             {"permissions": pm}),
            ("capacite_geant", {"corps": {}, "capacite": geant}, etat_m, {}),
            ("verbe_inconnu", {"corps": {"verbe": "inconnu", "cible": ""}}, etat_m, {}),
            ("action_enveloppe_refus", _avec(act_m, ok=False), etat_m, {"permissions": pm}),
            ("action_refus_present", _avec(act_m, refus={"code": "X"}), etat_m,
             {"permissions": pm}),
            ("action_sans_corps", _avec(act_m, corps=_ABSENT), etat_m, {"permissions": pm}),
            ("action_sans_permissions", _avec(act_m, permissions=_ABSENT), etat_m, {}),
            ("action_permissions_chaine", _avec(act_m, permissions="partie.jouer"), etat_m,
             {"permissions": ["partie.jouer"]}),
            ("action_permissions_dict", _avec(act_m, permissions={"partie.jouer": True}),
             etat_m, {"permissions": ["partie.jouer"]}),
            ("action_permissions_entier", _avec(act_m, permissions=7), etat_m, {}),
            ("action_permissions_dict_liste", _avec(act_m, permissions=[{"a": 1}]), etat_m, {}),
            ("action_confirmation_chaine", _avec(act_t, confirmation="oui"), {},
             {"permissions": pt, "confirmation": "non"}),
            ("action_effets_vides", _avec(act_m, effets=[]), etat_m, {"permissions": pm}),
            ("action_effets_chaine", _avec(act_m, effets="inconnu"), etat_m, {"permissions": pm}),
            ("action_effet_inconnu", _avec(act_m, effets=[{"code": "inconnu", "verifiable": True}]),
             etat_m, {"permissions": pm}),
            ("action_effet_code_liste",
             _avec(act_m, effets=[{"code": ["x"], "verifiable": True}]), etat_m,
             {"permissions": pm}),
            ("action_empreinte_geant", _avec(act_m, empreinte=geant), etat_m, {"permissions": pm}),
            ("action_cible_geant_sans_capacite",
             {"corps": {"verbe": "jouer", "cible": geant}}, etat_m, {}),
            ("action_cible_geant_avec_capacite",
             _avec(act_m, corps={**act_m["corps"], "cible": geant}), etat_m,
             {"permissions": pm}),
            ("action_champ_geant_ignore", _avec(act_m, champ_geant=geant), etat_m,
             {"permissions": pm}),
            ("action_morpion_valide", act_m, etat_m, {"permissions": pm}),
            ("action_morpion_case_prise", act_m, etat_o, {"permissions": pm}),
            ("action_maths_sans_permission", act_x, {}, {}),
            ("action_maths_valide", act_x, {}, {"permissions": px}),
            ("action_traduction_sans_confirmation", act_t, {}, {"permissions": pt}),
            ("action_traduction_sans_client", act_t, {},
             {"permissions": pt, "confirmation": True}),
            ("action_traduction_parametres_faux",
             _avec(act_t, corps={**act_t["corps"],
                                 "parametres": {"texte": 3, "de": None, "vers": []}}),
             {}, {"permissions": pt, "confirmation": True}),
            ("etat_none", act_m, None, {"permissions": pm}),
            ("etat_chaine", act_m, "pas un etat", {"permissions": pm}),
            ("etat_liste", act_m, [1, 2], {"permissions": pm}),
            ("etat_entier_geant", act_m, geant, {"permissions": pm}),
            ("etat_dict_geant", act_m, {"x": geant}, {"permissions": pm}),
            ("etat_rsn_non_dict", act_m, {"corps": "x"}, {"permissions": pm}),
            ("etat_cases_invalide", act_m, {"corps": {"cases": "x", "trait": "X"}},
             {"permissions": pm}),
            ("contexte_none", act_m, etat_m, None),
            ("contexte_chaine", act_m, etat_m, "contexte"),
            ("contexte_liste_courte", act_m, etat_m, ["x"]),
            ("contexte_liste_paires", act_m, etat_m, [["permissions", ["partie.jouer"]]]),
            ("contexte_entier", act_m, etat_m, 3),
            ("contexte_geant", act_m, etat_m, geant),
            ("budget_negatif", act_x, {}, {"permissions": px, "budget": -5}),
            ("budget_texte", act_x, {}, {"permissions": px, "budget": "1"}),
            ("budget_geant", act_x, {}, {"permissions": px, "budget": geant}),
            ("budget_booleen", act_x, {}, {"permissions": px, "budget": True}),
            ("contexte_permissions_chaine", act_m, etat_m, {"permissions": "partie.jouer"}),
            ("contexte_permissions_dict", act_m, etat_m,
             {"permissions": {"partie.jouer": True}}),
            ("contexte_permissions_non_hachable", act_m, etat_m,
             {"permissions": [{"a": 1}]}),
            ("contexte_confirmation_chaine", act_t, {},
             {"permissions": pt, "confirmation": "non"}),
        ]

    def _generer_combinaisons(self, total=200):
        cibles = self._cas_cibles()
        rng = random.Random(20261216)
        actions = [c[1] for c in cibles]
        etats = [c[2] for c in cibles]
        contextes = [c[3] for c in cibles]
        cas = list(cibles)
        while len(cas) < total:
            i = len(cas)
            cas.append((
                f"alea_{i:03d}",
                copy.deepcopy(rng.choice(actions)),
                copy.deepcopy(rng.choice(etats)),
                copy.deepcopy(rng.choice(contextes)),
            ))
        return cas

    def test_fuzz_200_combinaisons(self):
        cas = self._generer_combinaisons(200)
        self.assertEqual(len(cas), 200)
        total_echecs = 0
        exemples = []

        def noter(nom, attendu, obtenu):
            nonlocal total_echecs
            total_echecs += 1
            if len(exemples) < 12:
                exemples.append(f"{nom} : attendu={attendu}, obtenu={_tronquer(obtenu)}")

        for nom, action, etat, contexte in cas:
            self.assertTrue(
                _json_like(action) and _json_like(etat) and _json_like(contexte),
                f"{nom} : entrée non JSON-like")
            etat1 = copy.deepcopy(etat)
            etat_avant = copy.deepcopy(etat1)
            try:
                r1 = EX.Executeur().executer(action, etat1, contexte)
            except Exception as exc:  # noqa: BLE001
                try:
                    message = str(exc)
                except Exception:  # noqa: BLE001
                    message = "<message illisible>"
                noter(nom, "résultat dict sans exception",
                      f"{type(exc).__name__}: {message}")
                if etat1 != etat_avant:
                    noter(nom, "état d'entrée intact", "état muté après exception")
                continue
            if not isinstance(r1, dict):
                noter(nom, "résultat dict", _court(r1))
                continue
            if type(r1.get("ok")) is not bool:
                noter(nom, "ok booléen", f"ok={_court(r1.get('ok'))}")
                continue
            if r1["ok"] is False:
                refus = r1.get("refus")
                code = refus.get("code") if isinstance(refus, dict) else None
                if not (isinstance(code, str) and code.strip()):
                    noter(nom, "refus nommé (code non vide)", f"refus={_court(refus)}")
                if r1.get("etat_apres") is not None:
                    noter(nom, "etat_apres absent en refus", _court(r1.get("etat_apres")))
                if etat1 != etat_avant:
                    noter(nom, "état d'entrée non muté en refus", "état muté")
            try:
                r2 = EX.Executeur().executer(
                    copy.deepcopy(action), copy.deepcopy(etat), copy.deepcopy(contexte))
            except Exception as exc:  # noqa: BLE001
                noter(nom, "déterminisme (2e appel sans exception)",
                      f"{type(exc).__name__}: {_tronquer(exc)}")
                continue
            if r2 != r1:
                noter(nom, "déterminisme (même résultat)", "résultats différents")

        if total_echecs:
            self.fail(
                f"{total_echecs} échec(s) sur {len(cas)} combinaisons ; "
                f"exemples :\n" + "\n".join(exemples))

    def test_controle_negatif_10_refus(self):
        act_m, act_x, act_t = self.act_morpion, self.act_maths, self.act_trad
        pm, px, pt = self.perms_morpion, self.perms_maths, self.perms_trad
        etat = self.etat_morpion
        cas = [
            (None, etat, {}, "ACTION_INVALIDE"),
            ({"corps": "x"}, etat, {}, "ACTION_INVALIDE"),
            ({"corps": {}, "capacite": "inconnue"}, etat, {}, "ACTION_INVALIDE"),
            (_avec(act_m, ok=False), etat, {"permissions": pm}, "ACTION_INVALIDE"),
            (act_x, {}, {"permissions": px, "budget": 0}, "BUDGET_DEPASSE"),
            (act_x, {}, {"permissions": px, "budget": "beaucoup"}, "BUDGET_INVALIDE"),
            (act_m, etat, {}, "PERMISSION_REFUSEE"),
            (act_t, {}, {"permissions": pt}, "CONFIRMATION_REQUISE"),
            (act_t, {}, {"permissions": pt, "confirmation": True}, "EFFET_NON_VERIFIABLE"),
            (act_m, self.etat_occupe, {"permissions": pm}, "PRECONDITION_FAUSSE"),
        ]
        self.assertEqual(len(cas), 10)
        for i, (action, etat_case, contexte, attendu) in enumerate(cas):
            etat_case = copy.deepcopy(etat_case)
            avant = copy.deepcopy(etat_case)
            r = EX.Executeur().executer(action, etat_case, contexte)
            with self.subTest(cas=i, code=attendu):
                self.assertIsInstance(r, dict)
                self.assertIs(type(r.get("ok")), bool)
                self.assertFalse(r["ok"], r.get("refus"))
                self.assertIsInstance(r.get("refus"), dict)
                self.assertEqual(r["refus"].get("code"), attendu)
                self.assertEqual(etat_case, avant)
                self.assertIsNone(r.get("etat_apres"))

    def test_controle_positif_morpion(self):
        etat = copy.deepcopy(self.etat_morpion)
        r = EX.Executeur().executer(
            self.act_morpion, etat, {"permissions": self.perms_morpion})
        self.assertIsInstance(r, dict)
        self.assertIs(type(r.get("ok")), bool)
        self.assertTrue(r["ok"], r.get("refus"))
        self.assertTrue(r["effets"])
        self.assertEqual(r["effets"][0]["code"], "pose_symbole")
        self.assertTrue(r["effets"][0]["verifie"])
        self.assertEqual(r["etat_apres"]["corps"]["cases"][0], "X")
        self.assertEqual(etat, self.etat_morpion)


if __name__ == "__main__":
    unittest.main(verbosity=2)
