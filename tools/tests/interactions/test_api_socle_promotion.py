#!/usr/bin/env python3
"""test_api_socle_promotion.py — A118 : intégration HTTP du socle et de la promotion.

Serveur éphémère `127.0.0.1:0` avec jeton `tok-a118`, socle JSONL et sessions
temporaires, `C.configurer` réinitialisé avant/après. Teste via
`POST /api/v1/commande` authentifié : enregistrement de 4 textes (3 portant
`dragon`, 1 portant le token unique `à`), lecture par id, candidats, détection
de promotion, promotion par le fait (3 patchs résorbés, version changée), refus
`CANDIDAT_UNIQUE`, `FAIT_ABSENT`/`FAIT_INSUFFISANT`, décodage de l'objet
d'origine, diff, version du dictionnaire (SHA-256), persistance JSONL (mode
0600, relecture fidèle, redémarrage d'un second serveur) et contrôles négatifs
(401 sans jeton, objet inconnu, cible invalide, aucune réponse 500/Traceback).

Écart A118 observé : le routeur `commandes` reconstruit un `Socle` sur le
dictionnaire `socle-v1` à chaque commande ; le dictionnaire promu rendu par
`promotion.promouvoir` est persisté dans le sidecar du socle (A123). Une seconde
promotion de `dragon` sur le même serveur réussit donc (`ok`) au lieu de
`DEJA_PRESENT` (A123), et `socle.decoder` de l'objet d'origine (D0) est refusé
`VERSION_DICTIONNAIRE`. Le test asserte ce contrat.

Usage : `python3 -m unittest tools.tests.interactions.test_api_socle_promotion -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import stat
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

JETON = "tok-a118"
TEXTES = (
    "Le dragon dort.",
    "Le dragon mange.",
    "Le dragon et le chat.",
    "Le chat dort à Paris.",
)
FAIT = {"porte": True, "controle_negatif": "temoin"}


class TestApiSoclePromotion(unittest.TestCase):
    """Intégration HTTP socle + promotion + persistance (A118)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="drave_a118_")
        self.tmp = pathlib.Path(self._tmp.name)
        self.socle_path = self.tmp / "socle.jsonl"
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
        srv = S.creer_serveur("127.0.0.1", 0, jeton=JETON,
                              socle_path=str(self.socle_path),
                              sessions_path=str(self.sessions_path))
        fil = threading.Thread(target=srv.serve_forever, daemon=True,
                               name="serveur-a118")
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
                    "thread du serveur A118 encore actif après shutdown/server_close")

    # -- requête HTTP ------------------------------------------------------
    def _appel(self, commande: str, params: dict, jeton: bool = True
               ) -> tuple[int, dict]:
        """POST /api/v1/commande ; vérifie les invariants et rend (statut, JSON)."""
        entetes = {"Content-Type": "application/json"}
        if jeton:
            entetes["Authorization"] = "Bearer " + JETON
        requete = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": commande, "params": params}
        donnees = json.dumps(requete, ensure_ascii=False).encode("utf-8")
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            conn.request("POST", "/api/v1/commande", body=donnees,
                         headers=entetes)
            rep = conn.getresponse()
            brut = rep.read()
            code = rep.status
            hs = {k.lower(): v for k, v in rep.getheaders()}
        finally:
            conn.close()
        texte = brut.decode("utf-8")
        contexte = (f"commande={commande!r} params={params!r} jeton={jeton} | "
                    f"HTTP {code} corps={texte[:500]!r}")
        for interdit in ("Traceback", "Internal Server Error"):
            self.assertNotIn(interdit, texte,
                             f"{contexte} — trace d'exception interdite")
        self.assertNotEqual(code, 500, f"{contexte} — réponse 500 interdite")
        self.assertNotIn(JETON, texte, f"{contexte} — fuite du jeton")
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
        return code, obj

    def _enregistrer_les_quatre(self) -> list[dict]:
        """Enregistre les 4 textes via HTTP et vérifie chaque réponse."""
        objets: list[dict] = []
        for texte in TEXTES:
            code, rep = self._appel("socle.enregistrer", {"texte": texte})
            self.assertEqual(code, 200, rep)
            self.assertEqual(rep["statut"], "ok", rep)
            res = rep["resultat"]
            self.assertTrue(res["ok"], res)
            obj = res["objet"]
            self.assertIsInstance(obj, dict, res)
            self.assertEqual(obj.get("schema"), "drave.objet")
            self.assertEqual(obj.get("version"), 1)
            self.assertTrue(obj["id"].startswith("sha256:"))
            self.assertEqual(len(obj["sha256"]), 64)
            self.assertEqual(obj["id"], "sha256:" + obj["sha256"])
            self.assertEqual(obj["dictionnaire"],
                             {"nom": "socle-v1",
                              "version": res["version_dictionnaire"]})
            self.assertEqual(res["patchs"], 1)
            self.assertTrue(res["candidat"])
            objets.append(obj)
        self.assertEqual(len({o["id"] for o in objets}), 4,
                         "les 4 textes doivent donner 4 objets distincts")
        return objets

    # -- séquence principale ----------------------------------------------
    def test_sequence_socle_et_promotion(self) -> None:
        version_d0 = SOC.version_dictionnaire(SOC.charger_dictionnaire())

        # socle.version donne le SHA-256 du dictionnaire courant (socle-v1)
        code, rep = self._appel("socle.version", {})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        self.assertEqual(rep["resultat"]["ok"], True, rep)
        self.assertEqual(rep["resultat"]["nom"], "socle-v1")
        self.assertEqual(rep["resultat"]["version_dictionnaire"], version_d0)

        # 4 enregistrements : 3 textes avec dragon, 1 avec le token unique à
        objets = self._enregistrer_les_quatre()
        ids = [o["id"] for o in objets]
        for obj in objets:
            self.assertEqual(obj["dictionnaire"]["version"], version_d0)

        # socle.lire par id rend l'objet exact
        for texte, obj in zip(TEXTES, objets):
            code, rep = self._appel("socle.lire", {"id": obj["id"]})
            self.assertEqual(code, 200, rep)
            self.assertEqual(rep["statut"], "ok", rep)
            self.assertTrue(rep["resultat"]["ok"], rep)
            self.assertEqual(rep["resultat"]["objet"], obj)
            self.assertEqual(rep["resultat"]["patchs"], 1)
            self.assertTrue(rep["resultat"]["candidat"])

        # socle.candidats sur les textes : candidats dragon et à
        code, rep = self._appel("socle.candidats", {"textes": list(TEXTES)})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        res = rep["resultat"]
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["n"], 4)
        self.assertEqual({c["id"] for c in res["candidats"]}, set(ids))
        par_ecart: dict[str, int] = {}
        for cand in res["candidats"]:
            self.assertTrue(cand["ecarts"], cand)
            for ecart in cand["ecarts"]:
                par_ecart[ecart] = par_ecart.get(ecart, 0) + 1
        self.assertEqual(par_ecart, {"dragon": 3, "à": 1})

        # promotion.detecter : dragon éligible, à non éligible
        code, rep = self._appel("promotion.detecter",
                                {"textes": list(TEXTES)})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        res = rep["resultat"]
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["eligibles"], ["dragon"])
        self.assertEqual(res["seuil_contenus"], 2)
        detectes = {c["ecart"]: c for c in res["candidats"]}
        self.assertEqual(set(detectes), {"dragon", "à"})
        self.assertEqual(detectes["dragon"]["n_contenus"], 3)
        self.assertTrue(detectes["dragon"]["eligible"])
        self.assertEqual(detectes["à"]["n_contenus"], 1)
        self.assertFalse(detectes["à"]["eligible"])

        # promotion.promouvoir dragon avec fait mesuré
        code, rep = self._appel("promotion.promouvoir",
                                {"textes": list(TEXTES), "ecart": "dragon",
                                 "fait": FAIT})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        res = rep["resultat"]
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["patchs_avant"], 4)
        self.assertEqual(res["patchs_apres"], 1)
        self.assertEqual(res["patchs_resorbes"], 3)
        avant = res["dictionnaire_avant"]
        apres = res["dictionnaire_apres"]
        self.assertEqual(avant, {"nom": "socle-v1", "version": version_d0})
        self.assertEqual(apres["nom"], "socle-v1")
        self.assertNotEqual(apres["version"], avant["version"])
        self.assertIn("dragon", res["dictionnaire"]["nipada"]["contenus"])
        dico_avant = SOC.charger_dictionnaire()
        self.assertEqual(
            res["dictionnaire"]["nipada"]["contenus"][:len(dico_avant["nipada"]["contenus"])],
            dico_avant["nipada"]["contenus"])
        self.assertEqual(len(res["reencodage"]), 4)
        for x in res["reencodage"]:
            self.assertTrue(x["fidele"], x)
            self.assertLessEqual(x["patchs_apres"], x["patchs_avant"], x)
            self.assertLessEqual(x["taille_apres"], x["taille_avant"], x)

        # A123 : le dictionnaire promu est persisté dans le sidecar du socle et
        # devient le dictionnaire actif du routeur ; socle.version le reflète.
        code, rep = self._appel("socle.version", {})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["resultat"]["version_dictionnaire"], apres["version"])
        self.assertNotEqual(rep["resultat"]["version_dictionnaire"], version_d0)

        # promotion.promouvoir du token unique à → CANDIDAT_UNIQUE
        code, rep = self._appel("promotion.promouvoir",
                                {"textes": list(TEXTES), "ecart": "à",
                                 "fait": FAIT})
        self.assertEqual(code, 422, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "CANDIDAT_UNIQUE", rep)
        self.assertFalse(rep["resultat"]["ok"], rep)

        # A123 : re-promouvoir dragon une fois le dictionnaire actif D1 → DEJA_PRESENT.
        code, rep = self._appel("promotion.promouvoir",
                                {"textes": list(TEXTES), "ecart": "dragon",
                                 "fait": FAIT})
        self.assertEqual(code, 422, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "DEJA_PRESENT", rep)
        self.assertFalse(rep["resultat"]["ok"], rep)

        # promotion.promouvoir sans fait : FAIT_ABSENT puis FAIT_INSUFFISANT
        code, rep = self._appel("promotion.promouvoir",
                                {"textes": list(TEXTES), "ecart": "dragon",
                                 "fait": None})
        self.assertEqual(code, 422, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "FAIT_ABSENT", rep)
        code, rep = self._appel("promotion.promouvoir",
                                {"textes": list(TEXTES), "ecart": "dragon",
                                 "fait": {"porte": True}})
        self.assertEqual(code, 422, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "FAIT_INSUFFISANT", rep)
        # clé `fait` omise : refus d'usage nommé du routeur
        code, rep = self._appel("promotion.promouvoir",
                                {"textes": list(TEXTES), "ecart": "dragon"})
        self.assertEqual(code, 400, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "PARAMS_INVALIDE", rep)

        # A123 : l'objet d'origine (D0) décodé avec le dictionnaire actif D1 est refusé
        # VERSION_DICTIONNAIRE (comportement attendu du contrat de version).
        code, rep = self._appel("socle.decoder", {"objet": objets[0]})
        self.assertEqual(code, 422, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "VERSION_DICTIONNAIRE", rep)

        # socle.diff de deux objets distincts : non vide
        code, rep = self._appel("socle.diff",
                                {"a": objets[0], "b": objets[1]})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        res = rep["resultat"]
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["id_a"], ids[0])
        self.assertEqual(res["id_b"], ids[1])
        self.assertFalse(res["identiques"])
        self.assertFalse(res["corps_identiques"])
        self.assertIsInstance(res["diff"], list)
        self.assertTrue(res["diff"], "diff de deux objets distincts non vide attendu")

    # -- persistance et redémarrage ---------------------------------------
    def test_persistance_jsonl_et_redemarrage(self) -> None:
        objets = self._enregistrer_les_quatre()
        ids = [o["id"] for o in objets]

        # arrêt du serveur avant lecture du fichier
        self._arreter()
        self.assertTrue(self.socle_path.is_file(), self.socle_path)
        self.assertEqual(stat.S_IMODE(self.socle_path.stat().st_mode), 0o600)

        lignes = [l for l in self.socle_path.read_text(encoding="utf-8").splitlines()
                  if l.strip()]
        self.assertEqual(len(lignes), 4)
        ids_fichier = {json.loads(ligne)["id"] for ligne in lignes}
        self.assertEqual(ids_fichier, set(ids))

        # relecture par Socle(chemin) : objets présents et décodage fidèle
        socle = SOC.Socle(chemin=self.socle_path)
        self.assertEqual({o["id"] for o in socle.objets()}, set(ids))
        self.assertEqual(socle.objets(), sorted(objets, key=lambda o: o["id"]))
        for texte, obj in zip(TEXTES, objets):
            d = socle.decoder(obj["id"])
            self.assertTrue(d["ok"], d)
            self.assertEqual(d["texte"], texte)
            d2 = socle.decoder(obj)
            self.assertTrue(d2["ok"], d2)
            self.assertEqual(d2["texte"], texte)
        cands = socle.candidats()
        self.assertTrue(cands["ok"], cands)
        self.assertEqual(cands["n"], 4)

        # second serveur sur le même socle_path : lire et candidats retrouvent
        self._demarrer()
        for texte, obj in zip(TEXTES, objets):
            code, rep = self._appel("socle.lire", {"id": obj["id"]})
            self.assertEqual(code, 200, rep)
            self.assertEqual(rep["statut"], "ok", rep)
            self.assertEqual(rep["resultat"]["objet"], obj)
        code, rep = self._appel("socle.candidats", {"textes": list(TEXTES)})
        self.assertEqual(code, 200, rep)
        self.assertEqual(rep["statut"], "ok", rep)
        res = rep["resultat"]
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["n"], 4)
        self.assertEqual({c["id"] for c in res["candidats"]}, set(ids))
        ecarts = {e for c in res["candidats"] for e in c["ecarts"]}
        self.assertEqual(ecarts, {"dragon", "à"})

    # -- contrôles négatifs ------------------------------------------------
    def test_controles_negatifs(self) -> None:
        # requête sans jeton → 401 et refus nommé
        code, rep = self._appel("sante", {}, jeton=False)
        self.assertEqual(code, 401, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "JETON_MANQUANT", rep)

        # socle.lire d'un id inconnu → 404/422 refus nommé
        inconnu = "sha256:" + "0" * 64
        code, rep = self._appel("socle.lire", {"id": inconnu})
        self.assertIn(code, (404, 422), rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "OBJET_INCONNU", rep)

        # promotion avec cible invalide → refus nommé
        code, rep = self._appel("promotion.promouvoir",
                                {"textes": list(TEXTES), "ecart": "dragon",
                                 "fait": FAIT, "cible": "inconnue"})
        self.assertEqual(code, 422, rep)
        self.assertEqual(rep["statut"], "refus", rep)
        self.assertEqual(rep["refus"]["code"], "CIBLE_INVALIDE", rep)

        # aucune réponse 500 ni trace d'exception n'a été émise : chaque
        # appel ci-dessus est contrôlé systématiquement par `_appel`.


if __name__ == "__main__":
    unittest.main(verbosity=2)
