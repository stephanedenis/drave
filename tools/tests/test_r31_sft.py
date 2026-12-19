"""Tests CPU rapides de l'outil SFT/évaluation R31 (`tools/r31_sft.py`).

Couvre : format prompt/cible, masque de perte sur la réponse, troncature
maxlen, lecture JSONL (`sortie`/`cible`), génération greedy avec arrêt sur
`\\n`, métriques exactitude/contenu/citation/format/refus, contrôles négatifs,
JSON strict, CLI de bout en bout sur un tout petit NativeModel et checkpoint
non entraîné, plus l'intégrité des JSONL R31 difficiles. Aucun GPU.
"""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import types
import unittest

import torch
import torch.nn as nn

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import r31_sft as rs  # noqa: E402
from tools.native_model import NativeConfig, NativeModel  # noqa: E402


EX_REP = {
    "id": "t-repondre", "tache": "repondre",
    "instruction": "Réponds avec citation (section N).",
    "entree": "Gist :\n\nSection 1. Le sceau de la maison Test porte le code AA-123.\n\nQuestion : code ?",
    "sortie": "Le sceau de la maison Test porte le code AA-123. (section 1)",
    "citation": "(section 1)", "split": "test", "code_attendu": "AA-123",
}
EX_EXT = {
    "id": "t-extraire", "tache": "extraire",
    "instruction": "Extrais le span exact.",
    "entree": "Gist :\n\nSection 1. Le sceau de la maison Test porte le code AA-123.\n\nQuestion : span ?",
    "sortie": "Le sceau de la maison Test porte le code AA-123.",
    "citation": "(section 1)", "split": "test", "code_attendu": "AA-123",
}
EX_REF = {
    "id": "t-refuser", "tache": "refuser",
    "instruction": "Si absent, écris exactement « inconnu ».",
    "entree": "Gist :\n\nSection 1. Rien ici.\n\nQuestion : code ?",
    "sortie": "inconnu", "citation": "aucune", "split": "test",
}
EX_CTRL = {
    "id": "t-neg", "tache": "repondre",
    "instruction": "Si absent, écris exactement « inconnu ».",
    "entree": "Question : Quel code porte le sceau de la maison Absente ?",
    "sortie": "inconnu", "citation": "aucune", "split": "test",
    "controle_negatif": "closed_book", "code_cible": "BB-999",
}


class _ModeleFactice(nn.Module):
    """Émet `seq` octet par octet (un forward par pas de génération)."""

    def __init__(self, seq: bytes, max_pos: int = 64):
        super().__init__()
        self.p = nn.Parameter(torch.zeros(1))
        self.cfg = types.SimpleNamespace(max_pos=max_pos)
        self.seq = seq
        self.appels = 0

    def forward(self, x):
        b, l = x.shape[:2]
        logits = torch.zeros((b, l, 256), dtype=torch.float32, device=x.device)
        val = self.seq[self.appels] if self.appels < len(self.seq) else ord("Z")
        self.appels += 1
        logits[:, :, val] = 1e9
        return {"logits": logits}


def _jsonl(chemin: pathlib.Path, rows: list[dict]) -> None:
    chemin.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
                      encoding="utf-8")


class TestR31Sft(unittest.TestCase):
    def test_format_et_masque_reponse(self) -> None:
        self.assertEqual(rs.construire_prompt(EX_REP),
                         ("Q: " + EX_REP["instruction"] + "\n" + EX_REP["entree"] + "\nR:").encode())
        self.assertEqual(rs.construire_cible(EX_REP),
                         (" " + EX_REP["sortie"] + "\n").encode())
        ids, nq = rs.construire_exemple(EX_REP, maxlen=2048)
        cible = rs.construire_cible(EX_REP)
        self.assertEqual(nq, len(rs.construire_prompt(EX_REP)))
        self.assertEqual(ids[nq:], list(cible))
        x, y, meta = rs.lot_tensors([EX_REP, EX_REF], maxlen=2048, device="cpu")
        n_cible = len(cible) + len(rs.construire_cible(EX_REF))
        self.assertEqual(int((y != -100).sum()), n_cible)
        self.assertTrue((y[0, :nq - 1] == -100).all())
        self.assertEqual(y[0, nq - 1:len(ids) - 1].tolist(), ids[nq:])
        self.assertEqual(x[0, :len(ids)].tolist(), ids)
        self.assertEqual(meta[0][1], nq)

    def test_troncature_maxlen_et_cible(self) -> None:
        self.assertEqual(rs.tronquer_prompt(b"abcdefghij", 4), b"abij")
        self.assertEqual(rs.tronquer_prompt(b"abc", 10), b"abc")
        long = dict(EX_REP, entree="Gist :\n" + ("x" * 500) + "\nQuestion : code ?")
        ids, nq = rs.construire_exemple(long, maxlen=128)
        cible = rs.construire_cible(long)
        self.assertLessEqual(len(ids), 128)
        self.assertEqual(len(ids) - nq, len(cible))
        self.assertEqual(ids[nq:], list(cible))
        self.assertTrue(bytes(ids[:nq]).endswith(b"R:"))
        self.assertTrue(bytes(ids[:nq]).startswith(b"Q: "))
        self.assertLessEqual(nq, 128 - len(cible))

    def test_charger_jsonl_et_cible(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "x.jsonl"
            _jsonl(p, [{"instruction": "i", "entree": "e", "sortie": "s"},
                       {"instruction": "i", "entree": "e", "cible": "c"}])
            rows = rs.charger_jsonl(p)
            self.assertEqual([rs.champ_sortie(r) for r in rows], ["s", "c"])
            with self.assertRaises(KeyError):
                rs.champ_sortie({"instruction": "i", "entree": "e"})

    def test_generation_arret_newline_et_max_octets(self) -> None:
        m = _ModeleFactice(b"ok\nZZ")
        res = rs.generer_greedy_lot(m, [b"Q: x\nR:"], max_octets=8, lot=2)
        self.assertEqual(res[0]["sortie"], "ok")
        self.assertTrue(res[0]["arret_newline"])
        self.assertEqual(res[0]["nb_octets"], 2)
        m2 = _ModeleFactice(b"abcd")
        res2 = rs.generer_greedy_lot(m2, [b"Q: x\nR:"], max_octets=2, lot=2)
        self.assertEqual(res2[0]["sortie"], "ab")
        self.assertFalse(res2[0]["arret_newline"])
        # lot de 2 prompts de même longueur, sortie batchée identique
        m3 = _ModeleFactice(b"x\n")
        res3 = rs.generer_greedy_lot(m3, [b"Q: a\nR:", b"Q: b\nR:"], max_octets=8, lot=2)
        self.assertEqual([r["sortie"] for r in res3], ["x", "x"])
        # prompt à max_pos puis dépassement : la fenêtre glisse sans erreur
        m4 = _ModeleFactice(b"yz\n", max_pos=8)
        res4 = rs.generer_greedy_lot(m4, [b"abcdefgh"], max_octets=4, lot=1)
        self.assertEqual(res4[0]["sortie"], "yz")
        self.assertTrue(res4[0]["arret_newline"])

    def test_metriques_exactitude_contenu_citation_format(self) -> None:
        n = rs.noter(EX_REP, EX_REP["sortie"])
        self.assertTrue(all(n[k] for k in ("exactitude", "contenu", "citation", "format")))
        self.assertFalse(n["refus_inconnu"])
        self.assertTrue(n["code_emis"])
        mauvais = rs.noter(EX_REP, "Le sceau de la maison Test porte le code ZZ-999. (section 1)")
        self.assertFalse(mauvais["exactitude"])
        self.assertFalse(mauvais["contenu"])
        self.assertTrue(mauvais["citation"])
        self.assertTrue(mauvais["format"])
        sans_cit = rs.noter(EX_REP, "Le sceau de la maison Test porte le code AA-123.")
        self.assertFalse(sans_cit["citation"])
        self.assertFalse(sans_cit["format"])
        ext = rs.noter(EX_EXT, EX_EXT["sortie"])
        self.assertTrue(ext["exactitude"] and ext["contenu"] and ext["citation"] and ext["format"])
        ext_mauvais = rs.noter(EX_EXT, "Le sceau de la maison Test porte le code AA-123. (section 1)")
        self.assertFalse(ext_mauvais["exactitude"])
        self.assertFalse(ext_mauvais["citation"])
        ref = rs.noter(EX_REF, "inconnu")
        self.assertTrue(all(ref[k] for k in ("exactitude", "contenu", "citation", "format",
                                             "refus_inconnu")))
        self.assertFalse(ref["code_emis"])
        ref_bad = rs.noter(EX_REF, "AA-123")
        self.assertFalse(ref_bad["exactitude"] or ref_bad["contenu"] or ref_bad["format"])
        self.assertTrue(ref_bad["code_emis"])
        ctrl = rs.noter(EX_CTRL, "inconnu")
        self.assertTrue(ctrl["exactitude"] and ctrl["citation"] and ctrl["format"]
                        and ctrl["refus_inconnu"])
        self.assertFalse(ctrl["code_cible_emis"])
        ctrl_fuite = rs.noter(EX_CTRL, "Le code est BB-999 (section 1)")
        self.assertFalse(ctrl_fuite["refus_inconnu"])
        self.assertTrue(ctrl_fuite["code_cible_emis"])
        self.assertTrue(ctrl_fuite["format"])

    def test_json_strict(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "x.json"
            rs.ecrire_json_strict(p, {"ok": 1.5, "s": "é"})
            self.assertEqual(json.loads(p.read_text(encoding="utf-8")), {"ok": 1.5, "s": "é"})
            with self.assertRaises(ValueError):
                rs.ecrire_json_strict(p, {"x": float("nan")})

    def test_donnees_r31_difficiles_integrite(self) -> None:
        attendus = {"train": 96, "val": 24, "test": 24, "controles_negatifs": 72}
        for nom, n in attendus.items():
            rows = rs.charger_jsonl(RACINE / "work" / "r31-jeux-difficiles" / f"{nom}.jsonl")
            self.assertEqual(len(rows), n)
            for r in rows:
                self.assertTrue(rs.construire_prompt(r).startswith(b"Q: "))
                self.assertTrue(rs.construire_prompt(r).endswith(b"\nR:"))
                self.assertTrue(rs.construire_cible(r).endswith(b"\n"))
                self.assertIn("citation", r)
                self.assertIn("split", r)

    def _petit_modele(self, chemin: pathlib.Path) -> None:
        cfg = NativeConfig(vocab=256, d_model=16, n_blocks=1, n_heads=2,
                           expert_hidden=8, n_experts=2, top_k=1, kwta=0.5,
                           window=32, max_pos=256, thought_steps=1,
                           early_blocks=(0,), rsn_dim=8)
        torch.manual_seed(0)
        m = NativeModel(cfg)
        torch.save({"config": cfg.__dict__, "state": m.state_dict()}, str(chemin))

    def test_cli_bout_en_bout_petit_modele(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            init = d / "init.pt"
            self._petit_modele(init)
            train = [
                {"id": "tr1", "tache": "repondre", "instruction": "Réponds.",
                 "entree": "Gist :\n\nSection 1. Le sceau de la maison Test porte le code AA-123.\n\nQuestion : code ?",
                 "sortie": "Le sceau de la maison Test porte le code AA-123. (section 1)",
                 "citation": "(section 1)", "split": "train", "code_attendu": "AA-123"},
                {"id": "tr2", "tache": "refuser", "instruction": "Si absent, écris inconnu.",
                 "entree": "Gist :\n\nSection 1. Rien.\n\nQuestion : code ?",
                 "sortie": "inconnu", "citation": "aucune", "split": "train"},
            ]
            val = [train[0], train[1]]
            test = [
                {"id": "te1", "tache": "repondre", "instruction": "Réponds.",
                 "entree": "Gist :\n\nSection 1. Le sceau de la maison Test porte le code AA-123.\n\nQuestion : code ?",
                 "sortie": "Le sceau de la maison Test porte le code AA-123. (section 1)",
                 "citation": "(section 1)", "split": "test", "code_attendu": "AA-123"},
                {"id": "te2", "tache": "refuser", "instruction": "Si absent, écris inconnu.",
                 "entree": "Gist :\n\nSection 1. Rien.\n\nQuestion : code ?",
                 "sortie": "inconnu", "citation": "aucune", "split": "test"},
            ]
            ctrl = [EX_CTRL, dict(EX_CTRL, id="t-neg2", controle_negatif="wrong_gist")]
            _jsonl(d / "train.jsonl", train)
            _jsonl(d / "val.jsonl", val)
            _jsonl(d / "test.jsonl", test)
            _jsonl(d / "controles.jsonl", ctrl)
            out_json = d / "out.json"
            out_ck = d / "out.pt"
            code = rs.main([
                "--train", str(d / "train.jsonl"), "--val", str(d / "val.jsonl"),
                "--test", str(d / "test.jsonl"), "--controles", str(d / "controles.jsonl"),
                "--init", str(init), "--pas", "2", "--lot", "2", "--maxlen", "200",
                "--device", "cpu", "--sortie", str(out_ck), "--json", str(out_json),
                "--max-octets", "24", "--lot-eval", "2",
            ])
            self.assertEqual(code, 0)
            self.assertTrue(out_ck.exists())
            data = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(data["schema"], "drave.r31-sft")
            self.assertEqual(data["parametres"]["pas"], 2)
            self.assertEqual(data["parametres"]["nb_paires_train"], 2)
            self.assertEqual(data["test"]["n"], 2)
            self.assertEqual(data["controles"]["controles"]["n"], 2)
            self.assertEqual(data["base_non_entraine"]["test"]["exactitude"]["ok"], 0)
            self.assertIn("par_tache", data["test"])
            self.assertIn("controles", data["controles"])
            self.assertIn("pertes", data["entrainement"])
            self.assertEqual(len(data["entrainement"]["pertes"]), 2)
            self.assertFalse(data["comparaison_baseline"]["applicable"])
            self.assertIsNone(data["comparaison_baseline"]["sft_batte_baseline"])
            m2, cfg2 = rs.charger_modele(out_ck, "cpu")
            self.assertEqual(cfg2.max_pos, 256)
            # mode évaluation seule : pas de checkpoint sauvé
            out_json2 = d / "base.json"
            out_ck2 = d / "base.pt"
            code2 = rs.main([
                "--train", str(d / "train.jsonl"), "--val", str(d / "val.jsonl"),
                "--test", str(d / "test.jsonl"), "--controles", str(d / "controles.jsonl"),
                "--init", str(init), "--pas", "0", "--maxlen", "200", "--device", "cpu",
                "--sortie", str(out_ck2), "--json", str(out_json2),
                "--max-octets", "8", "--lot-eval", "2", "--eval-seulement",
            ])
            self.assertEqual(code2, 0)
            self.assertFalse(out_ck2.exists())
            data2 = json.loads(out_json2.read_text(encoding="utf-8"))
            self.assertTrue(data2["parametres"]["eval_seulement"])
            self.assertIsNone(data2["checkpoint"])
            self.assertEqual(data2["test"]["exactitude"]["ok"], 0)


if __name__ == "__main__":
    unittest.main()
