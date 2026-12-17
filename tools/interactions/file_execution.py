#!/usr/bin/env python3
"""file_execution.py — I12 : file d'exécution durable (jobs JSON atomiques, verrou processus).

Une file de commandes du routeur `commandes.executer` : soumission idempotente, réservation
par un worker, exécution, succès/échec avec reprises bornées, annulation, audit et reprise
après redémarrage. Le fichier JSON est atomique (tmp+fsync+replace, mode 0600) et protégé
entre processus par `fcntl.flock` sur `<fichier>.lock` (0600). Aucune logique métier : le
worker appelle le routeur unique, la file ne fait que du stockage/ordonnancement.

Usage :
  python3 -m tools.interactions.file_execution --porte
"""
from __future__ import annotations

import argparse
import copy
import fcntl
import json
import math
import os
import pathlib
import sys
import threading
import time
from contextlib import contextmanager
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus  # noqa: E402

SCHEMA = "drave.file_execution"
CLES_FICHIER = {"schema", "version", "seq", "jobs", "audit"}
ETATS = ("en_attente", "en_cours", "termine", "echec", "annule")


def _court(valeur: Any, limite: int = 80) -> str:
    try:
        texte = repr(valeur)
    except Exception:  # noqa: BLE001
        return f"<{type(valeur).__name__}>"
    return texte if len(texte) <= limite else texte[:limite - 3] + "..."


def _json_sur(valeur: Any, code: str, message: str) -> None:
    try:
        json.dumps(valeur, ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError, OverflowError) as exc:
        raise Refus(code, message) from exc


@contextmanager
def _verrou_processus(chemin: pathlib.Path | None):
    if chemin is None:
        yield
        return
    verrou = chemin.with_name(chemin.name + ".lock")
    try:
        chemin.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(verrou, os.O_CREAT | os.O_RDWR, 0o600)
    except OSError as exc:
        raise Refus("FILE_ECRITURE", f"verrou de file impossible : {exc}") from exc
    try:
        try:
            os.fchmod(fd, 0o600)
        except OSError:
            pass
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)


class FileExecution:
    """File d'exécution durable, sûre entre threads et processus."""

    def __init__(self, chemin: pathlib.Path | str | None = None,
                 horloge: Callable[[], float] | None = None,
                 max_tentatives: int = 3, bail_s: float = 300.0) -> None:
        if not isinstance(max_tentatives, int) or isinstance(max_tentatives, bool) or max_tentatives < 1:
            raise Refus("CONFIG_INVALIDE", "max_tentatives doit être un entier >= 1")
        self._verifier_bail(bail_s, "CONFIG_INVALIDE")
        self.chemin = pathlib.Path(chemin) if chemin else None
        self.horloge = horloge or time.time
        self.max_tentatives = max_tentatives
        self.bail_s = float(bail_s)
        self._verrou = threading.RLock()
        self._seq = 0
        self._jobs: dict[str, dict] = {}
        self._audit: list[dict] = []
        self._charger()

    # -- persistance -------------------------------------------------------
    def _charger(self) -> None:
        if self.chemin is None or not self.chemin.exists():
            return
        try:
            data = json.loads(self.chemin.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            raise Refus("FILE_ILLISIBLE", f"fichier de file illisible : {exc}") from exc
        if (not isinstance(data, dict) or data.get("schema") != SCHEMA
                or data.get("version") != 1 or not isinstance(data.get("jobs"), list)
                or not isinstance(data.get("audit"), list)):
            raise Refus("FILE_ILLISIBLE", "snapshot de file invalide")
        try:
            seq = data.get("seq", 0)
            if not isinstance(seq, int) or isinstance(seq, bool) or seq < 0:
                raise ValueError("seq invalide")
            self._seq = seq
            jobs: dict[str, dict] = {}
            for item in data["jobs"]:
                if not isinstance(item, dict) or not isinstance(item.get("id"), str):
                    raise ValueError("job invalide")
                if item.get("etat") not in ETATS:
                    raise ValueError("état de job invalide")
                jobs[item["id"]] = item
            self._jobs = jobs
            self._audit = list(data["audit"])
        except (TypeError, ValueError) as exc:
            self._jobs.clear()
            self._audit.clear()
            raise Refus("FILE_ILLISIBLE", f"file invalide : {exc}") from exc

    def _serialiser(self) -> dict:
        return {"schema": SCHEMA, "version": 1, "seq": self._seq,
                "jobs": [self._jobs[k] for k in sorted(self._jobs)],
                "audit": list(self._audit)}

    def _recharger_si_fichier(self) -> None:
        if self.chemin is not None and self.chemin.exists():
            self._jobs.clear()
            self._audit.clear()
            self._seq = 0
            self._charger()

    def _sauver(self) -> None:
        if self.chemin is None:
            return
        try:
            texte = json.dumps(self._serialiser(), ensure_ascii=False, sort_keys=True,
                               separators=(",", ":"), allow_nan=False) + "\n"
            self.chemin.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.chemin.with_name(self.chemin.name + f".tmp.{os.getpid()}")
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(texte)
                f.flush()
                os.fsync(f.fileno())
            os.chmod(tmp, 0o600)
            os.replace(tmp, self.chemin)
        except Refus:
            raise
        except (OSError, TypeError, ValueError, OverflowError) as exc:
            raise Refus("FILE_ECRITURE", f"écriture de la file impossible : {exc}") from exc

    def _mut_verrouille(self, fn: Callable[[], dict]) -> dict:
        with self._verrou, _verrou_processus(self.chemin):
            self._recharger_si_fichier()
            return fn()

    def _env(self, operation: str, ok: bool, **champs: Any) -> dict:
        out = {"schema": "drave.file_execution", "version": 1, "operation": operation,
               "ok": bool(ok), "refus": None, "trace": [], "cout": {}}
        out.update(champs)
        return out

    def _refus(self, operation: str, code: str, message: str) -> dict:
        return self._env(operation, False, refus={"code": code, "message": message})

    def _auditer(self, evenement: dict) -> None:
        self._audit.append(dict(evenement))

    @staticmethod
    def _verifier_bail(bail_s: Any, code: str = "PARAMS_INVALIDE") -> float:
        """Valide une durée de bail : entier/flottant fini strictement positif."""
        if (not isinstance(bail_s, (int, float)) or isinstance(bail_s, bool)
                or not math.isfinite(float(bail_s)) or float(bail_s) <= 0):
            raise Refus(code, f"bail_s : nombre fini > 0 attendu ({_court(bail_s)})")
        return float(bail_s)

    def _liberer_expires_verrouille(self, maintenant: float) -> dict:
        """Reprend les `en_cours` dont le bail est expiré (bail absent/None = jamais expiré).

        Un job `en_cours` sans bail (ancien snapshot) ou avec bail futur n'est jamais volé.
        Retourne les compteurs et la liste des jobs repris ; aucun I/O (l'appelant sauve).
        """
        repris: list[dict] = []
        echecs: list[dict] = []
        for jid in sorted(self._jobs):
            job = self._jobs[jid]
            if job.get("etat") != "en_cours":
                continue
            echeance = job.get("bail_echeance")
            if echeance is None:
                continue
            if not isinstance(echeance, (int, float)) or isinstance(echeance, bool):
                continue
            if not float(echeance) < maintenant:
                continue
            ex_worker = job.get("worker")
            job["bail_echeance"] = None
            job["maj"] = maintenant
            if job["tentatives"] < job["max_tentatives"]:
                job["etat"] = "en_attente"
                job["worker"] = None
                self._auditer({"evenement": "bail_expire", "job_id": job["id"],
                               "worker": ex_worker, "etat": "en_attente",
                               "tentatives": job["tentatives"], "date": maintenant})
                repris.append(copy.deepcopy(job))
            else:
                job["etat"] = "echec"
                job["worker"] = None
                job["erreur"] = {"message": "bail expiré, tentatives épuisées"}
                self._auditer({"evenement": "bail_expire", "job_id": job["id"],
                               "worker": ex_worker, "etat": "echec",
                               "tentatives": job["tentatives"], "date": maintenant})
                echecs.append(copy.deepcopy(job))
        return {"expires": len(repris) + len(echecs), "repris": len(repris),
                "echecs": len(echecs), "jobs": repris, "jobs_echec": echecs}

    # -- opérations --------------------------------------------------------
    def soumettre(self, commande: Any, params: Any = None, priorite: int = 0,
                  max_tentatives: int | None = None, idempotence: str | None = None) -> dict:
        try:
            if not isinstance(commande, str) or not commande:
                raise Refus("REQUETE_INVALIDE", "commande : chaîne non vide attendue")
            if params is None:
                params = {}
            if not isinstance(params, dict):
                raise Refus("PARAMS_INVALIDE", "params : objet attendu")
            _json_sur(params, "PARAMS_INVALIDE", "params non sérialisables JSON")
            if not isinstance(priorite, int) or isinstance(priorite, bool):
                raise Refus("PARAMS_INVALIDE", "priorite : entier attendu")
            if max_tentatives is None:
                max_tentatives = self.max_tentatives
            if (not isinstance(max_tentatives, int) or isinstance(max_tentatives, bool)
                    or max_tentatives < 1 or max_tentatives > 100):
                raise Refus("PARAMS_INVALIDE", "max_tentatives : entier 1..100 attendu")
            if idempotence is not None and (not isinstance(idempotence, str) or not idempotence):
                raise Refus("PARAMS_INVALIDE", "idempotence : chaîne non vide ou null")

            def _faire() -> dict:
                if idempotence is not None:
                    for job in self._jobs.values():
                        if job.get("idempotence") == idempotence:
                            return self._env("soumettre", True, job=copy.deepcopy(job),
                                             deja=True,
                                             trace=[{"etape": "soumettre", "deja": True}])
                self._seq += 1
                jid = f"job-{self._seq:06d}"
                maintenant = float(self.horloge())
                job = {"id": jid, "commande": commande, "params": copy.deepcopy(params),
                       "priorite": priorite, "idempotence": idempotence,
                       "max_tentatives": max_tentatives, "etat": "en_attente",
                       "tentatives": 0, "cree": maintenant, "maj": maintenant,
                       "worker": None, "bail_echeance": None, "resultat": None,
                       "erreur": None}
                self._jobs[jid] = job
                self._auditer({"evenement": "soumission", "job_id": jid, "date": maintenant})
                self._sauver()
                return self._env("soumettre", True, job=copy.deepcopy(job), deja=False,
                                 trace=[{"etape": "soumettre", "job_id": jid}])

            return self._mut_verrouille(_faire)
        except Refus as exc:
            return self._refus("soumettre", exc.code, exc.message)

    def lister(self, etat: str | None = None) -> dict:
        try:
            if etat is not None and etat not in ETATS:
                raise Refus("PARAMS_INVALIDE", f"état inconnu : {_court(etat)}")
            with self._verrou:
                if self.chemin is not None:
                    with _verrou_processus(self.chemin):
                        self._recharger_si_fichier()
                jobs = [copy.deepcopy(j) for j in self._jobs.values()
                        if etat is None or j["etat"] == etat]
                jobs.sort(key=lambda j: (-j["priorite"], j["id"]))
                return self._env("lister", True, jobs=jobs, n=len(jobs))
        except Refus as exc:
            return self._refus("lister", exc.code, exc.message)

    def liberer_expires(self) -> dict:
        """Reprend sous verrou les jobs `en_cours` dont le bail est expiré."""
        try:
            def _faire() -> dict:
                maintenant = float(self.horloge())
                res = self._liberer_expires_verrouille(maintenant)
                if res["expires"]:
                    self._sauver()
                return self._env("liberer_expires", True,
                                 expires=res["expires"], repris=res["repris"],
                                 echecs=res["echecs"], jobs=res["jobs"],
                                 jobs_echec=res["jobs_echec"],
                                 trace=[{"etape": "liberer_expires",
                                         "expires": res["expires"]}])

            return self._mut_verrouille(_faire)
        except Refus as exc:
            return self._refus("liberer_expires", exc.code, exc.message)

    def reserver(self, worker: str = "worker", bail_s: float | None = None) -> dict:
        try:
            if not isinstance(worker, str) or not worker:
                raise Refus("PARAMS_INVALIDE", "worker : chaîne non vide attendue")
            if bail_s is None:
                bail_s = self.bail_s
            bail_s = self._verifier_bail(bail_s)

            def _faire() -> dict:
                maintenant = float(self.horloge())
                liberes = self._liberer_expires_verrouille(maintenant)
                candidats = [j for j in self._jobs.values()
                             if j["etat"] == "en_attente"
                             and j["tentatives"] < j["max_tentatives"]]
                if not candidats:
                    if liberes["expires"]:
                        self._sauver()
                    return self._env("reserver", True, job=None,
                                     bail_liberes=liberes["expires"],
                                     trace=[{"etape": "reserver", "job": None,
                                             "bail_liberes": liberes["expires"]}])
                job = sorted(candidats, key=lambda j: (-j["priorite"], j["id"]))[0]
                job["etat"] = "en_cours"
                job["tentatives"] += 1
                job["worker"] = worker
                job["maj"] = maintenant
                job["bail_echeance"] = maintenant + bail_s
                self._auditer({"evenement": "reservation", "job_id": job["id"],
                               "worker": worker, "bail_echeance": job["bail_echeance"],
                               "date": maintenant})
                self._sauver()
                return self._env("reserver", True, job=copy.deepcopy(job),
                                 bail_liberes=liberes["expires"],
                                 trace=[{"etape": "reserver", "job_id": job["id"],
                                         "bail_liberes": liberes["expires"]}])

            return self._mut_verrouille(_faire)
        except Refus as exc:
            return self._refus("reserver", exc.code, exc.message)

    def terminer(self, job_id: Any, resultat: Any, ok: bool = True) -> dict:
        try:
            if not isinstance(job_id, str) or not job_id:
                raise Refus("JOB_INCONNU", "job_id non textuel")
            if type(ok) is not bool:
                raise Refus("PARAMS_INVALIDE", "ok : booléen attendu")
            _json_sur(resultat, "PARAMS_INVALIDE", "résultat non sérialisable JSON")

            def _faire() -> dict:
                job = self._jobs.get(job_id)
                if job is None:
                    raise Refus("JOB_INCONNU", f"job inconnu : {_court(job_id)}")
                if job["etat"] != "en_cours":
                    raise Refus("TRANSITION_INVALIDE",
                                f"job {job_id} n'est pas en cours ({job['etat']})")
                maintenant = float(self.horloge())
                job["resultat"] = copy.deepcopy(resultat)
                job["maj"] = maintenant
                job["bail_echeance"] = None
                if ok:
                    job["etat"] = "termine"
                    job["erreur"] = None
                else:
                    job["erreur"] = {"message": "échec d'exécution"}
                    if job["tentatives"] < job["max_tentatives"]:
                        job["etat"] = "en_attente"
                        job["worker"] = None
                    else:
                        job["etat"] = "echec"
                self._auditer({"evenement": "fin", "job_id": job_id, "ok": ok,
                               "etat": job["etat"], "date": maintenant})
                self._sauver()
                return self._env("terminer", True, job=copy.deepcopy(job),
                                 trace=[{"etape": "terminer", "job_id": job_id,
                                         "etat": job["etat"]}])

            return self._mut_verrouille(_faire)
        except Refus as exc:
            return self._refus("terminer", exc.code, exc.message)

    def annuler(self, job_id: Any) -> dict:
        try:
            if not isinstance(job_id, str) or not job_id:
                raise Refus("JOB_INCONNU", "job_id non textuel")

            def _faire() -> dict:
                job = self._jobs.get(job_id)
                if job is None:
                    raise Refus("JOB_INCONNU", f"job inconnu : {_court(job_id)}")
                if job["etat"] != "en_attente":
                    raise Refus("TRANSITION_INVALIDE",
                                f"job {job_id} non annulable ({job['etat']})")
                maintenant = float(self.horloge())
                job["etat"] = "annule"
                job["maj"] = maintenant
                self._auditer({"evenement": "annulation", "job_id": job_id,
                               "date": maintenant})
                self._sauver()
                return self._env("annuler", True, job=copy.deepcopy(job),
                                 trace=[{"etape": "annuler", "job_id": job_id}])

            return self._mut_verrouille(_faire)
        except Refus as exc:
            return self._refus("annuler", exc.code, exc.message)

    def traiter_un(self, worker: str = "worker", bail_s: float | None = None) -> dict:
        """Réserve un job, l'exécute via le routeur unique, enregistre le résultat/la reprise."""
        r = self.reserver(worker, bail_s=bail_s)
        if not r.get("ok"):
            return r
        job = r.get("job")
        if job is None:
            return self._env("traiter", True, job=None, reponse=None,
                             trace=[{"etape": "traiter", "job": None}])
        from tools.interfaces import commandes as C  # import paresseux (évite un cycle)
        requete = {"schema": "drave.commande", "version": 1,
                   "commande": job["commande"], "params": job["params"]}
        try:
            reponse = C.executer(requete)
        except Exception as exc:  # noqa: BLE001 — la file enregistre l'échec, ne crashe pas
            reponse = {"schema": "drave.reponse", "version": 1,
                       "commande": job["commande"], "statut": "erreur",
                       "resultat": None, "rsn": None,
                       "refus": {"code": "ERREUR_INTERNE",
                                 "message": f"{type(exc).__name__}: {exc}"},
                       "trace": [], "cout": {}}
        ok = reponse.get("statut") == "ok"
        fin = self.terminer(job["id"], reponse, ok=ok)
        if not fin.get("ok"):
            return fin
        return self._env("traiter", True, job=fin.get("job"), reponse=reponse,
                         trace=[{"etape": "traiter", "job_id": job["id"], "ok": ok}])

    def audit(self) -> dict:
        with self._verrou:
            if self.chemin is not None:
                with _verrou_processus(self.chemin):
                    self._recharger_si_fichier()
            return self._env("audit", True, audit=copy.deepcopy(self._audit),
                             n=len(self._audit))


def porte() -> int:
    erreurs: list[str] = []
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        chemin = pathlib.Path(d) / "file.json"
        q = FileExecution(chemin, max_tentatives=2, horloge=lambda: 1000.0)
        r = q.soumettre("sante", {}, idempotence="s-1")
        if not (r["ok"] and not r["deja"]):
            erreurs.append(f"soumission : {r}")
        r2 = q.soumettre("sante", {}, idempotence="s-1")
        if not (r2["ok"] and r2["deja"]):
            erreurs.append(f"idempotence : {r2}")
        t = q.traiter_un("w1")
        if not (t["ok"] and t["job"] and t["job"]["etat"] == "termine"):
            erreurs.append(f"traitement : {t}")
        q2 = FileExecution(chemin, max_tentatives=2, horloge=lambda: 1001.0)
        if q2.lister()["n"] != 1:
            erreurs.append("persistance : job absent après relecture")
        if chemin.stat().st_mode & 0o777 != 0o600:
            erreurs.append("mode du fichier != 0600")
        # bail : un en_cours expiré est repris, un bail futur n'est pas volé
        t_clock = {"t": 2000.0}
        qb = FileExecution(pathlib.Path(d) / "bail.json", max_tentatives=2,
                           horloge=lambda: t_clock["t"], bail_s=10.0)
        jb = qb.soumettre("sante", {})["job"]["id"]
        rb = qb.reserver("w1", bail_s=5.0)
        if not (rb["ok"] and rb["job"] and rb["job"]["bail_echeance"] == 2005.0):
            erreurs.append(f"bail réservation : {rb}")
        t_clock["t"] = 2004.0
        if qb.liberer_expires()["expires"] != 0:
            erreurs.append("bail futur volé")
        t_clock["t"] = 2006.0
        lb = qb.liberer_expires()
        if not (lb["ok"] and lb["expires"] == 1 and lb["repris"] == 1):
            erreurs.append(f"bail expiré non repris : {lb}")
        if qb.reserver("w1", bail_s=-1)["refus"]["code"] != "PARAMS_INVALIDE":
            erreurs.append("bail_s invalide accepté")
        if erreurs:
            for e in erreurs:
                print(f"  ❌ {e}")
            return 1
    print("  ✅ porte file d'exécution verte : soumission idempotente, traitement, reprise, "
          "bail/expiration, 0600")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    print("usage : --porte")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
