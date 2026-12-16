#!/usr/bin/env python3
"""test_invariants_registres.py — A31 : invariants inter-registres du programme I.

Contrôles de cohérence, sans modification du produit, entre les registres
`formats.json`/`formats.py`, `modules.json`/`modules.py`,
`capacites.json`/`actions.py`, le routeur `commandes.py`, le validateur
`validation.py` et les schémas de `tools/schemas/`.

Invariants vérifiés :
1. chaque format de `F.formats_ids()` a son module `format.<id>`, son domaine
   `presentation.<id>` avec le format, et route par `M.route({"format": id})` ;
2. chaque capacité de `A.capacites_ids()` a son module `action.<domaine>` dont
   le domaine contient l'action, et route par `M.route({"action": id})` ;
3. réciproquement, chaque module `format.*`/`action.*` référence un format ou
   une action existant(e) ;
4. les commandes de `C.COMMANDES` ont un handler callable, des noms uniques,
   chaque commande déclarée apparaît dans `C.COMMANDES` (et chaque handler
   `_cmd_*` y est enregistré) ; les schémas référencés dans `modules.json` /
   `formats.json` existent dans `charger_schemas()` ou `tools/schemas/` ;
5. les manifestes de modules sont valides (`M.manifeste(id)["ok"]`, clés
   fermées, `regime` dans `M.REGIMES`, `domaine` avec id/formats/actions) ;
6. les 6 formats pilotes ont toutes leurs `capacites` à true, `F.formats_ids()`
   est non vide et sans doublon, et les actions/capacités déclarées sont
   cohérentes avec leurs modules.

Contrôles négatifs : module inconnu refusé, clé de manifeste inconnue refusée,
format inconnu refusé, action inconnue refusée, commande inconnue refusée.
"""
from __future__ import annotations

import ast
import copy
import json
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.validation import SCHEMAS_DIR, charger_schemas  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402

FORMATS_PILOTES = ("console-texte", "html", "json-rsn", "markdown", "xml", "csv")
CLES_CAPACITES_FORMAT = {"lire", "rendre", "detecte", "miroir"}


def _code_refus(reponse: dict) -> str | None:
    refus = reponse.get("refus") if isinstance(reponse, dict) else None
    return refus.get("code") if isinstance(refus, dict) else None


def _modules_json() -> list[dict]:
    data = json.loads(M.MODULES_PATH.read_text(encoding="utf-8"))
    return data["modules"]


def _formats_json() -> dict:
    return json.loads(F.FORMATS_PATH.read_text(encoding="utf-8"))


def _references_schemas(objet, chemin: str = "") -> list[tuple[str, str]]:
    """Collecte les chaînes sous les clés `schema` et `schemas` d'un JSON."""
    refs: list[tuple[str, str]] = []
    if isinstance(objet, dict):
        for cle, valeur in objet.items():
            if cle == "schema" and isinstance(valeur, str):
                refs.append((f"{chemin}.schema", valeur))
            elif cle == "schemas" and isinstance(valeur, list):
                for i, item in enumerate(valeur):
                    if isinstance(item, str):
                        refs.append((f"{chemin}.schemas[{i}]", item))
            refs.extend(_references_schemas(valeur, f"{chemin}.{cle}"))
    elif isinstance(objet, list):
        for i, item in enumerate(objet):
            refs.extend(_references_schemas(item, f"{chemin}[{i}]"))
    return refs


def _litteral_commandes() -> ast.Dict | None:
    """Extrait le littéral AST de `COMMANDES` dans `commandes.py`."""
    source = pathlib.Path(C.__file__).read_text(encoding="utf-8")
    arbre = ast.parse(source)
    for noeud in arbre.body:
        if isinstance(noeud, ast.AnnAssign):
            cible = noeud.target
            if isinstance(cible, ast.Name) and cible.id == "COMMANDES":
                return noeud.value
        elif isinstance(noeud, ast.Assign):
            if any(isinstance(c, ast.Name) and c.id == "COMMANDES" for c in noeud.targets):
                return noeud.value
    return None


class TestFormatsVersModules(unittest.TestCase):
    """Invariant 1 : chaque format a son module, son domaine et sa route."""

    def test_chaque_format_a_module_domaine_et_route(self):
        for fid in F.formats_ids():
            with self.subTest(format=fid):
                module_id = f"format.{fid}"
                self.assertIn(module_id, M.ids(),
                              f"formats.json format {fid!r} : module {module_id!r} absent de M.ids()")
                enveloppe = M.manifeste(module_id)
                self.assertTrue(enveloppe["ok"], f"manifeste {module_id!r} : {enveloppe.get('refus')}")
                manifeste = enveloppe["manifeste"]
                domaine = manifeste["domaine"]
                self.assertEqual(domaine["id"], f"presentation.{fid}",
                                 f"module {module_id!r} : domaine attendu presentation.{fid}, "
                                 f"obtenu {domaine['id']!r}")
                self.assertIn(fid, domaine["formats"],
                              f"module {module_id!r} : format {fid!r} absent du domaine {domaine!r}")
                route = M.route({"format": fid})
                self.assertTrue(route["ok"], f"route format {fid!r} : {route.get('refus')}")
                self.assertEqual(route["module"], module_id,
                                 f"route format {fid!r} : module attendu {module_id!r}, "
                                 f"obtenu {route.get('module')!r}")
                domaine_route = M.route({"format": fid, "domaine": domaine["id"]})
                self.assertTrue(domaine_route["ok"],
                                f"route domaine {domaine['id']!r} : {domaine_route.get('refus')}")
                self.assertEqual(domaine_route["module"], module_id)
                verif = M.verifier_domaine(module_id, format_=fid)
                self.assertTrue(verif["ok"], f"verifier_domaine {module_id!r} : {verif.get('refus')}")


class TestCapacitesVersModules(unittest.TestCase):
    """Invariant 2 : chaque capacité a son module, son domaine et sa route."""

    def test_chaque_capacite_a_module_domaine_et_route(self):
        capacites = A.charger_capacites()
        self.assertTrue(capacites, "capacites.json : aucune capacité déclarée")
        for cap in capacites:
            with self.subTest(capacite=cap["id"]):
                domaine_id = cap["domaine"]
                module_id = f"action.{domaine_id}"
                self.assertIn(module_id, M.ids(),
                              f"capacite {cap['id']!r} : module {module_id!r} absent de M.ids()")
                enveloppe = M.manifeste(module_id)
                self.assertTrue(enveloppe["ok"], f"manifeste {module_id!r} : {enveloppe.get('refus')}")
                manifeste = enveloppe["manifeste"]
                domaine = manifeste["domaine"]
                self.assertEqual(domaine["id"], domaine_id,
                                 f"module {module_id!r} : domaine.id attendu {domaine_id!r}, "
                                 f"obtenu {domaine['id']!r}")
                self.assertIn(cap["id"], domaine["actions"],
                              f"module {module_id!r} : action {cap['id']!r} absente du domaine")
                self.assertEqual(sorted(manifeste["permissions"]), sorted(cap["permissions"]),
                                 f"module {module_id!r} : permissions {manifeste['permissions']!r} "
                                 f"!= capacité {cap['permissions']!r}")
                self.assertIn(f"capacite:{cap['id']}", manifeste["dependances"],
                              f"module {module_id!r} : dépendance capacite:{cap['id']} absente")
                route = M.route({"action": cap["id"]})
                self.assertTrue(route["ok"], f"route action {cap['id']!r} : {route.get('refus')}")
                self.assertEqual(route["module"], module_id,
                                 f"route action {cap['id']!r} : module attendu {module_id!r}, "
                                 f"obtenu {route.get('module')!r}")
                verif = M.verifier_domaine(module_id, action=cap["id"])
                self.assertTrue(verif["ok"], f"verifier_domaine {module_id!r} : {verif.get('refus')}")


class TestReciprociteModules(unittest.TestCase):
    """Invariant 3 : chaque module format.*/action.* référence l'existant."""

    def test_modules_format_referencent_format_existant(self):
        formats = set(F.formats_ids())
        modules_format = [m for m in _modules_json() if m["id"].startswith("format.")]
        self.assertTrue(modules_format, "modules.json : aucun module format.*")
        for m in modules_format:
            with self.subTest(module=m["id"]):
                suffixe = m["id"].split(".", 1)[1]
                self.assertIn(suffixe, formats,
                              f"modules.json {m['id']!r} : format {suffixe!r} inconnu de F.formats_ids()")
                for fid in m["domaine"]["formats"]:
                    self.assertIn(fid, formats,
                                  f"modules.json {m['id']!r} domaine.formats : "
                                  f"format {fid!r} inconnu de F.formats_ids()")
                self.assertIn(suffixe, m["domaine"]["formats"],
                              f"modules.json {m['id']!r} : format {suffixe!r} absent de son domaine")

    def test_modules_action_referencent_action_existante(self):
        capacites = set(A.capacites_ids())
        modules_action = [m for m in _modules_json() if m["id"].startswith("action.")]
        self.assertTrue(modules_action, "modules.json : aucun module action.*")
        for m in modules_action:
            with self.subTest(module=m["id"]):
                suffixe = m["id"].split(".", 1)[1]
                self.assertEqual(m["domaine"]["id"], suffixe,
                                 f"modules.json {m['id']!r} : domaine.id attendu {suffixe!r}, "
                                 f"obtenu {m['domaine']['id']!r}")
                self.assertTrue(m["domaine"]["actions"],
                                f"modules.json {m['id']!r} : domaine.actions vide")
                for action_id in m["domaine"]["actions"]:
                    self.assertIn(action_id, capacites,
                                  f"modules.json {m['id']!r} domaine.actions : "
                                  f"action {action_id!r} inconnue de A.capacites_ids()")

    def test_modules_sans_orphelin_et_familles_completes(self):
        ids = M.ids()
        self.assertEqual(len(ids), len(set(ids)), f"modules.json : identifiants dupliqués {ids}")
        for mid in ids:
            self.assertTrue(mid.startswith(("format.", "action.")),
                            f"modules.json : module {mid!r} hors familles format.*/action.*")
        attendus_format = {f"format.{fid}" for fid in F.formats_ids()}
        obtenus_format = {mid for mid in ids if mid.startswith("format.")}
        self.assertEqual(obtenus_format, attendus_format,
                         f"modules format.* : attendu {sorted(attendus_format)}, "
                         f"obtenu {sorted(obtenus_format)}")
        domaines_attendus = {f"action.{cap['domaine']}" for cap in A.charger_capacites()}
        obtenus_action = {mid for mid in ids if mid.startswith("action.")}
        self.assertEqual(obtenus_action, domaines_attendus,
                         f"modules action.* : attendu {sorted(domaines_attendus)}, "
                         f"obtenu {sorted(obtenus_action)}")


class TestCommandes(unittest.TestCase):
    """Invariant 4a : commandes, handlers et unicité des noms."""

    def test_handlers_callables_et_dict_non_vide(self):
        self.assertTrue(C.COMMANDES, "commandes.py : COMMANDES vide")
        for nom, handler in C.COMMANDES.items():
            with self.subTest(commande=nom):
                self.assertIsInstance(nom, str)
                self.assertTrue(nom, "commandes.py : nom de commande vide")
                self.assertTrue(callable(handler),
                                f"commandes.py : handler de {nom!r} non callable ({handler!r})")

    def test_noms_uniques_et_chaque_commande_dans_commande(self):
        litteral = _litteral_commandes()
        self.assertIsNotNone(litteral, "commandes.py : littéral COMMANDES introuvable")
        self.assertIsInstance(litteral, ast.Dict,
                              "commandes.py : COMMANDES doit être un littéral de dictionnaire")
        noms_source = [k.value for k in litteral.keys if isinstance(k, ast.Constant)]
        self.assertEqual(len(noms_source), len(litteral.keys),
                         "commandes.py : clé non littérale dans COMMANDES")
        self.assertEqual(len(noms_source), len(set(noms_source)),
                         f"commandes.py : noms de commandes dupliqués : "
                         f"{sorted({n for n in noms_source if noms_source.count(n) > 1})}")
        self.assertEqual(set(noms_source), set(C.COMMANDES),
                         f"commandes.py : noms source != runtime ; "
                         f"source seulement {sorted(set(noms_source) - set(C.COMMANDES))}, "
                         f"runtime seulement {sorted(set(C.COMMANDES) - set(noms_source))}")
        self.assertEqual(len(noms_source), len(C.COMMANDES),
                         f"commandes.py : {len(noms_source)} noms source pour "
                         f"{len(C.COMMANDES)} commandes runtime")
        valeurs = [v.id for v in litteral.values if isinstance(v, ast.Name)]
        self.assertEqual(len(valeurs), len(litteral.values),
                         "commandes.py : handler non littéral dans COMMANDES")
        self.assertEqual(set(valeurs), {h.__name__ for h in C.COMMANDES.values()},
                         "commandes.py : handlers du littéral != handlers runtime")

    def test_chaque_handler_cmd_est_enregistre(self):
        source = pathlib.Path(C.__file__).read_text(encoding="utf-8")
        arbre = ast.parse(source)
        fonctions = {n.name for n in arbre.body
                     if isinstance(n, ast.FunctionDef) and n.name.startswith("_cmd_")}
        enregistres = {h.__name__ for h in C.COMMANDES.values() if callable(h)}
        self.assertEqual(fonctions, enregistres,
                         f"commandes.py : handlers _cmd_* non enregistrés "
                         f"{sorted(fonctions - enregistres)} ; handlers fantômes "
                         f"{sorted(enregistres - fonctions)}")

    def test_commande_inconnue_refusee(self):
        reponse = C.executer({"commande": "commande.inexistante", "params": {}})
        self.assertEqual(reponse.get("statut"), "refus",
                         f"commande inconnue : statut attendu refus, obtenu {reponse.get('statut')!r}")
        self.assertEqual(_code_refus(reponse), "COMMANDE_INCONNUE",
                         f"commande inconnue : code attendu COMMANDE_INCONNUE, "
                         f"obtenu {_code_refus(reponse)!r}")


class TestSchemasReferences(unittest.TestCase):
    """Invariant 4b : schémas référencés présents dans charger_schemas()/tools/schemas."""

    def test_schemas_references_existent(self):
        schemas_charges = charger_schemas()
        self.assertTrue(schemas_charges, "charger_schemas() : aucun schéma chargé")
        connus = set(schemas_charges)
        connus |= {p.stem for p in SCHEMAS_DIR.glob("drave-*-v1.json")}
        references: list[tuple[str, str, str]] = []
        for nom, objet in (
            ("formats.json", _formats_json()),
            ("modules.json", {"modules": _modules_json()}),
        ):
            for chemin, schema in _references_schemas(objet):
                references.append((nom, chemin, schema))
        self.assertTrue(references, "aucune référence de schéma trouvée dans formats.json/modules.json")
        for fichier, chemin, schema in references:
            with self.subTest(fichier=fichier, chemin=chemin, schema=schema):
                self.assertTrue(schema, f"{fichier} {chemin} : référence de schéma vide")
                self.assertIn(schema, connus,
                              f"{fichier} {chemin} : schéma {schema!r} absent de "
                              f"charger_schemas()/tools/schemas ; connus : {sorted(connus)}")


class TestManifestes(unittest.TestCase):
    """Invariant 5 : manifestes valides, clés fermées, régime et domaine."""

    def test_manifeste_ok_pour_chaque_module(self):
        ids = M.ids()
        self.assertTrue(ids, "modules.py : aucun module")
        bruts = {m["id"]: m for m in _modules_json()}
        self.assertEqual(set(ids), set(bruts),
                         f"modules.py : ids runtime != modules.json ; "
                         f"runtime seulement {sorted(set(ids) - set(bruts))}, "
                         f"json seulement {sorted(set(bruts) - set(ids))}")
        for mid in ids:
            with self.subTest(module=mid):
                enveloppe = M.manifeste(mid)
                self.assertTrue(enveloppe["ok"],
                                f"M.manifeste({mid!r}) : ok False, refus {enveloppe.get('refus')}")
                self.assertEqual(enveloppe.get("module"), mid)
                self.assertEqual(enveloppe.get("manifeste"), bruts[mid],
                                 f"module {mid!r} : manifeste runtime != modules.json")

    def test_cles_fermees_regime_et_domaine(self):
        for m in _modules_json():
            with self.subTest(module=m["id"]):
                self.assertEqual(set(m), M.CLES_MODULE,
                                 f"modules.json {m['id']!r} : clés attendues {sorted(M.CLES_MODULE)}, "
                                 f"obtenues {sorted(m)}")
                self.assertEqual(set(m["ports"]), M.CLES_PORTS,
                                 f"modules.json {m['id']!r} : ports attendus {sorted(M.CLES_PORTS)}, "
                                 f"obtenus {sorted(m['ports'])}")
                self.assertEqual(set(m["cout"]), M.CLES_COUT,
                                 f"modules.json {m['id']!r} : cout attendu {sorted(M.CLES_COUT)}, "
                                 f"obtenu {sorted(m['cout'])}")
                self.assertIn(m["regime"], M.REGIMES,
                              f"modules.json {m['id']!r} : régime {m['regime']!r} "
                              f"hors {M.REGIMES}")
                self.assertEqual(set(m["domaine"]), M.CLES_DOMAINE,
                                 f"modules.json {m['id']!r} : domaine attendu "
                                 f"{sorted(M.CLES_DOMAINE)}, obtenu {sorted(m['domaine'])}")
                self.assertIsInstance(m["domaine"]["id"], str)
                self.assertTrue(m["domaine"]["id"],
                                f"modules.json {m['id']!r} : domaine.id vide")
                for cle in ("formats", "actions"):
                    self.assertIsInstance(m["domaine"][cle], list,
                                          f"modules.json {m['id']!r} : domaine.{cle} liste attendue")
                    self.assertTrue(all(isinstance(x, str) for x in m["domaine"][cle]),
                                    f"modules.json {m['id']!r} : domaine.{cle} doit être "
                                    f"une liste de chaînes")
                for cle in ("schemas", "permissions", "refus", "dependances"):
                    self.assertIsInstance(m[cle], list,
                                          f"modules.json {m['id']!r} : {cle} liste attendue")
                    self.assertTrue(all(isinstance(x, str) for x in m[cle]),
                                    f"modules.json {m['id']!r} : {cle} doit être une liste de chaînes")


class TestCoherenceFormatsCapacites(unittest.TestCase):
    """Invariant 6 : formats pilotes, ids uniques et capacités/actions cohérentes."""

    def test_six_formats_avec_toutes_capacites_true(self):
        data = _formats_json()
        entrees = data.get("formats", [])
        self.assertEqual(len(entrees), 6,
                         f"formats.json : 6 formats attendus, obtenu {len(entrees)}")
        ids = [e.get("id") for e in entrees]
        self.assertEqual(set(ids), set(FORMATS_PILOTES),
                         f"formats.json : formats attendus {sorted(FORMATS_PILOTES)}, "
                         f"obtenus {sorted(str(x) for x in ids)}")
        for entree in entrees:
            with self.subTest(format=entree.get("id")):
                capacites = entree.get("capacites")
                self.assertIsInstance(capacites, dict,
                                      f"formats.json {entree.get('id')!r} : capacites objet attendu")
                self.assertEqual(set(capacites), CLES_CAPACITES_FORMAT,
                                 f"formats.json {entree.get('id')!r} : clés capacites attendues "
                                 f"{sorted(CLES_CAPACITES_FORMAT)}, obtenues {sorted(capacites)}")
                for cle, valeur in capacites.items():
                    self.assertIs(valeur, True,
                                  f"formats.json {entree.get('id')!r} : capacite {cle!r} "
                                  f"attendue true, obtenue {valeur!r}")

    def test_formats_ids_non_vide_et_sans_doublon(self):
        ids = F.formats_ids()
        self.assertTrue(ids, "F.formats_ids() : liste vide")
        self.assertEqual(len(ids), len(set(ids)),
                         f"F.formats_ids() : doublons {sorted({x for x in ids if ids.count(x) > 1})}")
        self.assertEqual(set(ids), set(FORMATS_PILOTES),
                         f"F.formats_ids() : attendu {sorted(FORMATS_PILOTES)}, obtenu {sorted(ids)}")
        ids_json = [e["id"] for e in _formats_json()["formats"]]
        self.assertEqual(ids, ids_json,
                         f"formats.py/format.json : ids divergents {ids!r} != {ids_json!r}")

    def test_capacites_ids_non_vide_sans_doublon_et_coherentes(self):
        ids = A.capacites_ids()
        self.assertTrue(ids, "A.capacites_ids() : liste vide")
        self.assertEqual(len(ids), len(set(ids)),
                         f"A.capacites_ids() : doublons {sorted({x for x in ids if ids.count(x) > 1})}")
        ids_json = [c["id"] for c in A.charger_capacites()]
        self.assertEqual(ids, ids_json,
                         f"actions.py/capacites.json : ids divergents {ids!r} != {ids_json!r}")
        for cap in A.charger_capacites():
            with self.subTest(capacite=cap["id"]):
                self.assertEqual(set(cap), A.CLES_CAPACITE,
                                 f"capacites.json {cap['id']!r} : clés attendues "
                                 f"{sorted(A.CLES_CAPACITE)}, obtenues {sorted(cap)}")
                self.assertIsInstance(cap["domaine"], str)
                self.assertTrue(cap["domaine"], f"capacites.json {cap['id']!r} : domaine vide")
                self.assertTrue(cap["id"].startswith(cap["domaine"] + "."),
                                f"capacites.json {cap['id']!r} : id attendu préfixé par "
                                f"{cap['domaine'] + '.'!r}")
                self.assertIsInstance(cap["verbe"], str)
                self.assertTrue(cap["verbe"], f"capacites.json {cap['id']!r} : verbe vide")
                self.assertIsInstance(cap["permissions"], list)
                self.assertTrue(all(isinstance(x, str) for x in cap["permissions"]),
                                f"capacites.json {cap['id']!r} : permissions liste de chaînes attendue")
        self.assertTrue(A.FORMATS_ACTION, "actions.py : FORMATS_ACTION vide")
        self.assertEqual(len(A.FORMATS_ACTION), len(set(A.FORMATS_ACTION)),
                         f"actions.py : formats d'action dupliqués {A.FORMATS_ACTION}")


class TestControlesNegatifs(unittest.TestCase):
    """Contrôles négatifs : l'inconnu et les clés fermées sont refusés."""

    def test_module_inconnu_refuse(self):
        enveloppe = M.manifeste("module.inexistant")
        self.assertFalse(enveloppe["ok"], f"manifeste inconnu : {enveloppe}")
        self.assertEqual(_code_refus(enveloppe), "MODULE_INCONNU",
                         f"manifeste inconnu : code attendu MODULE_INCONNU, "
                         f"obtenu {_code_refus(enveloppe)!r}")
        for requete in ({"format": "format-inexistant"}, {"action": "action.inexistante"}):
            with self.subTest(requete=requete):
                route = M.route(requete)
                self.assertFalse(route["ok"], f"route {requete} : {route}")
                self.assertEqual(_code_refus(route), "MODULE_INCONNU",
                                 f"route {requete} : code attendu MODULE_INCONNU, "
                                 f"obtenu {_code_refus(route)!r}")
        verif = M.verifier_domaine("module.inexistant", format_="html")
        self.assertFalse(verif["ok"])
        self.assertEqual(_code_refus(verif), "MODULE_INCONNU")
        subst = M.substituer("format.html", "module.inexistant")
        self.assertFalse(subst["ok"])
        self.assertEqual(_code_refus(subst), "MODULE_INCONNU")

    def test_cle_de_manifeste_inconnue_refusee(self):
        base = copy.deepcopy(_modules_json()[0])
        avec_inconnue = copy.deepcopy(base)
        avec_inconnue["cle_inconnue"] = 1
        with self.assertRaises(Refus) as ctx:
            M._valide_module(avec_inconnue, set())
        self.assertEqual(ctx.exception.vers_dict().get("code"), "MODULE_INVALIDE",
                         f"clé de manifeste inconnue : {ctx.exception.vers_dict()}")
        sans_cle = copy.deepcopy(base)
        sans_cle.pop("refus")
        with self.assertRaises(Refus) as ctx:
            M._valide_module(sans_cle, set())
        self.assertEqual(ctx.exception.vers_dict().get("code"), "MODULE_INVALIDE",
                         f"clé de manifeste manquante : {ctx.exception.vers_dict()}")
        regime = copy.deepcopy(base)
        regime["id"] = "format.regime-inconnu"
        regime["regime"] = "magique"
        with self.assertRaises(Refus) as ctx:
            M._valide_module(regime, set())
        self.assertEqual(ctx.exception.vers_dict().get("code"), "MODULE_INVALIDE",
                         f"régime de manifeste inconnu : {ctx.exception.vers_dict()}")
        route = M.route({"format": "html", "regime": "magique"})
        self.assertFalse(route["ok"])
        self.assertEqual(_code_refus(route), "REQUETE_INVALIDE")
        route = M.route({"format": "html", "cle_inconnue": 1})
        self.assertFalse(route["ok"])
        self.assertEqual(_code_refus(route), "REQUETE_INVALIDE")

    def test_format_inconnu_refuse(self):
        corps = {"type": "document", "titre": "T", "paragraphes": [], "liste": []}
        lecture = F.lire("TITRE: x\n", "format-inexistant")
        self.assertFalse(lecture["ok"])
        self.assertEqual(_code_refus(lecture), "FORMAT_INCONNU",
                         f"F.lire format inconnu : {lecture.get('refus')}")
        rendu = F.rendre(corps, "format-inexistant")
        self.assertFalse(rendu["ok"])
        self.assertEqual(_code_refus(rendu), "FORMAT_INCONNU",
                         f"F.rendre format inconnu : {rendu.get('refus')}")
        detection = F.detecte("bonjour sans format reconnu")
        self.assertFalse(detection["ok"])
        self.assertEqual(_code_refus(detection), "FORMAT_INCONNU",
                         f"F.detecte inconnu : {detection.get('refus')}")

    def test_action_inconnue_refusee(self):
        with self.assertRaises(Refus) as ctx:
            A.resoudre_capacite("voler", "case:0")
        self.assertEqual(ctx.exception.vers_dict().get("code"), "ACTION_INCONNUE",
                         f"resoudre_capacite inconnue : {ctx.exception.vers_dict()}")
        interpretation = A.interpreter("voler case:0", "commande-console")
        self.assertFalse(interpretation["ok"])
        self.assertEqual(_code_refus(interpretation), "ACTION_INCONNUE",
                         f"A.interpreter action inconnue : {interpretation.get('refus')}")
        format_connu = A.interpreter("jouer case:0", "format-action-inexistant")
        self.assertFalse(format_connu["ok"])
        self.assertEqual(_code_refus(format_connu), "FORMAT_ACTION_INCONNU",
                         f"A.interpreter format inconnu : {format_connu.get('refus')}")


if __name__ == "__main__":
    unittest.main()
