#!/usr/bin/env python3
"""test_api_socle_corrompu.py — A221 : sidecar du dictionnaire corrompu (A146).

Serveur éphémère `127.0.0.1:0` sans jeton, socle JSONL temporaire et
`C.configurer` réinitialisé avant/après. Le test enregistre 3 textes portant
`dragon` via HTTP, promeut `dragon` (`promotion.promouvoir`) pour obtenir un
sidecar `socle.jsonl.dico.json` valide D1, puis corrompt le sidecar de trois
façons (JSON cassé `{`, dictionnaire invalide `{"schema":"drave.dictionnaire"}`,
fichier vide) et vérifie via HTTP que :

- `POST /api/v1/commande` `socle.version`, `socle.decoder` d'un objet D0
  capturé, `socle.enregistrer` et `promotion.promouvoir` répondent 422,
  statut `refus`, code `DICTIONNAIRE_ACTIF_INVALIDE`, message non vide ;
- le sidecar corrompu garde ses octets exacts (aucune réparation ni
  réécriture silencieuse), le JSONL du socle reste intact aussi ;
- aucune réponse 500 ni `Traceback` n'est émise ;
- les routes non-socle restent vivantes : `GET /api/v1/sante` 200,
  `GET /api/v1/diagnostic` 200 (16/16), `POST /api/v1/commande` `sante` 200 ;
- après restauration du sidecar valide, `socle.version` redevient 200/D1.

Contrôles négatifs : sidecar valide D0 absent → `socle.version` 200/D0 sans
création de sidecar ; JSONL socle corrompu (ligne invalide) → refus nommé
`SOCLE_CORROMPU` 422, sans 500.

Usage : `python3 -m unittest tools.tests.interactions.test_api_socle_corrompu -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import socle as SOC  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

TEXTES = (
    "Le dragon dort.",
    "Le dragon mange.",
    "Le dragon et le chat.",
)
FAIT = {"porte": True, "controle_negatif": "temoin"}
CORRUPTIONS = (
    ("json_casse", b"{"),
    ("dictionnaire_invalide", b'{"schema":"drave.dictionnaire"}'),
    ("fichier_vide", b""),
)


class TestApiSocleCorrompu(unittest.TestCase):
    """Intégration HTTP du sidecar de dictionnaire corrompu (A146/A221)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="drave_a221_")
        self.tmp = pathlib.Path(self._tmp.name)
        self.socle_path = self.tmp / "socle.jsonl"
        self.sidecar_path = self.tmp / "socle.jsonl.dico.json"
        self.sessions_path = self.tmp / "sessions.json"
        C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)
        self.srv = None
        self.fil = None
        self.port = None
        self._demarrer()

    def tearDown(self) -> None:
        try:
            self._arreter()
        finally:
            try:
                C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)
            finally:
                self._tmp.cleanup()

    # -- cycle du serveur --------------------------------------------------
    def _demarrer(self) -> None:
        """Configure les chemins et démarre un serveur éphémère sur 127.0.0.1:0."""
        C.configurer(socle_path=str(self.socle_path),
                     sessions_path=str(self.sessions_path),
                     reinitialiser_store=True)
        srv = S.creer_serveur("127.0.0.1", 0,
                              socle_path=str(self.socle_path),
                              sessions_path=str(self.sessions_path))
        fil = threading.Thread(target=srv.serve_forever, daemon=True,
                               name="serveur-a221")
        fil.start()
        self.srv, self.fil = srv, fil
        self.port = srv.server_address[1]
        time.sleep(0.05)

    def _arreter(self) -> None:
        if self.srv is None:
            return
        srv, fil = self.srv, self.fil
        self.srv = None
        self.fil = None
        self.port = None
        try:
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=5)
        finally:
            if fil.is_alive():
                raise AssertionError(
                    "thread du serveur A221 encore actif après shutdown/server_close")

    # -- requêtes HTTP -----------------------------------------------------
    def _http(self, methode: str, chemin: str, corps: bytes | None = None,
              entetes: dict | None = None) -> tuple[int, dict, str]:
        """Effectue une requête HTTP et contrôle les invariants de forme."""
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            conn.request(methode, chemin, body=corps, headers=entetes or {})
            rep = conn.getresponse()
            brut = rep.read()
            code = rep.status
            hs = {k.lower(): v for k, v in rep.getheaders()}
        finally:
            conn.close()
        texte = brut.decode("utf-8")
        contexte = f"{methode} {chemin} | HTTP {code} corps={texte[:500]!r}"
        for interdit in ("Traceback", "Internal Server Error"):
            self.assertNotIn(interdit, texte,
                             f"{contexte} — trace d'exception interdite")
        self.assertNotEqual(code, 500, f"{contexte} — réponse 500 interdite")
        self.assertTrue(hs.get("content-type", "").startswith("application/json"),
                        f"{contexte} — Content-Type JSON attendu")
        try:
            obj = json.loads(texte)
        except json.JSONDecodeError as exc:
            self.fail(f"{contexte} — JSON invalide : {exc}")
        self.assertIsInstance(obj, dict, f"{contexte} — objet JSON attendu")
        self.assertEqual(obj.get("schema"), C.SCHEMA_REPONSE,
                         f"{contexte} — enveloppe drave.reponse attendue")
        self.assertIn(obj.get("statut"), C.STATUTS,
                      f"{contexte} — statut inconnu")
        return code, obj, texte

    def _get(self, chemin: str) -> tuple[int, dict]:
        code, obj, _ = self._http("GET", chemin)
        return code, obj

    def _appel(self, commande: str, params: dict) -> tuple[int, dict]:
        """POST /api/v1/commande ; vérifie les invariants et rend (statut, JSON)."""
        requete = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": commande, "params": params}
        donnees = json.dumps(requete, ensure_ascii=False).encode("utf-8")
        code, obj, _ = self._http("POST", "/api/v1/commande", corps=donnees,
                                  entetes={"Content-Type": "application/json"})
        return code, obj

    # -- préparation d'un sidecar valide D1 --------------------------------
    def _preparer_d1(self) -> tuple[dict, str, str, bytes]:
        """Enregistre 3 textes `dragon`, capture un objet D0, promeut → sidecar D1."""
        objets: list[dict] = []
        version_d0 = None
        for texte in TEXTES:
            code, rep = self._appel("socle.enregistrer", {"texte": texte})
            self.assertEqual(code, 200, rep)
            self.assertEqual(rep["statut"], "ok", rep)
            res = rep["resultat"]
            self.assertTrue(res["ok"], res)
            obj = res["objet"]
            self.assertIsInstance(obj, dict, res)
            self.assertEqual(obj.get("schema"), "drave.objet", obj)
            self.assertEqual(obj["dictionnaire"]["nom"], "socle-v1", obj)
            if version_d0 is None:
                version_d0 = res["version_dictionnaire"]
            self.assertEqual(res["version_dictionnaire"], version_d0, res)
            objets.append(obj)
        self.assertIsNotNone(version_d0)
        self.assertEqual(len({o["id"] for o in objets}), 3,
                         "les 3 textes doivent donner 3 objets distincts")

        code, rep = self._appel("promotion.promouvoir",
                                {"textes": list(TEXTES), "ecart": "dragon",
                                 "fait": FAIT})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        res = rep["resultat"]
        self.assertTrue(res["ok"], res)
        dico_apres = res["dictionnaire_apres"]
        self.assertEqual(dico_apres["nom"], "socle-v1", res)
        self.assertNotEqual(dico_apres["version"], version_d0, res)

        self.assertTrue(self.sidecar_path.is_file(), self.sidecar_path)
        brut = self.sidecar_path.read_bytes()
        dico_sidecar = json.loads(brut.decode("utf-8"))
        self.assertEqual(dico_sidecar, res["dictionnaire"],
                         "le sidecar doit contenir le dictionnaire promu D1")
        self.assertIn("dragon", dico_sidecar["nipada"]["contenus"], dico_sidecar)

        # Contrôle de cohérence : le dictionnaire actif D1 est bien celui du socle.
        code, rep = self._appel("socle.version", {})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        version_d1 = rep["resultat"]["version_dictionnaire"]
        self.assertEqual(version_d1, dico_apres["version"], rep)
        self.assertNotEqual(version_d1, version_d0, rep)
        return objets[0], version_d0, version_d1, brut

    # -- sidecar corrompu et routes vivantes -------------------------------
    def test_sidecar_corrompu_refus_et_routes_vivantes(self) -> None:
        objet_d0, version_d0, version_d1, sidecar_valide = self._preparer_d1()
        socle_avant = self.socle_path.read_bytes()

        for nom, contenu in CORRUPTIONS:
            with self.subTest(corruption=nom):
                self.sidecar_path.write_bytes(contenu)
                self.assertEqual(self.sidecar_path.read_bytes(), contenu)

                # socle.version → 422 DICTIONNAIRE_ACTIF_INVALIDE
                code, rep = self._appel("socle.version", {})
                self.assertEqual(code, 422, rep)
                self.assertEqual(rep["statut"], "refus", rep)
                self.assertEqual(rep["refus"]["code"],
                                 "DICTIONNAIRE_ACTIF_INVALIDE", rep)
                self.assertTrue(rep["refus"].get("message", "").strip(), rep)

                # socle.decoder d'un objet D0 capturé → 422 DICTIONNAIRE_ACTIF_INVALIDE
                code, rep = self._appel("socle.decoder", {"objet": objet_d0})
                self.assertEqual(code, 422, rep)
                self.assertEqual(rep["statut"], "refus", rep)
                self.assertEqual(rep["refus"]["code"],
                                 "DICTIONNAIRE_ACTIF_INVALIDE", rep)
                self.assertTrue(rep["refus"].get("message", "").strip(), rep)

                # socle.enregistrer → 422 DICTIONNAIRE_ACTIF_INVALIDE, sans
                # réécriture silencieuse du sidecar.
                code, rep = self._appel("socle.enregistrer",
                                        {"texte": "Le dragon vole."})
                self.assertEqual(code, 422, rep)
                self.assertEqual(rep["statut"], "refus", rep)
                self.assertEqual(rep["refus"]["code"],
                                 "DICTIONNAIRE_ACTIF_INVALIDE", rep)
                self.assertTrue(rep["refus"].get("message", "").strip(), rep)
                self.assertEqual(self.sidecar_path.read_bytes(), contenu,
                                 "socle.enregistrer ne doit pas réécrire le sidecar")
                self.assertEqual(self.socle_path.read_bytes(), socle_avant,
                                 "socle.enregistrer ne doit pas modifier le JSONL")

                # promotion.promouvoir → 422 DICTIONNAIRE_ACTIF_INVALIDE
                code, rep = self._appel("promotion.promouvoir",
                                        {"textes": list(TEXTES), "ecart": "dragon",
                                         "fait": FAIT})
                self.assertEqual(code, 422, rep)
                self.assertEqual(rep["statut"], "refus", rep)
                self.assertEqual(rep["refus"]["code"],
                                 "DICTIONNAIRE_ACTIF_INVALIDE", rep)
                self.assertTrue(rep["refus"].get("message", "").strip(), rep)

                # Le sidecar corrompu n'est ni réparé ni écrasé.
                self.assertTrue(self.sidecar_path.is_file(), self.sidecar_path)
                self.assertEqual(self.sidecar_path.read_bytes(), contenu)
                self.assertEqual(self.socle_path.read_bytes(), socle_avant)

                # Les routes non-socle restent vivantes.
                code, rep = self._get("/api/v1/sante")
                self.assertEqual(code, 200, rep)
                self.assertEqual(rep["statut"], "ok", rep)

                code, rep = self._get("/api/v1/diagnostic")
                self.assertEqual(code, 200, rep)
                self.assertEqual(rep["statut"], "ok", rep)
                self.assertTrue(rep["resultat"]["ok"], rep)
                self.assertEqual(rep["resultat"]["n_ok"], 16, rep)
                self.assertEqual(rep["resultat"]["n_total"], 16, rep)

                code, rep = self._appel("sante", {})
                self.assertEqual(code, 200, rep)
                self.assertEqual(rep["statut"], "ok", rep)

        # Restauration du sidecar valide : socle.version redevient 200/D1.
        self.sidecar_path.write_bytes(sidecar_valide)
        code, rep = self._appel("socle.version", {})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        self.assertTrue(rep["resultat"]["ok"], rep)
        self.assertEqual(rep["resultat"]["nom"], "socle-v1", rep)
        self.assertEqual(rep["resultat"]["version_dictionnaire"], version_d1, rep)
        self.assertNotEqual(rep["resultat"]["version_dictionnaire"], version_d0, rep)
        self.assertEqual(self.sidecar_path.read_bytes(), sidecar_valide)
        self.assertEqual(self.socle_path.read_bytes(), socle_avant)

    # -- contrôles négatifs ------------------------------------------------
    def test_controle_negatif_sidecar_d0_absent(self) -> None:
        self.assertFalse(self.sidecar_path.exists(), self.sidecar_path)
        version_d0 = SOC.version_dictionnaire(SOC.charger_dictionnaire())

        code, rep = self._appel("socle.version", {})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        self.assertTrue(rep["resultat"]["ok"], rep)
        self.assertEqual(rep["resultat"]["nom"], "socle-v1", rep)
        self.assertEqual(rep["resultat"]["version_dictionnaire"], version_d0, rep)
        self.assertFalse(self.sidecar_path.exists(),
                         "socle.version ne doit pas créer de sidecar D0")

    def test_controle_negatif_jsonl_socle_corrompu(self) -> None:
        self.assertFalse(self.sidecar_path.exists(), self.sidecar_path)
        ligne_invalide = b'{"id": "sha256:incomplet"\n'
        self.socle_path.write_bytes(ligne_invalide)
        self.assertEqual(self.socle_path.read_bytes(), ligne_invalide)

        code, rep = self._appel("socle.version", {})
        self.assertEqual(code, 422, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "SOCLE_CORROMPU", rep)
        self.assertTrue(rep["refus"].get("message", "").strip(), rep)
        self.assertEqual(self.socle_path.read_bytes(), ligne_invalide)
        self.assertFalse(self.sidecar_path.exists(), self.sidecar_path)


if __name__ == "__main__":
    unittest.main(verbosity=2)
