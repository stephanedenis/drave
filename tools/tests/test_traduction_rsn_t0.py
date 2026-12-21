#!/usr/bin/env python3
"""Tests du chantier T0 (R53) : nettoyage, chapitres, alignement, splits, fuite, inventaire."""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import traduction_rsn_commun as C  # noqa: E402
from tools.llm.mesure import chrf as chrf_reference  # noqa: E402


class TestChrF(unittest.TestCase):
    def test_identique_et_vide(self):
        self.assertEqual(C.chrf("bonjour", "bonjour"), 100.0)
        self.assertEqual(C.chrf("", "bonjour"), 0.0)
        self.assertEqual(C.chrf("bonjour", ""), 0.0)

    def test_meme_formule_que_mesure(self):
        cas = [
            ("the cat sat on the mat", "le chat était sur le tapis"),
            ("Strasbourg, 1815.", "Strasbourg, 1815."),
            ("a", "a b c"),
        ]
        for hyp, ref in cas:
            self.assertAlmostEqual(C.chrf(hyp, ref), chrf_reference(hyp, ref), places=9)

    def test_ic_bootstrap_deterministe(self):
        s = [12.0, 20.0, 25.0, 18.0]
        self.assertEqual(C.ic_bootstrap(s, 200, 0), C.ic_bootstrap(s, 200, 0))
        lo, hi = C.ic_bootstrap(s, 200, 0)
        self.assertLessEqual(lo, sum(s) / len(s))
        self.assertGreaterEqual(hi, sum(s) / len(s))


class TestNettoyage(unittest.TestCase):
    def test_gutenberg_marqueurs_et_blocs(self):
        t = (
            "avant\n*** START OF THE PROJECT GUTENBERG EBOOK 1 ***\n"
            "Titre\n\nPremière ligne\ncoupée.\n\nSeconde ligne.\n"
            "*** END OF THE PROJECT GUTENBERG EBOOK 1 ***\naprès"
        )
        propre = C.nettoyer_gutenberg(t)
        self.assertNotIn("avant", propre)
        self.assertNotIn("après", propre)
        blocs = C.blocs_blank(propre)
        self.assertEqual(len(blocs), 3)
        self.assertEqual(blocs[1], "Première ligne coupée.")

    def test_wikisource_recolle_les_coupures(self):
        t = "Un chat\nsur le tapis.\n\nDeux chiens dorment.\nTrois\nours."
        paras = C.paras_wiki_fr(t)
        self.assertEqual(paras, ["Un chat sur le tapis.", "Deux chiens dorment.", "Trois ours."])

    def test_propre(self):
        self.assertFalse(C.propre("court"))
        self.assertFalse(C.propre(".............. (.........)"))
        self.assertTrue(C.propre("Une phrase complète de test avec des lettres."))

    def test_hachage_normalise(self):
        self.assertEqual(C.hacher_texte("  Bonjour   le monde "), C.hacher_texte("bonjour le monde"))
        self.assertNotEqual(C.hacher_texte("a b c"), C.hacher_texte("a b d"))


class TestChapitres(unittest.TestCase):
    def test_toc_filtree_par_longueur(self):
        long1 = "Texte de chapitre un. " * 80
        long2 = "Texte de chapitre deux. " * 80
        paras = [
            "CONTENTS",
            "CHAPTER I. ONE",
            "CHAPTER II. TWO",
            "CHAPTER I. BODY",
            long1,
            "CHAPTER II. BODY",
            long2,
        ]
        heads, stats = C.reperer_chapitres(paras, genre="en")
        self.assertEqual([p for _, p in heads], ["CHAPTER I. BODY", "CHAPTER II. BODY"])
        self.assertEqual(stats["candidats"], 4)
        unites, front = C.par_chapitres(paras, heads)
        self.assertEqual(len(unites), 2)
        self.assertEqual(unites[0][2], [long1])
        self.assertEqual(unites[1][2], [long2])
        self.assertEqual(front, 0)

    def test_titre_court_suivant_un_titre_saute(self):
        long1 = "Un long paragraphe narratif. " * 40
        paras = ["CHAPITRE PREMIER.", "AU FOND DU TERRIER.", long1]
        heads, _ = C.reperer_chapitres(paras, genre="fr", min_longueur=100)
        self.assertEqual(len(heads), 1)
        unites, _ = C.par_chapitres(paras, heads)
        self.assertEqual(unites[0][2], [long1])

    def test_romain_seul(self):
        long1 = "Texte suffisant pour dépasser le seuil. " * 40
        paras = ["I", long1, "II", long1]
        heads, _ = C.reperer_chapitres(paras, genre="fr", min_longueur=100)
        self.assertEqual([p for _, p in heads], ["I", "II"])


class TestAlignement(unittest.TestCase):
    def test_diagonal_et_unites_vides(self):
        A = ["a" * 100, "b" * 200, "c" * 150]
        B = ["d" * 100, "e" * 200, "f" * 150]
        S = np.eye(3, dtype=np.float32)
        perles, cout, ratio = C.aligner_contenu(A, B, S, lam=20.0)
        self.assertEqual(perles, [(0, 1, 0, 1), (1, 2, 1, 2), (2, 3, 2, 3)])
        self.assertEqual(ratio, 1.0)
        self.assertEqual(C.aligner_contenu([], [], np.zeros((0, 0)))[0], [])
        self.assertEqual(C.aligner_contenu([], ["x"] * 1, np.zeros((0, 1)))[0], [(0, 0, 0, 1)])
        self.assertEqual(C.aligner_contenu(["x"], [], np.zeros((1, 0)))[0], [(0, 1, 0, 0)])

    def test_matrice_de_contenu(self):
        A = ["le chat noir dort sur le tapis rouge " * 2, "la pluie tombe sur la ville"]
        B = ["le chat noir dort sur le tapis rouge " * 2, "la neige couvre la montagne"]
        feat = C.NgramsContenu(A, B, seuil=5)
        self.assertTrue(feat.score.isdisjoint(feat.valid))
        S = feat.matrice_contenu(0, len(A), 0, len(B))
        self.assertEqual(S.shape, (2, 2))
        self.assertGreaterEqual(float(S.min()), 0.0)
        self.assertGreater(float(S[0, 0]), 0.0)

    def test_validation_tenue_a_l_ecart(self):
        A = ["chat noir " * 20, "chien blanc " * 20]
        B = ["noir chat " * 20, "blanc chien " * 20]
        feat = C.NgramsContenu(A, B, seuil=5)
        # with one document per side, all shared ngrams may be in either half; force a validation token
        feat.valid.add("xxx")
        feat.va[0].add("xxx")
        feat.vb[0].add("xxx")
        occ, h0, h1, ctrl = C.valider_grams_off(feat, [(0, 1, 0, 1)], 0, 0)
        self.assertGreater(occ, 0)
        self.assertEqual(h0, occ)
        self.assertLessEqual(ctrl, occ)


class TestSplitsEtFuite(unittest.TestCase):
    def _exemples(self, n_unites=10, par_unite=2):
        ex = []
        for u in range(n_unites):
            for k in range(par_unite):
                ex.append({
                    "unite": f"ch{u + 1}",
                    "index_src": len(ex),
                    "index_tgt": len(ex),
                    "source": f"source unique {u} {k} " * 6,
                    "target": f"cible unique {u} {k} " * 6,
                })
        return ex

    def test_splits_deterministes_et_disjoints(self):
        ex = self._exemples()
        ex1, info1 = C.attribuer_splits(ex, "paire-test", C.GRAINE)
        ex2, info2 = C.attribuer_splits([dict(e) for e in self._exemples()], "paire-test", C.GRAINE)
        self.assertEqual([e["split"] for e in ex1], [e["split"] for e in ex2])
        self.assertEqual(info1, info2)
        self.assertTrue(set(info1["unites_par_split"]) == {"train", "val", "test"})
        unites_par_split = {}
        for e in ex1:
            unites_par_split.setdefault(e["unite"], set()).add(e["split"])
        self.assertTrue(all(len(v) == 1 for v in unites_par_split.values()))
        self.assertGreater(info1["train"], info1["val"])

    def test_fuite_exacte_et_quasi_doublon(self):
        texte_long = " ".join(f"mot{i:03d}" for i in range(100))
        proche = texte_long.replace("mot050", "autre050")
        exs = [
            {"unite": "u1", "split": "train", "source": "un paragraphe totalement unique ici", "target": "une cible totalement unique ici", "source_lang": "en", "target_lang": "fr"},
            {"unite": "u2", "split": "train", "source": texte_long, "target": "cible differente du premier paragraphe", "source_lang": "en", "target_lang": "fr"},
            {"unite": "u3", "split": "train", "source": proche, "target": "autre cible differente du second", "source_lang": "en", "target_lang": "fr"},
            {"unite": "u4", "split": "val", "source": "Un paragraphe totalement unique ici", "target": "référence de validation distincte", "source_lang": "en", "target_lang": "fr"},
            {"unite": "u5", "split": "test", "source": "source de test sans rapport direct", "target": "cible de test avec un train quasi identique", "source_lang": "en", "target_lang": "fr"},
        ]
        # le train u3 est quasi identique à la source du test : on ajoute sa source au test
        exs[4]["source"] = proche.replace("mot051", "autre051")
        sortie, stats = C.controler_fuite({"p": exs})
        self.assertEqual(stats["train_doublons_exacts_retires"], 1)  # u2 == u4 (casse/espace)
        self.assertEqual(stats["fuite_exacte_residuelle_train_vs_val_test"], 0)
        self.assertEqual(stats["train_quasi_doublons_retires"], 2)  # u2 et u3 proches de u5
        restants = sortie["p"]
        self.assertEqual(len(restants), 2)
        self.assertEqual({e["unite"] for e in restants}, {"u4", "u5"})


class TestInventaireEtRapport(unittest.TestCase):
    def test_inventaire(self):
        inv = C.inventaire_corpus()
        self.assertEqual(len(C.PAIRES), 16)
        self.assertEqual(len(inv["paires"]), 17)
        self.assertEqual(len(C.PAIRES_BLOQUEES), 1)
        self.assertEqual(set(inv["langues_documentees"]), {"de", "en", "es", "fr"})
        self.assertEqual(inv["paires_bloquees"], ["dracula_en-fr"])
        dracula_fr = [f for f in inv["fichiers"] if f["oeuvre"] == "dracula" and f["langue"] == "fr"]
        self.assertEqual(len(dracula_fr), 1)
        self.assertIn("bloque", dracula_fr[0]["statuts"])
        self.assertIn("Vocations", dracula_fr[0]["note"])
        partiel = [f for f in inv["fichiers"] if "en_wikisource_partiel" in f["chemin"]]
        self.assertEqual(len(partiel), 1)
        self.assertIn("exclu", partiel[0]["statuts"])
        for f in inv["fichiers"]:
            self.assertEqual(len(f["sha256"]), 64)
            self.assertGreater(f["octets"], 0)
        self.assertIn("decision_langues_initiales", inv)
        self.assertIn("versions_manquantes_ou_partielles", inv)

    def test_rapport_json_si_present(self):
        chemin = RACINE / "reports" / "traduction-rsn-t0.json"
        if not chemin.exists():
            self.skipTest("rapport T0 pas encore généré")
        d = json.loads(chemin.read_text(encoding="utf-8"))
        self.assertEqual(d["schema"], "drave.traduction-rsn.t0")
        self.assertEqual(d["ligne_roadmap"], "T0 / R53")
        self.assertEqual(len(d["banc"]["paires"]), 16)
        tot = d["banc"]["totaux"]
        self.assertEqual(tot["paires_banc_v1"], 15)
        self.assertEqual(tot["paires_exploratoires"], 1)
        self.assertEqual(tot["paires_bloquees"], 1)
        self.assertGreater(tot["paires_1_1_total"], 20000)
        self.assertEqual(d["fuite"]["fuite_exacte_residuelle_train_vs_val_test"], 0)
        for pid, p in d["banc"]["paires"].items():
            self.assertIn(p["statut"], ("banc_v1", "exploratoire"))
            self.assertIsNotNone(p["plancher"]["test"])
            self.assertEqual(len(p["sha256_bench"]), 64)


if __name__ == "__main__":
    unittest.main(verbosity=2)
