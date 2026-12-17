#!/usr/bin/env python3
"""test_file_execution.py — A305 : file d'exécution durable I12.

Couvre : validation/idempotence, réservation/traitement via le routeur unique, reprise bornée,
annulation, audit, persistance atomique 0600, corruption refusée, concurrence threads et
processus (soumissions simultanées sans perte), bail de worker et libération des `en_cours`
expirés.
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


class TestBailWorker(unittest.TestCase):
    def _q(self, **kw):
        horloge = kw.pop("horloge", None)
        return FileExecution(horloge=horloge or (lambda: 1000.0), **kw)

    def test_bail_expire_reprise_puis_echec_borne(self):
        t = {"t": 1000.0}
        q = FileExecution(max_tentatives=2, horloge=lambda: t["t"], bail_s=30.0)
        jid = q.soumettre("sante", {})["job"]["id"]
        rA = q.reserver("A", bail_s=10.0)
        self.assertTrue(rA["ok"])
        self.assertEqual(rA["job"]["etat"], "en_cours")
        self.assertEqual(rA["job"]["worker"], "A")
        self.assertEqual(rA["job"]["tentatives"], 1)
        self.assertEqual(rA["job"]["bail_echeance"], 1010.0)
        # avant expiration : B ne prend pas le job en cours
        t["t"] = 1004.0
        self.assertIsNone(q.reserver("B", bail_s=10.0)["job"])
        self.assertEqual(q.lister(etat="en_cours")["jobs"][0]["worker"], "A")
        self.assertEqual(q.liberer_expires()["expires"], 0)
        # borne stricte : à l'échéance exacte, pas encore expiré
        t["t"] = 1010.0
        self.assertEqual(q.liberer_expires()["expires"], 0)
        self.assertEqual(q.lister(etat="en_cours")["n"], 1)
        # après expiration : reprise en en_attente, worker libéré, tentatives conservées
        t["t"] = 1010.5
        lib = q.liberer_expires()
        self.assertTrue(lib["ok"])
        self.assertEqual(lib["expires"], 1)
        self.assertEqual(lib["repris"], 1)
        self.assertEqual(lib["echecs"], 0)
        self.assertEqual(lib["jobs"][0]["id"], jid)
        self.assertEqual(lib["jobs"][0]["etat"], "en_attente")
        self.assertIsNone(lib["jobs"][0]["worker"])
        self.assertIsNone(lib["jobs"][0]["bail_echeance"])
        self.assertEqual(lib["jobs"][0]["tentatives"], 1)
        evts = [e for e in q.audit()["audit"] if e.get("evenement") == "bail_expire"]
        self.assertEqual(len(evts), 1)
        self.assertEqual(evts[0]["job_id"], jid)
        self.assertEqual(evts[0]["worker"], "A")
        # B reprend : tentative 2, nouveau bail
        rB = q.reserver("B", bail_s=20.0)
        self.assertEqual(rB["job"]["id"], jid)
        self.assertEqual(rB["job"]["worker"], "B")
        self.assertEqual(rB["job"]["tentatives"], 2)
        self.assertEqual(rB["job"]["bail_echeance"], 1030.5)
        self.assertEqual(rB["bail_liberes"], 0)
        # 2e expiration : tentatives == max_tentatives -> echec définitif, plus repris
        t["t"] = 1100.0
        lib2 = q.liberer_expires()
        self.assertEqual(lib2["expires"], 1)
        self.assertEqual(lib2["repris"], 0)
        self.assertEqual(lib2["echecs"], 1)
        self.assertEqual(lib2["jobs_echec"][0]["etat"], "echec")
        self.assertEqual(lib2["jobs_echec"][0]["tentatives"], 2)
        self.assertIsNone(q.reserver("C", bail_s=10.0)["job"])
        self.assertEqual(q.liberer_expires()["expires"], 0)
        self.assertEqual(q.lister(etat="echec")["n"], 1)

    def test_bail_long_non_expire_et_reprise_automatique(self):
        t = {"t": 500.0}
        q = FileExecution(max_tentatives=3, horloge=lambda: t["t"], bail_s=100.0)
        j1 = q.soumettre("sante", {})["job"]["id"]
        j2 = q.soumettre("version", {})["job"]["id"]
        r1 = q.reserver("A", bail_s=100.0)
        self.assertEqual(r1["job"]["id"], j1)
        self.assertEqual(r1["job"]["bail_echeance"], 600.0)
        # bail long non expiré : un autre worker prend le job suivant sans voler j1
        t["t"] = 550.0
        r2 = q.reserver("B")
        self.assertEqual(r2["job"]["id"], j2)
        self.assertEqual(r2["job"]["bail_echeance"], 650.0)  # défaut self.bail_s
        self.assertEqual(r2["bail_liberes"], 0)
        self.assertEqual(q.lister(etat="en_cours")["n"], 2)
        # expiration de j1 seulement via reserver automatique
        t["t"] = 601.0
        r3 = q.reserver("C", bail_s=10.0)
        self.assertEqual(r3["bail_liberes"], 1)
        self.assertEqual(r3["job"]["id"], j1)
        self.assertEqual(r3["job"]["tentatives"], 2)
        self.assertEqual(r3["job"]["worker"], "C")
        # j2 (bail 650) reste à B
        en_cours = {j["id"]: j for j in q.lister(etat="en_cours")["jobs"]}
        self.assertEqual(en_cours[j2]["worker"], "B")
        self.assertEqual(en_cours[j2]["tentatives"], 1)
        # traiter_un appelle aussi la libération automatique : on expire j1 via terminer ok
        t["t"] = 700.0
        self.assertTrue(q.terminer(j1, {"ok": True}, ok=True)["ok"])
        # j2 expiré -> traiter_un("D") le reprend et l'exécute
        res = q.traiter_un("D", bail_s=5.0)
        self.assertTrue(res["ok"])
        self.assertEqual(res["job"]["id"], j2)
        self.assertEqual(res["job"]["tentatives"], 2)
        self.assertEqual(res["job"]["etat"], "termine")
        self.assertIsNone(res["job"]["bail_echeance"])

    def test_persistance_bail_et_compatibilite_ancien_snapshot(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "file.json"
            q = FileExecution(chemin, horloge=lambda: 1000.0, bail_s=25.0)
            jid = q.soumettre("sante", {})["job"]["id"]
            r = q.reserver("A", bail_s=15.0)
            self.assertEqual(r["job"]["bail_echeance"], 1015.0)
            data = json.loads(chemin.read_text(encoding="utf-8"))
            self.assertEqual(data["jobs"][0]["bail_echeance"], 1015.0)
            # relecture : le bail persiste
            q2 = FileExecution(chemin, horloge=lambda: 1016.0, bail_s=25.0)
            job2 = q2.lister()["jobs"][0]
            self.assertEqual(job2["etat"], "en_cours")
            self.assertEqual(job2["worker"], "A")
            self.assertEqual(job2["bail_echeance"], 1015.0)
            lib = q2.liberer_expires()
            self.assertEqual(lib["expires"], 1)
            self.assertEqual(lib["repris"], 1)
            # état repris persisté
            q3 = FileExecution(chemin, horloge=lambda: 1017.0)
            j3 = q3.lister()["jobs"][0]
            self.assertEqual(j3["id"], jid)
            self.assertEqual(j3["etat"], "en_attente")
            self.assertIsNone(j3["worker"])
            self.assertIsNone(j3["bail_echeance"])
            self.assertEqual(j3["tentatives"], 1)
            # ancien snapshot sans champ bail : en_cours jamais expiré
            ancien = {"schema": "drave.file_execution", "version": 1, "seq": 1,
                      "audit": [],
                      "jobs": [{"id": "job-000001", "commande": "sante", "params": {},
                                "priorite": 0, "idempotence": None, "max_tentatives": 3,
                                "etat": "en_cours", "tentatives": 1, "cree": 10.0,
                                "maj": 10.0, "worker": "A", "resultat": None,
                                "erreur": None}]}
            chemin.write_text(json.dumps(ancien), encoding="utf-8")
            q4 = FileExecution(chemin, horloge=lambda: 10**9)
            self.assertEqual(q4.liberer_expires()["expires"], 0)
            self.assertIsNone(q4.reserver("B", bail_s=10.0)["job"])
            self.assertEqual(q4.lister(etat="en_cours")["jobs"][0]["worker"], "A")

    def test_bail_s_validation(self):
        for mauvais in (0, -1, 0.0, -0.5, True, False, "10", None, float("nan"),
                        float("inf"), float("-inf")):
            with self.assertRaises(Exception) as ctx:
                FileExecution(bail_s=mauvais)
            self.assertEqual(getattr(ctx.exception, "code", None), "CONFIG_INVALIDE", mauvais)
        q = FileExecution(horloge=lambda: 1000.0, bail_s=30.0)
        jid = q.soumettre("sante", {})["job"]["id"]
        for mauvais in (0, -1, 0.0, -0.5, True, "10", float("nan"), float("inf")):
            r = q.reserver("A", bail_s=mauvais)
            self.assertFalse(r["ok"])
            self.assertEqual(r["refus"]["code"], "PARAMS_INVALIDE", mauvais)
            t = q.traiter_un("A", bail_s=mauvais)
            self.assertEqual(t["refus"]["code"], "PARAMS_INVALIDE", mauvais)
        # aucun effet de bord : le job est resté en attente, intact
        job = q.lister()["jobs"][0]
        self.assertEqual(job["id"], jid)
        self.assertEqual(job["etat"], "en_attente")
        self.assertEqual(job["tentatives"], 0)
        self.assertIsNone(job["bail_echeance"])
        # bail flottant valide accepté
        r = q.reserver("A", bail_s=0.5)
        self.assertTrue(r["ok"])
        self.assertEqual(r["job"]["bail_echeance"], 1000.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
