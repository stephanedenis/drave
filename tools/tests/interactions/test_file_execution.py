#!/usr/bin/env python3
"""test_file_execution.py — A305 : file d'exécution durable I12.

Couvre : validation/idempotence, réservation/traitement via le routeur unique, reprise bornée,
annulation, audit, persistance atomique 0600, corruption refusée, concurrence threads et
processus (soumissions simultanées sans perte).
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import tempfile
import threading
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.file_execution import FileExecution  # noqa: E402


class TestFileExecution(unittest.TestCase):
    def test_soumission_validation_et_idempotence(self):
        q = FileExecution(horloge=lambda: 1000.0)
        self.assertEqual(q.soumettre("", {})["refus"]["code"], "REQUETE_INVALIDE")
        self.assertEqual(q.soumettre("sante", [])["refus"]["code"], "PARAMS_INVALIDE")
        self.assertEqual(q.soumettre("sante", {"x": 10**5000})["refus"]["code"],
                         "PARAMS_INVALIDE")
        self.assertEqual(q.soumettre("sante", {}, max_tentatives=0)["refus"]["code"],
                         "PARAMS_INVALIDE")
        self.assertEqual(q.soumettre("sante", {}, idempotence="")["refus"]["code"],
                         "PARAMS_INVALIDE")
        r1 = q.soumettre("sante", {}, idempotence="k1")
        self.assertTrue(r1["ok"] and r1["deja"] is False)
        r2 = q.soumettre("sante", {}, idempotence="k1")
        self.assertTrue(r2["ok"] and r2["deja"] is True)
        self.assertEqual(r1["job"]["id"], r2["job"]["id"])
        r3 = q.soumettre("version", {}, priorite=5)
        self.assertEqual(q.lister()["n"], 2)
        self.assertEqual(q.lister()["jobs"][0]["id"], r3["job"]["id"])
        self.assertEqual(q.lister(etat="inconnu")["refus"]["code"], "PARAMS_INVALIDE")

    def test_execution_reprise_echec_annulation_et_audit(self):
        q = FileExecution(max_tentatives=2, horloge=lambda: 1000.0)
        j1 = q.soumettre("version", {})["job"]["id"]
        j2 = q.soumettre("commande.inconnue", {})["job"]["id"]
        j3 = q.soumettre("sante", {})["job"]["id"]
        self.assertTrue(q.annuler(j3)["ok"])
        self.assertEqual(q.annuler(j3)["refus"]["code"], "TRANSITION_INVALIDE")
        # j1 ok
        t1 = q.traiter_un("w1")
        self.assertTrue(t1["ok"])
        # j2 : refus métier -> échec enregistré et remis en attente (max 2)
        t2 = q.traiter_un("w1")
        self.assertTrue(t2["ok"])
        self.assertEqual(t2["job"]["etat"], "en_attente")
        self.assertEqual(t2["job"]["tentatives"], 1)
        self.assertEqual(t2["reponse"]["refus"]["code"], "COMMANDE_INCONNUE")
        # 2e tentative -> echec définitif
        t2b = q.traiter_un("w2")
        self.assertEqual(t2b["job"]["etat"], "echec")
        self.assertEqual(t2b["job"]["tentatives"], 2)
        self.assertIsNone(q.traiter_un("w2")["job"])
        self.assertEqual(q.terminer("job-999999", {}, ok=True)["refus"]["code"], "JOB_INCONNU")
        self.assertEqual(q.reserver("")["refus"]["code"], "PARAMS_INVALIDE")
        self.assertEqual(q.terminer(j1, {}, ok="oui")["refus"]["code"], "PARAMS_INVALIDE")
        self.assertGreaterEqual(q.audit()["n"], 6)

    def test_persistance_atomique_0600_et_corruption(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "file.json"
            q = FileExecution(chemin, horloge=lambda: 1000.0)
            jid = q.soumettre("sante", {}, idempotence="persist")["job"]["id"]
            self.assertEqual(chemin.stat().st_mode & 0o777, 0o600)
            self.assertEqual((pathlib.Path(str(chemin) + ".lock").stat().st_mode & 0o777), 0o600)
            self.assertEqual(list(pathlib.Path(d).glob("*.tmp.*")), [])
            q2 = FileExecution(chemin, horloge=lambda: 1001.0)
            self.assertEqual(q2.lister()["n"], 1)
            self.assertEqual(q2.soumettre("sante", {}, idempotence="persist")["job"]["id"], jid)
            q2.traiter_un("w")
            q3 = FileExecution(chemin, horloge=lambda: 1002.0)
            self.assertEqual(q3.lister(etat="termine")["n"], 1)
            # corruption
            chemin.write_text("{", encoding="utf-8")
            with self.assertRaises(Exception) as ctx:
                FileExecution(chemin)
            self.assertEqual(getattr(ctx.exception, "code", None), "FILE_ILLISIBLE")
            chemin.write_text(json.dumps({"schema": "drave.file_execution", "version": 1,
                                         "seq": 1, "jobs": [{"id": 3, "etat": "x"}],
                                         "audit": []}), encoding="utf-8")
            with self.assertRaises(Exception) as ctx2:
                FileExecution(chemin)
            self.assertEqual(getattr(ctx2.exception, "code", None), "FILE_ILLISIBLE")

    def test_concurrence_threads_et_processus(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "file.json"
            FileExecution(chemin)
            erreurs: list[str] = []

            def _thread(n: int) -> None:
                try:
                    q = FileExecution(chemin)
                    for i in range(10):
                        r = q.soumettre("sante", {}, idempotence=f"t{n}-{i}")
                        if not r["ok"]:
                            erreurs.append(str(r))
                except Exception as exc:  # noqa: BLE001
                    erreurs.append(repr(exc))

            fils = [threading.Thread(target=_thread, args=(n,)) for n in range(4)]
            for f in fils:
                f.start()
            for f in fils:
                f.join(timeout=15)
            self.assertEqual(erreurs, [])
            self.assertEqual(FileExecution(chemin).lister()["n"], 40)
            # 2 processus réels
            code = (
                "import sys;sys.path.insert(0,%r);"
                "from tools.interactions.file_execution import FileExecution;"
                "q=FileExecution(%r);"
                "print(sum(1 for i in range(15) if q.soumettre('sante', {}, "
                "idempotence=%r + '-' + str(i))['ok']))"
            )
            procs = []
            for pid in ("a", "b"):
                script = code % (str(RACINE), str(chemin), pid)
                procs.append(subprocess.Popen([sys.executable, "-c", script],
                                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                              text=True))
            for p in procs:
                out, err = p.communicate(timeout=20)
                self.assertEqual(p.returncode, 0, err)
                self.assertEqual(out.strip(), "15")
            qfinal = FileExecution(chemin)
            self.assertEqual(qfinal.lister()["n"], 70)
            self.assertEqual(chemin.stat().st_mode & 0o777, 0o600)
            self.assertEqual(list(pathlib.Path(d).glob("*.tmp.*")), [])
            # un second processus qui exécute 10 jobs
            qfinal2 = FileExecution(chemin)
            for _ in range(10):
                t = qfinal2.traiter_un("w")
                self.assertTrue(t["ok"])
                self.assertIsNotNone(t["job"])
            self.assertEqual(FileExecution(chemin).lister(etat="termine")["n"], 10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
