#!/usr/bin/env python3
"""test_parcours_complet.py — A201 : parcours utilisateur complet sur serveur TLS éphémère.

Un seul scénario déterministe, sans réseau externe, sur un serveur `127.0.0.1:0`
en TLS avec certificat auto-signé (`openssl`), multi-jetons (`alice` :
`partie.jouer` + `maths.calculer`, `bob` : `partie.jouer`), allowlist
`hotes_supplementaires=["exemple.local"]`, socle JSONL et sessions temporaires :

1) authentification HTTPS (`/api/v1/sante` sans jeton 401, alice 200, `Host`
   `exemple.local` accepté, `evil` 403), `/api/v1/diagnostic` 16/16, `/api/v1/sante`
   liste les 6 formats, UI `GET /` 200 sans jeton ;
2) formats via `POST /api/v1/commande` : `format.rendre` puis `format.lire`
   (format explicite et auto-détection) pour les 6 formats sur un document
   (corps et empreinte invariants), `action.interpreter` `jouer case:4`,
   `module.route` format `markdown` et action `morpion.jouer` ;
3) socle et promotion : 3 textes avec `dragon` + 1 avec `à`, `socle.candidats`,
   `promotion.detecter`, `promotion.promouvoir dragon` avec fait mesuré,
   sidecar `0600` valide, `socle.version` D1, re-promotion `DEJA_PRESENT`,
   décodage de l'objet D0 capturé avant promotion → `VERSION_DICTIONNAIRE`,
   `socle.diff` entre deux objets D1 ;
4) sessions : alice crée une session interaction (`demande` → `settled`), une
   session executeur avec état morpion (`session.executer` `jouer case:0` →
   effet vérifié, `session.annuler` → état restauré, audit cohérent) ; bob
   tente d'élargir les permissions → 403 `PERMISSION_REFUSEE` ;
5) persistance et redémarrage : arrêt du serveur TLS, JSONL socle 4 lignes
   réécrites sous D1, sidecar `0600` valide, sessions `0600`, redémarrage d'un
   second serveur TLS sur les mêmes chemins/rôles, `socle.version` D1,
   `socle.lire` d'un nouvel objet D1, `session.lister` retrouve les sessions,
   `session.audit` cohérent, jetons absents des réponses et des fichiers ;
6) contrôles négatifs : `Host`/`Origin` evil 403, sans jeton 401, session
   inconnue 422, promotion sans fait refusée nommément, aucune HTTP 500 ni
   `Traceback`, arrêt propre des 2 serveurs < 2 s chacun.

Un désaccord produit est laissé en échec avec étape, requête, attendu et obtenu.
Usage : `python3 -m unittest tools.tests.interactions.test_parcours_complet -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import ssl
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import formats as F  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

JETONS = {
    "jeton-parcours-alice": {"nom": "alice",
                             "permissions": ["partie.jouer", "maths.calculer"]},
    "jeton-parcours-bob": {"nom": "bob", "permissions": ["partie.jouer"]},
}
JETONS_LISTE = tuple(JETONS)
AUTH_ALICE = {"Authorization": "Bearer jeton-parcours-alice"}
AUTH_BOB = {"Authorization": "Bearer jeton-parcours-bob"}

FORMATS_ATTENDUS = ["console-texte", "html", "json-rsn", "markdown", "xml", "csv"]
DOCUMENT = {
    "type": "document",
    "titre": "Titre parcours",
    "paragraphes": ["Le chat dort.", "Un \\ et un | et un <html>."],
    "liste": ["alpha", "beta"],
}
TEXTES = (
    "Le dragon dort.",
    "Le dragon mange.",
    "Le dragon et le chat.",
    "Le chat dort à Paris.",
)
FAIT = {"porte": True, "controle_negatif": "temoin"}
NOUVEAU_TEXTE_D1 = "Le dragon est sur le toit."


def _etat_morpion() -> dict:
    """État RSN morpion canonique, grille 3×3."""
    return {
        "jeu": "morpion",
        "nature": "etat",
        "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
        "annotation": {
            "langue": "notation",
            "format": "canonique",
            "confiance": 1.0,
            "ambiguites": [],
            "surface": "",
        },
    }


class Reponse:
    """Requête HTTPS envoyée et réponse brute, pour des messages d'échec exacts."""

    def __init__(self, etape: str, methode: str, chemin: str, port: int,
                 entetes: dict, corps_envoye, statut: int,
                 entetes_reponse: dict, octets: bytes, texte: str, obj) -> None:
        self.etape = etape
        self.methode = methode
        self.chemin = chemin
        self.port = port
        self.entetes = entetes
        self.corps_envoye = corps_envoye
        self.statut = statut
        self.entetes_reponse = entetes_reponse
        self.octets = octets
        self.texte = texte
        self.json = obj

    def contexte(self) -> str:
        return (f"[{self.etape}] REQUÊTE {self.methode} "
                f"https://127.0.0.1:{self.port}{self.chemin} "
                f"entetes={self.entetes} corps={self.corps_envoye!r} | "
                f"RÉPONSE HTTP {self.statut} "
                f"entetes={self.entetes_reponse} corps={self.texte[:500]!r}")


class TestParcoursComplet(unittest.TestCase):
    """A201 : parcours utilisateur complet, déterminé de bout en bout."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.dossier_cert = tempfile.TemporaryDirectory(prefix="drave_a201_cert_")
        cls.cert = pathlib.Path(cls.dossier_cert.name) / "cert.pem"
        cls.cle = pathlib.Path(cls.dossier_cert.name) / "key.pem"
        r = subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
             "-keyout", str(cls.cle), "-out", str(cls.cert), "-days", "1",
             "-subj", "/CN=localhost"],
            capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            raise AssertionError(
                f"génération du certificat openssl échouée (code={r.returncode}) : "
                f"stderr={r.stderr!r}")
        cls.ctx = ssl.create_default_context()
        cls.ctx.check_hostname = False
        cls.ctx.verify_mode = ssl.CERT_NONE

    @classmethod
    def tearDownClass(cls) -> None:
        cls.dossier_cert.cleanup()

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="drave_a201_")
        self.tmp = pathlib.Path(self._tmp.name)
        self.socle_path = self.tmp / "socle.jsonl"
        self.sidecar_path = self.tmp / "socle.jsonl.dico.json"
        self.sessions_path = self.tmp / "sessions.json"
        self.etape = "init"
        self.port = None
        self.serveurs: list = []
        self.fils: list[threading.Thread] = []
        C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)

    def tearDown(self) -> None:
        for srv in list(self.serveurs):
            try:
                srv.shutdown()
                srv.server_close()
            except Exception:  # noqa: BLE001 — nettoyage ne doit pas masquer l'échec
                pass
        for fil in list(self.fils):
            fil.join(timeout=5)
        try:
            C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)
        finally:
            self._tmp.cleanup()

    # -- serveur TLS éphémère ---------------------------------------------
    def _demarrer(self) -> tuple[object, int, threading.Thread]:
        C.configurer(socle_path=str(self.socle_path),
                     sessions_path=str(self.sessions_path),
                     reinitialiser_store=True)
        srv = S.creer_serveur(
            "127.0.0.1", 0,
            cert=str(self.cert), cle=str(self.cle),
            jetons=JETONS,
            hotes_supplementaires=["exemple.local"],
            socle_path=str(self.socle_path),
            sessions_path=str(self.sessions_path))
        fil = threading.Thread(target=srv.serve_forever, daemon=True,
                               name=f"serveur-a201-{len(self.serveurs) + 1}")
        fil.start()
        time.sleep(0.05)
        self.serveurs.append(srv)
        self.fils.append(fil)
        self.port = srv.server_address[1]
        return srv, self.port, fil

    def _arreter(self, srv: object, fil: threading.Thread) -> float:
        debut = time.monotonic()
        srv.shutdown()
        srv.server_close()
        fil.join(timeout=2)
        duree = time.monotonic() - debut
        if srv in self.serveurs:
            self.serveurs.remove(srv)
        if fil in self.fils:
            self.fils.remove(fil)
        self.assertFalse(
            fil.is_alive(),
            f"[{self.etape}] thread serveur TLS encore actif après arrêt "
            f"({duree:.3f} s)")
        return duree

    # -- requêtes et invariants -------------------------------------------
    def _appel(self, methode: str, chemin: str, corps=None,
               entetes: dict | None = None) -> Reponse:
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
        conn = http.client.HTTPSConnection(
            "127.0.0.1", self.port, timeout=5, context=self.ctx)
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
                f"[{self.etape}] REQUÊTE {methode} https://127.0.0.1:{self.port}"
                f"{chemin} entetes={entetes_envoyes} corps={corps!r} | "
                f"RÉPONSE HTTP {statut} non décodable UTF-8 strict : {exc} ; "
                f"octets={brut[:120]!r}")
        obj = self._verifier_invariants(
            methode, chemin, entetes_envoyes, corps, statut, hs, texte)
        return Reponse(self.etape, methode, chemin, self.port, entetes_envoyes,
                       corps, statut, hs, brut, texte, obj)

    def _verifier_invariants(self, methode: str, chemin: str, entetes: dict,
                             corps, statut: int, hs: dict, texte: str):
        contexte = (f"[{self.etape}] REQUÊTE {methode} "
                    f"https://127.0.0.1:{self.port}{chemin} "
                    f"entetes={entetes} corps={corps!r} | RÉPONSE HTTP {statut} "
                    f"corps={texte[:500]!r}")
        self.assertNotEqual(statut, 500,
                            f"{contexte} — réponse HTTP 500 interdite")
        for interdit in ("Traceback", "Internal Server Error"):
            self.assertNotIn(
                interdit, texte,
                f"{contexte} — trace d'exception Python interdite : {interdit!r}")
        for jeton in JETONS_LISTE:
            self.assertNotIn(
                jeton, texte, f"{contexte} — fuite du jeton dans le corps")
            for nom, valeur in hs.items():
                self.assertNotIn(
                    jeton, str(valeur),
                    f"{contexte} — fuite du jeton dans l'en-tête {nom}")
        ctype = hs.get("content-type", "")
        if not ctype.startswith("application/json"):
            return None
        try:
            obj = json.loads(texte)
        except json.JSONDecodeError as exc:
            self.fail(f"{contexte} — réponse JSON invalide : {exc}")
        self.assertIsInstance(obj, dict, f"{contexte} — objet JSON attendu")
        self.assertIn("schema", obj, f"{contexte} — champ 'schema' absent")
        self.assertIn("statut", obj, f"{contexte} — champ 'statut' absent")
        self.assertIsInstance(obj["schema"], str,
                              f"{contexte} — 'schema' doit être une chaîne")
        self.assertTrue(obj["schema"], f"{contexte} — 'schema' vide")
        self.assertIsInstance(obj["statut"], str,
                              f"{contexte} — 'statut' doit être une chaîne")
        self.assertTrue(obj["statut"], f"{contexte} — 'statut' vide")
        if obj["statut"] == "refus":
            refus = obj.get("refus")
            self.assertIsInstance(
                refus, dict, f"{contexte} — refus non nommé (objet 'refus' attendu)")
            self.assertIsInstance(
                refus.get("code"), str,
                f"{contexte} — refus nommé sans 'code' chaîne")
            self.assertTrue(refus.get("code"),
                            f"{contexte} — refus nommé avec 'code' vide")
            self.assertIsInstance(
                refus.get("message"), str,
                f"{contexte} — refus nommé sans 'message' chaîne")
            self.assertTrue(refus.get("message"),
                            f"{contexte} — refus nommé avec 'message' vide")
        return obj

    def _commande(self, commande: str, params: dict,
                  entetes: dict | None = None) -> Reponse:
        requete = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": commande, "params": params}
        return self._appel("POST", "/api/v1/commande", requete,
                           entetes=AUTH_ALICE if entetes is None else entetes)

    def _exiger_statut(self, rep: Reponse, attendu: int) -> None:
        self.assertEqual(
            rep.statut, attendu,
            f"{rep.contexte()} — attendu HTTP {attendu}, obtenu {rep.statut}")

    def _exiger_ok(self, rep: Reponse) -> dict:
        self._exiger_statut(rep, 200)
        self.assertIsInstance(rep.json, dict,
                              f"{rep.contexte()} — réponse JSON attendue")
        self.assertEqual(
            rep.json.get("statut"), "ok",
            f"{rep.contexte()} — attendu statut='ok', "
            f"obtenu {rep.json.get('statut')!r}")
        return rep.json

    def _exiger_refus(self, rep: Reponse, statut_attendu: int,
                      code_attendu: str) -> None:
        self._exiger_statut(rep, statut_attendu)
        self.assertIsInstance(rep.json, dict,
                              f"{rep.contexte()} — réponse JSON attendue")
        self.assertEqual(
            rep.json.get("statut"), "refus",
            f"{rep.contexte()} — attendu statut='refus', "
            f"obtenu {rep.json.get('statut')!r}")
        refus = rep.json.get("refus") or {}
        self.assertEqual(
            refus.get("code"), code_attendu,
            f"{rep.contexte()} — attendu refus.code={code_attendu!r}, "
            f"obtenu {refus.get('code')!r}")

    def _verifier_jetons_absents_des_fichiers(self) -> None:
        for chemin in sorted(self.tmp.rglob("*")):
            if not chemin.is_file():
                continue
            texte = chemin.read_bytes().decode("utf-8", "replace")
            for jeton in JETONS_LISTE:
                self.assertNotIn(
                    jeton, texte,
                    f"[{self.etape}] jeton {jeton!r} présent dans le fichier "
                    f"{chemin}")

    # -- parcours complet --------------------------------------------------
    def test_parcours_complet(self) -> None:
        # ---- 1) authentification HTTPS, diagnostic, santé, UI ------------
        self.etape = "1) auth HTTPS, diagnostic, sante, UI"
        srv1, _port1, fil1 = self._demarrer()
        self.assertTrue(srv1.tls, "le serveur cert/cle doit avoir tls=True")

        rep = self._appel("GET", "/api/v1/sante")
        self._exiger_refus(rep, 401, "JETON_MANQUANT")

        rep = self._appel("GET", "/api/v1/sante", entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertEqual(res.get("sante"), "ok", rep.contexte())
        self.assertEqual(res.get("formats"), FORMATS_ATTENDUS, rep.contexte())
        self.assertEqual(len(res.get("formats") or []), 6, rep.contexte())

        entetes = dict(AUTH_ALICE)
        entetes["Host"] = "exemple.local"
        rep = self._appel("GET", "/api/v1/sante", entetes=entetes)
        self._exiger_ok(rep)

        entetes = dict(AUTH_ALICE)
        entetes["Host"] = "evil.example"
        rep = self._appel("GET", "/api/v1/sante", entetes=entetes)
        self._exiger_refus(rep, 403, "HOTE_REFUSE")

        rep = self._appel("GET", "/api/v1/diagnostic", entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertEqual(res.get("schema"), "drave.diagnostic", rep.contexte())
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("n_total"), 16, rep.contexte())
        self.assertEqual(res.get("n_ok"), 16, rep.contexte())
        controles = res.get("controles") or []
        self.assertEqual(len(controles), 16, rep.contexte())
        self.assertTrue(
            all(c.get("ok") is True for c in controles),
            f"{rep.contexte()} — contrôles en échec : "
            f"{[c for c in controles if c.get('ok') is not True]}")

        rep = self._appel("GET", "/")
        self._exiger_statut(rep, 200)
        self.assertIn("text/html", rep.entetes_reponse.get("content-type", ""),
                      f"{rep.contexte()} — l'UI doit être servie en HTML")
        self.assertTrue(rep.texte, f"{rep.contexte()} — l'UI ne doit pas être vide")

        # ---- 2) formats, auto-détection, action, module ------------------
        self.etape = "2) formats, auto-detection, action, module"
        emp = F.empreinte(DOCUMENT)
        for fid in FORMATS_ATTENDUS:
            rep = self._commande("format.rendre",
                                 {"corps": DOCUMENT, "format": fid})
            obj = self._exiger_ok(rep)
            res = obj.get("resultat") or {}
            self.assertIs(res.get("ok"), True,
                          f"{rep.contexte()} — rendre {fid} non ok")
            self.assertEqual(res.get("format"), fid, rep.contexte())
            self.assertEqual(res.get("corps"), DOCUMENT, rep.contexte())
            self.assertEqual(res.get("empreinte"), emp, rep.contexte())
            self.assertEqual((res.get("annotation") or {}).get("format"), fid,
                             rep.contexte())
            surface = res.get("surface")
            self.assertIsInstance(surface, str, rep.contexte())
            self.assertTrue(surface, f"{rep.contexte()} — surface vide")

            rep = self._commande("format.lire",
                                 {"surface": surface, "format": fid})
            obj = self._exiger_ok(rep)
            res = obj.get("resultat") or {}
            self.assertIs(res.get("ok"), True,
                          f"{rep.contexte()} — lire {fid} non ok")
            self.assertEqual(res.get("format"), fid, rep.contexte())
            self.assertEqual(res.get("corps"), DOCUMENT, rep.contexte())
            self.assertEqual(res.get("empreinte"), emp, rep.contexte())

            rep = self._commande("format.lire", {"surface": surface})
            obj = self._exiger_ok(rep)
            res = obj.get("resultat") or {}
            self.assertIs(res.get("ok"), True,
                          f"{rep.contexte()} — auto-détection {fid} non ok")
            self.assertEqual(res.get("format"), fid,
                             f"{rep.contexte()} — auto-détection attendue {fid}")
            self.assertEqual(res.get("corps"), DOCUMENT, rep.contexte())
            self.assertEqual(res.get("empreinte"), emp, rep.contexte())

        rep = self._commande("action.interpreter",
                             {"surface": "jouer case:4",
                              "format": "commande-console"})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("schema"), "drave.action", rep.contexte())
        self.assertEqual(res.get("capacite"), "morpion.jouer", rep.contexte())
        self.assertEqual(
            res.get("corps"),
            {"domaine": "morpion", "nature": "action", "verbe": "jouer",
             "cible": "case:4", "parametres": {}},
            rep.contexte())
        self.assertEqual(res.get("permissions"), ["partie.jouer"],
                         rep.contexte())
        self.assertEqual(len(res.get("empreinte") or ""), 64, rep.contexte())
        rsn = obj.get("rsn") or {}
        self.assertEqual(rsn.get("corps"), res.get("corps"), rep.contexte())
        self.assertEqual(rsn.get("empreinte"), res.get("empreinte"),
                         rep.contexte())

        rep = self._commande("module.route", {"format": "markdown"})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("module"), "format.markdown", rep.contexte())

        rep = self._commande("module.route", {"action": "morpion.jouer"})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("module"), "action.morpion", rep.contexte())

        # ---- 3) socle et promotion --------------------------------------
        self.etape = "3) socle et promotion"
        rep = self._commande("socle.version", {})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("nom"), "socle-v1", rep.contexte())
        d0 = res.get("version_dictionnaire")
        self.assertIsInstance(d0, str, rep.contexte())
        self.assertEqual(len(d0), 64, rep.contexte())
        self.assertFalse(self.sidecar_path.exists(),
                         f"{rep.contexte()} — sidecar présent avant promotion")

        objets_d0: list[dict] = []
        for texte in TEXTES:
            rep = self._commande("socle.enregistrer", {"texte": texte})
            obj = self._exiger_ok(rep)
            res = obj.get("resultat") or {}
            self.assertIs(res.get("ok"), True, rep.contexte())
            o = res.get("objet") or {}
            self.assertEqual(o.get("schema"), "drave.objet", rep.contexte())
            self.assertEqual(o.get("version"), 1, rep.contexte())
            self.assertEqual(o.get("id"), "sha256:" + str(o.get("sha256")),
                             rep.contexte())
            self.assertEqual(len(o.get("sha256") or ""), 64, rep.contexte())
            self.assertEqual((o.get("dictionnaire") or {}).get("version"), d0,
                             rep.contexte())
            self.assertEqual(res.get("patchs"), 1, rep.contexte())
            self.assertIs(res.get("candidat"), True, rep.contexte())
            objets_d0.append(o)
        ids_d0 = [o["id"] for o in objets_d0]
        self.assertEqual(len(set(ids_d0)), 4,
                         "les 4 textes doivent donner 4 objets distincts")

        rep = self._commande("socle.candidats", {"textes": list(TEXTES)})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("n"), 4, rep.contexte())
        self.assertEqual(
            {c.get("id") for c in res.get("candidats") or []}, set(ids_d0),
            rep.contexte())
        par_ecart: dict[str, int] = {}
        for cand in res.get("candidats") or []:
            self.assertTrue(cand.get("ecarts"), f"{rep.contexte()} — {cand}")
            for ecart in cand.get("ecarts") or []:
                par_ecart[ecart] = par_ecart.get(ecart, 0) + 1
        self.assertEqual(par_ecart, {"dragon": 3, "à": 1}, rep.contexte())

        rep = self._commande("promotion.detecter",
                             {"textes": list(TEXTES)})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("eligibles"), ["dragon"], rep.contexte())
        self.assertEqual(res.get("seuil_contenus"), 2, rep.contexte())
        detectes = {c.get("ecart"): c for c in res.get("candidats") or []}
        self.assertEqual(set(detectes), {"dragon", "à"}, rep.contexte())
        self.assertEqual(detectes["dragon"].get("n_contenus"), 3,
                         rep.contexte())
        self.assertIs(detectes["dragon"].get("eligible"), True, rep.contexte())
        self.assertEqual(detectes["à"].get("n_contenus"), 1, rep.contexte())
        self.assertIs(detectes["à"].get("eligible"), False, rep.contexte())

        rep = self._commande("promotion.promouvoir",
                             {"textes": list(TEXTES), "ecart": "dragon",
                              "fait": FAIT})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("patchs_avant"), 4, rep.contexte())
        self.assertEqual(res.get("patchs_apres"), 1, rep.contexte())
        self.assertEqual(res.get("patchs_resorbes"), 3, rep.contexte())
        self.assertEqual(res.get("dictionnaire_avant"),
                         {"nom": "socle-v1", "version": d0}, rep.contexte())
        dico_apres = res.get("dictionnaire_apres") or {}
        self.assertEqual(dico_apres.get("nom"), "socle-v1", rep.contexte())
        d1 = dico_apres.get("version")
        self.assertIsInstance(d1, str, rep.contexte())
        self.assertEqual(len(d1), 64, rep.contexte())
        self.assertNotEqual(d1, d0, rep.contexte())
        dico_promu = res.get("dictionnaire") or {}
        self.assertIn("dragon",
                      (dico_promu.get("nipada") or {}).get("contenus") or [],
                      rep.contexte())
        reencodage = res.get("reencodage") or []
        self.assertEqual(len(reencodage), 4, rep.contexte())
        for x in reencodage:
            self.assertIs(x.get("fidele"), True,
                          f"{rep.contexte()} — réencodage non fidèle : {x}")
            self.assertLessEqual(x.get("patchs_apres"), x.get("patchs_avant"),
                                 rep.contexte())
            self.assertLessEqual(x.get("taille_apres"), x.get("taille_avant"),
                                 rep.contexte())

        self.assertTrue(self.sidecar_path.is_file(),
                        f"{rep.contexte()} — sidecar {self.sidecar_path} absent")
        self.assertEqual(stat.S_IMODE(self.sidecar_path.stat().st_mode), 0o600,
                         f"{rep.contexte()} — sidecar non 0600")
        dico_sidecar = json.loads(
            self.sidecar_path.read_text(encoding="utf-8"))
        SOC.valide_dictionnaire(dico_sidecar)
        self.assertEqual(SOC.version_dictionnaire(dico_sidecar), d1,
                         f"{rep.contexte()} — version du sidecar divergente")
        self.assertEqual(dico_sidecar, dico_promu,
                         f"{rep.contexte()} — sidecar ≠ dictionnaire promu")
        self.assertIn("dragon", dico_sidecar["nipada"]["contenus"],
                      rep.contexte())

        rep = self._commande("socle.version", {})
        obj = self._exiger_ok(rep)
        res_v = obj.get("resultat") or {}
        self.assertEqual(res_v.get("nom"), "socle-v1", rep.contexte())
        self.assertEqual(res_v.get("version_dictionnaire"), d1, rep.contexte())

        rep = self._commande("promotion.promouvoir",
                             {"textes": list(TEXTES), "ecart": "dragon",
                              "fait": FAIT})
        self._exiger_refus(rep, 422, "DEJA_PRESENT")
        self.assertIs((rep.json.get("resultat") or {}).get("ok"), False,
                      rep.contexte())

        rep = self._commande("socle.decoder", {"objet": objets_d0[0]})
        self._exiger_refus(rep, 422, "VERSION_DICTIONNAIRE")
        self.assertIs((rep.json.get("resultat") or {}).get("ok"), False,
                      rep.contexte())

        ids_d1 = [x.get("id_apres") for x in reencodage]
        self.assertEqual(len(set(ids_d1)), 4, rep.contexte())
        objets_d1: list[dict] = []
        for id_attendu in ids_d1[:2]:
            rep = self._commande("socle.lire", {"id": id_attendu})
            obj = self._exiger_ok(rep)
            res = obj.get("resultat") or {}
            self.assertIs(res.get("ok"), True, rep.contexte())
            o = res.get("objet") or {}
            self.assertEqual(o.get("id"), id_attendu, rep.contexte())
            self.assertEqual((o.get("dictionnaire") or {}).get("version"), d1,
                             rep.contexte())
            objets_d1.append(o)
        rep = self._commande("socle.diff",
                             {"a": objets_d1[0], "b": objets_d1[1]})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("id_a"), objets_d1[0]["id"], rep.contexte())
        self.assertEqual(res.get("id_b"), objets_d1[1]["id"], rep.contexte())
        self.assertIs(res.get("identiques"), False, rep.contexte())
        self.assertIs(res.get("corps_identiques"), False, rep.contexte())
        self.assertIsInstance(res.get("diff"), list, rep.contexte())
        self.assertTrue(res.get("diff"), rep.contexte())

        # ---- 4) sessions ------------------------------------------------
        self.etape = "4) sessions"
        rep = self._appel("POST", "/api/v1/sessions",
                          {"genre": "interaction"}, entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        sid_inter = res.get("session_id")
        self.assertIsInstance(sid_inter, str, rep.contexte())
        self.assertTrue(sid_inter, rep.contexte())
        self.assertEqual(res.get("genre"), "interaction", rep.contexte())
        self.assertEqual(res.get("permissions"),
                         ["maths.calculer", "partie.jouer"], rep.contexte())

        rep = self._appel(
            "POST", f"/api/v1/sessions/{sid_inter}/evenement",
            {"evenement": {"type": "demande", "surface": "jouer case:4",
                           "format": "commande-console"}},
            entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        env = obj.get("resultat") or {}
        self.assertEqual(env.get("operation"), "evenement", rep.contexte())
        self.assertIs(env.get("ok"), True, rep.contexte())
        self.assertEqual((env.get("etat") or {}).get("statut"), "settled",
                         rep.contexte())
        inter_res = env.get("resultat") or {}
        self.assertEqual((inter_res.get("etat") or {}).get("statut"),
                         "settled", rep.contexte())
        self.assertEqual((inter_res.get("action") or {}).get("capacite"),
                         "morpion.jouer", rep.contexte())

        etat0 = _etat_morpion()
        rep = self._appel(
            "POST", "/api/v1/sessions",
            {"genre": "executeur", "permissions": ["partie.jouer"],
             "etat": etat0},
            entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        sid_exec = res.get("session_id")
        self.assertIsInstance(sid_exec, str, rep.contexte())
        self.assertTrue(sid_exec, rep.contexte())
        self.assertEqual(res.get("genre"), "executeur", rep.contexte())
        self.assertEqual(res.get("permissions"), ["partie.jouer"],
                         rep.contexte())

        rep = self._commande("action.interpreter",
                             {"surface": "jouer case:0",
                              "format": "commande-console"})
        obj = self._exiger_ok(rep)
        action0 = obj.get("resultat") or {}
        self.assertIs(action0.get("ok"), True, rep.contexte())
        self.assertEqual(action0.get("capacite"), "morpion.jouer",
                         rep.contexte())

        rep = self._appel(
            "POST", f"/api/v1/sessions/{sid_exec}/executer",
            {"action": action0}, entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        env = obj.get("resultat") or {}
        self.assertEqual(env.get("operation"), "executer", rep.contexte())
        self.assertIs(env.get("ok"), True, rep.contexte())
        exec1 = env.get("resultat") or {}
        self.assertIs(exec1.get("ok"), True, rep.contexte())
        self.assertEqual(exec1.get("capacite"), "morpion.jouer",
                         rep.contexte())
        self.assertIs(exec1.get("rejoue"), False, rep.contexte())
        self.assertIs(exec1.get("annulable"), True, rep.contexte())
        exid = exec1.get("execution_id")
        self.assertIsInstance(exid, str, rep.contexte())
        self.assertTrue(exid, rep.contexte())
        effets = exec1.get("effets") or []
        self.assertEqual(len(effets), 1, rep.contexte())
        self.assertEqual(effets[0].get("code"), "pose_symbole", rep.contexte())
        self.assertIs(effets[0].get("verifie"), True, rep.contexte())
        preuve = effets[0].get("preuve") or {}
        self.assertEqual(preuve.get("case"), 0, rep.contexte())
        self.assertEqual(preuve.get("symbole"), "X", rep.contexte())
        etat1 = exec1.get("etat_apres") or {}
        self.assertEqual(env.get("etat"), etat1, rep.contexte())
        cases1 = (etat1.get("corps") or {}).get("cases") or []
        self.assertEqual(cases1[:1], ["X"], rep.contexte())
        self.assertEqual(cases1[1:], [None] * 8, rep.contexte())
        self.assertEqual((etat1.get("corps") or {}).get("trait"), "O",
                         rep.contexte())

        rep = self._appel("GET", f"/api/v1/sessions/{sid_exec}/audit",
                          entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        env = obj.get("resultat") or {}
        self.assertEqual(env.get("operation"), "audit", rep.contexte())
        aud = env.get("resultat") or {}
        self.assertEqual(aud.get("schema"), "drave.execution", rep.contexte())
        journal = aud.get("journal")
        self.assertIsInstance(journal, list, rep.contexte())
        self.assertEqual(len(journal), 1, rep.contexte())
        self.assertEqual(journal[0].get("execution_id"), exid, rep.contexte())
        self.assertEqual(journal[0].get("capacite"), "morpion.jouer",
                         rep.contexte())
        self.assertIs(journal[0].get("rejoue"), False, rep.contexte())
        self.assertIs(journal[0].get("ok"), True, rep.contexte())

        rep = self._appel(
            "POST", f"/api/v1/sessions/{sid_exec}/annuler",
            {"execution_id": exid}, entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        env = obj.get("resultat") or {}
        self.assertIs(env.get("ok"), True, rep.contexte())
        self.assertEqual(env.get("etat"), etat0, rep.contexte())
        ann = env.get("resultat") or {}
        self.assertIs(ann.get("ok"), True, rep.contexte())
        self.assertEqual(ann.get("etat_avant"), etat1, rep.contexte())
        self.assertEqual(ann.get("etat_apres"), etat0, rep.contexte())

        rep = self._appel("GET", f"/api/v1/sessions/{sid_exec}/audit",
                          entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        env = obj.get("resultat") or {}
        aud = env.get("resultat") or {}
        journal = aud.get("journal") or []
        self.assertEqual(len(journal), 2, rep.contexte())
        self.assertIs(journal[0].get("ok"), True, rep.contexte())
        self.assertIs(journal[-1].get("annulation"), True, rep.contexte())
        self.assertEqual(journal[-1].get("execution_id"), exid,
                         rep.contexte())
        self.assertIs(journal[-1].get("ok"), True, rep.contexte())

        rep = self._appel(
            "POST", "/api/v1/sessions",
            {"genre": "executeur",
             "permissions": ["partie.jouer", "maths.calculer"]},
            entetes=AUTH_BOB)
        self._exiger_refus(rep, 403, "PERMISSION_REFUSEE")

        # ---- 5) persistance et redémarrage ------------------------------
        self.etape = "5) persistance et redemarrage"
        duree1 = self._arreter(srv1, fil1)
        self.assertLess(duree1, 2.0,
                        f"arrêt serveur 1 trop long : {duree1:.3f} s (limite 2 s)")

        self.assertTrue(self.socle_path.is_file(), self.socle_path)
        self.assertEqual(stat.S_IMODE(self.socle_path.stat().st_mode), 0o600,
                         "socle JSONL non 0600")
        lignes = [l for l in self.socle_path.read_text(
            encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(len(lignes), 4,
                         f"4 lignes JSONL attendues sous D1, obtenu {len(lignes)}")
        objets_fichier = [json.loads(ligne) for ligne in lignes]
        self.assertEqual({o.get("id") for o in objets_fichier}, set(ids_d1),
                         "les ids réécrits sous D1 doivent correspondre au réencodage")
        for o in objets_fichier:
            self.assertEqual((o.get("dictionnaire") or {}).get("version"), d1,
                             "objet JSONL non réécrit sous D1")
        socle_relu = SOC.Socle(dictionnaire=dico_sidecar,
                               chemin=self.socle_path)
        self.assertEqual({o["id"] for o in socle_relu.objets()}, set(ids_d1))
        for o in objets_fichier:
            d = socle_relu.decoder(o)
            self.assertTrue(d.get("ok"), f"décodage JSONL D1 échoué : {d}")

        self.assertTrue(self.sidecar_path.is_file(), self.sidecar_path)
        self.assertEqual(stat.S_IMODE(self.sidecar_path.stat().st_mode), 0o600,
                         "sidecar non 0600 après arrêt")
        dico_sidecar2 = json.loads(
            self.sidecar_path.read_text(encoding="utf-8"))
        SOC.valide_dictionnaire(dico_sidecar2)
        self.assertEqual(SOC.version_dictionnaire(dico_sidecar2), d1)
        self.assertEqual(dico_sidecar2, dico_sidecar)

        self.assertTrue(self.sessions_path.is_file(), self.sessions_path)
        self.assertEqual(stat.S_IMODE(self.sessions_path.stat().st_mode), 0o600,
                         "fichier de sessions non 0600")
        snap = json.loads(self.sessions_path.read_text(encoding="utf-8"))
        self.assertEqual(snap.get("schema"), "drave.sessions")
        self.assertEqual(snap.get("version"), 1)
        ids_sessions_fichier = {s.get("id") for s in snap.get("sessions") or []}
        self.assertEqual(ids_sessions_fichier, {sid_inter, sid_exec})
        self._verifier_jetons_absents_des_fichiers()

        srv2, _port2, fil2 = self._demarrer()
        self.assertTrue(srv2.tls, "le second serveur doit aussi être TLS")

        rep = self._commande("socle.version", {})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertEqual(res.get("nom"), "socle-v1", rep.contexte())
        self.assertEqual(res.get("version_dictionnaire"), d1, rep.contexte())

        rep = self._commande("socle.enregistrer",
                             {"texte": NOUVEAU_TEXTE_D1})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("version_dictionnaire"), d1, rep.contexte())
        self.assertEqual(res.get("patchs"), 0, rep.contexte())
        self.assertIs(res.get("candidat"), False, rep.contexte())
        nouvel_obj = res.get("objet") or {}
        self.assertEqual((nouvel_obj.get("dictionnaire") or {}).get("version"),
                         d1, rep.contexte())
        self.assertEqual(nouvel_obj.get("id"),
                         "sha256:" + str(nouvel_obj.get("sha256")),
                         rep.contexte())
        rep = self._commande("socle.lire", {"id": nouvel_obj.get("id")})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("objet"), nouvel_obj, rep.contexte())

        rep = self._commande("session.lister", {})
        obj = self._exiger_ok(rep)
        res = obj.get("resultat") or {}
        self.assertEqual(res.get("operation"), "lister", rep.contexte())
        self.assertIs(res.get("ok"), True, rep.contexte())
        self.assertEqual(res.get("n"), 2, rep.contexte())
        sessions = {s.get("session_id"): s for s in res.get("sessions") or []}
        self.assertEqual(set(sessions), {sid_inter, sid_exec}, rep.contexte())
        self.assertEqual(sessions[sid_inter].get("genre"), "interaction",
                         rep.contexte())
        self.assertEqual(sessions[sid_exec].get("genre"), "executeur",
                         rep.contexte())
        self.assertEqual(sessions[sid_exec].get("permissions"),
                         ["partie.jouer"], rep.contexte())

        rep = self._appel("GET", f"/api/v1/sessions/{sid_inter}/audit",
                          entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        env = obj.get("resultat") or {}
        self.assertEqual(env.get("operation"), "audit", rep.contexte())
        aud = env.get("resultat") or {}
        evts = aud.get("evenements")
        self.assertIsInstance(evts, list, rep.contexte())
        self.assertEqual(len(evts), 1, rep.contexte())
        self.assertEqual(evts[0].get("type"), "demande", rep.contexte())
        self.assertEqual(evts[0].get("surface"), "jouer case:4",
                         rep.contexte())
        self.assertEqual(evts[0].get("format"), "commande-console",
                         rep.contexte())

        rep = self._appel("GET", f"/api/v1/sessions/{sid_exec}/audit",
                          entetes=AUTH_ALICE)
        obj = self._exiger_ok(rep)
        env = obj.get("resultat") or {}
        aud = env.get("resultat") or {}
        self.assertEqual(aud.get("schema"), "drave.execution", rep.contexte())
        journal2 = aud.get("journal") or []
        self.assertEqual(len(journal2), 2, rep.contexte())
        self.assertEqual(journal2[0].get("execution_id"), exid,
                         rep.contexte())
        self.assertIs(journal2[0].get("ok"), True, rep.contexte())
        self.assertIs(journal2[1].get("annulation"), True, rep.contexte())
        self.assertEqual(journal2[1].get("execution_id"), exid,
                         rep.contexte())
        self.assertIs(journal2[1].get("ok"), True, rep.contexte())

        # ---- 6) contrôles négatifs --------------------------------------
        self.etape = "6) controles negatifs"
        entetes = dict(AUTH_ALICE)
        entetes["Host"] = "evil.example"
        rep = self._appel("GET", "/api/v1/sante", entetes=entetes)
        self._exiger_refus(rep, 403, "HOTE_REFUSE")

        entetes = dict(AUTH_ALICE)
        entetes["Origin"] = "https://evil.example"
        rep = self._appel(
            "POST", "/api/v1/commande",
            {"schema": C.SCHEMA_REQUETE, "version": 1,
             "commande": "sante", "params": {}},
            entetes=entetes)
        self._exiger_refus(rep, 403, "ORIGINE_REFUSEE")

        rep = self._appel("GET", "/api/v1/sante")
        self._exiger_refus(rep, 401, "JETON_MANQUANT")

        rep = self._appel(
            "POST", "/api/v1/sessions/sess-inconnue-a201/evenement",
            {"evenement": {"type": "interruption"}}, entetes=AUTH_ALICE)
        self._exiger_refus(rep, 422, "SESSION_INCONNUE")

        rep = self._commande("promotion.promouvoir",
                             {"textes": list(TEXTES), "ecart": "dragon",
                              "fait": None})
        self._exiger_refus(rep, 422, "FAIT_ABSENT")
        self.assertIs((rep.json.get("resultat") or {}).get("ok"), False,
                      rep.contexte())

        rep = self._commande("promotion.promouvoir",
                             {"textes": list(TEXTES), "ecart": "dragon"})
        self._exiger_refus(rep, 400, "PARAMS_INVALIDE")

        rep = self._commande("promotion.promouvoir",
                             {"textes": list(TEXTES), "ecart": "dragon",
                              "fait": {"porte": True}})
        self._exiger_refus(rep, 422, "FAIT_INSUFFISANT")

        duree2 = self._arreter(srv2, fil2)
        self.assertLess(duree2, 2.0,
                        f"arrêt serveur 2 trop long : {duree2:.3f} s (limite 2 s)")
        self.assertLess(duree1, 2.0,
                        f"arrêt serveur 1 trop long : {duree1:.3f} s (limite 2 s)")
        self.assertEqual(stat.S_IMODE(self.sessions_path.stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(self.sidecar_path.stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(self.socle_path.stat().st_mode), 0o600)
        self._verifier_jetons_absents_des_fichiers()


if __name__ == "__main__":
    unittest.main(verbosity=2)
