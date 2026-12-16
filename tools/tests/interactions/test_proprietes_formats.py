#!/usr/bin/env python3
"""test_proprietes_formats.py — tests de propriétés des six formats (I01/A17/A62).

Génère un corpus déterministe de 80 documents neutres variés avec
`random.Random(20261216)`, puis vérifie pour chacun des six formats
(`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`) les propriétés du contrat
`drave.format` : rendu, relecture exacte, empreinte, miroir, annotation,
corps neutre (sans clé de format ni flottant), détection et refus nommés.

Contrôles négatifs : corps avec flottant (`CORPS_FLOTTANT`), surface
corrompue ou format inconnu (`FORMAT_ILLISIBLE` / `FORMAT_INCONNU`), surface
non textuelle (`FORMAT_ILLISIBLE`), `lire("")` refusé.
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
from tools.interactions.commun import canon_json  # noqa: E402

SEED = 20261216
N_DOCUMENTS = 80
CLES_DOCUMENT = {"type", "titre", "paragraphes", "liste"}
FORMATS_ATTENDUS = ["console-texte", "html", "json-rsn", "markdown", "xml", "csv"]

# Fragments neutres couvrant accents, emoji simples, guillemets, échappements,
# marqueurs de surface, séparateurs, chaînes vides et pièges de préfixes.
FRAGMENTS = [
    "",
    " ",
    "   ",
    "\t",
    "éàüçñ",
    "accent : été, naïve, cœur",
    "« guillemets »",
    'guillemets "droits" et \'apostrophe\'',
    "a\\b",
    "antislash simple \\",
    "ligne\nsuivante",
    "retour\rligne",
    "fin\r\nligne",
    "<html>",
    "<balise>texte</balise>",
    "# déjà un dièse",
    "> déjà une citation",
    "- déjà un item",
    "| cellule | autre |",
    "|",
    "😀",
    "🚀",
    "emoji simple 🙂",
    "TITRE: faux préfixe",
    "PARAGRAPHE: faux préfixe",
    "ITEM: faux préfixe",
    "\\n littéral",
    "\\r littéral",
    "  espaces avant et après  ",
]

TEXTE_LONG = (
    "Texte long avec accents éàü et emoji simple 😀, guillemets « » et barre | ; "
    "échappements \\ et retours \\n littéraux, suite sans flottant ni clé de format. "
    * 2
)


def _convient_document(corps: dict) -> bool:
    """Vérifie la forme du corps neutre : clés fermées et chaînes uniquement."""
    if not isinstance(corps, dict) or set(corps) != CLES_DOCUMENT:
        return False
    if corps.get("type") != "document" or not isinstance(corps.get("titre"), str):
        return False
    for cle in ("paragraphes", "liste"):
        valeur = corps.get(cle)
        if not isinstance(valeur, list) or any(not isinstance(x, str) for x in valeur):
            return False
    return True


def _contient_flottant(valeur) -> bool:
    """Parcourt un corps JSON et signale la présence d'un flottant."""
    if isinstance(valeur, float):
        return True
    if isinstance(valeur, dict):
        return any(_contient_flottant(v) for v in valeur.values())
    if isinstance(valeur, (list, tuple)):
        return any(_contient_flottant(v) for v in valeur)
    return False


def _cles_format_dans(valeur) -> set[str]:
    """Clés de format interdites dans le corps : `format`, `formats`, etc."""
    trouvees: set[str] = set()
    if isinstance(valeur, dict):
        for cle, val in valeur.items():
            if isinstance(cle, str) and ("format" in cle.lower()):
                trouvees.add(cle)
            trouvees |= _cles_format_dans(val)
    elif isinstance(valeur, (list, tuple)):
        for val in valeur:
            trouvees |= _cles_format_dans(val)
    return trouvees


def _chaine(rng: random.Random, longue_parfois: bool = False) -> str:
    """Compose une chaîne neutre à partir de 1 à 3 fragments tirés au hasard."""
    if longue_parfois and rng.random() < 0.12:
        return TEXTE_LONG
    n = rng.choice([1, 1, 1, 2, 3])
    morceaux = [rng.choice(FRAGMENTS) for _ in range(n)]
    separateur = rng.choice(["", " ", " | ", " ; "])
    return separateur.join(morceaux)


def generer_documents(seed: int = SEED, n: int = N_DOCUMENTS) -> list[dict]:
    """Génère exactement `n` documents neutres variés, déterministes pour `seed`."""
    rng = random.Random(seed)
    # Cas de bord explicites, pour garantir la couverture des pièges demandés.
    documents = [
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
            "titre": "Titre éàü « guillemets »",
            "paragraphes": [TEXTE_LONG],
            "liste": ["\\n littéral", "\\r littéral", "emoji 🙂", "fin\r\nligne"],
        },
        {
            "type": "document",
            "titre": "# déjà un dièse",
            "paragraphes": ["\r", "\n", "\r\n", "\t", "  espaces  "],
            "liste": [],
        },
        {
            "type": "document",
            "titre": 'TITRE: faux préfixe "droits"',
            "paragraphes": ["PARAGRAPHE: faux préfixe", "ITEM: faux préfixe"],
            "liste": ["<balise>texte</balise>", "🚀"],
        },
    ]
    while len(documents) < n:
        titre = _chaine(rng)
        n_paragraphes = rng.choice([0, 0, 1, 1, 2, 3, 4])
        paragraphes = [_chaine(rng, longue_parfois=True) for _ in range(n_paragraphes)]
        n_liste = rng.choice([0, 0, 1, 1, 2, 3])
        liste = [_chaine(rng, longue_parfois=True) for _ in range(n_liste)]
        documents.append({
            "type": "document",
            "titre": titre,
            "paragraphes": paragraphes,
            "liste": liste,
        })
    return documents


class TestProprietesFormats(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.formats = F.formats_ids()
        cls.documents = generer_documents()
        # Rendus précalculés : une seule fois par document × format.
        cls.rendus = {}
        for i, corps in enumerate(cls.documents):
            for fid in cls.formats:
                cls.rendus[(i, fid)] = F.rendre(corps, fid, langue="fr")

    def test_registre_et_corpus(self):
        self.assertEqual(self.formats, FORMATS_ATTENDUS)
        self.assertEqual(len(self.documents), N_DOCUMENTS)
        for corps in self.documents:
            self.assertTrue(_convient_document(corps), corps)
        # Déterminisme : une seconde génération avec la même graine est identique.
        self.assertEqual(generer_documents(), self.documents)
        # Variété : chaînes vides, longues (200+), listes vides, marqueurs présents.
        self.assertTrue(any(d["titre"] == "" for d in self.documents))
        self.assertTrue(any(d["liste"] == [] for d in self.documents))
        self.assertTrue(any(d["paragraphes"] == [] for d in self.documents))
        self.assertTrue(any(
            len(x) > 200
            for d in self.documents
            for x in [d["titre"], *d["paragraphes"], *d["liste"]]
        ))
        textes = [d["titre"] + " " + " ".join(d["paragraphes"]) + " " + " ".join(d["liste"])
                  for d in self.documents]
        tout = "\n".join(textes)
        for marqueur in ("<html>", "# ", "> ", "- ", "|", "\\", "\n", "\r",
                         "é", "😀", "«"):
            self.assertIn(marqueur, tout, marqueur)

    def test_rendre_ok_et_lire_restitue_le_corps(self):
        for (i, fid), r in self.rendus.items():
            with self.subTest(doc=i, format=fid):
                self.assertTrue(r["ok"], (i, fid, r.get("refus")))
                self.assertIsInstance(r["surface"], str)
                rl = F.lire(r["surface"], fid)
                self.assertTrue(rl["ok"], (i, fid, rl.get("refus")))
                self.assertEqual(rl["corps"], self.documents[i], (i, fid))

    def test_empreinte_et_annotation(self):
        for (i, fid), r in self.rendus.items():
            with self.subTest(doc=i, format=fid):
                corps = self.documents[i]
                attendue = F.empreinte(corps)
                self.assertEqual(r["empreinte"], attendue, (i, fid))
                self.assertEqual(r["annotation"]["format"], fid, (i, fid))
                self.assertEqual(r["corps"], corps, (i, fid))
                rl = F.lire(r["surface"], fid)
                self.assertTrue(rl["ok"], (i, fid, rl.get("refus")))
                self.assertEqual(rl["empreinte"], attendue, (i, fid))
                self.assertEqual(rl["annotation"]["format"], fid, (i, fid))

    def test_miroir_exact(self):
        for (i, fid), r in self.rendus.items():
            with self.subTest(doc=i, format=fid):
                self.assertTrue(r["ok"], (i, fid, r.get("refus")))
                m = F.miroir(r["surface"], fid)
                self.assertTrue(m["ok"], (i, fid, m.get("refus")))
                self.assertTrue(m["miroir"]["exact"], (i, fid, m.get("refus")))
                self.assertEqual(m["miroir"]["corps_avant"], self.documents[i], (i, fid))
                self.assertEqual(m["miroir"]["corps_apres"], self.documents[i], (i, fid))
                self.assertEqual(m["empreinte"], F.empreinte(self.documents[i]), (i, fid))
                self.assertEqual(m["format"], fid, (i, fid))

    def test_detection_du_format(self):
        for (i, fid), r in self.rendus.items():
            with self.subTest(doc=i, format=fid):
                self.assertTrue(r["ok"], (i, fid, r.get("refus")))
                d = F.detecte(r["surface"])
                self.assertTrue(d["ok"], (i, fid, d.get("refus")))
                self.assertEqual(d["format"], fid, (i, fid, r["surface"][:80]))
                # La lecture sans format explicite doit aussi retomber sur le bon codec.
                rl = F.lire(r["surface"])
                self.assertTrue(rl["ok"], (i, fid, rl.get("refus")))
                self.assertEqual(rl["format"], fid, (i, fid))
                self.assertEqual(rl["corps"], self.documents[i], (i, fid))

    def test_corps_neutre_sans_cle_de_format_ni_flottant(self):
        for (i, fid), r in self.rendus.items():
            with self.subTest(doc=i, format=fid):
                corps = self.documents[i]
                self.assertFalse(_contient_flottant(corps), (i, fid))
                self.assertEqual(_cles_format_dans(corps), set(), (i, fid))
                rl = F.lire(r["surface"], fid)
                self.assertTrue(rl["ok"], (i, fid, rl.get("refus")))
                relu = rl["corps"]
                self.assertFalse(_contient_flottant(relu), (i, fid))
                self.assertEqual(set(relu), CLES_DOCUMENT, (i, fid))
                self.assertEqual(_cles_format_dans(relu), set(), (i, fid))
                # Le format vit dans l'annotation, pas dans le corps.
                self.assertEqual(rl["annotation"]["format"], fid, (i, fid))
        # Sur des documents neutres sans identifiant de format dans le texte,
        # l'identifiant ne fuit pas non plus dans le corps sérialisé.
        corps_neutre = {"type": "document", "titre": "Simple",
                        "paragraphes": ["Un paragraphe neutre."], "liste": ["a", "b"]}
        for fid in self.formats:
            r = F.rendre(corps_neutre, fid, langue="fr")
            self.assertTrue(r["ok"], (fid, r.get("refus")))
            rl = F.lire(r["surface"], fid)
            self.assertTrue(rl["ok"], (fid, rl.get("refus")))
            self.assertNotIn(fid, canon_json(rl["corps"]), fid)

    def test_controles_negatifs(self):
        # Corps avec flottant : refusé nommé CORPS_FLOTTANT dans tous les formats.
        corps_flottants = [
            {"type": "document", "titre": "t", "paragraphes": [1.5], "liste": []},
            {"type": "document", "titre": "t", "paragraphes": [], "liste": [0.1]},
            {"type": "document", "titre": 2.5, "paragraphes": [], "liste": []},
        ]
        for fid in self.formats:
            for corps in corps_flottants:
                r = F.rendre(corps, fid, langue="fr")
                self.assertFalse(r["ok"], (fid, corps))
                self.assertIsNotNone(r.get("refus"), (fid, corps))
                self.assertEqual(r["refus"]["code"], "CORPS_FLOTTANT", (fid, corps))
                self.assertTrue(r["refus"].get("message"), (fid, corps))

        # Format inconnu : refusé nommé FORMAT_INCONNU.
        for appel in (
            lambda: F.lire("TITRE: x\n", "inconnu"),
            lambda: F.rendre(self.documents[0], "inconnu"),
            lambda: F.miroir("TITRE: x\n", "inconnu"),
            lambda: F.detecte(""),
            lambda: F.detecte("ceci n'est aucun format"),
        ):
            r = appel()
            self.assertFalse(r["ok"])
            self.assertEqual(r["refus"]["code"], "FORMAT_INCONNU", r.get("refus"))
            self.assertTrue(r["refus"].get("message"))

        # Surfaces corrompues : refus nommé FORMAT_ILLISIBLE, jamais d'exception.
        surfaces_corrompues = [
            ("console-texte", "TITRE: x\nligne inconnue\n"),
            ("console-texte", "PARAGRAPHE: sans titre\n"),
            ("console-texte", "TITRE: a\nTITRE: b\n"),
            ("console-texte", "TITRE: x\n\nPARAGRAPHE: y\n"),
            ("html", "<html><body><h1>T</h1><blink>x</blink></body></html>"),
            ("html", "<html><body><p>sans titre</p></body></html>"),
            ("html", "<html><body><h1><p>nid</p></h1></body></html>"),
            ("json-rsn", "{pas du json"),
            ("json-rsn", '["pas", "un", "objet"]'),
            ("json-rsn", '{"type":"document","titre":"t","paragraphes":[],"liste":[],"x":1.5}'),
            ("markdown", "# T\nligne non reconnue\n"),
            ("markdown", "> paragraphe sans titre\n"),
            ("markdown", "# a\n# b\n"),
            ("csv", "TITRE,x\n"),
            ("csv", "type,valeur\nTITRE\n"),
            ("csv", "type,valeur\nINCONNU,x\nTITRE,t\n"),
            ("csv", "type,valeur\nPARAGRAPHE,p\nTITRE,t\n"),
            ("csv", "type,valeur\nTITRE,a\nTITRE,b\n"),
            ("csv", 'type,valeur\nTITRE,"a\n'),
        ]
        for fid, surface in surfaces_corrompues:
            r = F.lire(surface, fid)
            self.assertFalse(r["ok"], (fid, surface))
            self.assertIsNotNone(r.get("refus"), (fid, surface))
            self.assertIn(r["refus"]["code"],
                          {"FORMAT_ILLISIBLE", "CORPS_FLOTTANT"}, (fid, surface))
            self.assertTrue(r["refus"].get("message"), (fid, surface))
        self.assertEqual(
            F.lire('{"type":"document","titre":"t","paragraphes":[],"liste":[],"x":1.5}',
                   "json-rsn")["refus"]["code"],
            "CORPS_FLOTTANT",
        )

        # Surface non textuelle : refusée nommée par lire, detecte et miroir.
        for surface in (None, 123, b"octets", ["liste"]):
            for appel in (
                lambda s=surface: F.lire(s, "html"),
                lambda s=surface: F.lire(s, None),
                lambda s=surface: F.detecte(s),
                lambda s=surface: F.miroir(s, "html"),
            ):
                r = appel()
                self.assertFalse(r["ok"], surface)
                self.assertIsNotNone(r.get("refus"), surface)
                self.assertEqual(r["refus"]["code"], "FORMAT_ILLISIBLE", (surface, r.get("refus")))
                self.assertTrue(r["refus"].get("message"), surface)

        # Surface vide : refusée avec code nommé (format explicite ou détection).
        r_vide_console = F.lire("", "console-texte")
        self.assertFalse(r_vide_console["ok"])
        self.assertEqual(r_vide_console["refus"]["code"], "FORMAT_ILLISIBLE")
        r_vide_markdown = F.lire("", "markdown")
        self.assertFalse(r_vide_markdown["ok"])
        self.assertEqual(r_vide_markdown["refus"]["code"], "FORMAT_ILLISIBLE")
        r_vide_html = F.lire("", "html")
        self.assertFalse(r_vide_html["ok"])
        self.assertEqual(r_vide_html["refus"]["code"], "FORMAT_ILLISIBLE")
        r_vide_json = F.lire("", "json-rsn")
        self.assertFalse(r_vide_json["ok"])
        self.assertEqual(r_vide_json["refus"]["code"], "FORMAT_ILLISIBLE")
        r_vide_csv = F.lire("", "csv")
        self.assertFalse(r_vide_csv["ok"])
        self.assertEqual(r_vide_csv["refus"]["code"], "FORMAT_ILLISIBLE")
        r_vide_auto = F.lire("")
        self.assertFalse(r_vide_auto["ok"])
        self.assertEqual(r_vide_auto["refus"]["code"], "FORMAT_INCONNU")
        r_vide_miroir = F.miroir("", "html")
        self.assertFalse(r_vide_miroir["ok"])
        self.assertEqual(r_vide_miroir["refus"]["code"], "FORMAT_ILLISIBLE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
