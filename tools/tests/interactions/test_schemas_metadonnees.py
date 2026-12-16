#!/usr/bin/env python3
"""test_schemas_metadonnees.py — A242 : qualité et métadonnées des schémas drave-*.json.

Vérifie que chaque schéma est un objet JSON bien formé, porte les métadonnées attendues,
que `$id` et les couples `(schema.const, version.const)` sont uniques, que le nom de fichier
est cohérent avec `schema.const` (sauf exceptions réelles documentées ci-dessous), que les
`$ref` internes résolvent, que les types sont connus et que `required` ne cite que des clés
de `properties`. Expose `verifier_schema(chemin)` et le teste sur fichiers temporaires.
"""
from __future__ import annotations

import copy
import json
import pathlib
import re
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import validation  # noqa: E402

SCHEMAS_DIR = RACINE / "tools" / "schemas"
FICHIERS = sorted(SCHEMAS_DIR.glob("drave-*.json"))
TYPES_JSON = frozenset(
    {"object", "array", "string", "integer", "number", "boolean", "null"}
)

# Exceptions réelles documentées : `drave-requete-v1.json` est le nom historique du
# schéma `drave.commande` (requête de commande transformée en `drave.reponse`).
EXCEPTIONS_NOM_FICHIER = {
    "drave-requete-v1.json": "drave.commande",
}

_ABSENT = object()


def _resoudre_ref(racine, ref: str):
    """Résout un pointeur JSON interne `#/...` ; rend `_ABSENT` s'il ne résout pas."""
    if ref == "#":
        return racine
    if not ref.startswith("#/"):
        return _ABSENT
    courant = racine
    for brut in ref[2:].split("/"):
        segment = brut.replace("~1", "/").replace("~0", "~")
        if isinstance(courant, dict):
            if segment not in courant:
                return _ABSENT
            courant = courant[segment]
        elif isinstance(courant, list):
            if not segment.isdigit():
                return _ABSENT
            indice = int(segment)
            if indice >= len(courant):
                return _ABSENT
            courant = courant[indice]
        else:
            return _ABSENT
    return courant


def _verifier_noeud(noeud, chemin: str, racine, erreurs: list[str]) -> None:
    """Parcourt un nœud de schéma (sans confondre la table `properties` avec un schéma)."""
    if not isinstance(noeud, dict):
        return

    if "$ref" in noeud:
        ref = noeud["$ref"]
        if not isinstance(ref, str):
            erreurs.append(f"{chemin}: $ref doit être une chaîne")
        elif ref.startswith("#"):
            if _resoudre_ref(racine, ref) is _ABSENT:
                erreurs.append(f"{chemin}: $ref interne non résolu {ref!r}")
        else:
            erreurs.append(f"{chemin}: $ref externe non pris en charge {ref!r}")

    if "type" in noeud:
        type_declare = noeud["type"]
        if isinstance(type_declare, str):
            if type_declare not in TYPES_JSON:
                erreurs.append(f"{chemin}: type inconnu {type_declare!r}")
        elif isinstance(type_declare, list):
            if not type_declare:
                erreurs.append(f"{chemin}: type liste vide")
            for t in type_declare:
                if not isinstance(t, str) or t not in TYPES_JSON:
                    erreurs.append(f"{chemin}: type inconnu {t!r}")
        else:
            erreurs.append(f"{chemin}: type doit être une chaîne ou une liste")

    if "required" in noeud:
        req = noeud["required"]
        if not isinstance(req, list) or not all(isinstance(x, str) for x in req):
            erreurs.append(f"{chemin}: required doit être une liste de chaînes")
        elif "properties" in noeud:
            props = noeud["properties"]
            if not isinstance(props, dict):
                erreurs.append(f"{chemin}.properties: objet attendu")
            else:
                for cle in req:
                    if cle not in props:
                        erreurs.append(
                            f"{chemin}: clé required {cle!r} absente de properties"
                        )
    elif "properties" in noeud and not isinstance(noeud["properties"], dict):
        erreurs.append(f"{chemin}.properties: objet attendu")

    props = noeud.get("properties")
    if isinstance(props, dict):
        for nom, sous in props.items():
            _verifier_noeud(sous, f"{chemin}.properties.{nom}", racine, erreurs)

    for cle in ("patternProperties", "$defs", "definitions", "dependentSchemas"):
        conteneur = noeud.get(cle)
        if isinstance(conteneur, dict):
            for nom, sous in conteneur.items():
                _verifier_noeud(
                    sous, f"{chemin}.{cle}.{nom}", racine, erreurs
                )

    items = noeud.get("items")
    if isinstance(items, list):
        for i, sous in enumerate(items):
            _verifier_noeud(sous, f"{chemin}.items[{i}]", racine, erreurs)
    elif isinstance(items, dict):
        _verifier_noeud(items, f"{chemin}.items", racine, erreurs)

    for cle in ("oneOf", "anyOf", "allOf", "prefixItems"):
        conteneur = noeud.get(cle)
        if isinstance(conteneur, list):
            for i, sous in enumerate(conteneur):
                _verifier_noeud(
                    sous, f"{chemin}.{cle}[{i}]", racine, erreurs
                )

    for cle in (
        "additionalProperties",
        "additionalItems",
        "contains",
        "propertyNames",
        "not",
        "if",
        "then",
        "else",
    ):
        sous = noeud.get(cle)
        if isinstance(sous, dict):
            _verifier_noeud(sous, f"{chemin}.{cle}", racine, erreurs)


def verifier_schema(chemin) -> list[str]:
    """Vérifie un schéma JSON ; rend la liste des écarts (vide si conforme)."""
    chemin = pathlib.Path(chemin)
    nom = chemin.name
    erreurs: list[str] = []
    try:
        doc = json.loads(chemin.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return [f"{nom}: lecture/JSON invalide ({exc})"]
    if not isinstance(doc, dict):
        return [f"{nom}: objet JSON attendu, reçu {type(doc).__name__}"]

    schema_uri = doc.get("$schema")
    if not isinstance(schema_uri, str) or "json-schema.org" not in schema_uri:
        erreurs.append(f"{nom}: $schema absent ou sans json-schema.org")

    titre = doc.get("title")
    if not isinstance(titre, str) or not titre.strip():
        erreurs.append(f"{nom}: title absent ou vide")

    type_racine = doc.get("type")
    if type_racine == "array":
        justification = doc.get("description")
        if not isinstance(justification, str) or not justification.strip():
            erreurs.append(
                f"{nom}: type array sans justification (description non vide requise)"
            )
    elif type_racine != "object":
        erreurs.append(
            f"{nom}: type racine {type_racine!r} (object ou array justifié attendu)"
        )

    if "required" not in doc:
        erreurs.append(f"{nom}: clé required absente")

    props = doc.get("properties")
    if props is not None and not isinstance(props, dict):
        erreurs.append(f"{nom}: properties doit être un objet")
        props = None

    if isinstance(props, dict):
        if "schema" in props:
            bloc = props["schema"]
            const = bloc.get("const") if isinstance(bloc, dict) else None
            if not isinstance(const, str) or not const.startswith("drave."):
                erreurs.append(
                    f"{nom}: properties.schema.const doit être une chaîne "
                    "commençant par 'drave.'"
                )
        if "version" in props:
            bloc = props["version"]
            const = bloc.get("const") if isinstance(bloc, dict) else None
            schema_const = (props.get("schema") or {}).get("const")
            if const is None and schema_const == "drave.info":
                if not isinstance(bloc, dict) or "type" not in bloc:
                    erreurs.append(f"{nom}: drave.info version doit déclarer un type")
            elif isinstance(const, bool) or not isinstance(const, int) or const < 1:
                erreurs.append(
                    f"{nom}: properties.version.const doit être un entier >= 1"
                )

    _verifier_noeud(doc, nom, doc, erreurs)
    return erreurs


class TestSchemasMetadonnees(unittest.TestCase):
    def _lire(self, chemin) -> dict:
        return json.loads(pathlib.Path(chemin).read_text(encoding="utf-8"))

    def test_parse_objet_et_champs_racine(self):
        self.assertGreaterEqual(
            len(FICHIERS), 17, "au moins 17 schémas drave-*.json attendus"
        )
        for p in FICHIERS:
            with self.subTest(fichier=p.name):
                d = self._lire(p)
                self.assertIsInstance(d, dict)
                self.assertIsInstance(d.get("$schema"), str)
                self.assertIn("json-schema.org", d["$schema"])
                self.assertTrue(
                    isinstance(d.get("title"), str) and d["title"].strip()
                )
                self.assertIn(d.get("type"), ("object", "array"))
                if d["type"] == "array":
                    self.assertTrue(
                        isinstance(d.get("description"), str)
                        and d["description"].strip()
                    )
                self.assertIsInstance(d.get("required"), list)
                self.assertTrue(
                    all(isinstance(x, str) for x in d["required"])
                )
                props = d.get("properties", {})
                self.assertIsInstance(props, dict)
                if "schema" in props:
                    bloc = props["schema"]
                    const = bloc.get("const") if isinstance(bloc, dict) else None
                    self.assertIsInstance(const, str)
                    self.assertTrue(const.startswith("drave."))
                if "version" in props:
                    bloc = props["version"]
                    const = bloc.get("const") if isinstance(bloc, dict) else None
                    schema_const = (props.get("schema") or {}).get("const")
                    if const is None and schema_const == "drave.info":
                        # drave.info : version polymorphe (1 pour sante/capacites,
                        # "0.1.0" pour version) — pas de const unique (A251).
                        self.assertIn("type", bloc)
                    else:
                        self.assertIsInstance(const, int)
                        self.assertNotIsInstance(const, bool)
                        self.assertGreaterEqual(const, 1)

    def test_verifier_schema_accepte_tous_les_schemas(self):
        for p in FICHIERS:
            with self.subTest(fichier=p.name):
                self.assertEqual(verifier_schema(p), [], p.name)

    def test_unicite_ids_et_couples(self):
        ids: dict[str, str] = {}
        couples: dict[tuple, str] = {}
        for p in FICHIERS:
            with self.subTest(fichier=p.name):
                d = self._lire(p)
                if "$id" in d:
                    self.assertIsInstance(d["$id"], str, p.name)
                    self.assertNotIn(
                        d["$id"],
                        ids,
                        f"$id dupliqué : {p.name} et {ids.get(d['$id'])}",
                    )
                    ids[d["$id"]] = p.name
                props = d.get("properties", {})
                bloc_schema = props.get("schema")
                bloc_version = props.get("version")
                const_schema = (
                    bloc_schema.get("const")
                    if isinstance(bloc_schema, dict)
                    else None
                )
                const_version = (
                    bloc_version.get("const")
                    if isinstance(bloc_version, dict)
                    else None
                )
                couple = (const_schema, const_version)
                self.assertNotIn(
                    couple,
                    couples,
                    f"couple {couple!r} dupliqué : {p.name} et {couples.get(couple)}",
                )
                couples[couple] = p.name

    def test_coherence_nom_fichier_et_schema_const(self):
        for p in FICHIERS:
            with self.subTest(fichier=p.name):
                d = self._lire(p)
                m = re.fullmatch(r"drave-([a-z0-9-]+)-v(\d+)\.json", p.name)
                self.assertIsNotNone(m, f"nom de fichier inattendu : {p.name}")
                nom_attendu = "drave." + m.group(1).replace("-", ".")
                version_attendue = int(m.group(2))
                props = d.get("properties", {})
                bloc_schema = props.get("schema")
                bloc_version = props.get("version")
                schema_const = (
                    bloc_schema.get("const")
                    if isinstance(bloc_schema, dict)
                    else None
                )
                version_const = (
                    bloc_version.get("const")
                    if isinstance(bloc_version, dict)
                    else None
                )
                if p.name in EXCEPTIONS_NOM_FICHIER:
                    self.assertEqual(
                        schema_const, EXCEPTIONS_NOM_FICHIER[p.name], p.name
                    )
                else:
                    self.assertEqual(schema_const, nom_attendu, p.name)
                if p.name == "drave-info-v1.json":
                    self.assertIsNone(version_const, p.name)
                else:
                    self.assertEqual(version_const, version_attendue, p.name)
        for nom_fichier in EXCEPTIONS_NOM_FICHIER:
            self.assertTrue(
                (SCHEMAS_DIR / nom_fichier).is_file(),
                f"exception documentée sans fichier : {nom_fichier}",
            )

    def test_schemas_attendus_presents(self):
        schemas = validation.charger_schemas()
        for nom in (
            "drave.diagnostic",
            "drave.reponse",
            "drave.commande",
            "drave.annotation",
            "drave.annotation@1",
            "drave.annotation@2",
        ):
            self.assertIn(nom, schemas, f"schéma attendu absent : {nom}")
        self.assertEqual(
            schemas["drave.annotation@1"]["properties"]["version"]["const"], 1
        )
        self.assertEqual(
            schemas["drave.annotation@2"]["properties"]["version"]["const"], 2
        )

    def test_charger_schemas_ensemble_exact(self):
        attendu: set[str] = set()
        for p in FICHIERS:
            d = self._lire(p)
            nom = str(
                d.get("properties", {}).get("schema", {}).get("const") or p.stem
            )
            version = d.get("properties", {}).get("version", {}).get("const")
            if version is not None:
                attendu.add(f"{nom}@{version}")
            attendu.add(nom)
        obtenu = set(validation.charger_schemas().keys())
        self.assertEqual(
            obtenu,
            attendu,
            f"manquants={sorted(attendu - obtenu)}, "
            f"en_trop={sorted(obtenu - attendu)}",
        )

    def test_controle_negatif_verifier_schema(self):
        minimal = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "title": "drave.test v1",
            "type": "object",
            "required": ["schema", "version"],
            "properties": {
                "schema": {"const": "drave.test"},
                "version": {"const": 1},
            },
        }
        sans_schema = copy.deepcopy(minimal)
        del sans_schema["$schema"]
        sans_titre = copy.deepcopy(minimal)
        del sans_titre["title"]
        hors_props = copy.deepcopy(minimal)
        hors_props["required"] = ["schema", "version", "absente"]
        ref_casse = copy.deepcopy(minimal)
        ref_casse["properties"]["ref"] = {"$ref": "#/$defs/inexistant"}
        type_inconnu = copy.deepcopy(minimal)
        type_inconnu["properties"]["x"] = {"type": "chaine"}
        version_fausse = copy.deepcopy(minimal)
        version_fausse["properties"]["version"]["const"] = 0
        cas = {
            "sans_schema": (sans_schema, "$schema"),
            "sans_title": (sans_titre, "title"),
            "required_hors_properties": (hors_props, "required"),
            "ref_casse": (ref_casse, "$ref"),
            "type_inconnu": (type_inconnu, "type"),
            "version_fausse": (version_fausse, "version"),
        }
        with tempfile.TemporaryDirectory() as dossier:
            base = pathlib.Path(dossier)
            for nom, (contenu, indice) in cas.items():
                with self.subTest(cas=nom):
                    chemin = base / f"{nom}.json"
                    chemin.write_text(
                        json.dumps(contenu, ensure_ascii=False),
                        encoding="utf-8",
                    )
                    erreurs = verifier_schema(chemin)
                    self.assertIsInstance(erreurs, list)
                    self.assertTrue(
                        erreurs, f"{nom}: écart non détecté"
                    )
                    self.assertTrue(
                        any(indice in e for e in erreurs),
                        f"{nom}: motif {indice!r} absent de {erreurs}",
                    )

    def test_controle_positif_schema_minimal_valide(self):
        minimal = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "title": "drave.test v1",
            "type": "object",
            "required": ["schema", "version"],
            "properties": {
                "schema": {"const": "drave.test"},
                "version": {"const": 1},
                "liste": {"type": "array", "items": {"type": "string"}},
                "reference": {"$ref": "#/properties/schema"},
            },
        }
        with tempfile.TemporaryDirectory() as dossier:
            chemin = pathlib.Path(dossier) / "drave-test-v1.json"
            chemin.write_text(
                json.dumps(minimal, ensure_ascii=False), encoding="utf-8"
            )
            self.assertEqual(verifier_schema(chemin), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
