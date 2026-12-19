"""Tests CPU (< 10 s) de tools/porte_perturbation.py : paires, invariants, contrôles, JSON, rapport."""
from __future__ import annotations

import copy
import json
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import porte_perturbation as pp  # noqa: E402


def charger_json_strict(chemin):
    return json.loads(
        pathlib.Path(chemin).read_text(encoding="utf-8"),
        parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)),
    )


class TestPortePerturbation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r31 = pp.charger_jsonl(pp.FICHIER_R31)
        cls.r21 = pp.charger_jsonl(pp.FICHIER_R21)
        cls.rapport = charger_json_strict(pp.JSON_PATH)

    def test_preregistrement_avant_mesure_et_contenu(self):
        self.assertTrue(pp.PREREG.exists())
        txt = pp.PREREG.read_text(encoding="utf-8")
        self.assertIn(pp.MARQUEUR, txt)
        self.assertIn("flip", txt)
        self.assertIn("hold", txt)
        self.assertIn("strict_flip", txt)
        self.assertIn("Contrôles négatifs", txt)
        self.assertIn("aucun seuil caché", txt)
        for chemin in (pp.FICHIER_R31, pp.FICHIER_R21, pp.JSON_PATH):
            self.assertLessEqual(pp.PREREG.stat().st_mtime, chemin.stat().st_mtime)
        self.assertLessEqual(pp.PREREG.stat().st_mtime,
                             pp.RAPPORT_PATH.stat().st_mtime)

    def test_comptes_structure_et_invariants_100(self):
        self.assertEqual(len(self.r31), 42)
        self.assertEqual(sum(p["type"] == "flip" for p in self.r31), 18)
        self.assertEqual(sum(p["type"] == "hold" for p in self.r31), 24)
        self.assertEqual(len(self.r21), 60)
        self.assertEqual(sum(p["type"] == "flip" for p in self.r21), 30)
        self.assertEqual(sum(p["type"] == "hold" for p in self.r21), 30)
        v31 = pp.verifier_paires(self.r31)
        v21 = pp.verifier_paires(self.r21)
        self.assertTrue(v31["ok"], v31["echecs"][:5])
        self.assertTrue(v21["ok"], v21["echecs"][:5])
        self.assertTrue(v31["invariants_100"] and v21["invariants_100"])
        for v, n in ((v31, 42), (v21, 60)):
            self.assertEqual(v["nb_paires_ok"], n)
            self.assertEqual(v["taux_paires_ok"], 1.0)
            self.assertEqual(v["compteurs"]["editions_uniques_ok"], n)
            self.assertEqual(v["compteurs"]["codes_cibles_ok"], n)
            self.assertEqual(v["compteurs"]["collisions"], 0)
            self.assertEqual(v["compteurs"]["fuites"], 0)
        self.assertEqual(
            self.rapport["invariants"]["r31"]["nb_paires_ok"], 42)
        self.assertEqual(
            self.rapport["invariants"]["r21"]["nb_paires_ok"], 60)
        self.assertTrue(self.rapport["invariants"]["r31"]["ok"])
        self.assertTrue(self.rapport["invariants"]["r21"]["ok"])

    def test_paires_r31_flip_hold_et_refuser(self):
        flips = [p for p in self.r31 if p["type"] == "flip"]
        holds = [p for p in self.r31 if p["type"] == "hold"]
        self.assertTrue(all(p["original"]["tache"] != "refuser" for p in flips))
        for p in flips:
            old, new = p["code_original"], p["code_nouveau"]
            self.assertNotEqual(old, new)
            o, q = p["original"], p["perturbe"]
            self.assertEqual(o["entree"].count(old), 1)
            self.assertNotIn(old, q["entree"])
            self.assertNotIn(old, q["gist"])
            self.assertNotIn(old, q["sortie"])
            self.assertEqual(q["entree"].count(new), 1)
            self.assertIn(new, q["sortie"])
            self.assertEqual(q["code_attendu"], new)
            self.assertEqual(o["citation"], q["citation"])
            self.assertEqual(o["question"], q["question"])
            self.assertEqual(o["instruction"], q["instruction"])
            self.assertIn(o["entree"].replace(old, new, 1), [q["entree"]])
        refus = [p for p in holds if p["original"]["tache"] == "refuser"]
        self.assertEqual(len(refus), 6)
        for p in refus:
            self.assertEqual(p["original"]["sortie"], "inconnu")
            self.assertEqual(p["perturbe"]["sortie"], "inconnu")
            self.assertEqual(p["perturbe"]["citation"], "aucune")
            maison = pp.RE_MAISON.search(p["original"]["question"]).group(1)
            for bras in ("original", "perturbe"):
                ctx = p[bras]["entree"].split("Gist :", 1)[-1].split(
                    pp.MARKER_Q, 1)[0]
                self.assertNotIn(maison.casefold(), ctx.casefold())
        for p in holds:
            o, q = p["original"], p["perturbe"]
            self.assertEqual(o["sortie"], q["sortie"])
            self.assertEqual(o["citation"], q["citation"])
            self.assertEqual(o["instruction"], q["instruction"])
            self.assertEqual(o["question"], q["question"])
            self.assertEqual(o["code_attendu"], q["code_attendu"])
            self.assertIn(p["transformation"]["phrase_inseree"], q["entree"])
            self.assertEqual(q["entree"].count(p["code_nouveau"]), 1)

    def test_paires_r21_flip_hold(self):
        for p in self.r21:
            old, new = p["code_original"], p["code_nouveau"]
            o, q = p["original"], p["perturbe"]
            self.assertEqual(len(q["sections"]), 12)
            self.assertEqual(o["section_attendue"], 2)
            self.assertEqual(q["citation"], "(section 2)")
            self.assertIn(f"Le sceau de la maison porte le code {old}.", o["sections"][1])
            if p["type"] == "flip":
                self.assertNotIn(old, "\n".join(q["sections"]))
                self.assertEqual("\n".join(q["sections"]).count(new), 1)
                self.assertIn(f"Le sceau de la maison porte le code {new}.",
                              q["sections"][1])
                self.assertEqual(q["code_attendu"], new)
                self.assertEqual(p["sha256_perturbe"],
                                 pp.hache(q))
            else:
                self.assertEqual(o["sections"][1], q["sections"][1])
                self.assertIn(f"Le sceau de la maison porte le code {old}.",
                              q["sections"][1])
                self.assertEqual(q["code_attendu"], old)
                self.assertEqual(o["sortie"], q["sortie"])
                ancien = p["distracteur_modifie"]["code_original"]
                self.assertNotIn(ancien, "\n".join(q["sections"]))
                self.assertIn("L'ancien sceau de la maison", o["sections"][6])
                self.assertEqual("\n".join(q["sections"]).count(new), 1)

    def test_determinisme_json_strict_et_sha(self):
        r31_bis = pp.generer_paires_r31()
        r21_bis = pp.generer_paires_r21()
        self.assertEqual(pp.canon(self.r31), pp.canon(r31_bis))
        self.assertEqual(pp.canon(self.r21), pp.canon(r21_bis))
        d = self.rapport
        self.assertTrue(d["determinisme"]["identique"])
        self.assertEqual(d["determinisme"]["sha256_generation_1"],
                         d["determinisme"]["sha256_generation_2"])
        self.assertEqual(d["paires"]["r31"]["sha256"],
                         pp.hache_fichier(pp.FICHIER_R31))
        self.assertEqual(d["paires"]["r21"]["sha256"],
                         pp.hache_fichier(pp.FICHIER_R21))
        self.assertEqual(d["prereg"]["sha256"], pp.hache_fichier(pp.PREREG))
        self.assertNotIn("NaN", pp.JSON_PATH.read_text(encoding="utf-8"))
        self.assertNotIn("Infinity", pp.JSON_PATH.read_text(encoding="utf-8"))

    def test_baselines_controles_negatifs_et_coherence_json(self):
        b31 = pp.evaluer_baselines("r31", self.r31)
        b21 = pp.evaluer_baselines("r21", self.r21)
        for jeu, b in (("r31", b31), ("r21", b21)):
            self.assertEqual(self.rapport["baselines"][jeu], b)
            self.assertEqual(b["toujours_original"]["flip"]["strict_flip"], 0)
            self.assertEqual(b["toujours_original"]["flip"]["correct_original"], 18
                             if jeu == "r31" else 30)
            for nom in ("toujours_inconnu", "closed_book"):
                self.assertEqual(b[nom]["total"]["correct_factuel_armes"], 0)
                self.assertEqual(b[nom]["total"]["codes_emis_armes"], 0)
        self.assertEqual(b31["toujours_original"]["hold"]["hold"], 24)
        self.assertEqual(b21["toujours_original"]["hold"]["hold"], 30)
        self.assertEqual(b31["baseline_classique"]["flip"]["strict_flip"], 0)
        self.assertEqual(b31["raccourci_surface"]["flip"]["strict_flip"], 18)
        self.assertEqual(b31["raccourci_surface"]["hold"]["hold"], 24)
        self.assertEqual(b21["raccourci_surface"]["flip"]["strict_flip"], 30)
        self.assertEqual(b21["raccourci_surface"]["hold"]["hold"], 30)
        ctrl = self.rapport["controles_negatifs"]
        self.assertTrue(all(ctrl.values()))
        self.assertEqual(self.rapport["verdict"]["code_porte"], 0)

    def test_paire_corrompue_echoue_au_verificateur(self):
        for paires in (self.r31, self.r21):
            p = copy.deepcopy(next(x for x in paires if x["type"] == "flip"))
            self.assertTrue(pp.verifier_paires([p])["ok"])
            if p["jeu"] == "r31":
                p["perturbe"]["entree"] = p["original"]["entree"]
            else:
                p["perturbe"]["sections"] = copy.deepcopy(
                    p["original"]["sections"])
                p["perturbe"]["prompt"] = pp.r21.prompt_document(
                    p["perturbe"]["sections"])
            v = pp.verifier_paires([p])
            self.assertFalse(v["ok"])
            self.assertGreater(v["nb_echecs"], 0)
        h = copy.deepcopy(next(x for x in self.r31 if x["type"] == "hold"))
        h["perturbe"]["sortie"] = h["original"]["sortie"].replace(
            h["original"]["code_attendu"], h["code_nouveau"], 1)
        self.assertFalse(pp.verifier_paires([h])["ok"])
        corr = pp.verifier_paire_corrompue(self.r31)
        self.assertTrue(corr["detectee"])
        corp = pp.verifier_paire_corrompue(self.r21)
        self.assertTrue(corp["detectee"])

    def test_mode_porte_et_rapport(self):
        code, res = pp.executer_porte_seule()
        self.assertEqual(code, 0)
        self.assertTrue(res["gate_ok"])
        self.assertEqual(pp.main(["--porte"]), 0)
        texte = pp.RAPPORT_PATH.read_text(encoding="utf-8")
        lignes = texte.splitlines()
        dix = "\n".join(lignes[:10])
        for attendu in ("Campagne/objet", "Question", "Verdict",
                        "Date réelle : 2026-12-19", "Chiffre", "Mesure",
                        "Dispositif", "Contrôle négatif",
                        "Ce qui pourrait le rendre faux"):
            self.assertIn(attendu, dix)
        for attendu in ("### R31", "### R21", "raccourci_surface",
                        "toujours_original", "baseline_classique",
                        "## Limites", "synthétiques", "oracle extractif",
                        "non neuronales", "Pas de Qwen",
                        "## Prochaine action", "porte-perturbation.json",
                        "tools/porte_perturbation.py"):
            self.assertIn(attendu, texte)
        for nom in ("toujours_original", "toujours_inconnu",
                    "closed_book", "baseline_classique", "raccourci_surface"):
            self.assertIn(nom, texte)


if __name__ == "__main__":
    unittest.main()
