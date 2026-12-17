#!/usr/bin/env python3
"""test_sessions_concurrence_redemarrage.py — A273 : concurrence et redémarrage.

Vérifie, via le routeur `session.*` et un fichier de sessions temporaire :
- 8 threads créent en parallèle 10 sessions d'interaction et 6 sessions d'exécuteur
  (permissions `partie.jouer`) ;
- 4 threads envoient chacun 10 événements `demande` sur 4 sessions d'interaction distinctes
  et 4 threads exécutent puis annulent un coup de morpion sur 2 sessions d'exécuteur ;
- les refus éventuels sont nommés, aucune exception ni réponse `erreur` ;
- après recréation du magasin sur le même fichier, sessions, événements et journaux sont
  rechargés cohérents, le fichier est en 0600 et aucun `.tmp.*` ne subsiste ;
- contrôles négatifs : fichier corrompu -> `SESSIONS_ILLISIBLE`, session inconnue ->
  `SESSION_INCONNUE`.
"""
from __future__ import annotations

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

from tools.cas_usage import morpion as MO  # noqa: E402
from tools.interactions import actions as A  # noqa: E402
from tools.interactions import sessions as SES  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402

DELAI_THREADS_S = 5.0
DUREE_MAX_S = 8.0


def _lancer_threads(fonctions: list, delai: float = DELAI_THREADS_S):
    """Lance les fonctions dans des threads, joint avec une échéance globale."""
    resultats: list = [None] * len(fonctions)
    erreurs: list = []
    verrou = threading.Lock()

    def cible(indice: int, fn) -> None:
        try:
            resultats[indice] = fn()
        except BaseException as exc:  # noqa: BLE001 — on collecte toute exception
            with verrou:
                erreurs.append((indice, type(exc).__name__, str(exc)))

    threads = [
        threading.Thread(target=cible, args=(i, fn), daemon=True)
        for i, fn in enumerate(fonctions)
    ]
    for t in threads:
        t.start()
    fin = time.monotonic() + delai
    for t in threads:
        t.join(timeout=max(0.0, fin - time.monotonic()))
    vivants = [t for t in threads if t.is_alive()]
    return resultats, erreurs, vivants


def _commander(commande: str, params: dict | None = None) -> dict:
    return C.executer({"schema": "drave.commande", "version": 1,
                       "commande": commande, "params": params or {}})


def _etat_morpion_vide() -> dict:
    return MO.lire(".../.../...")["etat"]


class TestSessionsConcurrenceRedemarrage(unittest.TestCase):
    def tearDown(self) -> None:
        C.configurer(reinitialiser_store=True)

    def _controler_reponse(self, rep: object) -> dict:
        """Toute réponse du routeur est valide et tout refus porte un code nommé."""
        self.assertIsInstance(rep, dict)
        self.assertEqual(rep.get("schema"), "drave.reponse")
        self.assertIn(rep.get("statut"), ("ok", "refus", "indisponible"), rep)
        if rep["statut"] != "ok":
            self.assertIn(rep["statut"], ("refus", "indisponible"), rep)
            refus = rep.get("refus")
            self.assertIsInstance(refus, dict)
            code = refus.get("code")
            self.assertIsInstance(code, str)
            self.assertTrue(code, refus)
        else:
            self.assertIsNone(rep.get("refus"))
        return rep

    def test_concurrence_et_redemarrage(self):
        debut = time.monotonic()
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "sessions.json"
            C.configurer(sessions_path=str(chemin), reinitialiser_store=True)

            # ---- 8 threads créent 10 sessions interaction et 6 sessions exécuteur
            etat_initial = _etat_morpion_vide()

            def creation(indice: int):
                def fn():
                    reponses = []
                    for j in range(2):
                        if indice < 5:
                            r = _commander("session.creer", {
                                "genre": "interaction", "permissions": ["lire"],
                                "max_noeuds": 50})
                        else:
                            r = _commander("session.creer", {
                                "genre": "executeur", "permissions": ["partie.jouer"],
                                "max_noeuds": 50,
                                "etat": etat_initial})
                        reponses.append(r)
                    return reponses

                return fn

            resultats, erreurs, vivants = _lancer_threads(
                [creation(i) for i in range(8)])
            self.assertEqual(erreurs, [])
            self.assertEqual(vivants, [], "threads de création encore vivants")
            self.assertTrue(all(r is not None for r in resultats))
            creations = [r for lot in resultats for r in lot]
            self.assertEqual(len(creations), 16)
            for rep in creations:
                self._controler_reponse(rep)
                self.assertEqual(rep["commande"], "session.creer")
                self.assertEqual(rep["statut"], "ok", rep)
            ids_interaction = sorted(
                rep["resultat"]["session_id"] for rep in creations
                if rep["resultat"]["genre"] == "interaction")
            ids_executeur = sorted(
                rep["resultat"]["session_id"] for rep in creations
                if rep["resultat"]["genre"] == "executeur")
            self.assertEqual(len(ids_interaction), 10)
            self.assertEqual(len(ids_executeur), 6)
            self.assertEqual(len(set(ids_interaction + ids_executeur)), 16)
            for rep in creations:
                if rep["resultat"]["genre"] == "executeur":
                    self.assertEqual(rep["resultat"]["permissions"], ["partie.jouer"])

            # ---- 4 threads × 10 événements `demande` sur 4 sessions distinctes
            sessions_interaction = ids_interaction[:4]
            attendus_evenements: dict[str, list[dict]] = {}
            for k, sid in enumerate(sessions_interaction):
                attendus_evenements[sid] = [
                    {"type": "demande", "surface": f"jouer case:{(k + j) % 8}",
                     "format": "commande-console"}
                    for j in range(10)
                ]

            def evenements(indice: int):
                sid = sessions_interaction[indice]

                def fn():
                    reponses = []
                    for ev in attendus_evenements[sid]:
                        reponses.append(_commander("session.evenement", {
                            "session_id": sid, "evenement": ev}))
                    return reponses

                return fn

            # ---- 4 threads exécutent puis annulent sur 2 sessions d'exécuteur
            sessions_executeur = ids_executeur[:2]
            actions = [_action_interpreter(case) for case in range(4)]
            self.assertTrue(all(a.get("ok") for a in actions), actions)

            def execution(indice: int):
                sid = sessions_executeur[indice % 2]
                action = actions[indice]

                def fn():
                    rep_exec = _commander("session.executer", {
                        "session_id": sid, "action": action})
                    reponses = [rep_exec]
                    if (rep_exec.get("statut") == "ok"
                            and isinstance(rep_exec.get("resultat"), dict)):
                        res = rep_exec["resultat"].get("resultat") or {}
                        execution_id = res.get("execution_id")
                        if isinstance(execution_id, str) and execution_id:
                            reponses.append(_commander("session.annuler", {
                                "session_id": sid,
                                "execution_id": execution_id}))
                    return reponses

                return fn

            fonctions = ([evenements(i) for i in range(4)]
                         + [execution(i) for i in range(4)])
            resultats, erreurs, vivants = _lancer_threads(fonctions)
            self.assertEqual(erreurs, [])
            self.assertEqual(vivants, [], "threads d'opérations encore vivants")
            self.assertTrue(all(r is not None for r in resultats))

            lots_evenements = resultats[:4]
            lots_execution = resultats[4:]
            reponses_evenements = [r for lot in lots_evenements for r in lot]
            self.assertEqual(len(reponses_evenements), 40)
            for rep in reponses_evenements:
                self._controler_reponse(rep)
                self.assertEqual(rep["commande"], "session.evenement")
                if rep["statut"] == "ok":
                    self.assertIs(rep["resultat"]["resultat"].get("ok"), True)

            reponses_execution = [r for lot in lots_execution for r in lot]
            nb_exec_ok = 0
            nb_annul_ok = 0
            codes_exec: list[str] = []
            for rep in reponses_execution:
                self._controler_reponse(rep)
                if rep["commande"] == "session.executer":
                    if rep["statut"] == "ok":
                        nb_exec_ok += 1
                        res = rep["resultat"]["resultat"]
                        self.assertIsInstance(res.get("execution_id"), str)
                    else:
                        codes_exec.append(rep["refus"]["code"])
                elif rep["commande"] == "session.annuler":
                    if rep["statut"] == "ok":
                        nb_annul_ok += 1
                else:
                    self.fail(f"commande inattendue : {rep.get('commande')!r}")
            self.assertEqual(nb_exec_ok, 4, codes_exec)
            self.assertEqual(nb_annul_ok, 4)
            self.assertEqual(len(reponses_execution), 8)

            # ---- contrôles avant redémarrage : audits de référence
            audits_avant: dict[str, object] = {}
            for sid in sessions_interaction + sessions_executeur:
                rep = self._controler_reponse(
                    _commander("session.audit", {"session_id": sid}))
                self.assertEqual(rep["statut"], "ok", rep)
                audits_avant[sid] = rep["resultat"]["resultat"]
            for sid in sessions_interaction:
                evenements = audits_avant[sid]["evenements"]
                self.assertEqual(evenements, attendus_evenements[sid])
            for sid in sessions_executeur:
                journal = audits_avant[sid]["journal"]
                self.assertEqual(len(journal), 4)
                self.assertEqual(
                    sum(1 for e in journal if e.get("annulation") is True), 2)
                self.assertEqual(
                    sum(1 for e in journal
                        if e.get("annulation") is not True and e.get("ok") is True), 2)

            # ---- fichier : 0600, 16 sessions, aucun .tmp.*
            self.assertTrue(chemin.exists())
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
            noms = sorted(p.name for p in pathlib.Path(tmp).iterdir())
            self.assertEqual(noms, ["sessions.json", "sessions.json.lock"], noms)
            self.assertEqual(stat.S_IMODE((pathlib.Path(tmp) / "sessions.json.lock").stat().st_mode), 0o600)
            data = json.loads(chemin.read_text(encoding="utf-8"))
            self.assertEqual(data.get("schema"), "drave.sessions")
            self.assertEqual(data.get("version"), 1)
            self.assertEqual(data.get("seq"), 16)
            self.assertEqual(len(data["sessions"]), 16)
            items = {item["id"]: item for item in data["sessions"]}
            self.assertEqual(set(items), set(ids_interaction + ids_executeur))
            for sid in sessions_interaction:
                self.assertEqual(items[sid]["evenements"],
                                 attendus_evenements[sid])
            for sid in sessions_executeur:
                journal_exec = items[sid]["etat"]["journal"]
                audit_exec = items[sid]["etat"]["audit"]
                self.assertEqual(len(journal_exec), 2)
                self.assertEqual(len(audit_exec), 4)
                ids_exec_session = {
                    e["execution_id"] for e in audit_exec
                    if isinstance(e.get("execution_id"), str)
                }
                self.assertEqual(set(journal_exec), ids_exec_session)
                self.assertEqual(len(ids_exec_session), 2)

            # ---- redémarrage : nouveau magasin sur le même fichier
            C.configurer(sessions_path=str(chemin), reinitialiser_store=True)
            rep_lister = self._controler_reponse(_commander("session.lister"))
            self.assertEqual(rep_lister["statut"], "ok", rep_lister)
            inner_lister = rep_lister["resultat"]
            self.assertEqual(inner_lister["n"], 16)
            self.assertEqual(len(inner_lister["sessions"]), 16)
            listees = {s["session_id"]: s for s in inner_lister["sessions"]}
            self.assertEqual(set(listees), set(ids_interaction + ids_executeur))
            for sid in sessions_interaction:
                self.assertEqual(listees[sid]["genre"], "interaction")
                self.assertEqual(listees[sid]["evenements"],
                                 10 if sid in attendus_evenements else 0)
                self.assertEqual(listees[sid]["executions"], 0)
            for sid in sessions_executeur:
                self.assertEqual(listees[sid]["genre"], "executeur")
                self.assertEqual(listees[sid]["permissions"], ["partie.jouer"])
                self.assertEqual(listees[sid]["evenements"], 0)
                self.assertEqual(listees[sid]["executions"],
                                 2 if sid in sessions_executeur[:2] else 0)

            for sid in sessions_interaction + sessions_executeur:
                rep = self._controler_reponse(
                    _commander("session.audit", {"session_id": sid}))
                self.assertEqual(rep["statut"], "ok", rep)
                self.assertEqual(rep["resultat"]["resultat"], audits_avant[sid],
                                 f"audit non cohérent après redémarrage : {sid}")

            # fichier toujours 0600 et sans .tmp.*
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
            noms = sorted(p.name for p in pathlib.Path(tmp).iterdir())
            self.assertEqual(noms, ["sessions.json", "sessions.json.lock"], noms)
            self.assertEqual(stat.S_IMODE((pathlib.Path(tmp) / "sessions.json.lock").stat().st_mode), 0o600)

            # ---- contrôle négatif : session inconnue -> SESSION_INCONNUE
            for commande, params in (
                ("session.audit", {"session_id": "sess-inconnue"}),
                ("session.evenement", {"session_id": "sess-inconnue",
                                       "evenement": {"type": "interruption"}}),
                ("session.fermer", {"session_id": "sess-inconnue"}),
            ):
                rep = self._controler_reponse(_commander(commande, params))
                self.assertEqual(rep["statut"], "refus", rep)
                self.assertEqual(rep["refus"]["code"], "SESSION_INCONNUE", rep)

            # ---- contrôle négatif : fichier corrompu -> SESSIONS_ILLISIBLE
            corrompu = pathlib.Path(tmp) / "corrompu.json"
            corrompu.write_text("{ceci n'est pas du JSON", encoding="utf-8")
            with self.assertRaises(SES.Refus) as ctx:
                C.configurer(sessions_path=str(corrompu),
                             reinitialiser_store=True)
            self.assertEqual(ctx.exception.code, "SESSIONS_ILLISIBLE")

        duree = time.monotonic() - debut
        self.assertLess(duree, DUREE_MAX_S, f"test trop lent : {duree:.2f} s")


def _action_interpreter(case: int) -> dict:
    return A.interpreter(f"jouer case:{case}", "commande-console")


if __name__ == "__main__":
    unittest.main(verbosity=2)
