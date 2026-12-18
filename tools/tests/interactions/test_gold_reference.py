#!/usr/bin/env python3
"""Tests T-5 — gold de référence interlingua non humain + protocole T15/B13."""
from __future__ import annotations

import copy
import json
import math
import pathlib
import subprocess
import sys
import tempfile
import unittest

from tools.interactions import corpus_reel_interlingua as CR
from tools.interactions import gold_reference as G
from tools.interactions.commun import Refus

RACINE = pathlib.Path(__file__).resolve().parents[3]


def _json_strict(texte: str):
    def _rejette(const: str):
        raise ValueError(f"constante interdite : {const}")

    return json.loads(texte, parse_constant=_rejette)


def _fini(v, chemin="racine"):
    if isinstance(v, float) and not math.isfinite(v):
        raise AssertionError(f"flottant non fini dans {chemin}")
    if isinstance(v, dict):
        for k, x in v.items():
            _fini(x, f"{chemin}.{k}")
    elif isinstance(v, list):
        for i, x in enumerate(v):
            _fini(x, f"{chemin}[{i}]")


class TestGoldReference(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = G.gold_reference()
        cls.m = G.mesurer()
        cls.sample = G.echantillon_annotation_humaine(30)

    def test_champs_humain_false_et_provenance(self):
        g = self.g
        self.assertEqual(g["schema"], G.SCHEMA)
        self.assertEqual(g["version"], G.VERSION)
        self.assertIs(g["humain"], False)
        self.assertEqual(g["revue_humaine"], "absente")
        self.assertTrue(g["source"])
        self.assertTrue(g["provenance"])
        self.assertTrue(g["provenance"]["deterministe"])
        self.assertEqual(list(g["tache"]), list(G.TACHES))
        self.assertTrue(g["licence"])
        self.assertTrue(g["usage"])
        self.assertGreater(len(g["items"]), 0)
        for it in g["items"]:
            for champ in G.CHAMPS_ITEM:
                self.assertIn(champ, it, (it.get("id"), champ))
            self.assertIs(it["humain"], False)
            self.assertEqual(it["revue_humaine"], "absente")
            self.assertEqual(it["schema"], G.SCHEMA)
            self.assertEqual(it["version"], G.VERSION)
            self.assertTrue(it["source"])
            self.assertTrue(it["provenance"])
            self.assertIn(it["tache"], G.TACHES)
            self.assertIn(it["split"], G.SPLITS)
            self.assertTrue(it["entree"])
            self.assertTrue(it["cible"])
            self.assertTrue(it["licence"])
            self.assertTrue(it["usage"])

    def test_sources_c3_et_c3d_tailles(self):
        g = self.g
        sources = {it["source"] for it in g["items"]}
        self.assertIn("corpus_interlingua.corpus_semantique", sources)
        self.assertIn("corpus_interlingua.exemples_actions_stratifies", sources)
        self.assertIn("corpus_interlingua.traces_interaction", sources)
        if CR.sources_disponibles():
            self.assertIn("corpus_reel_interlingua.corpus_reel", sources)
            self.assertTrue(g["source"]["reel_disponible"])
            reels = [it for it in g["items"]
                     if it["source"] == "corpus_reel_interlingua.corpus_reel"]
            self.assertTrue(reels)
            for it in reels:
                p = it["provenance"]
                self.assertTrue((RACINE / p["source"]).is_file(), p["source"])
                self.assertGreaterEqual(p["ligne"], 1)
                self.assertGreaterEqual(p["offset"], 0)
                self.assertNotIn("..", p["source"])
        taches = g["tailles"]["par_tache"]
        for t in G.TACHES:
            self.assertGreater(taches[t]["total"], 0)
            for s in G.SPLITS:
                self.assertGreater(taches[t]["par_split"][s], 0, (t, s))
        self.assertEqual(sum(g["tailles"]["par_split"].values()), len(g["items"]))

    def test_split_disjoint_fuite_zero(self):
        g = self.g
        v = G.valider_gold(g)
        self.assertTrue(v["ok"])
        self.assertEqual(v["fuite"]["train_test"], 0)
        self.assertEqual(v["fuite"]["total"], 0)
        for tache in G.TACHES:
            par_split = {
                s: {it["groupe"] for it in g["items"]
                    if it["tache"] == tache and it["split"] == s}
                for s in G.SPLITS
            }
            self.assertFalse(par_split["train"] & par_split["test"], tache)
            self.assertFalse(par_split["train"] & par_split["dev"], tache)
            self.assertFalse(par_split["dev"] & par_split["test"], tache)

    def test_controles_negatifs_refus_nommes(self):
        g = self.g
        cas = []

        h = copy.deepcopy(g)
        h["humain"] = True
        cas.append((h, G.GOLD_HUMAIN_NON_FOURNI))
        hi = copy.deepcopy(g)
        hi["items"][0]["humain"] = True
        cas.append((hi, G.GOLD_HUMAIN_NON_FOURNI))
        vide = copy.deepcopy(g)
        vide["items"] = []
        cas.append((vide, G.GOLD_VIDE))
        invalide = copy.deepcopy(g)
        invalide["schema"] = "inconnu"
        cas.append((invalide, G.GOLD_SCHEMA_INVALIDE))
        sans_prov = copy.deepcopy(g)
        sans_prov["items"][0]["provenance"] = {}
        cas.append((sans_prov, G.GOLD_PROVENANCE_MANQUANTE))
        revue = copy.deepcopy(g)
        revue["revue_humaine"] = "faite"
        cas.append((revue, G.GOLD_REVUE_HUMAINE_NON_FOURNIE))
        tache = copy.deepcopy(g)
        tache["items"][0]["tache"] = "inconnue"
        cas.append((tache, G.GOLD_TACHE_INCONNUE))
        split = copy.deepcopy(g)
        split["items"][0]["split"] = "validation"
        cas.append((split, G.GOLD_SPLIT_INVALIDE))
        entree = copy.deepcopy(g)
        entree["items"][0]["entree"] = {}
        cas.append((entree, G.GOLD_ENTREE_MANQUANTE))
        cible = copy.deepcopy(g)
        cible["items"][0]["cible"] = None
        cas.append((cible, G.GOLD_CIBLE_MANQUANTE))
        fuite = copy.deepcopy(g)
        tr = next(it for it in fuite["items"] if it["split"] == "train")
        te = next(it for it in fuite["items"]
                  if it["split"] == "test" and it["tache"] == tr["tache"])
        te["id"] = tr["id"]
        te["groupe"] = tr["groupe"]
        cas.append((fuite, G.GOLD_FUITE))
        for obj, code in cas:
            with self.assertRaises(Refus, msg=code) as ctx:
                G.valider_gold(obj)
            self.assertEqual(ctx.exception.code, code)

    def test_labels_permutes_chutent(self):
        probes = self.m["labels_permutes"]
        for tache in G.TACHES:
            p = probes[tache]
            self.assertGreaterEqual(p["chute"], 0.20, p)
            self.assertLessEqual(p["permutees_max"], 0.60, p)
            self.assertGreater(p["reference"], p["permutees"], p)
        self.assertTrue(self.m["controles"]["labels_permutes_chutent"])

    def test_determinisme_et_json_strict(self):
        g2 = G.gold_reference()
        self.assertEqual(self.g, g2)
        self.assertTrue(self.m["controles"]["determinisme_deux_appels"])
        texte = json.dumps(self.m, ensure_ascii=False, allow_nan=False)
        relu = _json_strict(texte)
        _fini(relu)
        self.assertIs(relu["humain"], False)
        self.assertTrue(self.m["controles_tous_verts"], self.m["controles"])

    def test_echantillon_annotation_humaine_jsonl(self):
        e = self.sample
        self.assertEqual(e["schema"], G.SCHEMA_ECHANTILLON)
        self.assertIs(e["humain"], False)
        self.assertEqual(e["revue_humaine"], "absente")
        self.assertEqual(e["n"], 30)
        self.assertEqual(len(e["items"]), 30)
        self.assertEqual(e["repartition"], {t: 10 for t in G.TACHES})
        lignes = [l for l in e["jsonl"].splitlines() if l.strip()]
        self.assertEqual(len(lignes), 30)
        for ligne in lignes:
            obj = _json_strict(ligne)
            self.assertIs(obj["humain"], False)
            self.assertEqual(obj["revue_humaine"], "absente")
            self.assertEqual(obj["annotation"], {"annotateur_1": None,
                                                 "annotateur_2": None,
                                                 "adjudication": None,
                                                 "desaccord": None})
        protocole = e["protocole"]
        for cle in ("double_codage", "adjudication", "desaccords_conserves",
                    "split_tenu_a_l_ecart", "provenance", "embargo_version",
                    "criteres_remplacement", "taches"):
            self.assertIn(cle, protocole)
        self.assertGreaterEqual(protocole["double_codage"]["accord_attendu"]["kappa_cohen_min"],
                                0.0)
        with self.assertRaises(Refus) as ctx:
            G.echantillon_annotation_humaine(0)
        self.assertEqual(ctx.exception.code, G.GOLD_INVALIDE)

    def test_cli_mesure_ecrit_tmpdir_json_strict(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "gold.json"
            r = subprocess.run(
                [sys.executable, "-m", "tools.interactions.gold_reference",
                 "--mesure", str(chemin)],
                cwd=str(RACINE), capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stderr)
            data = _json_strict(chemin.read_text(encoding="utf-8"))
            _fini(data)
            self.assertIs(data["humain"], False)
            self.assertTrue(data["controles_tous_verts"])
            self.assertEqual(data["revue_humaine"], "absente")

    def test_rapport_et_json_livres_si_presents(self):
        md = RACINE / "reports" / "rapport-interlingua-gold-reference.md"
        js = RACINE / "reports" / "interlingua-gold-reference.json"
        if js.is_file():
            data = _json_strict(js.read_text(encoding="utf-8"))
            _fini(data)
            self.assertIs(data["humain"], False)
            self.assertEqual(data["revue_humaine"], "absente")
            self.assertIn("protocole", data)
            self.assertIn("controles", data)
        if md.is_file():
            texte = md.read_text(encoding="utf-8")
            self.assertIn("non humain", texte.lower())
            self.assertNotIn("gold humain validé", texte.lower())


if __name__ == "__main__":
    unittest.main()
