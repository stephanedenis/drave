#!/usr/bin/env python3
"""test_calibration_v14.py — N6.6f pièce n°3 : la tête de calibration V14 sur le lexique.

Verrouille :
  1. le lexique consolidé est chargé par `lexique_v14.charger` avec sha256 vérifié (22 999
     mots, 14 atomes) et un sha256 altéré est refusé (`CALIB_LEX_SHA256`) ;
  2. les degrés rendus sont 14 atomes, non négatifs, de somme 1, et les champs du contrat
     RSN (couverture, inconnu, confiance, statut_l3 à TAU_VRAI = 0,01) sont présents ;
  3. les 3 articles DUDH français (fra, art 1, 2, 3) sont mesurés, avec l'inconnu élevé
     expliqué par les mots hors lexique et `inconnu_declare` vrai ;
  4. les entrées mapping et matrice+mots sont équivalentes ; le mapping sans degré est
     marqué `inconnu_declare` ;
  5. le seuil τ_vrai : degré >= 0,01 → vrai ; 0 < degré < 0,01 → inconnu ; 0 avec
     couverture complète → faux ; 0 avec inconnu déclaré → inconnu ;
  6. les contrôles négatifs : mots hors lexique et caractères mélangés → couverture 0 /
     inconnu élevé / aucun statut vrai ; mélange de mots invariant (sac) ; NaN, ±∞ refusés
     nommés ; JSON strict sans NaN/Infinity ; déterminisme ;
  7. le refus de forme/atome/valeur négative et le refus d'un lexique altéré.
"""
from __future__ import annotations

import json
import pathlib
import shutil
import sys
import tempfile
import unittest

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import calibration_v14 as calib  # noqa: E402
from tools.rsn_atomes import ATOMES as ATOMES_PRIMES  # noqa: E402


class TestCalibrationV14(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inst = calib.charger_instrument()
        cls.lexique = cls.inst["lexique"]
        cls.articles = calib.charger_articles_fra()
        cls.mesure, cls.detail = calib.mesurer()

    # ------------------------------------------------------------------ instrument

    def test_lexique_sha256_et_forme(self):
        self.assertTrue(self.inst["sha256_verifie"])
        self.assertEqual(self.inst["sha256_attendu"], self.inst["sha256_calcule"])
        self.assertEqual(len(self.lexique), 22999)
        self.assertEqual(len(calib.ATOMES), 14)
        self.assertEqual(calib.TAU_VRAI, 0.01)
        self.assertEqual(calib.ATOMES, [a for a, _ in ATOMES_PRIMES])

    def test_sha256_altere_refuse_nomme(self):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            meta_src = calib.META_LEXIQUE
            meta = json.loads(meta_src.read_text(encoding="utf-8"))
            shutil.copy2(meta_src, t / meta_src.name)
            data = bytearray((meta_src.parent / meta["npz"]).read_bytes())
            data[len(data) // 2] ^= 0x01
            (t / meta["npz"]).write_bytes(bytes(data))
            with self.assertRaises(calib.RefusCalibration) as cm:
                calib.charger_instrument(t / meta_src.name)
            self.assertEqual(cm.exception.code, "CALIB_LEX_SHA256")
            self.assertIn("LEX_SHA256", str(cm.exception))

    # ------------------------------------------------------------------ contrat

    def test_articles_fra_et_champs_contrat(self):
        self.assertEqual(sorted(self.articles), [1, 2, 3])
        attendus = {"degres", "confiance", "inconnu", "couverture", "statut_l3"}
        for art in (1, 2, 3):
            r = calib.calibrer_texte(self.articles[art]["texte"], self.inst, langue="fra")
            self.assertTrue(attendus <= set(r), r.keys())
            self.assertEqual(set(r["degres"]), set(calib.ATOMES))
            self.assertEqual(len(r["degres"]), 14)
            self.assertAlmostEqual(sum(r["degres"].values()), 1.0, places=9)
            self.assertTrue(all(v >= 0.0 for v in r["degres"].values()))
            self.assertEqual(r["degres_somme"], 1.0)
            self.assertTrue(0.0 <= r["inconnu"] <= 1.0)
            self.assertAlmostEqual(r["inconnu"] + r["couverture"], 1.0, places=4)
            self.assertIsNotNone(r["confiance"])
            self.assertTrue(0.0 <= r["confiance"] <= 1.0)
            self.assertEqual(set(r["statut_l3"]), set(calib.ATOMES))
            self.assertTrue(set(r["statut_l3"].values()) <= {"vrai", "inconnu", "faux"})
            self.assertEqual(r["langue"], "fra")
            self.assertEqual(r["tau_vrai"], 0.01)
            for a, st in r["statut_l3"].items():
                if st == "vrai":
                    self.assertGreaterEqual(r["degres"][a], 0.01 - 1e-6)

    def test_mesure_3_articles_attendue(self):
        res = self.mesure
        self.assertEqual(res["schema"], "drave.calibration-v14")
        self.assertEqual([a["art"] for a in res["articles"]], [1, 2, 3])
        by = {a["art"]: a for a in res["articles"]}
        # couverture : art 1 > 0,9 ; art 2 < 0,7 ; art 3 entre 0,8 et 0,9
        self.assertAlmostEqual(by[1]["couverture"], 0.9412, places=4)
        self.assertAlmostEqual(by[2]["couverture"], 0.6415, places=4)
        self.assertAlmostEqual(by[3]["couverture"], 0.8333, places=4)
        self.assertIn("autres", by[1]["hors_lexique"])
        self.assertEqual(by[2]["mots_sans_degres"], 0)
        self.assertTrue(all(a["inconnu_declare"] for a in res["articles"]))
        self.assertEqual(res["agregat"]["articles_inconnu_declare"], 3)
        st = res["agregat"]["statut_l3_total"]
        self.assertEqual(st["vrai"] + st["inconnu"] + st["faux"], 42)
        self.assertGreater(st["vrai"], 0)
        self.assertEqual(res["controles"]["determinisme"]["identique"], True)
        self.assertEqual(res["controles"]["melange_mots"]["identique"], True)
        self.assertEqual(res["controles"]["refus_nan"]["code"], "CALIB_NAN")
        self.assertEqual(res["controles"]["refus_inf"]["code"], "CALIB_INF")
        self.assertEqual(res["controles"]["refus_sha256"]["code"], "CALIB_LEX_SHA256")
        self.assertTrue(res["controles"]["hors_lexique"]["couverture_nulle"])
        self.assertTrue(res["controles"]["melange_caracteres"]["couverture_nulle"])
        self.assertTrue(res["controles"]["json_strict"]["verifie"])

    # ------------------------------------------------------------------ entrées

    def test_mapping_et_matrice_equivalents(self):
        deg = {"droits": {"∃": 0.5, "⊙": 0.5}, "liberté": {"∃": 0.2, "∼": 0.8}}
        r_map = calib.calibrer_texte("droits liberté", self.inst, degres_mots=deg)
        mots = sorted(deg)
        mat = np.array([[deg[m].get(a, 0.0) for a in calib.ATOMES] for m in mots], dtype=float)
        r_mat = calib.calibrer_texte("droits liberté", self.inst, matrice=mat, mots=mots)
        self.assertEqual(calib.canonique(r_map), calib.canonique(r_mat))
        self.assertAlmostEqual(r_map["degres"]["∃"], 0.35, places=6)
        self.assertAlmostEqual(r_map["degres"]["∼"], 0.40, places=6)
        self.assertAlmostEqual(r_map["degres"]["⊙"], 0.25, places=6)
        self.assertEqual(r_map["couverture"], 1.0)
        self.assertEqual(r_map["inconnu"], 0.0)
        self.assertFalse(r_map["inconnu_declare"])
        for a in ("∃", "∼", "⊙"):
            self.assertEqual(r_map["statut_l3"][a], "vrai")
        for a in ("∆", "↗", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"):
            self.assertEqual(r_map["statut_l3"][a], "faux")

    def test_seuil_tau_et_statut_inconnu(self):
        # couverture complète, degré sous τ mais > 0 : inconnu (l'absence n'est pas certifiée)
        r = calib.calibrer_texte("droits", self.inst, degres_mots={"droits": {"∃": 0.009, "∆": 0.991}})
        self.assertEqual(r["couverture"], 1.0)
        self.assertFalse(r["inconnu_declare"])
        self.assertEqual(r["statut_l3"]["∃"], "inconnu")
        self.assertEqual(r["statut_l3"]["∆"], "vrai")
        self.assertEqual(r["statut_l3"]["∼"], "faux")
        # au seuil exact (>= 0,01) : vrai
        r2 = calib.calibrer_texte("droits", self.inst, degres_mots={"droits": {"∃": 0.0105, "∆": 0.9895}})
        self.assertEqual(r2["statut_l3"]["∃"], "vrai")
        # mot hors lexique → inconnu_declare, même avec degrés fournis
        r3 = calib.calibrer_texte("droits zorglub", self.inst,
                                  degres_mots={"droits": {"∆": 1.0}, "zorglub": {"∃": 1.0}})
        self.assertEqual(r3["couverture"], 0.5)
        self.assertEqual(r3["inconnu"], 0.5)
        self.assertTrue(r3["inconnu_declare"])
        self.assertEqual(r3["hors_lexique"], ["zorglub"])
        # mot du lexique sans degré fourni : couvert mais inconnu déclaré
        r4 = calib.calibrer_texte("droits", self.inst, degres_mots={"liberté": {"∃": 1.0}})
        self.assertEqual(r4["couverture"], 1.0)
        self.assertEqual(r4["mots_sans_degres"], 1)
        self.assertTrue(r4["inconnu_declare"])
        self.assertEqual(r4["degres_somme"], 0.0)
        self.assertEqual(r4["confiance"], 0.0)
        self.assertEqual(r4["statut_l3_compte"], {"vrai": 0, "inconnu": 14, "faux": 0})

    # ------------------------------------------------------------------ contrôles négatifs

    def test_non_sens_et_hors_lexique(self):
        r = calib.calibrer_texte("zorglub xanadu qwerty blorft zzzzz qqqqq xxxxx", self.inst)
        self.assertEqual(r["couverture"], 0.0)
        self.assertEqual(r["inconnu"], 1.0)
        self.assertEqual(r["confiance"], 0.0)
        self.assertTrue(r["inconnu_declare"])
        self.assertEqual(r["degres_somme"], 0.0)
        self.assertEqual(r["statut_l3_compte"], {"vrai": 0, "inconnu": 14, "faux": 0})
        # graine 1 du mélange de caractères : couverture 0 exacte
        mix = calib.melange_caracteres(self.articles[1]["texte"], 1)
        rm = calib.calibrer_texte(mix, self.inst)
        self.assertEqual(rm["couverture"], 0.0)
        self.assertEqual(rm["inconnu"], 1.0)
        self.assertEqual(rm["statut_l3_compte"]["vrai"], 0)

    def test_determinisme_et_melange_mots(self):
        for art in (1, 2, 3):
            r1 = calib.calibrer_texte(self.articles[art]["texte"], self.inst)
            r2 = calib.calibrer_texte(self.articles[art]["texte"], self.inst)
            self.assertEqual(calib.canonique(r1), calib.canonique(r2))
            rm = calib.calibrer_texte(calib.melange_mots(self.articles[art]["texte"], 0), self.inst)
            for k in ("degres", "couverture", "inconnu", "confiance", "statut_l3",
                      "inconnu_declare", "confiance_distribution"):
                self.assertEqual(r1[k], rm[k], k)

    def test_refus_nan_inf_forme_atome_negatif(self):
        with self.assertRaises(calib.RefusCalibration) as cm:
            calib.calibrer_texte("droits", self.inst, degres_mots={"droits": {"∃": float("nan")}})
        self.assertEqual(cm.exception.code, "CALIB_NAN")
        with self.assertRaises(calib.RefusCalibration) as cm:
            calib.calibrer_texte("droits", self.inst, degres_mots={"droits": {"∃": float("inf")}})
        self.assertEqual(cm.exception.code, "CALIB_INF")
        with self.assertRaises(calib.RefusCalibration) as cm:
            calib.calibrer_texte("droits", self.inst, degres_mots={"droits": {"∃": float("-inf")}})
        self.assertEqual(cm.exception.code, "CALIB_INF")
        with self.assertRaises(calib.RefusCalibration) as cm:
            calib.charger_degres(np.array([[float("nan")] + [0.0] * 13]), ["droits"])
        self.assertEqual(cm.exception.code, "CALIB_NAN")
        with self.assertRaises(calib.RefusCalibration) as cm:
            calib.charger_degres({"droits": {"∃": -0.1}})
        self.assertEqual(cm.exception.code, "CALIB_NEGATIF")
        with self.assertRaises(calib.RefusCalibration) as cm:
            calib.charger_degres({"droits": {"atome_inconnu": 1.0}})
        self.assertEqual(cm.exception.code, "CALIB_ATOME")
        with self.assertRaises(calib.RefusCalibration) as cm:
            calib.charger_degres(np.zeros((2, 13)), ["a", "b"])
        self.assertEqual(cm.exception.code, "CALIB_FORME")
        with self.assertRaises(calib.RefusCalibration) as cm:
            calib.charger_degres({"droits": {"∃": 1.0}}, mots=["droits"])
        self.assertEqual(cm.exception.code, "CALIB_ENTREE")

    def test_json_strict(self):
        r = calib.calibrer_texte(self.articles[1]["texte"], self.inst)
        s = calib.dumps_strict(r)
        self.assertNotIn("NaN", s)
        self.assertNotIn("Infinity", s)
        self.assertEqual(calib.relire_strict(s)["couverture"], r["couverture"])
        with self.assertRaises(ValueError):
            calib.dumps_strict({"x": float("nan")})
        with self.assertRaises(ValueError):
            calib.relire_strict('{"x": NaN}')
        with tempfile.TemporaryDirectory() as t:
            p = pathlib.Path(t) / "r.json"
            calib.ecrire_strict(p, r)
            calib.relire_strict(p.read_text(encoding="utf-8"))
            self.assertTrue(p.exists())

    def test_cli_texte(self):
        with tempfile.TemporaryDirectory() as t:
            p = pathlib.Path(t) / "sortie.json"
            rc = calib.main(["--texte", "Tous les êtres humains naissent libres.", "--json", str(p)])
            self.assertEqual(rc, 0)
            r = calib.relire_strict(p.read_text(encoding="utf-8"))
            self.assertAlmostEqual(sum(r["degres"].values()), 1.0, places=9)
            self.assertEqual(r["langue"], "fra")


if __name__ == "__main__":
    unittest.main()
