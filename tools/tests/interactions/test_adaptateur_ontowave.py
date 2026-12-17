"""Tests I12 — vue OntoWave neutre (documentaire : cible OntoWave absente)."""
from __future__ import annotations

import copy
import json
import unittest

from tools.interactions.adaptateur_ontowave import (
    SCHEMA, TYPES_ARETE, TYPES_NOEUD, verifier_vue, vue_ontowave,
)
from tools.interactions.commun import Refus, empreinte
from tools.interactions.socle import Socle

TEXTES = [
    "Le chat dort.",
    "Le chien mange la souris.",
    "Le dragon dort.",
    "Le chat dort à Paris.",
]


def _socle(textes=TEXTES) -> Socle:
    s = Socle()
    for t in textes:
        r = s.enregistrer(t, langue="fr")
        assert r["ok"], r
    return s


class TestAdaptateurOntoWave(unittest.TestCase):
    def _attendre_code(self, code: str, fn, *args):
        with self.assertRaises(Refus) as ctx:
            fn(*args)
        self.assertEqual(ctx.exception.code, code, str(ctx.exception))
        return ctx.exception

    def test_vue_stable_et_deterministe(self):
        s = _socle()
        v1 = vue_ontowave(s)
        v2 = vue_ontowave(s)
        self.assertEqual(v1, v2)
        self.assertEqual(json.dumps(v1, ensure_ascii=False, sort_keys=True),
                         json.dumps(v2, ensure_ascii=False, sort_keys=True))
        self.assertEqual(v1["schema"], SCHEMA)
        self.assertEqual(v1["schema"], "drave.vue_ontowave")
        self.assertEqual(v1["version"], 1)
        self.assertEqual(set(v1), {"schema", "version", "noeuds", "aretes", "meta"})
        self.assertTrue(verifier_vue(v1))
        # insertion dans un autre ordre → même vue (ordres triés)
        s2 = _socle(list(reversed(TEXTES)))
        self.assertEqual(vue_ontowave(s2), v1)
        # second appel après re-vue, empreinte identique
        self.assertEqual(vue_ontowave(s)["meta"]["empreinte"],
                         v1["meta"]["empreinte"])

    def test_structure_noeuds_aretes_types(self):
        s = _socle()
        v = vue_ontowave(s)
        noeuds = v["noeuds"]
        ids = [n["id"] for n in noeuds]
        self.assertEqual(ids, sorted(ids))
        self.assertEqual(len(ids), len(set(ids)))
        for n in noeuds:
            self.assertEqual(set(n), {"id", "type", "attributs"})
            self.assertIn(n["type"], TYPES_NOEUD)
        types = {n["type"] for n in noeuds}
        self.assertEqual(types, {"objet", "dictionnaire", "annotation", "token"})
        # un nœud objet + annotation par objet, tokens du dictionnaire présents
        obj_ids = {o["id"] for o in s.objets()}
        self.assertEqual({n["id"] for n in noeuds if n["type"] == "objet"}, obj_ids)
        self.assertEqual({n["id"] for n in noeuds if n["type"] == "annotation"},
                         {"annotation:" + i for i in obj_ids})
        self.assertIn("dictionnaire", ids)
        self.assertIn("token:noyau:0", ids)
        self.assertTrue(any(n["id"].startswith("token:patch:") for n in noeuds))
        # arêtes typées, triées, vers nœuds connus
        aretes = v["aretes"]
        cles = [(a["type"], a["de"], a["vers"],
                 -1 if "position" not in a else a["position"]) for a in aretes]
        self.assertEqual(cles, sorted(cles))
        for a in aretes:
            self.assertIn(a["type"], TYPES_ARETE)
            self.assertIn(a["de"], ids)
            self.assertIn(a["vers"], ids)
        types_aretes = {a["type"] for a in aretes}
        self.assertTrue({"reference", "annote", "definit", "utilise", "ecart"}
                        .issubset(types_aretes))
        self.assertEqual(v["meta"]["source"], "socle")
        self.assertEqual(v["meta"]["cible_ontowave"], "absente")
        self.assertEqual(v["meta"]["nb_noeuds"], len(noeuds))
        self.assertEqual(v["meta"]["nb_aretes"], len(aretes))
        self.assertEqual(v["meta"]["nb_objets"], len(obj_ids))
        self.assertEqual(len(v["meta"]["empreinte"]), 64)

    def test_vue_sans_logique_dans_le_corps(self):
        s = _socle()
        v = vue_ontowave(s)
        texte = json.dumps(v, ensure_ascii=False, sort_keys=True)
        for interdit in ('"codec"', '"corps"', '"execution"', '"script"',
                         '"commande"', '"eval"', '"import"'):
            self.assertNotIn(interdit, texte)
        for n in v["noeuds"]:
            if n["type"] == "objet":
                self.assertEqual(set(n["attributs"]),
                                 {"sha256", "nb_unites", "nb_patchs"})
            if n["type"] == "annotation":
                self.assertEqual(set(n["attributs"]), {"objet", "champs"})
                self.assertEqual(n["attributs"]["objet"],
                                 n["id"].split("annotation:", 1)[1])

    def test_vue_socle_vide(self):
        s = Socle()
        v = vue_ontowave(s)
        self.assertTrue(verifier_vue(v))
        self.assertEqual(v["meta"]["nb_objets"], 0)
        self.assertEqual({n["type"] for n in v["noeuds"]},
                         {"dictionnaire", "token"})
        self.assertEqual({a["type"] for a in v["aretes"]}, {"definit"})

    def test_refus_empreinte_et_structure_vue(self):
        v = vue_ontowave(_socle())
        v2 = copy.deepcopy(v)
        v2["noeuds"][0]["attributs"]["x"] = 1
        self._attendre_code("VUE_INVALIDE", verifier_vue, v2)
        v3 = copy.deepcopy(v)
        v3["meta"]["empreinte"] = "0" * 64
        self._attendre_code("VUE_INVALIDE", verifier_vue, v3)
        v4 = copy.deepcopy(v)
        v4["schema"] = "autre"
        self._attendre_code("VUE_INVALIDE", verifier_vue, v4)
        v5 = copy.deepcopy(v)
        del v5["meta"]["empreinte"]
        self._attendre_code("VUE_INVALIDE", verifier_vue, v5)
        v6 = copy.deepcopy(v)
        v6["noeuds"] = list(reversed(v6["noeuds"]))
        self._attendre_code("VUE_INVALIDE", verifier_vue, v6)
        v7 = copy.deepcopy(v)
        v7["aretes"][0]["vers"] = "inconnu"
        # recalculer l'empreinte ne sauve pas une arête orpheline
        from tools.interactions.adaptateur_ontowave import _empreinte_vue
        v7["meta"]["empreinte"] = _empreinte_vue(
            v7["schema"], v7["version"], v7["noeuds"], v7["aretes"], v7["meta"])
        self._attendre_code("VUE_INVALIDE", verifier_vue, v7)
        self._attendre_code("VUE_INVALIDE", verifier_vue, {"schema": "x"})
        self._attendre_code("VUE_INVALIDE", verifier_vue, [])

    def test_refus_entrees_invalides(self):
        self._attendre_code("VUE_INVALIDE", vue_ontowave, None)
        self._attendre_code("VUE_INVALIDE", vue_ontowave, object())
        # dictionnaire invalide
        s = _socle()
        s.dictionnaire = {"schema": "drave.dictionnaire"}
        self._attendre_code("DICTIONNAIRE_INVALIDE", vue_ontowave, s)
        # objet invalide (hash incohérent)
        s2 = _socle()
        oid = s2.objets()[0]["id"]
        bon = copy.deepcopy(s2._objets[oid])
        corrompu = copy.deepcopy(bon)
        corrompu["corps"]["unites"] = []
        s2._objets[oid] = corrompu
        self._attendre_code("HASH_INVALIDE", vue_ontowave, s2)
        # objet sans clé requise
        s3 = _socle()
        oid3 = s3.objets()[0]["id"]
        sans = copy.deepcopy(s3._objets[oid3])
        sans.pop("annotation")
        s3._objets[oid3] = sans
        self._attendre_code("OBJET_INVALIDE", vue_ontowave, s3)
        # annotation invalide
        s4 = _socle()
        oid4 = s4.objets()[0]["id"]
        bad_ann = copy.deepcopy(s4._objets[oid4])
        bad_ann["annotation"] = ["x"]
        s4._objets[oid4] = bad_ann
        self._attendre_code("ANNOTATION_INVALIDE", vue_ontowave, s4)
        # patch supprimé mais hash recalculé → refus du socle propagé
        s5 = _socle()
        obj_p = s5._objets[s5.objets()[0]["id"]]
        dragon = [o for o in s5.objets() if o["corps"]["patchs"]][0]
        corps2 = copy.deepcopy(dragon["corps"])
        corps2["patchs"] = []
        sha2 = empreinte(corps2)
        obj2 = copy.deepcopy(dragon)
        obj2["corps"] = corps2
        obj2["sha256"] = sha2
        obj2["id"] = "sha256:" + sha2
        s5._objets = {obj2["id"]: obj2}
        self._attendre_code("PATCH_INCONNU", vue_ontowave, s5)


if __name__ == "__main__":
    unittest.main()
