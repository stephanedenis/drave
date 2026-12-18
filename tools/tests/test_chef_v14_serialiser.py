#!/usr/bin/env python3
"""test_chef_v14_serialiser.py — N6.6f/v14 pièce 1 : garde du checkpoint MLP torch.

Tests CPU sans torch (numpy + stdlib uniquement pour le chargement et l'inférence) :
- présence, taille compacte, schéma, sha256, scalers et métriques par fold ;
- rechargement identique aux prédictions d'entraînement (tolérance documentée)
  et métriques agrégées identiques au JSON de référence ;
- contrôles négatifs nommés : sha256 altéré, tenseur manquant, mauvaise forme,
  prédiction divergente ;
- statut : le chef reste sous le lexique et non intégré.

    python3 tools/tests/test_chef_v14_serialiser.py
    python3 -m pytest tools/tests/test_chef_v14_serialiser.py -q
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
sys.path.insert(0, str(RACINE))

from tools import chef_v14_serialiser as ser  # noqa: E402

NPZ = RACINE / "reports/chef-v14-mlp-torch.npz"
META = RACINE / "reports/chef-v14-mlp-torch.meta.json"
CHECKPOINT = RACINE / "reports/chef-v14-checkpoint.json"
RAPPORT = RACINE / "reports/rapport-chef-v14-checkpoint.md"
PREDICTIONS = RACINE / "work/chef-v14/predictions-entrainement.npz"
REFERENCE = RACINE / "reports/chef-v14-mlp-torch.json"
ETATS = RACINE / "work/nuit-27-11/etats-2k.npz"


def _rejet_constante(x):
    raise AssertionError(f"constante JSON non stricte : {x}")


def _meta_copie(meta: dict, dest: pathlib.Path, sha: str) -> pathlib.Path:
    copie = json.loads(json.dumps(meta))
    copie["sha256"] = sha
    dest.write_text(json.dumps(copie, ensure_ascii=False), encoding="utf-8")
    return dest


def _npz_copie(src: pathlib.Path, dest: pathlib.Path, modifier) -> pathlib.Path:
    with np.load(src, allow_pickle=False) as z:
        arrays = {k: np.array(z[k]) for k in z.files}
    modifier(arrays)
    np.savez_compressed(dest, **arrays)
    return dest


class TestChefV14Serialiser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.meta = json.loads(META.read_text(encoding="utf-8"))
        cls.checkpoint = json.loads(CHECKPOINT.read_text(encoding="utf-8"))
        cls.reference = json.loads(REFERENCE.read_text(encoding="utf-8"))

    def test_fichiers_presents_et_npz_compact(self):
        for p in (NPZ, META, CHECKPOINT, RAPPORT, PREDICTIONS):
            self.assertTrue(p.is_file(), f"fichier livrable absent : {p}")
        taille = NPZ.stat().st_size
        self.assertLess(taille, 1_000_000, "npz trop gros pour être versionné")
        with np.load(NPZ, allow_pickle=False) as z:
            self.assertEqual(len(z.files), 30)
            flottants_poids = 0
            flottants_scalers = 0
            for f in range(5):
                attendus = {
                    f"f{f}_w1": ((64, 384), np.float32),
                    f"f{f}_b1": ((64,), np.float32),
                    f"f{f}_w2": ((14, 64), np.float32),
                    f"f{f}_b2": ((14,), np.float32),
                    f"f{f}_x_mean": ((384,), np.float64),
                    f"f{f}_x_std": ((384,), np.float64),
                }
                for nom, (forme, dtype) in attendus.items():
                    self.assertIn(nom, z.files)
                    arr = z[nom]
                    self.assertEqual(arr.shape, forme, nom)
                    self.assertEqual(arr.dtype, dtype, nom)
                    self.assertTrue(np.all(np.isfinite(arr)), nom)
                    if nom.endswith(("_x_mean", "_x_std")):
                        flottants_scalers += arr.size
                    else:
                        flottants_poids += arr.size
        self.assertEqual(flottants_poids, 5 * 25_550)
        self.assertEqual(flottants_scalers, 5 * 2 * 384)
        self.assertEqual(self.meta["nb_flottants_poids"], flottants_poids)
        self.assertEqual(self.meta["nb_flottants_scalers"], flottants_scalers)
        self.assertEqual(self.meta["npz_taille_octets"], taille)
        self.assertEqual(self.checkpoint["nb_flottants_poids"], flottants_poids)
        self.assertIn("N6.6f/v14", RAPPORT.read_text(encoding="utf-8"))

    def test_meta_schema_sha_scalers_et_folds(self):
        for objet in (self.meta, self.checkpoint):
            texte = json.dumps(objet, ensure_ascii=False, allow_nan=False)
            self.assertIsInstance(json.loads(texte, parse_constant=_rejet_constante), dict)
        self.assertEqual(self.meta["schema"], ser.SCHEMA_META)
        self.assertEqual(self.meta["version"], ser.VERSION)
        self.assertEqual(self.checkpoint["schema"], ser.SCHEMA_CHECKPOINT)
        sha = ser.sha256_fichier(NPZ)
        self.assertEqual(self.meta["sha256"], sha)
        self.assertEqual(self.checkpoint["sha256_npz"], sha)
        hyper = self.meta["hyperparametres"]
        self.assertEqual(hyper["architecture"], "384->64->14")
        self.assertEqual(hyper["entree"], 384)
        self.assertEqual(hyper["cache"], 64)
        self.assertEqual(hyper["sortie"], 14)
        self.assertEqual(hyper["dropout"], 0.2)
        self.assertEqual(hyper["patience"], 20)
        self.assertEqual(hyper["epoques_max"], 300)
        self.assertFalse(hyper["restauration_meilleur_poids"])
        self.assertEqual(self.meta["dispositif"]["folds"], 5)
        self.assertEqual(self.meta["dispositif"]["features"], "Z_mots")
        self.assertEqual(self.meta["dispositif"]["graine"], 0)
        self.assertTrue(self.meta["dispositif"]["cpu_uniquement"])
        self.assertEqual(len(self.meta["par_fold"]), 5)
        with np.load(NPZ, allow_pickle=False) as z:
            for f in range(5):
                sc = self.meta["scalers"]["par_fold"][f"f{f}"]
                self.assertEqual(len(sc["mean"]), 384)
                self.assertEqual(len(sc["std"]), 384)
                self.assertTrue(np.array_equal(np.asarray(sc["mean"]), z[f"f{f}_x_mean"]))
                self.assertTrue(np.array_equal(np.asarray(sc["std"]), z[f"f{f}_x_std"]))
                self.assertTrue(np.all(z[f"f{f}_x_std"] > 0))

    def test_reference_identique_et_statut_non_integre(self):
        agregat = self.meta["metriques"]
        self.assertEqual(ser.comparer_avec_reference(agregat, self.reference), [])
        ref_mlp = self.reference["agregat"]["mlp_torch"]
        self.assertEqual(agregat["mlp_torch"]["mrr_moyen"], ref_mlp["mrr_moyen"])
        self.assertEqual(agregat["mlp_torch"]["mrr_ecart"], ref_mlp["mrr_ecart"])
        self.assertEqual(agregat["mlp_torch"]["mrr_par_fold"], ref_mlp["mrr_par_fold"])
        self.assertEqual(agregat["mlp_torch"]["corr_moyenne"], ref_mlp["corr_moyenne"])
        self.assertEqual(len(agregat["mlp_torch"]["corr_par_fold"]), 5)
        self.assertAlmostEqual(agregat["mlp_torch"]["mrr_moyen"], 0.0209, places=4)
        self.assertAlmostEqual(agregat["lexique"]["mrr_moyen"], 0.0262, places=4)
        self.assertAlmostEqual(agregat["mlp_torch_nul"]["mrr_moyen"], 0.0168, places=4)
        self.assertLess(agregat["mlp_torch"]["mrr_moyen"], agregat["lexique"]["mrr_moyen"])
        self.assertFalse(self.reference["comparaison"]["torch_bat_lexique"])
        for source in (self.meta, self.checkpoint):
            self.assertEqual(source["statut"], "sous_le_lexique_non_integre")
            self.assertTrue(source["sous_lexique"])
            self.assertFalse(source["integre"])
        comp = self.meta["comparaison"]
        self.assertFalse(comp["torch_bat_lexique"])
        self.assertTrue(comp["sous_lexique"])
        self.assertFalse(comp["integre"])
        self.assertTrue(self.meta["reference_json_identique"])
        self.assertTrue(self.checkpoint["reference_json_identique"])

    def test_chargement_et_rechargement_identique(self):
        ckpt = ser.charger_checkpoint(NPZ, META)
        self.assertEqual(ckpt["sha256"], ser.sha256_fichier(NPZ))
        self.assertEqual(ckpt["nb_tenseurs"], 30)
        vus, total = set(), 0
        for f in range(5):
            idx = ckpt["folds"][f]["test_indices"]
            self.assertEqual(len(idx), 400)
            ensemble = set(int(i) for i in idx)
            self.assertEqual(len(ensemble), 400)
            self.assertTrue(vus.isdisjoint(ensemble))
            vus |= ensemble
            total += len(idx)
        self.assertEqual(total, 2000)
        self.assertEqual(vus, set(range(2000)))
        P = ser.inferer_fold(ckpt, 0, np.load(ETATS)["Z_mots"][ckpt["folds"][0]["test_indices"]])
        self.assertEqual(P.shape, (400, 14))
        self.assertTrue(np.all(P >= 0))
        np.testing.assert_allclose(P.sum(1), 1.0, rtol=0, atol=1e-12)
        res = ser.verifier_rechargement(NPZ, META, PREDICTIONS, ETATS)
        self.assertTrue(res["ok"])
        self.assertTrue(res["sha256_verifie"])
        self.assertTrue(res["tenseurs_verifies"])
        self.assertTrue(res["predictions_reproduites"])
        self.assertTrue(res["metriques_reproduites"])
        self.assertEqual(res["paires_verifiees"], 2000)
        self.assertLessEqual(res["max_abs_diff"], ser.TOLERANCE_MAX_ABS)
        self.assertLessEqual(res["moyenne_abs_diff"], ser.TOLERANCE_MOYENNE_ABS)
        self.assertLessEqual(res["max_abs_diff"], 1e-5)
        self.assertLessEqual(res["moyenne_abs_diff"], 1e-6)
        self.assertEqual(res["tolerance"], {"max_abs": 1e-5, "moyenne_abs": 1e-6})
        for i, fold in enumerate(res["folds"]):
            self.assertEqual(fold["mrr"], self.meta["par_fold"][i]["mrr"])
            self.assertEqual(fold["corr"], self.meta["par_fold"][i]["corr"])
            self.assertEqual(fold["n_test"], 400)
        self.assertEqual(res["metriques_recalculees"]["mlp_torch"], self.meta["metriques"]["mlp_torch"])
        self.assertEqual(self.checkpoint["verification"]["max_abs_diff"], res["max_abs_diff"])

    def test_controle_negatif_sha256_altere(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            sha = self.meta["sha256"]
            altere = ("0" if sha[0] != "0" else "1") + sha[1:]
            meta_mod = _meta_copie(self.meta, tmp / "meta.json", altere)
            with self.assertRaises(ser.RefusCheckpoint) as ctx:
                ser.charger_checkpoint(NPZ, meta_mod)
            exc = ctx.exception
            self.assertEqual(exc.code, "sha256_altere")
            self.assertTrue(str(exc).startswith("REFUS[sha256_altere]"))
            self.assertIn("sha256", str(exc))
            # Un octet altéré dans le npz lui-même, meta d'origine -> même refus nommé.
            octets = bytearray(NPZ.read_bytes())
            octets[len(octets) // 2] ^= 0x01
            npz_mod = tmp / "npz-altere.npz"
            npz_mod.write_bytes(bytes(octets))
            with self.assertRaises(ser.RefusCheckpoint) as ctx2:
                ser.charger_checkpoint(npz_mod, META)
            self.assertEqual(ctx2.exception.code, "sha256_altere")

    def test_controle_negatif_tenseur_manquant(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            npz_mod = _npz_copie(NPZ, tmp / "npz-sans-f0_w1.npz", lambda a: a.pop("f0_w1"))
            meta_mod = _meta_copie(self.meta, tmp / "meta.json", ser.sha256_fichier(npz_mod))
            with self.assertRaises(ser.RefusCheckpoint) as ctx:
                ser.charger_checkpoint(npz_mod, meta_mod)
            exc = ctx.exception
            self.assertEqual(exc.code, "tenseur_manquant")
            self.assertTrue(str(exc).startswith("REFUS[tenseur_manquant]"))
            self.assertIn("f0_w1", str(exc))

    def test_controle_negatif_mauvaise_forme(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)

            def tordre(arrays):
                arrays["f1_w2"] = np.zeros((14, 63), dtype=arrays["f1_w2"].dtype)

            npz_mod = _npz_copie(NPZ, tmp / "npz-f1_w2-63.npz", tordre)
            meta_mod = _meta_copie(self.meta, tmp / "meta.json", ser.sha256_fichier(npz_mod))
            with self.assertRaises(ser.RefusCheckpoint) as ctx:
                ser.charger_checkpoint(npz_mod, meta_mod)
            exc = ctx.exception
            self.assertEqual(exc.code, "forme_invalide")
            self.assertTrue(str(exc).startswith("REFUS[forme_invalide]"))
            self.assertIn("f1_w2", str(exc))
            self.assertIn("(14, 64)", str(exc))
            self.assertIn("(14, 63)", str(exc))

    def test_controle_negatif_prediction_divergente(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)

            def perturber(arrays):
                arrays["f0_b2"] = arrays["f0_b2"] + 0.05

            npz_mod = _npz_copie(NPZ, tmp / "npz-b2-plus-005.npz", perturber)
            meta_mod = _meta_copie(self.meta, tmp / "meta.json", ser.sha256_fichier(npz_mod))
            with self.assertRaises(ser.RefusCheckpoint) as ctx:
                ser.verifier_rechargement(npz_mod, meta_mod, PREDICTIONS, ETATS)
            exc = ctx.exception
            self.assertEqual(exc.code, "prediction_divergente")
            self.assertTrue(str(exc).startswith("REFUS[prediction_divergente]"))
            self.assertIn("fold 0", str(exc))

    def test_controles_negatifs_agreges_sans_toucher_aux_originaux(self):
        sha_avant = ser.sha256_fichier(NPZ)
        res = ser.controles_negatifs(NPZ, META, PREDICTIONS, ETATS)
        self.assertEqual(
            set(res),
            {"sha256_altere", "tenseur_manquant", "forme_invalide", "prediction_divergente"},
        )
        for nom, ctrl in res.items():
            self.assertTrue(ctrl["nomme"], nom)
            self.assertEqual(ctrl["refus_obtenu"], ctrl["refus_attendu"], nom)
            self.assertTrue(ctrl["message"].startswith(f"REFUS[{nom}]"), nom)
        self.assertEqual(ser.sha256_fichier(NPZ), sha_avant)
        self.assertEqual(self.checkpoint["controles_negatifs"], res)

    def test_cli_verifier_et_controles_sans_torch(self):
        env = dict(**__import__("os").environ)
        for cmd in ("verifier", "controles"):
            proc = subprocess.run(
                [sys.executable, str(RACINE / "tools/chef_v14_serialiser.py"), cmd],
                cwd=str(RACINE), env=env, capture_output=True, text=True, check=False,
            )
            self.assertEqual(proc.returncode, 0, f"{cmd}: {proc.stderr}")
            obj = json.loads(proc.stdout, parse_constant=_rejet_constante)
            if cmd == "verifier":
                self.assertTrue(obj["ok"])
                self.assertTrue(obj["predictions_reproduites"])
                self.assertEqual(obj["paires_verifiees"], 2000)
            else:
                self.assertEqual(
                    set(obj),
                    {"sha256_altere", "tenseur_manquant", "forme_invalide", "prediction_divergente"},
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
