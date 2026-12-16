#!/usr/bin/env python3
"""test_format_csv.py — A62 : sixième format pilote `csv`.

Vérifie le rendu RFC 4180 strict (en-tête `type,valeur`, lignes `TITRE`,
`PARAGRAPHE`, `ITEM`, quoting minimal standard, `lineterminator="\\n"`), la
lecture avec `csv.reader` strict et `io.StringIO(newline="")` (préservation de
`\\r`, `\\n`, `\\r\\n`), l'échappement virgule/guillemet/retour ligne, les chaînes
vides, le miroir, l'empreinte, la détection par en-tête, les refus nommés et un
contrôle négatif.
"""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import formats as F  # noqa: E402
from tools.interactions.commun import empreinte  # noqa: E402

TEXTE_LONG = (
    "Texte long avec accents éàü et emoji simple 😀, guillemets « », "
    "virgules, guillemets droits \" et retours \\n littéraux. " * 4
)


class TestFormatCsv(unittest.TestCase):
    def test_rendu_exact(self):
        corps = {"type": "document", "titre": "Titre",
                 "paragraphes": ["Un", "Deux"], "liste": ["a", "b"]}
        r = F.rendre(corps, "csv", langue="fr")
        self.assertTrue(r["ok"], r.get("refus"))
        attendu = (
            "type,valeur\n"
            "TITRE,Titre\n"
            "PARAGRAPHE,Un\n"
            "PARAGRAPHE,Deux\n"
            "ITEM,a\n"
            "ITEM,b\n"
        )
        self.assertEqual(r["surface"], attendu)
        self.assertEqual(r["annotation"]["format"], "csv")

    def test_elements_vides(self):
        corps = {"type": "document", "titre": "",
                 "paragraphes": [], "liste": []}
        r = F.rendre(corps, "csv", langue="fr")
        self.assertTrue(r["ok"], r.get("refus"))
        self.assertEqual(r["surface"], "type,valeur\nTITRE,\n")
        rl = F.lire(r["surface"], "csv")
        self.assertTrue(rl["ok"], rl.get("refus"))
        self.assertEqual(rl["corps"], corps)

        corps_vides = {"type": "document", "titre": "T",
                       "paragraphes": [""], "liste": ["", ""]}
        r2 = F.rendre(corps_vides, "csv", langue="fr")
        self.assertTrue(r2["ok"], r2.get("refus"))
        self.assertEqual(
            r2["surface"],
            "type,valeur\nTITRE,T\nPARAGRAPHE,\nITEM,\nITEM,\n",
        )
        rl2 = F.lire(r2["surface"], "csv")
        self.assertTrue(rl2["ok"], rl2.get("refus"))
        self.assertEqual(rl2["corps"], corps_vides)

    def test_lire_rendre_miroir_empreinte(self):
        docs = [
            {"type": "document", "titre": "Titre simple",
             "paragraphes": ["Un paragraphe."], "liste": ["toit", "chat"]},
            {"type": "document", "titre": "",
             "paragraphes": [], "liste": []},
            {"type": "document", "titre": "éàüçñ 😀",
             "paragraphes": ["", "  espaces  "], "liste": [""]},
            {"type": "document", "titre": "a,b\"c",
             "paragraphes": ["ligne\nsuivante", "retour\rligne"],
             "liste": ["fin\r\nligne", "<html>", "\\n littéral"]},
            {"type": "document", "titre": TEXTE_LONG,
             "paragraphes": [TEXTE_LONG], "liste": [TEXTE_LONG]},
        ]
        for corps in docs:
            emp = empreinte(corps)
            r = F.rendre(corps, "csv", langue="fr")
            self.assertTrue(r["ok"], (corps, r.get("refus")))
            self.assertEqual(r["empreinte"], emp)
            self.assertEqual(r["corps"], corps)
            self.assertEqual(r["annotation"]["format"], "csv")
            rl = F.lire(r["surface"], "csv")
            self.assertTrue(rl["ok"], (corps, rl.get("refus")))
            self.assertEqual(rl["corps"], corps)
            self.assertEqual(rl["empreinte"], emp)
            self.assertEqual(rl["annotation"]["format"], "csv")
            m = F.miroir(r["surface"], "csv")
            self.assertTrue(m["ok"], (corps, m.get("refus")))
            self.assertTrue(m["miroir"]["exact"], (corps, m.get("refus")))
            self.assertEqual(m["miroir"]["corps_avant"], corps)
            self.assertEqual(m["miroir"]["corps_apres"], corps)

    def test_echappement_strict_et_roundtrip(self):
        # Virgule, guillemet et retours ligne : quoting minimal, doublage des guillemets.
        virgule = F.rendre({"type": "document", "titre": "a,b",
                            "paragraphes": [], "liste": []}, "csv")
        self.assertTrue(virgule["ok"], virgule.get("refus"))
        self.assertIn('TITRE,"a,b"\n', virgule["surface"])
        guillemet = F.rendre({"type": "document", "titre": 'a"b',
                              "paragraphes": ['c,"d"'], "liste": []}, "csv")
        self.assertTrue(guillemet["ok"], guillemet.get("refus"))
        self.assertIn('TITRE,"a""b"\n', guillemet["surface"])
        self.assertIn('PARAGRAPHE,"c,""d"""\n', guillemet["surface"])
        retours = F.rendre({"type": "document", "titre": "ligne\nsuivante",
                            "paragraphes": ["retour\rligne", "fin\r\nligne"],
                            "liste": ["\r", "\n", "\r\n"]}, "csv")
        self.assertTrue(retours["ok"], retours.get("refus"))
        self.assertIn('TITRE,"ligne\nsuivante"\n', retours["surface"])
        self.assertIn('PARAGRAPHE,"retour\rligne"\n', retours["surface"])
        self.assertIn('PARAGRAPHE,"fin\r\nligne"\n', retours["surface"])
        lu = F.lire(retours["surface"], "csv")
        self.assertTrue(lu["ok"], lu.get("refus"))
        self.assertEqual(lu["corps"]["titre"], "ligne\nsuivante")
        self.assertEqual(lu["corps"]["paragraphes"], ["retour\rligne", "fin\r\nligne"])
        self.assertEqual(lu["corps"]["liste"], ["\r", "\n", "\r\n"])

        # Tous les pièges du corpus de propriétés : relecture exacte et empreinte.
        pieges = [
            "", " ", "   ", "\t", "éàüçñ", "accent : été, naïve, cœur",
            "« guillemets »", 'guillemets "droits" et \'apostrophe\'',
            "a\\b", "antislash simple \\", "ligne\nsuivante", "retour\rligne",
            "fin\r\nligne", "<html>", "<balise>texte</balise>",
            "# déjà un dièse", "> déjà une citation", "- déjà un item",
            "| cellule | autre |", "|", "😀", "🚀", "emoji simple 🙂",
            "TITRE: faux préfixe", "PARAGRAPHE: faux préfixe", "ITEM: faux préfixe",
            "\\n littéral", "\\r littéral", "  espaces avant et après  ",
            "\r", "\n", "\r\n", "a,b,c", 'a"b"c', "a,b\"c\nd\r\ne",
            TEXTE_LONG,
        ]
        for valeur in pieges:
            with self.subTest(valeur=valeur[:40]):
                corps = {"type": "document", "titre": valeur,
                         "paragraphes": [valeur], "liste": [valeur]}
                rr = F.rendre(corps, "csv", langue="fr")
                self.assertTrue(rr["ok"], rr.get("refus"))
                ll = F.lire(rr["surface"], "csv")
                self.assertTrue(ll["ok"], (valeur, ll.get("refus")))
                self.assertEqual(ll["corps"], corps, valeur)
                self.assertEqual(ll["empreinte"], empreinte(corps), valeur)

    def test_detection(self):
        csv_bloc = F.Csv()
        self.assertEqual(csv_bloc.score_detection("type,valeur\nTITRE,x\n"), 0.9)
        self.assertEqual(csv_bloc.score_detection("type,valeur\n"), 0.9)
        self.assertEqual(csv_bloc.score_detection("type,valeur"), 0.9)
        self.assertEqual(csv_bloc.score_detection("  \n\ttype,valeur\nTITRE,x\n"), 0.9)
        for surface in (
            "", "   ", "\n\n", "TITRE: x\n", "type,valeurx\nTITRE,x\n",
            "type, valeur\nTITRE,x\n", "type,valeur,extra\n", "xxx\ntype,valeur\n",
            "# titre\n", '{"type":"document"}', "<?xml version=\"1.0\"?>",
            "<html><body><h1>T</h1></body></html>", "texte libre",
        ):
            self.assertEqual(csv_bloc.score_detection(surface), 0.0, surface)

        corps = {"type": "document", "titre": "T", "paragraphes": ["P"], "liste": ["I"]}
        surface = F.rendre(corps, "csv")["surface"]
        d = F.detecte(surface)
        self.assertTrue(d["ok"], d.get("refus"))
        self.assertEqual(d["format"], "csv")
        self.assertEqual(F.lire(surface)["format"], "csv")
        # Les autres détections restent intactes.
        for autre, attendu in (
            ("TITRE: x\n", "console-texte"),
            ("<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<document><titre>x</titre>"
             "<paragraphes></paragraphes><liste></liste></document>\n", "xml"),
            ("<html><body><h1>T</h1></body></html>", "html"),
            ("# T\n", "markdown"),
            ('{"type":"document","titre":"t","paragraphes":[],"liste":[]}', "json-rsn"),
        ):
            da = F.detecte(autre)
            self.assertTrue(da["ok"], (autre, da.get("refus")))
            self.assertEqual(da["format"], attendu, autre)

    def test_ambiguite_csv_console(self):
        # A91 : un champ quoté multi-ligne contenant des lignes qui ressemblent à
        # des commandes console ne doit pas faire basculer la détection en console.
        surface = (
            "type,valeur\n"
            "TITRE,T\n"
            'PARAGRAPHE,"ligne avant\n'
            "TITRE: piège\n"
            "PARAGRAPHE: piège\n"
            'ITEM: piège"\n'
        )
        self.assertEqual(F.Csv().score_detection(surface), 0.9)
        self.assertEqual(F.ConsoleTexte().score_detection(surface), 0.0)
        d = F.detecte(surface)
        self.assertTrue(d["ok"], d.get("refus"))
        self.assertEqual(d["format"], "csv")
        lu = F.lire(surface)  # détection automatique, sans format explicite
        self.assertTrue(lu["ok"], lu.get("refus"))
        self.assertEqual(lu["format"], "csv")
        attendu = {
            "type": "document",
            "titre": "T",
            "paragraphes": ["ligne avant\nTITRE: piège\nPARAGRAPHE: piège\nITEM: piège"],
            "liste": [],
        }
        self.assertEqual(lu["corps"], attendu)
        self.assertEqual(lu["empreinte"], empreinte(attendu))

        # Rendu CSV auto : le champ multi-ligne relu à l'identique.
        corps = {
            "type": "document",
            "titre": "T",
            "paragraphes": ["ligne avant\nTITRE: piège"],
            "liste": ["ITEM: piège"],
        }
        rendu = F.rendre(corps, "csv", langue="fr")
        self.assertTrue(rendu["ok"], rendu.get("refus"))
        d2 = F.detecte(rendu["surface"])
        self.assertTrue(d2["ok"], d2.get("refus"))
        self.assertEqual(d2["format"], "csv")
        lu2 = F.lire(rendu["surface"])
        self.assertTrue(lu2["ok"], lu2.get("refus"))
        self.assertEqual(lu2["format"], "csv")
        self.assertEqual(lu2["corps"], corps)

        # Surface console normale : toujours détectée console-texte.
        for console in (
            "TITRE: x\n",
            "TITRE: T\nPARAGRAPHE: P\nITEM: I\n",
        ):
            self.assertEqual(F.ConsoleTexte().score_detection(console), 0.95)
            dc = F.detecte(console)
            self.assertTrue(dc["ok"], (console, dc.get("refus")))
            self.assertEqual(dc["format"], "console-texte", console)
            lc = F.lire(console)
            self.assertTrue(lc["ok"], (console, lc.get("refus")))
            self.assertEqual(lc["format"], "console-texte", console)

        # Mauvais en-tête CSV : refusé, même avec un champ quoté ressemblant à du console.
        invalide = (
            "type,valeurs\n"
            "TITRE,T\n"
            'PARAGRAPHE,"ligne\n'
            'TITRE: x"\n'
        )
        r_inv = F.lire(invalide, "csv")
        self.assertFalse(r_inv["ok"])
        self.assertEqual(r_inv["refus"]["code"], "FORMAT_ILLISIBLE")
        d_inv = F.detecte(invalide)
        self.assertFalse(d_inv["ok"])
        r_auto = F.lire(invalide)
        self.assertFalse(r_auto["ok"])

        # Contrôle négatif : une surface sans format reste refusée.
        self.assertFalse(F.detecte("ceci n'est aucun format")["ok"])

    def test_refus_nommes(self):
        cas_illisibles = [
            "", "   ", "TITRE,x\n", "valeur,type\nTITRE,x\n",
            "type,valeur,extra\nTITRE,x\n",
            "type,valeur\nTITRE\n",
            "type,valeur\nTITRE,x,extra\n",
            "type,valeur\nSECTION,x\n",
            "type,valeur\n",
            "type,valeur\nPARAGRAPHE,p\n",
            "type,valeur\nTITRE,a\nTITRE,b\n",
            "type,valeur\nPARAGRAPHE,p\nTITRE,a\n",
            "type,valeur\nITEM,i\nTITRE,a\n",
            'type,valeur\nTITRE,"a\n',
        ]
        for surface in cas_illisibles:
            with self.subTest(surface=surface[:60]):
                r = F.lire(surface, "csv")
                self.assertFalse(r["ok"], surface)
                self.assertIsNotNone(r.get("refus"), surface)
                self.assertEqual(r["refus"]["code"], "FORMAT_ILLISIBLE", surface)
                self.assertTrue(r["refus"].get("message"), surface)

        # Format inconnu : refus nommé FORMAT_INCONNU.
        csv_valide = "type,valeur\nTITRE,x\nPARAGRAPHE,p\nITEM,i\n"
        for appel in (
            lambda: F.lire(csv_valide, "inconnu"),
            lambda: F.lire(csv_valide, "csv-rsn"),
        ):
            r = appel()
            self.assertFalse(r["ok"])
            self.assertEqual(r["refus"]["code"], "FORMAT_INCONNU")

        # Surface non textuelle : refus nommé, jamais d'exception.
        for surface in (None, 123, b"type,valeur\nTITRE,x\n", ["csv"]):
            r = F.lire(surface, "csv")
            self.assertFalse(r["ok"], surface)
            self.assertEqual(r["refus"]["code"], "FORMAT_ILLISIBLE", surface)
            self.assertTrue(r["refus"].get("message"), surface)

    def test_controle_negatif(self):
        # Le document valide de référence passe…
        corps = {"type": "document", "titre": "T", "paragraphes": ["P"], "liste": ["I"]}
        r = F.rendre(corps, "csv")
        self.assertTrue(r["ok"], r.get("refus"))
        self.assertTrue(F.lire(r["surface"], "csv")["ok"])
        # … mais la même surface sans en-tête, avec largeur ou type altérés échoue.
        surfaces = [
            r["surface"].replace("type,valeur\n", ""),
            r["surface"].replace("TITRE,", "TITRE"),
            r["surface"].replace("PARAGRAPHE,P", "PARAGRAPHE,P,extra"),
            r["surface"].replace("ITEM,I", "ITEMX,I"),
            r["surface"].replace("TITRE,T\n", ""),
            r["surface"] + "INCONNU,x\n",
        ]
        for surface in surfaces:
            self.assertNotEqual(surface, r["surface"])
            lu = F.lire(surface, "csv")
            self.assertFalse(lu["ok"], surface)
            self.assertEqual(lu["refus"]["code"], "FORMAT_ILLISIBLE", surface)
        # Corps invalide ou flottant : refusés nommément au rendu.
        bad_cle = dict(corps, extra=1)
        rb = F.rendre(bad_cle, "csv")
        self.assertFalse(rb["ok"])
        self.assertEqual(rb["refus"]["code"], "CORPS_INVALIDE")
        bad_flottant = {"type": "document", "titre": "t",
                        "paragraphes": [1.5], "liste": []}
        rf = F.rendre(bad_flottant, "csv")
        self.assertFalse(rf["ok"])
        self.assertEqual(rf["refus"]["code"], "CORPS_FLOTTANT")


if __name__ == "__main__":
    unittest.main(verbosity=2)
