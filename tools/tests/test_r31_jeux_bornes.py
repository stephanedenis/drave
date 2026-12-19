"""Tests rapides (<10 s) de R31 étape 1b — jeux de restitution SFT bornés.

Couvre : même documents/splits et mêmes champs que R31, entrées bornées (gist + région
≤ budget), présence du gist/de la phrase du fait/de la citation, contrôles négatifs
closed_book et wrong_gist conservés, 0 partage / 0 fuite / 0 doublon, décompte des jetons,
critères pré-enregistrés, déterminisme, JSON strict et intégrité des livrables.
Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

import hashlib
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
import r31_jeux_bornes as rb  # noqa: E402

RE_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")


def corpus_factice(dossier: pathlib.Path, n: int = 330) -> pathlib.Path:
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


class TestR31JeuxBornes(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dossier = pathlib.Path(self.tmp.name)
        self.corpus = corpus_factice(self.dossier)
        self.kwargs = dict(
            corpus=self.corpus, documents=9, val=2, test=2,
            sec_min=8, sec_max=12, pps=3, graine=7,
        )
        self.res = rb.generer_bornes(**self.kwargs)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_structure_budget_jetons_et_criteres(self) -> None:
        docs = self.res["documents"]
        ex = self.res["exemples"]
        neg = self.res["negatifs"]
        st = self.res["stats"]
        self.assertEqual(len(docs), 9)
        self.assertEqual(len(ex), 36)
        self.assertEqual(len(neg), 18)
        self.assertEqual(st["documents"]["par_split"], {"train": 5, "val": 2, "test": 2})
        self.assertEqual(st["exemples"]["par_split"], {"train": 20, "val": 8, "test": 8})
        self.assertTrue(all(st["controles_ok"].values()), st["controles_ok"])
        self.assertTrue(st["criteres"]["tous_ok"],
                        [k for k, v in st["criteres"]["ok"].items() if not v])
        self.assertFalse(st["criteres"]["pre_enregistres_utilises"])
        bor = st["bornes"]
        j = bor["jetons"]
        self.assertLessEqual(j["exemples"]["max"], 900)
        self.assertLessEqual(j["exemples"]["moyen"], 650)
        self.assertGreaterEqual(j["reduction_moyenne_vs_document"], 0.80)
        self.assertLessEqual(bor["controles_negatifs_jetons_max"], 900)
        self.assertEqual(j["exemples"]["n"], 36)
        self.assertEqual(j["document_entier_r31"]["n"], 36)
        self.assertEqual(bor["partage_entrees_bornes"], 0)
        self.assertEqual(bor["codes_test_dans_train_entrees"], 0)
        self.assertEqual(bor["gist_present"], 36)
        self.assertEqual(bor["phrase_fait_presente"], 36)
        self.assertEqual(bor["citation_presente"], 36)
        self.assertEqual(bor["citation_coherente_section_fait"], 27)
        self.assertEqual(bor["entree_plus_courte_que_document"], 36)
        for v in st["fuite"].values():
            self.assertEqual(v, 0)
        for v in st["doublons"].values():
            self.assertEqual(v, 0)
        doc_par_id = {d["id"]: d for d in docs}
        for e in ex:
            self.assertEqual(set(e), set(r31.CHAMPS_EXEMPLE))
            self.assertLessEqual(rb.compter_jetons(e["entree"]), 900)
            d = doc_par_id[e["doc_id"]]
            self.assertIn(rb.gist_borne(d), e["entree"])
            self.assertIn(d["phrase_fait"], e["entree"])
            if e["tache"] != "refuser":
                self.assertEqual(e["citation"], f"(section {d['section_fait']})")
                self.assertIn(f"Section {d['section_fait']}.", e["entree"])

    def test_memes_documents_champs_et_instructions_que_r31(self) -> None:
        base = r31.generer(**self.kwargs)
        orig = {e["id"]: e for e in base["exemples"]}
        cles_new = sorted((d["id"], d["source_hash"], d["split"])
                          for d in self.res["documents"])
        cles_base = sorted((d["id"], d["source_hash"], d["split"])
                           for d in base["documents"])
        self.assertEqual(cles_new, cles_base)
        self.assertEqual(len(self.res["exemples"]), len(orig))
        for e in self.res["exemples"]:
            o = orig[e["id"]]
            for k in set(e) | set(o):
                if k != "entree":
                    self.assertEqual(e[k], o[k], (e["id"], k))
            self.assertEqual(e["tache"], o["tache"])
            self.assertEqual(e["instruction"], o["instruction"])
            self.assertEqual(e["sortie"], o["sortie"])
            q_new = e["entree"].split("\n\nQuestion : ", 1)[1]
            q_old = o["entree"].split("\n\nQuestion : ", 1)[1]
            self.assertEqual(q_new, q_old)

    def test_controles_negatifs_et_refus(self) -> None:
        ex = self.res["exemples"]
        neg = self.res["negatifs"]
        docs = {d["id"]: d for d in self.res["documents"]}
        ref = [e for e in ex if e["tache"] == "refuser"]
        self.assertEqual(len(ref), 9)
        for e in ref:
            contexte = e["entree"].split("\n\nQuestion : ", 1)[0]
            self.assertNotIn(docs[e["doc_id"]]["nom_absent"].lower(), contexte.lower())
            self.assertEqual(e["sortie"], "inconnu")
            self.assertEqual(e["citation"], "aucune")
        for n in neg:
            self.assertIn(n["controle_negatif"], ("closed_book", "wrong_gist"))
            self.assertEqual(n["sortie"], "inconnu")
            self.assertLessEqual(rb.compter_jetons(n["entree"]), 900)
            codes = RE_CODE.findall(n["entree"])
            self.assertNotIn(n["code_cible"], n["entree"])
            if n["controle_negatif"] == "closed_book":
                self.assertEqual(codes, [])
                self.assertTrue(n["entree"].startswith("Question : "))
            else:
                self.assertEqual(n["tache"], "repondre")
                self.assertTrue(codes, n["id"])
                self.assertTrue(all(c != n["code_cible"] for c in codes))
                self.assertIn(docs[n["gist_doc_id"]]["fait"], n["entree"])

    def test_cli_determinisme_et_json_strict(self) -> None:
        scripts = []
        for k in (1, 2):
            dossier = self.dossier / f"run{k}"
            js = dossier / "reports.json"
            cmd = [
                sys.executable, str(RACINE / "tools/r31_jeux_bornes.py"),
                "--corpus", str(self.corpus), "--documents", "9", "--val", "2",
                "--test", "2", "--sections-min", "8", "--sections-max", "12",
                "--paras-section", "3", "--graine", "7", "--date", "2026-12-18",
                "--sortie", str(dossier / "work"), "--json", str(js),
            ]
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            self.assertEqual(p.returncode, 0, p.stderr)
            charge = json.loads(js.read_text(encoding="utf-8"))
            json.dumps(charge, ensure_ascii=False, allow_nan=False)
            self.assertEqual(charge["schema"], "drave.r31-jeux-bornes")
            self.assertEqual(charge["version"], 1)
            self.assertEqual(charge["date"], "2026-12-18")
            self.assertTrue(charge["stats"]["criteres"]["tous_ok"])
            self.assertEqual(charge["fichiers"]["train.jsonl"]["lignes"], 20)
            self.assertEqual(charge["fichiers"]["val.jsonl"]["lignes"], 8)
            self.assertEqual(charge["fichiers"]["test.jsonl"]["lignes"], 8)
            self.assertEqual(charge["fichiers"]["controles_negatifs.jsonl"]["lignes"], 18)
            scripts.append(charge["fichiers"])
        self.assertEqual(scripts[0], scripts[1])

    def test_budget_borne_respecte(self) -> None:
        d = self.res["documents"][0]
        txt = rb.contexte_borne(d, "Question ?", budget=400)
        self.assertLessEqual(rb.compter_jetons(txt), 400)
        self.assertIn(rb.gist_borne(d), txt)

    def test_livrables_si_presents(self) -> None:
        js = RACINE / "reports/r31-jeux-bornes.json"
        if not js.exists():
            self.skipTest("reports/r31-jeux-bornes.json absent")
        charge = json.loads(js.read_text(encoding="utf-8"))
        json.dumps(charge, ensure_ascii=False, allow_nan=False)
        self.assertEqual(charge["schema"], "drave.r31-jeux-bornes")
        self.assertEqual(charge["version"], 1)
        st = charge["stats"]
        cri = st["criteres"]
        self.assertTrue(cri["tous_ok"], [k for k, v in cri["ok"].items() if not v])
        self.assertTrue(cri["pre_enregistres_utilises"])
        self.assertEqual(cri["pre_enregistres"], rb.CRITERES_PRE_ENREGISTRES)
        self.assertEqual(cri["sha256"], rb.hache_criteres(rb.CRITERES_PRE_ENREGISTRES))
        self.assertEqual(st["documents"]["total"], 36)
        self.assertEqual(st["exemples"]["total"], 144)
        self.assertEqual(st["documents"]["par_split"],
                         {"train": 24, "val": 6, "test": 6})
        bor = st["bornes"]
        self.assertEqual(bor["jetons"]["exemples"]["max"], 877)
        self.assertEqual(bor["jetons"]["exemples"]["moyen"], 569.2)
        self.assertEqual(st["controle_negatif"]["closed_book"]["n"], 36)
        self.assertEqual(st["controle_negatif"]["wrong_gist"]["n"], 36)
        for k, v in st["fuite"].items():
            self.assertEqual(v, 0, k)
        for k, v in st["doublons"].items():
            self.assertEqual(v, 0, k)
        work = RACINE / "work/r31-jeux-bornes"
        for nom, info in charge["fichiers"].items():
            texte = (work / nom).read_text(encoding="utf-8")
            self.assertEqual(hashlib.sha256(texte.encode("utf-8")).hexdigest(),
                             info["sha256"], nom)
            self.assertEqual(len(texte.splitlines()), info["lignes"], nom)
        orig_dir = RACINE / "work/r31-jeux"
        if orig_dir.exists():
            def signatures(dossier: pathlib.Path) -> set[tuple]:
                out = set()
                for split in ("train", "val", "test"):
                    for ligne in (dossier / f"{split}.jsonl").read_text(
                            encoding="utf-8").splitlines():
                        e = json.loads(ligne)
                        out.add((e["doc_id"], e["source_hash"], e["split"]))
                return out
            self.assertEqual(signatures(work), signatures(orig_dir))


if __name__ == "__main__":
    unittest.main()
