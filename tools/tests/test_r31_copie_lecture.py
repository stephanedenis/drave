"""Tests CPU du générateur de supervision copie/lecture R31."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import r31_copie_lecture as cl  # noqa: E402


def _row(doc, maison, code, section, question):
    gist = (f"Le sceau de la maison {maison} porte le code {code}. "
            f"La clé de la maison Ombrel porte le code ZZ-7100. "
            f"Dans ce passage, « elle » désigne la maison {maison}.")
    sortie = f"Le sceau de la maison {maison} porte le code {code}. (section {section})"
    return {
        "id": f"doc{doc}-repondre", "tache": "repondre",
        "instruction": "Réponds.",
        "entree": f"Gist :\n\nSection {section}. {gist}\n\nQuestion : {question}",
        "sortie": sortie, "citation": f"(section {section})", "source_hash": "h",
        "split": "train", "doc_id": f"doc{doc}", "question": question, "gist": gist,
        "section_fait": str(section), "code_attendu": code, "controle_negatif": None,
    }


class TestR31CopieLecture(unittest.TestCase):
    def test_genere_quatre_lignes_par_doc_sans_collision(self):
        src = [_row("1000", "Xavière", "ZB-669", 12, "Quel est le code ?"),
               _row("1001", "Brissac", "MA-508", 10, "Quel est le code ?")]
        ev = [_row("000", "Dorval", "XE-385", 1, "Quel est le code ?")]
        lignes, stats = cl.generer_lignes_copie(src, ev)
        self.assertEqual(len(lignes), 8)
        self.assertEqual(stats["documents"], 2)
        self.assertEqual(stats["lignes_copie"], 8)
        self.assertEqual(stats["par_genre"], {"copie_code": 2, "copie_code2": 2,
                                              "copie_section": 2, "copie_extraire": 2})
        self.assertEqual(stats["collisions_eval"], 0)
        # chaque ligne cite le bon code/section et n'utilise pas le doc d'évaluation
        for x in lignes:
            self.assertIn(x["code_attendu"], x["sortie"])
            self.assertIn(x["doc_id"], ("doc1000", "doc1001"))
            self.assertIn(x["tache"], ("repondre", "extraire"))
            self.assertIn("Gist :", x["entree"])
            self.assertNotIn("XE-385", x["sortie"])
        ex = next(x for x in lignes if x["genre_supervision"] == "copie_extraire")
        self.assertEqual(ex["sortie"], "Le sceau de la maison Xavière porte le code ZB-669.")
        self.assertEqual(ex["citation"], "(section 12)")

    def test_exclut_cible_absente_et_collision_eval(self):
        bad = _row("1002", "Absent", "AA-111", 3, "q")
        bad["gist"] = "rien ici"
        bon = _row("1003", "Valmont", "ME-571", 9, "q")
        ev = [dict(bon)]  # même (instruction, entree, sortie) qu'une éventuelle ligne copie ?
        lignes, stats = cl.generer_lignes_copie([bad, bon], ev)
        self.assertTrue(any("cible_absente" in e for e in stats["exclusions"]))
        # les lignes copie utilisent d'autres entrées que ev ; aucune collision ici
        self.assertEqual(len(lignes), 4)
        # collision forcée : la sortie copie identique + instruction + entrée d'une ligne copie
        ligne0 = dict(lignes[0])
        _, stats2 = cl.generer_lignes_copie([bad, bon], [ligne0])
        self.assertEqual(stats2["collisions_eval"], 1)
        self.assertEqual(stats2["lignes_copie"], 3)


if __name__ == "__main__":
    unittest.main()
