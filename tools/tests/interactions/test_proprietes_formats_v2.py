#!/usr/bin/env python3
"""test_proprietes_formats_v2.py — propriétés des six formats sur corpus aléatoire (A254).

Génère 60 corps `document` valides variés et déterministes avec
`random.Random(20261216)` (Unicode, `\\r\\n`, guillemets, `<`, `>`, `&`, `#`, `- `,
espaces, chaînes vides ; aucun caractère de contrôle interdit par XML), puis
vérifie pour les six formats (`console-texte`, `html`, `json-rsn`, `markdown`,
`xml`, `csv`) :

- `F.rendre(corps, fmt)` → `F.lire(surface, fmt)` fidèle (`ok`, corps égal) ;
- `F.miroir` exact et surface rendue égale à la surface canonique ;
- `F.empreinte` égale avant/après, annotations `format` et empreinte justes ;
- déterminisme (deux appels identiques) ;
- `F.detecte` non vide et format défini ;
- trois contrôles négatifs par format (surface invalide → refus nommé, jamais
  d'exception) ;
- XML avec `<!DOCTYPE document>` valide lu et détecté comme `xml` (A215).
"""
from __future__ import annotations

import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import formats as F  # noqa: E402

SEED = 20261216
N_CORPS = 60
CLES_DOCUMENT = {"type", "titre", "paragraphes", "liste"}
FORMATS_ATTENDUS = ["console-texte", "html", "json-rsn", "markdown", "xml", "csv"]

# Fragments neutres : aucun caractère de contrôle interdit XML (seuls \t, \n et \r
# sont tolérés par XML 1.0).
FRAGMENTS = [
    "",
    " ",
    "   ",
    "\t",
    "éàüçñ",
    "accent : été, naïve, cœur",
    "« guillemets »",
    'guillemets "droits" et \'apostrophe\'',
    "&",
    "a & b < c > d",
    "<balise>texte</balise>",
    "&amp; littéral",
    "# déjà un dièse",
    "- déjà un item",
    "> déjà une citation",
    "TITRE: faux préfixe",
    "PARAGRAPHE: faux préfixe",
    "ITEM: faux préfixe",
    "ligne\nsuivante",
    "retour\rligne",
    "fin\r\nligne",
    "\\n littéral",
    "\\r littéral",
    "a\\b",
    "| cellule | autre |",
    "  espaces avant et après  ",
    "😀",
    "🚀",
    "emoji simple 🙂",
    "中文 日本語 العربية",
    "œuf, garçon, Noël",
]

TEXTE_LONG = (
    "Texte long avec accents éàü et emoji simple 😀, guillemets « » et barre | ; "
    "échappements \\ et retours \\n littéraux, sans flottant ni clé de format. "
    * 2
)


def _convient_document(corps: dict) -> bool:
    """Forme du corps neutre : clés fermées et chaînes uniquement."""
    if not isinstance(corps, dict) or set(corps) != CLES_DOCUMENT:
        return False
    if corps.get("type") != "document" or not isinstance(corps.get("titre"), str):
        return False
    for cle in ("paragraphes", "liste"):
        valeur = corps.get(cle)
        if not isinstance(valeur, list) or any(not isinstance(x, str) for x in valeur):
            return False
    return True


def _caractere_controle_interdit(texte: str) -> bool:
    """Vrai si `texte` contient un caractère de contrôle XML 1.0 interdit."""
    return any(ord(c) < 0x20 and c not in "\t\n\r" for c in texte)


def _chaine(rng: random.Random, longue_parfois: bool = False) -> str:
    """Compose une chaîne neutre à partir de 1 à 3 fragments tirés au hasard."""
    if longue_parfois and rng.random() < 0.12:
        return TEXTE_LONG
    n = rng.choice([1, 1, 1, 2, 3])
    morceaux = [rng.choice(FRAGMENTS) for _ in range(n)]
    separateur = rng.choice(["", " ", " | ", " ; "])
    return separateur.join(morceaux)


def generer_corps(seed: int = SEED, n: int = N_CORPS) -> list[dict]:
    """Génère exactement `n` corps neutres variés, déterministes pour `seed`."""
    rng = random.Random(seed)
    # Cas de bord explicites pour couvrir les pièges demandés.
    corps_liste = [
        {"type": "document", "titre": "", "paragraphes": [], "liste": []},
        {"type": "document", "titre": "   ", "paragraphes": [""], "liste": [""]},
        {
            "type": "document",
            "titre": "<html>",
            "paragraphes": ["# déjà un dièse", "> déjà une citation", "- déjà un item", "|"],
            "liste": ["a\\b", "ligne\nsuivante", "retour\rligne", "😀"],
        },
        {
            "type": "document",
            "titre": 'Titre éàü « guillemets » "droits"',
            "paragraphes": [TEXTE_LONG],
            "liste": ["\\n littéral", "\\r littéral", "emoji 🙂", "fin\r\nligne"],
        },
        {
            "type": "document",
            "titre": "# déjà un dièse",
            "paragraphes": ["&", "a & b < c > d", "\r", "\n", "\r\n", "\t", "  espaces  "],
            "liste": [],
        },
        {
            "type": "document",
            "titre": "TITRE: faux préfixe 'apostrophe' & <balise>",
            "paragraphes": ["PARAGRAPHE: faux préfixe", "ITEM: faux préfixe"],
            "liste": ["# pas un titre", "- pas un item", "> pas une citation", "🚀"],
        },
    ]
    while len(corps_liste) < n:
        titre = _chaine(rng)
        n_paragraphes = rng.choice([0, 0, 1, 1, 2, 3, 4])
        paragraphes = [_chaine(rng, longue_parfois=True) for _ in range(n_paragraphes)]
        n_liste = rng.choice([0, 0, 1, 1, 2, 3])
        liste = [_chaine(rng, longue_parfois=True) for _ in range(n_liste)]
        corps_liste.append({
            "type": "document",
            "titre": titre,
            "paragraphes": paragraphes,
            "liste": liste,
        })
    return corps_liste


# Trois surfaces invalides par format : refus nommé attendu, jamais d'exception.
NEGATIFS: dict[str, list[tuple[str, str]]] = {
    "console-texte": [
        ("TITRE: x\nligne inconnue\n", "FORMAT_ILLISIBLE"),
        ("PARAGRAPHE: sans titre\n", "FORMAT_ILLISIBLE"),
        ("TITRE: a\nTITRE: b\n", "FORMAT_ILLISIBLE"),
    ],
    "html": [
        ("<html><body><h1>T</h1><blink>x</blink></body></html>", "FORMAT_ILLISIBLE"),
        ("<html><body><p>sans titre</p></body></html>", "FORMAT_ILLISIBLE"),
        ("<html><body><h1><p>nid</p></h1></body></html>", "FORMAT_ILLISIBLE"),
    ],
    "json-rsn": [
        ("{pas du json", "FORMAT_ILLISIBLE"),
        ('["pas", "un", "objet"]', "FORMAT_ILLISIBLE"),
        ('{"type":"document","titre":"t","paragraphes":[],"liste":[],"x":1.5}',
         "CORPS_FLOTTANT"),
    ],
    "markdown": [
        ("# T\nligne non reconnue\n", "FORMAT_ILLISIBLE"),
        ("> paragraphe sans titre\n", "FORMAT_ILLISIBLE"),
        ("# a\n# b\n", "FORMAT_ILLISIBLE"),
    ],
    "xml": [
        ("<racine><titre>t</titre></racine>", "FORMAT_ILLISIBLE"),
        ("<document><titre>t</titre><paragraphes></paragraphes></document>",
         "FORMAT_ILLISIBLE"),
        ("<document><titre>a & b</titre><paragraphes></paragraphes>"
         "<liste></liste></document>", "FORMAT_ILLISIBLE"),
    ],
    "csv": [
        ("TITRE,x\n", "FORMAT_ILLISIBLE"),
        ("type,valeur\nTITRE\n", "FORMAT_ILLISIBLE"),
        ('type,valeur\nTITRE,"a\n', "FORMAT_ILLISIBLE"),
    ],
}

DOCTYPE_DOCUMENT = (
    "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n"
    "<!DOCTYPE document>\n"
    "<document><titre>T &amp; é</titre>"
    "<paragraphes><p>a&lt;b</p></paragraphes>"
    "<liste><item>i</item></liste></document>\n"
)

DOCTYPE_DOCUMENT_SANS_DECLARATION = (
    "<!DOCTYPE document>\n"
    "<document><titre>Titre</titre>"
    "<paragraphes><p>paragraphe</p></paragraphes>"
    "<liste><item>item</item></liste></document>\n"
)


class TestProprietesFormatsV2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.formats = F.formats_ids()
        cls.corps = generer_corps()
        cls.rendus = {
            (i, fid): F.rendre(corps, fid, langue="fr")
            for i, corps in enumerate(cls.corps)
            for fid in cls.formats
        }

    def test_registre_corpus_et_seed(self):
        self.assertEqual(self.formats, FORMATS_ATTENDUS)
        self.assertEqual(len(self.corps), N_CORPS)
        for corps in self.corps:
            self.assertTrue(_convient_document(corps), corps)
            textes = [corps["titre"], *corps["paragraphes"], *corps["liste"]]
            for texte in textes:
                self.assertFalse(_caractere_controle_interdit(texte), repr(texte))
        # Déterminisme : une seconde génération avec la même graine est identique.
        self.assertEqual(generer_corps(), self.corps)
        # Variété : chaînes vides, longues, listes/paragraphes vides, marqueurs.
        self.assertTrue(any(d["titre"] == "" for d in self.corps))
        self.assertTrue(any(d["titre"] == "   " for d in self.corps))
        self.assertTrue(any(d["liste"] == [] for d in self.corps))
        self.assertTrue(any(d["paragraphes"] == [] for d in self.corps))
        self.assertTrue(any(
            len(x) > 200
            for d in self.corps
            for x in [d["titre"], *d["paragraphes"], *d["liste"]]
        ))
        tout = "\n".join(
            " ".join([d["titre"], *d["paragraphes"], *d["liste"]])
            for d in self.corps
        )
        for marqueur in ("é", "😀", "«", '"', "'", "<", ">", "&", "# ", "- ",
                         "\r\n", "  "):
            self.assertIn(marqueur, tout, marqueur)

    def test_rendre_lire_fidele_empreinte_et_annotations(self):
        for i, corps in enumerate(self.corps):
            attendue = F.empreinte(corps)
            for fid in self.formats:
                with self.subTest(doc=i, format=fid):
                    r = self.rendus[(i, fid)]
                    self.assertTrue(r["ok"], (i, fid, r.get("refus")))
                    self.assertIsInstance(r["surface"], str)
                    self.assertEqual(r["corps"], corps, (i, fid))
                    self.assertEqual(r["empreinte"], attendue, (i, fid))
                    self.assertEqual(r["annotation"]["format"], fid, (i, fid))
                    rl = F.lire(r["surface"], fid)
                    self.assertTrue(rl["ok"], (i, fid, rl.get("refus")))
                    self.assertEqual(rl["format"], fid, (i, fid))
                    self.assertEqual(rl["corps"], corps, (i, fid))
                    self.assertEqual(rl["empreinte"], attendue, (i, fid))
                    self.assertEqual(rl["annotation"]["format"], fid, (i, fid))

    def test_miroir_exact_et_surface_canonique(self):
        for i, corps in enumerate(self.corps):
            attendue = F.empreinte(corps)
            for fid in self.formats:
                with self.subTest(doc=i, format=fid):
                    r = self.rendus[(i, fid)]
                    self.assertTrue(r["ok"], (i, fid, r.get("refus")))
                    m = F.miroir(r["surface"], fid)
                    self.assertTrue(m["ok"], (i, fid, m.get("refus")))
                    self.assertEqual(m["format"], fid, (i, fid))
                    self.assertEqual(m["empreinte"], attendue, (i, fid))
                    self.assertTrue(m["miroir"]["exact"], (i, fid, m.get("refus")))
                    self.assertEqual(m["miroir"]["corps_avant"], corps, (i, fid))
                    self.assertEqual(m["miroir"]["corps_apres"], corps, (i, fid))
                    self.assertEqual(m["miroir"]["empreinte_avant"], attendue, (i, fid))
                    self.assertEqual(m["miroir"]["empreinte_apres"], attendue, (i, fid))
                    self.assertEqual(m["miroir"]["surface_rendue"], r["surface"], (i, fid))

    def test_detecte_et_determinisme(self):
        for i, corps in enumerate(self.corps):
            for fid in self.formats:
                with self.subTest(doc=i, format=fid):
                    r = self.rendus[(i, fid)]
                    self.assertTrue(r["ok"], (i, fid, r.get("refus")))
                    surface = r["surface"]
                    d = F.detecte(surface)
                    self.assertTrue(d["ok"], (i, fid, d.get("refus")))
                    self.assertIsNotNone(d.get("format"), (i, fid))
                    self.assertIn(d["format"], self.formats, (i, fid))
                    self.assertEqual(d["format"], fid, (i, fid, surface[:80]))
                    # Déterminisme : deux appels rendent exactement la même enveloppe.
                    r2 = F.rendre(corps, fid, langue="fr")
                    self.assertEqual(r2, r, (i, fid))
                    rl1 = F.lire(surface, fid)
                    rl2 = F.lire(surface, fid)
                    self.assertTrue(rl1["ok"], (i, fid, rl1.get("refus")))
                    self.assertEqual(rl2, rl1, (i, fid))
                    self.assertEqual(rl1["corps"], corps, (i, fid))

    def test_controles_negatifs_par_format(self):
        self.assertEqual(set(NEGATIFS), set(self.formats))
        for fid in self.formats:
            self.assertEqual(len(NEGATIFS[fid]), 3, fid)
            for surface, code_attendu in NEGATIFS[fid]:
                with self.subTest(format=fid, surface=surface[:40]):
                    try:
                        r = F.lire(surface, fid)
                    except Exception as exc:  # noqa: BLE001
                        self.fail(f"{fid} a levé {type(exc).__name__} : {exc}")
                    self.assertIsInstance(r, dict)
                    self.assertFalse(r["ok"], (fid, surface))
                    refus = r.get("refus")
                    self.assertIsInstance(refus, dict, (fid, surface))
                    self.assertEqual(refus.get("code"), code_attendu, (fid, surface, refus))
                    self.assertIn(refus.get("code"),
                                  {"FORMAT_INCONNU", "FORMAT_ILLISIBLE",
                                   "CORPS_INVALIDE", "CORPS_FLOTTANT"},
                                  (fid, surface))
                    self.assertTrue(refus.get("message"), (fid, surface))

    def test_xml_doctype_document_a215(self):
        for surface in (DOCTYPE_DOCUMENT, DOCTYPE_DOCUMENT_SANS_DECLARATION):
            with self.subTest(surface=surface[:40]):
                rl = F.lire(surface, "xml")
                self.assertTrue(rl["ok"], rl.get("refus"))
                self.assertEqual(rl["format"], "xml")
                self.assertEqual(rl["annotation"]["format"], "xml")
                self.assertEqual(rl["corps"]["type"], "document")
                self.assertEqual(rl["empreinte"], F.empreinte(rl["corps"]))
                rl_auto = F.lire(surface)
                self.assertTrue(rl_auto["ok"], rl_auto.get("refus"))
                self.assertEqual(rl_auto["format"], "xml")
                self.assertEqual(rl_auto["corps"], rl["corps"])
                d = F.detecte(surface)
                self.assertTrue(d["ok"], d.get("refus"))
                self.assertEqual(d["format"], "xml")
                self.assertIsNotNone(d["annotation"].get("format"))
                self.assertEqual(d["annotation"]["format"], "xml")


if __name__ == "__main__":
    unittest.main(verbosity=2)
