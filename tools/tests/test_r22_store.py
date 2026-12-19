"""Tests CPU (< 30 s) de R2.2 — mémoire épisodique bornée et relecture (tools/r22_store.py).

Couvre : import sans torch/transformers, documents R21 (30 × 12 sections), régions phrases
disjointes + empreintes, magasin borné (K docs / N régions), éviction FIFO/LRU, récupération
BM25 ≥ seuil pré-enregistré, absence de texte stocké, contrôles négatifs, notation héritée,
JSON strict, CLI --unite et erreurs. Aucun modèle n'est chargé, aucun GPU touché, rien n'est
écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import random
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_gist as rg  # noqa: E402
import r22_store as r22  # noqa: E402

BRAS = list(r22.BRAS_CONNUS)


def _strict(txt: str):
    return json.loads(txt, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))


class TestR22Store(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        paras = rg.paragraphes(RACINE / "data/corpus_fr_litterature.txt")
        rng = random.Random(r22.GRAINE_DEFAUT)
        cls.docs50 = [rg.construire_document(paras, i, rng, 12) for i in range(50)]
        cls.docs = cls.docs50[:30]
        cls.sources = r22.sources_documents(cls.docs)
        cls.unite = r22.verifier_unite(cls.docs, BRAS, docs_borne=cls.docs50)

    def test_import_sans_torch_ni_transformers(self):
        code = ("import sys; sys.path.insert(0, 'tools'); import r22_store; "
                "print('torch' in sys.modules, 'transformers' in sys.modules)")
        r = subprocess.run([sys.executable, "-c", code], cwd=str(RACINE),
                           capture_output=True, text=True, timeout=30)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.strip(), "False False")

    def test_documents_r21_et_regions_disjointes(self):
        self.assertEqual(len(self.docs), 30)
        for doc in self.docs:
            self.assertEqual(len(doc["sections"]), 12, doc["id"])
            self.assertEqual(doc["section_fait"], 2, doc["id"])
            self.assertIn(doc["fait"], doc["sections"][1], doc["id"])
            self.assertNotIn(doc["fait"], "\n".join(doc["sections"][:1] + doc["sections"][2:]))
            self.assertEqual(len(doc["distracteurs"]), 5, doc["id"])
            self.assertEqual(len(set(doc["distracteurs"])), 5, doc["id"])
            regions, index = r22.regions_du_document(doc["id"], doc["sections"])
            self.assertTrue(regions, doc["id"])
            source = self.sources[doc["id"]]
            precedent, aires = 0, 0
            for reg in regions:
                self.assertGreaterEqual(reg["offset"], precedent, doc["id"])
                self.assertEqual(set(reg.keys()),
                                 {"region_id", "doc_id", "section", "offset", "longueur",
                                  "empreinte", "etat", "resume", "jetons"})
                self.assertNotIn("texte", reg)
                self.assertTrue(reg["resume"].startswith("cles:"))
                self.assertLessEqual(len(reg["resume"]), 64)
                extrait = source[reg["offset"]:reg["offset"] + reg["longueur"]]
                self.assertEqual(len(extrait), reg["longueur"])
                self.assertEqual(r22.empreinte(extrait), reg["empreinte"])
                precedent = reg["offset"] + reg["longueur"]
                aires += reg["longueur"]
            self.assertEqual(source[precedent:].strip(), "", doc["id"])
            self.assertGreater(aires, 0)
            self.assertTrue(any(r["section"] == 2 and doc["fait"] in source[
                r["offset"]:r["offset"] + r["longueur"]] for r in regions))
            self.assertIn(doc["fait"], source)
            self.assertTrue(index)

    def test_unite_verte_et_json_strict(self):
        u = self.unite
        self.assertEqual(u["schema"], "drave.r22-store-unite")
        self.assertEqual(u["documents"], 30)
        self.assertEqual(u["sections"], 12)
        self.assertEqual(u["bras"], BRAS)
        self.assertTrue(u["controles_verts"], u["echecs"])
        self.assertEqual(u["echecs"], [])
        self.assertTrue(u["regions"]["disjointes"])
        self.assertTrue(u["regions"]["empreintes_ok"])
        self.assertTrue(u["regions"]["couverture_ok"])
        self.assertEqual(u["regions"]["fait_en_section_2"], 30)
        self.assertTrue(u["regions"]["regions_total"] > 3000)
        self.assertTrue(u["magasin"]["eviction"]["ok"])
        b = u["magasin"]["borne_50"]
        self.assertTrue(b["bornes_ok"])
        self.assertLessEqual(b["max_docs"], 4)
        self.assertLessEqual(b["max_regions"], 640)
        self.assertGreater(b["evictions"], 0)
        self.assertTrue(b["document_courant_relisible"])
        self.assertTrue(b["premier_document_evince"])
        self.assertTrue(b["sans_texte_stocke"])
        rec = u["recuperation"]
        self.assertEqual(rec["n"], 30)
        self.assertGreaterEqual(rec["taux"], 0.80)
        self.assertTrue(rec["ok"])
        self.assertTrue(all(u["controles_negatifs"].values()
                            if isinstance(v, bool) else v >= 0
                            for v in u["controles_negatifs"].values()))
        texte = json.dumps(u, ensure_ascii=False, allow_nan=False)
        self.assertEqual(_strict(texte)["schema"], u["schema"])

    def test_magasin_borne_50_et_eviction_fifo_lru(self):
        b = r22.controler_borne_50(self.docs50)
        self.assertTrue(b["bornes_ok"])
        self.assertEqual(b["depassements"], 0)
        self.assertLessEqual(b["max_docs"], 4)
        self.assertLessEqual(b["max_regions"], 640)
        self.assertEqual(b["capacite_docs"], 4)
        self.assertEqual(b["capacite_regions"], 640)
        self.assertGreater(b["evictions"], 0)
        self.assertTrue(b["premier_document_evince"])
        self.assertFalse(b["sans_texte_stocke"] is False)
        ev = r22.controler_eviction(self.docs)
        self.assertTrue(ev["ok"])
        self.assertTrue(ev["fifo_evince_doc0"])
        self.assertTrue(ev["lru_garde_doc0_evince_doc1"])
        self.assertEqual(ev["fifo"]["evictions"], 1)
        self.assertEqual(ev["lru"]["evictions"], 1)
        self.assertLessEqual(ev["borne_regions"]["max_regions"], 200)
        self.assertTrue(ev["borne_regions"]["ok"])
        # borne N régions directement vérifiée sur un magasin K=10, N=200
        mag = r22.MagasinR22(capacite_docs=10, capacite_regions=200, politique="fifo")
        for doc in self.docs[:5]:
            mag.ingerer(doc["id"], doc["sections"])
            self.assertLessEqual(len(mag.regions), 200)
            self.assertLessEqual(len(mag.docs), 10)
        self.assertGreater(mag.evictions, 0)
        self.assertLessEqual(mag.pics["regions"], 200)

    def test_recuperation_prompts_et_couts(self):
        mag = r22.MagasinR22()
        reussis = 0
        for i, doc in enumerate(self.docs):
            mag.ingerer(doc["id"], doc["sections"])
            prompts, metas = r22.construire_bras(
                doc, mag, self.sources, random.Random(r22.GRAINE_DEFAUT + i), BRAS)
            self.assertIn(doc["fait"], prompts["relecture"])
            self.assertIn(doc["fait"], prompts["store_oracle"])
            self.assertIn(doc["fait"], prompts["full2"])
            self.assertNotIn(doc["fait"], prompts["sans_store"])
            self.assertNotIn(doc["fait"], prompts["closed_book"])
            self.assertEqual(prompts["sans_store"], prompts["closed_book"])
            self.assertEqual(prompts["closed_book"], f"Question : {r22.QUESTION}")
            self.assertEqual(metas["store_oracle"]["section_attendue"], 2)
            self.assertEqual(metas["full2"]["section_attendue"], 2)
            self.assertTrue(metas["relecture"]["region_contient_fait"])
            self.assertEqual(metas["relecture"]["region_section"], 2)
            self.assertTrue(prompts["relecture"].startswith("Texte :\n\nSection 2. "))
            self.assertNotEqual(prompts["relecture"], prompts["store_oracle"])
            self.assertLess(len(prompts["relecture"]), len(prompts["store_oracle"]))
            self.assertLess(len(prompts["store_oracle"]), len(prompts["full2"]))
            self.assertEqual(prompts["full2"].count("Section "), 12)
            self.assertEqual(len(metas["relecture"]["region_id"].split("#")), 3)
            reussis += 1 if metas["relecture"]["region_contient_fait"] else 0
        self.assertGreaterEqual(reussis / len(self.docs), r22.SEUIL_RECUPERATION)
        couts = self.unite["couts_caracteres"]
        self.assertLess(couts["relecture"]["caracteres_moyen"],
                        couts["store_oracle"]["caracteres_moyen"])
        self.assertLess(couts["store_oracle"]["caracteres_moyen"],
                        couts["full2"]["caracteres_moyen"])
        self.assertLess(couts["sans_store"]["caracteres_moyen"],
                        couts["relecture"]["caracteres_moyen"])

    def test_magasin_sans_texte_empreintes_et_negatifs(self):
        doc0, doc1 = self.docs[0], self.docs[1]
        sources = {doc0["id"]: self.sources[doc0["id"]],
                   doc1["id"]: self.sources[doc1["id"]]}
        mag = r22.MagasinR22(capacite_docs=1)
        mag.ingerer(doc0["id"], doc0["sections"])
        self.assertTrue(all("texte" not in r for r in mag.regions.values()))
        self.assertTrue(all(len(str(v)) <= 64 for r in mag.regions.values() for v in r.values()))
        hit = mag.interroger(r22.QUESTION, doc_id=doc0["id"])
        self.assertTrue(hit["ok"])
        relu = mag.relire(hit["region_id"], sources)
        self.assertTrue(relu["ok"])
        self.assertIn(doc0["fait"], relu["texte"])
        source_slice = sources[doc0["id"]][relu["offset"]:relu["offset"] + relu["longueur"]]
        self.assertEqual(relu["texte"], source_slice)
        relu2 = mag.relire(hit["region_id"], sources)
        self.assertEqual(relu["texte"], relu2["texte"])
        self.assertEqual([e["op"] for e in mag.trace].count("relire"), 2)
        # empreinte altérée refusée
        pos = relu["offset"]
        alt = "X" if sources[doc0["id"]][pos] != "X" else "Y"
        source_alt = sources[doc0["id"]][:pos] + alt + sources[doc0["id"]][pos + 1:]
        with self.assertRaises(r22.ErreurEmpreinte):
            mag.relire(hit["region_id"], {doc0["id"]: source_alt})
        self.assertEqual(mag.regions[hit["region_id"]]["etat"], "empreinte_ko")
        self.assertTrue(any(e["op"] == "relire" and e.get("raison") == "empreinte_ko"
                            for e in mag.trace))
        # source absente / région absente / mauvais doc / magasin vide / requête vide
        self.assertEqual(mag.relire(hit["region_id"], {})["raison"], "source_absente")
        self.assertEqual(mag.relire("absent#s01#p0001", sources)["raison"], "region_absente")
        self.assertEqual(mag.interroger(r22.QUESTION, doc_id=doc1["id"])["raison"], "doc_absent")
        vide = r22.MagasinR22()
        self.assertFalse(vide.interroger(r22.QUESTION)["ok"])
        self.assertFalse(mag.interroger("xylophone quantique zzz")["ok"])
        # éviction : doc0 remplacé par doc1 (K=1), son ancienne région devient introuvable
        mag.ingerer(doc1["id"], doc1["sections"])
        self.assertNotIn(doc0["id"], mag.docs)
        self.assertFalse(mag.interroger(r22.QUESTION, doc_id=doc0["id"])["ok"])
        self.assertEqual(mag.relire(hit["region_id"], sources)["raison"], "region_absente")
        self.assertEqual(mag.evictions, 1)

    def test_notation_heritee_et_sections_attendues(self):
        doc0 = self.docs[0]
        bon = f"Le code est {doc0['fait']} (section 2)."
        n = r22.noter(bon, doc0, "relecture", 12, {"section_attendue": 2,
                                                   "region_section": 2,
                                                   "region_contient_fait": True})
        self.assertTrue(n["correct"] and n["citation_juste"])
        self.assertFalse(n["code_invente"] or n["refus"])
        self.assertEqual(n["codes_vus"], [doc0["fait"]])
        faux = r22.noter("Le code est ZZ-999 (section 5).", doc0, "store_oracle", 12,
                         {"section_attendue": 2, "region_section": 2})
        self.assertFalse(faux["correct"])
        self.assertFalse(faux["citation_juste"])
        self.assertTrue(faux["code_invente"])
        refus = r22.noter("inconnu", doc0, "closed_book", 12, {"section_attendue": None})
        self.assertTrue(refus["refus"])
        self.assertFalse(refus["correct"] or refus["citation_juste"])
        alea = r22.noter("Le code est " + doc0["fait"] + " (section 5).", doc0,
                         "store_aleatoire", 12, {"section_attendue": 5,
                                                 "region_section": 5})
        self.assertTrue(alea["correct"] and alea["citation_juste"])
        with self.assertRaises(ValueError):
            r22.noter(bon, doc0, "inconnu", 12, None)

    def test_controle_negatif_fuite_detecte(self):
        orig = r22.construire_bras

        def fuite(doc, magasin, sources, rng, noms, question=r22.QUESTION):
            prompts, metas = orig(doc, magasin, sources, rng, noms, question)
            prompts["closed_book"] = r22.prompt_region(doc["sections"][1], 2)
            return prompts, metas

        with mock.patch.object(r22, "construire_bras", new=fuite):
            res = r22.verifier_unite(self.docs[:1], BRAS)
        self.assertFalse(res["controles_verts"])
        self.assertTrue(any("closed_book" in e for e in res["echecs"]), res["echecs"])
        self.assertFalse(res["controles_negatifs"]["closed_book_prompt_sans_code"])
        self.assertFalse(res["controles_negatifs"]["sans_store_closed_book_identiques"])

    def test_parametres_invalides(self):
        for kw in ({"capacite_docs": 0}, {"capacite_regions": 0},
                   {"politique": "inconnue"}, {"capacite_trace": 0}):
            with self.assertRaises(ValueError):
                r22.MagasinR22(**kw)
        doc0 = self.docs[0]
        with self.assertRaises(ValueError):
            r22.regions_du_document("", doc0["sections"])
        with self.assertRaises(ValueError):
            r22.regions_du_document("x", [])
        with self.assertRaises(ValueError):
            r22.regions_du_document("x", [""])
        mag = r22.MagasinR22()
        mag.ingerer(doc0["id"], doc0["sections"])
        with self.assertRaises(ValueError):
            mag.ingerer(doc0["id"], doc0["sections"])
        with self.assertRaises(ValueError):
            r22.MagasinR22(capacite_docs=2, capacite_regions=5).ingerer(
                doc0["id"], doc0["sections"])
        with self.assertRaises(ValueError):
            r22.construire_bras(doc0, mag, self.sources, random.Random(0), ["inconnu"])
        with self.assertRaises(ValueError):
            r22.verifier_unite(self.docs, ["relecture", "inconnu"])
        with self.assertRaises(ValueError):
            r22.verifier_unite([], BRAS)
        with self.assertRaises(ValueError):
            r22.verifier_unite(self.docs, [])

    def test_cli_unite_json_strict_sans_torch(self):
        with tempfile.TemporaryDirectory() as d:
            sortie = pathlib.Path(d) / "unite.json"
            r = subprocess.run(
                [sys.executable, str(RACINE / "tools/r22_store.py"), "--unite",
                 "--json", str(sortie)],
                capture_output=True, text=True, timeout=90)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("contrôles : tous verts", r.stdout)
            self.assertIn("[unite] 30 documents · 12 sections · 6 bras", r.stdout)
            res = _strict(sortie.read_text(encoding="utf-8"))
            self.assertEqual(res["schema"], "drave.r22-store-unite")
            self.assertTrue(res["controles_verts"])
            self.assertEqual(res["recuperation"]["n"], 30)
            self.assertGreaterEqual(res["recuperation"]["taux"], 0.80)
            self.assertLessEqual(res["magasin"]["borne_50"]["max_docs"], 4)
            self.assertLessEqual(res["magasin"]["borne_50"]["max_regions"], 640)

    def test_cli_modes_et_bras_invalide(self):
        sans = subprocess.run([sys.executable, str(RACINE / "tools/r22_store.py")],
                              capture_output=True, text=True, timeout=30)
        self.assertNotEqual(sans.returncode, 0)
        deux = subprocess.run([sys.executable, str(RACINE / "tools/r22_store.py"),
                               "--unite", "--mesure"], capture_output=True, text=True, timeout=30)
        self.assertNotEqual(deux.returncode, 0)
        invalide = subprocess.run(
            [sys.executable, str(RACINE / "tools/r22_store.py"),
             "--unite", "--documents", "2", "--conditions", "relecture,inconnu"],
            capture_output=True, text=True, timeout=60)
        self.assertNotEqual(invalide.returncode, 0)
        self.assertIn("bras inconnus", invalide.stderr)
        politique = subprocess.run(
            [sys.executable, str(RACINE / "tools/r22_store.py"),
             "--unite", "--politique", "xyz"],
            capture_output=True, text=True, timeout=30)
        self.assertNotEqual(politique.returncode, 0)


if __name__ == "__main__":
    unittest.main()
