#!/usr/bin/env python3
"""Tests T-2 — forward DRVM torch, parité numpy, features étendues, fine-tuning et refus."""
from __future__ import annotations

import pathlib
import tempfile
import unittest

import numpy as np

from tools.drvm import TensorSpec, write_drvm
from tools.interactions import tete_drvm_torch as T
from tools.interactions.commun import Refus

RACINE = pathlib.Path(__file__).resolve().parents[3]
DRVM_REEL = RACINE / "work/n2h/base-propre.drvm"


def _mini_drvm(chemin: pathlib.Path, d_model: int = 16) -> tuple[dict, dict]:
    cfg = {
        "d_model": d_model, "n_blocks": 2, "n_heads": 2, "window": 32,
        "n_experts": 2, "top_k": 1, "expert_hidden": 24, "thought_steps": 1,
        "kwta": 0.5, "vocab": 256, "early_blocks": [], "kind": "drave-n0-mini",
    }
    rng = np.random.default_rng(42)
    specs: list[TensorSpec] = []

    def add(name, shape, bloc):
        arr = (rng.normal(0, 0.08, size=shape)).astype("<f4")
        specs.append(TensorSpec(name=name, data=arr.tobytes(), shape=shape,
                                bloc=bloc, dtype="f32"))

    add("embed.weight", (256, d_model), "input")
    add("pos.weight", (64, d_model), "input")
    for i, bloc in ((0, "b0"), (1, "b1")):
        p = f"blocks.{i}"
        add(p + ".ln1.weight", (d_model,), bloc)
        add(p + ".ln1.bias", (d_model,), bloc)
        add(p + ".qkv.weight", (3 * d_model, d_model), bloc)
        add(p + ".qkv.bias", (3 * d_model,), bloc)
        add(p + ".out.weight", (d_model, d_model), bloc)
        add(p + ".out.bias", (d_model,), bloc)
        add(p + ".ln2.weight", (d_model,), bloc)
        add(p + ".ln2.bias", (d_model,), bloc)
        add(p + ".ffn.router.weight", (cfg["n_experts"], d_model), bloc)
        add(p + ".ffn.router.bias", (cfg["n_experts"],), bloc)
        neh = cfg["n_experts"] * cfg["expert_hidden"]
        add(p + ".ffn.gate.weight", (neh, d_model), bloc)
        add(p + ".ffn.gate.bias", (neh,), bloc)
        add(p + ".ffn.up.weight", (neh, d_model), bloc)
        add(p + ".ffn.up.bias", (neh,), bloc)
        add(p + ".ffn.down.weight", (d_model, neh), bloc)
        add(p + ".ffn.down.bias", (d_model,), bloc)
    add("bridge.weight", (d_model, d_model), "bridge")
    add("bridge.bias", (d_model,), "bridge")
    add("thought.weight", (d_model, d_model), "thought")
    add("thought.bias", (d_model,), "thought")
    add("thought_in.weight", (d_model, d_model), "thought")
    add("thought_in.bias", (d_model,), "thought")
    add("head_byte.weight", (256, d_model), "output")
    add("head_byte.bias", (256,), "output")
    manifest = {
        "format": "DRVM", "version": 0,
        "model": {"name": "mini-t2", "architecture": cfg, "parametres": 0,
                  "tokenizer": {"kind": "bytes", "vocab": 256}},
        "graph": {
            "blocks": [
                {"id": "input", "kind": "input", "inputs": [], "outputs": ["x"]},
                {"id": "b0", "kind": "local_mixer", "inputs": ["x"], "outputs": ["x"],
                 "impl": "defaut"},
                {"id": "b1", "kind": "local_mixer", "inputs": ["x"], "outputs": ["x"],
                 "impl": "defaut"},
                {"id": "bridge", "kind": "bridge", "inputs": ["x"], "outputs": ["x"]},
                {"id": "thought", "kind": "thought", "inputs": ["x"], "outputs": ["x"]},
                {"id": "output", "kind": "output", "inputs": ["x"], "outputs": ["y"]},
            ],
            "regions": [], "routes": [], "heads": ["output"],
            "thought": {"steps": cfg["thought_steps"]}, "bridge": "bridge",
        },
        "execution": {"activation": "relu", "placement": "cpu"},
        "tensors": [],
    }
    write_drvm(chemin, manifest, specs)
    return cfg, manifest


@unittest.skipUnless(T.TORCH_DISPONIBLE, "torch absent")
class TestTeteDrvmTorch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.chemin = pathlib.Path(cls.tmp.name) / "mini.drvm"
        cls.cfg, _ = _mini_drvm(cls.chemin)
        cls.tenseurs_np, cls.cfg_lu, _ = T.charger_numpy(str(cls.chemin))
        cls.modele = T.ModeleDRVMTorch.charger(cls.chemin, "cpu")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_parite_torch_numpy_mini(self):
        r = T.parite(self.modele, self.tenseurs_np, self.cfg_lu,
                     ["Bonjour", "la pensee DRVM en torch"])
        self.assertTrue(r["parite_ok"], r)
        self.assertLess(r["ecart_max_logits"], 1e-4)
        self.assertEqual(r["device"], "cpu")
        for d in r["detail"]:
            self.assertTrue(d["argmax_dernier_identique"])

    def test_features_forme_determinisme_troncature_cache(self):
        prof, top5 = self.modele.features_et_top5("un texte de test", fenetre=32)
        self.assertEqual(prof.shape, (len(T.STAGES) * len(T.POOLINGS) * 16,))
        self.assertEqual(top5.shape, (11,))
        prof2, top5_2 = self.modele.features_et_top5("un texte de test", fenetre=32)
        np.testing.assert_array_equal(prof, prof2)
        np.testing.assert_array_equal(top5, top5_2)
        # troncature fenêtre : au-delà de 32 octets, mêmes features que le préfixe
        long_texte = "A" * 20 + "B" * 40 + "C" * 10
        p_long, t_long = self.modele.features_et_top5(long_texte, fenetre=32)
        p_court, t_court = self.modele.features_et_top5(long_texte[:32], fenetre=32)
        np.testing.assert_array_equal(p_long, p_court)
        np.testing.assert_array_equal(t_long, t_court)
        # cache mémoire : un second appel n'incrémente pas le forward
        ex = T.ExtracteurCache(self.modele, fenetre=32)
        a, _ = ex.obtenir("texte en cache")
        b, _ = ex.obtenir("texte en cache")
        np.testing.assert_array_equal(a, b)
        self.assertEqual(ex.appels, 1)
        self.assertEqual(ex.hits, 1)

    def test_features_etendues_formes_determinisme(self):
        d = self.modele.features_etendues("un texte de test", fenetre=32)
        n = len("un texte de test")
        self.assertEqual(d["profond"].shape, (len(T.STAGES) * len(T.POOLINGS) * 16,))
        self.assertEqual(d["moyen"].shape, (len(T.STAGES) * 16,))
        self.assertEqual(d["top5"].shape, (11,))
        self.assertEqual(d["logits_stats"].shape, (7,))  # mini sans têtes précoces
        self.assertEqual(d["early_prob"].size, 0)
        self.assertEqual(d["byte_hist"].shape, (256,))
        self.assertEqual(d["h0"].shape, (n, 16))
        self.assertEqual(d["n_early"], 0)
        self.assertAlmostEqual(float(d["byte_hist"].sum()), 1.0, places=5)
        d2 = self.modele.features_etendues("un texte de test", fenetre=32)
        for cle in ("profond", "moyen", "top5", "logits_stats", "early_prob",
                    "byte_hist", "h0"):
            np.testing.assert_array_equal(d[cle], d2[cle])
        # l'historique features_et_top5 reste identique à features_etendues
        prof, top5 = self.modele.features_et_top5("un texte de test", fenetre=32)
        np.testing.assert_array_equal(prof, d["profond"])
        np.testing.assert_array_equal(top5, d["top5"])

    def test_finetune_pensee_apprend_et_refus(self):
        rng = np.random.default_rng(11)
        n_classes, dim = 3, 16
        centres = rng.normal(0, 1.5, size=(n_classes, dim)).astype(np.float32)
        labels = np.array([i % n_classes for i in range(60)])
        H = []
        L = []
        for i in range(60):
            l = 8 + (i % 5)
            h = centres[labels[i]][None, :] + rng.normal(0, 0.3, size=(l, dim))
            H.append(h.astype(np.float32))
            L.append(l)
        tr, dv, te = slice(0, 36), slice(36, 48), slice(48, 60)
        # non entraînée -> refus nommé
        vierge = T.TetePenseeFineTune(self.modele, n_classes, seed=0)
        with self.assertRaises(Refus) as ctx:
            vierge.predict(H[te], L[te])
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
        tete = T.TetePenseeFineTune(
            self.modele, n_classes, seed=0, lr=0.05, weight_decay=0.01,
            epochs=120, patience=20).fit(
                H[tr], L[tr], labels[tr], H[dv], L[dv], labels[dv])
        acc_te = T._exactitude(tete.predict(H[te], L[te]), list(labels[te]))
        self.assertGreaterEqual(acc_te, 0.7)
        self.assertGreater(tete.n_params_entraines, 0)
        # déterminisme du fine-tuning (même seed)
        tete2 = T.TetePenseeFineTune(
            self.modele, n_classes, seed=0, lr=0.05, weight_decay=0.01,
            epochs=120, patience=20).fit(
                H[tr], L[tr], labels[tr], H[dv], L[dv], labels[dv])
        self.assertEqual(tete.predict(H[te], L[te]), tete2.predict(H[te], L[te]))
        # étiquettes permutées -> chute
        perm = rng.permutation(len(labels[tr]))
        tete_p = T.TetePenseeFineTune(
            self.modele, n_classes, seed=0, lr=0.05, weight_decay=0.01,
            epochs=120, patience=20).fit(
                H[tr], L[tr], labels[tr][perm], H[dv], L[dv], labels[dv])
        acc_p = T._exactitude(tete_p.predict(H[te], L[te]), list(labels[te]))
        self.assertLess(acc_p, 0.7)

    def test_ecrire_json_strict_rejette_nan_et_inf(self):
        for mauvais in (float("nan"), float("inf"), -float("inf")):
            chemin = pathlib.Path(self.tmp.name) / "mauvais.json"
            with self.assertRaises(ValueError):
                T._ecrire_json_strict(chemin, {"x": mauvais})
            self.assertFalse(chemin.exists())

    def test_tete_torch_apprend_et_negatif(self):
        rng = np.random.default_rng(7)
        n_classes, dim = 3, 12
        centres = rng.normal(0, 2.0, size=(n_classes, dim)).astype(np.float32)
        labels = np.array([i % n_classes for i in range(90)])
        X = centres[labels] + rng.normal(0, 0.2, size=(90, dim)).astype(np.float32)
        tr, dev, te = slice(0, 54), slice(54, 72), slice(72, 90)
        Ztr, Zdev, Zte = T._standardiser(X[tr], X[dev], X[te])
        tete = T.TeteTorch(dim, n_classes, type_="mlp", seed=0, epochs=120).fit(
            Ztr, labels[tr], Zdev, labels[dev])
        acc_te = T._exactitude(tete.predict(Zte), list(labels[te]))
        self.assertGreaterEqual(acc_te, 0.8)
        lin = T.TeteTorch(dim, n_classes, type_="lineaire", seed=0, epochs=120).fit(
            Ztr, labels[tr], Zdev, labels[dev])
        self.assertGreaterEqual(T._exactitude(lin.predict(Zte), list(labels[te])), 0.8)
        # contrôle : étiquettes permutées -> chute vers le hasard
        perm = rng.permutation(len(labels[tr]))
        tete_perm = T.TeteTorch(dim, n_classes, type_="mlp", seed=0, epochs=120).fit(
            Ztr, labels[tr][perm], Zdev, labels[dev])
        acc_perm = T._exactitude(tete_perm.predict(Zte), list(labels[te]))
        self.assertLess(acc_perm, 0.7)

    def test_refus_port_non_entraine_et_hors_domaine(self):
        ex = T.ExtracteurCache(self.modele)
        port = T.PortTeteDRVM(["classe-a", "classe-b"], ex, type_="lineaire", seed=0)
        with self.assertRaises(Refus) as ctx:
            port.predire("texte")
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
        exemples = [("alpha texte", "classe-a"), ("beta phrase", "classe-b"),
                    ("gamma encore", "classe-a"), ("delta fin", "classe-b")]
        port.entrainer(exemples)
        self.assertIn(port.predire("alpha texte"), ["classe-a", "classe-b"])
        with self.assertRaises(Refus) as ctx2:
            port.predire("alpha texte", classes=["classe-a", "hors-classe"])
        self.assertEqual(ctx2.exception.code, "HORS_DOMAINE")

    def test_port_ecrit_aucun_rapport_par_les_tests(self):
        # écriture JSON strict uniquement dans tmpdir, jamais dans reports/
        chemin = pathlib.Path(self.tmp.name) / "sortie.json"
        T._ecrire_json_strict(chemin, {"ok": True, "valeur": 1.5})
        self.assertTrue(chemin.is_file())
        self.assertTrue(chemin.resolve().is_relative_to(pathlib.Path(self.tmp.name).resolve()))


@unittest.skipUnless(T.TORCH_DISPONIBLE and DRVM_REEL.is_file(),
                     "DRVM réel ou torch absent")
class TestTeteDrvmTorchReel(unittest.TestCase):
    def test_parite_reel_cpu(self):
        modele = T.ModeleDRVMTorch.charger(DRVM_REEL, "cpu")
        tenseurs, cfg, _ = T.charger_numpy(str(DRVM_REEL))
        r = T.parite(modele, tenseurs, cfg, ["La France est un pays"])
        self.assertTrue(r["parite_ok"], r)
        self.assertLessEqual(r["ecart_max_logits"], T.TOLERANCE_F32)


if __name__ == "__main__":
    unittest.main()
