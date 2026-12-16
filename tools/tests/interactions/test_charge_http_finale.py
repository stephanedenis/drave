#!/usr/bin/env python3
"""test_charge_http_finale.py — A259 : charge HTTP mixte déterministe finale.

200 requêtes HTTP réparties sur 8 threads × 25 sur un serveur éphémère
`127.0.0.1:0`, sans jeton, avec socle/sessions temporaires et file d'écoute 128.
Le mélange déterministe couvre les routes de lecture, les commandes `sante`,
`format.lire` (markdown), `action.interpreter`, `session.creer` (interaction),
`session.lister` et un chemin inconnu (404 nommé). Pour chaque requête : code
attendu dans {200, 404, 422}, absence de 500/Traceback, enveloppe JSON avec
`schema`, latence mesurée. Contrôle négatif : au moins 10 refus 404 nommés et
0 réponse 500. Vérifie aussi la santé du serveur après charge et l'arrêt propre
(< 2 s) sans thread résiduel. Déterministe en nombre de réponses (200/200).

Usage : `python3 -m unittest tools.tests.interactions.test_charge_http_finale -v`
"""
from __future__ import annotations

import collections
import http.client
import json
import math
import pathlib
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

THREADS = 8
PAR_THREAD = 25
TOTAL = THREADS * PAR_THREAD
CODES_AUTORISES = frozenset({200, 404, 422})


def _commande(nom: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1,
            "commande": nom, "params": params}


def _tache(methode: str, chemin: str, corps, attendu: int, genre: str) -> dict:
    return {"methode": methode, "chemin": chemin, "corps": corps,
            "attendu": attendu, "genre": genre}


def _taches() -> list[dict]:
    """Construit le mélange déterministe de 200 requêtes (10 types × 20)."""
    modeles = [
        _tache("GET", "/api/v1/sante", None, 200, "get_sante"),
        _tache("GET", "/api/v1/version", None, 200, "get_version"),
        _tache("GET", "/api/v1/capacites", None, 200, "get_capacites"),
        _tache("GET", "/api/v1/diagnostic", None, 200, "get_diagnostic"),
        _tache("POST", "/api/v1/commande",
               _commande("sante", {}), 200, "post_commande_sante"),
        _tache("POST", "/api/v1/commande",
               _commande("format.lire", {"surface": "# Titre",
                                         "format": "markdown"}),
               200, "post_format_lire_markdown"),
        _tache("POST", "/api/v1/commande",
               _commande("action.interpreter",
                         {"surface": "jouer case:4",
                          "format": "commande-console"}),
               200, "post_action_interpreter"),
        _tache("POST", "/api/v1/sessions", {"genre": "interaction"},
               200, "post_session_creer_interaction"),
        _tache("GET", "/api/v1/sessions", None, 200, "get_session_lister"),
        _tache("GET", "/api/v1/chemin-inconnu-000", None, 404, "get_404_inconnue"),
    ]
    tasches = []
    for i in range(TOTAL):
        modele = modeles[i % len(modeles)]
        t = dict(modele)
        if t["genre"] == "get_404_inconnue":
            t["chemin"] = f"/api/v1/chemin-inconnu-{i:03d}"
        tasches.append(t)
    return tasches


def _appel(port: int, tache: dict) -> dict:
    """Envoie une requête et renvoie un résultat sans lever d'exception."""
    debut = time.perf_counter()
    conn = None
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        entetes = {}
        corps = tache["corps"]
        if corps is None:
            data = None
        else:
            data = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            entetes["Content-Type"] = "application/json"
        conn.request(tache["methode"], tache["chemin"], body=data,
                     headers=entetes)
        rep = conn.getresponse()
        brut = rep.read()
        statut = rep.status
        latence_ms = (time.perf_counter() - debut) * 1000.0
        texte = brut.decode("utf-8")
        try:
            obj = json.loads(texte)
        except json.JSONDecodeError as exc:
            return {"tache": tache, "statut": statut, "latence_ms": latence_ms,
                    "texte": texte, "obj": None,
                    "erreur": f"JSON invalide : {exc}"}
        return {"tache": tache, "statut": statut, "latence_ms": latence_ms,
                "texte": texte, "obj": obj, "erreur": None}
    except Exception as exc:  # noqa: BLE001 — collecté pour assertion groupée
        return {"tache": tache, "statut": None,
                "latence_ms": (time.perf_counter() - debut) * 1000.0,
                "texte": "", "obj": None,
                "erreur": f"{type(exc).__name__}: {exc}"}
    finally:
        if conn is not None:
            conn.close()


def _centile(valeurs: list[float], q: float) -> float:
    """Centile par rang le plus proche (déterministe), sur valeurs triées."""
    tri = sorted(valeurs)
    rang = max(0, min(len(tri) - 1, math.ceil(q / 100.0 * len(tri)) - 1))
    return tri[rang]


class TestChargeHttpFinale(unittest.TestCase):
    """Charge mixte HTTP finale A259 sur serveur éphémère sans jeton."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.threads_avant = set(threading.enumerate())
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a259_")
        cls.socle = pathlib.Path(cls.temp.name) / "socle.jsonl"
        cls.sessions = pathlib.Path(cls.temp.name) / "sessions.json"
        cls.taches = _taches()
        cls.resultats: list[dict | None] = [None] * TOTAL
        cls.sante_apres: dict | None = None
        cls.srv = None
        cls.fil = None
        cls.file_attente = None
        cls.duree_totale_s = 0.0
        cls.arret_s = 0.0
        cls.thread_serveur_actif = True
        cls.threads_restants: list[str] = []
        try:
            C.configurer(socle_path=str(cls.socle),
                         sessions_path=str(cls.sessions),
                         reinitialiser_store=True)
            cls.srv = S.creer_serveur(
                "127.0.0.1", 0,
                socle_path=str(cls.socle),
                sessions_path=str(cls.sessions))
            cls.port = cls.srv.server_address[1]
            cls.file_attente = cls.srv.request_queue_size
            cls.fil = threading.Thread(
                target=cls.srv.serve_forever, daemon=True,
                name="serveur-a259-charge")
            cls.fil.start()
            time.sleep(0.05)

            debit = time.perf_counter()
            cls._lancer_charge()
            cls.sante_apres = _appel(
                cls.port, _tache("GET", "/api/v1/sante", None, 200,
                                 "sante_apres_charge"))
            cls.duree_totale_s = time.perf_counter() - debit
        finally:
            if cls.srv is not None:
                debut_arret = time.monotonic()
                cls.srv.shutdown()
                cls.srv.server_close()
                if cls.fil is not None:
                    cls.fil.join(timeout=2)
                cls.arret_s = time.monotonic() - debut_arret
                cls.thread_serveur_actif = (
                    cls.fil.is_alive() if cls.fil is not None else False)
            echeance = time.monotonic() + 2.0
            restants = set(threading.enumerate()) - cls.threads_avant
            while restants and time.monotonic() < echeance:
                time.sleep(0.01)
                restants = set(threading.enumerate()) - cls.threads_avant
            cls.threads_restants = sorted(t.name for t in restants)
            try:
                C.configurer(socle_path="", sessions_path="",
                             reinitialiser_store=True)
            finally:
                cls.temp.cleanup()

    @classmethod
    def _lancer_charge(cls) -> None:
        """Exécute les 200 requêtes sur 8 threads × 25, résultats ordonnés."""
        def travailleur(index_thread: int) -> None:
            debut = index_thread * PAR_THREAD
            for j in range(PAR_THREAD):
                pos = debut + j
                cls.resultats[pos] = _appel(cls.port, cls.taches[pos])

        fils = [threading.Thread(target=travailleur, args=(i,), daemon=True,
                                 name=f"charge-a259-{i}")
                for i in range(THREADS)]
        for f in fils:
            f.start()
        for f in fils:
            f.join(timeout=10)

    def _resultats_valides(self) -> list[dict]:
        self.assertEqual(len(self.resultats), TOTAL,
                         "200 emplacements de résultats attendus")
        self.assertNotIn(None, self.resultats,
                         "chaque thread doit produire 25 résultats")
        return self.resultats  # type: ignore[return-value]

    def test_01_charge_mixte_200_reponses_et_enveloppes(self) -> None:
        resultats = self._resultats_valides()
        self.assertEqual(self.file_attente, 128,
                         "file d'écoute du serveur éphémère : 128 attendu")
        self.assertEqual(len(self.taches), 200,
                         "200 requêtes planifiées (8 × 25)")
        genres = collections.Counter(t["genre"] for t in self.taches)
        self.assertEqual(len(genres), 10,
                         "10 types de requêtes mixtes attendus")
        self.assertTrue(all(n == 20 for n in genres.values()),
                        f"20 requêtes par type attendues : {dict(genres)}")
        self.assertEqual(
            sum(1 for t in self.taches if t["genre"] == "get_404_inconnue"),
            20, "20 requêtes 404 inconnues attendues")
        for i, res in enumerate(resultats):
            with self.subTest(position=i, genre=res["tache"]["genre"]):
                self.assertIsNone(
                    res["erreur"],
                    f"exception pendant la requête : {res['erreur']}")
                self.assertIn(res["statut"], CODES_AUTORISES,
                              f"code HTTP hors {{200,404,422}} : {res['statut']}")
                self.assertEqual(
                    res["statut"], res["tache"]["attendu"],
                    f"code HTTP {res['statut']} != attendu "
                    f"{res['tache']['attendu']} pour {res['tache']['genre']}")
                self.assertNotEqual(res["statut"], 500, "aucun 500 autorisé")
                for interdit in ("Traceback", "Internal Server Error"):
                    self.assertNotIn(
                        interdit, res["texte"],
                        f"trace interdite {interdit!r} en position {i}")
                self.assertIsInstance(
                    res["obj"], dict,
                    f"enveloppe JSON objet attendue en position {i}")
                schema = res["obj"].get("schema") if isinstance(res["obj"], dict) else None
                self.assertIsInstance(schema, str,
                                      f"champ 'schema' chaîne attendu en position {i}")
                self.assertTrue(schema, f"champ 'schema' vide en position {i}")
                self.assertIsInstance(
                    res["obj"].get("statut"), str,
                    f"champ 'statut' chaîne attendu en position {i}")
                self.assertTrue(res["obj"].get("statut"),
                                f"champ 'statut' vide en position {i}")
                self.assertTrue(math.isfinite(res["latence_ms"]),
                                f"latence non finie en position {i}")
                self.assertGreater(res["latence_ms"], 0.0,
                                   f"latence nulle en position {i}")

    def test_02_comptage_par_code_et_determinisme(self) -> None:
        resultats = self._resultats_valides()
        codes = collections.Counter(r["statut"] for r in resultats)
        attendus = collections.Counter(
            t["attendu"] for t in self.taches)
        self.assertEqual(sum(codes.values()), 200,
                         "200/200 réponses HTTP attendues")
        self.assertEqual(codes, attendus,
                         f"comptage par code {dict(codes)} != {dict(attendus)}")
        self.assertEqual(codes[200], 180)
        self.assertEqual(codes[404], 20)
        self.assertEqual(codes.get(422, 0), 0)
        self.assertEqual(codes.get(500, 0), 0, "0 réponse 500 attendue")
        self.assertEqual(
            sum(1 for r in resultats if r["erreur"] is None), 200,
            "200 réponses exploitables attendues (déterminisme)")

    def test_03_statistiques_latence_p50_p95_max(self) -> None:
        resultats = self._resultats_valides()
        latences = [r["latence_ms"] for r in resultats]
        self.assertEqual(len(latences), 200)
        p50 = _centile(latences, 50)
        p95 = _centile(latences, 95)
        mini = min(latences)
        maxi = max(latences)
        for valeur in (mini, p50, p95, maxi):
            self.assertTrue(math.isfinite(valeur))
            self.assertGreater(valeur, 0.0)
        self.assertLessEqual(mini, p50)
        self.assertLessEqual(p50, p95)
        self.assertLessEqual(p95, maxi)
        self.assertLess(maxi, 5000.0, f"latence max excessive : {maxi} ms")
        print(f"[A259] n={len(latences)} p50={p50:.3f} ms "
              f"p95={p95:.3f} ms max={maxi:.3f} ms")

    def test_04_controle_negatif_404_nommes_et_zero_500(self) -> None:
        resultats = self._resultats_valides()
        refus_404_nommes = 0
        for r in resultats:
            if r["statut"] == 404:
                obj = r["obj"] if isinstance(r["obj"], dict) else {}
                refus = obj.get("refus")
                if (obj.get("statut") == "refus"
                        and isinstance(refus, dict)
                        and isinstance(refus.get("code"), str)
                        and refus.get("code")
                        and isinstance(refus.get("message"), str)
                        and refus.get("message")):
                    refus_404_nommes += 1
        self.assertGreaterEqual(
            refus_404_nommes, 10,
            f"au moins 10 refus 404 nommés attendus, obtenu {refus_404_nommes}")
        self.assertEqual(refus_404_nommes, 20,
                         "20 refus 404 nommés attendus (CHEMIN_INCONNU)")
        nb_500 = sum(1 for r in resultats if r["statut"] == 500)
        self.assertEqual(nb_500, 0, f"0 réponse 500 attendue, obtenu {nb_500}")
        self.assertEqual(
            sum(1 for r in resultats if "Traceback" in r["texte"]), 0,
            "aucun Traceback dans les 200 réponses")
        self.assertEqual(
            sum(1 for r in resultats if r["statut"] == 404
                and (r["obj"] or {}).get("refus", {}).get("code")
                != "CHEMIN_INCONNU"),
            0, "les 404 inconnues portent le refus nommé CHEMIN_INCONNU")

    def test_05_sante_apres_charge_et_arret_propre(self) -> None:
        self.assertIsNotNone(self.sante_apres,
                             "contrôle de santé après charge manquant")
        self.assertIsNone(self.sante_apres["erreur"])
        self.assertEqual(self.sante_apres["statut"], 200,
                         "GET /api/v1/sante après charge doit répondre 200")
        obj = self.sante_apres["obj"]
        self.assertIsInstance(obj, dict)
        self.assertTrue(obj.get("schema"))
        self.assertEqual(obj.get("statut"), "ok")
        self.assertLess(
            self.arret_s, 2.0,
            f"arrêt propre trop long : {self.arret_s:.3f} s (limite 2 s)")
        self.assertFalse(
            self.thread_serveur_actif,
            "thread serveur encore actif après shutdown/server_close")
        self.assertEqual(
            self.threads_restants, [],
            f"threads résiduels après arrêt : {self.threads_restants}")
        self.assertGreater(self.duree_totale_s, 0.0)
        self.assertLess(
            self.duree_totale_s, 10.0,
            f"charge trop longue : {self.duree_totale_s:.3f} s")


if __name__ == "__main__":
    unittest.main(verbosity=2)
