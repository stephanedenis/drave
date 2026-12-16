#!/usr/bin/env python3
"""test_cli_serveur_tls_roles.py — A225 : serveur CLI TLS, jetons multi-rôles.

Tests de bout en bout du serveur **CLI** (`python3 -m tools.interfaces.console
serve`) en sous-processus, avec certificat auto-signé `openssl` et fichier de
jetons temporaire en mode 0600 (`tok-a` alice `partie.jouer`, `tok-b` bob
`maths.calculer`). Les deux formes de configuration sont exercées : arguments
CLI (`--cert`, `--cle`, `--jetons-fichier`, `--hotes`) et variables
d'environnement (`DRAVE_TLS_CERT`, `DRAVE_TLS_KEY`, `DRAVE_JETONS_FICHIER`,
`DRAVE_HOTES`).

Scénarios :
1) lecture du port sur stdout (timeout 10 s), HTTPS non vérifié : `/api/v1/sante`
   sans jeton 401, mauvais jeton 403, alice 200 ; `/api/v1/diagnostic` alice 200
   (16/16) ; `GET /` sans jeton 200 HTML ; HTTP en clair sur le port TLS échoue ;
2) rôles : session executeur d'alice sans permissions -> `["partie.jouer"]`,
   demande élargie -> 403 `PERMISSION_REFUSEE`, session de bob avec
   `["maths.calculer"]` -> 200 ; aucun jeton dans stdout/stderr ni les réponses ;
   fichiers temporaires créés en 0600 ;
3) `Host`/`Origin` avec `exemple.local` déclaré (CLI `--hotes` et env
   `DRAVE_HOTES`) : hôte/origine déclarés acceptés, inconnus refusés 403 ;
4) arrêt propre `terminate` + `wait(timeout=5)` sans `kill`, aucun processus
   orphelin (vérifié dans `finally`) ; échec de démarrage géré proprement.

Usage : `python3 -m unittest tools.tests.interactions.test_cli_serveur_tls_roles -v`
"""
from __future__ import annotations

import http.client
import json
import os
import pathlib
import re
import select
import ssl
import stat
import subprocess
import sys
import tempfile
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

JETONS = {
    "tok-a": {"nom": "alice", "permissions": ["partie.jouer"]},
    "tok-b": {"nom": "bob", "permissions": ["maths.calculer"]},
}
AUTH_ALICE = {"Authorization": "Bearer tok-a"}
AUTH_BOB = {"Authorization": "Bearer tok-b"}
REQUETE_SANTE = {"schema": "drave.commande", "version": 1,
                 "commande": "sante", "params": {}}
RE_LIGNE_PORT = re.compile(r"^drave-interfaces sur https://127\.0\.0\.1:(\d+) ")


class Reponse:
    """Requête HTTPS et réponse brute, pour des messages d'échec exacts."""

    def __init__(self, methode: str, chemin: str, port: int,
                 entetes_envoyes: dict, corps_envoye, statut: int,
                 entetes_reponse: dict, octets: bytes, texte: str, obj) -> None:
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
        return (f"REQUÊTE {self.methode} https://127.0.0.1:{self.port}"
                f"{self.chemin} entetes={self.entetes_envoyes} "
                f"corps={self.corps_envoye!r} | RÉPONSE HTTP {self.statut} "
                f"entetes={self.entetes_reponse} corps={self.texte[:500]!r}")


class ServeurCli:
    """Serveur CLI TLS en sous-processus et ligne de démarrage déjà lue."""

    def __init__(self, proc: subprocess.Popen, ligne: str, port: int,
                 commande: list[str], env: dict) -> None:
        self.proc = proc
        self.pid = proc.pid
        self.ligne = ligne
        self.port = port
        self.commande = commande
        self.env = env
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


class TestCliServeurTlsRoles(unittest.TestCase):
    """A225 : serveur CLI TLS + jetons multi-rôles + allowlist Host/Origin."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.dossier_cert = tempfile.TemporaryDirectory(
            prefix="drave_a225_cert_")
        cls.cert = pathlib.Path(cls.dossier_cert.name) / "cert.pem"
        cls.cle = pathlib.Path(cls.dossier_cert.name) / "key.pem"
        r = subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
             "-keyout", str(cls.cle), "-out", str(cls.cert), "-days", "1",
             "-subj", "/CN=localhost"],
            capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            raise AssertionError(
                f"génération du certificat openssl échouée "
                f"(code={r.returncode}) : stderr={r.stderr!r}")

    @classmethod
    def tearDownClass(cls) -> None:
        cls.dossier_cert.cleanup()

    def setUp(self) -> None:
        self._td = tempfile.TemporaryDirectory(prefix="drave_a225_")
        self.dossier = pathlib.Path(self._td.name)
        self.socle = self.dossier / "socle.jsonl"
        self.sessions = self.dossier / "sessions.json"
        self.jetons = self._ecrire_jetons()
        self._serveurs: list[ServeurCli] = []
        self._procs_bruts: list[subprocess.Popen] = []
        self.addCleanup(self._nettoyer)

    def _ecrire_jetons(self) -> pathlib.Path:
        chemin = self.dossier / "jetons.json"
        fd = os.open(chemin, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(JETONS, f, ensure_ascii=False)
        os.chmod(chemin, 0o600)
        return chemin

    def _nettoyer(self) -> None:
        for serveur in getattr(self, "_serveurs", []):
            if serveur.proc.poll() is None:
                serveur.arreter(delai=5.0)
        for proc in getattr(self, "_procs_bruts", []):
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
        self._serveurs = []
        self._procs_bruts = []
        td = getattr(self, "_td", None)
        if td is not None:
            td.cleanup()

    def _env_minimal(self, supplement: dict | None = None) -> dict:
        """Environnement explicite : aucune variable `DRAVE_*` héritée."""
        base = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "HOME": str(self.dossier),
            "LANG": "C.UTF-8",
            "LC_ALL": "C.UTF-8",
            "PYTHONIOENCODING": "utf-8",
            "PYTHONUTF8": "1",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONPATH": str(RACINE),
            "DRAVE_SOCLE": str(self.socle),
            "DRAVE_SESSIONS": str(self.sessions),
        }
        if supplement:
            base.update(supplement)
        return base

    def _commande_base(self) -> list[str]:
        return [sys.executable, "-m", "tools.interfaces.console", "serve",
                "--hote", "127.0.0.1", "--port", "0"]

    def _demarrer(self, args_supplementaires: list[str] | None = None,
                  extra_env: dict | None = None) -> ServeurCli:
        commande = self._commande_base() + list(args_supplementaires or [])
        env = self._env_minimal(extra_env)
        proc = subprocess.Popen(
            commande, cwd=str(RACINE), env=env,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="replace",
            start_new_session=True)
        self._procs_bruts.append(proc)
        pret = select.select([proc.stdout], [], [], 10.0)[0]
        if not pret:
            self._tuer_brut(proc)
            out, err = proc.communicate()
            self.fail(
                f"commande={' '.join(commande)} env={env} : attendu ligne de "
                f"port sur stdout sous 10 s ; obtenu stdout={out!r} "
                f"stderr={err!r} code={proc.returncode!r}")
        ligne = proc.stdout.readline()
        if not ligne:
            self._tuer_brut(proc)
            out, err = proc.communicate()
            self.fail(
                f"commande={' '.join(commande)} env={env} : attendu ligne de "
                f"port sur stdout ; obtenu EOF stdout={out!r} stderr={err!r} "
                f"code={proc.returncode!r}")
        m = RE_LIGNE_PORT.search(ligne.rstrip("\n"))
        if not m:
            self._tuer_brut(proc)
            out, err = proc.communicate()
            self.fail(
                f"commande={' '.join(commande)} env={env} : attendu une ligne "
                f"« drave-interfaces sur https://127.0.0.1:<port> ... » ; "
                f"obtenu ligne={ligne!r} reste_stdout={out!r} stderr={err!r}")
        port = int(m.group(1))
        if not (1 <= port <= 65535):
            self._tuer_brut(proc)
            self.fail(
                f"commande={' '.join(commande)} env={env} : port éphémère hors "
                f"plage 1..65535 ; obtenu {port!r} sur ligne={ligne!r}")
        self.assertIn(
            "TLS", ligne,
            f"commande={' '.join(commande)} : attendu TLS annoncé sur la ligne "
            f"de démarrage ; obtenu ligne={ligne!r}")
        self.assertIn(
            "jeton requis", ligne,
            f"commande={' '.join(commande)} : attendu « jeton requis » sur la "
            f"ligne de démarrage ; obtenu ligne={ligne!r}")
        serveur = ServeurCli(proc, ligne, port, commande, env)
        self._serveurs.append(serveur)
        return serveur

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

    def _fermer_et_verifier_orphelin(
            self, serveur: ServeurCli) -> tuple[float, bool]:
        """Arrêt propre (terminate+wait sans kill) et vérification d'orphelin.

        Appelée dans `finally` : le processus doit être reaped et son groupe
        de processus (créé par `start_new_session=True`) ne doit plus exister.
        """
        duree, kill_utilise = serveur.arreter(delai=5.0)
        self.assertFalse(
            kill_utilise,
            f"serveur CLI port={serveur.port} : attendu arrêt par terminate + "
            f"wait(timeout=5) ; obtenu blocage au-delà de 5 s, kill utilisé "
            f"(durée={duree:.3f} s, commande={' '.join(serveur.commande)}, "
            f"sortie={serveur.sortie!r}, erreur={serveur.erreur!r})")
        self.assertIsNotNone(
            serveur.proc.poll(),
            f"serveur CLI port={serveur.port} : attendu processus terminé ; "
            f"obtenu poll()=None après arrêt (sortie={serveur.sortie!r}, "
            f"erreur={serveur.erreur!r})")
        self.assertIsNotNone(
            serveur.proc.returncode,
            f"serveur CLI port={serveur.port} : attendu returncode non None ; "
            f"obtenu None (sortie={serveur.sortie!r}, "
            f"erreur={serveur.erreur!r})")
        self.assertLess(
            duree, 5.0,
            f"serveur CLI port={serveur.port} : arrêt trop long "
            f"{duree:.3f} s (limite 5 s)")
        orphelin = False
        try:
            os.killpg(serveur.pid, 0)
            orphelin = True
        except ProcessLookupError:
            orphelin = False
        except PermissionError:
            orphelin = True
        self.assertFalse(
            orphelin,
            f"serveur CLI port={serveur.port} : processus orphelin détecté "
            f"dans le groupe {serveur.pid} après terminate + wait "
            f"(commande={' '.join(serveur.commande)}, "
            f"sortie={serveur.sortie!r}, erreur={serveur.erreur!r})")
        return duree, kill_utilise

    def _appel_https(self, serveur: ServeurCli, methode: str, chemin: str,
                     corps=None, entetes: dict | None = None) -> Reponse:
        port = serveur.port
        entetes_envoyes = dict(entetes or {})
        if corps is None:
            data = None
        elif isinstance(corps, str):
            data = corps.encode("utf-8")
        else:
            data = json.dumps(corps, ensure_ascii=False).encode("utf-8")
            entetes_envoyes.setdefault("Content-Type", "application/json")
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        try:
            conn = http.client.HTTPSConnection(
                "127.0.0.1", port, timeout=5, context=ctx)
            try:
                conn.request(methode, chemin, body=data,
                             headers=entetes_envoyes)
                rep = conn.getresponse()
                brut = rep.read()
                statut = rep.status
                hs = {k.lower(): v for k, v in rep.getheaders()}
            finally:
                conn.close()
        except (OSError, http.client.HTTPException) as exc:
            self.fail(
                f"REQUÊTE {methode} https://127.0.0.1:{port}{chemin} "
                f"entetes={entetes_envoyes} corps={corps!r} : attendu une "
                f"réponse HTTPS ; obtenu erreur de connexion {exc!r} "
                f"(commande={' '.join(serveur.commande)}, "
                f"sortie serveur={serveur.sortie!r}, "
                f"erreur={serveur.erreur!r})")
        try:
            texte = brut.decode("utf-8")
        except UnicodeDecodeError as exc:
            self.fail(
                f"REQUÊTE {methode} https://127.0.0.1:{port}{chemin} : attendu "
                f"UTF-8 ; obtenu octets illisibles {exc!r} : {brut[:120]!r}")
        obj = None
        if hs.get("content-type", "").startswith("application/json"):
            try:
                obj = json.loads(texte)
            except json.JSONDecodeError as exc:
                self.fail(
                    f"REQUÊTE {methode} https://127.0.0.1:{port}{chemin} : "
                    f"attendu un JSON valide ; obtenu {texte[:500]!r} ({exc})")
        return Reponse(methode, chemin, port, entetes_envoyes, corps, statut,
                       hs, brut, texte, obj)

    def _commander(self, serveur: ServeurCli, commande: str, params: dict,
                   entetes: dict | None = None) -> Reponse:
        requete = {"schema": "drave.commande", "version": 1,
                   "commande": commande, "params": params}
        return self._appel_https(serveur, "POST", "/api/v1/commande", requete,
                                 entetes=entetes)

    def _exiger_statut(self, rep: Reponse, attendu: int) -> None:
        self.assertEqual(
            rep.statut, attendu,
            f"{rep.contexte()} — attendu HTTP {attendu}, obtenu {rep.statut}")

    def _exiger_ok(self, rep: Reponse) -> dict:
        self._exiger_statut(rep, 200)
        self.assertIsInstance(
            rep.json, dict,
            f"{rep.contexte()} — attendu une réponse JSON, obtenu None")
        self.assertEqual(
            rep.json.get("statut"), "ok",
            f"{rep.contexte()} — attendu statut='ok', "
            f"obtenu {rep.json.get('statut')!r}")
        return rep.json

    def _exiger_refus(self, rep: Reponse, statut: int, code: str) -> None:
        self._exiger_statut(rep, statut)
        self.assertIsInstance(
            rep.json, dict,
            f"{rep.contexte()} — attendu une réponse JSON, obtenu None")
        self.assertEqual(
            rep.json.get("statut"), "refus",
            f"{rep.contexte()} — attendu statut='refus', "
            f"obtenu {rep.json.get('statut')!r}")
        refus = rep.json.get("refus") or {}
        self.assertEqual(
            refus.get("code"), code,
            f"{rep.contexte()} — attendu refus.code={code!r}, "
            f"obtenu {refus.get('code')!r}")

    def _sans_jeton(self, rep: Reponse) -> None:
        for jeton in JETONS:
            self.assertNotIn(
                jeton, rep.texte,
                f"{rep.contexte()} — fuite du jeton {jeton} dans le corps")
        for nom, valeur in rep.entetes_reponse.items():
            for jeton in JETONS:
                self.assertNotIn(
                    jeton, str(valeur),
                    f"{rep.contexte()} — fuite du jeton {jeton} dans "
                    f"l'en-tête {nom}")

    def _exiger_https_et_diagnostic(self, serveur: ServeurCli) -> list[Reponse]:
        reponses: list[Reponse] = []
        rep = self._appel_https(serveur, "GET", "/api/v1/sante")
        reponses.append(rep)
        self._exiger_refus(rep, 401, "JETON_MANQUANT")
        self._sans_jeton(rep)

        rep = self._appel_https(
            serveur, "GET", "/api/v1/sante",
            entetes={"Authorization": "Bearer tok-inconnu"})
        reponses.append(rep)
        self._exiger_refus(rep, 403, "JETON_REFUSE")
        self._sans_jeton(rep)

        rep = self._appel_https(serveur, "GET", "/api/v1/sante",
                                entetes=AUTH_ALICE)
        reponses.append(rep)
        self._exiger_ok(rep)
        self._sans_jeton(rep)

        rep = self._appel_https(serveur, "GET", "/api/v1/diagnostic",
                                entetes=AUTH_ALICE)
        reponses.append(rep)
        obj = self._exiger_ok(rep)
        self.assertEqual(obj.get("schema"), "drave.reponse", rep.contexte())
        self.assertEqual(obj.get("commande"), "diagnostic", rep.contexte())
        resultat = obj.get("resultat") or {}
        self.assertEqual(resultat.get("schema"), "drave.diagnostic",
                         rep.contexte())
        self.assertEqual(resultat.get("version"), 1, rep.contexte())
        self.assertIs(resultat.get("ok"), True, rep.contexte())
        self.assertEqual(resultat.get("n_total"), 16, rep.contexte())
        self.assertEqual(resultat.get("n_ok"), 16, rep.contexte())
        controles = resultat.get("controles")
        self.assertIsInstance(controles, list, rep.contexte())
        self.assertEqual(len(controles), 16, rep.contexte())
        self.assertTrue(
            all(isinstance(c, dict) and c.get("ok") is True
                for c in controles),
            f"{rep.contexte()} — contrôles en échec : "
            f"{[c for c in controles if not (isinstance(c, dict) and c.get('ok') is True)]}")
        self._sans_jeton(rep)

        rep = self._appel_https(serveur, "GET", "/")
        reponses.append(rep)
        self._exiger_statut(rep, 200)
        self.assertIn(
            "text/html", rep.entetes_reponse.get("content-type", ""),
            f"{rep.contexte()} — attendu Content-Type text/html")
        self.assertIn(
            "<html", rep.texte.lower(),
            f"{rep.contexte()} — attendu une page HTML")
        self._sans_jeton(rep)
        return reponses

    def _verifier_http_clair_echoue(self, serveur: ServeurCli) -> None:
        statut = None
        erreur = None
        conn: http.client.HTTPConnection | None = None
        try:
            conn = http.client.HTTPConnection("127.0.0.1", serveur.port,
                                              timeout=5)
            conn.request("GET", "/api/v1/sante", headers=AUTH_ALICE)
            rep = conn.getresponse()
            rep.read()
            statut = rep.status
        except (OSError, http.client.HTTPException) as exc:
            erreur = exc
        finally:
            if conn is not None:
                conn.close()
        if erreur is None:
            self.assertNotEqual(
                statut, 200,
                f"REQUÊTE HTTP en clair GET /api/v1/sante sur le port TLS "
                f"{serveur.port} : attendu échec TLS ; obtenu HTTP {statut} "
                f"(200 interdit)")
        # Contrôle complémentaire : le serveur reste sain après la tentative.
        rep = self._appel_https(serveur, "GET", "/api/v1/sante",
                                entetes=AUTH_ALICE)
        self._exiger_ok(rep)

    def _verifier_fichier_0600(self, chemin: pathlib.Path) -> None:
        self.assertTrue(
            chemin.is_file(),
            f"fichier temporaire attendu absent : {chemin} "
            f"(contenu dossier={sorted(p.name for p in self.dossier.iterdir())})")
        self.assertGreater(chemin.stat().st_size, 0,
                           f"fichier temporaire vide : {chemin}")
        mode = stat.S_IMODE(chemin.stat().st_mode)
        self.assertEqual(
            mode, 0o600,
            f"fichier temporaire {chemin.name} : attendu mode 0600, "
            f"obtenu {oct(mode)}")

    def _verifier_host_et_origin(self, serveur: ServeurCli) -> list[Reponse]:
        reponses: list[Reponse] = []
        entetes = dict(AUTH_ALICE)
        entetes["Host"] = "exemple.local"
        rep = self._appel_https(serveur, "GET", "/api/v1/sante",
                                entetes=entetes)
        reponses.append(rep)
        self._exiger_ok(rep)
        self._sans_jeton(rep)

        entetes = dict(AUTH_ALICE)
        entetes["Host"] = "evil.example"
        rep = self._appel_https(serveur, "GET", "/api/v1/sante",
                                entetes=entetes)
        reponses.append(rep)
        self._exiger_refus(rep, 403, "HOTE_REFUSE")
        self._sans_jeton(rep)

        entetes = dict(AUTH_ALICE)
        entetes["Origin"] = "https://exemple.local"
        rep = self._appel_https(serveur, "POST", "/api/v1/commande",
                                corps=REQUETE_SANTE, entetes=entetes)
        reponses.append(rep)
        self._exiger_ok(rep)
        self._sans_jeton(rep)

        entetes = dict(AUTH_ALICE)
        entetes["Origin"] = "https://evil.example"
        rep = self._appel_https(serveur, "POST", "/api/v1/commande",
                                corps=REQUETE_SANTE, entetes=entetes)
        reponses.append(rep)
        self._exiger_refus(rep, 403, "ORIGINE_REFUSEE")
        self._sans_jeton(rep)
        return reponses

    # -- 1) CLI args : TLS, auth, diagnostic, UI, HTTP clair ---------------
    def test_01_cli_args_tls_auth_diagnostic_ui(self) -> None:
        serveur = None
        reponses: list[Reponse] = []
        try:
            serveur = self._demarrer(
                ["--cert", str(self.cert), "--cle", str(self.cle),
                 "--jetons-fichier", str(self.jetons)])
            self.assertGreater(serveur.port, 0)
            reponses.extend(self._exiger_https_et_diagnostic(serveur))
            self._verifier_http_clair_echoue(serveur)
            self._verifier_fichier_0600(self.jetons)
        finally:
            if serveur is not None:
                self._fermer_et_verifier_orphelin(serveur)
        for rep in reponses:
            self._sans_jeton(rep)
        for jeton in JETONS:
            self.assertNotIn(
                jeton, serveur.sortie,
                f"jeton {jeton} présent dans stdout : {serveur.sortie!r}")
            self.assertNotIn(
                jeton, serveur.erreur,
                f"jeton {jeton} présent dans stderr : {serveur.erreur!r}")

    # -- 2) env : rôles, jetons, fichiers 0600 -----------------------------
    def test_02_env_roles_jetons_et_fichiers_0600(self) -> None:
        serveur = None
        reponses: list[Reponse] = []
        try:
            serveur = self._demarrer([], {
                "DRAVE_TLS_CERT": str(self.cert),
                "DRAVE_TLS_KEY": str(self.cle),
                "DRAVE_JETONS_FICHIER": str(self.jetons),
            })
            self._verifier_fichier_0600(self.jetons)

            # alice crée une session executeur sans permissions : hérite du rôle.
            rep = self._appel_https(
                serveur, "POST", "/api/v1/sessions",
                corps={"genre": "executeur"}, entetes=AUTH_ALICE)
            reponses.append(rep)
            obj = self._exiger_ok(rep)
            resultat = obj.get("resultat") or {}
            self.assertEqual(resultat.get("permissions"), ["partie.jouer"],
                             rep.contexte())
            self._sans_jeton(rep)

            # Demande élargie hors rôle : refus 403 PERMISSION_REFUSEE.
            rep = self._appel_https(
                serveur, "POST", "/api/v1/sessions",
                corps={"genre": "executeur",
                       "permissions": ["partie.jouer", "maths.calculer"]},
                entetes=AUTH_ALICE)
            reponses.append(rep)
            self._exiger_refus(rep, 403, "PERMISSION_REFUSEE")
            self._sans_jeton(rep)

            # bob crée une session avec sa permission déclarée : 200.
            rep = self._appel_https(
                serveur, "POST", "/api/v1/sessions",
                corps={"genre": "executeur",
                       "permissions": ["maths.calculer"]},
                entetes=AUTH_BOB)
            reponses.append(rep)
            obj = self._exiger_ok(rep)
            resultat = obj.get("resultat") or {}
            self.assertEqual(resultat.get("permissions"), ["maths.calculer"],
                             rep.contexte())
            self._sans_jeton(rep)

            # Enregistrement socle pour matérialiser les fichiers temporaires.
            rep = self._commander(
                serveur, "socle.enregistrer", {"texte": "bonjour le monde"},
                entetes=AUTH_ALICE)
            reponses.append(rep)
            self._exiger_ok(rep)
            self._sans_jeton(rep)

            self._verifier_fichier_0600(self.jetons)
            self._verifier_fichier_0600(self.sessions)
            self._verifier_fichier_0600(self.socle)
        finally:
            if serveur is not None:
                self._fermer_et_verifier_orphelin(serveur)
        for rep in reponses:
            self._sans_jeton(rep)
        for jeton in JETONS:
            self.assertNotIn(
                jeton, serveur.sortie,
                f"jeton {jeton} présent dans stdout : {serveur.sortie!r}")
            self.assertNotIn(
                jeton, serveur.erreur,
                f"jeton {jeton} présent dans stderr : {serveur.erreur!r}")

    # -- 3) Host / Origin : --hotes (CLI) et DRAVE_HOTES (env) ------------
    def test_03_host_origin_cli_args_et_env(self) -> None:
        configurations = (
            ("cli_args", ["--cert", str(self.cert), "--cle", str(self.cle),
                          "--jetons-fichier", str(self.jetons),
                          "--hotes", "exemple.local"], {}),
            ("env", [], {
                "DRAVE_TLS_CERT": str(self.cert),
                "DRAVE_TLS_KEY": str(self.cle),
                "DRAVE_JETONS_FICHIER": str(self.jetons),
                "DRAVE_HOTES": "exemple.local"}),
        )
        for nom, args, extra_env in configurations:
            with self.subTest(forme=nom):
                serveur = None
                reponses: list[Reponse] = []
                try:
                    serveur = self._demarrer(args, extra_env)
                    reponses.extend(self._verifier_host_et_origin(serveur))
                finally:
                    if serveur is not None:
                        self._fermer_et_verifier_orphelin(serveur)
                for rep in reponses:
                    self._sans_jeton(rep)
                for jeton in JETONS:
                    self.assertNotIn(
                        jeton, serveur.sortie,
                        f"jeton {jeton} présent dans stdout : "
                        f"{serveur.sortie!r}")
                    self.assertNotIn(
                        jeton, serveur.erreur,
                        f"jeton {jeton} présent dans stderr : "
                        f"{serveur.erreur!r}")

    # -- 4) arrêt propre sans kill, aucun orphelin ------------------------
    def test_04_arret_propre_sans_orphelin(self) -> None:
        serveur = None
        try:
            serveur = self._demarrer(
                ["--cert", str(self.cert), "--cle", str(self.cle),
                 "--jetons-fichier", str(self.jetons)])
            rep = self._appel_https(serveur, "GET", "/api/v1/sante",
                                    entetes=AUTH_ALICE)
            self._exiger_ok(rep)
            self._sans_jeton(rep)
        finally:
            if serveur is not None:
                duree, kill_utilise = self._fermer_et_verifier_orphelin(
                    serveur)
                self.assertFalse(
                    kill_utilise,
                    f"serveur CLI port={serveur.port} : kill utilisé après "
                    f"{duree:.3f} s (sortie={serveur.sortie!r}, "
                    f"erreur={serveur.erreur!r})")
                self.assertLess(
                    duree, 5.0,
                    f"serveur CLI port={serveur.port} : arrêt trop long "
                    f"{duree:.3f} s (limite 5 s)")

    # -- 5) échec de démarrage géré proprement ----------------------------
    def test_05_echec_demarrage_gere(self) -> None:
        # `--cert` sans `--cle` : refus immédiat avant écoute, code non nul.
        commande = self._commande_base() + [
            "--cert", str(self.cert), "--jetons-fichier", str(self.jetons)]
        env = self._env_minimal()
        proc = subprocess.Popen(
            commande, cwd=str(RACINE), env=env,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="replace",
            start_new_session=True)
        self._procs_bruts.append(proc)
        try:
            debut = time.monotonic()
            try:
                sortie, erreur = proc.communicate(timeout=5.0)
            except subprocess.TimeoutExpired:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait(timeout=5)
                self.fail(
                    f"commande={' '.join(commande)} env={env} : attendu échec "
                    f"rapide de démarrage TLS ; obtenu processus toujours "
                    f"vivant après 5 s")
            duree = time.monotonic() - debut
            self.assertIsNotNone(
                proc.poll(),
                f"commande={' '.join(commande)} : attendu processus terminé ; "
                f"obtenu poll()=None")
            self.assertNotEqual(
                proc.returncode, 0,
                f"commande={' '.join(commande)} env={env} : attendu code de "
                f"sortie non nul sur --cert sans --cle ; obtenu code=0 "
                f"stdout={sortie!r} stderr={erreur!r}")
            self.assertLess(
                duree, 5.0,
                f"commande={' '.join(commande)} : échec de démarrage trop "
                f"lent ({duree:.3f} s, limite 5 s)")
            self.assertNotIn(
                "drave-interfaces sur https://", sortie or "",
                f"commande={' '.join(commande)} : aucune ligne d'écoute "
                f"attendue ; obtenu stdout={sortie!r}")
            self.assertTrue(
                (erreur or "").strip(),
                f"commande={' '.join(commande)} : attendu un message lisible "
                f"sur stderr ; obtenu stderr={erreur!r}")
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait(timeout=5)
                self.fail(
                    f"commande={' '.join(commande)} : processus encore vivant "
                    f"au nettoyage (orphelin)")
            orphelin = False
            try:
                os.killpg(proc.pid, 0)
                orphelin = True
            except ProcessLookupError:
                orphelin = False
            except PermissionError:
                orphelin = True
            self.assertFalse(
                orphelin,
                f"commande={' '.join(commande)} : groupe de processus "
                f"{proc.pid} encore présent après échec de démarrage "
                f"(orphelin)")


if __name__ == "__main__":
    unittest.main(verbosity=2)
