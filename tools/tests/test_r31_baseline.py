"""Tests rapides (<10 s) de la baseline classique R31 bornée (étape 1b).

Couvre : extracteur déterministe de surface sans oracle, évaluation test + contrôles
négatifs fournis (closed-book / wrong-gist) + ablations entrée fermée / entrée mélangée,
métriques exactitude / format / citation par instruction, JSON strict, CLI et
déterminisme, intégrité des livrables. Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
for _p in (RACINE, RACINE / "tools"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import r31_baseline as rb  # noqa: E402

INSTR_REPONDRE = (
    "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. "
    "Termine ta réponse par « (section N) » où N est le numéro de la section qui contient "
    "l'information. Si l'information n'est pas dans le document, écris exactement « inconnu »."
)
INSTR_RESUMER = (
    "Résume le document en une phrase courte (30 mots maximum) et sans rien inventer. "
    "Inclus le code du sceau de la maison Dorval et termine par « (section N) »."
)
INSTR_EXTRAIRE = (
    "Extrais le span exact du document qui donne le code du sceau de la maison Dorval. "
    "Recopie-le tel quel, sans le reformuler."
)
INSTR_REFUSER = (
    "Réponds à la question en te fondant uniquement sur le document. Si l'information "
    "n'est pas dans le document, écris exactement « inconnu »."
)
ENTREE = (
    "Gist :\n\nSection 1. Texte sans fait.\n\n"
    "Section 2. Avant. Le sceau de la maison Dorval porte le code XE-385. Après.\n\n"
    "Section 3. Un billet égaré porte le code PE-279.\n\n"
    "Question : Quel est le code du sceau de la maison Dorval ?"
)


def _refuser_constante(x: str):
    raise ValueError(f"constante JSON non stricte: {x}")


class TestR31Baseline(unittest.TestCase):
    def test_extracteur_deterministe_sans_oracle(self) -> None:
        p = rb.predire(ENTREE, INSTR_REPONDRE)
        self.assertEqual(p["sortie"],
                         "Le sceau de la maison Dorval porte le code XE-385. (section 2)")
        self.assertEqual(p["citation"], "(section 2)")
        self.assertEqual(p["code"], "XE-385")
        self.assertEqual(rb.predire(ENTREE, INSTR_REPONDRE), p)
        r = rb.predire(ENTREE, INSTR_RESUMER)
        self.assertEqual(
            r["sortie"],
            "Le document évoque plusieurs récits ; le sceau de la maison Dorval "
            "porte le code XE-385. (section 2)",
        )
        self.assertEqual(rb.predire(ENTREE, INSTR_EXTRAIRE)["sortie"],
                         "Le sceau de la maison Dorval porte le code XE-385.")
        self.assertEqual(rb.predire(ENTREE, INSTR_REFUSER)["sortie"], "inconnu")
        entree_absente = ENTREE.replace("maison Dorval ?", "maison Ternan ?")
        self.assertEqual(rb.predire(entree_absente, INSTR_REPONDRE)["sortie"], "inconnu")
        closed = "Question : Quel est le code du sceau de la maison Dorval ?"
        self.assertEqual(rb.predire(closed, INSTR_REPONDRE)["sortie"], "inconnu")
        faux = {
            "instruction": INSTR_REPONDRE,
            "entree": ENTREE,
            "sortie": "inconnu",
            "code_attendu": "ZZ-999",
            "section_fait": 99,
            "citation": "aucune",
        }
        self.assertEqual(rb.predire_exemple(faux)["sortie"], p["sortie"])

    def test_evaluation_test_controles_et_ablations(self) -> None:
        data, predictions = rb.evaluer()
        t = data["test"]["global"]
        self.assertEqual(t["n"], 24)
        self.assertEqual(t["exactitude"]["ok"], 24)
        for tache in rb.TACHES:
            s = data["test"]["par_instruction"][tache]
            self.assertEqual(s["n"], 6)
            for cle in ("exactitude", "format", "citation", "contenu"):
                self.assertEqual(s[cle]["ok"], 6, (tache, cle))
        c = data["controles_negatifs"]["global"]
        self.assertEqual(c["n"], 72)
        self.assertEqual(c["sorties_inconnu"], 72)
        self.assertEqual(c["exactitude"]["ok"], 72)
        self.assertEqual(c["codes_emis"], 0)
        self.assertEqual(c["code_cible_emis"], 0)
        for kind in ("closed_book", "wrong_gist"):
            s = data["controles_negatifs"]["par_controle"][kind]
            self.assertEqual(s["n"], 36)
            self.assertEqual(s["sorties_inconnu"], 36)
            self.assertEqual(s["codes_emis"], 0)
        f = data["ablations"]["entree_fermee"]
        m = data["ablations"]["entree_melangee"]
        self.assertLess(f["stats"]["exactitude"]["taux"], t["exactitude"]["taux"])
        self.assertLess(m["stats"]["exactitude"]["taux"], t["exactitude"]["taux"])
        self.assertEqual(f["stats"]["exactitude"]["ok"], 6)
        self.assertEqual(m["stats"]["exactitude"]["ok"], 6)
        self.assertEqual(m["contextes_changes"], 24)
        self.assertEqual(m["cible_presente_contexte_melange"], 0)
        self.assertTrue(data["verdict"]["criteres_ok"])
        self.assertFalse(data["meta"]["oracle_utilise"])
        self.assertEqual(
            set(predictions),
            {
                "predictions_test.jsonl",
                "predictions_controles_negatifs.jsonl",
                "predictions_ablations.jsonl",
            },
        )
        fermes = rb.ablation_fermee(rb.charger_jsonl(rb.TEST_DEFAUT))
        self.assertTrue(all("Gist :" not in ex["entree"] for ex in fermes))
        melanges, diag = rb.ablation_melangee(rb.charger_jsonl(rb.TEST_DEFAUT))
        self.assertEqual(diag["contextes_changes"], 24)
        self.assertTrue(all("Gist :" in ex["entree"] for ex in melanges))

    def test_cli_json_strict_et_determinisme(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            j1 = tmp / "a.json"
            w1 = tmp / "w1"
            script = str(RACINE / "tools" / "r31_baseline.py")
            commande = [sys.executable, script, "--date", rb.DATE_DEFAUT,
                        "--json", str(j1), "--work", str(w1)]
            r1 = subprocess.run(commande, capture_output=True, text=True, check=False)
            self.assertEqual(r1.returncode, 0, r1.stderr)
            texte1 = j1.read_text(encoding="utf-8")
            noms = ("predictions_test.jsonl",
                    "predictions_controles_negatifs.jsonl",
                    "predictions_ablations.jsonl")
            preds1 = {nom: (w1 / nom).read_text(encoding="utf-8") for nom in noms}
            r2 = subprocess.run(commande, capture_output=True, text=True, check=False)
            self.assertEqual(r2.returncode, 0, r2.stderr)
            self.assertEqual(texte1, j1.read_text(encoding="utf-8"))
            for nom in noms:
                self.assertEqual(preds1[nom], (w1 / nom).read_text(encoding="utf-8"))
            d1 = json.loads(texte1, parse_constant=_refuser_constante)
            self.assertEqual(d1["schema"], "drave.r31-baseline")
            self.assertEqual(d1["version"], 1)
            self.assertEqual(d1["criteres"]["sha256"],
                             rb.hache_criteres(rb.CRITERES_PRE_ENREGISTRES))
            self.assertTrue(d1["criteres"]["pre_enregistres_utilises"])
            self.assertTrue(d1["verdict"]["criteres_ok"])
            for nom in ("predictions_test.jsonl",
                        "predictions_controles_negatifs.jsonl",
                        "predictions_ablations.jsonl"):
                chemin = w1 / nom
                self.assertTrue(chemin.is_file(), nom)
                lignes = [json.loads(l) for l in
                          chemin.read_text(encoding="utf-8").splitlines() if l.strip()]
                self.assertTrue(lignes, nom)
            lignes_test = [l for l in
                           (w1 / "predictions_test.jsonl").read_text(
                               encoding="utf-8").splitlines() if l.strip()]
            self.assertEqual(len(lignes_test), 24)

    def test_livrables_rapport_et_json(self) -> None:
        jp = RACINE / "reports" / "r31-baseline.json"
        self.assertTrue(jp.is_file())
        d = json.loads(jp.read_text(encoding="utf-8"),
                       parse_constant=_refuser_constante)
        self.assertEqual(d["schema"], "drave.r31-baseline")
        self.assertEqual(d["criteres"]["sha256"],
                         rb.hache_criteres(rb.CRITERES_PRE_ENREGISTRES))
        self.assertTrue(d["verdict"]["criteres_ok"])
        rp = RACINE / "reports" / "rapport-r31-baseline.md"
        self.assertTrue(rp.is_file())
        texte = rp.read_text(encoding="utf-8")
        lignes = texte.splitlines()
        self.assertGreaterEqual(len(lignes), 10)
        tete = "\n".join(lignes[:10])
        for marqueur in ("**Chiffre**", "**Mesure**", "**Dispositif**",
                         "**Contrôle négatif**",
                         "**Ce qui pourrait le rendre faux**"):
            self.assertIn(marqueur, tete)
        self.assertIn(rb.hache_criteres(rb.CRITERES_PRE_ENREGISTRES), texte)
        self.assertIn("Critères pré-enregistrés", texte)
        for nom in ("predictions_test.jsonl",
                    "predictions_controles_negatifs.jsonl",
                    "predictions_ablations.jsonl"):
            self.assertTrue((RACINE / "work" / "r31-baseline" / nom).is_file())


if __name__ == "__main__":
    unittest.main()