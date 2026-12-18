"""Tests rapides (<20 s) de A6.2 — flux d'experts quantifié (f16/int8/int2).

Couvre :
  * formule d'octets quantifiés (f16, int8 par tenseur/expert, int2, échelles),
    sur un modèle synthétique paramétré et sur le petit modèle local ;
  * cast f16 et quantification int8/int2 : échelles, erreurs, déterminisme ;
  * copie de modèle : l'original n'est jamais modifié ;
  * refus nommés (schéma, NaN/Inf, divisibilité, axe) et JSON strict ;
  * CLI borné sur le petit modèle local (échantillon réduit, tmpdir).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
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

import a62_flux_quant as fq  # noqa: E402
import a62_routage_appris as a62  # noqa: E402


def _manifest_et_tenseurs(ne: int, eh: int, d: int, nb: int,
                          graine: int = 0) -> tuple[dict, dict[str, torch.Tensor], dict]:
    """Petit manifeste complet (architecture + nbytes) et tenseurs FFN synthétiques."""
    g = torch.Generator().manual_seed(int(graine))
    tenseurs_manifeste = []
    tenseurs: dict[str, torch.Tensor] = {}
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
            n = 1
            for x in shape:
                n *= int(x)
            tenseurs_manifeste.append({
                "name": nom, "shape": list(shape), "nbytes": n * 4,
                "dtype": "f32", "bloc": f"b{b}",
            })
            tenseurs[nom] = torch.randn(tuple(shape), generator=g, dtype=torch.float32)
    arch = {
        "n_blocks": nb, "n_experts": ne, "top_k": min(2, ne),
        "d_model": d, "expert_hidden": eh, "n_heads": 1,
        "window": 8, "kwta": 0.25, "thought_steps": 1, "vocab": 256,
    }
    manifest = {"model": {"architecture": arch}, "tensors": tenseurs_manifeste}
    return manifest, tenseurs, arch


def _modele_synthetique(ne: int = 4, eh: int = 3, d: int = 5, nb: int = 2,
                        graine: int = 0) -> a62.ModeleDRVM:
    manifest, tenseurs, _arch = _manifest_et_tenseurs(ne, eh, d, nb, graine)
    np_tenseurs = {k: v.numpy().astype(np.float32).copy() for k, v in tenseurs.items()}
    return a62.ModeleDRVM(manifest, np_tenseurs, device="cpu")


class TestFormuleOctets(unittest.TestCase):
    def test_octets_tenseur_par_schema(self) -> None:
        # 10 paramètres : f32=40 o, f16=20 o, int8=10 o (+4 o/échelle), int2=3 o emballés
        self.assertEqual(fq.octets_tenseur_quantifie(10, "f32", 0), 40)
        self.assertEqual(fq.octets_tenseur_quantifie(10, "f16", 0), 20)
        self.assertEqual(fq.octets_tenseur_quantifie(10, "int8_par_tenseur", 1), 14)
        self.assertEqual(fq.octets_tenseur_quantifie(10, "int8_par_expert", 4), 10 + 16)
        self.assertEqual(fq.octets_tenseur_quantifie(10, "int2_par_tenseur", 1), 3 + 4)
        # l'échelle n'est comptée que si le schéma en porte une
        self.assertEqual(fq.octets_tenseur_quantifie(10, "f16", 1), 20)
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.octets_tenseur_quantifie(10, "int4_inconnu", 0)
        self.assertEqual(ctx.exception.code, "SCHEME_INCONNU")
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.octets_tenseur_quantifie(-1, "f16", 0)
        self.assertEqual(ctx.exception.code, "PARAMETRES_NEGATIFS")

    def test_flux_quantifie_synthetique(self) -> None:
        ne, eh, d, nb = 4, 3, 5, 2
        m = _modele_synthetique(ne, eh, d, nb)
        params_expert_bloc = m.octets_experts_bloc[0] // 4
        self.assertEqual(fq.parametres_experts_par_bloc(m), [ne * params_expert_bloc] * nb)
        self.assertEqual(params_expert_bloc, 3 * eh * d + 2 * eh)
        # f32 : identique à la formule A6.2
        for k in (1, 2, ne):
            fx = fq.flux_quantifie(m, "f32", k)
            self.assertEqual(fx["octets_experts_par_jeton"],
                             a62.flux_par_jeton(m.octets_experts_bloc, k))
        # f16 = exactement la moitié du f32 (aucune échelle)
        for k in (1, 2):
            f32 = fq.flux_quantifie(m, "f32", k)["octets_experts_par_jeton"]
            f16 = fq.flux_quantifie(m, "f16", k)["octets_experts_par_jeton"]
            self.assertEqual(f16 * 2, f32)
        # int8 par tenseur : données = params_expert_total + nb*5 échelles (k-indép.)
        params_exp_total = nb * params_expert_bloc
        fx1 = fq.flux_quantifie(m, "int8_par_tenseur", 1)
        self.assertEqual(fx1["octets_donnees_par_jeton"], params_exp_total)
        self.assertEqual(fx1["octets_echelles_partagees_par_jeton"], nb * 5 * 4)
        self.assertEqual(fx1["octets_experts_par_jeton"], params_exp_total + nb * 5 * 4)
        fx2 = fq.flux_quantifie(m, "int8_par_tenseur", 2)
        self.assertEqual(fx2["octets_donnees_par_jeton"], 2 * params_exp_total)
        self.assertEqual(fx2["octets_echelles_partagees_par_jeton"], nb * 5 * 4)
        # int8 par expert : échelles × k
        fe1 = fq.flux_quantifie(m, "int8_par_expert", 1)
        fe2 = fq.flux_quantifie(m, "int8_par_expert", 2)
        self.assertEqual(fe1["octets_experts_par_jeton"], fx1["octets_experts_par_jeton"])
        self.assertEqual(fe2["octets_echelles_experts_par_jeton"],
                         2 * fe1["octets_echelles_experts_par_jeton"])
        self.assertGreater(fe2["octets_experts_par_jeton"], fx2["octets_experts_par_jeton"])
        # ordre des coûts : f32 > f16 > int8 > int2
        flux = [fq.flux_quantifie(m, s, 1)["octets_experts_par_jeton"]
                for s in ("f32", "f16", "int8_par_tenseur", "int2_par_tenseur")]
        self.assertEqual(flux, sorted(flux, reverse=True))
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.flux_quantifie(m, "f32", 0)
        self.assertEqual(ctx.exception.code, "K_INVALIDE")

    def test_flux_modele_reel(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        if not modele.exists():
            self.skipTest("base-propre.drvm absent")
        m = a62.ModeleDRVM.charger(modele)
        self.assertEqual(fq.flux_quantifie(m, "f32", 1)["octets_experts_par_jeton"], 4_658_688)
        self.assertEqual(fq.flux_quantifie(m, "f32", 2)["octets_experts_par_jeton"], 9_317_376)
        self.assertEqual(fq.flux_quantifie(m, "f32", 8)["octets_experts_par_jeton"], 37_269_504)
        self.assertEqual(fq.flux_quantifie(m, "f16", 1)["octets_experts_par_jeton"], 2_329_344)
        self.assertEqual(fq.flux_quantifie(m, "int8_par_tenseur", 1)["octets_experts_par_jeton"],
                         1_164_792)
        self.assertEqual(fq.flux_quantifie(m, "int2_par_tenseur", 1)["octets_experts_par_jeton"],
                         291_288)
        # int8 k=1 reste sous ÷8 vs top-2 (échelles) et très loin de ÷10
        self.assertLess(fq.flux_quantifie(m, "int8_par_tenseur", 1)["reduction_flux_vs_top2_f32"],
                        8.0)
        self.assertLess(fq.flux_quantifie(m, "int8_par_tenseur", 1)["reduction_flux_vs_top2_f32"],
                        10.0)
        self.assertGreater(fq.flux_quantifie(m, "int8_par_tenseur", 1)["reduction_flux_vs_dense_f32"],
                           10.0)


class TestQuantificationTenseur(unittest.TestCase):
    def test_f16_cast_borne_et_deterministe(self) -> None:
        t = torch.linspace(-1.0, 1.0, 1000)
        q1, s1 = fq.quantifier_tenseur(t, "f16")
        q2, s2 = fq.quantifier_tenseur(t, "f16")
        self.assertEqual(s1, [])
        self.assertEqual(s2, [])
        self.assertEqual(q1.dtype, torch.float32)
        self.assertEqual(tuple(q1.shape), tuple(t.shape))
        self.assertEqual(float((q1 - q2).abs().max()), 0.0)
        err = float((q1 - t).abs().max())
        self.assertLess(err, 1e-3)
        self.assertGreater(err, 0.0)

    def test_int8_sym_par_tenseur(self) -> None:
        g = torch.Generator().manual_seed(7)
        t = torch.randn(513, generator=g) * 3.5
        q1, s1 = fq.quantifier_tenseur(t, "int8_par_tenseur")
        q2, s2 = fq.quantifier_tenseur(t, "int8_par_tenseur")
        self.assertEqual(len(s1), 1)
        self.assertEqual(s1, s2)
        self.assertEqual(tuple(q1.shape), tuple(t.shape))
        self.assertEqual(q1.dtype, torch.float32)
        self.assertEqual(float((q1 - q2).abs().max()), 0.0)
        mx = float(t.abs().max())
        self.assertAlmostEqual(s1[0], mx / 127.0, places=6)
        self.assertLessEqual(float((q1 - t).abs().max()), s1[0] / 2.0 + 1e-5)
        # niveau quantifié exact : q = round(t / echelle) dans [-127, 127]
        niveaux = torch.round(q1 / s1[0])
        self.assertLessEqual(float(niveaux.abs().max()), 127.0)
        self.assertTrue(torch.allclose(q1, niveaux * s1[0]))
        # zéro : pas de NaN, échelle nulle
        qz, sz = fq.quantifier_tenseur(torch.zeros(4), "int8_par_tenseur")
        self.assertEqual(sz, [0.0])
        self.assertTrue(torch.equal(qz, torch.zeros(4)))

    def test_int8_par_expert_axes_et_erreur(self) -> None:
        ne, eh, d = 4, 3, 5
        m = _modele_synthetique(ne, eh, d, nb=1, graine=11)
        for suffixe in fq.SUFFIXES_EXPERTS:
            nom = f"blocks.0.{suffixe}"
            t = m.t[nom]
            q, echelles = fq.quantifier_tenseur(t, "int8_par_expert", nom=nom, ne=ne)
            self.assertEqual(len(echelles), ne)
            self.assertEqual(tuple(q.shape), tuple(t.shape))
            self.assertTrue(torch.isfinite(q).all())
            axe = fq._axe_expert(nom)
            for i, ch in enumerate(torch.chunk(t, ne, dim=axe)):
                err = float((torch.chunk(q, ne, dim=axe)[i] - ch).abs().max())
                self.assertLessEqual(err, echelles[i] / 2.0 + 1e-5)
        # axe inconnu et division impossible -> refus nommés
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.quantifier_tenseur(torch.randn(4, 4), "int8_par_expert",
                                  nom="blocks.0.ffn.router.weight", ne=2)
        self.assertEqual(ctx.exception.code, "AXE_EXPERT_INCONNU")
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.quantifier_tenseur(torch.randn(4, 5), "int8_par_expert",
                                  nom="blocks.0.ffn.down.weight", ne=2)
        self.assertEqual(ctx.exception.code, "DIVISIBILITE_EXPERT")

    def test_int2_grossier_et_refus(self) -> None:
        g = torch.Generator().manual_seed(3)
        t = torch.randn(400, generator=g)
        q, s = fq.quantifier_tenseur(t, "int2_par_tenseur")
        self.assertEqual(len(s), 1)
        self.assertEqual(len(torch.unique(q)), 3)  # {-max, 0, +max}
        self.assertGreater(float((q - t).abs().max()), 0.1)
        for mauvais in (torch.tensor([float("nan")]), torch.tensor([float("inf")]),
                        torch.tensor([-float("inf")])):
            with self.assertRaises(fq.RefusQuant) as ctx:
                fq.quantifier_tenseur(mauvais, "int8_par_tenseur")
            self.assertEqual(ctx.exception.code, "VALEUR_NON_FINIE")
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.quantifier_tenseur(torch.tensor([]), "f16")
        self.assertEqual(ctx.exception.code, "TENSEUR_VIDE")
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.quantifier_tenseur(t, "int4_inconnu")
        self.assertEqual(ctx.exception.code, "SCHEME_INCONNU")
        # débordement f16 (> 65504)
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.quantifier_tenseur(torch.tensor([1.0e9]), "f16")
        self.assertEqual(ctx.exception.code, "DEBORDEMENT_F16")


class TestModeleCopieDeterminismeJson(unittest.TestCase):
    def test_copie_quantifiee_original_intact(self) -> None:
        m = _modele_synthetique(ne=4, eh=3, d=5, nb=2, graine=5)
        avant = {k: v.detach().clone() for k, v in m.t.items()}
        for schema, n_ech_attendu in (("f16", 0), ("int8_par_tenseur", 10),
                                      ("int8_par_expert", 40),
                                      ("int2_par_tenseur", 10)):
            mq, stats = fq.quantifier_modele(m, schema)
            self.assertIsNot(mq, m)
            self.assertEqual(stats["schema"], schema)
            self.assertEqual(stats["n_tenseurs_experts"], 10)
            self.assertEqual(stats["n_echelles"], n_ech_attendu)
            if schema == "f16":
                self.assertGreater(stats["erreur_abs_max"], 0.0)
                self.assertLess(stats["erreur_rel_max"], 1.0e-2)
            else:
                self.assertGreater(stats["erreur_abs_max"], 0.0)
            for k, orig in avant.items():
                self.assertTrue(torch.equal(m.t[k], orig), f"original modifié : {k}")
            for nom in ("blocks.0.ffn.gate.weight", "blocks.1.ffn.down.weight"):
                self.assertFalse(torch.equal(mq.t[nom], m.t[nom]))
                self.assertEqual(tuple(mq.t[nom].shape), tuple(m.t[nom].shape))
        # déterminisme de la copie quantifiée
        q1, s1 = fq.quantifier_modele(m, "int8_par_tenseur")
        q2, s2 = fq.quantifier_modele(m, "int8_par_tenseur")
        self.assertEqual(s1, s2)
        for nom in m.t:
            self.assertTrue(torch.equal(q1.t[nom], q2.t[nom]))
        # poids aléatoires dégradés : déterministes, originaux intacts
        d1, st1 = fq.degrader_poids_aleatoires(m, seed=9)
        d2, st2 = fq.degrader_poids_aleatoires(m, seed=9)
        self.assertEqual(st1, st2)
        for nom in m.t:
            self.assertTrue(torch.equal(d1.t[nom], d2.t[nom]))
        for k, orig in avant.items():
            self.assertTrue(torch.equal(m.t[k], orig))

    def test_determinisme_entrainement_lineaire(self) -> None:
        g = torch.Generator().manual_seed(13)
        X = torch.randn(120, 8, generator=g)
        C = torch.softmax(torch.randn(120, 4, generator=g), dim=-1)
        W1, b1 = a62.entrainer_lineaire(X, C, 1e-3, 25, 0.05, seed=17)
        W2, b2 = a62.entrainer_lineaire(X, C, 1e-3, 25, 0.05, seed=17)
        self.assertEqual(float((W1 - W2).abs().max()), 0.0)
        self.assertEqual(float((b1 - b2).abs().max()), 0.0)

    def test_json_strict_et_refus(self) -> None:
        with self.assertRaises(ValueError):
            a62.json_strict({"x": float("nan")})
        with self.assertRaises(ValueError):
            a62.json_strict({"x": [float("inf")]})
        texte = a62.json_strict({"ok": True, "x": 1.25})
        self.assertNotIn("NaN", texte)
        self.assertNotIn("Infinity", texte)
        self.assertEqual(json.loads(texte)["x"], 1.25)
        with tempfile.TemporaryDirectory() as td:
            chem = pathlib.Path(td) / "strict.json"
            a62.ecrire_json_strict(chem, {"x": 1.0})
            self.assertEqual(json.loads(chem.read_text(encoding="utf-8"))["x"], 1.0)


class TestCliMesure(unittest.TestCase):
    def test_cli_mesure_bornee_tmpdir(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        if not modele.exists():
            self.skipTest("base-propre.drvm absent")
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "a62_flux_quant.json"
            cmd = [
                sys.executable, str(RACINE / "tools/a62_flux_quant.py"),
                "--mesure", "--json", str(out),
                "--n-train", "128", "--n-dev", "64", "--n-test", "64",
                "--seq", "64", "--epochs", "20", "--boot", "20",
            ]
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=40)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            texte = out.read_text(encoding="utf-8")
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)
            data = json.loads(texte)
            self.assertEqual(data["schema"], "drave.a6.2-flux-quant")
            self.assertEqual(data["ligne"], "A6.2")
            self.assertEqual(data["controles"]["split"]["fuite_octets"], 0)
            self.assertTrue(data["controles"]["determinisme"]["deterministe"])
            self.assertTrue(data["controles"]["modele_original_intact"])
            self.assertTrue(data["controles"]["reference_f32"]["calcule_sur_taille_reduite"])
            self.assertFalse(data["controles"]["reference_f32"]["f32_reference_reproduite"])
            self.assertTrue(data["controles"]["json_strict"]["nan_rejete"])
            self.assertTrue(data["controles"]["json_strict"]["inf_rejete"])
            self.assertIn("REFUS_NAN", {v["statut"] for v in data["controles"]["refus"].values()})
            self.assertIn("SCHEME_INCONNU", {v["statut"] for v in data["controles"]["refus"].values()})
            v = data["verdict"]
            self.assertEqual(v["meilleur_regime_qualite_egale"],
                             "int8_par_tenseur_appris_top1")
            # cohérence des portes ÷10
            self.assertEqual(v["porte_div10_atteinte_vs_top2_f32"],
                             v["meilleur_reduction_vs_top2_f32"] >= 10.0)
            self.assertEqual(v["porte_div10_atteinte_vs_dense_f32"],
                             v["meilleur_reduction_vs_dense_f32"] >= 10.0)
            # flux quantifiés toujours strictement inférieurs au f32 à k égal
            res = data["resultats"]
            self.assertLess(res["f16_appris_top1"]["octets_experts_par_jeton"],
                            res["controle_f32_appris_top1"]["octets_experts_par_jeton"])
            self.assertLess(res["int8_par_tenseur_appris_top1"]["octets_experts_par_jeton"],
                            res["f16_appris_top1"]["octets_experts_par_jeton"])
            self.assertIsNotNone(res["int2_par_tenseur_appris_top1"]["perplexite_test"])
            self.assertIsNotNone(res["poids_aleatoires_appris_top1"]["perplexite_test"])


if __name__ == "__main__":
    unittest.main()
