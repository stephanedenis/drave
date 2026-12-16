#!/usr/bin/env python3
"""test_cli_serveur.py — A223 : démarrage réel du serveur par la CLI `serve`.

Tests de bout en bout en sous-processus (`python3 -m tools.interfaces.console serve
--hote 127.0.0.1 --port 0`) avec un environnement minimal (aucune variable `DRAVE_*`
héritée), port éphémère lu sur stdout et fichiers temporaires `DRAVE_SOCLE` /
`DRAVE_SESSIONS`. Scénarios : serveur sans jeton, jeton `DRAVE_API_TOKEN` et diagnostic
16/16 sans fuite, allowlist `DRAVE_HOTES`, persistance socle/sessions à travers un
redémarrage CLI, contrôle négatif d'un port déjà occupé. Tout processus lancé est arrêté
(`terminate`, puis `kill` si nécessaire) dans un `finally` et par `tearDown`.

Usage : `python3 -m unittest tools.tests.interactions.test_cli_serveur -v`
"""
from __future__ import annotations

import http.client
import json
import os
import pathlib
import re
import select
import stat
import subprocess
import sys
import tempfile
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

JETON = "jeton-cli-a223"
COMMANDE_CLI = [sys.executable, "-m", "tools.interfaces.console", "serve",
                "--hote", "127.0.0.1", "--port", "0"]
RE_LIGNE_PORT = re.compile(r"^drave-interfaces sur http://127\.0\.0\.1:(\d+) ")


class Reponse:
    """Requête HTTP et réponse brute, pour des messages d'échec exacts."""

    def __init__(self, methode: str, chemin: str, port: int, entetes_envoyes: dict,
                 corps_envoye, statut: int, entetes_reponse: dict,
                 octets: bytes, texte: str, obj) -> None:
        self.methode = methode
        self.chemin = chemin
        self.port = port
        self.entetes_envoyes = entetes_envoyes
        self.corps_envoye = corps_envoye
        self.statut = statut
        self.entetes_reponse = entetes_reponse
        self.octets = octets
        self.texte = texte
        self.json = obj

    def contexte(self) -> str:
        return (f"REQUÊTE {self.methode} http://127.0.0.1:{self.port}{self.chemin} "
                f"entetes={self.entetes_envoyes} corps={self.corps_envoye!r} | "
                f"RÉPONSE HTTP {self.statut} "
                f"entetes={self.entetes_reponse} corps={self.texte[:500]!r}")


class ServeurCli:
    """Serveur CLI en sous-processus et ligne de démarrage déjà lue."""

    def __init__(self, proc: subprocess.Popen, ligne: str, port: int) -> None:
        self.proc = proc
        self.ligne = ligne
        self.port = port
        self._reste_sortie = ""
        self._erreur = ""
        self._arrete = False

    @property
    def sortie(self) -> str:
        return self.ligne + self._reste_sortie

    @property
    def erreur(self) -> str:
        return self._erreur

    def arreter(self, delai: float = 5.0) -> tuple[float, bool]:
        """Termine le processus ; renvoie (durée, kill_utilisé)."""
        if self._arrete:
            return 0.0, False
        debut = time.monotonic()
        kill_utilise = False
        if self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=delai)
            except subprocess.TimeoutExpired:
                kill_utilise = True
                self.proc.kill()
                try:
                    self.proc.wait(timeout=delai)
                except subprocess.TimeoutExpired:
                    pass
        duree = time.monotonic() - debut
        try:
            reste_out, err = self.proc.communicate(timeout=5)
        except (subprocess.TimeoutExpired, ValueError):
            reste_out, err = "", ""
        self._reste_sortie = reste_out or ""
        self._erreur = err or ""
        self._arrete = True
        return duree, kill_utilise


class TestCliServeur(unittest.TestCase):
    """Démarrage réel du serveur par la CLI (A223)."""

    def setUp(self) -> None:
        self._procs: list[subprocess.Popen] = []
        self._td = tempfile.TemporaryDirectory(prefix="drave_a223_")
        self.dossier = pathlib.Path(self._td.name)
        self.socle = self.dossier / "socle.jsonl"
        self.sessions = self.dossier / "sessions.json"
        self.addCleanup(self._nettoyer)

    def _nettoyer(self) -> None:
        for proc in getattr(self, "_procs", []):
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    try:
                        proc.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        pass
        self._procs = []
        td = getattr(self, "_td", None)
        if td is not None:
            td.cleanup()

    def _env_minimal(self, supplement: dict | None = None,
                     dossier: pathlib.Path | None = None) -> dict:
        """Environnement explicite : aucune variable héritée du processus parent."""
        base = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "HOME": str(dossier if dossier is not None else self.dossier),
            "LANG": "C.UTF-8",
            "LC_ALL": "C.UTF-8",
            "PYTHONIOENCODING": "utf-8",
            "PYTHONUTF8": "1",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONPATH": str(RACINE),
        }
        if supplement:
            base.update(supplement)
        return base

    def _commande_serve(self, port: int = 0) -> list[str]:
        return [sys.executable, "-m", "tools.interfaces.console", "serve",
                "--hote", "127.0.0.1", "--port", str(port)]

    def _demarrer(self, extra_env: dict | None = None) -> ServeurCli:
        env = self._env_minimal(extra_env)
        cmd = self._commande_serve(0)
        proc = subprocess.Popen(
            cmd, cwd=str(RACINE), env=env,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="replace")
        self._procs.append(proc)
        pret = select.select([proc.stdout], [], [], 10.0)[0]
        if not pret:
            self._tuer_brut(proc)
            out, err = proc.communicate()
            self.fail(
                f"commande={' '.join(cmd)} env={env} : attendu ligne de port sur "
                f"stdout sous 10 s ; obtenu stdout={out!r} stderr={err!r} "
                f"code={proc.returncode!r}")
        ligne = proc.stdout.readline()
        if not ligne:
            self._tuer_brut(proc)
            out, err = proc.communicate()
            self.fail(
                f"commande={' '.join(cmd)} env={env} : attendu ligne de port sur "
                f"stdout ; obtenu EOF stdout={out!r} stderr={err!r} "
                f"code={proc.returncode!r}")
        m = RE_LIGNE_PORT.search(ligne.rstrip("\n"))
        if not m:
            self._tuer_brut(proc)
            out, err = proc.communicate()
            self.fail(
                f"commande={' '.join(cmd)} env={env} : attendu une ligne "
                f"« drave-interfaces sur http://127.0.0.1:<port> ... » ; "
                f"obtenu ligne={ligne!r} reste_stdout={out!r} stderr={err!r}")
        port = int(m.group(1))
        if not (1 <= port <= 65535):
            self._tuer_brut(proc)
            self.fail(
                f"commande={' '.join(cmd)} env={env} : port éphémère hors plage "
                f"1..65535 ; obtenu {port!r} sur ligne={ligne!r}")
        return ServeurCli(proc, ligne, port)

    @staticmethod
    def _tuer_brut(proc: subprocess.Popen) -> None:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    pass

    def _arreter(self, serveur: ServeurCli | None) -> None:
        if serveur is not None:
            serveur.arreter(delai=5.0)

    def _arreter_verifie(self, serveur: ServeurCli) -> None:
        duree, kill_utilise = serveur.arreter(delai=5.0)
        self.assertFalse(
            kill_utilise,
            f"serveur CLI port={serveur.port} : attendu arrêt par terminate + "
            f"wait(timeout=5) ; obtenu blocage au-delà de 5 s, kill utilisé "
            f"(durée={duree:.3f} s, sortie={serveur.sortie!r}, "
            f"erreur={serveur.erreur!r})")
        self.assertIsNotNone(
            serveur.proc.returncode,
            f"serveur CLI port={serveur.port} : attendu processus terminé ; "
            f"obtenu returncode=None après arrêt (sortie={serveur.sortie!r}, "
            f"erreur={serveur.erreur!r})")
        self.assertLess(
            duree, 5.0,
            f"serveur CLI port={serveur.port} : arrêt trop long {duree:.3f} s "
            f"(limite 5 s)")

    def _appel(self, serveur: ServeurCli, methode: str, chemin: str, corps=None,
               entetes: dict | None = None) -> Reponse:
        port = serveur.port
        entetes_envoyes = dict(entetes or {})
        if corps is None:
            data = None
        elif isinstance(corps, bytes):
            data = corps
        elif isinstance(corps, str):
            data = corps.encode("utf-8")
        else:
            data = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            entetes_envoyes.setdefault("Content-Type", "application/json")
        try:
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            try:
                conn.request(methode, chemin, body=data, headers=entetes_envoyes)
                rep = conn.getresponse()
                brut = rep.read()
                statut = rep.status
                hs = {k.lower(): v for k, v in rep.getheaders()}
            finally:
                conn.close()
        except (OSError, http.client.HTTPException) as exc:
            self.fail(
                f"REQUÊTE {methode} http://127.0.0.1:{port}{chemin} "
                f"entetes={entetes_envoyes} corps={corps!r} : attendu une réponse "
                f"HTTP ; obtenu erreur de connexion {exc!r} "
                f"(sortie serveur={serveur.sortie!r}, erreur={serveur.erreur!r})")
        try:
            texte = brut.decode("utf-8")
        except UnicodeDecodeError as exc:
            self.fail(
                f"REQUÊTE {methode} http://127.0.0.1:{port}{chemin} : attendu "
                f"UTF-8 ; obtenu octets illisibles {exc!r} : {brut[:120]!r}")
        obj = None
        if hs.get("content-type", "").startswith("application/json"):
            try:
                obj = json.loads(texte)
            except json.JSONDecodeError as exc:
                self.fail(
                    f"REQUÊTE {methode} http://127.0.0.1:{port}{chemin} : "
                    f"attendu un JSON valide ; obtenu {texte[:500]!r} ({exc})")
        return Reponse(methode, chemin, port, entetes_envoyes, corps, statut, hs,
                       brut, texte, obj)

    def _commander(self, serveur: ServeurCli, commande: str, params: dict,
                   entetes: dict | None = None) -> Reponse:
        requete = {"schema": "drave.commande", "version": 1,
                   "commande": commande, "params": params}
        return self._appel(serveur, "POST", "/api/v1/commande", requete,
                           entetes=entetes)

    def _exiger_statut(self, rep: Reponse, attendu: int) -> None:
        self.assertEqual(
            rep.statut, attendu,
            f"{rep.contexte()} — attendu HTTP {attendu}, obtenu {rep.statut}")

    def _exiger_ok(self, rep: Reponse) -> None:
        self._exiger_statut(rep, 200)
        self.assertIsNotNone(
            rep.json, f"{rep.contexte()} — attendu une réponse JSON, obtenu None")
        self.assertEqual(
            rep.json.get("statut"), "ok",
            f"{rep.contexte()} — attendu statut='ok', "
            f"obtenu {rep.json.get('statut')!r}")

    def _exiger_refus(self, rep: Reponse, statut: int, code: str) -> None:
        self._exiger_statut(rep, statut)
        self.assertIsNotNone(
            rep.json, f"{rep.contexte()} — attendu une réponse JSON, obtenu None")
        self.assertEqual(
            rep.json.get("statut"), "refus",
            f"{rep.contexte()} — attendu statut='refus', "
            f"obtenu {rep.json.get('statut')!r}")
        refus = rep.json.get("refus") or {}
        self.assertEqual(
            refus.get("code"), code,
            f"{rep.contexte()} — attendu refus.code={code!r}, "
            f"obtenu {refus.get('code')!r}")

    def _exiger_fichier_0600(self, chemin: pathlib.Path) -> None:
        self.assertTrue(
            chemin.is_file(),
            f"fichier temporaire attendu absent : {chemin} "
            f"(contenu dossier={sorted(p.name for p in self.dossier.iterdir())})")
        self.assertGreater(
            chemin.stat().st_size, 0,
            f"fichier temporaire vide : {chemin}")
        mode = stat.S_IMODE(chemin.stat().st_mode)
        self.assertEqual(
            mode, 0o600,
            f"fichier temporaire {chemin.name} : attendu mode 0600, "
            f"obtenu {oct(mode)}")

    def _verifier_fichiers_0600(self) -> None:
        for chemin in sorted(self.dossier.iterdir()):
            if chemin.is_file():
                mode = stat.S_IMODE(chemin.stat().st_mode)
                self.assertEqual(
                    mode, 0o600,
                    f"fichier temporaire {chemin.name} : attendu mode 0600, "
                    f"obtenu {oct(mode)}")

    # -- 1) serveur sans jeton --------------------------------------------
    def test_01_serveur_sans_jeton(self) -> None:
        env = {"DRAVE_SOCLE": str(self.socle),
               "DRAVE_SESSIONS": str(self.sessions)}
        serveur = None
        try:
            serveur = self._demarrer(env)
            self.assertGreater(serveur.port, 0)
            rep = self._appel(serveur, "GET", "/api/v1/sante")
            self._exiger_ok(rep)
            rep = self._appel(serveur, "GET", "/")
            self._exiger_statut(rep, 200)
            self.assertIn(
                "text/html", rep.entetes_reponse.get("content-type", ""),
                f"{rep.contexte()} — attendu Content-Type text/html")
            self.assertIn(
                "<html", rep.texte.lower(),
                f"{rep.contexte()} — attendu une page HTML")
            rep = self._commander(serveur, "sante", {})
            self._exiger_ok(rep)
            self._verifier_fichiers_0600()
            self._arreter_verifie(serveur)
            self.assertNotIn(
                JETON, serveur.sortie,
                f"jeton inattendu dans stdout sans jeton : {serveur.sortie!r}")
        finally:
            self._arreter(serveur)

    # -- 2) serveur avec jeton --------------------------------------------
    def test_02_serveur_avec_jeton_et_diagnostic(self) -> None:
        env = {"DRAVE_API_TOKEN": JETON,
               "DRAVE_SOCLE": str(self.socle),
               "DRAVE_SESSIONS": str(self.sessions)}
        auth = {"Authorization": "Bearer " + JETON}
        serveur = None
        reponses: list[Reponse] = []
        try:
            serveur = self._demarrer(env)
            rep = self._appel(serveur, "GET", "/api/v1/sante")
            reponses.append(rep)
            self._exiger_refus(rep, 401, "JETON_MANQUANT")
            rep = self._appel(serveur, "GET", "/api/v1/sante", entetes=auth)
            reponses.append(rep)
            self._exiger_ok(rep)
            rep = self._appel(serveur, "GET", "/api/v1/diagnostic",
                              entetes=auth)
            reponses.append(rep)
            self._exiger_ok(rep)
            resultat = rep.json.get("resultat") or {}
            self.assertEqual(
                resultat.get("schema"), "drave.diagnostic",
                f"{rep.contexte()} — attendu resultat.schema='drave.diagnostic', "
                f"obtenu {resultat.get('schema')!r}")
            self.assertIs(
                resultat.get("ok"), True,
                f"{rep.contexte()} — attendu resultat.ok=true, "
                f"obtenu {resultat.get('ok')!r}")
            self.assertEqual(
                resultat.get("n_total"), 16,
                f"{rep.contexte()} — attendu n_total=16, "
                f"obtenu {resultat.get('n_total')!r}")
            self.assertEqual(
                resultat.get("n_ok"), 16,
                f"{rep.contexte()} — attendu n_ok=16, "
                f"obtenu {resultat.get('n_ok')!r}")
            controles = resultat.get("controles")
            self.assertIsInstance(
                controles, list,
                f"{rep.contexte()} — attendu une liste de contrôles")
            self.assertEqual(
                len(controles), 16,
                f"{rep.contexte()} — attendu 16 contrôles, "
                f"obtenu {len(controles)}")
            self.assertTrue(
                all(isinstance(c, dict) and c.get("ok") is True
                    for c in controles),
                f"{rep.contexte()} — attendu 16 contrôles ok, "
                f"obtenu {[c.get('controle') for c in controles if not (isinstance(c, dict) and c.get('ok') is True)]!r}")
            for rep_http in reponses:
                self.assertNotIn(
                    JETON, rep_http.texte,
                    f"{rep_http.contexte()} — fuite du jeton dans le corps")
                for nom, valeur in rep_http.entetes_reponse.items():
                    self.assertNotIn(
                        JETON, str(valeur),
                        f"{rep_http.contexte()} — fuite du jeton dans "
                        f"l'en-tête {nom}")
            self._arreter_verifie(serveur)
            self.assertNotIn(
                JETON, serveur.sortie,
                f"jeton présent dans stdout : {serveur.sortie!r}")
            self.assertNotIn(
                JETON, serveur.erreur,
                f"jeton présent dans stderr : {serveur.erreur!r}")
        finally:
            self._arreter(serveur)

    # -- 3) allowlist DRAVE_HOTES -----------------------------------------
    def test_03_hotes_supplementaires(self) -> None:
        env = {"DRAVE_HOTES": "exemple.local",
               "DRAVE_SOCLE": str(self.socle),
               "DRAVE_SESSIONS": str(self.sessions)}
        serveur = None
        try:
            serveur = self._demarrer(env)
            rep = self._appel(serveur, "GET", "/api/v1/sante",
                              entetes={"Host": "exemple.local"})
            self._exiger_ok(rep)
            rep = self._appel(serveur, "GET", "/api/v1/sante",
                              entetes={"Host": "evil.example"})
            self._exiger_refus(rep, 403, "HOTE_REFUSE")
            self._arreter_verifie(serveur)
        finally:
            self._arreter(serveur)

    # -- 4) persistance socle/sessions sur redémarrage CLI ----------------
    def test_04_persistance_socle_sessions_redemarrage(self) -> None:
        env = {"DRAVE_SOCLE": str(self.socle),
               "DRAVE_SESSIONS": str(self.sessions)}
        premier = None
        second = None
        try:
            premier = self._demarrer(env)
            rep = self._commander(premier, "socle.enregistrer",
                                  {"texte": "bonjour le monde"})
            self._exiger_ok(rep)
            resultat = rep.json.get("resultat") or {}
            self.assertEqual(
                resultat.get("operation"), "enregistrer",
                f"{rep.contexte()} — attendu operation='enregistrer', "
                f"obtenu {resultat.get('operation')!r}")
            self.assertIs(
                resultat.get("ok"), True,
                f"{rep.contexte()} — attendu resultat.ok=true")
            objet = resultat.get("objet") or {}
            identifiant = objet.get("id")
            self.assertIsInstance(
                identifiant, str,
                f"{rep.contexte()} — attendu objet.id chaîne, "
                f"obtenu {identifiant!r}")
            self.assertTrue(
                identifiant,
                f"{rep.contexte()} — attendu objet.id non vide")
            self._exiger_fichier_0600(self.socle)

            rep = self._commander(premier, "socle.version", {})
            self._exiger_ok(rep)
            version1 = (rep.json.get("resultat") or {}).get("version_dictionnaire")
            self.assertIsInstance(
                version1, str,
                f"{rep.contexte()} — attendu version_dictionnaire chaîne, "
                f"obtenu {version1!r}")
            self.assertTrue(
                version1,
                f"{rep.contexte()} — attendu version_dictionnaire non vide")

            rep = self._commander(premier, "session.creer",
                                  {"genre": "interaction"})
            self._exiger_ok(rep)
            session_id = (rep.json.get("resultat") or {}).get("session_id")
            self.assertIsInstance(
                session_id, str,
                f"{rep.contexte()} — attendu session_id chaîne, "
                f"obtenu {session_id!r}")
            self.assertTrue(
                session_id, f"{rep.contexte()} — attendu session_id non vide")
            self._exiger_fichier_0600(self.sessions)
            self._verifier_fichiers_0600()
            self._arreter_verifie(premier)

            second = self._demarrer(env)
            rep = self._commander(second, "socle.version", {})
            self._exiger_ok(rep)
            version2 = (rep.json.get("resultat") or {}).get("version_dictionnaire")
            self.assertEqual(
                version2, version1,
                f"{rep.contexte()} — attendu version_dictionnaire persistée "
                f"{version1!r}, obtenu {version2!r}")
            rep = self._commander(second, "socle.lire",
                                  {"id": identifiant})
            self._exiger_ok(rep)
            objet_lu = (rep.json.get("resultat") or {}).get("objet") or {}
            self.assertEqual(
                objet_lu.get("id"), identifiant,
                f"{rep.contexte()} — attendu objet persisté d'id "
                f"{identifiant!r}, obtenu {objet_lu.get('id')!r}")
            rep = self._commander(second, "session.lister", {})
            self._exiger_ok(rep)
            sessions = (rep.json.get("resultat") or {}).get("sessions")
            self.assertIsInstance(
                sessions, list,
                f"{rep.contexte()} — attendu une liste de sessions, "
                f"obtenu {type(sessions).__name__}")
            ids = [s.get("session_id") for s in sessions
                   if isinstance(s, dict)]
            self.assertIn(
                session_id, ids,
                f"{rep.contexte()} — attendu session persistée "
                f"{session_id!r} dans {ids!r}")
            self._exiger_fichier_0600(self.socle)
            self._exiger_fichier_0600(self.sessions)
            self._arreter_verifie(second)
        finally:
            self._arreter(second)
            self._arreter(premier)

    # -- 5) contrôle négatif : port déjà occupé ---------------------------
    def test_05_port_occupe_second_processus_echoue_vite(self) -> None:
        env = {"DRAVE_SOCLE": str(self.socle),
               "DRAVE_SESSIONS": str(self.sessions)}
        premier = None
        second = None
        try:
            premier = self._demarrer(env)
            rep = self._appel(premier, "GET", "/api/v1/sante")
            self._exiger_ok(rep)
            cmd = self._commande_serve(premier.port)
            env_second = self._env_minimal(env)
            debut = time.monotonic()
            second = subprocess.Popen(
                cmd, cwd=str(RACINE), env=env_second,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True, encoding="utf-8", errors="replace")
            self._procs.append(second)
            try:
                sortie, erreur = second.communicate(timeout=5.0)
            except subprocess.TimeoutExpired:
                second.kill()
                try:
                    sortie, erreur = second.communicate(timeout=5.0)
                except subprocess.TimeoutExpired:
                    sortie, erreur = "", ""
                self.fail(
                    f"commande={' '.join(cmd)} env={env_second} : attendu échec "
                    f"rapide sur port {premier.port} déjà occupé ; obtenu "
                    f"processus toujours vivant après 5 s "
                    f"(stdout={sortie!r} stderr={erreur[:500]!r})")
            duree = time.monotonic() - debut
            self.assertIsNotNone(
                second.poll(),
                f"commande={' '.join(cmd)} : attendu second processus terminé ; "
                f"obtenu poll()=None")
            self.assertNotEqual(
                second.returncode, 0,
                f"commande={' '.join(cmd)} env={env_second} : attendu code de "
                f"sortie non nul sur port {premier.port} déjà occupé ; "
                f"obtenu code=0 stdout={sortie!r} stderr={erreur!r}")
            self.assertLess(
                duree, 5.0,
                f"commande={' '.join(cmd)} : échec trop lent ({duree:.3f} s, "
                f"limite 5 s) ; stdout={sortie!r} stderr={erreur!r}")
            self.assertTrue(
                (sortie or "").strip() or (erreur or "").strip(),
                f"commande={' '.join(cmd)} : attendu un message lisible sur "
                f"stdout/stderr ; obtenu stdout={sortie!r} stderr={erreur!r}")
            rep = self._appel(premier, "GET", "/api/v1/sante")
            self._exiger_ok(rep)
            self._arreter_verifie(premier)
        finally:
            if second is not None and second.poll() is None:
                second.terminate()
                try:
                    second.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    second.kill()
                    try:
                        second.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        pass
            self._arreter(premier)


if __name__ == "__main__":
    unittest.main(verbosity=2)
