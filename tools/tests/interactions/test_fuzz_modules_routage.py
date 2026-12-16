#!/usr/bin/env python3
"""test_fuzz_modules_routage.py — A276 : fuzz déterministe du routage des modules.

Génère 200 combinaisons aléatoires reproductibles (`random.Random(20261216)`)
de format/action/domaine/régime/identifiant de module, avec des types variés
(None, dict, liste, entier géant, unicode, chaîne vide), et vérifie le contrat
public de `tools.interactions.modules` : aucune exception non rattrapée,
réponse toujours un dict avec `ok` booléen et refus nommé, déterminisme,
modules retournés dans `M.ids()`, manifestes valides, les 9 modules routent
leur format/action/domaine, les 18 substitutions attendues, contrôles
négatifs (inconnu, dict, None) et positifs (combinaisons connues).
"""
from __future__ import annotations

import itertools
import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import modules as M  # noqa: E402

FORMATS_ATTENDUS = ("console-texte", "html", "json-rsn", "markdown", "xml", "csv")
ACTIONS_ATTENDUES = (
    ("morpion", "morpion.jouer"),
    ("maths", "maths.calculer"),
    ("traduction", "traduction.traduire"),
)
MODULES_ATTENDUS = (
    tuple(f"format.{fid}" for fid in FORMATS_ATTENDUS)
    + tuple(f"action.{domaine}" for domaine, _ in ACTIONS_ATTENDUES)
)
CODES_REFUS = frozenset({
    "MODULE_INCONNU",
    "MODULE_INVALIDE",
    "REQUETE_INVALIDE",
    "HORS_DOMAINE",
    "MODULE_AMBIGU",
    "CONTRAT_DIFFERENT",
})
VALEURS_SPECIALES = (
    None, {}, {"x": 1}, [], ["html"], 10**100, -(10**100),
    "éàü漢字🙂", "", " ", "format.inexistant", "action.inexistante",
    "html", "console-texte", "json-rsn", "markdown", "xml", "csv",
    "morpion.jouer", "maths.calculer", "traduction.traduire",
    "presentation.html", "presentation.console-texte", "presentation.csv",
    "morpion", "maths", "traduction", "neuronal", "flou", "noyau",
    "magique", 0, 1, 3.14, True, False,
)


def _code_refus(reponse) -> str | None:
    if not isinstance(reponse, dict):
        return None
    refus = reponse.get("refus")
    return refus.get("code") if isinstance(refus, dict) else None


def _violations_manifeste(manifeste, mid_attendu, ids_set: set[str]) -> list[str]:
    """Vérifie indépendamment la forme fermée d'un manifeste de module."""
    if not isinstance(manifeste, dict):
        return [f"manifeste non dict : {type(manifeste).__name__}"]
    erreurs: list[str] = []
    if set(manifeste) != M.CLES_MODULE:
        erreurs.append(f"clés de manifeste inattendues : {sorted(manifeste)}")
    if manifeste.get("id") != mid_attendu:
        erreurs.append(f"manifeste.id {manifeste.get('id')!r} != {mid_attendu!r}")
    if manifeste.get("id") not in ids_set:
        erreurs.append(f"module {manifeste.get('id')!r} hors M.ids()")
    version = manifeste.get("version")
    if not isinstance(version, int) or isinstance(version, bool):
        erreurs.append(f"version non entière : {version!r}")
    ports = manifeste.get("ports")
    if not isinstance(ports, dict) or set(ports) != M.CLES_PORTS:
        erreurs.append(f"ports fermés attendus : {ports!r}")
    else:
        for cote in ("entree", "sortie"):
            valeur = ports[cote]
            if not isinstance(valeur, list) or not all(isinstance(x, str) for x in valeur):
                erreurs.append(f"ports.{cote} liste de chaînes attendue : {valeur!r}")
    for cle in ("schemas", "permissions", "refus", "dependances"):
        valeur = manifeste.get(cle)
        if not isinstance(valeur, list) or not all(isinstance(x, str) for x in valeur):
            erreurs.append(f"{cle} liste de chaînes attendue : {valeur!r}")
    if manifeste.get("regime") not in M.REGIMES:
        erreurs.append(f"régime inconnu : {manifeste.get('regime')!r}")
    cout = manifeste.get("cout")
    if not isinstance(cout, dict) or set(cout) != M.CLES_COUT:
        erreurs.append(f"coût fermé attendu : {cout!r}")
    domaine = manifeste.get("domaine")
    if not isinstance(domaine, dict) or set(domaine) != M.CLES_DOMAINE:
        erreurs.append(f"domaine fermé attendu : {domaine!r}")
    else:
        if not isinstance(domaine.get("id"), str) or not domaine.get("id"):
            erreurs.append(f"domaine.id non vide attendu : {domaine.get('id')!r}")
        for cle in ("formats", "actions"):
            valeur = domaine.get(cle)
            if not isinstance(valeur, list) or not all(isinstance(x, str) for x in valeur):
                erreurs.append(f"domaine.{cle} liste de chaînes attendue : {valeur!r}")
    return erreurs


def _violations_reponse(reponse, ids_set: set[str]) -> list[str]:
    """Vérifie le contrat d'enveloppe : dict, ok booléen, refus nommé, manifeste."""
    if not isinstance(reponse, dict):
        return [f"réponse non dict : {type(reponse).__name__}"]
    erreurs: list[str] = []
    if "ok" not in reponse or type(reponse["ok"]) is not bool:
        erreurs.append(f"ok booléen attendu : {reponse.get('ok')!r}")
        return erreurs
    module = reponse.get("module")
    if module is not None and (not isinstance(module, str) or module not in ids_set):
        erreurs.append(f"module hors M.ids() : {module!r}")
    if reponse["ok"]:
        if not isinstance(module, str) or module not in ids_set:
            erreurs.append(f"ok=True sans module valide : {module!r}")
        manifeste = reponse.get("manifeste")
        if manifeste is None:
            erreurs.append("ok=True sans manifeste")
        else:
            erreurs.extend(_violations_manifeste(manifeste, module, ids_set))
    else:
        refus = reponse.get("refus")
        if not isinstance(refus, dict):
            erreurs.append(f"refus dict attendu : {refus!r}")
        else:
            code = refus.get("code")
            if not isinstance(code, str) or not code:
                erreurs.append(f"code de refus nommé attendu : {code!r}")
            elif code not in CODES_REFUS:
                erreurs.append(f"code de refus inattendu : {code!r}")
    return erreurs


class TestFuzzModulesRoutage(unittest.TestCase):
    """Fuzz reproductible et contrôles positifs/négatifs du routage des modules."""

    def _appeler(self, etiquette: str, fonction, ids_set: set[str],
                 anomalies: list[str], *args, **kwargs) -> dict | None:
        try:
            reponse1 = fonction(*args, **kwargs)
        except Exception as exc:  # noqa: BLE001 - le contrat interdit toute fuite
            anomalies.append(
                f"{etiquette} {args!r} {kwargs!r} : exception non rattrapée "
                f"{type(exc).__name__}: {exc}")
            return None
        for violation in _violations_reponse(reponse1, ids_set):
            anomalies.append(f"{etiquette} {args!r} {kwargs!r} : {violation}")
        try:
            reponse2 = fonction(*args, **kwargs)
        except Exception as exc:  # noqa: BLE001
            anomalies.append(
                f"{etiquette} {args!r} {kwargs!r} : 2e appel exception non rattrapée "
                f"{type(exc).__name__}: {exc}")
            return reponse1
        if reponse1 != reponse2:
            anomalies.append(f"{etiquette} {args!r} {kwargs!r} : réponse non déterministe")
        return reponse1

    def test_fuzz_200_combinaisons(self):
        rng = random.Random(20261216)
        ids_set = set(M.ids())
        anomalies: list[str] = []
        total = 200
        for i in range(total):
            format_ = rng.choice(VALEURS_SPECIALES)
            action = rng.choice(VALEURS_SPECIALES)
            domaine = rng.choice(VALEURS_SPECIALES)
            regime = rng.choice(VALEURS_SPECIALES)
            module_id = rng.choice(VALEURS_SPECIALES)
            id_b = rng.choice(VALEURS_SPECIALES)
            requete: dict = {}
            if rng.random() < 0.85:
                requete["format"] = format_
            if rng.random() < 0.85:
                requete["action"] = action
            if rng.random() < 0.70:
                requete["domaine"] = domaine
            if rng.random() < 0.70:
                requete["regime"] = regime
            if rng.random() < 0.10:
                requete["cle_inconnue"] = rng.choice(VALEURS_SPECIALES)
            self._appeler(f"route#{i}", M.route, ids_set, anomalies, requete)
            self._appeler(f"manifeste#{i}", M.manifeste, ids_set, anomalies, module_id)
            self._appeler(f"verifier_domaine#{i}", M.verifier_domaine, ids_set,
                          anomalies, module_id, format_=format_, action=action)
            self._appeler(f"substituer#{i}", M.substituer, ids_set,
                          anomalies, module_id, id_b)
        self.assertEqual(len(ids_set), 9, f"9 modules attendus, obtenu {sorted(ids_set)}")
        self.assertEqual(
            anomalies, [],
            f"{len(anomalies)} anomalie(s) sur {total} combinaisons ; "
            f"premières : {anomalies[:5]}")

    def test_neuf_modules_routent_format_action_domaine(self):
        ids = M.ids()
        self.assertEqual(len(ids), 9, f"9 modules attendus, obtenu {ids!r}")
        self.assertEqual(set(ids), set(MODULES_ATTENDUS),
                         f"modules attendus {sorted(MODULES_ATTENDUS)}, obtenus {sorted(ids)}")
        ids_set = set(ids)
        routes_modules = 0
        for mid in MODULES_ATTENDUS:
            with self.subTest(module=mid):
                reponse = M.manifeste(mid)
                self.assertTrue(reponse["ok"], f"manifeste {mid!r} : {reponse.get('refus')}")
                self.assertEqual(reponse.get("module"), mid)
                self.assertEqual(_violations_reponse(reponse, ids_set), [])
                manifeste = reponse["manifeste"]
                domaine = manifeste["domaine"]
                self.assertTrue(domaine["id"], "domaine.id vide")
                self.assertEqual(domaine["id"], f"presentation.{mid.split('.', 1)[1]}"
                                 if mid.startswith("format.") else mid.split(".", 1)[1])
                cibles = ([("format", fid) for fid in domaine["formats"]]
                          + [("action", act) for act in domaine["actions"]])
                self.assertTrue(cibles, f"{mid!r} : domaine sans format ni action")
                for cle, valeur in cibles:
                    requete = {cle: valeur}
                    route = M.route(requete)
                    self.assertTrue(route["ok"], f"route {requete} : {route.get('refus')}")
                    self.assertEqual(route.get("module"), mid,
                                     f"route {requete} : module attendu {mid!r}, "
                                     f"obtenu {route.get('module')!r}")
                    self.assertEqual(_violations_reponse(route, ids_set), [])
                    with_domaine = {cle: valeur, "domaine": domaine["id"]}
                    route_d = M.route(with_domaine)
                    self.assertTrue(route_d["ok"],
                                    f"route {with_domaine} : {route_d.get('refus')}")
                    self.assertEqual(route_d.get("module"), mid)
                    self.assertEqual(_violations_reponse(route_d, ids_set), [])
                    avec_regime = {cle: valeur, "domaine": domaine["id"],
                                   "regime": manifeste["regime"]}
                    route_r = M.route(avec_regime)
                    self.assertTrue(route_r["ok"],
                                    f"route {avec_regime} : {route_r.get('refus')}")
                    self.assertEqual(route_r.get("module"), mid)
                    verif = (M.verifier_domaine(mid, format_=valeur)
                             if cle == "format"
                             else M.verifier_domaine(mid, action=valeur))
                    self.assertTrue(verif["ok"],
                                    f"verifier_domaine {mid!r} {cle}={valeur!r} : "
                                    f"{verif.get('refus')}")
                    self.assertEqual(verif.get("module"), mid)
                    self.assertEqual(_violations_reponse(verif, ids_set), [])
                    routes_modules += 1
        self.assertEqual(routes_modules, 9,
                         f"9 couples module/format ou action attendus, obtenu {routes_modules}")

    def test_dix_huit_substitutions_attendues(self):
        ids = M.ids()
        ids_set = set(ids)
        formats_ids = [mid for mid in ids
                       if M.manifeste(mid)["manifeste"]["domaine"]["formats"]]
        actions_ids = [mid for mid in ids
                       if M.manifeste(mid)["manifeste"]["domaine"]["actions"]]
        self.assertEqual(len(formats_ids), 6, f"6 modules format attendus : {formats_ids}")
        self.assertEqual(len(actions_ids), 3, f"3 modules action attendus : {actions_ids}")
        paires = (list(itertools.combinations(formats_ids, 2))
                  + list(itertools.combinations(actions_ids, 2)))
        self.assertEqual(len(paires), 18, f"18 substitutions attendues, obtenu {len(paires)}")
        for id_a, id_b in paires:
            with self.subTest(a=id_a, b=id_b):
                reponse = M.substituer(id_a, id_b)
                self.assertTrue(reponse["ok"], f"substituer({id_a!r}, {id_b!r}) : "
                                f"{reponse.get('refus')}")
                self.assertIs(reponse.get("substituable"), True)
                self.assertEqual(reponse.get("module"), id_a)
                self.assertEqual(_violations_reponse(reponse, ids_set), [])
                self.assertEqual(M.substituer(id_a, id_b), reponse)
        for id_a, id_b in (("format.console-texte", "action.morpion"),
                           ("format.html", "action.maths"),
                           ("format.csv", "action.traduction")):
            with self.subTest(contrat_different=(id_a, id_b)):
                reponse = M.substituer(id_a, id_b)
                self.assertFalse(reponse["ok"], f"contrat différent attendu : {reponse}")
                self.assertEqual(_code_refus(reponse), "CONTRAT_DIFFERENT")
                self.assertIs(reponse.get("substituable"), False)

    def test_controle_positif_combinaisons_valides_connues(self):
        ids_set = set(M.ids())
        cas = (
            ({"format": "console-texte"}, "format.console-texte"),
            ({"format": "html"}, "format.html"),
            ({"format": "json-rsn"}, "format.json-rsn"),
            ({"format": "markdown"}, "format.markdown"),
            ({"format": "xml"}, "format.xml"),
            ({"format": "csv"}, "format.csv"),
            ({"action": "morpion.jouer"}, "action.morpion"),
            ({"action": "maths.calculer"}, "action.maths"),
            ({"action": "traduction.traduire"}, "action.traduction"),
            ({"format": "html", "domaine": "presentation.html"}, "format.html"),
            ({"format": "csv", "domaine": "presentation.csv", "regime": "noyau"},
             "format.csv"),
            ({"action": "morpion.jouer", "domaine": "morpion"}, "action.morpion"),
            ({"action": "maths.calculer", "domaine": "maths", "regime": "noyau"},
             "action.maths"),
            ({"action": "traduction.traduire", "domaine": "traduction"},
             "action.traduction"),
        )
        for requete, attendu in cas:
            with self.subTest(requete=requete):
                reponse = M.route(requete)
                self.assertTrue(reponse["ok"], f"route {requete} : {reponse.get('refus')}")
                self.assertEqual(reponse.get("module"), attendu)
                self.assertEqual(_violations_reponse(reponse, ids_set), [])

    def test_controles_negatifs_refus_nommes(self):
        ids_set = set(M.ids())
        for module_id in ("module.inexistant", "", None, {"x": 1}, ["format.html"],
                          10**100, "éàü漢字🙂"):
            with self.subTest(api="manifeste", module_id=module_id):
                reponse = M.manifeste(module_id)
                self.assertFalse(reponse["ok"], f"manifeste({module_id!r}) : {reponse}")
                self.assertEqual(_code_refus(reponse), "MODULE_INCONNU",
                                 f"manifeste({module_id!r}) : {reponse.get('refus')}")
                self.assertEqual(_violations_reponse(reponse, ids_set), [])
        for requete in (None, ["html"], "html", 42):
            with self.subTest(api="route", requete=requete):
                reponse = M.route(requete)
                self.assertFalse(reponse["ok"], f"route({requete!r}) : {reponse}")
                self.assertEqual(_code_refus(reponse), "REQUETE_INVALIDE")
                self.assertEqual(_violations_reponse(reponse, ids_set), [])
        for requete, code in (
            ({}, "REQUETE_INVALIDE"),
            ({"format": "format-inexistant"}, "MODULE_INCONNU"),
            ({"action": "action.inexistante"}, "MODULE_INCONNU"),
            ({"format": {"x": 1}}, "MODULE_INCONNU"),
            ({"format": ["html"]}, "MODULE_INCONNU"),
            ({"action": None, "format": None}, "REQUETE_INVALIDE"),
            ({"format": "html", "domaine": "presentation.inconnu"}, "HORS_DOMAINE"),
            ({"format": "html", "regime": "magique"}, "REQUETE_INVALIDE"),
            ({"format": "html", "cle_inconnue": 1}, "REQUETE_INVALIDE"),
        ):
            with self.subTest(api="route", requete=requete):
                reponse = M.route(requete)
                self.assertFalse(reponse["ok"], f"route({requete!r}) : {reponse}")
                self.assertEqual(_code_refus(reponse), code,
                                 f"route({requete!r}) : {reponse.get('refus')}")
                self.assertEqual(_violations_reponse(reponse, ids_set), [])
        for module_id in ("module.inexistant", None, {"x": 1}, ["format.html"]):
            with self.subTest(api="verifier_domaine", module_id=module_id):
                reponse = M.verifier_domaine(module_id, format_="html")
                self.assertFalse(reponse["ok"], f"verifier_domaine({module_id!r}) : {reponse}")
                self.assertEqual(_code_refus(reponse), "MODULE_INCONNU")
                self.assertEqual(_violations_reponse(reponse, ids_set), [])
        for kwargs in ({"format_": "console-texte"}, {"action": "morpion.jouer"},
                       {"format_": {"x": 1}}, {"format_": ["html"]}):
            with self.subTest(api="verifier_domaine", module_id="format.html", kwargs=kwargs):
                reponse = M.verifier_domaine("format.html", **kwargs)
                self.assertFalse(reponse["ok"], f"verifier_domaine({kwargs!r}) : {reponse}")
                self.assertEqual(_code_refus(reponse), "HORS_DOMAINE")
                self.assertEqual(_violations_reponse(reponse, ids_set), [])
        reponse = M.verifier_domaine("format.html", action=None)
        self.assertFalse(reponse["ok"])
        self.assertEqual(_code_refus(reponse), "REQUETE_INVALIDE")
        self.assertEqual(_violations_reponse(reponse, ids_set), [])
        for id_a, id_b in (("format.html", "module.inexistant"),
                           ("module.inexistant", "format.html"),
                           (None, None), ("format.html", None),
                           ({"x": 1}, "format.html"),
                           ("format.html", ["html"]),
                           ("format.html", 10**100)):
            with self.subTest(api="substituer", id_a=id_a, id_b=id_b):
                try:
                    reponse = M.substituer(id_a, id_b)
                except Exception as exc:  # noqa: BLE001
                    self.fail(f"substituer({id_a!r}, {id_b!r}) a levé "
                              f"{type(exc).__name__}: {exc}")
                self.assertFalse(reponse["ok"], f"substituer({id_a!r}, {id_b!r}) : {reponse}")
                self.assertEqual(_code_refus(reponse), "MODULE_INCONNU",
                                 f"substituer({id_a!r}, {id_b!r}) : {reponse.get('refus')}")
                self.assertEqual(_violations_reponse(reponse, ids_set), [])


if __name__ == "__main__":
    unittest.main()
