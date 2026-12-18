"""Tests rapides (<20 s) de A6.2 — routage appris avec le coût de flux.

Tout est borné :
  * fixtures synthétiques pour la formule de flux (aucune constante en dur),
    l'apprentissage linéaire, la permutation des étiquettes, le déterminisme,
    les splits disjoints, les refus nommés et le JSON strict ;
  * un seul appel CLI borné sur le petit modèle local `work/n2h/base-propre.drvm`
    (47 Mo, échantillon 256/128/128 jetons, seq 64, 60 époques, JSON en tmpdir)
    — jamais de lecture des gros GGUF de 137 Go, jamais d'écriture dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import a62_routage_appris as a62  # noqa: E402


def _manifest_synthetique(ne: int, eh: int, d: int, nb: int) -> tuple[dict, dict]:
    """Manifeste minimal avec les seuls tenseurs FFN lus par la formule de flux."""
    tenseurs = []
    for b in range(nb):
        specs = {
            f"blocks.{b}.ffn.gate.weight": (ne * eh, d),
            f"blocks.{b}.ffn.gate.bias": (ne * eh,),
            f"blocks.{b}.ffn.up.weight": (ne * eh, d),
            f"blocks.{b}.ffn.up.bias": (ne * eh,),
            f"blocks.{b}.ffn.down.weight": (d, ne * eh),
            f"blocks.{b}.ffn.down.bias": (d,),
            f"blocks.{b}.ffn.router.weight": (ne, d),
            f"blocks.{b}.ffn.router.bias": (ne,),
        }
        for nom, shape in specs.items():
            n = 4
            for x in shape:
                n *= int(x)
            tenseurs.append({"name": nom, "shape": list(shape), "nbytes": n,
                             "dtype": "f32", "bloc": f"b{b}"})
    manifest = {"tensors": tenseurs}
    cfg = {"n_experts": ne, "n_blocks": nb}
    return manifest, cfg


class TestFluxEtBudget(unittest.TestCase):
    def test_formule_parametree_deux_configs(self) -> None:
        for ne, eh, d, nb in ((4, 3, 5, 2), (8, 2, 7, 3)):
            manifest, cfg = _manifest_synthetique(ne, eh, d, nb)
            par_bloc = a62.octets_experts_par_bloc(manifest, cfg)
            attendu_bloc = (3 * ne * eh * d * 4 + 2 * ne * eh * 4) // ne
            self.assertEqual(par_bloc, [attendu_bloc] * nb)
            # Aucune constante : changer les dimensions change le flux.
            self.assertEqual(a62.flux_par_jeton(par_bloc, 1), attendu_bloc * nb)
            self.assertEqual(a62.flux_par_jeton(par_bloc, 2), 2 * attendu_bloc * nb)
            self.assertEqual(a62.flux_par_jeton(par_bloc, ne), ne * attendu_bloc * nb)
            self.assertNotEqual(a62.flux_par_jeton(par_bloc, 1), 4_658_688)
            partages = a62.octets_partages_par_bloc(manifest, cfg)
            self.assertEqual(partages, [(ne * d * 4 + ne * 4 + d * 4)] * nb)

    def test_budgets_respectes_et_non_respectes(self) -> None:
        self.assertEqual(a62.verifier_budget(1, 1)["statut"], "RESPECTE")
        self.assertEqual(a62.verifier_budget(2, 1)["statut"], "NON_RESPECTE")
        self.assertEqual(a62.verifier_budget(2, 2)["statut"], "RESPECTE")
        self.assertEqual(a62.verifier_budget(8, 2)["statut"], "NON_RESPECTE")
        self.assertEqual(a62.verifier_budget(8, 8)["statut"], "RESPECTE")


class TestPolitiqueApprise(unittest.TestCase):
    def test_apprentissage_lineaire_deterministe_et_permutation(self) -> None:
        g = torch.Generator().manual_seed(3)
        Xtr = torch.randn((300, 12), generator=g)
        Xte = torch.randn((80, 12), generator=g)
        Wv = torch.randn((12, 8), generator=g)
        cibles_tr = torch.softmax(Xtr @ Wv * 2.0, dim=-1)
        vraie_classe = (Xte @ Wv * 2.0).argmax(dim=-1)

        W1, b1 = a62.entrainer_lineaire(Xtr, cibles_tr, 1e-3, 150, 0.1, seed=7)
        W2, b2 = a62.entrainer_lineaire(Xtr, cibles_tr, 1e-3, 150, 0.1, seed=7)
        self.assertEqual(float((W1 - W2).abs().max()), 0.0)
        self.assertEqual(float((b1 - b2).abs().max()), 0.0)
        pred = torch.topk(Xte @ W1 + b1, 1, dim=-1).indices[:, 0]
        acc = float((pred == vraie_classe).float().mean())
        self.assertGreater(acc, 0.7)

        # Contrôle négatif : mêmes features, cibles permutées -> chute.
        perm = torch.randperm(cibles_tr.shape[0], generator=g)
        Wp, bp = a62.entrainer_lineaire(Xtr, cibles_tr[perm], 1e-3, 150, 0.1, seed=7)
        predp = torch.topk(Xte @ Wp + bp, 1, dim=-1).indices[:, 0]
        accp = float((predp == vraie_classe).float().mean())
        self.assertLess(accp, 0.45)
        self.assertGreater(acc - accp, 0.25)

    def test_fidelite_top2(self) -> None:
        oracle = np.array([[0, 1], [2, 3], [4, 5], [6, 7]])
        choix = np.array([[0, 1], [3, 2], [4, 0], [7, 6]])
        f = a62.fidelite(choix, oracle, 2, 8)
        # top-1 : lignes 0 et 2 justes (0->0, 4->4) = 2/4
        self.assertEqual(f["exactitude_top1"], 0.5)
        # recouvrement : 1, 1, 0.5, 1 -> 0.875
        self.assertEqual(f["recouvrement_top2"], 0.875)
        # égalité d'ensemble top-2 : lignes 0, 1 et 3 = 3/4
        self.assertEqual(f["exactitude_ensemble_top2"], 0.75)
        f1 = a62.fidelite(choix[:, :1], oracle, 1, 8)
        self.assertIsNone(f1["exactitude_ensemble_top2"])
        self.assertEqual(f1["exactitude_top1"], 0.5)
        # un seul expert, toujours dans le top-2 oracle -> 1/2 de recouvrement
        self.assertEqual(f1["recouvrement_top2"], 0.5)


class TestSplitsEtRefus(unittest.TestCase):
    def test_splits_disjoints_et_fuite(self) -> None:
        corpus = bytes((i * 37) % 256 for i in range(30_000))
        slices = a62.decouper_slices(corpus, 512, 256, 256, offsets=(0, 10_000, 20_000))
        self.assertEqual(slices["fuite_octets"], 0)
        self.assertEqual(a62.verifier_splits(slices["offsets_octets"]), 0)
        self.assertEqual(len(set(slices["sha256"].values())), 3)
        # Contrôle : deux tranches qui se recouvrent sont détectées.
        self.assertGreater(a62.verifier_splits({"a": [0, 100], "b": [50, 150]}), 0)
        with self.assertRaises(ValueError):
            a62.decouper_slices(corpus, 512, 256, 256, offsets=(0, 100, 200))

    def test_refus_nommes_hors_domaine(self) -> None:
        W = [torch.zeros((225, 8))]
        b = [torch.zeros(8)]
        pol = a62.PolitiqueApprise("etat", W, b, seq=8, ne=8, d_model=224,
                                   octets_train={32}, norme_max_train=10.0,
                                   marge_norme=2.0)
        pos = torch.tensor([0.0])
        bon = a62.features_etat(torch.zeros((1, 224)), pos)
        pol.verifier_entree(bon)  # accepté
        # NaN
        mauvais = bon.clone()
        mauvais[0, 0] = float("nan")
        with self.assertRaises(a62.RefusRouteur) as ctx:
            pol.verifier_entree(mauvais)
        self.assertEqual(ctx.exception.code, "REFUS_NAN")
        # dimension
        with self.assertRaises(a62.RefusRouteur) as ctx:
            pol.verifier_entree(torch.zeros((1, 224)))
        self.assertEqual(ctx.exception.code, "REFUS_DIMENSION")
        # norme hors domaine
        enorme = a62.features_etat(torch.full((1, 224), 1000.0), pos)
        with self.assertRaises(a62.RefusRouteur) as ctx:
            pol.verifier_entree(enorme)
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE_NORME")
        # octet inconnu du train (features surface)
        Ws = [torch.zeros((257, 8))]
        bs = [torch.zeros(8)]
        pols = a62.PolitiqueApprise("surface", Ws, bs, seq=8, ne=8, d_model=224,
                                    octets_train={32}, norme_max_train=10.0)
        ids_inconnu = torch.tensor([33])
        fs = a62.features_surface(ids_inconnu, pos)
        with self.assertRaises(a62.RefusRouteur) as ctx:
            pols.verifier_entree(fs, ids_inconnu)
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE_BYTE_INCONNU")
        pols.verifier_entree(a62.features_surface(torch.tensor([32]), pos),
                             torch.tensor([32]))
        # en évaluation, l'octet inconnu ne lève pas (vecteur one-hot nul)
        ch = pols.choisir(0, torch.zeros((1, 224)), ids_inconnu,
                          torch.zeros((1, 8)), 2)
        self.assertEqual(tuple(ch.shape), (1, 2))


class TestJsonStrict(unittest.TestCase):
    def test_nan_et_inf_rejetes(self) -> None:
        with self.assertRaises(ValueError):
            a62.json_strict({"x": float("nan")})
        with self.assertRaises(ValueError):
            a62.json_strict({"x": [1.0, float("inf")]})
        texte = a62.json_strict({"x": [1.0, 2.5], "ok": True})
        self.assertNotIn("NaN", texte)
        with tempfile.TemporaryDirectory() as td:
            chemin = pathlib.Path(td) / "strict.json"
            a62.ecrire_json_strict(chemin, {"x": 1.0})
            self.assertEqual(json.loads(chemin.read_text())["x"], 1.0)


class TestCliMesure(unittest.TestCase):
    def test_cli_mesure_bornee_tmpdir(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        if not modele.exists():
            self.skipTest("base-propre.drvm absent")
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "a62.json"
            cmd = [
                sys.executable, str(RACINE / "tools/a62_routage_appris.py"),
                "--mesure", "--json", str(out),
                "--n-train", "256", "--n-dev", "64", "--n-test", "64",
                "--seq", "64", "--epochs", "30", "--boot", "20",
            ]
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            texte = out.read_text(encoding="utf-8")
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)
            data = json.loads(texte)
            self.assertEqual(data["schema"], "drave.a6.2-routage-appris")
            self.assertEqual(data["ligne"], "A6.2")
            self.assertEqual(data["controles"]["split"]["fuite_octets"], 0)
            self.assertTrue(data["controles"]["determinisme"]["deterministe"])
            self.assertEqual(data["dispositif"]["corpus"]["fuite_octets"], 0)
            # flux exactement proportionnel à k
            flux = data["dispositif"]["flux"]
            self.assertEqual(flux["flux_top2_par_jeton"], 2 * flux["flux_top1_par_jeton"])
            self.assertEqual(flux["flux_dense_par_jeton"], 8 * flux["flux_top1_par_jeton"])
            # refus nommés présents
            refus = {v["statut"] for v in data["controles"]["refus"].values()}
            self.assertIn("REFUS_NAN", refus)
            self.assertIn("REFUS_DIMENSION", refus)
            self.assertIn("HORS_DOMAINE_NORME", refus)
            # politiques apprises et baselines présents
            res = data["resultats"]
            for nom in ("oracle_top2", "oracle_top1", "appris_etat_top1",
                        "appris_etat_top2", "appris_surface_top1",
                        "random_top1", "majorite_top1", "fixe_top1", "dense"):
                self.assertIn(nom, res)
                self.assertIn("octets_experts_par_jeton", res[nom])
                self.assertIn("perplexite_test", res[nom])
            self.assertEqual(res["dense"]["k_experts_par_jeton_par_bloc"],
                             data["dispositif"]["modele"]["n_experts"])
            self.assertEqual(data["controles"]["budgets"]["budget_1"]["appris_etat_top1"],
                             "RESPECTE")
            self.assertEqual(data["controles"]["budgets"]["budget_1"]["dense"],
                             "NON_RESPECTE")


if __name__ == "__main__":
    unittest.main()
