"""Tests T-1 — baseline PyTorch GPU/CPU pour C4 Interlingua (rapides, sans réseau)."""
from __future__ import annotations

import json
import pathlib
import tempfile
import unittest
from unittest import mock

import torch

from tools.interactions import actions as A
from tools.interactions import corpus_interlingua as C
from tools.interactions import formats as F
from tools.interactions import modele_interlingua as M
from tools.interactions import modele_torch_interlingua as T
from tools.interactions.commun import Refus


class TestModeleTorchInterlingua(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cs = C.corpus_semantique(30, 0)
        docs = cls.cs["documents"]
        cls.formats = list(F.formats_ids())
        train = [d for d in docs if d["fold"] != 0]
        cls.test_docs = [d for d in docs if d["fold"] == 0]

        def ex(sel):
            fs, ys = [], []
            for d in sel:
                for fid in cls.formats:
                    fs.append(M.features_surface(d["surfaces"][fid], fid))
                    ys.append(d["classe"])
            return fs, ys

        cls.f_tr, cls.y_tr = ex(train)
        cls.encodeur = T.EncodeurSemantiqueTorch(seed=0).fit(cls.f_tr, cls.y_tr)

    def test_device_auto_fallback_et_graines(self) -> None:
        d = T.resoudre_device()
        attendu = "cuda" if torch.cuda.is_available() else "cpu"
        self.assertEqual(d.type, attendu)
        info = T.decrire_device()
        self.assertEqual(info["device"], attendu)
        self.assertEqual(info["cuda_disponible"], torch.cuda.is_available())
        self.assertEqual(info["gpu_utilise"], attendu == "cuda")
        self.assertIn("torch", info)
        if not torch.cuda.is_available():
            self.assertEqual(T.resoudre_device("cuda").type, "cpu")
        # déterminisme : même seed => mêmes paramètres et mêmes prédictions
        m1 = T.ModeleTorch(seed=7).fit(self.f_tr, self.y_tr)
        m2 = T.ModeleTorch(seed=7).fit(self.f_tr, self.y_tr)
        self.assertEqual(m1.etat(), m2.etat())
        self.assertEqual(m1.predict(self.f_tr[:6]), m2.predict(self.f_tr[:6]))
        self.assertGreater(m1.n_params, 0)

    @unittest.skipUnless(torch.cuda.is_available(), "CUDA indisponible")
    def test_gpu_utilise_si_cuda(self) -> None:
        info = T.decrire_device("cuda")
        self.assertEqual(info["device"], "cuda")
        self.assertTrue(info["gpu_utilise"])
        self.assertTrue(info["gpu"])
        self.assertGreaterEqual(info["gpu_count"], 1)

    def test_encodeur_api_invariance_et_refus(self) -> None:
        for d in self.test_docs[:3]:
            preds = {self.encodeur.encode(d["surfaces"][fid], fid)["classe"]
                     for fid in self.formats}
            self.assertEqual(preds, {d["classe"]})
        with self.assertRaises(Refus) as ctx:
            T.EncodeurSemantiqueTorch().encode(
                self.test_docs[0]["surfaces"]["markdown"], "markdown")
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
        for surface, fid in (("<document><titre>incomplet", "xml"),
                             ("bonjour le monde ceci est inconnu", "console-texte")):
            with self.assertRaises(Refus) as ctx:
                self.encodeur.encode(surface, fid)
            self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        strict = T.EncodeurSemantiqueTorch(
            seed=0, seuil_abstention=1.01).fit(self.f_tr, self.y_tr)
        with self.assertRaises(Refus) as ctx:
            strict.predire_features(self.f_tr[0])
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        self.assertFalse(set(self.f_tr[0]) & set(M.CLASSES))

    def test_encodeur_ab_et_encodeur_bruite(self) -> None:
        e = T.evaluer_encodeur(seeds=(0,), n=30)
        self.assertTrue(all(e["controles"].values()), e["controles"])
        self.assertEqual(e["fuite"], 0)
        self.assertEqual(e["invariance"], 1.0)
        self.assertEqual(e["n_docs"], 30)
        self.assertIn(e["device"], ("cuda", "cpu"))
        self.assertEqual(e["delta_torch_moins_classique"],
                         round(e["torch_test"] - e["classique_test"], 4))
        self.assertEqual(e["delta_torch_moins_numpy"],
                         round(e["torch_test"] - e["numpy_test"], 4))
        self.assertGreaterEqual(e["torch_test"], 0.85)
        eb = T.evaluer_encodeur_bruite(seeds=(0,), n=30)
        self.assertTrue(all(eb["controles"].values()), eb["controles"])
        self.assertEqual(eb["fuite"], 0)
        self.assertTrue(eb["gold_conserve"])
        self.assertGreaterEqual(eb["torch_propre_test"], 0.85)
        self.assertGreaterEqual(eb["torch_bruite_test"], 0.85)
        self.assertLessEqual(eb["etiquettes_permutees"], 0.6)

    def test_interpreteur_stratifie_ab_et_refus(self) -> None:
        st = T.evaluer_interpreteur_stratifie(seeds=(0,))
        self.assertEqual(st["n_exemples"], 84)
        self.assertEqual((st["n_train"], st["n_dev"], st["n_test"]), (28, 28, 28))
        self.assertEqual(st["fuite"], 0)
        self.assertTrue(all(st["controles"].values()), st["controles"])
        self.assertEqual(st["capacite"]["classique_test"], 1.0)
        self.assertEqual(st["action_semantique"]["classique_test"], 1.0)
        self.assertEqual(st["capacite"]["torch_test"], 1.0)
        self.assertLess(st["action_semantique"]["torch_test"], 1.0)
        self.assertLess(st["action_12"]["torch_test"], 1.0)
        self.assertEqual(st["action_semantique"]["n_classes"], 9)
        self.assertEqual(st["action_12"]["n_classes"], 12)
        tr = [x for x in C.exemples_actions_stratifies()["exemples"]
              if x["split"] == "train"]
        it = T.InterpreteurActionTorch(seed=0).fit(
            [M.features_action(x["surface"]) for x in tr],
            [x["capacite"] for x in tr])
        with self.assertRaises(Refus) as ctx:
            it.interpreter("voler case:0")
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        with self.assertRaises(Refus) as ctx:
            T.InterpreteurActionTorch().interpreter(tr[0]["surface"])
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")

    def test_politique_60_familles_actes_rejeu(self) -> None:
        po = T.evaluer_politique(seeds=(0,), n_traces=60)
        self.assertEqual(po["n_traces"], 60)
        self.assertEqual((po["n_train"], po["n_test"]), (40, 20))
        self.assertEqual(po["n_familles"], 5)
        self.assertEqual(po["n_actes"], 6)
        self.assertEqual(set(po["actes_couverts"]), set(C.ACTES_TRACE))
        self.assertTrue(all(po["controles"].values()), po["controles"])
        self.assertTrue(po["rejeu_identique"] and po["rejeu_altere_different"])
        self.assertEqual(po["majoritaire_test"], 0.2)
        self.assertEqual(po["acte_final"]["n_classes"], 3)
        self.assertLessEqual(po["etiquettes_permutees"], 0.6)
        ti = C.traces_interaction(60)
        pol = T.PolitiqueInteractionTorch(seed=0).fit(
            [M.features_evenement(t["evenements"][0]) for t in ti["traces"][:40]],
            [t["famille"] for t in ti["traces"][:40]])
        r = pol.predire_famille(ti["traces"][40]["evenements"][0])
        self.assertIn(r["famille"], C.FAMILLES)
        with self.assertRaises(Refus) as ctx:
            pol.predire_acte({"type": "demande", "surface": "xyzzy plugh quux"})
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        with self.assertRaises(Refus) as ctx:
            T.PolitiqueInteractionTorch().predire_acte(
                ti["traces"][0]["evenements"][0])
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")

    def test_decodeur_symbolique_sans_pretention_neuronale(self) -> None:
        dec = T.evaluer_decodeur(n=60, seed=0)
        self.assertEqual(dec["n_projections"], 360)
        self.assertEqual(dec["fideles"], 360)
        self.assertEqual(dec["fidelite"], 1.0)
        self.assertTrue(all(dec["controles"].values()), dec["controles"])
        self.assertFalse(dec["pretention_neuronale"])

    def test_mesurer_cli_json_strict_sans_ecriture_reports(self) -> None:
        m = T.mesurer(seeds=(0,), n=30, n_traces=60, n_reel=90)
        self.assertEqual(m["schema"], "drave.mesure.interlingua_torch")
        self.assertEqual(m["version"], 1)
        self.assertTrue(all(m["controles"].values()), m["controles"])
        self.assertEqual(m["controles_negatifs"]["fuite_train_test"], 0)
        self.assertTrue(m["dispositif"]["device"]["device"] in ("cuda", "cpu"))
        self.assertIn("temps", m)
        self.assertIn("mesure_modele", m["temps"])
        self.assertGreater(m["temps"]["total_s"], 0)
        self.assertTrue(m["encodeur_reel"]["disponible"])
        self.assertIn("limites", m)
        texte = T._json_strict(m)
        self.assertNotIn("NaN", texte)
        data = json.loads(texte)
        self.assertEqual(data["schema"], "drave.mesure.interlingua_torch")
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "mesure_torch.json"
            with mock.patch.object(T, "mesurer", return_value=m):
                self.assertEqual(T.main(["--mesure", str(p)]), 0)
            sortie = p.read_text(encoding="utf-8")
        self.assertNotIn("NaN", sortie)
        relu = json.loads(sortie)
        self.assertEqual(relu["version"], 1)
        self.assertTrue(all(relu["controles"].values()))


if __name__ == "__main__":
    unittest.main()
