#!/usr/bin/env python3
"""Tests T-3 — décodeur/générateur sémantique appris PyTorch (rapides, tmpdir, sans réseau)."""
from __future__ import annotations

import copy
import json
import math
import pathlib
import tempfile
import unittest

from tools.interactions import corpus_reel_interlingua as CR
from tools.interactions import decodeur_appris_torch as D
from tools.interactions import formats as F
from tools.interactions.commun import Refus

RACINE = pathlib.Path(__file__).resolve().parents[3]


def _json_strict(texte: str):
    def _rejette(const: str):
        raise ValueError(f"constante interdite : {const}")

    return json.loads(texte, parse_constant=_rejette)


@unittest.skipUnless(D.TORCH_DISPONIBLE, "torch absent")
class TestDecodeurApprisTorch(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.formats = list(F.formats_ids())
        cls.jeu = D.construire_jeu(n_c3=15, n_reels=0, seed=0, longueur_max=96)
        cls.modele = D.DecoderApprisHybride(seed=7, embedding=16, cache=32, couches=1,
                                            longueur_max=96, device="cpu")
        cls.modele.entrainer(cls.jeu, epochs=10, batch_size=16, lr=0.01)
        cls.doc_test = next(d for d in cls.jeu["documents"] if d["split"] == "test")
        cls.doc_train = next(d for d in cls.jeu["documents"] if d["split"] == "train")

    def test_serialisation_et_validation(self) -> None:
        corps = self.doc_train["corps"]
        s1 = D.serialiser_objet(corps)
        s2 = D.serialiser_objet(corps)
        self.assertEqual(s1, s2)
        self.assertEqual(s1.count("|"), 3)
        self.assertTrue(s1.startswith("document|"))
        with self.assertRaises(Refus) as ctx:
            D.serialiser_objet({"type": "tableau", "titre": "x",
                                "paragraphes": [], "liste": []})
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        with self.assertRaises(Refus) as ctx:
            D.serialiser_objet({"type": "document", "titre": "x", "paragraphes": []})
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        with self.assertRaises(Refus) as ctx:
            D.valider_format("pdf")
        self.assertEqual(ctx.exception.code, "FORMAT_INCONNU")

    def test_jeu_disjoint_6_formats_et_troncature(self) -> None:
        jeu = self.jeu
        self.assertEqual(jeu["tailles"]["documents"], 15)
        self.assertEqual(len(jeu["formats"]), 6)
        self.assertEqual(set(jeu["formats"]), set(F.formats_ids()))
        self.assertEqual(jeu["tailles"]["par_split_documents"],
                         {"train": 9, "dev": 3, "test": 3})
        self.assertEqual(jeu["tailles"]["exemples"], 15 * 6)
        disjoint = D.verifier_disjoint(jeu)
        self.assertTrue(disjoint["ok"], disjoint)
        self.assertEqual(disjoint["fuite_ids_train_test"], 0)
        self.assertEqual(disjoint["fuite_surfaces_train_test"], 0)
        self.assertEqual(disjoint["test_dans_train"], 0)
        for d in jeu["documents"]:
            self.assertIn(d["split"], ("train", "dev", "test"))
            for fid in self.formats:
                self.assertIn(fid, d["cibles"])
                self.assertLessEqual(len(d["cibles"][fid]), 96)
                self.assertEqual(d["cibles"][fid], d["surfaces"][fid][:96])
        # Le contrôle de fuite attrape une injection d'un exemple test dans train.
        jeu_fuite = {
            "documents": [dict(d) for d in jeu["documents"]],
            "exemples": [dict(e) for e in jeu["exemples"]],
            "formats": jeu["formats"],
        }
        ex_test = copy.deepcopy(next(e for e in jeu_fuite["exemples"]
                                     if e["split"] == "test"))
        ex_test["split"] = "train"
        jeu_fuite["exemples"].append(ex_test)
        self.assertGreaterEqual(D.verifier_disjoint(jeu_fuite)["test_dans_train"], 1)
        # C3d réel si les sources locales locales existent (split disjoint aussi).
        if CR.sources_disponibles():
            jeu_reel = D.construire_jeu(n_c3=15, n_reels=9, seed=0, longueur_max=96)
            self.assertEqual(jeu_reel["tailles"]["par_source"]["C3d"], 9)
            self.assertTrue(D.verifier_disjoint(jeu_reel)["ok"])

    def test_modele_entraine_decoder_et_refus(self) -> None:
        m = self.modele
        self.assertTrue(m.entraine)
        self.assertEqual(str(m.device), "cpu")
        self.assertGreater(m.parametres_total(), 0)
        self.assertEqual(set(m.formats), set(self.formats))
        for fid in self.formats:
            self.assertGreater(m.parametres(fid), 0)
            self.assertIn(fid, m.historique)
            self.assertTrue(math.isfinite(m.historique[fid]["perte_train_finale"]))
        r1 = m.decoder(self.doc_test["corps"], "markdown")
        r2 = m.decoder(self.doc_test["corps"], "markdown")
        self.assertTrue(r1["ok"])
        self.assertEqual(r1["surface"], r2["surface"])
        self.assertLessEqual(len(r1["surface"]), 96)
        self.assertEqual(r1["format"], "markdown")
        # Génération batchée cohérente avec la génération unitaire.
        lot = m.generer_lot([self.doc_test["entree"], self.doc_train["entree"]],
                            "markdown")
        self.assertEqual(lot[0], r1["surface"])
        self.assertEqual(lot[1], m.generer_entree(self.doc_train["entree"], "markdown"))
        # Refus nommés.
        non_entraine = D.DecoderApprisHybride(seed=0, embedding=16, cache=32,
                                              longueur_max=96, device="cpu")
        with self.assertRaises(Refus) as ctx:
            non_entraine.decoder(self.doc_test["corps"], "markdown")
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
        with self.assertRaises(Refus) as ctx:
            non_entraine.evaluer(self.jeu)
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
        with self.assertRaises(Refus) as ctx:
            m.decoder(self.doc_test["corps"], "pdf")
        self.assertEqual(ctx.exception.code, "FORMAT_INCONNU")
        with self.assertRaises(Refus) as ctx:
            m.decoder({"type": "tableau", "titre": "x",
                       "paragraphes": [], "liste": []}, "markdown")
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")

    def test_evaluation_metriques_et_symbolique(self) -> None:
        ev = self.modele.evaluer(self.jeu, split="test")
        self.assertEqual(ev["n_documents"], 3)
        self.assertEqual(ev["n_exemples"], 3 * 6)
        self.assertEqual(set(ev["par_format"]), set(self.formats))
        for fid in self.formats:
            pf = ev["par_format"][fid]
            self.assertEqual(pf["n"], 3)
            for cle in ("exact_match", "char_accuracy", "similarite"):
                self.assertGreaterEqual(pf[cle], 0.0)
                self.assertLessEqual(pf[cle], 1.0)
        for cle in ("exact_match", "char_accuracy", "similarite"):
            self.assertGreaterEqual(ev["global"][cle], 0.0)
            self.assertLessEqual(ev["global"][cle], 1.0)
        self.assertEqual(ev["par_doc"]["documents"], 3)
        sym = D.comparer_symbolique(self.jeu, split="test")
        self.assertEqual(sym["n_exemples"], 18)
        self.assertEqual(sym["exact_match_tronque"], 1.0)
        self.assertEqual(sym["exact_match_complet"], 1.0)
        self.assertEqual(sym["rendus_ok"], 18)

    def test_controles_permutation_aleatoire_et_vocab_train(self) -> None:
        train = [e for e in self.jeu["exemples"] if e["split"] == "train"]
        perm = D.permuter_cibles(train, seed=0)
        perm2 = D.permuter_cibles(train, seed=0)
        self.assertEqual(perm, perm2)
        self.assertEqual(len(perm), len(train))
        self.assertEqual({e["id"] for e in perm}, {e["id"] for e in train})
        train_par_id = {e["id"]: e for e in train}
        self.assertEqual(sum(1 for p in perm
                             if p["cible"] == train_par_id[p["id"]]["cible"]), 0)
        alea = D.cible_aleatoire(train, seed=0)
        alea2 = D.cible_aleatoire(train, seed=0)
        self.assertEqual(alea, alea2)
        self.assertEqual(len(alea), len(train))
        alea_par_id = {a["id"]: a for a in alea}
        self.assertTrue(all(alea_par_id[e["id"]]["cible"] != e["cible"] for e in train))
        self.assertTrue(all(a["longueur_cible"] == len(a["cible"]) for a in alea))
        # Le vocabulaire de sortie est construit sur le train seul : un caractère
        # présent uniquement dans une cible test ne doit jamais entrer dans le vocab.
        jeu = copy.deepcopy(self.jeu)
        ex_test = next(e for e in jeu["exemples"] if e["split"] == "test")
        ex_test["cible"] = ex_test["cible"] + "Ω"
        mini = D.DecoderApprisHybride(seed=1, embedding=16, cache=32, longueur_max=96,
                                      device="cpu")
        mini.entrainer(jeu, epochs=1, batch_size=16, lr=0.01)
        self.assertNotIn("Ω", mini.vocab_sortie[ex_test["format"]].caracteres)

    def test_hybride_exact_copie_et_ablation(self) -> None:
        # La version hybride (gabarit appris + COPY) atteint l'exact sur le test réduit.
        ev = self.modele.evaluer(self.jeu, split="test")
        self.assertEqual(ev["global"]["exact_match"], 1.0, ev["global"])
        for fid in self.formats:
            self.assertEqual(ev["par_format"][fid]["exact_match"], 1.0, fid)
        # Ablation sans copie : les marqueurs seuls retombent à exact 0.
        abl = self.modele.evaluer(self.jeu, split="test", copie=False)
        self.assertEqual(abl["global"]["exact_match"], 0.0)
        self.assertLess(abl["global"]["char_accuracy"], ev["global"]["char_accuracy"])
        # Ce qui est appris = gabarits + codec ; ce qui est copié = contenu du neutre.
        for fid in self.formats:
            self.assertTrue(self.modele.gabarits[fid])
            self.assertIn(self.modele.codecs[fid], D.CODECS)
        self.assertIsInstance(self.modele.codecs["console-texte"], str)
        # Aller-retour de sérialisation et décodage hybride déterministe.
        corps = self.doc_test["corps"]
        self.assertEqual(D.deserialiser_objet(D.serialiser_objet(corps)), corps)
        r = self.modele.decoder(corps, "markdown")
        self.assertEqual(r["mode"], "hybride_gabarit_copie")
        self.assertTrue(r["copie"])
        self.assertEqual(r["surface"], D.F.rendre(corps, "markdown", langue="fr")["surface"][:96])
        # Le contenu est recopié même avec un caractère d'entrée absent du vocabulaire littéral.
        corps_neuf = {"type": "document", "titre": "Ω", "paragraphes": [], "liste": []}
        r_neuf = self.modele.decoder(corps_neuf, "console-texte")
        self.assertIn("Ω", r_neuf["surface"])
        self.assertNotIn("Ω", self.modele.vocab_sortie["console-texte"].caracteres)

    def test_mesure_controles_et_cli_json_strict(self) -> None:
        rap = D.mesurer(n_c3=15, n_reels=0, seed=0, epochs=10, batch_size=16,
                        lr=0.01, embedding=16, cache=32, couches=1,
                        longueur_max=96, device="cpu", controles=True,
                        baseline_libre=True)
        self.assertEqual(rap["schema"], D.SCHEMA)
        self.assertEqual(rap["version"], 2)
        self.assertFalse(rap["dispositif"]["full_neural"])
        self.assertTrue(rap["controles_negatifs"]["disjoint"]["ok"])
        self.assertEqual(rap["controles_negatifs"]["chars_vocab_sortie_hors_train"], 0)
        for cle in ("modele_non_entraine", "objet_hors_domaine", "format_inconnu"):
            self.assertTrue(rap["controles_negatifs"][cle]["refuse"], cle)
        base = rap["metriques"]["test"]["global"]
        self.assertEqual(base["exact_match"], 1.0, base)
        self.assertTrue(rap["ablation_sans_copie"]["exact_match"] == 0.0)
        self.assertLess(rap["ablation_sans_copie"]["char_accuracy"], base["char_accuracy"])
        self.assertTrue(rap["comparaison_t3_libre"]["effectue"])
        self.assertIn("metriques_test", rap["comparaison_t3_libre"])
        perm = rap["controles_negatifs"]["surface_permutee"]
        alea = rap["controles_negatifs"]["cible_aleatoire"]
        for ctrl in (perm, alea):
            self.assertEqual(ctrl["exact_match"], 0.0)
            self.assertLessEqual(ctrl["exact_match"], base["exact_match"])
            self.assertLessEqual(ctrl["char_accuracy"], base["char_accuracy"] + 0.05)
            self.assertGreaterEqual(ctrl["chute_exact"], 0.0)
        self.assertEqual(rap["comparaison_symbolique"]["exact_match_tronque"], 1.0)
        self.assertGreater(rap["modele"]["parametres_total"], 0)
        self.assertEqual(rap["modele"]["gabarits_par_format"]["markdown"], 2)
        self.assertTrue(rap["temps_s"]["total"] >= 0)
        # CLI --mesure écrit hors reports/ (tmpdir), JSON strict sans NaN.
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "rapport.json"
            code = D.main([
                "--mesure", str(chemin), "--n-c3", "15", "--n-reels", "0",
                "--epochs", "2", "--batch-size", "16", "--embedding", "16",
                "--cache", "32", "--longueur-max", "96", "--device", "cpu",
                "--sans-controles", "--sans-baseline-libre",
            ])
            self.assertEqual(code, 0)
            self.assertTrue(chemin.is_file())
            texte = chemin.read_text(encoding="utf-8")
            data = _json_strict(texte)
            self.assertNotIn("NaN", texte)
            self.assertNotIn("Infinity", texte)
            self.assertEqual(data["schema"], D.SCHEMA)
            self.assertFalse(chemin.resolve().is_relative_to((RACINE / "reports").resolve()))


if __name__ == "__main__":
    unittest.main()
