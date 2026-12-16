#!/usr/bin/env python3
"""test_concurrence_promotion_processus.py — A183 : concurrence inter-processus de la promotion.

Deux processus CLI (`python3 -m tools.interfaces.console --json promotion promouvoir ...`)
opèrent sur le même `DRAVE_SOCLE` (JSONL + sidecar `socle.jsonl.dico.json`) et promeuvent
deux écarts différents (`zorgon`, `plimbluk`) d'un corpus déterministe de 9 textes.

Le verrou `_VERROU_SOCLE` de `commandes.py` est un `threading.Lock` (intra-processus) ; la
séquence promotion -> `_reecrire_objets_promus` -> `_ecrire_dictionnaire_actif` n'est pas
sérialisée entre processus. Comportement réel attendu et nommé :
  * les deux processus peuvent rendre `ok` alors qu'un seul des deux écarts survit dans le
    sidecar et le JSONL (perte silencieuse / mise à jour perdue) ;
  * un processus peut échouer par un refus métier nommé (`REENCODAGE_NON_VERIFIE`) ;
  * si les deux promotions se sérialisent, les deux écarts survivent.
Le test n'exige donc pas 2/2 en concurrence : il exige 1 ou 2 `ok`, aucun `ERREUR_INTERNE`
ni exception, et surtout un état final **cohérent** (sidecar valide, JSONL lisible, versions
identiques, tous les objets décodables sous le dictionnaire actif final et fidèles au corpus).
Une corruption de cet état est un bug réel et fait échouer le test. Un témoin séquentiel
exige 2/2, et un contrôle négatif avec fait vide exige un refus nommé sans toucher aux fichiers.
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from contextlib import contextmanager

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interactions.socle import valide_dictionnaire, version_dictionnaire  # noqa: E402

TOKENS = ("zorgon", "plimbluk", "vrakthar")
ECARTS_CONCURRENTS = ("zorgon", "plimbluk")
TEXTES_PAR_TOKEN = {
    token: (
        f"Le {token} dort.",
        f"Le {token} mange.",
        f"Le {token} est sur le toit.",
    )
    for token in TOKENS
}
TEXTES = [texte for token in TOKENS for texte in TEXTES_PAR_TOKEN[token]]
FAIT = {"porte": True, "controle_negatif": "temoin"}
# Refus nommés qui signaleraient une corruption ou une exception, jamais un aléa de course.
CODES_ETAT_CORROMPU = {
    "ERREUR_INTERNE", "SOCLE_CORROMPU", "DICTIONNAIRE_INVALIDE",
    "DICTIONNAIRE_ACTIF_INVALIDE", "OBJET_INVALIDE", "HASH_INVALIDE",
}


def _requete(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1,
            "commande": commande, "params": params}


@contextmanager
def _routeur_sur(chemin: pathlib.Path):
    """Pointe le routeur en cours vers ce socle temporaire, puis restaure l'état global."""
    ancien = C._SOCLE_PATH
    C.configurer(socle_path=str(chemin))
    try:
        yield
    finally:
        C.configurer(socle_path=ancien or "")


def _preparer_corpus(chemin: pathlib.Path) -> None:
    """Enregistre les 9 textes via le routeur ; chaque texte porte exactement un patch."""
    with _routeur_sur(chemin):
        for texte in TEXTES:
            rep = C.executer(_requete("socle.enregistrer", {"texte": texte}))
            if rep.get("statut") != "ok":
                raise AssertionError(f"préparation du corpus échouée pour {texte!r} : {rep}")
            resultat = rep["resultat"]
            if resultat.get("patchs") != 1:
                raise AssertionError(
                    f"corpus non déterministe pour {texte!r} : 1 patch attendu, "
                    f"obtenu {resultat.get('patchs')}"
                )


def _environnement(chemin: pathlib.Path) -> dict:
    env = dict(os.environ)
    for cle in ("DRAVE_SOCLE", "DRAVE_SESSIONS", "DRAVE_API_TOKEN"):
        env.pop(cle, None)
    env["DRAVE_SOCLE"] = str(chemin)
    return env


def _arguments_promouvoir(ecart: str, fait: dict) -> list[str]:
    return [
        "promotion", "promouvoir",
        "--texte", *TEXTES_PAR_TOKEN[ecart],
        "--ecart", ecart,
        "--fait", json.dumps(fait, ensure_ascii=False),
    ]


def _lancer(env: dict, ecart: str, fait: dict) -> subprocess.Popen:
    cmd = [sys.executable, "-m", "tools.interfaces.console", "--json"]
    cmd += _arguments_promouvoir(ecart, fait)
    return subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, cwd=str(RACINE), env=env)


def _cli(args: list[str], env: dict) -> tuple[int, dict | None, str, str]:
    cmd = [sys.executable, "-m", "tools.interfaces.console", "--json"] + args
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=20,
                       cwd=str(RACINE), env=env)
    try:
        data = json.loads(r.stdout)
    except json.JSONDecodeError:
        data = None
    return r.returncode, data, r.stdout, r.stderr


def _reponse_processus(proc: subprocess.Popen) -> tuple[int, dict | None, str, str]:
    stdout, stderr = proc.communicate(timeout=20)
    try:
        data = json.loads(stdout)
    except json.JSONDecodeError:
        data = None
    return proc.returncode, data, stdout, stderr


class TestConcurrencePromotionProcessus(unittest.TestCase):
    def _verifier_etat_coherent(self, chemin: pathlib.Path) -> tuple[dict, str, list[dict]]:
        """Vérifie sidecar, JSONL, versions et décodage de tous les objets sous le dictionnaire actif."""
        sidecar = pathlib.Path(str(chemin) + ".dico.json")
        self.assertTrue(sidecar.is_file(), "sidecar du dictionnaire attendu après promotion")
        self.assertEqual(sidecar.stat().st_mode & 0o777, 0o600)
        brut_sidecar = sidecar.read_text(encoding="utf-8")
        try:
            dico = json.loads(brut_sidecar)
        except (json.JSONDecodeError, ValueError) as exc:
            self.fail(f"BUG sidecar illisible : JSON valide attendu, "
                      f"obtenu {brut_sidecar[:200]!r} ({exc})")
        try:
            valide_dictionnaire(dico)
        except Exception as exc:  # noqa: BLE001 — toute invalidité du sidecar est un bug
            self.fail(f"BUG sidecar invalide sous valide_dictionnaire : {exc}")
        version_sidecar = version_dictionnaire(dico)

        with _routeur_sur(chemin):
            rep_version = C.executer(_requete("socle.version", {}))
            self.assertEqual(
                rep_version.get("statut"), "ok",
                f"BUG socle.version en échec : {rep_version}",
            )
            version_active = rep_version["resultat"]["version_dictionnaire"]
            self.assertEqual(
                version_active, version_sidecar,
                "BUG version incohérente : dictionnaire actif != sidecar "
                f"({version_active} != {version_sidecar})",
            )

            try:
                texte_jsonl = chemin.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                self.fail(f"BUG JSONL illisible : {exc}")
            lignes = [ligne for ligne in texte_jsonl.splitlines() if ligne.strip()]
            self.assertEqual(
                len(lignes), len(TEXTES),
                f"BUG JSONL : {len(TEXTES)} objets attendus, {len(lignes)} obtenus",
            )
            objets: list[dict] = []
            for numero, ligne in enumerate(lignes, start=1):
                try:
                    obj = json.loads(ligne)
                except (json.JSONDecodeError, ValueError) as exc:
                    self.fail(f"BUG JSONL ligne {numero} illisible : {exc}")
                self.assertIsInstance(obj, dict,
                                      f"BUG JSONL ligne {numero} : objet JSON attendu")
                dref = obj.get("dictionnaire") or {}
                self.assertEqual(
                    dref.get("version"), version_active,
                    f"BUG JSONL ligne {numero} : référence de dictionnaire non active "
                    f"({dref.get('version')} != {version_active})",
                )
                objets.append(obj)

            ids = [obj.get("id") for obj in objets]
            self.assertEqual(len(ids), len(set(ids)),
                             "BUG JSONL : identifiants d'objets dupliqués")

            textes_decodes: list[str] = []
            for numero, obj in enumerate(objets, start=1):
                rep = C.executer(_requete("socle.decoder", {"objet": obj}))
                self.assertEqual(
                    rep.get("statut"), "ok",
                    f"BUG objet JSONL ligne {numero} non décodable sous le dictionnaire "
                    f"actif final : {rep}",
                )
                self.assertTrue(rep["resultat"].get("ok"))
                textes_decodes.append(rep["resultat"]["texte"])

        self.assertEqual(
            sorted(textes_decodes), sorted(TEXTES),
            "BUG textes décodés sous le dictionnaire actif final != corpus enregistré "
            f"(obtenu {sorted(textes_decodes)})",
        )
        return dico, version_active, objets

    def test_deux_processus_promotion_concurrente(self):
        with tempfile.TemporaryDirectory(prefix="drave_concurrence_promo_") as d:
            chemin = pathlib.Path(d) / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            _preparer_corpus(chemin)
            env = _environnement(chemin)
            self.assertFalse(sidecar.exists())

            # Lancement des deux sous-processus sur le même DRAVE_SOCLE.
            proc_zorgon = _lancer(env, "zorgon", FAIT)
            proc_plimbluk = _lancer(env, "plimbluk", FAIT)
            resultats = {
                "zorgon": _reponse_processus(proc_zorgon),
                "plimbluk": _reponse_processus(proc_plimbluk),
            }

            n_ok = 0
            promus_ok: set[str] = set()
            for ecart in ECARTS_CONCURRENTS:
                code, rep, stdout, stderr = resultats[ecart]
                with self.subTest(ecart=ecart):
                    self.assertNotIn("Traceback", stderr,
                                     f"exception Python dans le processus {ecart} : {stderr}")
                    self.assertIsNotNone(
                        rep, f"réponse JSON illisible pour {ecart} : {stdout!r} ; stderr={stderr!r}")
                    statut = rep.get("statut")
                    if statut == "ok":
                        self.assertEqual(code, 0, f"code console attendu 0 pour {ecart}")
                        self.assertTrue((rep.get("resultat") or {}).get("ok"))
                        n_ok += 1
                        promus_ok.add(ecart)
                    else:
                        self.assertEqual(
                            statut, "refus",
                            f"BUG statut inattendu pour {ecart} : {rep}",
                        )
                        self.assertEqual(code, 3,
                                         f"code console attendu 3 pour un refus ({ecart})")
                        refus = rep.get("refus") or {}
                        code_refus = refus.get("code")
                        self.assertIsInstance(code_refus, str)
                        self.assertTrue(code_refus, "refus nommé attendu (code non vide)")
                        self.assertNotIn(
                            code_refus, CODES_ETAT_CORROMPU,
                            f"BUG refus de corruption/erreur pour {ecart} : {rep}",
                        )

            # A190 : le verrou inter-processus sérialise les promotions ; les deux réussissent.
            self.assertEqual(n_ok, 2, f"2 promotions attendues après verrou A190 : {n_ok}")
            self.assertEqual(promus_ok, set(ECARTS_CONCURRENTS))

            dico, _version, _objets = self._verifier_etat_coherent(chemin)
            presents = {
                ecart for ecart in ECARTS_CONCURRENTS
                if ecart in dico["nipada"]["contenus"]
            }
            self.assertEqual(
                presents, set(ECARTS_CONCURRENTS),
                "BUG les deux tokens promus doivent persister après verrou A190",
            )
            self.assertNotIn("vrakthar", dico["nipada"]["contenus"],
                             "BUG token non promu présent dans le dictionnaire actif")
            self.assertTrue(
                presents.issubset(promus_ok),
                f"BUG promotion refusée mais persistée : présents={presents}, ok={promus_ok}",
            )
            # A190 : plus de perte silencieuse ; les deux promotions persistent et l'état
            # reste cohérent/décodable sous le dictionnaire final.

    def test_sequentiel_deux_processus_deux_succes(self):
        with tempfile.TemporaryDirectory(prefix="drave_sequentiel_promo_") as d:
            chemin = pathlib.Path(d) / "socle.jsonl"
            _preparer_corpus(chemin)
            env = _environnement(chemin)

            for ecart in ECARTS_CONCURRENTS:
                code, rep, stdout, stderr = _cli(
                    _arguments_promouvoir(ecart, FAIT), env)
                self.assertEqual(code, 0, f"{ecart} : {stdout!r} {stderr!r}")
                self.assertIsNotNone(rep, stdout)
                self.assertEqual(rep.get("statut"), "ok", rep)
                promo = rep["resultat"]
                self.assertTrue(promo.get("ok"))
                self.assertEqual(promo.get("patchs_resorbes"), 3)

            dico, _version, objets = self._verifier_etat_coherent(chemin)
            contenus = dico["nipada"]["contenus"]
            self.assertIn("zorgon", contenus)
            self.assertIn("plimbluk", contenus)
            self.assertNotIn("vrakthar", contenus)
            self.assertEqual(len(objets), len(TEXTES))

    def test_negatif_fait_vide_concurrent_refus_sans_modification(self):
        with tempfile.TemporaryDirectory(prefix="drave_negatif_promo_") as d:
            chemin = pathlib.Path(d) / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            _preparer_corpus(chemin)
            env = _environnement(chemin)
            self.assertFalse(sidecar.exists())
            with _routeur_sur(chemin):
                version_avant = C.executer(
                    _requete("socle.version", {}))["resultat"]["version_dictionnaire"]
            octets_avant = chemin.read_bytes()
            mtime_avant = chemin.stat().st_mtime_ns

            # Fait vide = absence de preuve mesurée (`--fait` est requis par la CLI,
            # le refus métier nommé attendu est FAIT_INSUFFISANT).
            proc_zorgon = _lancer(env, "zorgon", fait={})
            proc_plimbluk = _lancer(env, "plimbluk", fait={})
            for ecart, proc in (("zorgon", proc_zorgon), ("plimbluk", proc_plimbluk)):
                code, rep, stdout, stderr = _reponse_processus(proc)
                with self.subTest(ecart=ecart):
                    self.assertNotIn("Traceback", stderr, stderr)
                    self.assertIsNotNone(rep, f"réponse JSON illisible : {stdout!r} {stderr!r}")
                    self.assertEqual(code, 3, rep)
                    self.assertEqual(rep.get("statut"), "refus", rep)
                    self.assertEqual((rep.get("refus") or {}).get("code"),
                                     "FAIT_INSUFFISANT", rep)

            self.assertFalse(sidecar.exists(), "sidecar ne doit pas être créé après refus")
            self.assertEqual(chemin.read_bytes(), octets_avant,
                             "JSONL modifié malgré le refus")
            self.assertEqual(chemin.stat().st_mtime_ns, mtime_avant,
                             "mtime du JSONL modifié malgré le refus")
            with _routeur_sur(chemin):
                version_apres = C.executer(
                    _requete("socle.version", {}))["resultat"]["version_dictionnaire"]
            self.assertEqual(version_apres, version_avant)


if __name__ == "__main__":
    unittest.main(verbosity=2)
