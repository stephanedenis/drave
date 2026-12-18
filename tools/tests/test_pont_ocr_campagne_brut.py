#!/usr/bin/env python3
"""test_pont_ocr_campagne_brut.py — tests légers du pont sur les 75 textes OCR bruts (N6.7).

Ne relance pas les 10 000 tirages : protocole, borne 40 000 car., inventaire/refus nommé,
puis mesure sur 2 textes réels (dont un sans observable) et pool à 25 tirages.

    python3 tools/tests/test_pont_ocr_campagne_brut.py
    python3 -m pytest tools/tests/test_pont_ocr_campagne_brut.py
"""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.dhatu_v14_fr import GRAINE, LIMITE, N_PERM, est_contenu, tokeniser  # noqa: E402
from tools.mesurer_pont_ocr_campagne_brut import (  # noqa: E402
    CONTROLES_POOL, DOSSIER_TXT, LEX_META, comparer, construire_pool,
    inventaire_population, lire_references, mesurer_document, charger_texte_borne,
)
from tools.mesurer_pont_ocr_fr import observables_depuis_texte  # noqa: E402
from tools.lexique_v14 import charger  # noqa: E402


class TestProtocoleEtPopulation(unittest.TestCase):
    def test_protocole_constantes_et_borne(self):
        self.assertEqual(LIMITE, 40000)
        self.assertEqual(GRAINE, 20261203)
        self.assertEqual(N_PERM, 10000)
        self.assertEqual(CONTROLES_POOL, ("table", "atomes", "listes", "listes_echangees"))
        self.assertEqual(tokeniser("L’action, d'abord ÉTÉ 2026 !"),
                         ["l", "action", "d", "abord", "été"])
        self.assertFalse(est_contenu("l"))
        self.assertFalse(est_contenu("dans"))
        self.assertTrue(est_contenu("action"))

        lex = {
            "action": {"⊗": 1.0, "∃": 0.2},
            "message": {"↗": 1.0},
            "structure": {"⊞": 1.0},
            "condition": {"λ": 1.0},
            "dans": {"⊕": 1.0},
        }
        obs, meta = observables_depuis_texte(
            "L'action, le message et la structure dans la condition.", lex)
        self.assertEqual(len(obs), 4, obs)
        self.assertEqual({w for w, _ in obs}, {"action", "message", "structure", "condition"})
        self.assertEqual(meta["mots_contenu"], 4)

        with tempfile.TemporaryDirectory(prefix="pont-campagne-test-") as td:
            p = pathlib.Path(td) / "long.txt"
            p.write_text("a" * (LIMITE + 123), encoding="utf-8")
            texte, m = charger_texte_borne(p)
            self.assertEqual(len(texte), LIMITE)
            self.assertTrue(m["tronque"])
            self.assertEqual(m["caracteres_fichier"], LIMITE + 123)
            self.assertEqual(m["caracteres_utilises"], LIMITE)
            self.assertEqual(len(m["sha256_fichier"]), 64)

    def test_inventaire_75_et_refus_nomme(self):
        inv = inventaire_population()
        self.assertEqual(inv["fichiers_txt"], 75)
        self.assertEqual(inv["non_vides"], 75)
        self.assertEqual(inv["vides_exclus"], [])
        self.assertEqual([r["id"] for r in inv["refus_sans_txt"]], ["4167db004ad76d13"])
        self.assertEqual(inv["refus_sans_txt"][0]["code"], "OCR_VIDE")
        self.assertTrue(inv["refus_sans_txt"][0]["sans_txt"])
        fichiers = sorted(DOSSIER_TXT.glob("*.txt"))
        self.assertEqual(len(fichiers), 75)
        self.assertFalse(any(p.stat().st_size == 0 for p in fichiers))
        self.assertFalse((DOSSIER_TXT / "4167db004ad76d13.txt").exists())

        with tempfile.TemporaryDirectory(prefix="pont-campagne-pop-") as td:
            td = pathlib.Path(td)
            (td / "vide.txt").write_bytes(b"")
            (td / "plein.txt").write_text("bonjour le monde", encoding="utf-8")
            man = td / "manifeste.json"
            man.write_text(json.dumps({"documents": [], "refus": [
                {"id": "abc", "code": "OCR_VIDE"}]}), encoding="utf-8")
            syn = inventaire_population(td, man)
            self.assertEqual(syn["fichiers_txt"], 2)
            self.assertEqual(syn["non_vides"], 1)
            self.assertEqual(syn["vides_exclus"], ["vide.txt"])
            self.assertEqual(syn["exclusions"][0]["nom"], "vide.txt")
            self.assertTrue(syn["refus_sans_txt"][0]["sans_txt"])


class TestDeuxTextesEtPool(unittest.TestCase):
    def test_deux_textes_reels_et_pool(self):
        lex = charger(LEX_META)
        # petit texte sans observable + petit texte avec observables (choix fixe, rapide)
        sans = DOSSIER_TXT / "059f5a65f460e372.txt"
        avec = DOSSIER_TXT / "01ddd1cb88a1ef00.txt"
        self.assertTrue(sans.exists() and avec.exists())
        d0, o0 = mesurer_document(sans, lex, n_perm_doc=25, graine=GRAINE)
        d1, o1 = mesurer_document(avec, lex, n_perm_doc=25, graine=GRAINE)
        self.assertEqual(d0["mesure"]["observables"], 0)
        self.assertIsNone(d0["mesure"]["taux"])
        self.assertIsNone(d0["controle_constante"])
        self.assertGreater(len(o1), 0)
        self.assertEqual(d1["mesure"]["observables"], len(o1))
        self.assertAlmostEqual(d1["mesure"]["taux"],
                               round(d1["mesure"]["succes"] / len(o1), 4))
        ctrl = d1["mesure"]["controles"]["table_permutee"]
        self.assertEqual(ctrl["tirages"], 25)
        self.assertIn("nul", ctrl)
        self.assertGreaterEqual(d1["controle_constante"]["taux"], 0.0)
        self.assertLessEqual(d1["controle_constante"]["taux"], 1.0)

        docs = {d0["nom"]: d0, d1["nom"]: d1}
        obs_par_doc = {d0["nom"]: o0, d1["nom"]: o1}
        pool = construire_pool(obs_par_doc, docs, sorted(docs), n_perm=25, graine=GRAINE)
        self.assertEqual(pool["observables"], len(o1))
        self.assertEqual(pool["documents"], 2)
        self.assertEqual(pool["taux"], d1["mesure"]["taux"])
        for cle in ("table_permutee", "atomes_melanges", "listes_melangees",
                    "listes_echangees"):
            self.assertEqual(pool["controles"][cle]["tirages"], 25)
        self.assertIsNotNone(pool["controle_constante"])
        self.assertIn("meilleur_dhatu_constant", pool["controle_constante"])
        json.dumps(pool, allow_nan=False)

        refs = lire_references()
        self.assertTrue(refs["disponible"])
        self.assertEqual(refs["termes_campagne_186"]["taux"], 0.477)
        self.assertEqual(refs["termes_campagne_186"]["nul_table"], 0.1529)
        self.assertEqual(refs["cegep_ocr_brut_francais"]["taux"], 0.5481)
        ecarts = comparer(pool, refs)
        self.assertIn("termes_campagne_186", ecarts)
        self.assertEqual(ecarts["termes_campagne_186"]["taux_reference"], 0.477)


if __name__ == "__main__":
    unittest.main(verbosity=2)
