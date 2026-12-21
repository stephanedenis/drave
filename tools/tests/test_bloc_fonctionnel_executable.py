"""Tests d'intégration du premier profil exécutable P0 (Rust + CLI)."""
from __future__ import annotations

import json
import os
import struct
import tempfile
import unittest
from pathlib import Path

from tools import drvm
from tools.bloc_fonctionnel_exec import (
    BINAIRE, SOURCE_MLP, ab_reel, charger_mlp_reel, ecrire_drvm_executable,
    ecrire_drvm_reel, executer_reference, lancer,
)
from tools.bloc_fonctionnel_modele import comparer_modele_complet

RACINE = Path(__file__).resolve().parents[2]


def _petit() -> list[dict]:
    return [
        {"nom": "h0", "activation": "relu",
         "poids": [[2.0, -1.0], [0.5, 1.0]], "biais": [0.0, 0.25]},
        {"nom": "h1", "activation": "identite",
         "poids": [[1.5, 2.0], [-1.0, 0.5]], "biais": [0.1, -0.2]},
    ]


@unittest.skipUnless(BINAIRE.exists() and os.access(BINAIRE, os.X_OK),
                     "binaire Rust absent (cargo build --release requis)")
class TestBlocFonctionnelExecutable(unittest.TestCase):
    def test_petit_bloc_execute_trace_rejoue_et_refuse_interne(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            modele = td / "petit.drvm"
            fixture = ecrire_drvm_executable(modele, _petit())
            self.assertEqual(fixture["bloc"], "b0")
            with drvm.read_drvm(modele) as d:
                self.assertEqual(d.manifest["graph"]["blocks"][0]["bloc_fonctionnel"]["profil_actif"],
                                 "matriciel")
            entree = [0.5, -1.0]
            ref = executer_reference(_petit(), entree)
            trace = td / "surface.drvf"
            rc, out, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0",
                "--entree", ",".join(repr(v) for v in entree), "--trace", str(trace)])
            self.assertEqual(rc, 0, err)
            res = json.loads(out)
            self.assertEqual(res["profil"], "matriciel")
            self.assertEqual(res["schema"], "drave.bloc-fonctionnel-execution")
            for a, b in zip(res["sortie"], ref):
                # les poids sont stockés en f32 dans DRVM, la référence est f64
                self.assertLessEqual(abs(a - b), 1e-6)
            self.assertEqual(res["trace_version"] if "trace_version" in res else 4, 4)
            brut = trace.read_bytes()
            self.assertEqual(brut[:4], b"DRVF")
            self.assertEqual(struct.unpack("<H", brut[4:6])[0], 4)
            self.assertEqual(res["tolerance"], 1e-4)

            trace2 = td / "surface2.drvf"
            rc, out2, err2 = lancer(BINAIRE, [
                "--drvm-bloc-rejouer", str(modele), "b0", str(trace),
                "--trace-sortie", str(trace2)])
            self.assertEqual(rc, 0, err2)
            rep = json.loads(out2)
            self.assertLessEqual(rep["ecart_max"], 1e-9)
            self.assertTrue(rep["trace_sha256_identique"])
            self.assertEqual(trace.read_bytes(), trace2.read_bytes())

            rc, _, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0",
                "--entree", "0.5,-1.0", "--couche", "h0"])
            self.assertEqual(rc, 3)
            self.assertIn("couche non exposée", err)

            rc, _, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0",
                "--entree", "0.5,-1.0", "--couche", "inconnue"])
            self.assertEqual(rc, 3)
            self.assertIn("couche non exposée", err)

            rc, _, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0", "--entree", "0.5"])
            self.assertEqual(rc, 3)
            self.assertIn("dimension d'entrée invalide", err)

    def test_profil_natif_et_refus_inconnu_entree_non_finie(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            modele = td / "natif.drvm"
            ecrire_drvm_executable(modele, _petit(), profil="natif")
            ref = executer_reference(_petit(), [0.5, -1.0])
            trace = td / "natif.drvf"
            rc, out, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0", "--entree", "0.5,-1.0",
                "--trace", str(trace)])
            self.assertEqual(rc, 0, err)
            res = json.loads(out)
            self.assertEqual(res["profil"], "natif")
            for a, b in zip(res["sortie"], ref):
                self.assertLessEqual(abs(a - b), 1e-6)
            rc, out2, err2 = lancer(BINAIRE, [
                "--drvm-bloc-rejouer", str(modele), "b0", str(trace),
                "--profil", "natif", "--trace-sortie", str(td / "natif2.drvf")])
            self.assertEqual(rc, 0, err2)
            rep = json.loads(out2)
            self.assertEqual(rep["profil"], "natif")
            self.assertTrue(rep["trace_sha256_identique"])
            modele2 = td / "ok.drvm"
            ecrire_drvm_executable(modele2, _petit())
            rc, out_mat, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele2), "b0", "--entree", "0.5,-1.0"])
            self.assertEqual(rc, 0, err)
            rc, out_nat, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele2), "b0", "--profil", "natif",
                "--entree", "0.5,-1.0"])
            self.assertEqual(rc, 0, err)
            self.assertEqual(json.loads(out_mat)["sortie"], json.loads(out_nat)["sortie"])
            rc, _, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele2), "b0", "--profil", "inconnu",
                "--entree", "0.5,-1.0"])
            self.assertEqual(rc, 3)
            self.assertIn("profil inconnu", err)
            rc, _, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele2), "b0", "--entree", "nan,1"])
            self.assertEqual(rc, 3)
            self.assertIn("entrée non finie", err)

    @unittest.skipUnless(SOURCE_MLP.exists(), "DRVM réel base-propre absent")
    def test_ab_reel_224_2304_224(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            modele = td / "reel.drvm"
            fixture = ecrire_drvm_reel(modele)
            self.assertEqual(fixture["dimensions"], [224, 2304, 224])
            mlp = charger_mlp_reel()
            entree = [((i % 17) - 8) / 20.0 for i in range(224)]
            ref = executer_reference(mlp["couches"], entree)
            trace = td / "reel.drvf"
            rc, out, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0",
                "--entree", ",".join(repr(v) for v in entree), "--trace", str(trace)])
            self.assertEqual(rc, 0, err)
            res = json.loads(out)
            sortie = res["sortie"]
            ecart = max(abs(a - b) for a, b in zip(ref, sortie))
            self.assertLessEqual(ecart, 1e-9)
            rc, out2, err2 = lancer(BINAIRE, [
                "--drvm-bloc-rejouer", str(modele), "b0", str(trace),
                "--trace-sortie", str(td / "reel2.drvf")])
            self.assertEqual(rc, 0, err2)
            rep = json.loads(out2)
            self.assertTrue(rep["trace_sha256_identique"])
            self.assertLessEqual(rep["ecart_max"], 1e-9)
            rc, _, err = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0",
                "--entree", ",".join(repr(v) for v in entree), "--couche", "ffn_up"])
            self.assertEqual(rc, 3)
            self.assertIn("couche non exposée", err)

    @unittest.skipUnless(SOURCE_MLP.exists(), "DRVM réel base-propre absent")
    def test_integration_modele_complet_native_open(self):
        with tempfile.TemporaryDirectory(prefix="bf-modele-") as td:
            r = comparer_modele_complet(sortie=Path(td) / "variante.drvm")
            self.assertTrue(r["ok"], r)
            self.assertEqual(r["logits_n"], 256)
            self.assertEqual(r["dimensions_ffn"], [224, 2304, 224])
            self.assertLessEqual(r["ecart_variante_rust_python_max"],
                                 max(1e-3, r["ecart_base_rust_python_max"] * 2 + 1e-5))
            self.assertGreater(r["ecart_variante_vs_base_rust_max"], 0.0)
            for b in ("bf.b0.ffn_up.weight", "bf.b0.ffn_up.bias",
                      "bf.b0.ffn_down.weight", "bf.b0.ffn_down.bias"):
                self.assertIn(b, r["tenseurs_ajoutes"])

    @unittest.skipUnless(SOURCE_MLP.exists(), "DRVM réel base-propre absent")
    def test_outil_ab_reel_rapport(self):
        r = ab_reel()
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["dimensions"], [224, 2304, 224])
        self.assertLessEqual(r["ecart_max_rust_vs_python"], r["tolerance"])
        self.assertTrue(r["trace_sha256_identique"])
        self.assertEqual(r["trace_version"], 4)
        self.assertEqual(r["refus_couche_interne"]["code"], 3)
        self.assertTrue(r["refus_couche_interne"]["nomme"])
        self.assertLessEqual(r["profil_natif"]["ecart_max_rust_vs_python"], r["tolerance"])
        self.assertTrue(r["profil_natif"]["trace_sha256_identique"])
        self.assertTrue(r["profil_natif"]["sha_identique_au_matriciel"])
        json.dumps(r, allow_nan=False)


if __name__ == "__main__":
    unittest.main()
