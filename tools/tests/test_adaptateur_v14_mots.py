#!/usr/bin/env python3
"""test_adaptateur_v14_mots.py — tests de l'adaptateur fins-de-mots natif → 14 degrés.

Couvre : spans en octets (UTF-8 multi-octets), texte vide/mélangé, règle SEPARATEURS,
alignement/désalignement, refus nommé DECOMPOSEUR_ABSENT (fonction + CLI), états natifs
aux fins de mots, déterminisme, projection lexicale V14 et JSON strict.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.adaptateur_v14_mots import (  # noqa: E402
    ATOMES, MARQUEURS, SEPARATEURS, RefusAdaptateur, aligner_tokens, charger_articles_dudh,
    charger_decomposeur, charger_lexique, charger_natif, etats_fins_de_mots,
    mesurer_article, metriques_alignement, spans_mots, tokens_separateurs,
)

DRVM = RACINE / "work/n2ac/mix1024-60k.drvm"
META = RACINE / "reports/lexique-v14-30k.meta.json"
DECOMPOSEUR_OK = (
    (RACINE.parent / "Panini-Research" / "src").exists()
    or (RACINE.parent / "Panini" / "research" / "src").exists()
)


class TestTokenisation(unittest.TestCase):
    def test_vide_et_separateurs_seuls(self):
        self.assertEqual(spans_mots(""), [])
        self.assertEqual(spans_mots("   \n\t"), [])
        self.assertEqual(spans_mots(".,;:!?()"), [])
        self.assertEqual(tokens_separateurs("")["tokens"], [])
        self.assertEqual(tokens_separateurs("")["indices"], [])

    def test_utf8_offsets_en_octets_pas_en_caracteres(self):
        toks = spans_mots("é à café")
        self.assertEqual([t["mot"] for t in toks], ["é", "à", "café"])
        self.assertEqual([t["span_octets"] for t in toks], [[0, 2], [3, 5], [6, 11]])
        self.assertEqual([t["index_etat"] for t in toks], [1, 4, 10])
        octets = "é à café".encode("utf-8")
        self.assertEqual(len("é à café"), 8)
        self.assertEqual(len(octets), 11)
        for t in toks:
            d, f = t["span_octets"]
            self.assertEqual(octets[d:f].decode("utf-8"), t["mot"])
        # le 2e mot commence à l'octet 3, pas au caractère 2
        self.assertNotEqual(toks[1]["span_octets"][0], "é à café".index("à"))

    def test_emoji_nest_pas_un_mot_et_ne_casse_pas_les_offsets(self):
        toks = spans_mots("a😀b")
        self.assertEqual([t["mot"] for t in toks], ["a", "b"])
        self.assertEqual([t["span_octets"] for t in toks], [[0, 1], [5, 6]])
        self.assertEqual([t["index_etat"] for t in toks], [0, 5])
        self.assertEqual(len("a😀b".encode("utf-8")), 6)

    def test_clitiques_apostrophes_et_ligature(self):
        toks = spans_mots("l’homme d'opinion peut-être")
        self.assertEqual([t["mot"] for t in toks],
                         ["l", "homme", "d", "opinion", "peut", "être"])
        octets = "l’homme d'opinion peut-être".encode("utf-8")
        for t in toks:
            d, f = t["span_octets"]
            self.assertEqual(octets[d:f].decode("utf-8"), t["mot"])
        coeur = spans_mots("cœur")
        self.assertEqual(len(coeur), 1)
        self.assertEqual(coeur[0]["span_octets"], [0, 5])
        self.assertEqual(coeur[0]["index_etat"], 4)

    def test_normalisation_minuscule_sans_toucher_offsets(self):
        toks = spans_mots("Été")
        self.assertEqual(toks[0]["mot"], "Été")
        self.assertEqual(toks[0]["mot_norm"], "été")
        self.assertEqual(toks[0]["span_octets"], [0, 5])

    def test_determinisme_tokenisation(self):
        texte = "Tous les êtres humains, café !"
        self.assertEqual(spans_mots(texte), spans_mots(texte))
        self.assertEqual(tokens_separateurs(texte), tokens_separateurs(texte))

    def test_separateurs_regle_et_limites(self):
        self.assertEqual(MARQUEURS.encode("ascii"), SEPARATEURS)
        # sans séparateur final : le repli etats_mots prend le dernier octet
        sep_cafe = tokens_separateurs("café")
        self.assertEqual(len(sep_cafe["tokens"]), 1)
        self.assertEqual(sep_cafe["tokens"][0]["span_octets"], [0, 5])
        self.assertEqual(sep_cafe["tokens"][0]["index_etat"], 4)
        # « a b » : etats_mots ne voit que « a », le dernier mot est omis
        sep_ab = tokens_separateurs("a b")
        self.assertEqual([t["mot"] for t in sep_ab["tokens"]], ["a"])
        self.assertTrue(sep_ab["omise_finale"])
        self.assertEqual(len(spans_mots("a b")), 2)
        # avec séparateur final, les deux mots sont là
        sep_abp = tokens_separateurs("a b.")
        self.assertEqual([t["mot"] for t in sep_abp["tokens"]], ["a", "b"])
        self.assertFalse(sep_abp["omise_finale"])
        # apostrophe typographique : absente de SEPARATEURS, donc non coupée
        sep_ap = tokens_separateurs("d’opinion")
        self.assertEqual([t["mot"] for t in sep_ap["tokens"]], ["d’opinion"])
        self.assertEqual([t["mot"] for t in spans_mots("d’opinion")], ["d", "opinion"])


class TestAlignement(unittest.TestCase):
    def test_appariement_parfait(self):
        texte = "Tous les chats."
        toks = spans_mots(texte)
        m = metriques_alignement(texte, toks, ["tous", "les", "chats"])
        self.assertEqual((m["n_natif"], m["n_decomp"], m["apparies"]), (3, 3, 3))
        self.assertEqual((m["manquants_decomp"], m["en_trop_natif"]), (0, 0))
        self.assertEqual(m["taux_desalignement"], 0.0)
        self.assertEqual(m["couverture_lettres"], 1.0)
        self.assertTrue(m["spans_valides"] and m["spans_ordonnes"])
        self.assertAlmostEqual(m["couverture_caracteres"], 12 / 15, places=6)

    def test_manquants_et_en_trop(self):
        texte = "les chats"
        al = aligner_tokens(spans_mots(texte), ["les", "chats", "chiens"])
        self.assertEqual(al["apparies"], 2)
        self.assertEqual([x["mot"] for x in al["manquants_decomp"]], ["chiens"])
        self.assertEqual(al["en_trop_natif"], [])
        m = metriques_alignement(texte, spans_mots(texte), ["les", "chats", "chiens"])
        self.assertEqual(m["taux_desalignement"], round(1 / 5, 6))
        m2 = metriques_alignement("d’opinion", spans_mots("d’opinion"), [])
        self.assertEqual((m2["apparies"], m2["manquants_decomp"], m2["en_trop_natif"]), (0, 0, 2))
        self.assertEqual(m2["taux_desalignement"], 1.0)

    def test_couverture_octets_vs_caracteres(self):
        texte = "é à café"
        m = metriques_alignement(texte, spans_mots(texte), ["é", "à", "café"])
        self.assertEqual(m["apparies"], 3)
        self.assertEqual(m["couverture_lettres"], 1.0)
        self.assertAlmostEqual(m["couverture_caracteres"], 6 / 8, places=6)
        self.assertAlmostEqual(m["couverture_octets"], 9 / 11, places=6)


class TestRefus(unittest.TestCase):
    def test_decomposeur_absent_nomme(self):
        with tempfile.TemporaryDirectory() as t:
            absent = pathlib.Path(t) / "panini-absent"
            with self.assertRaises(RefusAdaptateur) as ctx:
                charger_decomposeur(racine_panini=absent)
            self.assertEqual(ctx.exception.code, "DECOMPOSEUR_ABSENT")
            self.assertIn("DECOMPOSEUR_ABSENT", str(ctx.exception))

    def test_decomposeur_absent_cli(self):
        with tempfile.TemporaryDirectory() as t:
            absent = pathlib.Path(t) / "panini-absent"
            sortie = pathlib.Path(t) / "mesure.json"
            proc = subprocess.run(
                [sys.executable, str(RACINE / "tools/adaptateur_v14_mots.py"),
                 "--panini", str(absent), "--json", str(sortie),
                 "--work", str(pathlib.Path(t) / "work")],
                capture_output=True, text=True, cwd=str(RACINE))
            self.assertEqual(proc.returncode, 3, proc.stderr)
            refus = json.loads(proc.stderr.strip().splitlines()[-1])
            self.assertEqual(refus["refus"], "DECOMPOSEUR_ABSENT")
            self.assertFalse(sortie.exists())

    def test_texte_invalide(self):
        with self.assertRaises(RefusAdaptateur) as ctx:
            spans_mots(None)  # type: ignore[arg-type]
        self.assertEqual(ctx.exception.code, "TEXTE_INVALIDE")


@unittest.skipUnless(DRVM.exists() and META.exists() and DECOMPOSEUR_OK,
                     "modèle natif / décomposeur / lexique absents")
class TestIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.decomp = charger_decomposeur()
        cls.natif = charger_natif(DRVM)
        cls.lex, cls.ybar = charger_lexique(META)
        cls.articles = charger_articles_dudh(n=3)

    def test_etats_fins_de_mots_utf8_et_determinisme(self):
        texte = "café à Noël."
        toks, X = etats_fins_de_mots(texte, self.natif)
        self.assertEqual([t["mot"] for t in toks], ["café", "à", "Noël"])
        self.assertEqual([t["index_etat"] for t in toks],
                         [t["span_octets"][1] - 1 for t in toks])
        self.assertEqual(X.shape, (3, 384))
        self.assertTrue(np.isfinite(X).all())
        toks2, X2 = etats_fins_de_mots(texte, self.natif)
        self.assertEqual(toks, toks2)
        self.assertTrue(np.array_equal(X, X2))

    def test_texte_trop_long_refuse(self):
        with self.assertRaises(RefusAdaptateur) as ctx:
            etats_fins_de_mots("a" * 1025, self.natif)
        self.assertEqual(ctx.exception.code, "TEXTE_TROP_LONG")

    def test_article2_desalignement_mesure(self):
        # métriques sans repasse lourde du natif (natif=None)
        art2 = self.articles[1]
        res = mesurer_article(art2["id"], art2["texte"], self.decomp, natif=None,
                              lex=self.lex, ybar=self.ybar, source=art2["source"])
        ad, sp = res["adapter"], res["separateurs"]
        self.assertEqual((ad["n_natif"], ad["n_decomp"], ad["apparies"]), (99, 95, 95))
        self.assertEqual((ad["manquants_decomp"], ad["en_trop_natif"]), (0, 4))
        self.assertEqual((sp["n_natif"], sp["n_decomp"], sp["apparies"]), (97, 95, 95))
        self.assertEqual((sp["manquants_decomp"], sp["en_trop_natif"]), (0, 2))
        self.assertEqual(ad["taux_desalignement"], round(4 / 194, 6))
        self.assertEqual(sp["taux_desalignement"], round(2 / 192, 6))
        self.assertTrue(ad["spans_valides"] and ad["spans_ordonnes"])
        self.assertEqual(set(res["lexique"]["projection_lexique_14"]), set(ATOMES))
        self.assertAlmostEqual(sum(res["lexique"]["projection_lexique_14"].values()), 1.0, places=5)
        self.assertGreater(res["lexique"]["apparies_natif_lexique"], 0)

    def test_article3_avec_natif_et_json_strict(self):
        art3 = self.articles[2]
        res = mesurer_article(art3["id"], art3["texte"], self.decomp, natif=self.natif,
                              lex=self.lex, ybar=self.ybar, source=art3["source"])
        self.assertEqual(res["adapter"]["n_natif"], 17)
        self.assertEqual(res["adapter"]["apparies"], 17)
        self.assertEqual(res["etats_natifs"]["forme"], [17, 384])
        self.assertTrue(res["etats_natifs"]["finies"])
        self.assertIn("_etats", res)
        sans = {k: v for k, v in res.items() if k != "_etats"}
        texte = json.dumps(sans, ensure_ascii=False, allow_nan=False)
        self.assertIn("DUDH_fr_art_3", texte)

    def test_vide_et_melange_adaptateur(self):
        self.assertEqual(spans_mots(""), [])
        texte = "Tous les êtres humains, café !"
        toks = spans_mots(texte)
        for t in toks:
            d, f = t["span_octets"]
            self.assertEqual(texte.encode("utf-8")[d:f].decode("utf-8"), t["mot"])
        self.assertEqual(spans_mots(texte), toks)


if __name__ == "__main__":
    unittest.main(verbosity=2)
