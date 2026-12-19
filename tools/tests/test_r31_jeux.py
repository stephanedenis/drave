"""Tests rapides (<10 s) de R31 étape 1 — jeux de restitution SFT.

Couvre le partage par document, l'absence de fuite et de doublon, les clés JSONL,
les quatre instructions, les contrôles négatifs marqués (closed_book, wrong_gist),
la déterminisme, l'écriture JSON strict et la CLI sur un corpus factice temporaire.
Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
for _p in (RACINE, RACINE / "tools"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import r31_jeux as r31  # noqa: E402


def corpus_factice(dossier: pathlib.Path, n: int = 140) -> pathlib.Path:
    paras = []
    for i in range(n):
        paras.append(
            f"Paragraphe {i} du récit témoin : la lumière tombe sur les toits de la vieille "
            f"ville et les voyageurs observent le fleuve avec attention. Chaque phrase décrit "
            f"un décor paisible, sans aucun code ni aucune maison nommée dans ce passage. "
            f"Le texte reste indépendant des autres paragraphes pour le test numéro {i}."
        )
    chemin = dossier / "corpus_factice.txt"
    chemin.write_text("\n\n".join(paras) + "\n", encoding="utf-8")
    return chemin


class TestR31Jeux(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dossier = pathlib.Path(self.tmp.name)
        self.corpus = corpus_factice(self.dossier)
        self.res = r31.generer(
            corpus=self.corpus, documents=9, val=2, test=2,
            sec_min=5, sec_max=6, pps=2, graine=7,
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_structure_partage_cles_et_sorties(self) -> None:
        docs = self.res["documents"]
        ex = self.res["exemples"]
        st = self.res["stats"]
        self.assertEqual(len(docs), 9)
        self.assertEqual(len(ex), 36)
        self.assertEqual(st["documents"]["par_split"], {"train": 5, "val": 2, "test": 2})
        self.assertEqual(st["exemples"]["par_split"], {"train": 20, "val": 8, "test": 8})
        self.assertEqual(st["exemples"]["par_tache"],
                         {"repondre": 9, "resumer": 9, "extraire": 9, "refuser": 9})
        self.assertTrue(all(st["controles_ok"].values()), st["controles_ok"])
        for v in st["fuite"].values():
            self.assertEqual(v, 0)
        for v in st["doublons"].values():
            self.assertEqual(v, 0)

        doc_par_id = {d["id"]: d for d in docs}
        vus_ids = set()
        for e in ex:
            self.assertTrue(set(r31.CHAMPS_EXEMPLE) <= set(e), e.keys())
            self.assertNotIn(e["id"], vus_ids)
            vus_ids.add(e["id"])
            doc = doc_par_id[e["doc_id"]]
            self.assertEqual(e["split"], doc["split"])
            self.assertEqual(e["source_hash"], doc["source_hash"])
            self.assertIsNone(e["controle_negatif"])
            cite = f"(section {doc['section_fait']})"
            if e["tache"] == "refuser":
                self.assertEqual(e["citation"], "aucune")
            else:
                self.assertEqual(e["citation"], cite)
            if e["tache"] == "repondre":
                self.assertIn(doc["fait"], e["sortie"])
                self.assertIn(cite, e["sortie"])
            elif e["tache"] == "resumer":
                self.assertIn(doc["fait"], e["sortie"])
                self.assertIn(cite, e["sortie"])
                self.assertLessEqual(len(e["sortie"].split()), 30)
            elif e["tache"] == "extraire":
                self.assertEqual(e["sortie"], doc["phrase_fait"])
                self.assertIn(e["sortie"], e["entree"])
            else:
                self.assertEqual(e["sortie"], "inconnu")
                self.assertEqual(e["citation"], "aucune")
                self.assertNotIn(doc["nom_absent"].lower(),
                                 r31.texte_document(doc["sections"]).lower())

    def test_determinisme(self) -> None:
        res2 = r31.generer(
            corpus=self.corpus, documents=9, val=2, test=2,
            sec_min=5, sec_max=6, pps=2, graine=7,
        )
        self.assertEqual(res2["stats"], self.res["stats"])
        self.assertEqual(
            [(e["id"], e["entree"], e["sortie"], e["citation"]) for e in res2["exemples"]],
            [(e["id"], e["entree"], e["sortie"], e["citation"]) for e in self.res["exemples"]],
        )
        res3 = r31.generer(
            corpus=self.corpus, documents=9, val=2, test=2,
            sec_min=5, sec_max=6, pps=2, graine=8,
        )
        self.assertNotEqual(res3["exemples"][0]["entree"], self.res["exemples"][0]["entree"])

    def test_controles_negatifs(self) -> None:
        neg = self.res["negatifs"]
        st = self.res["stats"]
        self.assertEqual(len(neg), 18)
        self.assertEqual(st["controle_negatif"]["closed_book"]["n"], 9)
        self.assertEqual(st["controle_negatif"]["wrong_gist"]["n"], 9)
        self.assertEqual(st["controle_negatif"]["closed_book"]["codes_entree"], 0)
        self.assertEqual(st["controle_negatif"]["closed_book"]["code_cible_dans_entree"], 0)
        self.assertEqual(st["controle_negatif"]["wrong_gist"]["code_cible_dans_entree"], 0)
        self.assertEqual(st["controle_negatif"]["wrong_gist"]["entree_contient_un_autre_code"], 9)
        docs = {d["id"]: d for d in self.res["documents"]}
        for n in neg:
            self.assertIn(n["controle_negatif"], ("closed_book", "wrong_gist"))
            self.assertEqual(n["sortie"], "inconnu")
            self.assertEqual(n["citation"], "aucune")
            self.assertNotIn(n["code_cible"], n["entree"])
            self.assertIn(n["split"], r31.SPLITS)
            if n["controle_negatif"] == "closed_book":
                self.assertNotIn("Document :", n["entree"])
                self.assertIsNone(n["gist"])
                self.assertEqual(re.findall(r"\b[A-Z]{2}-\d{3}\b", n["entree"]), [])
            else:
                autre = docs[n["gist_doc_id"]]
                self.assertNotEqual(autre["id"], n["doc_id"])
                self.assertEqual(autre["split"], n["split"])
                self.assertEqual(n["gist_source_hash"], autre["source_hash"])
                autre_code = doc_code(autre)
                self.assertIn(autre_code, n["entree"])
                self.assertNotEqual(autre_code, n["code_cible"])

    def test_ecriture_json_strict_et_cli(self) -> None:
        out = self.dossier / "sorties"
        js = self.dossier / "stats.json"
        res = r31.ecrire_sorties(self.res, dossier=out, chemin_json=js, date="2026-01-01")
        self.assertEqual(res["schema"], "drave.r31-jeux")
        compter = {}
        for split in r31.SPLITS:
            lignes = (out / f"{split}.jsonl").read_text(encoding="utf-8").splitlines()
            compter[split] = len(lignes)
            for ligne in lignes:
                e = json.loads(ligne)
                self.assertTrue(set(r31.CHAMPS_EXEMPLE) <= set(e))
        self.assertEqual(compter, {"train": 20, "val": 8, "test": 8})
        negl = (out / "controles_negatifs.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(negl), 18)
        charge = json.loads(js.read_text(encoding="utf-8"))
        json.dumps(charge, ensure_ascii=False, allow_nan=False)
        self.assertTrue(all(charge["stats"]["controles_ok"].values()))

        sortie_cli = self.dossier / "cli"
        js_cli = self.dossier / "cli.json"
        cmd = [
            sys.executable, str(RACINE / "tools/r31_jeux.py"),
            "--corpus", str(self.corpus), "--documents", "7", "--val", "2",
            "--test", "2", "--sections-min", "5", "--sections-max", "6",
            "--paras-section", "2", "--graine", "3", "--sortie", str(sortie_cli),
            "--json", str(js_cli), "--date", "2026-01-01",
        ]
        proc = subprocess.run(cmd, cwd=str(RACINE), capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((sortie_cli / "train.jsonl").exists())
        self.assertTrue(all(json.loads(js_cli.read_text(encoding="utf-8"))
                            ["stats"]["controles_ok"].values()))

    def test_livrables_si_presents(self) -> None:
        js = RACINE / "reports/r31-jeux.json"
        if not js.exists():
            self.skipTest("reports/r31-jeux.json absent")
        charge = json.loads(js.read_text(encoding="utf-8"))
        json.dumps(charge, ensure_ascii=False, allow_nan=False)
        self.assertEqual(charge["schema"], "drave.r31-jeux")
        st = charge["stats"]
        self.assertTrue(all(st["controles_ok"].values()), st["controles_ok"])
        self.assertEqual(st["documents"]["total"], 36)
        self.assertEqual(st["exemples"]["total"], 144)
        self.assertEqual(st["fuite"]["codes_fait_test_dans_train"], 0)


def doc_code(doc: dict) -> str:
    return doc["fait"]
