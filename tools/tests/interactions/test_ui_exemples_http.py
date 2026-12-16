#!/usr/bin/env python3
"""test_ui_exemples_http.py — A116 : les 9 exemples embarqués dans l'UI via l'API HTTP.

Les requêtes d'exemple définies dans `tools/interfaces/vues/app.js` sont reproduites ici
(contrôle statique de correspondance avec le source, sans réécrire l'UI) puis envoyées
une par une en `POST /api/v1/commande` sur un serveur éphémère `127.0.0.1:0` sans jeton,
avec socle et sessions temporaires. Chaque réponse doit être un JSON `drave.reponse` :
`ok` en HTTP 200 pour huit exemples ; pour `exemple-traduction` en mode `natif`, le refus
nommé documenté `TRADUCTION_NON_FIDELE` (HTTP 422) est attendu, pas un échec. Contrôle
négatif : commande inconnue (400) et format inexistant (422) rendent un refus nommé, pas 200.
Déterministe, sans réseau externe, sous quelques secondes.

Usage : `python3 -m unittest tools.tests.interactions.test_ui_exemples_http -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import re
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

VUES = RACINE / "tools/interfaces/vues"
CHEMIN_COMMANDE = "/api/v1/commande"


def _req(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1,
            "commande": commande, "params": params}


# (bouton HTML, requête envoyée, statut attendu, code de refus attendu ou None)
EXEMPLES = (
    ("exemple-format", _req("format.lire", {
        "surface": "<html><body><h1>Titre</h1><p>Le chat dort.</p></body></html>",
        "format": "html",
    }), "ok", None),
    ("exemple-action", _req("action.interpreter", {
        "surface": "jouer case:4",
        "format": "commande-console",
    }), "ok", None),
    ("exemple-morpion", _req("morpion.lire", {
        "surface": "XOX/.../...",
    }), "ok", None),
    ("exemple-maths", _req("maths.calculer", {
        "formule": "\\frac{1}{3}+\\frac{1}{6}",
    }), "ok", None),
    ("exemple-traduction", _req("traduire", {
        "texte": "Le chat dort.", "de": "fr", "vers": "en", "mode": "natif",
    }), "refus", "TRADUCTION_NON_FIDELE"),
    ("exemple-markdown", _req("format.lire", {
        "surface": "# Titre\n\n> Le chat dort.\n\n- item\n",
        "format": "markdown",
    }), "ok", None),
    ("exemple-socle", _req("socle.candidats", {
        "textes": ["Le dragon dort.", "Le dragon mange.", "Le chat dort."],
    }), "ok", None),
    ("exemple-promotion", _req("promotion.detecter", {
        "textes": ["Le dragon dort.", "Le dragon mange."],
    }), "ok", None),
    ("exemple-session", _req("session.creer", {
        "genre": "interaction",
    }), "ok", None),
)


class TestUiExemplesHttp(unittest.TestCase):
    """Exemples UI validés de bout en bout par l'API HTTP réelle (A116)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.ancien_socle = C._SOCLE_PATH
        cls.ancien_store = C._STORE
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a116_")
        cls.socle = pathlib.Path(cls.temp.name) / "socle.jsonl"
        cls.sessions = pathlib.Path(cls.temp.name) / "sessions.json"
        C.configurer(socle_path=str(cls.socle), sessions_path=str(cls.sessions),
                     reinitialiser_store=True)
        cls.srv = S.creer_serveur("127.0.0.1", 0, socle_path=str(cls.socle),
                                  sessions_path=str(cls.sessions))
        cls.port = cls.srv.server_address[1]
        cls.fil = threading.Thread(target=cls.srv.serve_forever, daemon=True,
                                   name="serveur-a116-exemples")
        cls.fil.start()
        time.sleep(0.05)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.srv.shutdown()
        cls.srv.server_close()
        cls.fil.join(timeout=5)
        echec = None
        if cls.fil.is_alive():
            echec = AssertionError(
                "thread du serveur A116 encore actif après shutdown/server_close")
        try:
            C.configurer(socle_path=cls.ancien_socle or "", store=cls.ancien_store)
        finally:
            cls.temp.cleanup()
        if echec is not None:
            raise echec

    # -- aides HTTP --------------------------------------------------------
    def _appel(self, methode: str, chemin: str, corps=None,
               entetes: dict | None = None) -> tuple[int, dict, str, object]:
        entetes_envoyes = dict(entetes or {})
        if corps is None:
            donnees = None
        elif isinstance(corps, bytes):
            donnees = corps
        elif isinstance(corps, str):
            donnees = corps.encode("utf-8")
        else:
            donnees = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            entetes_envoyes.setdefault("Content-Type", "application/json")
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            conn.request(methode, chemin, body=donnees, headers=entetes_envoyes)
            rep = conn.getresponse()
            brut = rep.read()
            statut = rep.status
            hs = {k.lower(): v for k, v in rep.getheaders()}
        finally:
            conn.close()
        try:
            texte = brut.decode("utf-8")
        except UnicodeDecodeError as exc:
            self.fail(
                f"REQUÊTE {methode} {chemin} corps={corps!r} | RÉPONSE HTTP {statut} "
                f"non décodable UTF-8 strict : {exc} ; octets={brut[:120]!r}")
        for interdit in ("Traceback", "Internal Server Error"):
            self.assertNotIn(
                interdit, texte,
                f"REQUÊTE {methode} {chemin} corps={corps!r} | HTTP {statut} — "
                f"trace d'exception interdite : {interdit!r} ; corps={texte[:500]!r}")
        try:
            obj = json.loads(texte)
        except json.JSONDecodeError as exc:
            self.fail(
                f"REQUÊTE {methode} {chemin} corps={corps!r} | HTTP {statut} — "
                f"réponse JSON invalide : {exc} ; corps={texte[:500]!r}")
        self.assertIsInstance(
            obj, dict,
            f"REQUÊTE {methode} {chemin} | HTTP {statut} — objet JSON attendu, "
            f"obtenu {type(obj).__name__} ; corps={texte[:500]!r}")
        self.assertEqual(
            obj.get("schema"), C.SCHEMA_REPONSE,
            f"REQUÊTE {methode} {chemin} | HTTP {statut} — attendu "
            f"schema={C.SCHEMA_REPONSE!r}, obtenu {obj.get('schema')!r} ; "
            f"corps={texte[:500]!r}")
        self.assertIn(
            obj.get("statut"), C.STATUTS,
            f"REQUÊTE {methode} {chemin} | HTTP {statut} — statut inattendu "
            f"{obj.get('statut')!r} ; corps={texte[:500]!r}")
        return statut, hs, texte, obj

    def _poster_commande(self, requete: dict) -> tuple[int, dict, str, dict]:
        return self._appel("POST", CHEMIN_COMMANDE, corps=requete,
                           entetes={"Content-Type": "application/json"})

    # -- contrôles statiques ----------------------------------------------
    def test_01_exemples_correspondent_a_app_js(self) -> None:
        js = (VUES / "app.js").read_text(encoding="utf-8")
        self.assertEqual(len(EXEMPLES), 9, "9 exemples UI attendus")
        for bouton, requete, _, _ in EXEMPLES:
            with self.subTest(bouton=bouton):
                self.assertIn(f'getElementById("{bouton}")', js,
                              f"bouton {bouton} absent de app.js")
                motif = re.compile(
                    r'document\.getElementById\("' + re.escape(bouton)
                    + r'"\)\.addEventListener\("click",\s*\(\)\s*=>\s*\{(.*?)\n\s*\}\);',
                    re.S)
                blocs = motif.findall(js)
                self.assertEqual(
                    len(blocs), 1,
                    f"bouton {bouton} : bloc d'exemple introuvable ou multiple dans app.js")
                bloc = blocs[0]
                self.assertRegex(
                    bloc, r'schema\s*:\s*"drave\.commande"',
                    f"bouton {bouton} : schema drave.commande absent du bloc app.js")
                self.assertRegex(
                    bloc, r'version\s*:\s*1\b',
                    f"bouton {bouton} : version 1 absente du bloc app.js")
                self.assertRegex(
                    bloc,
                    r'commande\s*:\s*' + re.escape(json.dumps(requete["commande"]))
                    + r'(?=\s*[,}])',
                    f"bouton {bouton} : commande {requete['commande']!r} absente "
                    "du bloc app.js")
                for cle, valeur in requete["params"].items():
                    self.assertRegex(
                        bloc, r'\b' + re.escape(cle) + r'\s*:',
                        f"bouton {bouton} : paramètre {cle!r} absent du bloc app.js")
                    litteral = json.dumps(valeur, ensure_ascii=False)
                    self.assertRegex(
                        bloc,
                        r'\b' + re.escape(cle) + r'\s*:\s*' + re.escape(litteral),
                        f"bouton {bouton} : {cle}={litteral} ne correspond pas "
                        "au bloc app.js")

    def test_02_ui_sans_innerhtml_ni_url_externe(self) -> None:
        js = (VUES / "app.js").read_text(encoding="utf-8")
        html = (VUES / "index.html").read_text(encoding="utf-8")
        for nom, contenu in (("app.js", js), ("index.html", html)):
            with self.subTest(fichier=nom):
                self.assertNotRegex(contenu, r"https?://",
                                    f"{nom} : URL externe interdite")
                self.assertNotIn("//cdn", contenu, f"{nom} : CDN externe interdit")
        for motif in ("innerHTML", "outerHTML", "eval(", "document.write"):
            self.assertNotIn(motif, js, f"app.js : motif dangereux interdit {motif!r}")

    # -- exemples de bout en bout -----------------------------------------
    def test_03_les_neuf_exemples_via_http(self) -> None:
        for bouton, requete, statut_attendu, code_refus in EXEMPLES:
            with self.subTest(bouton=bouton):
                statut_http, _, texte, obj = self._poster_commande(requete)
                attendu_http = 422 if code_refus == "TRADUCTION_NON_FIDELE" else 200
                self.assertEqual(
                    statut_http, attendu_http,
                    f"bouton={bouton!r} requete={requete!r} attendu=HTTP {attendu_http} "
                    f"statut={statut_attendu!r} obtenu=HTTP {statut_http} "
                    f"statut={obj.get('statut')!r} corps={texte[:500]!r}")
                self.assertNotEqual(
                    statut_http, 500,
                    f"bouton={bouton!r} : HTTP 500 inattendu ; corps={texte[:500]!r}")
                self.assertEqual(
                    obj.get("statut"), statut_attendu,
                    f"bouton={bouton!r} requete={requete!r} "
                    f"attendu=statut {statut_attendu!r} obtenu={obj.get('statut')!r} "
                    f"statut_http={statut_http} corps={texte[:500]!r}")
                if statut_attendu == "ok":
                    self.assertEqual(
                        statut_http, 200,
                        f"bouton={bouton!r} : attendu HTTP 200 pour statut 'ok', "
                        f"obtenu {statut_http}")
                else:
                    refus = obj.get("refus") or {}
                    self.assertIsInstance(
                        refus, dict,
                        f"bouton={bouton!r} : refus nommé attendu ; "
                        f"corps={texte[:500]!r}")
                    self.assertEqual(
                        refus.get("code"), code_refus,
                        f"bouton={bouton!r} requete={requete!r} "
                        f"attendu=refus {code_refus!r} obtenu={refus.get('code')!r}")
                    self.assertTrue(
                        refus.get("message"),
                        f"bouton={bouton!r} : message de refus attendu")
                if bouton == "exemple-session":
                    resultat = obj.get("resultat") or {}
                    sid = resultat.get("session_id")
                    self.assertIsInstance(
                        sid, str,
                        f"bouton={bouton!r} : session_id attendu ; "
                        f"resultat={resultat!r}")
                    self.assertTrue(
                        sid, f"bouton={bouton!r} : session_id vide")

    def test_04_sante_et_format_lire_nouveaux_formats(self) -> None:
        statut, _, texte, obj = self._appel("GET", "/api/v1/sante")
        self.assertEqual(
            statut, 200,
            f"GET /api/v1/sante : attendu HTTP 200, obtenu {statut} ; "
            f"corps={texte[:500]!r}")
        self.assertEqual(
            obj.get("statut"), "ok",
            f"sante : attendu statut 'ok', obtenu {obj.get('statut')!r}")
        formats = (obj.get("resultat") or {}).get("formats")
        self.assertIsInstance(
            formats, list,
            f"sante : liste 'formats' attendue, obtenu {formats!r}")
        for nouveau in ("markdown", "xml", "csv"):
            with self.subTest(format=nouveau):
                self.assertIn(
                    nouveau, formats,
                    f"sante : format {nouveau!r} absent de {formats!r}")
        # format.lire sur l'exemple markdown : réponse ok avec format markdown
        requete_markdown = next(
            r for b, r, _, _ in EXEMPLES if b == "exemple-markdown")
        statut, _, texte, obj = self._poster_commande(requete_markdown)
        self.assertEqual(
            statut, 200,
            f"format.lire markdown : attendu HTTP 200, obtenu {statut} ; "
            f"corps={texte[:500]!r}")
        resultat = obj.get("resultat") or {}
        self.assertEqual(
            obj.get("statut"), "ok",
            f"format.lire markdown : attendu statut 'ok', "
            f"obtenu {obj.get('statut')!r}")
        self.assertEqual(
            resultat.get("format"), "markdown",
            f"format.lire markdown : attendu resultat.format='markdown', "
            f"obtenu {resultat.get('format')!r}")

    # -- contrôle négatif --------------------------------------------------
    def test_05_controle_negatif_refus_nommes(self) -> None:
        # commande inconnue : refus nommé HTTP 400, jamais 200
        requete = json.loads(json.dumps(
            next(r for b, r, _, _ in EXEMPLES if b == "exemple-format")))
        requete["commande"] = "commande.inconnue"
        statut, _, texte, obj = self._poster_commande(requete)
        self.assertEqual(
            statut, 400,
            f"commande inconnue : attendu HTTP 400, obtenu {statut} ; "
            f"corps={texte[:500]!r}")
        self.assertNotEqual(statut, 200, "commande inconnue : HTTP 200 interdit")
        self.assertEqual(
            obj.get("statut"), "refus",
            f"commande inconnue : attendu statut 'refus', "
            f"obtenu {obj.get('statut')!r}")
        self.assertEqual(
            (obj.get("refus") or {}).get("code"), "COMMANDE_INCONNUE",
            f"commande inconnue : refus.code COMMANDE_INCONNUE attendu, "
            f"obtenu {(obj.get('refus') or {}).get('code')!r}")
        self.assertTrue((obj.get("refus") or {}).get("message"),
                        "commande inconnue : message de refus attendu")

        # format inexistant : refus nommé HTTP 422, jamais 200
        requete = json.loads(json.dumps(
            next(r for b, r, _, _ in EXEMPLES if b == "exemple-format")))
        requete["params"]["format"] = "inconnu"
        statut, _, texte, obj = self._poster_commande(requete)
        self.assertEqual(
            statut, 422,
            f"format inexistant : attendu HTTP 422, obtenu {statut} ; "
            f"corps={texte[:500]!r}")
        self.assertNotEqual(statut, 200, "format inexistant : HTTP 200 interdit")
        self.assertEqual(
            obj.get("statut"), "refus",
            f"format inexistant : attendu statut 'refus', "
            f"obtenu {obj.get('statut')!r}")
        self.assertEqual(
            (obj.get("refus") or {}).get("code"), "FORMAT_INCONNU",
            f"format inexistant : refus.code FORMAT_INCONNU attendu, "
            f"obtenu {(obj.get('refus') or {}).get('code')!r}")
        self.assertTrue((obj.get("refus") or {}).get("message"),
                        "format inexistant : message de refus attendu")


if __name__ == "__main__":
    unittest.main(verbosity=2)
