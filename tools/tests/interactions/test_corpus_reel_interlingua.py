#!/usr/bin/env python3
"""Tests C3d — corpus réel interlingua (sources bornées, déterministe, contrôles)."""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

from tools.interactions import corpus_reel_interlingua as M
from tools.interactions import formats as F

RACINE = pathlib.Path(__file__).resolve().parents[3]


def _json_strict(texte: str):
    def _rejette(const: str):
        raise ValueError(f"constante interdite : {const}")

    return json.loads(texte, parse_constant=_rejette)


@unittest.skipUnless(M.sources_disponibles(), "sources locales du corpus réel absentes")
class TestCorpusReelInterlingua(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cr = M.corpus_reel(90, 0)
        cls.mesure = M.mesurer(seeds=(0, 1), n=90)

    def test_construction_equilibre_et_provenance(self):
        cr = self.cr
        self.assertEqual(cr["n_docs"], 90)
        self.assertEqual(cr["tailles"]["par_classe"],
                         {c: 30 for c in M.CLASSES})
        self.assertEqual(len(cr["documents"]), 90)
        self.assertEqual(len({d["id"] for d in cr["documents"]}), 90)
        self.assertTrue(set(cr["formats"]) == set(F.formats_ids()))
        self.assertEqual(len(cr["formats"]), 6)
        for d in cr["documents"]:
            self.assertIn(d["classe"], M.CLASSES)
            self.assertEqual(d["label"], {"type": "document", "classe": d["classe"]})
            p = d["provenance"]
            self.assertTrue({"source", "ligne", "offset", "mots"} <= set(p))
            chemin = RACINE / p["source"]
            self.assertTrue(chemin.is_file(), p["source"])
            self.assertGreaterEqual(p["ligne"], 1)
            self.assertGreaterEqual(p["offset"], 0)
            self.assertNotIn("..", p["source"])
            texte = d["corps"]["paragraphes"][0]
            mots = len(M._MOT.findall(texte))
            self.assertGreaterEqual(mots, 20)
            self.assertLessEqual(mots, 80)
            self.assertEqual(p["mots"], mots)
            self.assertFalse(M._sensible(texte))
            self.assertGreater(len(texte.split()), 15)
        # Bornes de lecture respectées (littérature : lignes 170–369 ; docs : 1–150).
        for d in cr["documents"]:
            p = d["provenance"]
            if p["source"].startswith("data/"):
                self.assertTrue(170 <= p["ligne"] <= 369, p)
            else:
                self.assertTrue(1 <= p["ligne"] <= 150, p)

    def test_determinisme_deux_appels_et_seeds(self):
        cr1 = M.corpus_reel(90, 0)
        cr2 = M.corpus_reel(90, 0)
        self.assertEqual(cr1, cr2)
        cr_s1 = M.corpus_reel(90, 1)
        prov0 = {tuple(d["provenance"].values()) for d in cr1["documents"]}
        prov1 = {tuple(d["provenance"].values()) for d in cr_s1["documents"]}
        self.assertNotEqual(prov0, prov1)
        self.assertEqual(cr_s1["tailles"]["par_classe"], cr1["tailles"]["par_classe"])

    def test_six_formats_et_surfaces_bruitees(self):
        formats = F.formats_ids()
        for d in self.cr["documents"]:
            self.assertEqual(set(d["surfaces"]), set(formats))
            self.assertEqual(set(d["surfaces_bruitees"]), set(formats))
            for fid in formats:
                surface = d["surfaces"][fid]
                bruitee = d["surfaces_bruitees"][fid]
                self.assertIsInstance(surface, str)
                self.assertTrue(surface)
                self.assertTrue(bruitee)
                self.assertNotEqual(surface, bruitee, (d["id"], fid))
                lue = F.lire(surface, fid)
                self.assertTrue(lue["ok"], (d["id"], fid, lue.get("refus")))
            # Gold conservé et bruit déterministe.
            self.assertEqual(d["classe"], d["label"]["classe"])
        self.assertEqual(self.mesure["chiffres"]["surfaces"], 540)
        self.assertEqual(self.mesure["chiffres"]["surfaces_bruitees"], 540)
        self.assertTrue(self.mesure["bruit"]["gold_conserve"])
        self.assertTrue(self.mesure["bruit"]["variantes_distinctes"])

    def test_split_disjoint_3_folds_et_fuite_zero(self):
        cr = self.cr
        self.assertEqual(cr["tailles"]["par_fold"], {"0": 30, "1": 30, "2": 30})
        for classe in M.CLASSES:
            for fold in range(3):
                n = sum(1 for d in cr["documents"]
                        if d["classe"] == classe and d["fold"] == fold)
                self.assertEqual(n, 10, (classe, fold))
        for r in self.mesure["mesures"]["reel"]:
            self.assertEqual(r["fuite"], 0)
            self.assertEqual(r["fuite_surfaces"], 0)
            self.assertTrue(r["controles"]["fuite_zero"])
            self.assertTrue(r["controles"]["folds_disjoints"])
        agg = self.mesure["agregat"]
        self.assertEqual(agg["fuite"], 0)
        self.assertEqual(agg["fuite_surfaces"], 0)

    def test_controles_negatifs_et_comparaison_jouet(self):
        m = self.mesure
        agg = m["agregat"]
        self.assertTrue(all(m["controles"].values()), m["controles"])
        self.assertTrue(m["controles"]["classe_reussit"])
        self.assertGreaterEqual(agg["classe_min_min"], 0.70)
        self.assertGreaterEqual(agg["chute_etiquettes_permutees_moy"], 0.20)
        self.assertGreaterEqual(agg["chute_corpus_permute_moy"], 0.20)
        self.assertGreaterEqual(agg["chute_neutre_moy"], 0.20)
        self.assertLessEqual(agg["etiquettes_permutees_max_max"], 0.60)
        self.assertLessEqual(agg["corpus_permute_max_max"], 0.60)
        self.assertLessEqual(agg["chute_bruit_moy"], 0.05)
        # Comparaison au corpus jouet C3c : mêmes contrôles, vocabulaire réel > jouet.
        comp = m["comparaison"]
        self.assertTrue(comp["controles"]["vocabulaire_reel_superieur_jouet"])
        self.assertTrue(comp["controles"]["reel_controles_verts"])
        self.assertTrue(comp["controles"]["jouet_fuite_zero"])
        self.assertTrue(comp["controles"]["jouet_etiquettes_permutees_chutent"])
        self.assertTrue(comp["controles"]["jouet_corpus_permute_chute"])
        self.assertTrue(comp["controles"]["jouet_controles_verts"])
        self.assertGreater(m["chiffres"]["vocabulaire"]["reel"]["tokens_uniques_surfaces"],
                           m["chiffres"]["vocabulaire"]["jouet_c3c"]["tokens_uniques_surfaces"])
        self.assertGreater(m["chiffres"]["vocabulaire"]["reel"]["tokens_uniques_textes"],
                           m["chiffres"]["vocabulaire"]["jouet_c3c"]["tokens_uniques_textes"])
        # JSON strict sans NaN/Infinity.
        texte = json.dumps(m, allow_nan=False)
        self.assertNotIn("NaN", texte)
        self.assertNotIn("Infinity", texte)
        self.assertEqual(_json_strict(texte)["schema"], M.SCHEMA)

    def test_cli_mesure_json_strict(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "sortie.json"
            proc = subprocess.run(
                [sys.executable, "-m", "tools.interactions.corpus_reel_interlingua",
                 "--mesure", str(chemin), "--seeds", "0", "--n", "90"],
                cwd=str(RACINE), capture_output=True, text=True, timeout=20)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            texte = chemin.read_text(encoding="utf-8")
            data = _json_strict(texte)
            self.assertNotIn("NaN", texte)
            self.assertEqual(data["schema"], M.SCHEMA)
            self.assertEqual(data["n"], 90)
            self.assertEqual(data["seeds"], [0])
            self.assertEqual(data["chiffres"]["documents"], 90)
            self.assertEqual(data["chiffres"]["surfaces"], 540)
            self.assertEqual(data["agregat"]["fuite"], 0)
            self.assertTrue(data["comparaison"]["controles"]["reel_controles_verts"])

    def test_n_invalide_et_sources_nommees(self):
        with self.assertRaises(ValueError):
            M.corpus_reel(91, 0)
        self.assertTrue(issubclass(M.SourcesIndisponibles, RuntimeError))


if __name__ == "__main__":
    unittest.main()
