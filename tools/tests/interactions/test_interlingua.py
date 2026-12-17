"""Tests C1b — modèle interlingua neutre typé."""
from __future__ import annotations

import copy
import json
import math
import unittest

from tools.interactions import interlingua as ig
from tools.interactions.commun import Refus, empreinte, valide_corps
from tools.interactions.socle import Socle


def _ann(role="titre", valeur="Bonjour", source="auteur", confiance=0.9):
    return {"role": role, "valeur": valeur, "source": source, "confiance": confiance}


class TestInterlingua(unittest.TestCase):
    def test_dictionnaire(self):
        d = ig.dictionnaire_interlingua()
        self.assertEqual(d["schema"], "drave.dictionnaire_ig")
        self.assertEqual(d["version"], 1)
        self.assertEqual(d["types"], list(ig.TYPES_SEMANTIQUES))
        self.assertEqual(d["roles"], list(ig.ROLES_ANNOTATION))
        self.assertEqual(len(d["types"]), 6)
        self.assertEqual(len(d["roles"]), 9)

    def test_creation_et_validation(self):
        obj = ig.creer_objet("document", {"texte": "x", "n": 1.5, "ok": True},
                             [_ann()], {"source": "test", "date": "2026-01-01"})
        self.assertEqual(ig.valider_objet(obj), obj)
        self.assertEqual(ig.canoniser(obj), obj)
        self.assertEqual(set(obj), set(ig.CLES_OBJET))
        self.assertEqual(obj["schema"], "drave.interlingua.objet")
        self.assertEqual(obj["id"], "sha256:" + obj["sha256"])
        self.assertEqual(len(obj["sha256"]), 64)
        self.assertTrue(ig.equivalents(obj, copy.deepcopy(obj)))
        self.assertEqual(ig.empreinte_semantique(obj), obj["sha256"])

    def test_refus_nommes(self):
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("inconnu", {})
        self.assertEqual(cm.exception.code, "TYPE_INCONNU")
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {}, [_ann(role="inconnu")])
        self.assertEqual(cm.exception.code, "ROLE_INCONNU")
        for mauvaise in (
            {"role": "titre", "valeur": "x", "source": "", "confiance": 0.5},
            {"role": "titre", "valeur": "x", "source": "s", "confiance": 1.5},
            {"role": "titre", "valeur": "x", "source": "s", "confiance": True},
            {"role": "titre", "valeur": "x", "source": "s"},
            {"role": "titre", "valeur": "x", "source": "s", "confiance": 0.5, "extra": 1},
        ):
            with self.assertRaises(Refus) as cm:
                ig.creer_objet("document", {}, [mauvaise])
            self.assertEqual(cm.exception.code, "ANNOTATION_INVALIDE")
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {"x": math.nan})
        self.assertEqual(cm.exception.code, "CORPS_INVALIDE")
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {}, version=0)
        self.assertEqual(cm.exception.code, "VERSION_INVALIDE")
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {}, provenance={"source": ""})
        self.assertEqual(cm.exception.code, "PROVENANCE_INVALIDE")
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {}, dictionnaire={"schema": "x"})
        self.assertEqual(cm.exception.code, "DICTIONNAIRE_INTERLINGUA_INVALIDE")
        obj = ig.creer_objet("document", {})
        extra = dict(obj)
        extra["extra"] = 1
        with self.assertRaises(Refus):
            ig.valider_objet(extra)
        with self.assertRaises(Refus):
            ig.valider_objet({k: v for k, v in obj.items() if k != "corps"})

    def test_dictionnaire_reference_ferme(self):
        d = ig.dictionnaire_interlingua()
        d["types"] = ["document"]
        obj = ig.creer_objet("document", {}, dictionnaire=d)
        self.assertEqual(obj["dictionnaire"]["types"], ["document"])
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("requete", {}, dictionnaire=d)
        self.assertEqual(cm.exception.code, "TYPE_INCONNU")
        d2 = ig.dictionnaire_interlingua()
        d2["roles"] = ["titre"]
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {}, [_ann(role="note")], dictionnaire=d2)
        self.assertEqual(cm.exception.code, "ROLE_INCONNU")
        for dico in (
            {**ig.dictionnaire_interlingua(), "types": ["inconnu"]},
            {**ig.dictionnaire_interlingua(), "roles": ["titre", "titre"]},
            {**ig.dictionnaire_interlingua(), "version": 2},
        ):
            with self.assertRaises(Refus) as cm:
                ig.creer_objet("document", {}, dictionnaire=dico)
            self.assertEqual(cm.exception.code, "DICTIONNAIRE_INTERLINGUA_INVALIDE")

    def test_canonicalisation_determinisme(self):
        a = ig.creer_objet("action", {"z": 1, "a": [3, 2, 1]},
                           [_ann(role="note", source="s2"), _ann(role="titre", source="s1")])
        b = ig.creer_objet("action", {"a": [3, 2, 1], "z": 1},
                           [_ann(role="titre", source="s1"), _ann(role="note", source="s2")])
        self.assertEqual(a["id"], b["id"])
        self.assertEqual(a["sha256"], b["sha256"])
        self.assertEqual(ig.canoniser(a), ig.canoniser(b))
        self.assertEqual(ig.canoniser(a), a)
        self.assertEqual(json.dumps(ig.canoniser(a), sort_keys=True),
                         json.dumps(ig.canoniser(b), sort_keys=True))
        self.assertTrue(ig.equivalents(a, b))

    def test_equivalents_positifs_negatifs(self):
        base = ig.creer_objet("requete", {"q": ["a", "b"]},
                              [_ann(role="intention", source="alice", confiance=1)],
                              {"source": "api"}, version=2)
        reordre = copy.deepcopy(base)
        reordre["corps"] = {"q": ["a", "b"]}
        reordre["annotations"] = list(reversed(reordre["annotations"]))
        self.assertTrue(ig.equivalents(base, reordre))
        # même sens mais confiance relue 1.0 vs 1
        reordre["annotations"][0]["confiance"] = 1.0
        self.assertTrue(ig.equivalents(base, reordre))
        variantes = []
        variantes.append(ig.creer_objet("document", {"q": ["a", "b"]},
                                        [_ann(role="intention", source="alice", confiance=1)], {"source": "api"}, version=2))  # type différent
        variantes.append(ig.creer_objet("requete", {"q": ["a", "c"]},
                                        [_ann(role="intention", source="alice", confiance=1)], {"source": "api"}, version=2))
        variantes.append(ig.creer_objet("requete", {"q": ["a", "b"]},
                                        [_ann(role="intention", source="alice", confiance=0.5)], {"source": "api"}, version=2))
        variantes.append(ig.creer_objet("requete", {"q": ["a", "b"]},
                                        [_ann(role="intention", source="alice", confiance=1)], {"source": "autre"}, version=2))
        variantes.append(ig.creer_objet("requete", {"q": ["a", "b"]},
                                        [_ann(role="intention", source="alice", confiance=1)], {"source": "api"}, version=3))
        variantes.append(ig.creer_objet("requete", {"q": ["a", "b"]}, [],
                                        {"source": "api"}, version=2))
        for autre in variantes:
            self.assertFalse(ig.equivalents(base, autre))
        with self.assertRaises(Refus):
            ig.equivalents(base, {"schema": "drave.interlingua.objet"})

    def test_annotations_multiples(self):
        a1 = _ann(role="titre", valeur="T", source="v1")
        a2 = _ann(role="titre", valeur="T2", source="v2")
        obj = ig.creer_objet("document", {"x": 1}, [a1, a2])
        self.assertEqual(len(obj["annotations"]), 2)
        self.assertEqual({x["source"] for x in obj["annotations"]}, {"v1", "v2"})
        with self.assertRaises(Refus) as cm:
            ig.ajouter_annotation(obj, dict(a1))
        self.assertEqual(cm.exception.code, "ANNOTATION_DUPLIQUEE")
        with self.assertRaises(Refus) as cm:
            ig.ajouter_annotation(obj, _ann(role="titre", valeur="autre", source="v1"))
        self.assertEqual(cm.exception.code, "ANNOTATION_CONFLIT")
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {}, [a1, dict(a1)])
        self.assertEqual(cm.exception.code, "ANNOTATION_DUPLIQUEE")
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {}, [a1, _ann(role="titre", valeur="X", source="v1")])
        self.assertEqual(cm.exception.code, "ANNOTATION_CONFLIT")
        avant = copy.deepcopy(obj)
        enrichi = ig.ajouter_annotation(obj, _ann(role="note", valeur={"k": [1, 2]}, source="revue", confiance=0.25))
        self.assertEqual(obj, avant)  # pas de mutation
        self.assertEqual(len(enrichi["annotations"]), 3)
        self.assertTrue(all(x in enrichi["annotations"] for x in obj["annotations"]))
        self.assertNotEqual(enrichi["id"], obj["id"])
        self.assertEqual(ig.valider_objet(enrichi), enrichi)

    def test_projection_rsn_fidele(self):
        obj = ig.creer_objet("etape_interaction", {"etape": 2, "nom": "livrer"},
                             [_ann(role="etat", valeur={"ok": True}, source="s1"),
                              _ann(role="classe", valeur="C1b", source="s2")],
                             {"source": "tests", "date": "2026-02-02"}, version=4)
        corps = ig.projeter_rsn(obj)
        valide_corps(corps)  # corps RSN neutre valide
        self.assertEqual(set(corps), {"type", "codec", "unites", "patchs"})
        self.assertEqual(corps["codec"], "dictionnaire-v1")
        ecart = corps["patchs"][0]["ecart"]
        for attendu in ("type_semantique", "annotations", "provenance", "version"):
            self.assertIn(attendu, ecart)
        reconstruit = ig.deprojet_rsn(corps)
        self.assertEqual(reconstruit, obj)
        self.assertTrue(ig.equivalents(obj, reconstruit))
        self.assertEqual(reconstruit["id"], obj["id"])

    def test_aller_retour_socle(self):
        obj = ig.creer_objet("action", {"verbe": "ecrire", "cible": {"nom": "rapport"}},
                             [_ann(role="action", valeur="ecrire", source="src1", confiance=0.7),
                              _ann(role="action", valeur="écrire", source="src2", confiance=0.3),
                              _ann(role="parametre", valeur={"fichier": "x.md"}, source="src1", confiance=1)],
                             {"source": "socle-test", "date": "2026-02-02"}, version=3)
        socle_obj = ig.vers_socle(obj)
        self.assertEqual(set(socle_obj), {"schema", "version", "id", "sha256", "corps",
                                          "annotation", "provenance", "dictionnaire"})
        self.assertEqual(socle_obj["schema"], "drave.objet")
        self.assertEqual(socle_obj["version"], 1)
        self.assertEqual(socle_obj["sha256"], empreinte(socle_obj["corps"]))
        self.assertEqual(socle_obj["id"], "sha256:" + socle_obj["sha256"])
        # compatible avec la validation d'objet du socle
        Socle()._valide_objet(socle_obj)
        self.assertEqual(len(socle_obj["annotation"]["interlingua"]["annotations"]), 3)
        retour = ig.depuis_socle(socle_obj)
        self.assertEqual(retour, obj)
        self.assertTrue(ig.equivalents(retour, obj))
        self.assertEqual(ig.empreinte_semantique(retour), obj["sha256"])
        # altération du corps socle -> refus de hash
        modifie = copy.deepcopy(socle_obj)
        modifie["corps"]["patchs"][0]["ecart"] = modifie["corps"]["patchs"][0]["ecart"].replace("ecrire", "lire")
        with self.assertRaises(Refus) as cm:
            ig.depuis_socle(modifie)
        self.assertEqual(cm.exception.code, "HASH_INCOHERENT")

    def test_depuis_socle_generique(self):
        socle = Socle()
        res = socle.enregistrer("Le chat dort")
        self.assertTrue(res["ok"])
        obj_socle = res["objet"]
        adapte = ig.depuis_socle(obj_socle)
        self.assertEqual(ig.valider_objet(adapte), adapte)
        self.assertEqual(adapte["type_semantique"], "document")
        self.assertEqual(adapte["corps"], obj_socle["corps"])
        self.assertEqual(adapte["annotations"][0]["role"], "note")
        self.assertEqual(adapte["annotations"][0]["valeur"], obj_socle["annotation"])
        self.assertEqual(adapte["provenance"]["source"], "socle.encoder")

    def test_hash_altere_refuse(self):
        obj = ig.creer_objet("document", {"texte": "bonjour"}, [_ann()],
                             {"source": "test"})
        alt = copy.deepcopy(obj)
        alt["corps"]["texte"] = "bonsoir"
        with self.assertRaises(Refus) as cm:
            ig.valider_objet(alt)
        self.assertEqual(cm.exception.code, "HASH_INCOHERENT")
        for champ in ("sha256", "id"):
            alt = copy.deepcopy(obj)
            alt[champ] = "0" * 64 if champ == "sha256" else "sha256:" + "0" * 64
            with self.assertRaises(Refus) as cm:
                ig.valider_objet(alt)
            self.assertEqual(cm.exception.code, "HASH_INCOHERENT")
            with self.assertRaises(Refus):
                ig.canoniser(alt)
            with self.assertRaises(Refus):
                ig.equivalents(obj, alt)
            with self.assertRaises(Refus):
                ig.empreinte_semantique(alt)
        alt = copy.deepcopy(obj)
        alt["version"] = 2
        with self.assertRaises(Refus) as cm:
            ig.valider_objet(alt)
        self.assertEqual(cm.exception.code, "HASH_INCOHERENT")
        alt = copy.deepcopy(obj)
        alt["annotations"][0]["confiance"] = 0.1
        with self.assertRaises(Refus) as cm:
            ig.valider_objet(alt)
        self.assertEqual(cm.exception.code, "HASH_INCOHERENT")
        alt = copy.deepcopy(obj)
        alt["provenance"]["source"] = "autre"
        with self.assertRaises(Refus):
            ig.valider_objet(alt)
        alt = copy.deepcopy(obj)
        alt["dictionnaire"]["types"] = ["document"]
        # le dictionnaire est validé mais exclu de l'empreinte sémantique documentée
        self.assertEqual(ig.valider_objet(alt)["dictionnaire"]["types"], ["document"])

    def test_json_strict_sans_nan(self):
        obj = ig.creer_objet("document", {"f": 1.25, "i": 3, "b": False, "s": "ok"},
                             [_ann(confiance=0.5)])
        texte = json.dumps(obj, allow_nan=False, ensure_ascii=False, sort_keys=True)
        self.assertNotIn("NaN", texte)
        relu = json.loads(texte)
        self.assertEqual(ig.valider_objet(relu), obj)
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", {"f": float("inf")})
        self.assertEqual(cm.exception.code, "CORPS_INVALIDE")
        with self.assertRaises(Refus) as cm:
            ig.creer_objet("document", float("nan"))
        self.assertEqual(cm.exception.code, "CORPS_INVALIDE")


if __name__ == "__main__":
    unittest.main()
