#!/usr/bin/env python3
"""test_format_xml_securite.py — A209 : robustesse et sécurité du parseur `xml`.

Vérifie, sans modifier le produit, que `F.lire(surface, "xml")` et `F.detecte`
restent bornés face aux entrées hostiles : DOCTYPE et entités (internes,
externes, paramètres), PI, commentaires, déclaration d'encodage, bombe
« billion laughs », imbrication profonde, caractères de contrôle, attributs
interdits, texte hors racine et racines multiples.

Invariants contrôlés : aucune lecture de fichier externe ni fuite de
`/etc/passwd`, aucune exception non rattrapée, enveloppe avec `ok` booléen et
refus nommé `FORMAT_ILLISIBLE` (ou comportement strict réel, asserté), temps
borné (< 2 s par appel) et taille de sortie bornée. Contrôle positif : un XML
valide simple est lu `ok`.

Tous les tests sont déterministes et n'utilisent que la bibliothèque standard.
"""
from __future__ import annotations

import pathlib
import sys
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import formats as F  # noqa: E402

# Marqueurs du contenu de /etc/passwd : ils ne doivent jamais apparaître.
FUITES_PASSWD = ("root:x:0:0", "root:*:0:0", "daemon:x:", "/bin/bash", "/usr/sbin/nologin")

XML_VIDE_CORPS = (
    "<document><titre>x</titre><paragraphes></paragraphes>"
    "<liste></liste></document>"
)


def _bombe_billion_laughs(niveaux: int = 8, facteur: int = 10) -> str:
    """Construit une bombe « billion laughs » : `niveaux` entités × `facteur`."""
    entites = ['<!ENTITY a0 "lol">']
    for i in range(1, niveaux):
        refs = "".join(f"&a{i - 1};" for _ in range(facteur))
        entites.append(f'<!ENTITY a{i} "{refs}">')
    return (
        f"<!DOCTYPE document [{''.join(entites)}]>"
        "<document><titre>&a7;</titre><paragraphes></paragraphes>"
        "<liste></liste></document>"
    )


class TestFormatXmlSecurite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._temps: list[tuple[str, float]] = []

    @classmethod
    def tearDownClass(cls):
        total = sum(dt for _, dt in cls._temps)
        print("\n--- temps par cas (s) ---")
        for etiquette, dt in cls._temps:
            print(f"{etiquette} : {dt:.6f}")
        print(f"total des appels mesurés : {total:.6f}")

    # ------------------------------------------------------------------ helpers

    def _appel(self, etiquette: str, fonction, *args):
        """Appelle `fonction(*args)`, chronomètre, refuse toute exception et > 2 s."""
        debut = time.perf_counter()
        try:
            resultat = fonction(*args)
        except Exception as exc:  # RecursionError, MemoryError, etc.
            dt = time.perf_counter() - debut
            self._temps.append((etiquette, dt))
            self.fail(
                f"{etiquette} : exception non rattrapée {type(exc).__name__}: {exc} "
                f"(attendu : enveloppe avec ok booléen ; obtenu : exception ; "
                f"temps={dt:.6f}s)"
            )
        dt = time.perf_counter() - debut
        self._temps.append((etiquette, dt))
        self.assertLess(
            dt, 2.0,
            f"{etiquette} : appel trop lent ({dt:.6f}s >= 2s) — déni de service possible",
        )
        return resultat, dt

    def _verifie_enveloppe(self, etiquette: str, r: dict, *,
                           attendu_ok: bool | None = None,
                           attendu_code: str | None = None):
        """Enveloppe bien formée, sans fuite de /etc/passwd."""
        self.assertIsInstance(r, dict, f"{etiquette} : enveloppe non dict")
        self.assertIn("ok", r, f"{etiquette} : clé 'ok' absente")
        self.assertIsInstance(r["ok"], bool, f"{etiquette} : 'ok' non booléen")
        texte = repr(r)
        for marqueur in FUITES_PASSWD:
            self.assertNotIn(
                marqueur, texte,
                f"{etiquette} : fuite de /etc/passwd ({marqueur!r}) dans la réponse",
            )
        if attendu_ok is not None:
            self.assertEqual(
                r["ok"], attendu_ok,
                f"{etiquette} : ok attendu={attendu_ok} obtenu={r['ok']} "
                f"refus={r.get('refus')}",
            )
        if not r["ok"]:
            refus = r.get("refus")
            self.assertIsInstance(refus, dict, f"{etiquette} : refus absent")
            self.assertTrue(refus.get("code"), f"{etiquette} : code de refus absent")
            self.assertTrue(refus.get("message"), f"{etiquette} : message de refus absent")
            self.assertIsNone(r.get("corps"), f"{etiquette} : corps non nul dans un refus")
            if attendu_code is not None:
                self.assertEqual(
                    refus["code"], attendu_code,
                    f"{etiquette} : code attendu={attendu_code} obtenu={refus['code']} "
                    f"message={refus.get('message')!r}",
                )
        else:
            self.assertIn("corps", r, f"{etiquette} : corps absent quand ok=True")
            self.assertEqual(r.get("refus"), None, f"{etiquette} : refus non nul quand ok=True")

    def _verifie_lire(self, etiquette: str, surface: str, *,
                      attendu_ok: bool, attendu_code: str | None = None):
        r, dt = self._appel(etiquette, F.lire, surface, "xml")
        self._verifie_enveloppe(etiquette, r, attendu_ok=attendu_ok,
                                attendu_code=attendu_code)
        return r, dt

    # ------------------------------------------------------------------ tests

    def test_doctype_entite_interne_comportement_reel(self):
        """Entité interne simple : comportement strict réel (développée, bornée)."""
        surface = (
            '<!DOCTYPE document [<!ENTITY x "valeur">]>'
            "<document><titre>&x;</titre><paragraphes></paragraphes>"
            "<liste></liste></document>"
        )
        r, dt = self._verifie_lire("doctype-entite-interne", surface, attendu_ok=True)
        self.assertEqual(
            r["corps"],
            {"type": "document", "titre": "valeur", "paragraphes": [], "liste": []},
            "entité interne : attendu titre='valeur', obtenu=%r" % (r.get("corps"),),
        )
        self.assertLess(dt, 2.0)

        # Entité interne échappée : &amp; reste un & littéral, pas une double expansion.
        surface_echappee = (
            '<!DOCTYPE document [<!ENTITY x "a&amp;b">]>'
            "<document><titre>&x;</titre><paragraphes><p>&x;</p></paragraphes>"
            "<liste></liste></document>"
        )
        r2, _ = self._verifie_lire("doctype-entite-echappee", surface_echappee,
                                   attendu_ok=True)
        self.assertEqual(r2["corps"]["titre"], "a&b")
        self.assertEqual(r2["corps"]["paragraphes"], ["a&b"])

    def test_entite_externe_xxe_sans_lecture_de_fichier(self):
        """Entité externe SYSTEM pointant /etc/passwd : refus nommé, zéro fuite."""
        cas = {
            "xxe-titre": (
                '<!DOCTYPE document [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>'
                "<document><titre>&xxe;</titre><paragraphes></paragraphes>"
                "<liste></liste></document>"
            ),
            "xxe-paragraphe": (
                '<!DOCTYPE document [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>'
                "<document><titre>x</titre><paragraphes><p>&xxe;</p></paragraphes>"
                "<liste></liste></document>"
            ),
            "xxe-liste": (
                '<!DOCTYPE document [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>'
                "<document><titre>x</titre><paragraphes></paragraphes>"
                "<liste><item>&xxe;</item></liste></document>"
            ),
        }
        for etiquette, surface in cas.items():
            with self.subTest(cas=etiquette):
                r, _ = self._verifie_lire(etiquette, surface,
                                          attendu_ok=False,
                                          attendu_code="FORMAT_ILLISIBLE")
                self.assertNotIn("root", repr(r.get("corps")))

    def test_dtd_externe_et_entite_parametre_sans_lecture(self):
        """DTD externe / entité paramètre : pas de lecture, comportement réel asserté."""
        # Expat (ET par défaut) ne charge pas la DTD externe : le document passe,
        # sans aucun contenu de /etc/passwd dans la réponse.
        surface_dtd = (
            '<!DOCTYPE document SYSTEM "file:///etc/passwd">'
            + XML_VIDE_CORPS
        )
        r_dtd, _ = self._verifie_lire("doctype-system-externe", surface_dtd,
                                      attendu_ok=True)
        self.assertEqual(r_dtd["corps"]["titre"], "x")

        # Entité paramètre déclarée puis référencée : ignorée, aucune lecture.
        surface_param = (
            '<!DOCTYPE document [<!ENTITY % pe SYSTEM "file:///etc/passwd"> %pe;]>'
            + XML_VIDE_CORPS
        )
        r_param, _ = self._verifie_lire("doctype-parametre", surface_param,
                                        attendu_ok=True)
        self.assertEqual(r_param["corps"]["titre"], "x")

        # Entité paramètre interne : idem, pas d'expansion inattendue.
        surface_param_int = (
            '<!DOCTYPE document [<!ENTITY % pe "x"> %pe;]>'
            + XML_VIDE_CORPS
        )
        r_pi, _ = self._verifie_lire("doctype-parametre-interne", surface_param_int,
                                     attendu_ok=True)
        self.assertEqual(r_pi["corps"]["titre"], "x")

    def test_commentaires_pi_et_declaration_encodage(self):
        """Commentaires, PI et déclarations XML : refus nommés ou ignorés, sans crash."""
        # Commentaire avant la racine : ignoré, document lu.
        avant = "<!-- commentaire -->" + XML_VIDE_CORPS
        r_avant, _ = self._verifie_lire("commentaire-avant-racine", avant,
                                        attendu_ok=True)
        self.assertEqual(r_avant["corps"]["titre"], "x")

        # Commentaire dans <document> ou dans <p> : refus nommé.
        dans = (
            "<document><!-- commentaire --><titre>x</titre>"
            "<paragraphes></paragraphes><liste></liste></document>"
        )
        self._verifie_lire("commentaire-dans-document", dans,
                           attendu_ok=False, attendu_code="FORMAT_ILLISIBLE")
        dans_p = (
            "<document><titre>x</titre>"
            "<paragraphes><p>a<!-- c -->b</p></paragraphes>"
            "<liste></liste></document>"
        )
        self._verifie_lire("commentaire-dans-p", dans_p,
                           attendu_ok=False, attendu_code="FORMAT_ILLISIBLE")

        # PI avant la racine : ignorée, document lu.
        pi_avant = '<?xml version="1.0" encoding="utf-8"?><?pi test?>' + XML_VIDE_CORPS
        r_pi, _ = self._verifie_lire("pi-avant-racine", pi_avant, attendu_ok=True)
        self.assertEqual(r_pi["corps"]["titre"], "x")

        # PI dans <document> : refus nommé (balise non textuelle).
        pi_dans = "<?xml version=\"1.0\"?><document><?pi test?><titre>x</titre>" \
                  "<paragraphes></paragraphes><liste></liste></document>"
        self._verifie_lire("pi-dans-document", pi_dans,
                           attendu_ok=False, attendu_code="FORMAT_ILLISIBLE")

        # Déclaration XML avec divers encodages : comportement réel (str déjà décodée).
        for enc in ("utf-8", "iso-8859-1", "UTF-8", "inconnu"):
            with self.subTest(encodage=enc):
                surface = (
                    f'<?xml version="1.0" encoding="{enc}"?>' + XML_VIDE_CORPS
                )
                r, _ = self._verifie_lire(f"declaration-encodage-{enc}", surface,
                                          attendu_ok=True)
                self.assertEqual(r["corps"]["titre"], "x")

    def test_bombe_billion_laughs_bornee(self):
        """Bombe 8 niveaux × 10 (surface < 20 Ko) : lire refuse, detecte reste O(1)."""
        surface = _bombe_billion_laughs(8, 10)
        self.assertLess(len(surface), 20_000, "surface de la bombe non bornée")
        self.assertLess(len(surface.encode("utf-8")), 20_000,
                        "surface UTF-8 de la bombe non bornée")

        # F.lire(..., "xml") : l'expansion est refusée par la limite d'amplification.
        r_lire, dt_lire = self._verifie_lire(
            "billion-laughs-lire", surface,
            attendu_ok=False, attendu_code="FORMAT_ILLISIBLE",
        )
        self.assertLess(dt_lire, 2.0)
        self.assertLess(len(repr(r_lire)), 5_000,
                        "réponse de lire démesurée face à la bombe")
        self.assertNotIn("lollollol", repr(r_lire),
                         "expansion de la bombe visible dans la réponse")

        # F.detecte : détection par préfixe (DOCTYPE document -> xml), sans parse ni
        # expansion d'entités, temps constant (A215).
        d, dt_det = self._appel("billion-laughs-detecte", F.detecte, surface)
        self.assertIsInstance(d, dict)
        self.assertIn("ok", d)
        self.assertIsInstance(d["ok"], bool)
        self.assertTrue(d["ok"], d.get("refus"))
        # Comportement réel : `<!DOCTYPE` est reconnu par le détecteur HTML avant XML.
        self.assertEqual(d["format"], "xml")
        self.assertIsNone(d.get("corps"))
        self.assertLess(len(repr(d)), 5_000, "réponse de detecte démesurée")
        self.assertLess(dt_det, 2.0)

    def test_xml_profondement_imbrique(self):
        """~1000 niveaux imbriqués : refus nommé, jamais de RecursionError."""
        profondeur = 1000
        cas = {
            "1000-p-dans-paragraphes": (
                "<document><titre>x</titre><paragraphes>"
                + "<p>" * profondeur + "a" + "</p>" * profondeur
                + "</paragraphes><liste></liste></document>"
            ),
            "1000-item-dans-liste": (
                "<document><titre>x</titre><paragraphes></paragraphes><liste>"
                + "<item>" * profondeur + "a" + "</item>" * profondeur
                + "</liste></document>"
            ),
            "1000-balises-inconnues-dans-titre": (
                "<document><titre>"
                + "<x>" * profondeur + "a" + "</x>" * profondeur
                + "</titre><paragraphes></paragraphes><liste></liste></document>"
            ),
        }
        for etiquette, surface in cas.items():
            with self.subTest(cas=etiquette):
                self.assertLess(len(surface), 50_000)
                r, _ = self._verifie_lire(etiquette, surface,
                                          attendu_ok=False,
                                          attendu_code="FORMAT_ILLISIBLE")
                self.assertLess(len(repr(r)), 5_000)

    def test_entrees_malformees_refus_nomme(self):
        """Contrôle interdit, attributs, texte hors racine, racines multiples."""
        cas = {
            "nul": "<document><titre>a\x00b</titre><paragraphes></paragraphes>"
                   "<liste></liste></document>",
            "controle-01": "<document><titre>a\x01b</titre><paragraphes></paragraphes>"
                           "<liste></liste></document>",
            "attribut-document": '<document lang="fr"><titre>x</titre>'
                                 "<paragraphes></paragraphes><liste></liste></document>",
            "attribut-titre": '<document><titre id="1">x</titre>'
                              "<paragraphes></paragraphes><liste></liste></document>",
            "attribut-p": '<document><titre>x</titre>'
                          '<paragraphes><p class="a">a</p></paragraphes>'
                          "<liste></liste></document>",
            "attribut-item": '<document><titre>x</titre><paragraphes></paragraphes>'
                             '<liste><item k="v">a</item></liste></document>',
            "texte-avant-racine": "junk" + XML_VIDE_CORPS,
            "texte-apres-racine": XML_VIDE_CORPS + "junk",
            "texte-dans-document": "<document>texte<titre>x</titre>"
                                   "<paragraphes></paragraphes><liste></liste></document>",
            "plusieurs-racines": XML_VIDE_CORPS + "<document/>",
            "deux-document-racines": XML_VIDE_CORPS + XML_VIDE_CORPS,
            "racine-inconnue": "<autre><titre>x</titre><paragraphes></paragraphes>"
                               "<liste></liste></autre>",
        }
        for etiquette, surface in cas.items():
            with self.subTest(cas=etiquette):
                r, _ = self._verifie_lire(etiquette, surface,
                                          attendu_ok=False,
                                          attendu_code="FORMAT_ILLISIBLE")
                self.assertIsNone(r.get("corps"),
                                  f"{etiquette} : corps non nul dans un refus")

    def test_controle_positif_et_bornes(self):
        """XML valide simple : lu ok, détecté xml, sortie et temps bornés."""
        surface = (
            "<document><titre>T</titre><paragraphes><p>x</p></paragraphes>"
            "<liste/></document>"
        )
        r, dt = self._verifie_lire("controle-positif-valide", surface,
                                   attendu_ok=True)
        self.assertEqual(
            r["corps"],
            {"type": "document", "titre": "T", "paragraphes": ["x"], "liste": []},
        )
        self.assertEqual(r["surface"], surface)
        self.assertLessEqual(len(r["surface"]), len(surface) + 64,
                             "la surface rendue dépasse la surface lue")
        self.assertLessEqual(len(r["surface"].encode("utf-8")), 4_096,
                             "sortie non bornée")
        self.assertEqual(r["annotation"]["format"], "xml")
        self.assertLess(dt, 2.0)

        d, dt_det = self._appel("controle-positif-detecte", F.detecte, surface)
        self.assertTrue(d["ok"], d.get("refus"))
        self.assertEqual(d["format"], "xml")
        self.assertLess(dt_det, 2.0)

        # Contrôle négatif : le même document avec une balise en trop est refusé.
        surface_neg = surface.replace("<liste/>", "<liste/><extra>x</extra>")
        self.assertNotEqual(surface_neg, surface)
        r_neg, _ = self._verifie_lire("controle-negatif-balise-en-trop",
                                      surface_neg,
                                      attendu_ok=False,
                                      attendu_code="FORMAT_ILLISIBLE")
        self.assertEqual(r_neg["refus"]["code"], "FORMAT_ILLISIBLE")


class TestDetectionDoctype(unittest.TestCase):
    def test_doctype_html_vs_document(self):
        from tools.interactions import formats as F
        xml_doc = ('<!DOCTYPE document [<!ENTITY x "valeur">]>'
                   '<document><titre>&x;</titre><paragraphes><p>a</p></paragraphes>'
                   '<liste/></document>')
        d = F.detecte(xml_doc)
        self.assertEqual(d["format"], "xml")
        r = F.lire(xml_doc)
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["corps"]["titre"], "valeur")
        html_doc = "<!DOCTYPE html><html><body><h1>T</h1></body></html>"
        self.assertEqual(F.detecte(html_doc)["format"], "html")


if __name__ == "__main__":
    unittest.main(verbosity=2)
