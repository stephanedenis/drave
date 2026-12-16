#!/usr/bin/env python3
"""A269 — fuzz déterministe de la détection et de la lecture des formats.

Génère 400 chaînes aléatoires et adversariales avec ``random.Random(20261216)``
et vérifie que ``detecte`` et ``lire`` (auto) ne lèvent jamais d'exception,
rendent des enveloppes cohérentes et déterministes, refusent proprement les
surfaces sans format, et détectent les six surfaces canoniques attendues.
"""
from __future__ import annotations

import json
import random
import unittest

from tools.interactions import formats as F

IDS_FORMATS = {"console-texte", "html", "json-rsn", "markdown", "xml", "csv"}
GRAINE = 20261216
NB_CHAINES = 400

FRAGMENTS = [
    "TITRE: ", "PARAGRAPHE: ", "ITEM: ", "# ", "> ", "- ",
    "type,valeur\n", "type,valeur", "TITRE,Titre\n", "PARAGRAPHE,Texte\n", "ITEM,item\n",
    "<?xml ", "<document>", "</document>", "<titre>", "</titre>",
    "<paragraphes>", "</paragraphes>", "<liste>", "</liste>", "<item>", "</item>",
    "<!DOCTYPE html>", "<!DOCTYPE document>", "<html>", "</html>", "<body>", "</body>",
    "<head>", "</head>", "<title>", "</title>", "<h1>", "</h1>", "<p>", "</p>", "<ul>", "</ul>",
    "<li>", "</li>", "<script>", "</script>",
    "{", "}", "[", "]", '"type":"document"', '"titre":"T"', '"paragraphes":[]', '"liste":[]',
    ",", ":", "\\", "\\n", "\\r", "\\\\", "<", ">", "&", "#", "'", '"', "\x00", "\r\n", "\r",
    "\n", "\t", " ", "\u00a0", "\u2028", "é", "漢", "😀",
]

ALPHABET = list(
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    " <>{}[]#\\&;'\",:/=.-\n\r\t\x00"
    "éèêàçùîïôöüñß漢字日本語한국어العربية😀🚀🧪\u2028\u2029\u00a0"
)

CHAÎNES_FIXES = [
    "",
    " ",
    "   \t\r\n  ",
    "\x00",
    "\x00\x00\x00",
    "\x00\r\n\x00",
    "\r\n",
    "\n",
    "\r",
    "\u2028\u2029",
    "éàçùöñ 漢字 日本語 😀🚀 \u00a0",
    "<",
    ">",
    "{",
    "}",
    "[",
    "]",
    "#",
    "## Titre",
    "TITRE: ",
    "TITRE: Titre\nPARAGRAPHE: Un paragraphe.\nITEM: un item\n",
    "TITRE: x\n\nPARAGRAPHE: y\n",
    "TITRE: deux\nTITRE: titres\n",
    "TITRE: \\q\n",
    "TITRE: été 😀\x00\r\n",
    "type,valeur",
    "type,valeur\n",
    "type,valeur\nTITRE,Titre\nPARAGRAPHE,Texte\nITEM,Item\n",
    "type,valeur\nTITRE,\"a\r\nb\"\n",
    "type,valeur\nTITRE\n",
    "type,valeur\nINCONNU,x\n",
    "type,valeur\nTITRE,T\nTITRE,U\n",
    "<?xml",
    '<?xml version="1.0" encoding="utf-8"?>\n<document><titre>T</titre>'
    '<paragraphes><p>P</p></paragraphes><liste><item>I</item></liste></document>\n',
    '<?xml version="1.0"?><document><titre>',
    '<?xml version="1.0"?><document attribut="x"><titre>T</titre>'
    '<paragraphes/><liste/></document>',
    "<!DOCTYPE html>",
    '<!doctype html>\n<html lang="fr"><head><meta charset="utf-8"><title>T</title></head>'
    '<body><h1>T</h1><p>P</p></body></html>\n',
    "<!DOCTYPE html><html><body><h1>T</h1><script>alert(1)</script></body></html>",
    "<!DOCTYPE html><html><body><h1>T</h1>",
    "<!DOCTYPE document>",
    '<!DOCTYPE document><document><titre>T</titre><paragraphes/><liste/></document>',
    '{"type":"document","titre":"T","paragraphes":[],"liste":[]}',
    '{"type":"document","titre":"T","paragraphes":["P"],"liste":["I"]}',
    '{"type":"document","titre":"T",',
    '{"type":"document" "titre":"T"}',
    '{"type":"document","titre":"T","paragraphes":[],"liste":[],"x":1.5}',
    "[1,2,3]",
    '{"a": ',
    '{"é": "漢字", "n": null, "v": true}',
    "# Titre\n\n> Un paragraphe.\n\n- item\n",
    "# " + "é" * 1800,
    "TITRE: " + "a" * 1990,
    "<?xml " + "<" * 1900,
    "{\x00" + "\x00" * 1900,
    "type,valeur\nTITRE," + "a" * 1980,
    "[" * 1000,
    "{" * 1000,
    "[{" * 600,
    "é" * 2000,
    "\x00" * 2000,
    "<" * 2000,
]

MODELES = [
    "TITRE: Titre\nPARAGRAPHE: Texte\nITEM: item\n",
    "# Titre\n\n> Texte\n\n- item\n",
    "type,valeur\nTITRE,Titre\nPARAGRAPHE,Texte\nITEM,item\n",
    '<!doctype html><html lang="fr"><head><title>T</title></head>'
    "<body><h1>T</h1><p>P</p></body></html>",
    '<?xml version="1.0"?><document><titre>T</titre><paragraphes/>'
    "<liste/></document>",
    '{"type":"document","titre":"T","paragraphes":[],"liste":[]}',
]

SURFACES_CANONIQUES = {
    "console-texte": "TITRE: Titre\nPARAGRAPHE: Un paragraphe.\nITEM: un item\n",
    "html": '<!doctype html>\n<html lang="fr"><head><meta charset="utf-8">'
            "<title>Titre</title></head><body><h1>Titre</h1><p>Un paragraphe.</p>"
            "</body></html>\n",
    "json-rsn": '{"type":"document","titre":"Titre","paragraphes":["Un paragraphe."],'
                '"liste":[]}',
    "markdown": "# Titre\n\n> Un paragraphe.\n\n- un item\n",
    "xml": '<?xml version="1.0" encoding="utf-8"?>\n<document><titre>Titre</titre>'
           "<paragraphes><p>Un paragraphe.</p></paragraphes>"
           "<liste><item>un item</item></liste></document>\n",
    "csv": "type,valeur\nTITRE,Titre\nPARAGRAPHE,Un paragraphe.\nITEM,un item\n",
}

CHAÎNES_NON_STRUCTUREES = [
    "Bonjour tout le monde.",
    "Ceci est une phrase ordinaire sans structure.",
    "La pluie tombe sur le toit gris.",
    "1234567890",
    "3,14159 et 2,71828",
    "a < b et c > d",
    "foo { bar } baz",
    "Un texte avec des accents : été, ça, où.",
    "Emoji 😀 sans format.",
    "Lorem ipsum dolor sit amet.",
    "x = y + z",
    "Une seule ligne de texte quelconque",
    "Mot",
    "  phrase avec espaces avant  ",
    "des, virgules, et, des, points.",
    "Question ? Réponse !",
    "< ceci n'est pas une balise >",
    "Un # au milieu du texte",
    "Un TITRE: au milieu du texte",
    "abc\x00def",
]


def _canon(valeur) -> str:
    """Forme canonique d'une enveloppe pour comparer deux appels."""
    return json.dumps(valeur, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def _genere_chaines() -> list[str]:
    """400 chaînes déterministes mêlant cas fixes, aléatoires et adversariaux."""
    rng = random.Random(GRAINE)
    chaines = [s[:2000] for s in CHAÎNES_FIXES]
    while len(chaines) < NB_CHAINES:
        mode = rng.randrange(5)
        if mode == 0:
            n = rng.randint(0, 2000)
            s = "".join(rng.choice(ALPHABET) for _ in range(n))
        elif mode == 1:
            n = rng.randint(1, 40)
            s = "".join(rng.choice(FRAGMENTS) for _ in range(n))
        elif mode == 2:
            prefixe = rng.choice([
                "TITRE: ", "# ", "type,valeur\nTITRE,T\n", "<?xml ", "<!DOCTYPE html>",
                "<!DOCTYPE document>", "<html>", "{", "[",
            ])
            n = rng.randint(0, 300)
            s = prefixe + "".join(rng.choice(ALPHABET + FRAGMENTS) for _ in range(n))
        elif mode == 3:
            modele = rng.choice(MODELES)
            coupe = rng.randrange(len(modele) + 1)
            s = modele[:coupe] + rng.choice(FRAGMENTS) + modele[coupe:]
            if rng.randrange(2):
                s = s + rng.choice(FRAGMENTS) * rng.randint(1, 5)
        else:
            n = rng.randint(1500, 2000)
            morceaux = []
            taille = 0
            while taille < n:
                m = rng.choice(ALPHABET + FRAGMENTS)
                morceaux.append(m)
                taille += len(m)
            s = "".join(morceaux)
        chaines.append(s[:2000])
    return chaines


class TestFuzzDetectionFormats(unittest.TestCase):
    """Fuzz déterministe de l'API publique detecte/lire."""

    @classmethod
    def setUpClass(cls):
        cls.chaines = _genere_chaines()
        assert len(cls.chaines) == NB_CHAINES
        assert all(isinstance(s, str) and 0 <= len(s) <= 2000 for s in cls.chaines)

    def _appel(self, nom, fonction, surface):
        try:
            return fonction(surface)
        except Exception as exc:  # noqa: BLE001
            self.fail(f"exception dans {nom} sur {surface[:80]!r} (len={len(surface)}) : "
                      f"{type(exc).__name__}: {exc}")

    def _verifie_refus_nomme(self, resultat, contexte):
        self.assertIsInstance(resultat, dict, contexte)
        refus = resultat.get("refus")
        self.assertIsInstance(refus, dict, f"{contexte} : refus absent ou non dict")
        code = refus.get("code")
        self.assertIsInstance(code, str, f"{contexte} : code de refus non textuel")
        self.assertTrue(code, f"{contexte} : code de refus vide")
        self.assertIn("message", refus, f"{contexte} : message de refus absent")

    def _verifie_enveloppe(self, resultat, operation, surface):
        contexte = f"{operation}({surface[:60]!r}, len={len(surface)})"
        self.assertIsInstance(resultat, dict, f"{contexte} : résultat non dict")
        self.assertIsInstance(resultat.get("ok"), bool,
                              f"{contexte} : ok doit être un booléen")
        fmt = resultat.get("format")
        self.assertTrue(fmt is None or fmt in IDS_FORMATS,
                        f"{contexte} : format invalide {fmt!r}")
        if resultat["ok"]:
            self.assertIn(fmt, IDS_FORMATS, f"{contexte} : ok sans format valide")
        else:
            self._verifie_refus_nomme(resultat, contexte)
            if operation == "detecte":
                self.assertIsNone(fmt, f"{contexte} : detecte en refus doit avoir format=None")
        return resultat

    def test_fuzz_400_chaines_detecte_lire(self):
        """400 chaînes : aucune exception, enveloppes cohérentes, déterminisme."""
        self.assertEqual(len(self.chaines), NB_CHAINES)
        vus_refus = set()
        for surface in self.chaines:
            det1 = self._appel("detecte", F.detecte, surface)
            det2 = self._appel("detecte", F.detecte, surface)
            det1 = self._verifie_enveloppe(det1, "detecte", surface)
            det2 = self._verifie_enveloppe(det2, "detecte", surface)
            self.assertEqual(_canon(det1), _canon(det2),
                             f"detecte non déterministe sur {surface[:60]!r}")

            # Cohérence des candidats (issus de score_detection).
            candidats = det1.get("candidats")
            self.assertIsInstance(candidats, list,
                                  f"detecte : candidats absents sur {surface[:60]!r}")
            self.assertEqual({c["format"] for c in candidats}, IDS_FORMATS,
                             f"detecte : candidats incomplets sur {surface[:60]!r}")
            for c in candidats:
                self.assertIsInstance(c["confiance"], (int, float))
                self.assertGreaterEqual(c["confiance"], 0.0)
                self.assertLessEqual(c["confiance"], 1.0)
            if det1["ok"]:
                self.assertEqual(candidats[0]["format"], det1["format"])
                self.assertGreater(candidats[0]["confiance"], 0.0)
            else:
                self.assertTrue(all(c["confiance"] == 0.0 for c in candidats))
                vus_refus.add(det1["refus"]["code"])

            lire1 = self._appel("lire", F.lire, surface)
            lire2 = self._appel("lire", F.lire, surface)
            lire1 = self._verifie_enveloppe(lire1, "lire", surface)
            lire2 = self._verifie_enveloppe(lire2, "lire", surface)
            self.assertEqual(_canon(lire1), _canon(lire2),
                             f"lire non déterministe sur {surface[:60]!r}")

            # lire auto n'accepte jamais une surface sans format détecté.
            if not det1["ok"]:
                self.assertFalse(lire1["ok"],
                                 f"lire auto accepte {surface[:60]!r} sans format détecté")
            if lire1["ok"]:
                self.assertTrue(det1["ok"],
                                f"lire auto ok alors que detecte refuse {surface[:60]!r}")
                self.assertEqual(lire1["format"], det1["format"],
                                 f"lire auto : format différent de detecte sur {surface[:60]!r}")

        self.assertIn("FORMAT_INCONNU", vus_refus)

    def test_detecte_chaine_vide_deterministe_et_refus(self):
        """La chaîne vide : refus nommé, déterministe, jamais acceptée par lire auto."""
        det1 = self._appel("detecte", F.detecte, "")
        det2 = self._appel("detecte", F.detecte, "")
        det1 = self._verifie_enveloppe(det1, "detecte", "")
        det2 = self._verifie_enveloppe(det2, "detecte", "")
        self.assertEqual(_canon(det1), _canon(det2))
        self.assertFalse(det1["ok"])
        self.assertIsNone(det1["format"])
        self._verifie_refus_nomme(det1, "detecte('')")
        self.assertEqual(det1["refus"]["code"], "FORMAT_INCONNU")
        lire_vide = self._appel("lire", F.lire, "")
        lire_vide = self._verifie_enveloppe(lire_vide, "lire", "")
        self.assertFalse(lire_vide["ok"])
        self.assertIsNone(lire_vide["format"])
        self._verifie_refus_nomme(lire_vide, "lire('')")
        self.assertEqual(lire_vide["refus"]["code"], "FORMAT_INCONNU")

    def test_controle_negatif_20_chaines_non_structurees(self):
        """20 chaînes non structurées : aucun format, refus nommé, jamais ok inconnu."""
        self.assertEqual(len(CHAÎNES_NON_STRUCTUREES), 20)
        for surface in CHAÎNES_NON_STRUCTUREES:
            det = self._appel("detecte", F.detecte, surface)
            det = self._verifie_enveloppe(det, "detecte", surface)
            if det["ok"]:
                self.assertIn(det["format"], IDS_FORMATS,
                              f"format inconnu accepté sur {surface!r}")
            else:
                self.assertIsNone(det["format"])
                self._verifie_refus_nomme(det, f"detecte({surface!r})")
            lire = self._appel("lire", F.lire, surface)
            lire = self._verifie_enveloppe(lire, "lire", surface)
            if lire["ok"]:
                self.assertIn(lire["format"], IDS_FORMATS,
                              f"format inconnu accepté par lire sur {surface!r}")
            else:
                self._verifie_refus_nomme(lire, f"lire({surface!r})")
            # Contrôle négatif strict : ces textes n'ont aucun format détectable.
            self.assertFalse(det["ok"], f"format détecté à tort sur {surface!r} : {det['format']}")
            self.assertFalse(lire["ok"], f"format lu à tort sur {surface!r} : {lire['format']}")

    def test_controle_positif_6_surfaces_canoniques(self):
        """Les six surfaces canoniques détectent et lisent leur format attendu."""
        self.assertEqual(set(SURFACES_CANONIQUES), IDS_FORMATS)
        for attendu, surface in SURFACES_CANONIQUES.items():
            det = self._appel("detecte", F.detecte, surface)
            det = self._verifie_enveloppe(det, "detecte", surface)
            self.assertTrue(det["ok"], f"surface canonique {attendu} non détectée")
            self.assertEqual(det["format"], attendu,
                             f"surface canonique : attendu {attendu}, obtenu {det['format']}")
            lire = self._appel("lire", F.lire, surface)
            lire = self._verifie_enveloppe(lire, "lire", surface)
            self.assertTrue(lire["ok"], f"surface canonique {attendu} non lue")
            self.assertEqual(lire["format"], attendu,
                             f"lecture canonique : attendu {attendu}, obtenu {lire['format']}")
            self.assertEqual(lire["annotation"].get("format"), attendu)


if __name__ == "__main__":
    unittest.main()
