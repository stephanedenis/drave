#!/usr/bin/env python3
"""test_rsn_preuve.py — N6.6f : le bloc `preuve` exécuté par le moteur, parité avec le bloc séparé.

Verrouille :
  1. les 42 entrées du corpus d'or CIC via le moteur = 42/42 accords avec
     `tools/bloc_preuve.py` (verdict ET code), 36 acceptés / 6 rejetés ;
  2. les 36 preuves altérées d'un octet sont rejetées (36/36) ;
  3. rejeu identique (verdict, code, trace) ; refus nommés PREUVE_ENTREE,
     PREUVE_DECODE, PREUVE_EMPREINTE, PREUVE_TYPE_OUVERT ;
  4. clé inconnue → PREUVE_CLE ; document RSN invalide → RSN_HASH ; document RSN valide lié ;
  5. composition `identite,flou,preuve` : document inchangé et verdict tracé ;
  6. la section `rsn` du manifeste déclare `preuve` (Python) ; le Rust exécute le noyau
     CIC porté (`--rsn-preuve`, `--rsn-entree --rsn-blocs identite,flou,preuve`) avec
     parité verdict/code/trace/document (42 cas, 36 altérées, 6 refus, composition 3 art.).
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.bloc_preuve import charger, juger  # noqa: E402
from tools.rsn_blocs import (  # noqa: E402
    RefusBloc, charger_instrument, executer_blocs, executer_preuve, instrumenter,
)
from tools import drvm  # noqa: E402

CORPUS = RACINE / "tools/tests/cic/corpus_dor_cic_v1.json"
RUST_BIN = RACINE / "drave-core/target/release/drave"


def _proj(e: dict) -> dict:
    return {k: e[k] for k in ("preuve_hex", "type_hex", "empreinte")}


class TestPreuveMoteur(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.env = charger()
        cls.noyau = cls.env["noyau"]
        cls.entrees = cls.env["entrees"]

    def test_parite_42_avec_bloc_separe(self):
        accords = 0
        verdicts = {"accepte": 0, "rejette": 0, "refus": 0}
        for e in self.entrees:
            p = _proj(e)
            ref = juger(p, self.noyau)
            r = executer_preuve(p)
            out = r["sorties"]["preuve"]
            self.assertEqual((out["verdict"], out["code"]), (ref["verdict"], ref["code"]),
                             e["nom"])
            self.assertEqual(out["verdict"], e["verdict"], e["nom"])
            accords += 1
            verdicts[out["verdict"]] = verdicts.get(out["verdict"], 0) + 1
        self.assertEqual(accords, 42)
        self.assertEqual(verdicts["accepte"], 36)
        self.assertEqual(verdicts["rejette"], 6)
        self.assertEqual(verdicts["refus"], 0)

    def test_preuves_alterees_36(self):
        rejetees = 0
        for e in self.entrees:
            if e["verdict"] != "accepte":
                continue
            p = _proj(e)
            brut = bytearray.fromhex(p["preuve_hex"])
            brut[0] ^= 0x01
            p["preuve_hex"] = brut.hex()
            ref = juger(p, self.noyau)
            out = executer_preuve(p)["sorties"]["preuve"]
            self.assertEqual((out["verdict"], out["code"]), (ref["verdict"], ref["code"]))
            if out["verdict"] != "accepte":
                rejetees += 1
        self.assertEqual(rejetees, 36)

    def test_rejeu_et_refus_nommes(self):
        p = _proj(self.entrees[0])
        r1 = executer_preuve({"preuve": p})
        r2 = executer_preuve({"preuve": p})
        self.assertEqual(r1["sorties"], r2["sorties"])
        self.assertEqual(r1["trace"], r2["trace"])
        cas = [
            ({"preuve_hex": "zz", "type_hex": "", "empreinte": ""}, "PREUVE_ENTREE"),
            ({"preuve_hex": "zz", "type_hex": "0100", "empreinte": "x"}, "PREUVE_DECODE"),
            ({**p, "empreinte": "0" * 64}, "PREUVE_EMPREINTE"),
            ({"preuve_hex": p["preuve_hex"], "type_hex": "0000",
              "empreinte": p["empreinte"]}, "PREUVE_TYPE_OUVERT"),
            ({"preuve_hex": "0000", "type_hex": "0100", "empreinte": "x"},
             "PREUVE_OUVERTE"),
            ({"preuve_hex": p["preuve_hex"], "type_hex": "06",
              "empreinte": p["empreinte"]}, "PREUVE_TYPE_MAL_FORME"),
        ]
        for entree, code in cas:
            ref = juger(entree, self.noyau)
            out = executer_preuve(entree)["sorties"]["preuve"]
            self.assertEqual(ref["code"], code)
            self.assertEqual((out["verdict"], out["code"]), (ref["verdict"], ref["code"]))
            self.assertEqual(out["verdict"], "refus")

    def test_cle_inconnue_et_liaison_rsn(self):
        p = _proj(self.entrees[0])
        with self.assertRaises(RefusBloc) as ctx:
            executer_preuve({**p, "extra": 1})
        self.assertEqual(ctx.exception.code, "PREUVE_CLE")
        doc = json.loads((RACINE / "reports/format-rsn.json").read_text(encoding="utf-8"))[
            "documents"]["1"]
        r = executer_preuve({"rsn": doc, "preuve": p})
        out = r["sorties"]["preuve"]
        self.assertEqual(out["verdict"], "accepte")
        self.assertTrue(out["rsn_valide"])
        self.assertEqual(out["rsn_sha256"], doc["sha256"])
        self.assertEqual(r["trace"]["blocs"][0]["sortie"]["rsn_sha256"], doc["sha256"])
        mauvais = json.loads(json.dumps(doc))
        mauvais["sha256"] = "0" * 64
        with self.assertRaises(RefusBloc) as ctx:
            executer_preuve({"rsn": mauvais, "preuve": p})
        self.assertIn("RSN_HASH", ctx.exception.code)

    def test_composition_identite_flou_preuve(self):
        arts = {}
        with open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8") as f:
            for ligne in f:
                d = json.loads(ligne)
                if d.get("iso3") == "eng" and d.get("art") == 1:
                    arts[1] = d["texte"]
        decomp, _ = charger_instrument()
        p = _proj(self.entrees[0])
        base = executer_blocs(arts[1], "identite,flou", decomp=decomp)
        comp = executer_blocs(arts[1], "identite,flou,preuve", decomp=decomp, preuve=p)
        self.assertEqual(base["doc"], comp["doc"])
        self.assertEqual(base["trace"]["hash"], comp["trace"]["hash"])
        self.assertEqual([b["kind"] for b in comp["trace"]["blocs"]],
                         ["identite", "flou", "preuve"])
        out = comp["sorties"]["preuve"]
        self.assertEqual(out["verdict"], "accepte")
        self.assertTrue(out["rsn_valide"])
        self.assertEqual(out["rsn_sha256"], comp["doc"]["sha256"])
        entree = instrumenter(decomp, arts[1])
        entree["preuve"] = p
        r = executer_blocs("", "identite,flou,preuve", decomp=decomp, entree=entree)
        self.assertEqual(r["doc"], base["doc"])
        entree_sans = instrumenter(decomp, arts[1])
        with self.assertRaises(RefusBloc) as ctx:
            executer_blocs("", "identite,flou,preuve", decomp=decomp, entree=entree_sans)
        self.assertEqual(ctx.exception.code, "RSN_ENTREE")
        with self.assertRaises(RefusBloc) as ctx:
            executer_blocs("", "identite,flou", decomp=decomp, entree=entree)
        self.assertEqual(ctx.exception.code, "RSN_ENTREE")

    def test_manifeste_rsn_declare_preuve(self):
        manifeste = {
            "format": "DRVM", "version": 0, "model": {"name": "rsn-preuve-test"},
            "graph": {"blocks": [{"id": "b0", "kind": "input", "inputs": [], "outputs": []}],
                      "regions": [{"id": "r0", "blocks": ["b0"]}], "routes": [],
                      "heads": [], "thought": None, "bridge": None},
            "execution": {"activation": "DRVF", "placement": "local"},
            "tensors": [],
            "rsn": {"schema": "RSN", "version": 0, "ports": [],
                    "blocs": [{"id": "m_identite", "kind": "identite"},
                              {"id": "m_flou", "kind": "flou"},
                              {"id": "m_preuve", "kind": "preuve"}]},
        }
        drvm._valide(manifeste)
        mauvais = json.loads(json.dumps(manifeste))
        mauvais["rsn"]["blocs"][2]["kind"] = "magique"
        with self.assertRaises(drvm.DRVMError):
            drvm._valide(mauvais)

    @unittest.skipUnless(RUST_BIN.exists(), "binaire Rust absent")
    def test_rust_execute_preuve_parite(self):
        from tools.rsn_codec import canonique
        with tempfile.TemporaryDirectory() as tmp:
            t = pathlib.Path(tmp)
            def rust_preuve(entree):
                (t / "in.json").write_text(json.dumps(entree, ensure_ascii=False), encoding="utf-8")
                p = subprocess.run(
                    [str(RUST_BIN), "--rsn-preuve", str(t / "in.json")],
                    capture_output=True, text=True)
                return p
            # 42 entrées du corpus : verdict, code et trace identiques à Python
            for e in self.entrees:
                proj = _proj(e)
                p = rust_preuve(proj)
                self.assertEqual(p.returncode, 0, p.stderr)
                out = json.loads(p.stdout)
                py = executer_preuve(proj)
                self.assertEqual(out["preuve"], py["sorties"]["preuve"], e["nom"])
                self.assertEqual(out["trace"], py["trace"], e["nom"])
                self.assertEqual(out["preuve"]["verdict"], e["verdict"], e["nom"])
            # 36 preuves altérées : jamais acceptées, parité de code
            alt = 0
            for e in self.entrees:
                if e["verdict"] != "accepte":
                    continue
                proj = _proj(e)
                b = bytearray.fromhex(proj["preuve_hex"])
                b[0] ^= 0x01
                proj["preuve_hex"] = b.hex()
                p = rust_preuve(proj)
                self.assertEqual(p.returncode, 0, p.stderr)
                out = json.loads(p.stdout)
                ref = juger(proj, self.noyau)
                self.assertEqual((out["preuve"]["verdict"], out["preuve"]["code"]),
                                 (ref["verdict"], ref["code"]))
                self.assertNotEqual(out["preuve"]["verdict"], "accepte")
                alt += 1
            self.assertEqual(alt, 36)
            # 6 refus typés du contrat : mêmes codes, verdict refus
            p0 = _proj(self.entrees[0])
            cas = [
                ({"preuve_hex": "zz", "type_hex": "", "empreinte": ""}, "PREUVE_ENTREE"),
                ({"preuve_hex": "zz", "type_hex": "0100", "empreinte": "x"}, "PREUVE_DECODE"),
                ({**p0, "empreinte": "0" * 64}, "PREUVE_EMPREINTE"),
                ({"preuve_hex": p0["preuve_hex"], "type_hex": "0000",
                  "empreinte": p0["empreinte"]}, "PREUVE_TYPE_OUVERT"),
                ({"preuve_hex": "0000", "type_hex": "0100", "empreinte": "x"},
                 "PREUVE_OUVERTE"),
                ({"preuve_hex": p0["preuve_hex"], "type_hex": "06",
                  "empreinte": p0["empreinte"]}, "PREUVE_TYPE_MAL_FORME"),
            ]
            for entree, code in cas:
                p = rust_preuve(entree)
                self.assertEqual(p.returncode, 0, p.stderr)
                out = json.loads(p.stdout)
                py = executer_preuve(entree)["sorties"]["preuve"]
                self.assertEqual(out["preuve"], py)
                self.assertEqual(out["preuve"]["verdict"], "refus")
                self.assertEqual(out["preuve"]["code"], code)
            # clé inconnue : refus processus PREUVE_CLE (code 3)
            p = rust_preuve({**p0, "extra": 1})
            self.assertEqual(p.returncode, 3)
            self.assertIn("REFUS RSN : PREUVE_CLE", p.stderr)
            # document RSN valide lié par sha256 ; falsifié -> RSN_HASH (code 3)
            doc = json.loads((RACINE / "reports/format-rsn.json").read_text(encoding="utf-8"))[
                "documents"]["1"]
            p = rust_preuve({"rsn": doc, "preuve": p0})
            self.assertEqual(p.returncode, 0, p.stderr)
            out = json.loads(p.stdout)
            py = executer_preuve({"rsn": doc, "preuve": p0})["sorties"]["preuve"]
            self.assertEqual(out["preuve"], py)
            self.assertEqual(out["preuve"]["rsn_sha256"], doc["sha256"])
            faux = json.loads(json.dumps(doc))
            faux["sha256"] = "0" * 64
            p = rust_preuve({"rsn": faux, "preuve": p0})
            self.assertEqual(p.returncode, 3)
            self.assertIn("RSN_HASH", p.stderr)
            # composition identite,flou,preuve sur les 3 articles DUDH
            textes = {}
            with open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8") as f:
                for ligne in f:
                    d = json.loads(ligne)
                    if d.get("iso3") == "eng" and d.get("art") in (1, 2, 3):
                        textes[d["art"]] = d["texte"]
            decomp, _ = charger_instrument()
            for art in (1, 2, 3):
                inst = instrumenter(decomp, textes[art])
                struct = {
                    "atomes": inst["comptes"], "ordre": inst["sequence"],
                    "niveaux": inst["roles"], "degres": inst["degres"],
                    "inconnus": inst["inconnus"], "contenus": inst["contenus"],
                    "confiance": round(sum(inst["confiances"]) / len(inst["confiances"]), 4)
                    if inst["confiances"] else None,
                    "fonction": round((inst["jetons"] - inst["contenus"])
                                      / max(inst["jetons"], 1), 4),
                    "langue": "eng",
                }
                base = executer_blocs("", "identite,flou", decomp=decomp, entree=dict(struct))
                comp_struct = dict(struct)
                comp_struct["preuve"] = p0
                py = executer_blocs("", "identite,flou,preuve", decomp=decomp,
                                    entree=dict(comp_struct))
                (t / "comp.json").write_text(json.dumps(comp_struct, ensure_ascii=False),
                                             encoding="utf-8")
                p = subprocess.run(
                    [str(RUST_BIN), "--rsn-entree", str(t / "comp.json"),
                     "--rsn-blocs", "identite,flou,preuve"],
                    capture_output=True, text=True)
                self.assertEqual(p.returncode, 0, p.stderr)
                self.assertEqual(p.stdout.rstrip("\n"), canonique(py["doc"]), f"art {art}")
                lig = [l for l in p.stderr.splitlines() if l.startswith("RSN TRACE : ")]
                self.assertEqual(len(lig), 1)
                trace = json.loads(lig[0].split("RSN TRACE : ", 1)[1])
                self.assertEqual(trace, py["trace"], f"art {art}")
                self.assertEqual(py["doc"], base["doc"], f"art {art}")
                out = py["sorties"]["preuve"]
                self.assertEqual(out["verdict"], "accepte")
                self.assertTrue(out["rsn_valide"])
                self.assertEqual(out["rsn_sha256"], py["doc"]["sha256"])
            # preuve absente en composition -> RSN_ENTREE (code 3) ; kind inconnu -> RSN_BLOC
            (t / "sans.json").write_text(json.dumps({
                "atomes": {"∃": 1}, "ordre": "∃", "niveaux": ["a"],
                "degres": {"∃": 1.0}, "inconnus": 0, "contenus": 1},
                ensure_ascii=False), encoding="utf-8")
            p = subprocess.run(
                [str(RUST_BIN), "--rsn-entree", str(t / "sans.json"),
                 "--rsn-blocs", "identite,flou,preuve"],
                capture_output=True, text=True)
            self.assertEqual(p.returncode, 3)
            self.assertIn("REFUS RSN : RSN_ENTREE (clé absente : preuve)", p.stderr)
            p = subprocess.run(
                [str(RUST_BIN), "--rsn-entree", str(t / "sans.json"),
                 "--rsn-blocs", "identite,flou,magique"],
                capture_output=True, text=True)
            self.assertEqual(p.returncode, 3)
            self.assertIn("REFUS RSN : RSN_BLOC", p.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
