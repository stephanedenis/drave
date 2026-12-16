#!/usr/bin/env python3
"""test_promotion_cibles.py — A247 : options de promotion (`--cible`, `--reference-git`)."""
from __future__ import annotations

import json
import os
import pathlib
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parents[3]
DICO_D0 = RACINE / "tools" / "interactions" / "dictionnaire.json"
TEXTES_DRAGON = [
    "Le dragon dort.",
    "Le dragon mange.",
    "Le dragon est sur le toit.",
]
TEXTE_A = "Il est à Paris."
TEXTES = TEXTES_DRAGON + [TEXTE_A]
FAIT = {"porte": True, "controle_negatif": "temoin"}


def _env_socle(chemin: pathlib.Path) -> dict:
    env = dict(os.environ)
    for cle in ("DRAVE_SOCLE", "DRAVE_SESSIONS", "DRAVE_API_TOKEN"):
        env.pop(cle, None)
    env["DRAVE_SOCLE"] = str(chemin)
    return env


def _cli(args: list[str], env: dict) -> tuple[int, dict | None, str]:
    r = subprocess.run(
        [sys.executable, "-m", "tools.interfaces.console", "--json"] + args,
        cwd=str(RACINE), env=env, capture_output=True, text=True, timeout=15,
    )
    try:
        data = json.loads(r.stdout)
    except (json.JSONDecodeError, ValueError):
        data = None
    return r.returncode, data, r.stderr


def _instantane(dossier: pathlib.Path) -> dict:
    etat = {}
    for p in sorted(dossier.rglob("*")):
        if p.is_file():
            etat[str(p.relative_to(dossier))] = (
                p.read_bytes(), p.stat().st_mode & 0o777)
    return etat


def _http_post(port: int, commande: str, params: dict) -> tuple[int, dict | None]:
    corps = {"schema": "drave.commande", "version": 1,
             "commande": commande, "params": params}
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/api/v1/commande",
        data=json.dumps(corps, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=5) as rep:
            brut = rep.read().decode("utf-8")
            return rep.status, json.loads(brut)
    except urllib.error.HTTPError as exc:
        brut = exc.read().decode("utf-8")
        try:
            return exc.code, json.loads(brut)
        except (json.JSONDecodeError, ValueError):
            return exc.code, None


class TestPromotionCibles(unittest.TestCase):
    def _demarrer_serveur(self, chemin: pathlib.Path, env: dict):
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        sock.close()
        srv = subprocess.Popen(
            [sys.executable, "-m", "tools.interfaces.console", "serve",
             "--hote", "127.0.0.1", "--port", str(port), "--socle", str(chemin)],
            cwd=str(RACINE), env=env, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
        limite = time.monotonic() + 8.0
        while time.monotonic() < limite:
            if srv.poll() is not None:
                self.fail(f"serveur HTTP arrêté au démarrage (code {srv.returncode})")
            try:
                statut, rep = _http_post(port, "sante", {})
                if statut == 200 and rep and rep.get("statut") == "ok":
                    return srv, port
            except Exception:  # noqa: BLE001 — le serveur n'écoute pas encore
                pass
            time.sleep(0.05)
        self._arreter_serveur(srv)
        self.fail("serveur HTTP non prêt")
        raise AssertionError

    @staticmethod
    def _arreter_serveur(srv: subprocess.Popen) -> None:
        if srv.poll() is None:
            srv.terminate()
            try:
                srv.wait(timeout=5)
            except subprocess.TimeoutExpired:
                srv.kill()
                srv.wait(timeout=5)

    def _enregistrer_corpus(self, env: dict) -> None:
        for texte in TEXTES:
            code, rep, err = _cli(["socle", "enregistrer", texte], env)
            self.assertEqual(code, 0, err)
            self.assertIsNotNone(rep, err)
            self.assertEqual(rep["statut"], "ok", err)

    def test_noyau_reference_git_extension_sidecar_et_re_promotion(self):
        with tempfile.TemporaryDirectory(prefix="drave_a247_noyau_") as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            env = _env_socle(chemin)
            self._enregistrer_corpus(env)
            self.assertFalse(sidecar.exists())

            code, rep, err = _cli(["socle", "version"], env)
            self.assertEqual(code, 0, err)
            d0 = rep["resultat"]["version_dictionnaire"]
            self.assertEqual(len(d0), 64)

            fait_json = json.dumps(FAIT, ensure_ascii=False)
            commande = [
                "promotion", "promouvoir",
                "--textes", json.dumps(TEXTES, ensure_ascii=False),
                "--ecart", "dragon", "--fait", fait_json,
                "--cible", "noyau", "--reference-git", "ref-a247",
            ]
            code, rep, err = _cli(commande, env)
            self.assertEqual(code, 0, err)
            self.assertIsNotNone(rep, err)
            self.assertEqual(rep["statut"], "ok", err)
            promo = rep["resultat"]
            self.assertTrue(promo["ok"])
            self.assertEqual(promo["reference_git"], "ref-a247")
            self.assertEqual(promo["patchs_resorbes"], 3)

            # `dictionnaire_apres` est un résumé {nom, version} ; le dictionnaire complet
            # est sous `resultat['dictionnaire']` (A247/A250).
            with self.subTest("dictionnaire_apres resume et dictionnaire complet"):
                self.assertEqual(set(promo["dictionnaire_apres"]), {"nom", "version"})
                self.assertIn("noyau", promo["dictionnaire"])
                self.assertIn("dragon", promo["dictionnaire"]["noyau"]["structures"])
                self.assertNotIn("dragon", promo["dictionnaire"]["nipada"]["contenus"])

            dico_apres = promo["dictionnaire"]
            self.assertIn("dragon", dico_apres["noyau"]["structures"])
            self.assertNotIn("dragon", dico_apres["nipada"]["contenus"])
            dico_avant = json.loads(DICO_D0.read_text(encoding="utf-8"))
            for bloc, cle in (("noyau", "structures"), ("nipada", "contenus")):
                ancienne = dico_avant[bloc][cle]
                nouvelle = dico_apres[bloc][cle]
                self.assertEqual(
                    nouvelle[:len(ancienne)], ancienne,
                    f"extension non conservatrice pour {bloc}.{cle}")
            self.assertEqual(
                [x for x in promo["reencodage"]
                 if x["fidele"] and x["patchs_apres"] <= x["patchs_avant"]
                 and x["taille_apres"] <= x["taille_avant"]],
                promo["reencodage"])

            self.assertTrue(sidecar.is_file())
            self.assertEqual(sidecar.stat().st_mode & 0o777, 0o600)
            side_dico = json.loads(sidecar.read_text(encoding="utf-8"))
            self.assertIn("dragon", side_dico["noyau"]["structures"])
            self.assertNotIn("dragon", side_dico["nipada"]["contenus"])
            d1 = promo["dictionnaire_apres"]["version"]
            self.assertNotEqual(d1, d0)
            code, rep, err = _cli(["socle", "version"], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["resultat"]["version_dictionnaire"], d1)

            octets_avant = sidecar.read_bytes()
            mode_avant = sidecar.stat().st_mode & 0o777
            mtime_avant = sidecar.stat().st_mtime_ns
            code, rep, err = _cli(commande, env)
            self.assertEqual(code, 3, err)
            self.assertIsNotNone(rep, err)
            self.assertEqual(rep["statut"], "refus", err)
            self.assertEqual(rep["refus"]["code"], "DEJA_PRESENT")
            self.assertEqual(sidecar.read_bytes(), octets_avant)
            self.assertEqual(sidecar.stat().st_mode & 0o777, mode_avant)
            self.assertEqual(sidecar.stat().st_mtime_ns, mtime_avant)

    def test_cibles_invalides_refusees_sans_ecriture_cli_et_http(self):
        with tempfile.TemporaryDirectory(prefix="drave_a247_cible_") as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "socle.jsonl"
            env = _env_socle(chemin)
            self._enregistrer_corpus(env)
            srv, port = self._demarrer_serveur(chemin, env)
            try:
                for cible in ("inconnue", "", None):
                    with self.subTest(cible=cible, voie="cli"):
                        avant = _instantane(dossier)
                        requete = {
                            "schema": "drave.commande", "version": 1,
                            "commande": "promotion.promouvoir",
                            "params": {"textes": TEXTES, "ecart": "dragon",
                                       "fait": FAIT, "cible": cible},
                        }
                        code, rep, err = _cli(
                            ["exec", "--requete", json.dumps(requete, ensure_ascii=False)],
                            env)
                        self.assertEqual(code, 3, err)
                        self.assertIsNotNone(rep, err)
                        self.assertEqual(rep["statut"], "refus", err)
                        self.assertEqual(rep["refus"]["code"], "CIBLE_INVALIDE")
                        self.assertEqual(_instantane(dossier), avant)

                    with self.subTest(cible=cible, voie="http"):
                        avant = _instantane(dossier)
                        statut, rep = _http_post(
                            port, "promotion.promouvoir",
                            {"textes": TEXTES, "ecart": "dragon",
                             "fait": FAIT, "cible": cible})
                        self.assertEqual(statut, 422)
                        self.assertIsNotNone(rep)
                        self.assertEqual(rep["statut"], "refus")
                        self.assertEqual(rep["refus"]["code"], "CIBLE_INVALIDE")
                        self.assertEqual(_instantane(dossier), avant)
            finally:
                self._arreter_serveur(srv)

    def test_reference_git_absente_non_textuelle_et_tres_longue(self):
        with tempfile.TemporaryDirectory(prefix="drave_a247_refgit_") as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "socle.jsonl"
            env = _env_socle(chemin)
            fait_json = json.dumps(FAIT, ensure_ascii=False)

            # 1) sans --reference-git : le résultat porte reference_git = None.
            textes = TEXTES_DRAGON + [TEXTE_A]
            code, rep, err = _cli([
                "promotion", "promouvoir",
                "--textes", json.dumps(textes, ensure_ascii=False),
                "--ecart", "dragon", "--fait", fait_json,
            ], env)
            self.assertEqual(code, 0, err)
            self.assertIsNotNone(rep, err)
            self.assertEqual(rep["statut"], "ok", err)
            self.assertIsNone(rep["resultat"]["reference_git"])

            # 2) types non textuels : refus nommé, jamais d'exception.
            srv, port = self._demarrer_serveur(chemin, env)
            try:
                cas = [
                    ("renard", {"commit": "ref-a247"}),
                    ("loup", ["ref-a247"]),
                    ("ours", 12345),
                ]
                for token, reference in cas:
                    with self.subTest(reference_git=reference):
                        textes_token = [
                            f"Le {token} dort.",
                            f"Le {token} mange.",
                            f"Le {token} est sur le toit.",
                        ]
                        statut, rep = _http_post(
                            port, "promotion.promouvoir",
                            {"textes": textes_token, "ecart": token,
                             "fait": FAIT, "reference_git": reference})
                        self.assertIsNotNone(rep, f"réponse non JSON (HTTP {statut})")
                        self.assertEqual(
                            rep.get("statut"), "refus",
                            f"reference_git={reference!r} : attendu refus nommé, "
                            f"obtenu statut={rep.get('statut')!r} HTTP={statut}")
                        self.assertNotEqual(statut, 200)
                        self.assertIn(
                            (rep.get("refus") or {}).get("code"),
                            ("PARAMS_INVALIDE", "REFERENCE_INVALIDE"))
            finally:
                self._arreter_serveur(srv)

            # 3) référence énorme (acceptée ou refus nommé, pas de crash).
            with self.subTest(reference_git="longue-100000"):
                reference_longue = "r" * 100_000
                textes_geant = [
                    "Le geant dort.",
                    "Le geant mange.",
                    "Le geant est sur le toit.",
                ]
                code, rep, err = _cli([
                    "promotion", "promouvoir",
                    "--textes", json.dumps(textes_geant, ensure_ascii=False),
                    "--ecart", "geant", "--fait", fait_json,
                    "--reference-git", reference_longue,
                ], env)
                self.assertIn(code, (0, 3), err)
                self.assertIsNotNone(rep, err)
                if code == 0:
                    self.assertEqual(rep["statut"], "ok", err)
                    self.assertEqual(
                        rep["resultat"]["reference_git"], reference_longue)
                else:
                    self.assertEqual(rep["statut"], "refus", err)
                    self.assertTrue((rep.get("refus") or {}).get("code"), err)

    def test_cible_par_defaut_nipada(self):
        with tempfile.TemporaryDirectory(prefix="drave_a247_defaut_") as d:
            chemin = pathlib.Path(d) / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            env = _env_socle(chemin)
            code, rep, err = _cli([
                "promotion", "promouvoir",
                "--textes", json.dumps(TEXTES, ensure_ascii=False),
                "--ecart", "dragon",
                "--fait", json.dumps(FAIT, ensure_ascii=False),
            ], env)
            self.assertEqual(code, 0, err)
            self.assertIsNotNone(rep, err)
            self.assertEqual(rep["statut"], "ok", err)
            promo = rep["resultat"]
            self.assertTrue(promo["ok"])
            self.assertIn("dragon", promo["dictionnaire"]["nipada"]["contenus"])
            self.assertNotIn("dragon", promo["dictionnaire"]["noyau"]["structures"])
            self.assertTrue(sidecar.is_file())
            self.assertEqual(sidecar.stat().st_mode & 0o777, 0o600)
            dico = json.loads(sidecar.read_text(encoding="utf-8"))
            self.assertIn("dragon", dico["nipada"]["contenus"])
            self.assertNotIn("dragon", dico["noyau"]["structures"])

    def test_deux_promotions_successives_processus_separes(self):
        textes_renard = [
            "Le renard dort.",
            "Le renard mange.",
            "Le renard est sur le toit.",
        ]
        corpus = TEXTES_DRAGON + textes_renard + [TEXTE_A]
        fait_json = json.dumps(FAIT, ensure_ascii=False)
        corpus_json = json.dumps(corpus, ensure_ascii=False)
        with tempfile.TemporaryDirectory(prefix="drave_a247_suite_") as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            env = _env_socle(chemin)

            code, rep, err = _cli([
                "promotion", "promouvoir",
                "--textes", corpus_json, "--ecart", "dragon",
                "--fait", fait_json, "--cible", "noyau",
            ], env)
            self.assertEqual(code, 0, err)
            self.assertIsNotNone(rep, err)
            self.assertEqual(rep["statut"], "ok", err)
            self.assertTrue(rep["resultat"]["ok"])

            code, rep, err = _cli([
                "promotion", "promouvoir",
                "--textes", corpus_json, "--ecart", "renard",
                "--fait", fait_json, "--cible", "nipada",
            ], env)
            self.assertEqual(code, 0, err)
            self.assertIsNotNone(rep, err)
            self.assertEqual(rep["statut"], "ok", err)
            promo2 = rep["resultat"]
            self.assertTrue(promo2["ok"])
            d2 = promo2["dictionnaire_apres"]["version"]
            self.assertEqual(sidecar.stat().st_mode & 0o777, 0o600)
            dico2 = json.loads(sidecar.read_text(encoding="utf-8"))
            self.assertIn("dragon", dico2["noyau"]["structures"])
            self.assertIn("renard", dico2["nipada"]["contenus"])
            self.assertNotIn("renard", dico2["noyau"]["structures"])
            self.assertNotIn("dragon", dico2["nipada"]["contenus"])
            self.assertEqual(dico2, promo2["dictionnaire"])

            code, rep, err = _cli(["socle", "version"], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["resultat"]["version_dictionnaire"], d2)
            code, rep, err = _cli([
                "socle", "version",
                "--dictionnaire", sidecar.read_text(encoding="utf-8"),
            ], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["resultat"]["version_dictionnaire"], d2)

            lignes = [ln for ln in chemin.read_text(encoding="utf-8").splitlines()
                      if ln.strip()]
            self.assertEqual(len(lignes), len(corpus))
            objets = [json.loads(ln) for ln in lignes]
            for obj in objets:
                self.assertEqual(obj["dictionnaire"]["version"], d2)
                self.assertNotIn(
                    "dragon", {p["ecart"] for p in obj["corps"]["patchs"]})
                self.assertNotIn(
                    "renard", {p["ecart"] for p in obj["corps"]["patchs"]})
            textes_decodes = set()
            for obj in objets:
                code, rep, err = _cli(["socle", "decoder", "--id", obj["id"]], env)
                self.assertEqual(code, 0, err)
                self.assertIsNotNone(rep, err)
                self.assertEqual(rep["statut"], "ok", err)
                textes_decodes.add(rep["resultat"]["texte"])
            self.assertEqual(textes_decodes, set(corpus))

    def test_controle_negatif_fait_invalide_sans_ecriture(self):
        with tempfile.TemporaryDirectory(prefix="drave_a247_negatif_") as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            env = _env_socle(chemin)
            self._enregistrer_corpus(env)
            self.assertFalse(sidecar.exists())
            avant = _instantane(dossier)
            code, rep, err = _cli([
                "promotion", "promouvoir",
                "--textes", json.dumps(TEXTES, ensure_ascii=False),
                "--ecart", "dragon",
                "--fait", json.dumps({"porte": True}, ensure_ascii=False),
                "--cible", "noyau",
            ], env)
            self.assertEqual(code, 3, err)
            self.assertIsNotNone(rep, err)
            self.assertEqual(rep["statut"], "refus", err)
            self.assertEqual(rep["refus"]["code"], "FAIT_INSUFFISANT")
            self.assertEqual(_instantane(dossier), avant)
            self.assertFalse(sidecar.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
