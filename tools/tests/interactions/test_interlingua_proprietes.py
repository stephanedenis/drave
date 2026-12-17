"""Tests de propriétés et fuzz déterministes — audit I-9 modules Interlingua.

Périmètre : interlingua, panini_hub, contrats_modules, boucle_verification,
modele_interlingua (et corpus_interlingua comme fournisseur de cas).
Aucun fichier existant n'est modifié ; les tests sont en lecture seule sauf
Socle/export en mémoire ou dossier temporaire.
"""
from __future__ import annotations

import copy
import json
import random
import tempfile
import unittest

from tools.interactions import actions as A
from tools.interactions import boucle_verification as B
from tools.interactions import contrats_modules as CM
from tools.interactions import corpus_interlingua as CI
from tools.interactions import interlingua as IL
from tools.interactions import modele_interlingua as M
from tools.interactions import panini_hub as PH
from tools.interactions.commun import Refus
from tools.interactions.socle import Socle

# Compteurs de mesure consommés par le rapport d'audit (I-9).
MESURES = {
    "cas": 0,
    "refus": 0,
    "anomalies": [
        "A1 corrigée : features_evenement et features_neutres filtrent récursivement "
        "les métadonnées label/classe/gold (et les types non neutres) sans aplatir "
        "le gold ; le type neutre document reste admis pour le corpus",
        "A2 corrigée : la qualification porte une empreinte scellée (confiance, "
        "capacite, permissions_fournies, seuil_confiance, domaine, etc.) ; toute "
        "modification après qualification est refusée QUALIFICATION_INVALIDE",
        "A3 corrigée : panini_hub._normalise_ajouts refuse un rôle/valeur blanc ou "
        "non UTF-8 par ANNOTATION_INVALIDE, sans mutation du socle",
    ],
}


def _cas(n: int = 1) -> None:
    MESURES["cas"] += n


def _refus() -> None:
    MESURES["refus"] += 1


class _Base(unittest.TestCase):
    def refus_nomme(self, fn, code=None):
        """Appelle fn et exige un Refus nommé (aucune autre exception)."""
        _cas()
        try:
            fn()
        except Refus as exc:
            _refus()
            self.assertIsInstance(exc.code, str)
            self.assertTrue(exc.code)
            if code is not None:
                codes = (code,) if isinstance(code, str) else tuple(code)
                self.assertIn(exc.code, codes)
            return exc.code
        except Exception as exc:  # noqa: BLE001
            self.fail(f"exception non nommée {type(exc).__name__}: {exc}")
        self.fail("un refus était attendu, aucun Refus levé")

    def refus_dict(self, fn, codes=None):
        _cas()
        try:
            r = fn()
        except Exception as exc:  # noqa: BLE001
            self.fail(f"exception non gérée {type(exc).__name__}: {exc}")
        self.assertIsInstance(r, dict)
        if r.get("ok") is False:
            self.assertTrue(r.get("refus") is not None or r.get("acceptee") is False
                            or r.get("refus") is None)
            self.assertIsInstance(r, dict)
            code = None
            if isinstance(r.get("refus"), dict):
                code = r["refus"].get("code")
            elif r.get("acceptee") is False:
                code = "NON_ACCEPTEE"
            if code and r.get("ok") is False:
                _refus()
            if codes is not None and code:
                self.assertIn(code, codes)
            return r
        return r


# --------------------------------------------------------------------------- Interlingua

class TestInterlinguaProprietes(_Base):
    def _objet(self, i=0, annotations=None):
        corps = {
            "titre": f"Document {i} — éàü",
            "paragraphes": [f"alpha {i}", {"z": 1, "a": [True, None, 2.5]}],
            "meta": {"b": "x", "a": i},
        }
        anns = annotations if annotations is not None else [
            {"role": "titre", "valeur": f"T{i}", "source": "src-a", "confiance": 0.9},
            {"role": "classe", "valeur": "classe-a", "source": "src-b", "confiance": 1},
            {"role": "note", "valeur": {"k": [1, 2]}, "source": "src-c", "confiance": 0.5},
        ]
        return IL.creer_objet("document", corps, anns,
                              {"source": "audit", "date": "2026-01-01"}, None, 1 + (i % 2))

    def test_canonicalisation_idempotente(self):
        for i in range(12):
            o = self._objet(i)
            c1 = IL.canoniser(o)
            c2 = IL.canoniser(c1)
            _cas()
            self.assertEqual(c1, c2)
            self.assertEqual(IL.empreinte_semantique(c1), IL.empreinte_semantique(o))
            self.assertEqual(c1["sha256"], c1["id"].split(":", 1)[1])
        # ordre des clés/annotations indifférent → même hash
        o = self._objet(3)
        corps_inv = {"meta": {"a": 3, "b": "x"},
                     "paragraphes": ["alpha 3", {"a": [True, None, 2.5], "z": 1}],
                     "titre": "Document 3 — éàü"}
        anns_inv = list(reversed(copy.deepcopy(o["annotations"])))
        o2 = IL.creer_objet(o["type_semantique"], corps_inv, anns_inv,
                            o["provenance"], o["dictionnaire"], o["version"])
        _cas()
        self.assertEqual(o["sha256"], o2["sha256"])
        self.assertTrue(IL.equivalents(o, o2))

    def test_equivalents_reflexif_symetrique_transitif(self):
        objs = [self._objet(i) for i in range(8)]
        for o in objs:
            _cas()
            self.assertTrue(IL.equivalents(o, copy.deepcopy(o)))
        for i in range(len(objs)):
            for j in range(len(objs)):
                _cas()
                self.assertEqual(IL.equivalents(objs[i], objs[j]),
                                 IL.equivalents(objs[j], objs[i]))
        # mêmes objets reconstruits avec clés/permissions permutées
        a = objs[0]
        b = IL.creer_objet(a["type_semantique"], copy.deepcopy(a["corps"]),
                           list(reversed(copy.deepcopy(a["annotations"]))),
                           copy.deepcopy(a["provenance"]),
                           copy.deepcopy(a["dictionnaire"]), a["version"])
        _cas()
        self.assertTrue(IL.equivalents(a, b) and IL.equivalents(b, a))
        self.assertTrue(IL.equivalents(a, objs[0]))
        # transitivité sur un triplet dérivé
        c = IL.canoniser(copy.deepcopy(a))
        _cas()
        self.assertTrue(IL.equivalents(a, b) and IL.equivalents(b, c)
                        and IL.equivalents(a, c))

    def test_alteations_refus_ou_non_equivalence(self):
        base = self._objet(2)  # version 1
        # altérations brutes non re-hachées → refus nommé
        muts = []
        m = copy.deepcopy(base); m["corps"]["titre"] = "modifié"; muts.append(m)
        m = copy.deepcopy(base); m["annotations"][0]["valeur"] = "autre"; muts.append(m)
        m = copy.deepcopy(base); m["type_semantique"] = "requete"; muts.append(m)
        m = copy.deepcopy(base); m["version"] = base["version"] + 1; muts.append(m)
        m = copy.deepcopy(base); m["sha256"] = "0" * 64; muts.append(m)
        m = copy.deepcopy(base); m["id"] = "sha256:" + "0" * 64; muts.append(m)
        for m in muts:
            self.refus_nomme(lambda m=m: IL.canoniser(m), "HASH_INCOHERENT")
        # altérations sémantiques valides → non-équivalence
        alt1 = IL.creer_objet("document", {"titre": "autre"}, base["annotations"],
                              base["provenance"], None, base["version"])
        alt2 = IL.creer_objet("requete", base["corps"], base["annotations"],
                              base["provenance"], None, base["version"])
        alt3 = IL.creer_objet("document", base["corps"], base["annotations"],
                              base["provenance"], None, 2)
        alt4 = IL.creer_objet("document", base["corps"], base["annotations"][:-1],
                              base["provenance"], None, base["version"])
        for alt in (alt1, alt2, alt3, alt4):
            _cas()
            self.assertFalse(IL.equivalents(base, alt))
            self.assertFalse(IL.equivalents(alt, base))
        # ajout d'annotation change le hash sans perdre les existantes
        nouvelle = {"role": "note", "valeur": "ajout", "source": "src-d", "confiance": 1.0}
        o2 = IL.ajouter_annotation(base, nouvelle)
        _cas()
        self.assertEqual(len(o2["annotations"]), len(base["annotations"]) + 1)
        self.assertNotEqual(o2["sha256"], base["sha256"])
        self.assertFalse(IL.equivalents(base, o2))

    def test_annotations_multiples_conservees(self):
        base = self._objet(2)
        anns = [
            {"role": "titre", "valeur": "T2", "source": "src-a", "confiance": 0.9},
            {"role": "titre", "valeur": "T2 bis", "source": "src-b", "confiance": 0.8},
            {"role": "classe", "valeur": "classe-b", "source": "src-a", "confiance": 1.0},
            {"role": "note", "valeur": {"n": 1}, "source": "src-c", "confiance": 0.5},
        ]
        o = IL.creer_objet("document", {"titre": "T2"}, anns, {"source": "audit"})
        c = IL.canoniser(o)
        _cas(3)
        self.assertEqual(len(c["annotations"]), 4)
        self.assertEqual(len({a["role"] for a in c["annotations"]}), 3)
        # projection RSN comme transport de l'annotation multiple
        d = IL.deprojet_rsn(IL.projeter_rsn(o))
        self.assertTrue(IL.equivalents(o, d))
        self.assertEqual(len(d["annotations"]), 4)
        # aller-retour socle conserve annotations multiples et provenance
        s = IL.depuis_socle(IL.vers_socle(o))
        self.assertTrue(IL.equivalents(o, s))
        self.assertEqual(s["annotations"], c["annotations"])
        self.assertEqual(s["provenance"], c["provenance"])
        # doublon exact et conflit refusés
        self.refus_nomme(lambda: IL.ajouter_annotation(o, anns[0]), "ANNOTATION_DUPLIQUEE")
        self.refus_nomme(lambda: IL.ajouter_annotation(
            o, {"role": "titre", "valeur": "autre", "source": "src-a", "confiance": 1.0}),
            "ANNOTATION_CONFLIT")

    def test_entrees_invalides_refusees_sans_crash(self):
        for bad in (None, [], "x", 42, True, 3.14):
            # un corps neutre peut être scalaire/liste : seuls les types non neutres refusent
            _cas()
            self.assertEqual(IL.creer_objet("document", bad)["corps"], bad)
            self.refus_nomme(lambda bad=bad: IL.valider_objet(bad), "INTERLINGUA_INVALIDE")
        for bad in (object(), {1: "clé non textuelle"}, {1, 2}, b"octets"):
            self.refus_nomme(lambda bad=bad: IL.creer_objet("document", bad), "CORPS_INVALIDE")
        for val in (float("nan"), float("inf"), float("-inf")):
            self.refus_nomme(lambda val=val: IL.creer_objet("document", {"x": val}),
                             "CORPS_INVALIDE")
            self.refus_nomme(lambda val=val: IL.creer_objet(
                "document", {}, [{"role": "note", "valeur": val,
                                  "source": "s", "confiance": 0.5}]), "ANNOTATION_INVALIDE")
        for texte in ("\ud800", "\udfff"):
            self.refus_nomme(lambda t=texte: IL.creer_objet("document", {"t": t}),
                             "CORPS_INVALIDE")
            self.refus_nomme(lambda t=texte: IL.creer_objet(
                "document", {}, [{"role": "note", "valeur": "x",
                                  "source": t, "confiance": 0.5}]), "ANNOTATION_INVALIDE")
            self.refus_nomme(lambda t=texte: IL.creer_objet("document", {}, [], {"source": t}),
                             "PROVENANCE_INVALIDE")
        self.refus_nomme(lambda: IL.creer_objet("type-inconnu", {}), "TYPE_INCONNU")
        self.refus_nomme(lambda: IL.creer_objet("document", {}, version=0), "VERSION_INVALIDE")
        self.refus_nomme(lambda: IL.creer_objet(
            "document", {}, [{"role": "role-inconnu", "valeur": 1,
                              "source": "s", "confiance": 0.5}]), "ROLE_INCONNU")
        self.refus_nomme(lambda: IL.creer_objet(
            "document", {}, [{"role": "note", "valeur": 1,
                              "source": "s", "confiance": float("nan")}]),
            "ANNOTATION_INVALIDE")
        self.refus_nomme(lambda: IL.creer_objet(
            "document", {}, [{"role": "note", "valeur": 1,
                              "source": "s", "confiance": 1.5}]),
            "ANNOTATION_INVALIDE")


# --------------------------------------------------------------------------- Panini hub

class TestPaniniHubProprietes(_Base):
    def _socle(self):
        s = Socle()
        for texte in ("un texte clair", "un autre texte", "troisième document",
                      "un texte clair"):
            s.enregistrer(texte)
        return s

    def test_index_reconstruit_et_requetes_stables(self):
        s = self._socle()
        idx0 = PH.construire_index(s)
        idx1 = PH.construire_index(s)
        _cas()
        self.assertEqual(json.dumps(idx0, sort_keys=True), json.dumps(idx1, sort_keys=True))
        v = PH.verifier_index(s, idx0)
        self.assertTrue(v["ok"])
        ids_valides = {o["id"] for o in s.objets()}
        self.assertEqual(set(idx0["objets"]), ids_valides)
        requetes = [
            {}, {"type": "representation"}, {"codec": "dictionnaire-v1"},
            {"texte": "TEXTE"}, {"texte": "absent-xyz"},
            {"sha256": next(iter(ids_valides))},
            {"id": next(iter(ids_valides))},
            {"dictionnaire": {"nom": "document"}},
        ]
        for req in requetes:
            r1 = PH.requeter(s, req)
            r2 = PH.requeter(s, req, index=idx0)
            _cas(3)
            self.assertTrue(r1["ok"])
            self.assertEqual(r1["ids"], r2["ids"])
            self.assertEqual(r1["resultats"], r2["resultats"])
            self.assertTrue(set(r1["ids"]) <= ids_valides)
            self.assertEqual(r1["ids"], sorted(r1["ids"]))
            self.assertEqual(r1["ids"], sorted(set(r1["ids"])))
            self.assertEqual(r1["n"], len(r1["ids"]))
            self.assertEqual(PH.compter(s, req, index=idx0), r1["n"])
        # cas de refus nommés de la requête
        for bad in (None, [], "texte", 12, {"inconnu": 1}, {"role": ""},
                    {"sha256": "pas-un-sha"}, {"type": 3}, {"annotation": "x"}):
            self.refus_nomme(lambda bad=bad: PH.requeter(s, bad), "REQUETE_INVALIDE")

    def test_export_import_fidele_annotations_provenance(self):
        s = self._socle()
        o0 = s.objets()[0]["id"]
        PH.annoter(s, o0, {"role": "note", "valeur": {"a": 1}, "source": "audit"})
        PH.annoter(s, o0, {"role": "classe", "valeur": "document", "source": "audit"})
        PH.patcher(s, o0, {"provenance": {"origine": "test-i9"}, "raison": "audit"})
        avant = {o["id"]: o for o in s.objets()}
        idx_avant = PH.construire_index(s)
        with tempfile.TemporaryDirectory() as td:
            r = PH.exporter_importer(s, td)
            _cas()
            self.assertTrue(r["ok"] and r["fidele"])
            self.assertEqual(r["nb_objets"], 3)
            self.assertEqual(set(x["id"] for x in r["objets"]), set(avant))
            for x in r["objets"]:
                o = avant[x["id"]]
                _cas()
                self.assertEqual(x["sha256"], o["sha256"])
                self.assertEqual(x["annotation"], o.get("annotation", {}))
                self.assertEqual(x["provenance"], o.get("provenance", {}))
                if x["id"] == o0:
                    self.assertEqual(len(x["annotation"].get("annotations", [])), 2)
                    self.assertEqual(x["provenance"].get("origine"), "test-i9")
        idx_apres = PH.construire_index(s)
        _cas()
        self.assertEqual(json.dumps(idx_avant, sort_keys=True),
                         json.dumps(idx_apres, sort_keys=True))

    def test_dedup_et_invalides_sans_mutation(self):
        s = self._socle()
        # dédup Socle : 4 textes dont un doublon → 3 objets
        _cas()
        self.assertEqual(len(s.objets()), 3)
        oid = s.objets()[0]["id"]
        ann = {"role": "note", "valeur": "v", "source": "audit"}
        r1 = PH.annoter(s, oid, ann)
        r2 = PH.annoter(s, oid, ann)
        _cas(2)
        self.assertTrue(r1["ok"] and r2["ok"])
        self.assertEqual(len(r1["objet"]["annotation"]["annotations"]), 1)
        self.assertEqual(len(r2["objet"]["annotation"]["annotations"]), 1)
        snapshot = json.dumps(s.objets(), sort_keys=True)
        idx_hash = json.dumps(PH.construire_index(s), sort_keys=True)
        # entrées invalides : refus nommé, socle et index inchangés
        self.refus_nomme(lambda: PH.annoter(s, "sha256:absent", ann), "OBJET_INCONNU")
        self.refus_nomme(lambda: PH.annoter(s, 123, ann), "OBJET_INCONNU")
        for bad in ("", {"role": ""}, {"role": "note", "valeur": float("nan")},
                    {"role": "note", "valeur": {1, 2}}, {"role": "note", "x": 1},
                    [], 42, True, {"role": "note", "valeur": {"a": float("inf")}}):
            self.refus_nomme(lambda bad=bad: PH.annoter(s, oid, bad),
                             ("ANNOTATION_INVALIDE",))
        for bad in (None, [], {"inconnu": 1}, {"raison": "sans-ajout"},
                    {"annotations": [{"role": "note", "valeur": float("nan")}]},
                    {"provenance": "pas-un-objet"},
                    {"provenance": {"journal": "pas-une-liste"}}):
            self.refus_nomme(lambda bad=bad: PH.patcher(s, oid, bad), "PATCH_INVALIDE")
        _cas(2)
        self.assertEqual(snapshot, json.dumps(s.objets(), sort_keys=True))
        self.assertEqual(idx_hash, json.dumps(PH.construire_index(s), sort_keys=True))
        # non-régression A3 : rôle/valeur blanc ou non UTF-8 refusé sans mutation
        for bad in ("   ", "\t\n", "\ud800"):
            self.refus_nomme(lambda bad=bad: PH.annoter(s, oid, bad),
                             "ANNOTATION_INVALIDE")
        for bad in ({"role": "   ", "valeur": "x"},
                    {"role": "note", "valeur": "   "},
                    {"role": "note", "valeur": "\ud800"},
                    {"role": "\ud800", "valeur": "x"},
                    {"role": "note", "valeur": {"k": "   "}}):
            self.refus_nomme(lambda bad=bad: PH.annoter(s, oid, bad),
                             "ANNOTATION_INVALIDE")
        _cas(2)
        self.assertEqual(snapshot, json.dumps(s.objets(), sort_keys=True))
        self.assertEqual(idx_hash, json.dumps(PH.construire_index(s), sort_keys=True))
        # patch valide : id/sha inchangés, journal tracé
        rp = PH.patcher(s, oid, {"provenance": {"origine": "x"}, "raison": "test"})
        _cas(2)
        self.assertTrue(rp["ok"])
        self.assertEqual(rp["objet"]["id"], oid)
        self.assertEqual(rp["journal"], 1)


# --------------------------------------------------------------------------- Contrats / boucle

class TestContratsBoucleProprietes(_Base):
    def _echantillon(self):
        actions = A._actions_mesure()
        ex = CI.corpus_actions()["exemples"]
        rng = random.Random(20260109)
        idx = sorted(rng.sample(range(len(ex)), 24))
        return [(ex[i], actions[ex[i]["index_action"]]) for i in idx]

    def test_boucle_qualification_obligatoire_et_cycle(self):
        echantillon = self._echantillon()
        b = B.BoucleVerification()
        for exempl, spec in echantillon:
            prop = b.proposer(exempl["surface"], exempl["format"])
            _cas(2)
            self.assertTrue(prop.get("ok"))
            self.assertEqual(prop.get("capacite"), exempl["capacite"])
            etat = B._etat_pour(spec)
            # sans qualification : jamais exécuté
            sans = b.executer(prop, etat=etat, contexte=B._contexte_pour(spec))
            self.assertFalse(sans.get("ok"))
            self.assertIn((sans.get("refus") or {}).get("code"),
                          ("NON_QUALIFIEE", "PROPOSITION_INVALIDE"))
            _refus()
            # qualification sans permission : refusée
            cap = next(c for c in A.charger_capacites() if c["id"] == prop["capacite"])
            perms = list(cap.get("permissions") or [])
            q_ref = b.qualifier(prop, permissions=[])
            self.assertFalse(q_ref.get("ok"))
            _refus()
            if perms:
                self.assertEqual((q_ref.get("refus") or {}).get("code"),
                                 "PERMISSION_REFUSEE")
            # proposition non qualifiée (verdict refusé) : jamais exécutée
            ex_ref = b.executer(q_ref, etat=etat, contexte=B._contexte_pour(spec))
            self.assertFalse(ex_ref.get("ok"))
            _refus()
            # qualification valide puis exécution
            q = b.qualifier(prop, permissions=perms)
            _cas()
            self.assertTrue(q.get("ok"), msg=str(q.get("refus")))
            self.assertIsInstance(q.get("jeton"), str)
            ex = b.executer(q, etat=etat, contexte=B._contexte_pour(spec, perms))
            _cas()
            self.assertIsInstance(ex, dict)
            self.assertTrue(ex.get("ok"), msg=str(ex.get("refus")))
            self.assertIsInstance(ex.get("execution_id"), str)
            # modification de la proposition après qualification → refus
            for champ, valeur in (("params", {"x": 1}), ("confiance", 0.1),
                                  ("capacite", "autre.capacite"), ("domaine", "maths")):
                q_mod = copy.deepcopy(q)
                q_mod["proposition"][champ] = valeur
                self.refus_dict(
                    lambda q_mod=q_mod, etat=etat, spec=spec, perms=perms:
                    b.executer(q_mod, etat=etat,
                               contexte=B._contexte_pour(spec, perms)),
                    ("PROPOSITION_MODIFIEE", "NON_QUALIFIEE"))
            # non-régression A2 : champs de qualification scellés
            for champ, valeur in (("confiance", 0.0), ("capacite", "autre.capacite"),
                                  ("permissions_fournies", ["faux"]),
                                  ("permissions_requises", []),
                                  ("seuil_confiance", 0.99), ("domaine", "maths")):
                q_mod = copy.deepcopy(q)
                q_mod[champ] = valeur
                self.refus_dict(
                    lambda q_mod=q_mod, etat=etat, spec=spec, perms=perms:
                    b.executer(q_mod, etat=etat,
                               contexte=B._contexte_pour(spec, perms)),
                    ("PROPOSITION_MODIFIEE", "QUALIFICATION_INVALIDE"))
            # modification de champs de la qualification
            q_ok_false = copy.deepcopy(q); q_ok_false["acceptee"] = False
            self.refus_dict(lambda q_ok_false=q_ok_false, etat=etat, spec=spec, perms=perms:
                            b.executer(q_ok_false, etat=etat,
                                       contexte=B._contexte_pour(spec, perms)),
                            ("NON_QUALIFIEE",))
            q_bad_jeton = copy.deepcopy(q); q_bad_jeton["jeton"] = "0" * 64
            self.refus_dict(lambda q_bad_jeton=q_bad_jeton, etat=etat, spec=spec, perms=perms:
                            b.executer(q_bad_jeton, etat=etat,
                                       contexte=B._contexte_pour(spec, perms)),
                            ("JETON_INVALIDE",))
            q_bad_emp = copy.deepcopy(q); q_bad_emp["proposition_empreinte"] = "0" * 64
            self.refus_dict(lambda q_bad_emp=q_bad_emp, etat=etat, spec=spec, perms=perms:
                            b.executer(q_bad_emp, etat=etat,
                                       contexte=B._contexte_pour(spec, perms)),
                            ("PROPOSITION_MODIFIEE",))

    def test_audit_rejeu_deterministes(self):
        b = B.BoucleVerification()
        actions = A._actions_mesure()
        ex = CI.corpus_actions()["exemples"]
        for i in range(3):
            exempl = ex[i]
            spec = actions[exempl["index_action"]]
            cap = next(c for c in A.charger_capacites()
                       if c["id"] == exempl["capacite"])
            prop = b.proposer(exempl["surface"], exempl["format"])
            q = b.qualifier(prop, permissions=list(cap["permissions"]))
            b.executer(q, etat=B._etat_pour(spec),
                       contexte=B._contexte_pour(spec, list(cap["permissions"])))
        a1, a2 = b.auditer(), b.auditer()
        _cas(2)
        self.assertEqual(a1, a2)
        self.assertGreater(a1["evenements"], 0)
        r1, r2 = b.rejouer(), b.rejouer()
        _cas(3)
        self.assertEqual(r1["empreinte"], r2["empreinte"])
        self.assertEqual(r1["empreinte_resultats"], r2["empreinte_resultats"])
        self.assertEqual(r1["journal"], r2["journal"])
        vr = b.verifier_rejeu()
        self.assertTrue(vr["ok"])
        self.assertTrue(vr["identique"])
        # déterminisme de audit() d'une boucle neuve rejouée
        _cas()
        self.assertEqual(a1["empreinte"], b.auditer()["empreinte"])

    def test_entrees_aleatoires_et_tronquees_refus_nommes(self):
        rng = random.Random(4242)
        b = B.BoucleVerification()
        surfs = [e["surface"] for e in CI.corpus_actions()["exemples"][:6]]
        formats = [None, "commande-console", "requete-http", "evenement-ui",
                   "inconnu", "", 3, True, [], "commande"]
        for i in range(36):
            if i % 4 == 0:
                s = "".join(rng.choice("{}[]:,\"'\\ abcXYZ0123é\x00") for _ in range(rng.randint(0, 40)))
            elif i % 4 == 1:
                base = rng.choice(surfs)
                s = base[:rng.randint(0, len(base))]
            elif i % 4 == 2:
                s = rng.choice([None, 3, True, [], {}, "\ud800", "", "   ", "{"])
            else:
                s = rng.choice(surfs)
            fid = rng.choice(formats)
            p = self.refus_dict(lambda s=s, fid=fid: b.proposer(s, fid))
            _cas()
            self.assertIsInstance(p, dict)
            self.assertIn("ok", p)
            if not p.get("ok"):
                self.assertIsInstance(p.get("refus"), dict)
                self.assertIsInstance((p.get("refus") or {}).get("code"), str)
        # qualifier / exécuter sur valeurs arbitraires : dict de refus, jamais d'exception
        for val in (None, 3, True, [], {}, "x", {"ok": True}, {"ok": True, "action": {}},
                    {"ok": True, "action": {"corps": {}}}, {"abstention": True}):
            r = b.qualifier(val, permissions=[])
            _cas()
            self.assertIsInstance(r, dict)
            self.assertFalse(r.get("ok"))
            self.assertIsNotNone(r.get("refus"))
            _refus()
            e = b.executer(val, etat={}, contexte={})
            _cas()
            self.assertIsInstance(e, dict)
            self.assertFalse(e.get("ok"))
            self.assertIsNotNone(e.get("refus"))
            _refus()

    def test_contrats_descripteurs_invalides(self):
        reg = CM.registre_modules()
        base_surface = reg["surfaces"][0]
        base_action = reg["actions"][0]
        base_inter = reg["interaction"]
        # échantillon de descripteurs valides
        for m in reg["surfaces"] + reg["actions"][:12] + [base_inter]:
            _cas()
            self.assertTrue(CM.valider_module(m)["ok"])
        self.refus_nomme(lambda: CM.valider_module(base_surface, "action"),
                         "MODULE_INVALIDE")
        for mut in (
            {}, {"genre": "surface", "id": "x"}, [], "x", None,
            {**base_surface.__dict__, "genre": "surface", "version": 2},
            {**base_surface.__dict__, "genre": "surface", "id": "  "},
            {**base_surface.__dict__, "genre": "surface", "decoder": "pas-appelable"},
            {**base_surface.__dict__, "genre": "surface", "refus": ()},
            {**base_surface.__dict__, "genre": "surface", "schema": {"type": "x", "cles": []}},
            {**base_surface.__dict__, "genre": "surface", "domaine": ""},
            {**base_surface.__dict__, "genre": "surface", "champ_en_trop": 1},
            {**base_action.__dict__, "genre": "action", "capacite": "inconnue"},
            {**base_action.__dict__, "genre": "action", "params": []},
            {**base_action.__dict__, "genre": "action", "permissions": ()},
            {**base_action.__dict__, "genre": "interaction"},
            {**base_inter.__dict__, "genre": "interaction", "actes": ("x",)},
            {**base_inter.__dict__, "genre": "interaction", "transitions": ()},
        ):
            self.refus_nomme(lambda mut=mut: CM.valider_module(mut),
                             ("MODULE_INVALIDE", "CONTRAT_INVALIDE", "VERSION_INVALIDE",
                              "DOMAINE_INVALIDE"))
        # surfaces tronquées / entrées non-dict dans le lien interlingua
        sm = reg["surfaces"][0]
        for corps in (None, [], {}, {"type": "x"}, {"patchs": []}, "x", 3):
            self.refus_nomme(lambda corps=corps: CM.depuis_objet_neutre(sm, corps),
                             "INTERLINGUA_INVALIDE")
        for bad in (None, "", "   ", "{}", "\ud800", [], 3):
            self.refus_nomme(lambda bad=bad: CM.vers_objet_neutre(sm, bad),
                             None)


# --------------------------------------------------------------------------- Modèle

class TestModeleInterlinguaProprietes(_Base):
    def _donnees(self):
        feats = [
            {"alpha": 1, "beta": 1}, {"alpha": 2}, {"beta": 2, "gamma": 1},
            {"gamma": 2}, {"delta": 1}, {"delta": 2, "alpha": 1},
            {"alpha": 1, "gamma": 1}, {"beta": 1, "delta": 1},
            {"alpha": 1}, {"beta": 1}, {"gamma": 1}, {"delta": 1},
        ]
        labels = ["classe-a", "classe-a", "classe-b", "classe-b",
                  "classe-c", "classe-c", "classe-a", "classe-b",
                  "classe-a", "classe-b", "classe-c", "classe-c"]
        return feats, labels

    def test_determinisme_deux_fits(self):
        feats, labels = self._donnees()
        m1 = M.ModeleLineaire(3, seed=7, epochs=40).fit(feats, labels)
        m2 = M.ModeleLineaire(3, seed=7, epochs=40).fit(feats, labels)
        _cas(3)
        self.assertEqual(m1.etat(), m2.etat())
        self.assertEqual(m1.proba(feats).tolist(), m2.proba(feats).tolist())
        self.assertEqual(m1.predict(feats), m2.predict(feats))
        e1 = M.EncodeurSemantique(seed=7, seuil_abstention=0.0).fit(feats, labels)
        e2 = M.EncodeurSemantique(seed=7, seuil_abstention=0.0).fit(feats, labels)
        for f in feats:
            r1, r2 = e1.predire_features(f), e2.predire_features(f)
            _cas()
            self.assertEqual(r1, r2)
        # seed différent n'est pas exigé différent, mais le fit reste stable
        m3 = M.ModeleLineaire(3, seed=8, epochs=40).fit(feats, labels)
        _cas()
        self.assertEqual(m3.proba(feats).shape, (len(feats), 3))

    def test_aucune_feature_ne_contient_le_label(self):
        corpus = CI.corpus_semantique(15, seed=0)
        for d in corpus["documents"]:
            f = M.features_neutres(d["corps"])
            _cas(2)
            self.assertNotIn("label", f)
            self.assertNotIn("classe", f)
            self.assertNotIn(d["classe"], f)
            self.assertNotIn(d["classe"], json.dumps(d["corps"], ensure_ascii=False))
        for fid in list(corpus["formats"])[:2]:
            d = corpus["documents"][0]
            f = M.features_surface(d["surfaces"][fid], fid)
            _cas()
            self.assertNotIn(d["classe"], f)
            self.assertNotIn("label", f)
        # événement avec surface/candidats : le label/type n'est pas lu
        ev = {"surface": "jouer case:0", "type": "refus", "label": "classe-a"}
        f = M.features_evenement(ev)
        _cas(2)
        self.assertNotIn("label", f)
        self.assertNotIn("refus", f)
        self.assertNotIn("classe-a", f)
        # non-régression A1 : repli et candidats ne produisent aucune clé de
        # métadonnée gold (label/classe/type/refus) et n'aplatissent pas le gold.
        fallback = M.features_evenement({"type": "refus", "label": "classe-a"})
        _cas(4)
        self.assertEqual(fallback, {})
        ev2 = {"candidats": [{"texte": "alpha", "label": "classe-a", "type": "refus"}],
               "label": "classe-a"}
        f2 = M.features_evenement(ev2)
        _cas(4)
        self.assertIn("alpha", f2)
        for interdit in ("label", "classe", "refus", "type"):
            self.assertNotIn(interdit, f2)
        fn = M.features_neutres({"label": "classe-a", "gold": {"classe": "classe-b"},
                                 "texte": "alpha"})
        _cas(4)
        self.assertIn("alpha", fn)
        for interdit in ("label", "classe", "gold"):
            self.assertNotIn(interdit, fn)

    def test_refus_non_entraine_hors_domaine_et_fit_invalide(self):
        # non entraîné : refus nommé pour les quatre têtes
        self.refus_nomme(lambda: M.ModeleLineaire(3, seed=0).proba([{"a": 1}]),
                         "PORT_NON_ENTRAINE")
        self.refus_nomme(lambda: M.ModeleLineaire(3, seed=0).predict([{"a": 1}]),
                         "PORT_NON_ENTRAINE")
        self.refus_nomme(lambda: M.ModeleLineaire(3, seed=0).etat(),
                         "PORT_NON_ENTRAINE")
        self.refus_nomme(lambda: M.EncodeurSemantique().encode("x", "commande-console"),
                         "PORT_NON_ENTRAINE")
        self.refus_nomme(lambda: M.InterpreteurAction().interpreter("jouer case:0"),
                         "PORT_NON_ENTRAINE")
        self.refus_nomme(lambda: M.PolitiqueInteraction().predire_acte({"surface": "x"}),
                         "PORT_NON_ENTRAINE")
        # fit : refus sur entrées invalides
        mod = M.ModeleLineaire(3, seed=0)
        self.refus_nomme(lambda: mod.fit([], []), "ENTRAINEMENT_INVALIDE")
        self.refus_nomme(lambda: mod.fit([{"a": 1}], []), "ENTRAINEMENT_INVALIDE")
        self.refus_nomme(lambda: mod.fit([], ["classe-a"]), "ENTRAINEMENT_INVALIDE")
        # hors domaine : couverture nulle et confiance sous seuil
        feats, labels = self._donnees()
        enc = M.EncodeurSemantique(seed=0).fit(feats, labels)
        self.refus_nomme(lambda: enc.predire_features({}), "HORS_DOMAINE")
        self.refus_nomme(lambda: enc.predire_features({"inconnu": 3}), "HORS_DOMAINE")
        self.refus_nomme(lambda: enc.encode("surface-illisible", "format-inconnu"),
                         "HORS_DOMAINE")
        itp = M.InterpreteurAction(seed=0).fit(feats, labels)
        self.refus_nomme(lambda: itp.interpreter(""), "HORS_DOMAINE")
        pol = M.PolitiqueInteraction(seed=0).fit(feats, labels)
        self.refus_nomme(lambda: pol.predire_acte({"surface": ""}), "HORS_DOMAINE")

    def test_json_strict(self):
        for mod, fn in ((M, M._json_strict), (CI, CI._json_strict),
                        (CM, CM.json_strict)):
            for val in (float("nan"), float("inf"), float("-inf")):
                _cas()
                with self.assertRaises((ValueError, TypeError)):
                    fn({"x": val})
            obj = {"b": [1, 2], "a": "éà", "ok": True}
            texte = fn(obj)
            _cas()
            self.assertEqual(json.loads(texte), obj)
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)


if __name__ == "__main__":
    unittest.main()
