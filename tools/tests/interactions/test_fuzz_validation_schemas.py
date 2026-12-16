#!/usr/bin/env python3
"""test_fuzz_validation_schemas.py — A222 : fuzzing déterministe du mini-validateur.

Teste `tools.interactions.validation.valider` et `valider_enveloppe` avec un
générateur aléatoire reproductible (graine 20261216) : robustesse (aucune
exception, toujours une liste de messages str), cohérence avec les enveloppes,
mots-clés JSON Schema sur des schémas synthétiques, récursion bornée et
contrôles négatifs sur les schémas réels.
"""
from __future__ import annotations

import copy
import math
import pathlib
import random
import re
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import validation as V  # noqa: E402

GRAINE = 20261216
N_INSTANCES = 300


def _decrire(valeur, profondeur: int = 0) -> str:
    """Description sûre (tronquée, sans `repr` d'un entier géant)."""
    if profondeur > 4:
        return "..."
    if valeur is None or isinstance(valeur, bool):
        return repr(valeur)
    if isinstance(valeur, int):
        if valeur.bit_length() > 4000:
            return f"<int {valeur.bit_length()} bits>"
        return repr(valeur)
    if isinstance(valeur, float):
        if math.isnan(valeur):
            return "nan"
        if math.isinf(valeur):
            return "inf" if valeur > 0 else "-inf"
        return repr(valeur)
    if isinstance(valeur, str):
        if len(valeur) > 80:
            return f"<str len={len(valeur)} debut={valeur[:30]!r}>"
        return repr(valeur)
    if isinstance(valeur, list):
        morceaux = [_decrire(x, profondeur + 1) for x in valeur[:5]]
        if len(valeur) > 5:
            morceaux.append(f"...+{len(valeur) - 5}")
        return "[" + ", ".join(morceaux) + "]"
    if isinstance(valeur, dict):
        morceaux = []
        for i, (cle, val) in enumerate(valeur.items()):
            if i >= 5:
                morceaux.append(f"...+{len(valeur) - 5} cles")
                break
            morceaux.append(f"{_decrire(cle, profondeur + 1)}: {_decrire(val, profondeur + 1)}")
        return "{" + ", ".join(morceaux) + "}"
    try:
        return repr(valeur)
    except Exception as exc:  # pragma: no cover - défensif
        return f"<repr impossible: {type(exc).__name__}>"


def _valeur_aleatoire(rng: random.Random, profondeur: int = 0):
    """Produit une valeur de type JSON (None, bool, int, float, str, list, dict)."""
    categories = ["null", "bool", "int", "float", "str"]
    if profondeur < 3:
        categories += ["list", "dict"]
    categorie = rng.choice(categories)
    if categorie == "null":
        return None
    if categorie == "bool":
        return rng.choice([True, False])
    if categorie == "int":
        genre = rng.randrange(6)
        if genre == 0:
            return 0
        if genre == 1:
            return rng.randint(-10, 10)
        if genre == 2:
            return rng.choice([-1, 1, 2, 3])
        if genre == 3:
            return rng.randint(-10**6, 10**6)
        if genre == 4:
            return rng.choice([2**63, -(2**63), 10**100])
        return 10**5000 if rng.random() < 0.05 else rng.randint(0, 5)
    if categorie == "float":
        genre = rng.randrange(7)
        if genre == 0:
            return 0.0
        if genre == 1:
            return rng.choice([1.0, -1.0, 2.5, -2.5, 1e308, -1e308])
        if genre == 2:
            return float("inf")
        if genre == 3:
            return float("-inf")
        if genre == 4:
            return float("nan")
        if genre == 5:
            return rng.uniform(-1000.0, 1000.0)
        return rng.random()
    if categorie == "str":
        genre = rng.randrange(8)
        if genre == 0:
            return ""
        if genre == 1:
            return rng.choice([
                "abc", "ABC", "ok", "refus", "und", "fr", "drave.reponse",
                "drave.annotation", "sha256:" + "a" * 64, "0" * 64,
            ])
        if genre == 2:
            alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-"
            return "".join(rng.choice(alphabet) for _ in range(rng.randrange(0, 20)))
        if genre == 3:
            return "éàü😀" * rng.randint(20, 120)
        if genre == 4:
            return "a" * rng.randint(0, 1500)
        if genre == 5:
            return rng.choice(["\x00", "ligne\nretour", '"guillemets"', "\\", " "])
        if genre == 6:
            return rng.choice(["drave.reponse", "drave.commande"]) + str(rng.randrange(3))
        return str(rng.random())
    if categorie == "list":
        return [_valeur_aleatoire(rng, profondeur + 1) for _ in range(rng.randrange(0, 5))]
    # dict : clés du domaine + clés en trop, valeurs variées, clés manquantes
    cles = [
        "schema", "version", "commande", "statut", "resultat", "rsn", "refus",
        "trace", "cout", "texte", "langue", "script", "source", "etiquettes",
        "unites_semantiques", "id", "sha256", "corps", "annotation",
        "provenance", "dictionnaire", "modules", "formats", "capacites",
        "controles", "ok", "n_ok", "n_total", "operation", "etat", "format",
        "erreur", "extra", "inconnue_1", "inconnue_2",
    ]
    n_cles = rng.randrange(0, 6)
    choisies = rng.sample(cles, min(n_cles, len(cles)))
    return {cle: _valeur_aleatoire(rng, profondeur + 1) for cle in choisies}


def _cas_limites() -> list:
    """Cas limites déterministes : chaque type et chaque piège demandé."""
    return [
        None, True, False, 0, 1, -1, 2**64, 10**5000,
        float("inf"), float("-inf"), float("nan"), 0.0, 1.0, -2.5,
        "", "a", "ABC", "ok", "drave.reponse", "drave.annotation",
        "é😀" * 120, "a" * 1200,
        [], [None, True, 1, 10**5000, float("nan"), {"x": [1, 2]}],
        [[[[]]]],
        {},
        {"schema": "drave.reponse"},
        {"schema": "drave.reponse", "version": 1},
        {"schema": "drave.reponse", "version": 10**5000},
        {"schema": "drave.reponse", "version": True},
        {"schema": [], "version": 1},
        {"schema": {"nom": "drave.reponse"}, "version": 1},
        {"schema": "drave.inconnu", "version": 1},
        {"schema": "drave.annotation", "version": 2, "texte": False,
         "langue": "FR", "refus": "x"},
        {"schema": "drave.reponse", "version": 1, "commande": 42,
         "statut": "invalide", "resultat": None, "rsn": None, "refus": None,
         "trace": "pas une liste", "cout": []},
        {"schema": True, "version": [1], "commande": {"x": 10**5000}},
        {"version": 1, "commande": True, "extra": 10**5000,
         "schema": "drave.commande"},
        {"proprietes": {"a": {"type": "integer"}}, "required": ["a"],
         "additionalProperties": False},
    ]


def generer_instances(graine: int = GRAINE, n: int = N_INSTANCES) -> list:
    """Génère `n` instances déterministes (cas limites puis tirage aléatoire)."""
    rng = random.Random(graine)
    instances = list(_cas_limites())
    while len(instances) < n:
        instances.append(_valeur_aleatoire(rng))
    return instances[:n]


def _instance_minimale(schema, profondeur: int = 0):
    """Construit une instance minimale valide pour un schéma réel (sans mutation)."""
    if profondeur > 20 or not isinstance(schema, dict):
        return None
    if "const" in schema:
        return copy.deepcopy(schema["const"])
    if "enum" in schema and schema["enum"]:
        return copy.deepcopy(schema["enum"][0])
    if "oneOf" in schema:
        for branche in schema["oneOf"]:
            candidat = _instance_minimale(branche, profondeur + 1)
            if not V.valider(candidat, schema):
                return candidat
        return _instance_minimale(schema["oneOf"][0], profondeur + 1)
    t = schema.get("type")
    if isinstance(t, list):
        t = next((x for x in t if x != "null"), t[0])
    if t is None:
        if "properties" in schema or "required" in schema:
            t = "object"
        elif "items" in schema:
            t = "array"
        elif any(k in schema for k in ("pattern", "minLength", "maxLength")):
            t = "string"
        elif "minimum" in schema or "maximum" in schema:
            t = "number"
        else:
            return None
    if t == "object":
        obj = {}
        props = schema.get("properties", {})
        for req in schema.get("required", []):
            obj[req] = _instance_minimale(props[req], profondeur + 1) if req in props else ""
        for cle, sous_schema in props.items():
            if cle not in obj:
                obj[cle] = _instance_minimale(sous_schema, profondeur + 1)
        return obj
    if t == "array":
        items = schema.get("items")
        return [_instance_minimale(items, profondeur + 1)] if isinstance(items, dict) else []
    if t == "string":
        minl = schema.get("minLength", 0)
        maxl = schema.get("maxLength")
        motif = schema.get("pattern")
        candidats = []
        if motif == r"^[a-z]{2,3}$|^und$":
            candidats.append("fr")
        if motif == r"^sha256:[0-9a-f]{64}$":
            candidats.append("sha256:" + "0" * 64)
        if motif == r"^[0-9a-f]{64}$":
            candidats.append("0" * 64)
        base = "a" * max(int(minl), 1)
        if maxl is not None and len(base) > int(maxl):
            base = base[:int(maxl)]
        candidats += [base, "", "a", "fr", "und", "sha256:" + "0" * 64,
                      "0" * 64, "abc", "2024-01-01"]
        for c in candidats:
            if len(c) < minl or (maxl is not None and len(c) > maxl):
                continue
            if motif and not re.search(motif, c):
                continue
            return c
        return base
    if t in ("integer", "number"):
        mini = schema.get("minimum")
        maxi = schema.get("maximum")
        val = mini if mini is not None else (maxi if maxi is not None else 0)
        if t == "integer" and isinstance(val, float) and val.is_integer():
            val = int(val)
        return val
    if t == "boolean":
        return True
    if t == "null":
        return None
    return None


def _enveloppe_sante() -> dict:
    from tools.interfaces import commandes
    return commandes.executer({"commande": "sante", "params": {}})


class TestFuzzValidationSchemas(unittest.TestCase):
    def _verifier(self, schema, instance, valide_attendu: bool, etiquette: str):
        """Vérifie `valider` sur un cas synthétique."""
        try:
            resultat = V.valider(instance, schema)
        except Exception as exc:
            self.fail(
                f"{etiquette} : exception inattendue {type(exc).__name__}: {exc} "
                f"| instance={_decrire(instance)} | schema={_decrire(schema)}"
            )
        self.assertIsInstance(resultat, list, etiquette)
        self.assertTrue(all(isinstance(m, str) for m in resultat), etiquette)
        if valide_attendu:
            self.assertEqual(
                resultat, [],
                f"{etiquette} : instance={_decrire(instance)} "
                f"schema={_decrire(schema)} devait être valide, reçu={_decrire(resultat)}",
            )
        else:
            self.assertTrue(
                resultat,
                f"{etiquette} : instance={_decrire(instance)} "
                f"schema={_decrire(schema)} devait être invalide, reçu=[]",
            )

    def test_fuzz_valider_robustesse(self):
        """300 instances × tous les schémas : jamais d'exception, toujours list[str]."""
        schemas = V.charger_schemas()
        instances = generer_instances()
        self.assertEqual(len(instances), N_INSTANCES)
        nb_appels = 0
        nb_exceptions = 0
        nb_retours_invalides = 0
        exemples_exceptions = []
        exemples_retours = []
        for i, instance in enumerate(instances):
            for nom in sorted(schemas):
                schema = schemas[nom]
                nb_appels += 1
                try:
                    resultat = V.valider(instance, schema)
                except Exception as exc:
                    nb_exceptions += 1
                    if len(exemples_exceptions) < 8:
                        exemples_exceptions.append(
                            f"instance#{i}={_decrire(instance)} | schema={nom} | "
                            f"attendu=list[str] sans exception | obtenu={type(exc).__name__}: {exc}"
                        )
                    continue
                if not isinstance(resultat, list) or not all(isinstance(m, str) for m in resultat):
                    nb_retours_invalides += 1
                    if len(exemples_retours) < 5:
                        exemples_retours.append(
                            f"instance#{i}={_decrire(instance)} | schema={nom} | "
                            f"attendu=list[str] | obtenu={type(resultat).__name__}: "
                            f"{_decrire(resultat)}"
                        )
        self.assertEqual(nb_appels, len(instances) * len(schemas))
        if nb_exceptions or nb_retours_invalides:
            self.fail(
                f"fuzz valider (graine={GRAINE}, {len(instances)} instances, "
                f"{nb_appels} appels) : {nb_exceptions} exception(s), "
                f"{nb_retours_invalides} retour(s) invalide(s) ; exemples : "
                + " || ".join(exemples_exceptions + exemples_retours)
            )

    def test_fuzz_valider_enveloppe_robustesse(self):
        """300 instances aléatoires : valider_enveloppe ne lève jamais, rend (bool, list[str])."""
        schemas = V.charger_schemas()
        instances = generer_instances()
        self.assertEqual(len(instances), N_INSTANCES)
        nb_exceptions = 0
        nb_retours_invalides = 0
        exemples_exceptions = []
        exemples_retours = []
        for i, instance in enumerate(instances):
            try:
                ok, erreurs = V.valider_enveloppe(instance, schemas)
            except Exception as exc:
                nb_exceptions += 1
                if len(exemples_exceptions) < 8:
                    exemples_exceptions.append(
                        f"instance#{i}={_decrire(instance)} | "
                        f"attendu=(bool, list[str]) sans exception | "
                        f"obtenu={type(exc).__name__}: {exc}"
                    )
                continue
            if not (
                isinstance(ok, bool)
                and isinstance(erreurs, list)
                and all(isinstance(m, str) for m in erreurs)
            ):
                nb_retours_invalides += 1
                if len(exemples_retours) < 5:
                    exemples_retours.append(
                        f"instance#{i}={_decrire(instance)} | "
                        f"attendu=(bool, list[str]) | obtenu=({type(ok).__name__}, "
                        f"{type(erreurs).__name__}) : {_decrire(erreurs)}"
                    )
        if nb_exceptions or nb_retours_invalides:
            self.fail(
                f"fuzz valider_enveloppe (graine={GRAINE}, {len(instances)} instances) : "
                f"{nb_exceptions} exception(s), {nb_retours_invalides} retour(s) invalide(s) ; "
                f"exemples : " + " || ".join(exemples_exceptions + exemples_retours)
            )

    def test_coherence_valider_et_enveloppe(self):
        """valider(x, schema)==[] implique valider_enveloppe(x) ok (schéma adapté)."""
        schemas = V.charger_schemas()
        self.assertGreater(len(schemas), 0)
        for cle in sorted(schemas):
            schema = schemas[cle]
            instance = _instance_minimale(schema)
            with self.subTest(schema=cle):
                err = V.valider(instance, schema)
                self.assertEqual(
                    err, [],
                    f"{cle} : instance minimale invalide : {_decrire(instance)} / {_decrire(err)}",
                )
                self.assertIsInstance(instance, dict)
                nom_attendu = schema.get("properties", {}).get("schema", {}).get("const")
                self.assertEqual(instance.get("schema"), nom_attendu)
                ok, err_env = V.valider_enveloppe(instance, schemas)
                self.assertTrue(
                    ok,
                    f"{cle} : valider(x, schema)==[] mais enveloppe refusée : "
                    f"instance={_decrire(instance)} erreurs={_decrire(err_env)}",
                )
                self.assertEqual(err_env, [])

    def test_schemas_circulaires_et_one_of_non_trivial(self):
        """Schéma circulaire + oneOf imbriqué : terminaison à profondeur bornée."""
        rec = {"type": "object", "properties": {"valeur": {"type": "integer"}}}
        rec["properties"]["enfant"] = rec
        self.assertEqual(
            V.valider({"valeur": 1, "enfant": {"valeur": 2, "enfant": {"valeur": 3}}}, rec),
            [],
        )
        self.assertEqual(V.valider({}, rec), [])
        errs = V.valider(
            {"valeur": 1, "enfant": {"valeur": 2, "enfant": {"valeur": "trois"}}}, rec
        )
        self.assertTrue(
            any("$.enfant.enfant.valeur" in e and "type" in e for e in errs),
            f"chemin profond attendu, reçu : {_decrire(errs)}",
        )

        rec_arr = {"type": "array"}
        rec_arr["items"] = rec_arr
        self.assertEqual(V.valider([[[[]]]], rec_arr), [])
        errs_arr = V.valider([[[1]]], rec_arr)
        self.assertTrue(
            any("$[0][0][0]" in e for e in errs_arr),
            f"chemin de liste profonde attendu, reçu : {_decrire(errs_arr)}",
        )

        s_one = {"type": "integer"}
        for _ in range(5):
            s_one = {"oneOf": [s_one, {"type": "string"}]}
        for inst in [1, "x", None, 1.5, [], {}]:
            res = V.valider(inst, s_one)
            self.assertIsInstance(res, list)
            self.assertTrue(all(isinstance(m, str) for m in res))

    def test_mots_cles_schemas_synthetiques(self):
        """Cas valides/invalides pour chaque mot-clé supporté."""
        cas = [
            # type
            ({"type": "null"}, None, True, "type null valide"),
            ({"type": "null"}, False, False, "type null refuse bool"),
            ({"type": "null"}, 0, False, "type null refuse int"),
            ({"type": "boolean"}, True, True, "type boolean True"),
            ({"type": "boolean"}, False, True, "type boolean False"),
            ({"type": "boolean"}, 0, False, "type boolean refuse 0"),
            ({"type": "boolean"}, 1, False, "type boolean refuse 1"),
            ({"type": "integer"}, 0, True, "type integer 0"),
            ({"type": "integer"}, -5, True, "type integer negatif"),
            ({"type": "integer"}, 10**5000, True, "type integer enorme"),
            ({"type": "integer"}, 2.0, False, "type integer refuse float 2.0"),
            ({"type": "integer"}, 2.5, False, "type integer refuse float 2.5"),
            ({"type": "integer"}, True, False, "type integer refuse True"),
            ({"type": "integer"}, False, False, "type integer refuse False"),
            ({"type": "integer"}, "1", False, "type integer refuse str"),
            ({"type": "number"}, 0, True, "type number accepte int"),
            ({"type": "number"}, 2.5, True, "type number accepte float"),
            ({"type": "number"}, -10**20, True, "type number accepte int negatif"),
            ({"type": "number"}, 10**5000, True, "type number accepte int enorme"),
            ({"type": "number"}, True, False, "type number refuse True"),
            ({"type": "number"}, False, False, "type number refuse False"),
            ({"type": "number"}, "2", False, "type number refuse str"),
            ({"type": "string"}, "", True, "type string vide"),
            ({"type": "string"}, "é😀", True, "type string unicode"),
            ({"type": "string"}, 1, False, "type string refuse int"),
            ({"type": "string"}, True, False, "type string refuse bool"),
            ({"type": "array"}, [], True, "type array vide"),
            ({"type": "array"}, [1, "a", None], True, "type array mixte"),
            ({"type": "array"}, {}, False, "type array refuse objet"),
            ({"type": "object"}, {}, True, "type object vide"),
            ({"type": "object"}, {"a": 1}, True, "type object simple"),
            ({"type": "object"}, [], False, "type object refuse liste"),
            ({"type": ["string", "null"]}, "x", True, "type union string"),
            ({"type": ["string", "null"]}, None, True, "type union null"),
            ({"type": ["string", "null"]}, 0, False, "type union refuse int"),
            ({"type": ["integer", "boolean"]}, 1, True, "type union integer"),
            ({"type": ["integer", "boolean"]}, True, True, "type union boolean"),
            ({"type": ["integer", "boolean"]}, 1.0, False, "type union refuse float"),
            # const
            ({"const": 5}, 5, True, "const 5 valide"),
            ({"const": 5}, 6, False, "const 5 refuse 6"),
            ({"const": "drave.reponse"}, "drave.reponse", True, "const str valide"),
            ({"const": "drave.reponse"}, "autre", False, "const str refuse autre"),
            ({"const": None}, None, True, "const null valide"),
            ({"const": None}, 0, False, "const null refuse 0"),
            ({"const": [1, 2]}, [1, 2], True, "const liste valide"),
            ({"const": [1, 2]}, [2, 1], False, "const liste refuse ordre"),
            ({"const": {"a": 1}}, {"a": 1}, True, "const objet valide"),
            ({"const": {"a": 1}}, {"a": 1, "b": 2}, False, "const objet refuse extra"),
            # enum
            ({"enum": ["a", "b", None, 2]}, "a", True, "enum str valide"),
            ({"enum": ["a", "b", None, 2]}, None, True, "enum null valide"),
            ({"enum": ["a", "b", None, 2]}, 2, True, "enum int valide"),
            ({"enum": ["a", "b", None, 2]}, "c", False, "enum hors liste"),
            ({"enum": ["a", "b", None, 2]}, 3, False, "enum int hors liste"),
            ({"enum": []}, "a", False, "enum vide refuse tout"),
            ({"enum": [[1, 2], {"a": 1}]}, [1, 2], True, "enum liste valide"),
            ({"enum": [[1, 2], {"a": 1}]}, [2, 1], False, "enum liste hors liste"),
            # required
            ({"type": "object", "required": ["a", "b"]}, {"a": 1, "b": 2}, True, "required present"),
            ({"type": "object", "required": ["a", "b"]}, {"a": 1}, False, "required b absent"),
            ({"type": "object", "required": ["a", "b"]}, {}, False, "required tous absents"),
            ({"type": "object", "required": ["a"]}, {"a": None}, True, "required valeur null"),
            # properties
            ({"type": "object", "properties": {"a": {"type": "integer"},
                                               "b": {"type": "string", "minLength": 2}}},
             {"a": 1, "b": "xy"}, True, "properties valides"),
            ({"type": "object", "properties": {"a": {"type": "integer"},
                                               "b": {"type": "string", "minLength": 2}}},
             {"a": 1, "b": "x"}, False, "properties b trop court"),
            ({"type": "object", "properties": {"a": {"type": "integer"}}},
             {"a": "1"}, False, "properties a mauvais type"),
            ({"type": "object", "properties": {"a": {"type": "integer"}}},
             {"a": 1}, True, "properties cle optionnelle absente toleree"),
            # additionalProperties
            ({"type": "object", "properties": {"a": {"type": "integer"}},
              "additionalProperties": False}, {"a": 1}, True, "additionalProperties false ok"),
            ({"type": "object", "properties": {"a": {"type": "integer"}},
              "additionalProperties": False}, {"a": 1, "b": 2}, False,
             "additionalProperties false refuse extra"),
            ({"type": "object", "properties": {"a": {"type": "integer"}},
              "additionalProperties": False}, {"b": 2}, False,
             "additionalProperties false refuse inconnue"),
            ({"type": "object", "properties": {"a": {"type": "integer"}}},
             {"a": 1, "b": 2}, True, "additionalProperties absent autorise extra"),
            ({"type": "object", "additionalProperties": True}, {"x": 1}, True,
             "additionalProperties true autorise"),
            # items
            ({"type": "array", "items": {"type": "integer"}}, [], True, "items liste vide"),
            ({"type": "array", "items": {"type": "integer"}}, [1, 2, 3], True, "items valides"),
            ({"type": "array", "items": {"type": "integer"}}, [1, "2"], False, "items element str"),
            ({"type": "array", "items": {"type": "integer"}}, [True], False, "items refuse bool"),
            ({"type": "array", "items": {"type": "integer"}}, [1.0], False, "items refuse float"),
            ({"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
             [["a"], []], True, "items imbriques valides"),
            ({"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
             [["a"], [1]], False, "items imbriques invalides"),
            # pattern
            ({"type": "string", "pattern": "^[a-z]+$"}, "abc", True, "pattern valide"),
            ({"type": "string", "pattern": "^[a-z]+$"}, "", False, "pattern vide refuse"),
            ({"type": "string", "pattern": "^[a-z]+$"}, "ABC", False, "pattern majuscules refuse"),
            ({"type": "string", "pattern": "^[a-z]+$"}, "abc1", False, "pattern chiffre refuse"),
            ({"type": "string", "pattern": "[0-9]+"}, "abc123", True, "pattern recherche non ancre"),
            ({"type": "string", "pattern": "[0-9]+"}, "abc", False, "pattern absent refuse"),
            ({"type": "string", "pattern": "^[a-z]{2,3}$|^und$"}, "fr", True, "pattern alternation fr"),
            ({"type": "string", "pattern": "^[a-z]{2,3}$|^und$"}, "und", True, "pattern alternation und"),
            ({"type": "string", "pattern": "^[a-z]{2,3}$|^und$"}, "FR", False,
             "pattern alternation majuscules"),
            ({"type": "string", "pattern": "^[a-z]{2,3}$|^und$"}, "abcd", False,
             "pattern alternation trop long"),
            # minimum / maximum
            ({"type": "number", "minimum": 0}, 0, True, "minimum borne egale"),
            ({"type": "number", "minimum": 0}, 5.5, True, "minimum au dessus"),
            ({"type": "number", "minimum": 0}, -0.0001, False, "minimum en dessous"),
            ({"type": "number", "maximum": 10}, 10, True, "maximum borne egale"),
            ({"type": "number", "maximum": 10}, -5, True, "maximum en dessous"),
            ({"type": "number", "maximum": 10}, 10.0001, False, "maximum au dessus"),
            ({"type": "number", "minimum": 0, "maximum": 10}, 0, True, "intervalle min"),
            ({"type": "number", "minimum": 0, "maximum": 10}, 10, True, "intervalle max"),
            ({"type": "number", "minimum": 0, "maximum": 10}, 11, False, "intervalle hors max"),
            ({"type": "number", "minimum": 10, "maximum": 0}, 5, False, "bornes inverses refuse 5"),
            ({"type": "number", "minimum": 10, "maximum": 0}, 0, False, "bornes inverses refuse 0"),
            ({"type": "number", "minimum": 10, "maximum": 0}, 10, False, "bornes inverses refuse 10"),
            ({"type": "integer", "minimum": 0, "maximum": 2}, 2, True, "integer intervalle ok"),
            ({"type": "integer", "minimum": 0, "maximum": 2}, 3, False, "integer hors intervalle"),
            ({"type": "integer", "maximum": 10}, 10**5000, False, "integer enorme hors max"),
            # minLength / maxLength
            ({"type": "string", "minLength": 2, "maxLength": 4}, "ab", True, "minLength borne basse"),
            ({"type": "string", "minLength": 2, "maxLength": 4}, "abcd", True, "maxLength borne haute"),
            ({"type": "string", "minLength": 2, "maxLength": 4}, "a", False, "minLength trop court"),
            ({"type": "string", "minLength": 2, "maxLength": 4}, "abcde", False,
             "maxLength trop long"),
            ({"type": "string", "minLength": 2, "maxLength": 4}, "é😀", True,
             "longueur unicode code points"),
            ({"minLength": 2}, "a", False, "minLength s applique aux str"),
            ({"minLength": 2}, 123, True, "minLength ignore les nombres"),
            # oneOf
            ({"oneOf": [{"type": "integer"}, {"type": "string"}]}, 1, True, "oneOf integer"),
            ({"oneOf": [{"type": "integer"}, {"type": "string"}]}, "x", True, "oneOf string"),
            ({"oneOf": [{"type": "integer"}, {"type": "string"}]}, True, False,
             "oneOf refuse bool"),
            ({"oneOf": [{"type": "integer"}, {"type": "string"}]}, 1.5, False,
             "oneOf refuse float"),
            ({"oneOf": [{"type": "integer"}, {"type": "string"}]}, None, False,
             "oneOf aucune branche"),
            ({"oneOf": [{"type": "integer"}, {"minimum": 0}]}, -1, True,
             "oneOf non trivial une branche"),
            ({"oneOf": [{"type": "integer"}, {"minimum": 0}]}, 1, False,
             "oneOf non trivial deux branches"),
            ({"oneOf": [{"type": "integer"}, {"minimum": 0}]}, -0.5, False,
             "oneOf non trivial zero branche"),
            ({"oneOf": [{"oneOf": [{"type": "integer"}, {"type": "string"}]},
                        {"type": "null"}]}, 1, True, "oneOf imbrique integer"),
            ({"oneOf": [{"oneOf": [{"type": "integer"}, {"type": "string"}]},
                        {"type": "null"}]}, None, True, "oneOf imbrique null"),
            ({"oneOf": [{"oneOf": [{"type": "integer"}, {"type": "string"}]},
                        {"type": "null"}]}, 1.5, False, "oneOf imbrique invalide"),
            ({"oneOf": []}, "x", False, "oneOf vide refuse tout"),
        ]
        for schema, instance, attendu, etiquette in cas:
            with self.subTest(etiquette=etiquette):
                self._verifier(schema, instance, attendu, etiquette)

    def test_booleens_distincts_des_entiers_const_enum(self):
        """JSON Schema : true/false ne sont jamais égaux à 1/0 dans const et enum."""
        cas = [
            ({"const": 1}, True, "const 1 refuse True"),
            ({"const": True}, 1, "const True refuse 1"),
            ({"const": 0}, False, "const 0 refuse False"),
            ({"const": False}, 0, "const False refuse 0"),
            ({"enum": [1, 2]}, True, "enum [1,2] refuse True"),
            ({"enum": [True]}, 1, "enum [True] refuse 1"),
            ({"enum": [0]}, False, "enum [0] refuse False"),
            ({"enum": [False]}, 0, "enum [False] refuse 0"),
        ]
        for schema, instance, etiquette in cas:
            with self.subTest(etiquette=etiquette):
                res = V.valider(instance, schema)
                self.assertIsInstance(res, list)
                self.assertTrue(
                    res,
                    f"{etiquette} : instance={_decrire(instance)} schema={_decrire(schema)} "
                    f"attendu=rejeté, obtenu={_decrire(res)}",
                )
        env = _enveloppe_sante()
        mod = copy.deepcopy(env)
        mod["version"] = True
        schemas = V.charger_schemas()
        ok, err = V.valider_enveloppe(mod, schemas)
        self.assertFalse(
            ok,
            f"enveloppe drave.reponse avec version=True : attendu rejetée, obtenu ok={ok} "
            f"erreurs={_decrire(err)}",
        )
        self.assertTrue(err)

    def test_controle_negatif_schemas_reels(self):
        """Les schémas réels rejettent des instances non conformes (pas de faux positifs)."""
        schemas = V.charger_schemas()
        non_conformes = [
            None, True, False, 0, 1, -1, "x", "", [], [1],
            {}, {"schema": "drave.reponse"}, {"version": 1},
            {"commande": "sante", "params": {}},
        ]
        total_rejets = 0
        for nom, schema in schemas.items():
            rejets = 0
            for inst in non_conformes:
                try:
                    err = V.valider(inst, schema)
                except Exception as exc:
                    self.fail(
                        f"schema={nom} instance={_decrire(inst)} : exception "
                        f"{type(exc).__name__}: {exc}"
                    )
                if err:
                    rejets += 1
            self.assertGreaterEqual(
                rejets, len(non_conformes) // 2,
                f"schema={nom} : trop peu de rejets ({rejets}/{len(non_conformes)})",
            )
            total_rejets += rejets
        self.assertGreater(total_rejets, 0)

    def test_enveloppe_sante_valide_et_modifications_rejetees(self):
        """Enveloppe réelle drave.reponse valide, puis trois modifications rejetées."""
        schemas = V.charger_schemas()
        env = _enveloppe_sante()
        self.assertIsInstance(env, dict)
        self.assertEqual(env.get("schema"), "drave.reponse")
        nom = env["schema"]
        version = env.get("version")
        cle = f"{nom}@{version}" if f"{nom}@{version}" in schemas else nom
        self.assertIn(cle, schemas)

        err_direct = V.valider(env, schemas[cle])
        self.assertEqual(
            err_direct, [],
            f"enveloppe sante invalide pour {cle} : {_decrire(err_direct)}",
        )
        self.assertEqual(
            V.valider_enveloppe(env, schemas), (True, []),
            "valider_enveloppe doit accepter l'enveloppe sante valide",
        )

        # 1) champ requis retiré
        mod_requis = copy.deepcopy(env)
        del mod_requis["commande"]
        ok, err = V.valider_enveloppe(mod_requis, schemas)
        self.assertFalse(ok)
        self.assertTrue(all(isinstance(m, str) and m for m in err))
        self.assertTrue(any("commande" in m or "requise" in m for m in err),
                        f"message de clé requise attendu, reçu : {_decrire(err)}")

        # 2) const faux (version inconnue -> const 1 non respecté)
        mod_const = copy.deepcopy(env)
        mod_const["version"] = 999
        ok, err = V.valider_enveloppe(mod_const, schemas)
        self.assertFalse(ok)
        self.assertTrue(all(isinstance(m, str) and m for m in err))
        self.assertTrue(any("const" in m for m in err),
                        f"message de const attendu, reçu : {_decrire(err)}")

        # 3) type faux
        mod_type = copy.deepcopy(env)
        mod_type["commande"] = 42
        ok, err = V.valider_enveloppe(mod_type, schemas)
        self.assertFalse(ok)
        self.assertTrue(all(isinstance(m, str) and m for m in err))
        self.assertTrue(any("type" in m for m in err),
                        f"message de type attendu, reçu : {_decrire(err)}")

        # 4) schéma inconnu
        mod_inconnu = copy.deepcopy(env)
        mod_inconnu["schema"] = "drave.inconnu"
        ok, err = V.valider_enveloppe(mod_inconnu, schemas)
        self.assertFalse(ok)
        self.assertTrue(all(isinstance(m, str) and m for m in err))
        self.assertTrue(any("inconnu" in m for m in err),
                        f"message de schéma inconnu attendu, reçu : {_decrire(err)}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
