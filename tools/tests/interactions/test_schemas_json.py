#!/usr/bin/env python3
"""test_schemas_json.py — A7 : tous les schémas JSON se lisent, et les enveloppes réelles valident."""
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
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import promotion as P  # noqa: E402
from tools.interactions import sessions as SES  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402

SCHEMAS = sorted(pathlib.Path(RACINE / "tools/schemas").glob("drave-*-v1.json"))
TYPES = {"object": dict, "array": list, "string": str, "boolean": bool,
         "integer": int, "number": (int, float), "null": type(None)}


def valider(instance, schema, chemin="$"):
    erreurs = []
    if "type" in schema:
        autorises = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        ok = False
        for t in autorises:
            if t == "integer" and isinstance(instance, int) and not isinstance(instance, bool):
                ok = True
            elif t == "number" and isinstance(instance, (int, float)) and not isinstance(instance, bool):
                ok = True
            elif t != "integer" and isinstance(instance, TYPES.get(t, ())):
                ok = True
        if not ok:
            erreurs.append(f"{chemin}: type {autorises} attendu, reçu {type(instance).__name__}")
            return erreurs
    if "const" in schema and instance != schema["const"]:
        erreurs.append(f"{chemin}: const {schema['const']!r} attendu, reçu {instance!r}")
    if "enum" in schema and instance not in schema["enum"]:
        erreurs.append(f"{chemin}: {instance!r} hors enum")
    if isinstance(instance, dict):
        for req in schema.get("required", []):
            if req not in instance:
                erreurs.append(f"{chemin}: clé requise absente {req!r}")
        props = schema.get("properties", {})
        for k, v in instance.items():
            if k in props:
                erreurs += valider(v, props[k], f"{chemin}.{k}")
            elif schema.get("additionalProperties") is False:
                erreurs.append(f"{chemin}: clé supplémentaire interdite {k!r}")
    if isinstance(instance, list) and "items" in schema:
        for i, v in enumerate(instance):
            erreurs += valider(v, schema["items"], f"{chemin}[{i}]")
    return erreurs


class TestSchemasJson(unittest.TestCase):
    def test_tous_les_schemas(self):
        self.assertGreaterEqual(len(SCHEMAS), 15)
        for p in SCHEMAS:
            d = json.loads(p.read_text(encoding="utf-8"))
            self.assertIsInstance(d, dict, p)
            self.assertTrue(str(d.get("$schema", "")).startswith("http"), p)
            self.assertTrue(str(d.get("title", "")), p)
            self.assertEqual(d.get("type"), "object", p)
            self.assertIn("required", d, p)
            self.assertIn("properties", d, p)
            self.assertIsInstance(valider({}, d, p.name), list)

    def test_enveloppes_reelles_valides(self):
        par_titre = {}
        for p in SCHEMAS:
            d = json.loads(p.read_text(encoding="utf-8"))
            nom = d.get("properties", {}).get("schema", {}).get("const")
            if isinstance(nom, str):
                par_titre[nom] = d
        act = A.interpreter("jouer case:4", "commande-console")
        soc = SOC.Socle()
        r_soc = soc.enregistrer("Le chat dort.", langue="fr")
        obj = r_soc["objet"]
        etat = {"jeu": "morpion", "nature": "etat", "corps": {"cases": [None] * 9,
                "taille": 3, "trait": "X"}, "annotation": {"langue": "notation",
                "format": "canonique", "confiance": 1.0, "ambiguites": [], "surface": ""}}
        exe = E.Executeur()
        r_exe = exe.executer(act, etat, {"permissions": ["partie.jouer"]})
        r_sess = SES.SessionStore().creer("interaction")
        r_int = I.Session().evenement({"type": "demande", "surface": "jouer case:4",
                                       "format": "commande-console"})
        instances = {
            "drave.reponse": C.executer({"schema": "drave.commande", "version": 1,
                                          "commande": "sante", "params": {}}),
            "drave.format": F.lire("<html><body><h1>T</h1><p>x</p></body></html>", "html"),
            "drave.formats": F.charger_registre(),
            "drave.action": act,
            "drave.interaction": r_int,
            "drave.module": M.route({"format": "html"}),
            "drave.objet": obj,
            "drave.socle": r_soc,
            "drave.promotion": P.detecter_candidats(soc),
            "drave.session": r_sess,
            "drave.execution": r_exe,
        }
        vus = 0
        for titre, inst in instances.items():
            self.assertIn(titre, par_titre, titre)
            err = valider(inst, par_titre[titre], titre)
            self.assertEqual(err, [], titre)
            vus += 1
        self.assertGreaterEqual(vus, 10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
