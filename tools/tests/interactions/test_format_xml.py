#!/usr/bin/env python3
"""test_format_xml.py — A17 : cinquième format pilote `xml`.

Vérifie le rendu fermé, la lecture par `xml.etree.ElementTree` avec schéma
fermé, l'échappement strict (& < > et CR en &#13;), le miroir, l'empreinte,
la détection par préfixe, les refus nommés et un contrôle négatif.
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
    "symboles < & > et retours \\n littéraux. " * 4
)


class TestFormatXml(unittest.TestCase):
    def test_rendu_exact(self):
        corps = {"type": "document", "titre": "Titre",
                 "paragraphes": ["Un", "Deux"], "liste": ["a", "b"]}
        r = F.rendre(corps, "xml", langue="fr")
        self.assertTrue(r["ok"], r.get("refus"))
        attendu = (
            '<?xml version="1.0" encoding="utf-8"?>\n'
            "<document><titre>Titre</titre>"
            "<paragraphes><p>Un</p><p>Deux</p></paragraphes>"
            "<liste><item>a</item><item>b</item></liste></document>\n"
        )
        self.assertEqual(r["surface"], attendu)
        self.assertEqual(r["annotation"]["format"], "xml")

    def test_elements_vides(self):
        corps = {"type": "document", "titre": "",
                 "paragraphes": [], "liste": []}
        r = F.rendre(corps, "xml", langue="fr")
        self.assertTrue(r["ok"], r.get("refus"))
        self.assertEqual(
            r["surface"],
            '<?xml version="1.0" encoding="utf-8"?>\n'
            "<document><titre></titre><paragraphes></paragraphes>"
            "<liste></liste></document>\n",
        )
        rl = F.lire(r["surface"], "xml")
        self.assertTrue(rl["ok"], rl.get("refus"))
        self.assertEqual(rl["corps"], corps)

    def test_lire_rendre_miroir_empreinte(self):
        docs = [
            {"type": "document", "titre": "Titre simple",
             "paragraphes": ["Un paragraphe."], "liste": ["toit", "chat"]},
            {"type": "document", "titre": "",
             "paragraphes": [], "liste": []},
            {"type": "document", "titre": "éàüçñ 😀",
             "paragraphes": ["", "  espaces  "], "liste": [""]},
            {"type": "document", "titre": "<balise>texte</balise>",
             "paragraphes": ["a & b < c > d", "ligne\nsuivante", "retour\rligne"],
             "liste": ["fin\r\nligne", "&amp;", "\\<"]},
            {"type": "document", "titre": TEXTE_LONG,
             "paragraphes": [TEXTE_LONG], "liste": [TEXTE_LONG]},
        ]
        for corps in docs:
            emp = empreinte(corps)
            r = F.rendre(corps, "xml", langue="fr")
            self.assertTrue(r["ok"], (corps, r.get("refus")))
            self.assertEqual(r["empreinte"], emp)
            self.assertEqual(r["corps"], corps)
            self.assertEqual(r["annotation"]["format"], "xml")
            rl = F.lire(r["surface"], "xml")
            self.assertTrue(rl["ok"], (corps, rl.get("refus")))
            self.assertEqual(rl["corps"], corps)
            self.assertEqual(rl["empreinte"], emp)
            self.assertEqual(rl["annotation"]["format"], "xml")
            m = F.miroir(r["surface"], "xml")
            self.assertTrue(m["ok"], (corps, m.get("refus")))
            self.assertTrue(m["miroir"]["exact"], (corps, m.get("refus")))
            self.assertEqual(m["miroir"]["corps_avant"], corps)
            self.assertEqual(m["miroir"]["corps_apres"], corps)

    def test_echappement_strict_et_roundtrip(self):
        cas = "a & b < c > d"
        r = F.rendre({"type": "document", "titre": cas, "paragraphes": [cas],
                      "liste": [cas]}, "xml")
        self.assertTrue(r["ok"], r.get("refus"))
        self.assertIn("a &amp; b &lt; c &gt; d", r["surface"])
        self.assertNotIn("< c >", r["surface"])

        # CR encodé en référence pour survivre au parsing (XML normalise CR/CRLF).
        r_cr = F.rendre({"type": "document", "titre": "retour\rligne",
                         "paragraphes": ["fin\r\nligne"], "liste": ["\r"]}, "xml")
        self.assertTrue(r_cr["ok"], r_cr.get("refus"))
        self.assertIn("retour&#13;ligne", r_cr["surface"])
        self.assertIn("fin&#13;\nligne", r_cr["surface"])
        self.assertNotIn("\r", r_cr["surface"])
        lu = F.lire(r_cr["surface"], "xml")
        self.assertTrue(lu["ok"], lu.get("refus"))
        self.assertEqual(lu["corps"]["titre"], "retour\rligne")
        self.assertEqual(lu["corps"]["paragraphes"], ["fin\r\nligne"])
        self.assertEqual(lu["corps"]["liste"], ["\r"])

        # Pas de double échappement au roundtrip : `<`, `\ <`, `&amp;`, `&lt;`, etc.
        pieges = [
            "&", "<", ">", "&amp;", "&lt;", "&gt;", "&#13;",
            "\\<", "\\>", "\\&", "<balise>texte</balise>",
            '"guillemets"', "'apostrophe'", "« guillemets »",
            "éàüçñ", "😀🚀", "🙂", "", "  espaces avant et après  ",
            "ligne\nsuivante", "retour\rligne", "fin\r\nligne",
            "\r", "\n", "\r\n", "\t", TEXTE_LONG,
            "<?xml version=\"1.0\"?>", "<!-- commentaire -->",
        ]
        for valeur in pieges:
            with self.subTest(valeur=valeur[:40]):
                corps = {"type": "document", "titre": valeur,
                         "paragraphes": [valeur], "liste": [valeur]}
                rr = F.rendre(corps, "xml", langue="fr")
                self.assertTrue(rr["ok"], rr.get("refus"))
                ll = F.lire(rr["surface"], "xml")
                self.assertTrue(ll["ok"], (valeur, ll.get("refus")))
                self.assertEqual(ll["corps"], corps, valeur)
                self.assertEqual(ll["empreinte"], empreinte(corps), valeur)
        # Un `&amp;` du corps devient `&amp;amp;` dans la surface puis redevient `&amp;`.
        r_amp = F.rendre({"type": "document", "titre": "&amp;",
                          "paragraphes": [], "liste": []}, "xml")
        self.assertIn("<titre>&amp;amp;</titre>", r_amp["surface"])
        self.assertEqual(F.lire(r_amp["surface"], "xml")["corps"]["titre"], "&amp;")

    def test_detection(self):
        xml = F.Xml()
        self.assertEqual(xml.score_detection('<?xml version="1.0"?><document/>'), 0.9)
        self.assertEqual(xml.score_detection("<document><titre>x</titre></document>"), 0.9)
        self.assertEqual(xml.score_detection("  \n\t<document>"), 0.9)
        self.assertEqual(xml.score_detection("  <?xml"), 0.9)
        for surface in ("", "TITRE: x\n", "# titre\n", '{"type":"document"}',
                        "<html><body><h1>T</h1></body></html>", "texte libre",
                        "<!-- commentaire -->"):
            self.assertEqual(xml.score_detection(surface), 0.0, surface)
        corps = {"type": "document", "titre": "T", "paragraphes": ["P"], "liste": ["I"]}
        surface = F.rendre(corps, "xml")["surface"]
        d = F.detecte(surface)
        self.assertTrue(d["ok"], d.get("refus"))
        self.assertEqual(d["format"], "xml")
        self.assertEqual(F.lire(surface)["format"], "xml")
        # La détection HTML par préfixe reste intacte.
        dh = F.detecte("<html><body><h1>T</h1></body></html>")
        self.assertTrue(dh["ok"], dh.get("refus"))
        self.assertEqual(dh["format"], "html")

    def test_refus_nommes(self):
        valide_debut = '<?xml version="1.0" encoding="utf-8"?>\n<document>'
        cas_illisibles = [
            "", "TITRE: x\n", "<document>", "<document><titre>x",
            "<?xml version=\"1.0\"?><document><titre>x</titre>",
            "<autre><titre>x</titre><paragraphes></paragraphes><liste></liste></autre>",
            "<document><titre>x</titre><paragraphes></paragraphes><inconnue/></document>",
            "<document><titre>x</titre><paragraphes><div>a</div></paragraphes><liste></liste></document>",
            "<document><titre>x</titre><paragraphes></paragraphes><liste><li>x</li></liste></document>",
            "<document><titre><b>x</b></titre><paragraphes></paragraphes><liste></liste></document>",
            "<document lang=\"fr\"><titre>x</titre><paragraphes></paragraphes><liste></liste></document>",
            "<document><titre id=\"1\">x</titre><paragraphes></paragraphes><liste></liste></document>",
            "<document><titre>x</titre><paragraphes><p class=\"a\">a</p></paragraphes><liste></liste></document>",
            "<document><titre>x</titre><paragraphes></paragraphes><liste><item k=\"v\">a</item></liste></document>",
            "<document><paragraphes></paragraphes><liste></liste></document>",
            "<document></document>",
            "<document><titre>a</titre><titre>b</titre><paragraphes></paragraphes><liste></liste></document>",
            "<document><paragraphes></paragraphes><titre>x</titre><liste></liste></document>",
            "<document>texte<titre>x</titre><paragraphes></paragraphes><liste></liste></document>",
            "<document><titre>x</titre>texte<paragraphes></paragraphes><liste></liste></document>",
            "<document><titre>x</titre><paragraphes>texte<p>a</p></paragraphes><liste></liste></document>",
            "<document><titre>x</titre><paragraphes><p>a</p>texte<p>b</p></paragraphes><liste></liste></document>",
            valide_debut + "<!-- commentaire --><titre>x</titre><paragraphes></paragraphes><liste></liste></document>",
        ]
        for surface in cas_illisibles:
            with self.subTest(surface=surface[:60]):
                r = F.lire(surface, "xml")
                self.assertFalse(r["ok"], surface)
                self.assertIsNotNone(r.get("refus"), surface)
                self.assertEqual(r["refus"]["code"], "FORMAT_ILLISIBLE", surface)
                self.assertTrue(r["refus"].get("message"), surface)

        # Format inconnu : refus nommé FORMAT_INCONNU.
        xml_valide = ('<?xml version="1.0" encoding="utf-8"?>\n'
                      "<document><titre>x</titre><paragraphes></paragraphes>"
                      "<liste></liste></document>\n")
        r = F.lire(xml_valide, "inconnu")
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "FORMAT_INCONNU")
        corps = {"type": "document", "titre": "x", "paragraphes": [], "liste": []}
        r = F.rendre(corps, "xml-rsn")
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "FORMAT_INCONNU")

        # Surface non textuelle : refus nommé, jamais d'exception.
        for surface in (None, 123, b"<document/>", ["xml"]):
            r = F.lire(surface, "xml")
            self.assertFalse(r["ok"], surface)
            self.assertEqual(r["refus"]["code"], "FORMAT_ILLISIBLE", surface)

    def test_controle_negatif(self):
        # Le document valide de référence passe…
        corps = {"type": "document", "titre": "T", "paragraphes": ["P"], "liste": ["I"]}
        r = F.rendre(corps, "xml")
        self.assertTrue(r["ok"], r.get("refus"))
        self.assertTrue(F.lire(r["surface"], "xml")["ok"])
        # … mais le même document avec une balise inconnue, un attribut ou sans titre échoue.
        surfaces = [
            r["surface"].replace("<item>I</item>", "<item>I</item><extra>x</extra>"),
            r["surface"].replace("<document>", '<document version="1">'),
            r["surface"].replace("<titre>T</titre>", ""),
        ]
        for surface in surfaces:
            self.assertNotEqual(surface, r["surface"])
            lu = F.lire(surface, "xml")
            self.assertFalse(lu["ok"], surface)
            self.assertEqual(lu["refus"]["code"], "FORMAT_ILLISIBLE", surface)
        # Corps invalide ou flottant : refusés nommément au rendu.
        bad_cle = dict(corps, extra=1)
        rb = F.rendre(bad_cle, "xml")
        self.assertFalse(rb["ok"])
        self.assertEqual(rb["refus"]["code"], "CORPS_INVALIDE")
        bad_flottant = {"type": "document", "titre": "t",
                        "paragraphes": [1.5], "liste": []}
        rf = F.rendre(bad_flottant, "xml")
        self.assertFalse(rf["ok"])
        self.assertEqual(rf["refus"]["code"], "CORPS_FLOTTANT")


if __name__ == "__main__":
    unittest.main(verbosity=2)
