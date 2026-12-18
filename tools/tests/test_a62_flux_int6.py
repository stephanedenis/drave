"""Tests rapides (<20 s) de A6.2 — flux d'experts quantifié par groupes int6/int4.

Couvre :
  * formule d'octets groupée (données + échelles f32 par groupe) sur modèle
    synthétique et sur le petit modèle local ;
  * quantification/déquantification déterministe par groupes (int6 G=16/32/64,
    int4 G=32, int2 G=32), groupes partiels, zéros, erreur bornée ;
  * copie de modèle : original intact bit-à-bit, nombre d'échelles cohérent ;
  * refus nommés (bits/G invalides, NaN/Inf, vide, divisibilité, axe) et JSON strict ;
  * CLI borné sur le petit modèle local (taille réduite, tmpdir).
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
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import tools.a62_flux_int6 as f6  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402


def _modele_synthetique(ne: int = 4, eh: int = 3, d: int = 5, nb: int = 2,
                        graine: int = 0) -> a62.ModeleDRVM:
    g = torch.Generator().manual_seed(int(graine))
    tenseurs_manifeste = []
    tenseurs: dict[str, np.ndarray] = {}
    for b in range(nb):
        specs = {
            f"blocks.{b}.ffn.gate.weight": (ne * eh, d),
            f"blocks.{b}.ffn.gate.bias": (ne * eh,),
            f"blocks.{b}.ffn.up.weight": (ne * eh, d),
            f"blocks.{b}.ffn.up.bias": (ne * eh,),
            f"blocks.{b}.ffn.down.weight": (d, ne * eh),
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
            tenseurs[nom] = torch.randn(tuple(shape), generator=g,
                                        dtype=torch.float32).numpy().astype(np.float32).copy()
    arch = {
        "n_blocks": nb, "n_experts": ne, "top_k": min(2, ne),
        "d_model": d, "expert_hidden": eh, "n_heads": 1,
        "window": 8, "kwta": 0.25, "thought_steps": 1, "vocab": 256,
    }
    manifest = {"model": {"architecture": arch}, "tensors": tenseurs_manifeste}
    return a62.ModeleDRVM(manifest, tenseurs, device="cpu")


def _modele_reel():
    chemin = RACINE / "work/n2h/base-propre.drvm"
    if not chemin.exists():
        return None
    return a62.ModeleDRVM.charger(chemin, device="cpu", verifier=False)


class TestFormuleOctets(unittest.TestCase):
    def test_octets_groupes_tenseur_expert(self) -> None:
        # gate.bias d'un expert : 288 paramètres, int6, G=64 -> 5 groupes (dernier partiel)
        info = f6.octets_groupes_tenseur_expert(288, 6, 64)
        self.assertEqual(info["donnees"], 216)       # ceil(288*6/8)
        self.assertEqual(info["n_echelles"], 5)      # ceil(288/64)
        self.assertEqual(info["echelles"], 20)       # 5 * 4 o
        self.assertEqual(info["total"], 236)
        # gate.weight d'un expert : 64512 paramètres
        info = f6.octets_groupes_tenseur_expert(64512, 6, 64)
        self.assertEqual(info["donnees"], 48384)
        self.assertEqual(info["n_echelles"], 1008)
        self.assertEqual(info["echelles"], 4032)
        self.assertEqual(info["total"], 52416)
        # int4 G=32
        info = f6.octets_groupes_tenseur_expert(64512, 4, 32)
        self.assertEqual(info["donnees"], 32256)
        self.assertEqual(info["n_echelles"], 2016)
        self.assertEqual(info["echelles"], 8064)
        # petits cas : groupe partiel, données compactées, zéro
        self.assertEqual(f6.octets_groupes_tenseur_expert(1, 2, 16)["total"], 1 + 4)
        self.assertEqual(f6.octets_groupes_tenseur_expert(0, 6, 32)["total"], 0)
        # refus nommés de la formule
        for mauvais in (5, 0, 3, True, "6", 6.0):
            with self.assertRaises(f6.RefusQuant) as ctx:
                f6.octets_groupes_tenseur_expert(16, mauvais, 32)
            self.assertEqual(ctx.exception.code, "BITS_INVALIDE")
        for mauvais in (0, -16, 24, 1.5, True, "32"):
            with self.assertRaises(f6.RefusQuant) as ctx:
                f6.octets_groupes_tenseur_expert(16, 6, mauvais)
            self.assertEqual(ctx.exception.code, "GROUPE_INVALIDE")
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.octets_groupes_tenseur_expert(-1, 6, 32)
        self.assertEqual(ctx.exception.code, "PARAMETRES_INVALIDES")

    def test_flux_groupe_synthetique(self) -> None:
        # 51 params/expert/bloc : int6 G=32 -> 5 groupes (20 o) + données par tenseur 42 o
        m = _modele_synthetique(ne=4, eh=3, d=5, nb=2, graine=1)
        fx = f6.flux_groupe(m, 6, 32, 1)
        self.assertEqual(fx["parametres_experts_par_bloc"], [51, 51])
        self.assertEqual(fx["n_echelles_par_expert_par_bloc"], [5, 5])
        self.assertEqual(fx["octets_donnees_par_expert_par_bloc"], [42, 42])
        self.assertEqual(fx["octets_echelles_par_expert_par_bloc"], [20, 20])
        self.assertEqual(fx["octets_experts_par_jeton"], 2 * (42 + 20))
        # variante agrégée : pool de 51 params par expert/bloc -> ceil(306/8)=39 o + 2*4 o
        self.assertEqual(fx["formule_agregee"]["octets_experts_par_jeton"], 2 * (39 + 8))
        # k=2 double données et échelles par expert
        fx2 = f6.flux_groupe(m, 6, 32, 2)
        self.assertEqual(fx2["octets_experts_par_jeton"], 2 * fx["octets_experts_par_jeton"])
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.flux_groupe(m, 6, 32, 0)
        self.assertEqual(ctx.exception.code, "K_INVALIDE")

    def test_flux_groupe_modele_reel(self) -> None:
        m = _modele_reel()
        if m is None:
            self.skipTest("base-propre.drvm absent")
        attendus = {
            (6, 16): 1_164_672,
            (6, 32): 1_019_088,
            (6, 64): 946_320,
            (4, 32): 727_920,
            (2, 32): 436_752,
        }
        for (bits, G), flux_attendu in attendus.items():
            fx = f6.flux_groupe(m, bits, G, 1)
            self.assertEqual(fx["octets_experts_par_jeton"], flux_attendu)
            self.assertEqual(fx["reference_top2_f32_par_jeton"], 9_317_376)
            self.assertEqual(fx["reference_dense_f32_par_jeton"], 37_269_504)
            self.assertEqual(fx["reduction_flux_vs_top2_f32"],
                             round(9_317_376 / flux_attendu, 4))
        # int6 G=64 échoue le seuil ÷10 vs top-2 (931 737,6), int4 G=32 le passe
        self.assertGreater(f6.flux_groupe(m, 6, 64, 1)["octets_experts_par_jeton"],
                           931_737.6)
        self.assertLessEqual(f6.flux_groupe(m, 4, 32, 1)["octets_experts_par_jeton"],
                             931_737.6)
        # variante agrégée par bloc : écart de 1 échelle/expert/tenseur biais à G=64
        self.assertEqual(f6.flux_groupe(m, 6, 64, 1)["formule_agregee"]["octets_experts_par_jeton"],
                         946_296)
        # cohérence : ÷dense = 4 × ÷top-2 (dense = 4 × top-2)
        for bits, G in attendus:
            fx = f6.flux_groupe(m, bits, G, 1)
            self.assertAlmostEqual(fx["reduction_flux_vs_dense_f32"],
                                   4.0 * fx["reduction_flux_vs_top2_f32"], places=2)


class TestQuantificationGroupes(unittest.TestCase):
    def test_groupes_1d_echelles_borne_et_partiel(self) -> None:
        # deux groupes de 4 : [1,-1,0.5,0] (max 1) et [4,-2,0,0] (max 4)
        t = torch.tensor([1.0, -1.0, 0.5, 0.0, 4.0, -2.0, 0.0, 0.0])
        deq, ech = f6.quantifier_groupes_1d(t, 4, 4)
        self.assertEqual(len(ech), 2)
        self.assertAlmostEqual(ech[0], 1.0 / 7.0, places=7)
        self.assertAlmostEqual(ech[1], 4.0 / 7.0, places=7)
        self.assertEqual(tuple(deq.shape), tuple(t.shape))
        self.assertEqual(deq.dtype, torch.float32)
        # niveau quantifié exact : q = round(deq/ech) dans [-7,7]
        for i, e in enumerate(ech):
            niveaux = torch.round(deq[i * 4:(i + 1) * 4] / e)
            self.assertLessEqual(float(niveaux.abs().max()), 7.0)
            self.assertTrue(torch.allclose(deq[i * 4:(i + 1) * 4], niveaux * e))
        # dernier groupe partiel : 5 poids, G=4 -> 2 groupes
        deq5, ech5 = f6.quantifier_groupes_1d(torch.tensor([3.0, -3.0, 1.0, 1.0, -2.0]), 6, 4)
        self.assertEqual(len(ech5), 2)
        self.assertAlmostEqual(ech5[1], 2.0 / 31.0, places=7)
        err5 = float((deq5 - torch.tensor([3.0, -3.0, 1.0, 1.0, -2.0])).abs().max())
        self.assertLessEqual(err5, ech5[1] / 2.0 + 1e-6)
        deq5b, ech5b = f6.quantifier_groupes_1d(
            torch.tensor([3.0, -3.0, 1.0, 1.0, -2.0]), 6, 4)
        self.assertEqual(ech5, ech5b)
        self.assertTrue(torch.equal(deq5, deq5b))
        # groupe nul : échelle 0, pas de NaN
        dz, sz = f6.quantifier_groupes_1d(torch.zeros(8), 6, 4)
        self.assertEqual(sz, [0.0, 0.0])
        self.assertTrue(torch.equal(dz, torch.zeros(8)))

    def test_int2_groupe_trois_niveaux(self) -> None:
        t = torch.tensor([1.0, -1.0, 0.4, 0.0])
        deq, ech = f6.quantifier_groupes_1d(t, 2, 4)
        self.assertEqual(len(ech), 1)
        self.assertAlmostEqual(ech[0], 1.0, places=7)
        self.assertEqual(set(float(x) for x in torch.unique(deq).tolist()),
                         {-1.0, 0.0, 1.0})

    def test_tenseur_groupes_axes_determinisme_et_erreur(self) -> None:
        m = _modele_synthetique(ne=4, eh=3, d=5, nb=1, graine=7)
        ne = m.ne
        for bits, G in ((6, 16), (6, 32), (6, 64), (4, 32), (2, 32)):
            for suffixe in f6.q.SUFFIXES_EXPERTS:
                nom = f"blocks.0.{suffixe}"
                t = m.t[nom]
                deq, ech = f6.quantifier_tenseur_groupes(t, bits, G, nom=nom, ne=ne)
                deq2, ech2 = f6.quantifier_tenseur_groupes(t, bits, G, nom=nom, ne=ne)
                self.assertEqual(ech, ech2)
                self.assertTrue(torch.equal(deq, deq2))
                self.assertEqual(tuple(deq.shape), tuple(t.shape))
                self.assertEqual(deq.dtype, torch.float32)
                self.assertTrue(torch.isfinite(deq).all())
                n_ex = int(t.numel()) // ne
                attendu = ne * ((n_ex + G - 1) // G)
                self.assertEqual(len(ech), attendu)
                if ech and max(ech) > 0:
                    err = float((deq - t).abs().max())
                    self.assertLessEqual(err, max(ech) / 2.0 + 1e-5)
                self.assertTrue(torch.equal(m.t[nom], t), "original modifié")

    def test_copie_modele_original_intact_et_echelles(self) -> None:
        m = _modele_synthetique(ne=4, eh=3, d=5, nb=2, graine=5)
        avant = {k: v.detach().clone() for k, v in m.t.items()}
        for bits, G in ((6, 16), (6, 32), (6, 64), (4, 32), (2, 32)):
            mq, stats = f6.quantifier_modele_groupes(m, bits, G)
            self.assertIsNot(mq, m)
            self.assertEqual(stats["n_tenseurs_experts"], 10)
            flux = f6.flux_groupe(m, bits, G, 1)
            attendu = m.ne * sum(flux["n_echelles_par_expert_par_bloc"])
            self.assertEqual(stats["n_echelles"], attendu)
            for k, orig in avant.items():
                self.assertTrue(torch.equal(m.t[k], orig), f"original modifié : {k}")
            for nom in ("blocks.0.ffn.gate.weight", "blocks.1.ffn.down.weight"):
                self.assertEqual(tuple(mq.t[nom].shape), tuple(m.t[nom].shape))
                self.assertTrue(torch.isfinite(mq.t[nom]).all())
            mq2, stats2 = f6.quantifier_modele_groupes(m, bits, G)
            self.assertEqual(stats, stats2)
            for nom in m.t:
                self.assertTrue(torch.equal(mq.t[nom], mq2.t[nom]))


class TestRefusJson(unittest.TestCase):
    def test_refus_nommes(self) -> None:
        t = torch.ones(8)
        for bits in (5, 0, 3, True, "6", 6.0):
            with self.assertRaises(f6.RefusQuant) as ctx:
                f6.quantifier_groupes_1d(t, bits, 32, "x")
            self.assertEqual(ctx.exception.code, "BITS_INVALIDE")
        for G in (0, -16, 24, 1.5, True, "32"):
            with self.assertRaises(f6.RefusQuant) as ctx:
                f6.quantifier_groupes_1d(t, 6, G, "x")
            self.assertEqual(ctx.exception.code, "GROUPE_INVALIDE")
        for mauvais in (torch.tensor([float("nan")]), torch.tensor([float("inf")]),
                        torch.tensor([-float("inf")])):
            with self.assertRaises(f6.RefusQuant) as ctx:
                f6.quantifier_groupes_1d(mauvais, 6, 32, "x")
            self.assertEqual(ctx.exception.code, "VALEUR_NON_FINIE")
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.quantifier_groupes_1d(torch.tensor([]), 6, 32, "x")
        self.assertEqual(ctx.exception.code, "TENSEUR_VIDE")
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.quantifier_groupes_1d([1.0, 2.0], 6, 32, "x")
        self.assertEqual(ctx.exception.code, "TYPE_INVALIDE")
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.quantifier_tenseur_groupes(torch.zeros((2, 2)), 6, 32,
                                          nom="blocks.0.ffn.down.weight", ne=3)
        self.assertEqual(ctx.exception.code, "DIVISIBILITE_EXPERT")
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.quantifier_tenseur_groupes(torch.zeros((2, 2)), 6, 32,
                                          nom="blocks.0.ffn.down.weight", ne=0)
        self.assertEqual(ctx.exception.code, "NE_INVALIDE")
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.quantifier_tenseur_groupes(torch.zeros((2, 2)), 6, 32,
                                          nom="blocks.0.embed.weight", ne=2)
        self.assertEqual(ctx.exception.code, "AXE_EXPERT_INCONNU")
        m = _modele_synthetique(ne=4, eh=3, d=5, nb=1, graine=2)
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.flux_groupe(m, 6, 32, 0)
        self.assertEqual(ctx.exception.code, "K_INVALIDE")
        with self.assertRaises(f6.RefusQuant) as ctx:
            f6.flux_groupe(m, 5, 32, 1)
        self.assertEqual(ctx.exception.code, "BITS_INVALIDE")

    def test_json_strict(self) -> None:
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
            out = pathlib.Path(td) / "a6.2-flux-int6.json"
            cmd = [
                sys.executable, str(RACINE / "tools/a62_flux_int6.py"),
                "--mesure", "--json", str(out),
                "--n-train", "128", "--n-dev", "64", "--n-test", "64",
                "--seq", "64", "--epochs", "20", "--boot", "20",
            ]
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
            self.assertEqual(r.returncode, 0, r.stderr[-2000:])
            self.assertIn("int4_g32_appris_top1", r.stdout)
            texte = out.read_text(encoding="utf-8")
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)
            data = json.loads(texte)
            self.assertEqual(data["schema"], "drave.a6.2-flux-int6")
            self.assertEqual(data["version"], 1)
            self.assertEqual(data["ligne"], "A6.2")
            c = data["controles"]
            self.assertEqual(c["split"]["fuite_octets"], 0)
            self.assertTrue(c["determinisme"]["deterministe"])
            self.assertTrue(c["determinisme"]["deterministe_quantification"])
            self.assertEqual(c["determinisme"]["ecart_max_quantification_repetee"], 0.0)
            self.assertTrue(c["modele_original_intact"])
            self.assertTrue(c["modele_original_sha256_identique"])
            self.assertTrue(c["refus_tous_nommes"])
            self.assertTrue(c["json_strict"]["nan_rejete"])
            self.assertTrue(c["json_strict"]["inf_rejete"])
            self.assertTrue(c["json_strict"]["serialisation_stricte"])
            codes = {v["statut"] for v in c["refus"].values()}
            for attendu in ("BITS_INVALIDE", "GROUPE_INVALIDE", "VALEUR_NON_FINIE",
                            "DIVISIBILITE_EXPERT", "AXE_EXPERT_INCONNU",
                            "TENSEUR_VIDE", "PARAMETRES_INVALIDES"):
                self.assertIn(attendu, codes)
            self.assertTrue(c["reference_f32"]["calcule_sur_taille_reduite"])
            self.assertFalse(c["reference_f32"]["f32_reference_reproduite"])
            res = data["resultats"]
            flux_attendus = {
                "controle_f32_appris_top1": 4_658_688,
                "controle_f32_oracle_top2": 9_317_376,
                "int6_g16_appris_top1": 1_164_672,
                "int6_g32_appris_top1": 1_019_088,
                "int6_g64_appris_top1": 946_320,
                "int4_g32_appris_top1": 727_920,
                "int2_g32_appris_top1": 436_752,
            }
            for nom, flux in flux_attendus.items():
                self.assertEqual(res[nom]["octets_experts_par_jeton"], flux)
            self.assertEqual(res["int6_g64_appris_top1"]["flux"]["formule_agregee"]
                             ["octets_experts_par_jeton"], 946_296)
            for nom, rr in res.items():
                qual = rr["porte_qualite_ppl_le_1_01_fois_32_2952"]
                pf_top2 = rr["porte_flux_div10_vs_top2_f32"]
                pf_dense = rr["porte_flux_div10_vs_dense_f32"]
                self.assertEqual(rr["porte_div10_vs_top2_f32"], qual and pf_top2, nom)
                self.assertEqual(rr["porte_div10_vs_dense_f32"], qual and pf_dense, nom)
                self.assertEqual(rr["octets_experts_par_jeton"],
                                 rr["flux"]["octets_experts_par_jeton"])
            v = data["verdict"]
            self.assertEqual(v["porte_div10_atteinte_vs_top2_f32"],
                             bool(v["candidats_porte_atteinte_vs_top2_f32"]))
            self.assertEqual(v["candidats_groupes"],
                             ["int6_g16_appris_top1", "int6_g32_appris_top1",
                              "int6_g64_appris_top1", "int4_g32_appris_top1"])
            self.assertEqual(v["seuil_flux_div10_vs_top2_f32"], 931_737.6)
            self.assertEqual(v["bits_max_pour_div10_vs_top2_a_k1"], 6.4)
            self.assertEqual(v["reference_cout_top2_f32_par_jeton"], 9_317_376)
            self.assertEqual(v["reference_cout_dense_f32_par_jeton"], 37_269_504)


if __name__ == "__main__":
    unittest.main()
