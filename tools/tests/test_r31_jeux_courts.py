"""Tests CPU (< 5 s) de tools/r31_jeux_courts.py : invariants, budget octets, JSON strict, baseline."""
from __future__ import annotations

import json
import pathlib
import re
import statistics
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r31_baseline as rb  # noqa: E402
import r31_jeux_courts as jc  # noqa: E402

ATTENDU = {"train": 96, "val": 24, "test": 24, "controles_negatifs": 72}
CHAMPS_GELS = (
    "id", "tache", "instruction", "question", "sortie", "citation",
    "source_hash", "split", "doc_id", "section_fait", "code_attendu",
    "controle_negatif",
)


def charger_strict(chemin):
    with open(chemin, encoding="utf-8") as f:
        texte = f.read()
    return [
        json.loads(
            ligne,
            parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)),
        )
        for ligne in texte.splitlines() if ligne.strip()
    ]


def charger_json_strict(chemin):
    return json.loads(
        pathlib.Path(chemin).read_text(encoding="utf-8"),
        parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)),
    )


def prompt_octets(row):
    return len(("Q: " + row["instruction"] + "\n" + row["entree"] + "\nR:").encode("utf-8"))


def contexte(entree):
    if "\n\nQuestion : " not in entree:
        return ""
    return entree.split("\n\nQuestion : ", 1)[0]


class TestR31JeuxCourts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        tmp = pathlib.Path(cls.tmp.name)
        cls.sortie = tmp / "work-courts"
        cls.json_path = tmp / "r31-jeux-courts.json"
        cls.res = jc.generer(
            source=jc.SOURCE_DEFAUT, sortie=cls.sortie,
            prereg=jc.PREREG_DEFAUT, json_path=cls.json_path,
            date=jc.DATE_DEFAUT,
        )
        cls.rapport = charger_json_strict(cls.json_path)
        cls.src = {
            n: charger_strict(jc.SOURCE_DEFAUT / f"{n}.jsonl") for n in jc.NOMS
        }
        cls.dst = {
            n: charger_strict(cls.sortie / f"{n}.jsonl") for n in jc.NOMS
        }

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_preregistrement_avant_generation(self):
        prereg = jc.PREREG_DEFAUT
        self.assertTrue(prereg.exists())
        texte = prereg.read_text(encoding="utf-8")
        self.assertIn(jc.MARQUEUR_PREREG, texte)
        self.assertIn("1 024", texte)
        self.assertIn("Critères de validité", texte)
        sortie_ws = jc.SORTIE_DEFAUT
        for nom in jc.NOMS:
            chemin = sortie_ws / f"{nom}.jsonl"
            self.assertTrue(chemin.exists(), nom)
            self.assertLessEqual(prereg.stat().st_mtime, chemin.stat().st_mtime)
        self.assertLessEqual(
            prereg.stat().st_mtime,
            (RACINE / "reports" / "r31-jeux-courts.json").stat().st_mtime,
        )
        # pré-enregistrement absent : refus avant toute écriture
        sortie2 = pathlib.Path(self.tmp.name) / "refus"
        with self.assertRaises(SystemExit):
            jc.generer(
                source=jc.SOURCE_DEFAUT, sortie=sortie2,
                prereg=pathlib.Path(self.tmp.name) / "absent.md",
                json_path=pathlib.Path(self.tmp.name) / "refus.json",
            )
        self.assertFalse(sortie2.exists())

    def test_invariants_documentaires_et_budget(self):
        for nom, attendu in ATTENDU.items():
            self.assertEqual(len(self.dst[nom]), attendu, nom)
        src_par_id = {r["id"]: r for nom in jc.NOMS for r in self.src[nom]}
        dst_par_id = {r["id"]: r for nom in jc.NOMS for r in self.dst[nom]}
        self.assertEqual(set(src_par_id), set(dst_par_id))
        for split in ("train", "val", "test"):
            self.assertEqual(
                {r["doc_id"] for r in self.dst[split]},
                {r["doc_id"] for r in self.src[split]},
            )
        tailles = []
        lignes = []
        for nom in jc.NOMS:
            for a, b in zip(self.src[nom], self.dst[nom]):
                self.assertEqual(a["id"], b["id"])
                for cle in CHAMPS_GELS:
                    self.assertEqual(a.get(cle), b.get(cle), (b["id"], cle))
                self.assertEqual(
                    {k: v for k, v in a.items() if k not in ("entree", "gist")},
                    {k: v for k, v in b.items() if k not in ("entree", "gist")},
                    b["id"],
                )
                n = prompt_octets(b)
                self.assertLessEqual(n, 1024, b["id"])
                tailles.append(n)
                lignes.append((a, b))
        self.assertEqual(len(tailles), 216)
        self.assertEqual(max(tailles), 1022)
        self.assertEqual(self.rapport["stats"]["octets"]["prompts"]["max"],
                         max(tailles))
        self.assertAlmostEqual(
            statistics.mean(tailles),
            self.rapport["stats"]["octets"]["prompts"]["moyen"], places=1)
        self.assertEqual(
            self.rapport["stats"]["octets"]["troncatures"]["n_lignes_tronquees"],
            15,
        )
        for a, b in lignes:
            ctrl = b.get("controle_negatif")
            if ctrl == "closed_book":
                self.assertNotIn("Gist :", b["entree"])
                self.assertEqual(b["entree"], a["entree"])
                self.assertEqual(b["gist"], "")
                continue
            ctx = contexte(b["entree"])
            self.assertEqual(len(re.findall(r"(?:^|\n\n)Section \d+\.", ctx)), 1)
            gist = b["gist"]
            self.assertTrue(gist)
            self.assertIn(gist, b["entree"])
            self.assertTrue(ctx.startswith("Gist :\n\nSection "))
            m_fait = jc.RE_FAIT.search(gist)
            self.assertIsNotNone(m_fait, b["id"])
            self.assertIn(m_fait.group(0), ctx)
            dist = jc.jd.phrase_distractrice(jc.jd.doc_num(b["doc_id"]))
            self.assertIn(dist, ctx, b["id"])
            ma = jc.RE_ANTECEDENT.search(a["gist"])
            if ma:
                self.assertIn(ma.group(0), ctx, b["id"])
            if b["tache"] == "extraire" and ctrl is None:
                self.assertIn(b["sortie"], ctx, b["id"])
            if ctrl == "wrong_gist":
                self.assertNotIn(str(b["code_cible"]), b["entree"], b["id"])
                self.assertTrue(any(c != b["code_cible"]
                                    for c in jc.RE_CODE.findall(b["entree"])))
            if b["tache"] == "refuser" and ctrl is None:
                x = jc.jd.extraire_maison_question(b["question"])
                self.assertNotIn(x.casefold(), ctx.casefold(), b["id"])
        ids = [r["id"] for nom in jc.NOMS for r in self.dst[nom]]
        self.assertEqual(len(ids), len(set(ids)))
        sigs = [(r["instruction"], r["question"], r["entree"], r["sortie"])
                for nom in jc.NOMS for r in self.dst[nom]]
        self.assertEqual(len(sigs), len(set(sigs)))
        f = self.rapport["stats"]["fuite"]
        for cle in ("documents_partages", "source_hash_partages",
                    "paragraphes_sources_partages", "gists_partages",
                    "codes_test_dans_train", "codes_val_dans_train",
                    "codes_test_dans_val", "codes_fait_test_dans_train",
                    "codes_fait_test_dans_train_fichier",
                    "partage_entrees_courtes", "partage_gists_courts"):
            self.assertEqual(f[cle], 0, cle)
        self.assertTrue(self.rapport["stats"]["criteres"]["tous_ok"])
        self.assertEqual(self.rapport["stats"]["criteres"]["nb_ok"],
                         self.rapport["stats"]["criteres"]["nb_criteres"])

    def test_baseline_test_controles_et_attendus(self):
        t_global, t_tache, _ = rb.evaluer_exemples(self.dst["test"])
        self.assertEqual(t_global["exactitude"]["ok"], 6)
        self.assertEqual(t_global["format"]["ok"], 24)
        self.assertEqual(t_global["citation"]["ok"], 6)
        self.assertEqual(t_tache["refuser"]["exactitude"]["ok"], 6)
        for tache in ("repondre", "resumer", "extraire"):
            self.assertEqual(t_tache[tache]["exactitude"]["ok"], 0, tache)
        c_global, _, _ = rb.evaluer_exemples(self.dst["controles_negatifs"])
        self.assertEqual(c_global["exactitude"]["ok"], 72)
        self.assertEqual(c_global["codes_emis"], 0)
        self.assertEqual(c_global["code_cible_emis"], 0)
        d = self.rapport["baseline"]["donnees"]
        self.assertEqual(d["test"]["global"]["exactitude"]["ok"], 6)
        self.assertEqual(d["controles_negatifs"]["global"]["exactitude"]["ok"], 72)
        self.assertEqual(d["controles_negatifs"]["global"]["codes_emis"], 0)
        self.assertFalse(d["verdict"]["criteres_ok"])
        self.assertTrue(self.rapport["verdict"]["donnees_ok"])
        self.assertTrue(self.rapport["verdict"]["controle_negatif_baseline_ok"])
        self.assertTrue(self.rapport["verdict"]["baseline_exactitude_test_attendue_ok"])
        self.assertEqual(self.rapport["baseline"]["code_retour"], 1)

    def test_json_strict_et_sorties_workspace(self):
        for nom, attendu in ATTENDU.items():
            chemin = jc.SORTIE_DEFAUT / f"{nom}.jsonl"
            self.assertTrue(chemin.exists(), nom)
            rows = charger_strict(chemin)
            self.assertEqual(len(rows), attendu, nom)
            self.assertEqual(rows, self.dst[nom], nom)
        rapport = charger_json_strict(RACINE / "reports" / "r31-jeux-courts.json")
        self.assertEqual(rapport["schema"], "drave.r31-jeux-courts")
        self.assertEqual(rapport["version"], 1)
        self.assertTrue(rapport["stats"]["criteres"]["tous_ok"])
        self.assertEqual(
            rapport["stats"]["octets"]["prompts"]["max"], 1022)
        self.assertTrue(rapport["verdict"]["donnees_ok"])
        self.assertTrue(rapport["verdict"]["controle_negatif_baseline_ok"])
        self.assertIn("non mesuré", rapport["verdict"]["resultat_modele"])
        self.assertTrue(rapport["baseline"]["donnees"]["criteres"]["pre_enregistres_utilises"])
        self.assertEqual(rapport["fichiers"]["json"], "reports/r31-jeux-courts.json")


if __name__ == "__main__":
    unittest.main()
