#!/usr/bin/env python3
"""test_concurrence_sessions.py — A109 : concurrence sur SessionStore (threads, fichier JSON).

Vérifie, dans un même processus et avec un fichier de sessions temporaire :
- 8 threads × 10 créations concurrentes (interaction/executeur mêlés, permissions variées) ;
- une session d'interaction partagée recevant des événements concurrents (demandes/refus) ;
- une session d'exécuteur partagée exécutant `morpion.jouer` sur les cases 0..7 ;
- les contrôles négatifs : session inconnue/fermée, permission absente, borne `max_sessions`.

Aucun temps d'attente long : les threads sont joints avec une échéance globale.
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

DELAI_THREADS_S = 5.0


def _lancer_threads(fonctions: list, delai: float = DELAI_THREADS_S):
    """Lance les fonctions dans des threads, joint avec une échéance globale.

    Rend (resultats, erreurs, vivants). Chaque erreur est un triplet
    (indice, type, message) ; un thread encore vivant est signalé dans `vivants`.
    """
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
        reste = max(0.0, fin - time.monotonic())
        t.join(timeout=reste)
    vivants = [t for t in threads if t.is_alive()]
    return resultats, erreurs, vivants


def _etat_morpion_vide() -> dict:
    return MO.lire(".../.../...")["etat"]


def _action_morpion(case: int) -> dict:
    return A.interpreter(f"jouer case:{case}", "commande-console")


class TestConcurrenceSessions(unittest.TestCase):
    # ------------------------------------------------------------------ créations concurrentes
    def test_creations_concurrentes_80_sessions(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "sessions.json"
            store = SES.SessionStore(max_sessions=128, chemin=chemin)
            jeux_permissions = [
                [],
                ["lire"],
                ["partie.jouer"],
                ["partie.jouer", "lire"],
            ]

            def travail(indice: int):
                def fn():
                    reponses = []
                    for j in range(10):
                        k = indice * 10 + j
                        genre = "interaction" if k % 2 == 0 else "executeur"
                        permissions = jeux_permissions[(indice + j) % len(jeux_permissions)]
                        reponses.append(store.creer(genre, permissions=list(permissions),
                                                    max_noeuds=50))
                    return reponses

                return fn

            fonctions = [travail(i) for i in range(8)]
            resultats, erreurs, vivants = _lancer_threads(fonctions)
            self.assertEqual(erreurs, [])
            self.assertEqual(vivants, [], "threads encore vivants après l'échéance")
            self.assertTrue(all(r is not None for r in resultats))

            reponses = [r for lot in resultats for r in lot]
            self.assertEqual(len(reponses), 80)
            for r in reponses:
                self.assertIsInstance(r, dict)
                self.assertEqual(r.get("schema"), "drave.session")
                self.assertIs(r.get("ok"), True, r)

            ids = [r["session_id"] for r in reponses]
            self.assertEqual(len(ids), 80)
            self.assertEqual(len(set(ids)), 80, "identifiants de session dupliqués")

            attendus = {
                r["session_id"]: (r["genre"], r["permissions"]) for r in reponses
            }
            self.assertGreaterEqual(len({tuple(p) for _, p in attendus.values()}), 2,
                                    "les permissions doivent varier")
            self.assertEqual({g for g, _ in attendus.values()},
                             {"interaction", "executeur"})

            # fichier JSON lisible, non corrompu, en 0600
            self.assertTrue(chemin.exists())
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
            data = json.loads(chemin.read_text(encoding="utf-8"))
            self.assertEqual(data.get("schema"), "drave.sessions")
            self.assertEqual(data.get("version"), 1)
            self.assertIsInstance(data.get("sessions"), list)
            self.assertEqual(len(data["sessions"]), 80)
            for item in data["sessions"]:
                self.assertIn(item["id"], attendus)
                genre, permissions = attendus[item["id"]]
                self.assertEqual(item["genre"], genre)
                self.assertEqual(item["permissions"], permissions)

            # rechargement depuis le fichier
            store2 = SES.SessionStore(max_sessions=128, chemin=chemin)
            lister = store2.lister()
            self.assertIs(lister.get("ok"), True, lister)
            self.assertEqual(lister["n"], 80)
            self.assertEqual(lister["schema"], "drave.session")
            rechargees = {
                s["session_id"]: (s["genre"], s["permissions"]) for s in lister["sessions"]
            }
            self.assertEqual(rechargees, attendus)

    # ------------------------------------------------------------------ session d'interaction
    def test_evenements_concurrents_session_interaction(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "sessions.json"
            store = SES.SessionStore(max_sessions=16, chemin=chemin)
            creation = store.creer("interaction", permissions=["lire"], max_noeuds=50)
            self.assertIs(creation.get("ok"), True, creation)
            sid = creation["session_id"]

            def travail(indice: int):
                def fn():
                    reponses = []
                    # deux demandes valides (états `settled`) et deux refus nommés
                    reponses.append(store.evenement(
                        sid, {"type": "demande", "surface": f"jouer case:{indice}",
                              "format": "commande-console"}))
                    reponses.append(store.evenement(
                        sid, {"type": "demande", "surface": f"jouer case:{(indice + 4) % 8}",
                              "format": "commande-console"}))
                    reponses.append(store.evenement(sid, {"type": "manger"}))
                    reponses.append(store.evenement(
                        sid, {"type": "confirmation", "confirme": True}))
                    return reponses

                return fn

            fonctions = [travail(i) for i in range(8)]
            resultats, erreurs, vivants = _lancer_threads(fonctions)
            self.assertEqual(erreurs, [])
            self.assertEqual(vivants, [])
            self.assertTrue(all(r is not None for r in resultats))

            reponses = [r for lot in resultats for r in lot]
            self.assertEqual(len(reponses), 32)
            reponses_ok = 0
            reponses_refus = 0
            codes_refus = []
            for r in reponses:
                self.assertIsInstance(r, dict)
                self.assertEqual(r.get("schema"), "drave.session")
                self.assertIsInstance(r.get("ok"), bool)
                if r["ok"]:
                    reponses_ok += 1
                    self.assertIsNone(r.get("refus"))
                else:
                    reponses_refus += 1
                    refus = r.get("refus")
                    self.assertIsInstance(refus, dict)
                    code = refus.get("code")
                    self.assertIsInstance(code, str)
                    self.assertTrue(code, refus)
                    codes_refus.append(code)
            self.assertEqual(reponses_ok, 16)
            self.assertEqual(reponses_refus, 16)
            self.assertEqual(sorted(codes_refus),
                             sorted(["EVENEMENT_INCONNU"] * 8
                                    + ["CONFIRMATION_SANS_ATTENTE"] * 8))

            audit = store.audit(sid)
            self.assertIs(audit.get("ok"), True, audit)
            self.assertEqual(audit.get("schema"), "drave.session")
            evenements = audit["resultat"]["evenements"]
            self.assertIsInstance(evenements, list)
            self.assertGreaterEqual(len(evenements), reponses_ok + reponses_refus)

            # snapshot lisible et rechargeable
            self.assertTrue(chemin.exists())
            data = json.loads(chemin.read_text(encoding="utf-8"))
            self.assertEqual(data.get("schema"), "drave.sessions")
            self.assertEqual(data.get("version"), 1)
            self.assertEqual(len(data["sessions"]), 1)
            item = data["sessions"][0]
            self.assertEqual(item["id"], sid)
            self.assertEqual(item["genre"], "interaction")
            self.assertEqual(item["permissions"], ["lire"])

            etat = item["etat"]
            etats = etat["_etats"]
            courant_id = etat["_courant"]
            self.assertIn(courant_id, etats)
            courant = etats[courant_id]
            parent = courant.get("parent")
            self.assertIsNotNone(parent, "l'état courant doit avoir un parent")
            self.assertIn(parent, etats)
            empreinte = courant.get("empreinte")
            self.assertIsInstance(empreinte, str)
            self.assertTrue(empreinte)

            store2 = SES.SessionStore(max_sessions=16, chemin=chemin)
            lister = store2.lister()
            self.assertIs(lister.get("ok"), True, lister)
            self.assertEqual(lister["n"], 1)
            audit2 = store2.audit(sid)
            self.assertIs(audit2.get("ok"), True, audit2)
            self.assertEqual(audit2["resultat"]["evenements"], evenements)

    # ------------------------------------------------------------------ session d'exécuteur
    def test_executions_concurrentes_session_executeur(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "sessions.json"
            store = SES.SessionStore(max_sessions=16, chemin=chemin)
            actions = [_action_morpion(case) for case in range(8)]
            self.assertTrue(all(a.get("ok") for a in actions), actions)
            permissions = sorted({
                p for a in actions for p in (a.get("permissions") or [])
            })
            self.assertTrue(permissions, "permissions morpion attendues")
            creation = store.creer("executeur", permissions=permissions, max_noeuds=50,
                                   etat_initial=_etat_morpion_vide())
            self.assertIs(creation.get("ok"), True, creation)
            sid = creation["session_id"]

            fonctions = []
            for action in actions:
                fonctions.append(lambda action=action: store.executer(sid, action))
            resultats, erreurs, vivants = _lancer_threads(fonctions)
            self.assertEqual(erreurs, [])
            self.assertEqual(vivants, [])
            self.assertTrue(all(r is not None for r in resultats))

            self.assertEqual(len(resultats), 8)
            succes_ids = []
            refus_codes = []
            for r in resultats:
                self.assertIsInstance(r, dict)
                self.assertEqual(r.get("schema"), "drave.session")
                self.assertEqual(r.get("operation"), "executer")
                self.assertIsInstance(r.get("ok"), bool)
                if r["ok"]:
                    self.assertIsNone(r.get("refus"))
                    res = r.get("resultat")
                    self.assertIsInstance(res, dict)
                    execution_id = res.get("execution_id")
                    self.assertIsInstance(execution_id, str)
                    self.assertTrue(execution_id)
                    succes_ids.append(execution_id)
                else:
                    refus = r.get("refus")
                    self.assertIsInstance(refus, dict)
                    code = refus.get("code")
                    self.assertIsInstance(code, str)
                    self.assertTrue(code, refus)
                    self.assertIn(code, ("PRECONDITION_FAUSSE", "EFFET_NON_VERIFIABLE"))
                    refus_codes.append(code)
            self.assertGreaterEqual(len(succes_ids), 1)
            self.assertEqual(len(succes_ids), len(set(succes_ids)),
                             "execution_id dupliqué parmi les succès")
            self.assertEqual(len(succes_ids) + len(refus_codes), 8)

            audit = store.audit(sid)
            self.assertIs(audit.get("ok"), True, audit)
            self.assertEqual(audit.get("schema"), "drave.session")
            journal = audit["resultat"]["journal"]
            self.assertIsInstance(journal, list)
            self.assertEqual(len(journal), 8)
            entrees_ok = [e for e in journal if e.get("ok") is True]
            entrees_refus = [e for e in journal if e.get("ok") is False]
            self.assertEqual(len(entrees_ok), len(succes_ids))
            self.assertEqual(len(entrees_refus), len(refus_codes))

            execution_id = succes_ids[0]
            annulation = store.annuler(sid, execution_id)
            self.assertIs(annulation.get("ok"), True, annulation)
            self.assertEqual(annulation.get("schema"), "drave.session")
            self.assertEqual(annulation.get("operation"), "annuler")
            self.assertEqual(annulation["resultat"].get("execution_id"), execution_id)
            self.assertIs(annulation["resultat"].get("ok"), True)
            self.assertEqual(annulation["etat"], annulation["resultat"].get("etat_apres"))

            journal_final = store.audit(sid)["resultat"]["journal"]
            self.assertEqual(len(journal_final), 9)
            self.assertTrue(any(e.get("annulation") is True
                                and e.get("execution_id") == execution_id
                                for e in journal_final))

            # fichier JSON : lisible, cohérent, rechargeable
            self.assertTrue(chemin.exists())
            data = json.loads(chemin.read_text(encoding="utf-8"))
            self.assertEqual(data.get("schema"), "drave.sessions")
            self.assertEqual(data.get("version"), 1)
            self.assertEqual(len(data["sessions"]), 1)
            item = data["sessions"][0]
            self.assertEqual(item["id"], sid)
            self.assertEqual(item["genre"], "executeur")
            self.assertEqual(item["permissions"], permissions)
            self.assertEqual(item["etat_courant"], annulation["etat"])
            self.assertEqual(item["etat"]["audit"], journal_final)
            self.assertEqual(set(item["etat"]["journal"].keys()), set(succes_ids))
            self.assertIn(execution_id, item["etat"]["journal"])

            store2 = SES.SessionStore(max_sessions=16, chemin=chemin)
            lister = store2.lister()
            self.assertIs(lister.get("ok"), True, lister)
            self.assertEqual(lister["n"], 1)
            audit2 = store2.audit(sid)
            self.assertIs(audit2.get("ok"), True, audit2)
            self.assertEqual(audit2["resultat"]["journal"], journal_final)

    # ------------------------------------------------------------------ contrôles négatifs
    def test_session_inconnue_et_fermee(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "sessions.json"
            store = SES.SessionStore(max_sessions=8, chemin=chemin)
            action = _action_morpion(0)
            permissions = sorted(set(action.get("permissions") or []))

            for r in (
                store.evenement("sess-inconnue", {"type": "interruption"}),
                store.executer("sess-inconnue", action),
                store.audit("sess-inconnue"),
                store.annuler("sess-inconnue", "exec-inconnue"),
                store.fermer("sess-inconnue"),
            ):
                self.assertIs(r.get("ok"), False, r)
                self.assertEqual(r.get("schema"), "drave.session")
                self.assertEqual(r["refus"]["code"], "SESSION_INCONNUE", r)

            # session d'interaction fermée
            ci = store.creer("interaction", permissions=["lire"])
            self.assertIs(ci.get("ok"), True, ci)
            self.assertIs(store.fermer(ci["session_id"]).get("ok"), True)
            r = store.evenement(ci["session_id"], {"type": "interruption"})
            self.assertIs(r.get("ok"), False, r)
            self.assertEqual(r["refus"]["code"], "SESSION_INCONNUE")

            # session d'exécuteur fermée
            ce = store.creer("executeur", permissions=permissions,
                             etat_initial=_etat_morpion_vide())
            self.assertIs(ce.get("ok"), True, ce)
            self.assertIs(store.fermer(ce["session_id"]).get("ok"), True)
            r = store.executer(ce["session_id"], action)
            self.assertIs(r.get("ok"), False, r)
            self.assertEqual(r["refus"]["code"], "SESSION_INCONNUE")

    def test_permission_refusee(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "sessions.json"
            store = SES.SessionStore(max_sessions=8, chemin=chemin)
            action = _action_morpion(0)
            requises = list(action.get("permissions") or [])
            self.assertTrue(requises, "l'action morpion doit déclarer une permission")
            # on retire une permission requise : la session ne peut pas exécuter l'action
            creation = store.creer("executeur", permissions=requises[1:],
                                   etat_initial=_etat_morpion_vide())
            self.assertIs(creation.get("ok"), True, creation)
            r = store.executer(creation["session_id"], action)
            self.assertIs(r.get("ok"), False, r)
            self.assertEqual(r.get("schema"), "drave.session")
            self.assertEqual(r["refus"]["code"], "PERMISSION_REFUSEE", r)
            self.assertEqual(r["resultat"]["refus"]["code"], "PERMISSION_REFUSEE")

    def test_max_sessions_concurrent(self):
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "sessions.json"
            store = SES.SessionStore(max_sessions=3, chemin=chemin)

            def travail(indice: int):
                def fn():
                    if indice % 2 == 0:
                        return store.creer("interaction", permissions=["lire"])
                    return store.creer("executeur", permissions=["partie.jouer"])

                return fn

            fonctions = [travail(i) for i in range(5)]
            resultats, erreurs, vivants = _lancer_threads(fonctions)
            self.assertEqual(erreurs, [])
            self.assertEqual(vivants, [])
            self.assertTrue(all(r is not None for r in resultats))
            self.assertEqual(len(resultats), 5)

            ok = [r for r in resultats if r.get("ok") is True]
            refus = [r for r in resultats if r.get("ok") is False]
            self.assertEqual(len(ok), 3)
            self.assertEqual(len(refus), 2)
            for r in refus:
                self.assertEqual(r.get("schema"), "drave.session")
                self.assertEqual(r["refus"]["code"], "TROP_DE_SESSIONS", r)

            lister = store.lister()
            self.assertIs(lister.get("ok"), True, lister)
            self.assertEqual(lister["n"], 3)
            data = json.loads(chemin.read_text(encoding="utf-8"))
            self.assertEqual(len(data["sessions"]), 3)
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)


if __name__ == "__main__":
    unittest.main(verbosity=2)
