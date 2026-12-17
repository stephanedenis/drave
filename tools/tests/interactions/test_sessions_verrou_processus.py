#!/usr/bin/env python3
"""test_sessions_verrou_processus.py — I12/A302 : verrou inter-processus du magasin de sessions.

Vérifie `SessionStore(chemin=...)` sous plusieurs processus réels :
- 3 sous-processus créent, émettent des événements et ferment des sessions sur le même
  fichier ; après convergence, une relecture neuve contient toutes les sessions et tous
  les événements attendus (zéro perte silencieuse), le JSON est sain, le fichier et le
  verrou sont en 0600, aucun `.tmp.*` ne subsiste et les codes de retour sont propres ;
- un processus tient `<sessions>.lock` (flock exclusif) pendant qu'un autre processus tente
  une création : le second attend la libération, puis réussit ;
- contrôles négatifs : snapshot corrompu (à la construction et après ouverture) et verrou
  non créable (`.lock` est un répertoire) -> refus nommé `SESSIONS_ILLISIBLE`, pas de crash.
"""
from __future__ import annotations

import json
import pathlib
import stat
import subprocess
import sys
import tempfile
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import sessions as SES  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402

WORKER_CONCURRENCE = r"""
import json, pathlib, sys, time
racine, chemin_s, ident_s, depart_s = sys.argv[1:5]
sys.path.insert(0, racine)
from tools.interactions.sessions import SessionStore

chemin = pathlib.Path(chemin_s)
ident = int(ident_s)
depart = pathlib.Path(depart_s)
limite = time.monotonic() + 5.0
while not depart.exists():
    if time.monotonic() > limite:
        print(json.dumps({"erreur": "signal de depart absent"}))
        raise SystemExit(2)
    time.sleep(0.005)

st = SessionStore(max_sessions=64, chemin=chemin)
crees = []
evenements = []
fermes = []
for j in range(4):
    genre = "interaction" if j % 2 == 0 else "executeur"
    r = st.creer(genre, permissions=["lire"], max_noeuds=20)
    if not r.get("ok"):
        print(json.dumps({"erreur": f"creation refusee: {r}"}))
        raise SystemExit(3)
    sid = r["session_id"]
    crees.append({"id": sid, "genre": genre})
    if genre == "interaction":
        for k in range(2):
            ev = {"type": "demande",
                  "surface": f"jouer case:{(ident + j + k) % 8}",
                  "format": "commande-console"}
            rr = st.evenement(sid, ev)
            if not rr.get("ok"):
                print(json.dumps({"erreur": f"evenement refuse: {rr}"}))
                raise SystemExit(4)
            evenements.append({"id": sid, "evenement": ev})
for idx in (len(crees) - 1, 0):
    sid = crees[idx]["id"]
    rf = st.fermer(sid)
    if not rf.get("ok"):
        print(json.dumps({"erreur": f"fermeture refusee: {rf}"}))
        raise SystemExit(5)
    fermes.append(sid)
print(json.dumps({"ident": ident, "crees": crees, "evenements": evenements,
                  "fermes": fermes}, ensure_ascii=False))
"""

WORKER_TIENT = r"""
import fcntl, os, pathlib, sys, time
verrou = pathlib.Path(sys.argv[1])
pret = pathlib.Path(sys.argv[2])
liberer = pathlib.Path(sys.argv[3])
fd = os.open(verrou, os.O_CREAT | os.O_RDWR, 0o600)
try:
    os.fchmod(fd, 0o600)
    fcntl.flock(fd, fcntl.LOCK_EX)
    pret.write_text("pret", encoding="utf-8")
    limite = time.monotonic() + 8.0
    while not liberer.exists():
        if time.monotonic() > limite:
            raise SystemExit(4)
        time.sleep(0.005)
finally:
    try:
        fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)
"""

WORKER_ATTENTE = r"""
import json, pathlib, sys
racine, chemin_s, marqueur_s = sys.argv[1:4]
sys.path.insert(0, racine)
from tools.interactions.sessions import SessionStore
chemin = pathlib.Path(chemin_s)
pathlib.Path(marqueur_s).write_text("pret", encoding="utf-8")
st = SessionStore(chemin=chemin)
r = st.creer("interaction", permissions=["lire"])
print(json.dumps(r, ensure_ascii=False))
raise SystemExit(0 if r.get("ok") else 3)
"""


def _env_propre() -> dict:
    import os
    env = dict(os.environ)
    for cle in ("DRAVE_SOCLE", "DRAVE_SESSIONS", "DRAVE_API_TOKEN"):
        env.pop(cle, None)
    return env


def _attendre_fichier(chemin: pathlib.Path, delai_s: float = 5.0) -> bool:
    fin = time.monotonic() + delai_s
    while time.monotonic() < fin:
        if chemin.exists():
            return True
        time.sleep(0.005)
    return False


class TestSessionsVerrouProcessus(unittest.TestCase):
    def test_creations_evenements_fermetures_multi_processus(self):
        with tempfile.TemporaryDirectory(prefix="drave_verrou_sess_") as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "sessions.json"
            verrou = dossier / "sessions.json.lock"
            depart = dossier / "depart.flag"
            procs = [
                subprocess.Popen(
                    [sys.executable, "-c", WORKER_CONCURRENCE, str(RACINE),
                     str(chemin), str(ident), str(depart)],
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                    cwd=str(RACINE), env=_env_propre())
                for ident in range(3)
            ]
            try:
                depart.write_text("go", encoding="utf-8")
                sorties = []
                for proc in procs:
                    out, err = proc.communicate(timeout=15)
                    sorties.append((proc.returncode, out, err))
            finally:
                for proc in procs:
                    if proc.poll() is None:
                        proc.kill()
                        proc.communicate()

            for rc, out, err in sorties:
                self.assertEqual(rc, 0, f"code de retour {rc} ; stdout={out!r} stderr={err!r}")
                self.assertNotIn("Traceback", err)
                self.assertTrue(out.strip(), "sortie JSON du sous-processus attendue")
                try:
                    json.loads(out)
                except json.JSONDecodeError as exc:
                    self.fail(f"sortie non JSON : {exc} ; {out[:300]!r}")

            lots = [json.loads(out) for _, out, _ in sorties]
            crees = [c for lot in lots for c in lot["crees"]]
            fermes = {sid for lot in lots for sid in lot["fermes"]}
            evenements_attendus: dict[str, list[dict]] = {}
            for lot in lots:
                for e in lot["evenements"]:
                    evenements_attendus.setdefault(e["id"], []).append(e["evenement"])

            self.assertEqual(len(crees), 12)
            ids_crees = [c["id"] for c in crees]
            self.assertEqual(len(set(ids_crees)), 12, "identifiants dupliqués entre processus")
            self.assertEqual(len(fermes), 6)
            attendus = {c["id"] for c in crees} - fermes
            self.assertEqual(len(attendus), 6)
            self.assertEqual(len(evenements_attendus), 6,
                             "les 6 sessions d'interaction créées ont reçu des événements")
            self.assertTrue(all(len(v) == 2 for v in evenements_attendus.values()))

            # Fichier : JSON sain, 0600, aucun .tmp.*, verrou 0600.
            self.assertTrue(chemin.exists())
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
            self.assertTrue(verrou.exists(), "verrou sessions.json.lock attendu")
            self.assertEqual(stat.S_IMODE(verrou.stat().st_mode), 0o600)
            temporaires = sorted(p.name for p in dossier.iterdir() if ".tmp." in p.name)
            self.assertEqual(temporaires, [], f"fichiers temporaires résiduels : {temporaires}")
            data = json.loads(chemin.read_text(encoding="utf-8"))
            self.assertEqual(data.get("schema"), "drave.sessions")
            self.assertEqual(data.get("version"), 1)
            self.assertEqual(len(data["sessions"]), 6)
            self.assertEqual(data.get("seq"), 12)
            self.assertEqual({item["id"] for item in data["sessions"]}, attendus)

            # Relecture neuve : aucune perte silencieuse.
            store = SES.SessionStore(max_sessions=64, chemin=chemin)
            lister = store.lister()
            self.assertTrue(lister.get("ok"), lister)
            self.assertEqual(lister["n"], len(attendus))
            self.assertEqual({s["session_id"] for s in lister["sessions"]}, attendus)
            for sid in attendus:
                audit = store.audit(sid)
                self.assertTrue(audit.get("ok"), audit)
                if sid in evenements_attendus:
                    self.assertEqual(audit["resultat"]["evenements"],
                                     evenements_attendus[sid])
            for sid in fermes:
                r = store.audit(sid)
                self.assertFalse(r.get("ok"), r)
                self.assertEqual(r["refus"]["code"], "SESSION_INCONNUE")

    def test_processus_tient_le_verrou_puis_le_libere(self):
        with tempfile.TemporaryDirectory(prefix="drave_verrou_attente_") as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "sessions.json"
            verrou = dossier / "sessions.json.lock"
            pret = dossier / "pret.flag"
            liberer = dossier / "liberer.flag"
            marqueur = dossier / "attente.flag"
            holder = subprocess.Popen(
                [sys.executable, "-c", WORKER_TIENT, str(verrou), str(pret),
                 str(liberer)],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                cwd=str(RACINE), env=_env_propre())
            attente = None
            try:
                self.assertTrue(_attendre_fichier(pret),
                                "le processus détenteur n'a pas pris le verrou à temps")
                attente = subprocess.Popen(
                    [sys.executable, "-c", WORKER_ATTENTE, str(RACINE),
                     str(chemin), str(marqueur)],
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                    cwd=str(RACINE), env=_env_propre())
                self.assertTrue(_attendre_fichier(marqueur),
                                "le processus en attente n'a pas démarré sa tentative")
                time.sleep(0.3)
                self.assertIsNone(
                    attente.poll(),
                    "le processus en attente aurait dû rester bloqué sur le verrou")
                liberer.write_text("liberer", encoding="utf-8")
                out_a, err_a = attente.communicate(timeout=10)
                rc_a = attente.returncode
                out_h, err_h = holder.communicate(timeout=10)
                rc_h = holder.returncode
            finally:
                liberer.write_text("liberer", encoding="utf-8")
                for proc in (attente, holder):
                    if proc is not None and proc.poll() is None:
                        proc.kill()
                        proc.communicate()

            self.assertEqual(rc_h, 0, f"détenteur : stderr={err_h!r}")
            self.assertEqual(rc_a, 0, f"attente : stdout={out_a!r} stderr={err_a!r}")
            rep = json.loads(out_a)
            self.assertTrue(rep.get("ok"), rep)
            self.assertEqual(stat.S_IMODE(verrou.stat().st_mode), 0o600)
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
            temporaires = sorted(p.name for p in dossier.iterdir() if ".tmp." in p.name)
            self.assertEqual(temporaires, [])

            store = SES.SessionStore(chemin=chemin)
            self.assertEqual(store.lister()["n"], 1)

    def test_controles_negatifs_corrompu_et_verrou_impossible(self):
        S = SES

        with tempfile.TemporaryDirectory(prefix="drave_verrou_neg_") as d:
            dossier = pathlib.Path(d)

            # Snapshot corrompu à la construction : Refus nommé.
            corrompu = dossier / "corrompu.json"
            corrompu.write_text("{pas du json", encoding="utf-8")
            with self.assertRaises(Refus) as ctx:
                S.SessionStore(chemin=corrompu)
            self.assertEqual(ctx.exception.code, "SESSIONS_ILLISIBLE")

            # Corruption après ouverture : enveloppe de refus nommée, aucune exception.
            chemin = dossier / "sessions.json"
            st = S.SessionStore(chemin=chemin)
            self.assertTrue(st.creer("interaction")["ok"])
            chemin.write_text("{tronque", encoding="utf-8")
            for appel in (
                lambda: st.creer("interaction"),
                lambda: st.lister(),
                lambda: st.evenement("sess-1", {"type": "interruption"}),
            ):
                r = appel()
                self.assertIsInstance(r, dict)
                self.assertIs(r.get("ok"), False, r)
                self.assertEqual(r["refus"]["code"], "SESSIONS_ILLISIBLE", r)

            # Verrou non créable : le chemin `.lock` est un répertoire.
            chemin_bloque = dossier / "bloque.json"
            (dossier / "bloque.json.lock").mkdir()
            st_bloque = S.SessionStore(chemin=chemin_bloque)
            for r in (st_bloque.creer("interaction"), st_bloque.lister()):
                self.assertIsInstance(r, dict)
                self.assertIs(r.get("ok"), False, r)
                self.assertEqual(r["refus"]["code"], "SESSIONS_ILLISIBLE", r)


if __name__ == "__main__":
    unittest.main(verbosity=2)
