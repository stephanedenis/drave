"""Tests CPU rapides de la supervision de contenu et du refus conditionné R31."""
from __future__ import annotations

import pathlib
import sys
import unittest

import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import r31_sft as rs  # noqa: E402
from tools.native_model import NativeConfig, NativeModel  # noqa: E402

EX_POS = {
    "id": "t-pos", "tache": "resumer",
    "instruction": "Résume.",
    "entree": "Gist :\n\nSection 1. Le sceau de la maison Test porte le code AA-123.",
    "sortie": "Le document évoque un récit ; le sceau de la maison Test porte le code AA-123. (section 1)",
    "citation": "(section 1)", "code_attendu": "AA-123",
}
EX_EXT = {
    "id": "t-ext", "tache": "extraire", "instruction": "Extrais.",
    "entree": "Gist :\n\nSection 1. Le sceau de la maison Test porte le code AA-123.",
    "sortie": "Le sceau de la maison Test porte le code AA-123.",
    "citation": "(section 1)", "code_attendu": "AA-123",
}
EX_NEG = {
    "id": "t-neg", "tache": "repondre", "instruction": "Si absent, inconnu.",
    "entree": "Question : code ?", "sortie": "inconnu", "citation": "aucune",
    "controle_negatif": "wrong_gist",
}


class TestR31Supervision(unittest.TestCase):
    def test_poids_contenu_et_refus(self):
        p = rs.poids_cible(EX_POS, poids_contenu=2.5, poids_refus=3.0)
        cible = rs.construire_cible(EX_POS)
        self.assertEqual(len(p), len(cible))
        self.assertGreater(sum(1 for x in p if x == 2.5), 20)
        # le format reste à 1
        self.assertGreater(sum(1 for x in p if x == 1.0), 20)
        # le code AA-123 et la citation (section 1) sont pondérés
        b = cible
        i_code = b.index(b"AA-123")
        self.assertTrue(all(p[j] == 2.5 for j in range(i_code, i_code + 6)))
        i_cit = b.index(b"(section 1)")
        self.assertTrue(all(p[j] == 2.5 for j in range(i_cit, i_cit + 11)))
        pe = rs.poids_cible(EX_EXT, poids_contenu=2.5)
        self.assertTrue(all(x == 2.5 for x in pe[1:len(rs.construire_cible(EX_EXT)) - 1]))
        pn = rs.poids_cible(EX_NEG, poids_contenu=2.5, poids_refus=3.0)
        self.assertTrue(all(x == 3.0 for x in pn))
        # défaut : tout à 1
        self.assertTrue(all(x == 1.0 for x in rs.poids_cible(EX_POS)))

    def test_lot_poids_aligne_sur_y(self):
        x, y, ex, w = rs.lot_tensors_poids([EX_POS, EX_NEG], maxlen=2048, device="cpu",
                                           poids_contenu=2.0, poids_refus=3.0)
        self.assertEqual(w.shape, y.shape)
        self.assertTrue(bool((w[y == -100] == 1.0).all()))
        self.assertTrue(bool((w[0][y[0] != -100] >= 1.0).all()))
        self.assertTrue(bool((w[0][y[0] != -100] >= 2.0).any()))
        self.assertTrue(bool((w[1][y[1] != -100] == 3.0).all()))
        # le wrapper historique garde sa signature (x, y, ex)
        x2, y2, ex2 = rs.lot_tensors([EX_POS, EX_NEG], maxlen=2048, device="cpu")
        self.assertEqual(y2.shape, y.shape)
        self.assertEqual(len(ex2), 2)

    def test_curriculum_refus_et_checkpoints(self):
        cfg = NativeConfig(vocab=256, d_model=16, n_blocks=1, n_heads=2,
                           expert_hidden=8, n_experts=2, top_k=1, kwta=0.5,
                           window=32, max_pos=256, thought_steps=1,
                           early_blocks=(0,), rsn_dim=8)
        torch.manual_seed(0)
        m = NativeModel(cfg)
        pas_ck = []
        meta = rs.entrainer(m, [EX_POS, EX_NEG], pas=4, lot=2, lr=1e-4, maxlen=200,
                            device="cpu", seed=1, log_tous=1,
                            curriculum_refus=2, checkpoint_tous=1,
                            checkpoint_fn=lambda s: pas_ck.append(s))
        self.assertEqual(pas_ck, [1, 2, 3])
        self.assertEqual(len(meta["pertes"]), 4)

    def test_entrainement_une_etape_avec_poids_et_penalite(self):
        cfg = NativeConfig(vocab=256, d_model=16, n_blocks=1, n_heads=2,
                           expert_hidden=8, n_experts=2, top_k=1, kwta=0.5,
                           window=32, max_pos=256, thought_steps=1,
                           early_blocks=(0,), rsn_dim=8)
        torch.manual_seed(0)
        m = NativeModel(cfg)
        meta = rs.entrainer(m, [EX_POS, EX_NEG], pas=2, lot=2, lr=1e-4, maxlen=200,
                            device="cpu", seed=1, log_tous=1,
                            poids_contenu=2.0, poids_refus=2.0,
                            penalite_code_negatif=0.1)
        self.assertEqual(len(meta["pertes"]), 2)
        for p in meta["pertes"]:
            self.assertIn("penalite_code_negatif", p)
            self.assertIn("perte_ce", p)
            self.assertGreaterEqual(p["penalite_code_negatif"], 0.0)
            self.assertGreaterEqual(p["perte"], 0.0)
            self.assertTrue(torch.isfinite(torch.tensor(p["perte"])))


if __name__ == "__main__":
    unittest.main()
