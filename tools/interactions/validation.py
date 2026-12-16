#!/usr/bin/env python3
"""validation.py — A15 : mini-validateur JSON Schema (stdlib) des enveloppes du programme I.

Valide un sous-ensemble volontairement borné de JSON Schema 2020-12 : type, const, enum,
required, properties, additionalProperties, items, pattern, minimum, maximum, oneOf. Aucune
dépendance externe. Sert à vérifier que les enveloppes réelles respectent les schémas
`tools/schemas/drave-*-v1.json` et que les schémas sont bien formés.
"""
from __future__ import annotations

import json
import pathlib
import re
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
SCHEMAS_DIR = RACINE / "tools/schemas"
TYPES = {"object": dict, "array": list, "string": str, "boolean": bool,
         "integer": int, "number": (int, float), "null": type(None)}


def _court(valeur: Any, limite: int = 100) -> str:
    """Représentation bornée et sûre (un entier géant ne doit pas lever)."""
    try:
        texte = repr(valeur)
    except Exception:  # noqa: BLE001 — ex. entier >4300 chiffres
        return f"<{type(valeur).__name__}>"
    return texte if len(texte) <= limite else texte[:limite - 3] + "..."


def charger_schemas(dossier: pathlib.Path | str | None = None) -> dict[str, dict]:
    """Charge tous les `drave-*.json`.

    Clé principale = `properties.schema.const` (ou stem). En cas de versions multiples
    (ex. `drave.annotation` v1/v2), les deux sont conservées sous `nom@version` et la version
    la plus récente reste sous `nom` (A46).
    """
    base = pathlib.Path(dossier) if dossier else SCHEMAS_DIR
    out: dict[str, dict] = {}
    for p in sorted(base.glob("drave-*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        nom = str(d.get("properties", {}).get("schema", {}).get("const") or p.stem)
        version = d.get("properties", {}).get("version", {}).get("const")
        if version is not None:
            out[f"{nom}@{version}"] = d
        if nom in out:
            actuel = out[nom]
            va = actuel.get("properties", {}).get("version", {}).get("const")
            if isinstance(version, (int, float)) and isinstance(va, (int, float)) and version >= va:
                out[nom] = d
        else:
            out[nom] = d
    return out


def _type_ok(instance: Any, t: str) -> bool:
    if t == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if t == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    return isinstance(instance, TYPES.get(t, ()))


def _egal_json(a: Any, b: Any) -> bool:
    """Égalité JSON : `true`/`false` ne sont jamais égaux à `1`/`0`."""
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    return a == b


def valider(instance: Any, schema: dict, chemin: str = "$") -> list[str]:
    """Rend la liste des violations (vide si l'instance est valide)."""
    erreurs: list[str] = []
    if "type" in schema:
        autorises = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(_type_ok(instance, t) for t in autorises):
            return [f"{chemin}: type {autorises} attendu, reçu {type(instance).__name__}"]
    if "const" in schema and not _egal_json(instance, schema["const"]):
        erreurs.append(f"{chemin}: const {_court(schema['const'])} attendu, "
                       f"reçu {_court(instance)}")
    if "enum" in schema and not any(_egal_json(instance, e) for e in schema["enum"]):
        erreurs.append(f"{chemin}: {_court(instance)} hors enum")
    if isinstance(instance, str):
        if "pattern" in schema and not re.search(schema["pattern"], instance):
            erreurs.append(f"{chemin}: motif {_court(schema['pattern'])} non respecté")
        if "minLength" in schema and len(instance) < schema["minLength"]:
            erreurs.append(f"{chemin}: longueur < {schema['minLength']}")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            erreurs.append(f"{chemin}: longueur > {schema['maxLength']}")
    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            erreurs.append(f"{chemin}: < minimum {schema['minimum']}")
        if "maximum" in schema and instance > schema["maximum"]:
            erreurs.append(f"{chemin}: > maximum {schema['maximum']}")
    if isinstance(instance, dict):
        for req in schema.get("required", []):
            if req not in instance:
                erreurs.append(f"{chemin}: clé requise absente {_court(req)}")
        props = schema.get("properties", {})
        for k, v in instance.items():
            if k in props:
                erreurs += valider(v, props[k], f"{chemin}.{k}")
            elif schema.get("additionalProperties") is False:
                erreurs.append(f"{chemin}: clé supplémentaire interdite {_court(k)}")
    if isinstance(instance, list) and "items" in schema:
        for i, v in enumerate(instance):
            erreurs += valider(v, schema["items"], f"{chemin}[{i}]")
    if "oneOf" in schema:
        valides = sum(1 for s in schema["oneOf"] if not valider(instance, s, chemin))
        if valides != 1:
            erreurs.append(f"{chemin}: oneOf attend exactement 1 branche valide, reçu {valides}")
    return erreurs


def valider_enveloppe(instance: Any, schemas: dict[str, dict] | None = None) -> tuple[bool, list[str]]:
    """Valide une enveloppe d'après son champ `schema` (refus si schéma inconnu)."""
    schemas = schemas if schemas is not None else charger_schemas()
    if not isinstance(instance, dict):
        return False, ["enveloppe : objet JSON attendu"]
    nom = instance.get("schema")
    if not isinstance(nom, str) or nom not in schemas:
        return False, [f"schéma inconnu : {_court(nom)}"]
    version = instance.get("version")
    try:
        cle = f"{nom}@{version}" if f"{nom}@{version}" in schemas else nom
    except Exception:  # noqa: BLE001 — version non représentable (entier géant)
        cle = nom
    err = valider(instance, schemas[cle], nom)
    return not err, err


def main(argv: list[str] | None = None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--liste", action="store_true")
    ap.add_argument("--fichier", default=None, help="enveloppe JSON à valider")
    a = ap.parse_args(argv)
    schemas = charger_schemas()
    if a.fichier:
        inst = json.loads(pathlib.Path(a.fichier).read_text(encoding="utf-8"))
        ok, err = valider_enveloppe(inst, schemas)
        print("✅ valide" if ok else "❌ " + " ; ".join(err))
        return 0 if ok else 1
    print(f"  {len(schemas)} schéma(s) : " + ", ".join(sorted(schemas)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
