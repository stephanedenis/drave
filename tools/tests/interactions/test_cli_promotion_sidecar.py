#!/usr/bin/env python3
"""test_cli_promotion_sidecar.py — A124 : promotion CLI et sidecar `dico.json` inter-processus."""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
TEXTES_DRAGON = (
    "Le dragon dort.",
    "Le dragon mange.",
    "Le dragon est sur le toit.",
)
TEXTE_A = "Il est à Paris."
TEXTES = list(TEXTES_DRAGON) + [TEXTE_A]
FAIT = {"porte": True, "controle_negatif": "temoin"}


def _cli(args: list[str], env_extra: dict | None = None,
         cwd: pathlib.Path | str | None = None) -> tuple[int, dict | None, str]:
    env = dict(os.environ)
    for cle in ("DRAVE_SOCLE", "DRAVE_SESSIONS", "DRAVE_API_TOKEN"):
        env.pop(cle, None)
    if cwd is not None:
        pyr = env.get("PYTHONPATH")
        env["PYTHONPATH"] = str(RACINE) + (os.pathsep + pyr if pyr else "")
    if env_extra:
        env.update(env_extra)
    cmd = [sys.executable, "-m", "tools.interfaces.console", "--json"] + args
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=20,
                       cwd=str(cwd or RACINE), env=env)
    try:
        data = json.loads(r.stdout)
    except json.JSONDecodeError:
        data = None
    return r.returncode, data, r.stderr


def _version(rep: dict) -> tuple[str, str]:
    res = rep["resultat"]
    return res["nom"], res["version_dictionnaire"]


class TestCliPromotionSidecar(unittest.TestCase):
    def test_chaine_cli_promotion_et_sidecar(self):
        with tempfile.TemporaryDirectory(prefix="drave_cli_promo_") as d:
            chemin = pathlib.Path(d) / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            env = {"DRAVE_SOCLE": str(chemin)}

            # 1) D0 : 3 textes avec `dragon` + 1 texte avec `à` (accentué).
            objets = []
            for texte in TEXTES:
                code, rep, err = _cli(["socle", "enregistrer", texte], env)
                self.assertEqual(code, 0, err)
                self.assertIsNotNone(rep, err)
                self.assertEqual(rep["statut"], "ok", err)
                objets.append(rep["resultat"]["objet"])
            self.assertTrue(chemin.is_file())
            self.assertEqual(chemin.stat().st_mode & 0o777, 0o600)
            code, rep, err = _cli(["socle", "version"], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["statut"], "ok", err)
            # `socle-v1@D0` : la CLI expose le nom et la version du dictionnaire
            # dans deux champs distincts (`nom`, `version_dictionnaire`).
            nom, d0 = _version(rep)
            self.assertEqual(nom, "socle-v1")
            self.assertEqual(len(d0), 64)
            self.assertFalse(sidecar.exists())

            # 2) détection puis promotion de `dragon` : 3 patchs résorbés, sidecar D1.
            textes_json = json.dumps(TEXTES, ensure_ascii=False)
            code, rep, err = _cli(["promotion", "detecter", "--textes", textes_json], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["statut"], "ok", err)
            candidats = {c["ecart"]: c for c in rep["resultat"]["candidats"]}
            self.assertTrue(candidats["dragon"]["eligible"])
            self.assertEqual(candidats["dragon"]["n_contenus"], 3)
            self.assertFalse(candidats["à"]["eligible"])

            fait_json = json.dumps(FAIT, ensure_ascii=False)
            code, rep, err = _cli([
                "promotion", "promouvoir", "--textes", textes_json,
                "--ecart", "dragon", "--fait", fait_json,
            ], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["statut"], "ok", err)
            promo = rep["resultat"]
            self.assertTrue(promo["ok"])
            self.assertEqual(promo["patchs_resorbes"], 3)
            self.assertEqual(promo["patchs_avant"] - promo["patchs_apres"], 3)
            self.assertTrue(sidecar.is_file())
            self.assertEqual(sidecar.stat().st_mode & 0o777, 0o600)
            dico = json.loads(sidecar.read_text(encoding="utf-8"))
            self.assertIn("dragon", dico["nipada"]["contenus"])
            d1 = promo["dictionnaire_apres"]["version"]
            self.assertNotEqual(d1, d0)

            # 3) nouveau processus : D1 persistée, re-promotion et décodage D0 refusés.
            code, rep, err = _cli(["socle", "version"], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(_version(rep), ("socle-v1", d1))

            code, rep, err = _cli([
                "promotion", "promouvoir", "--textes", textes_json,
                "--ecart", "dragon", "--fait", fait_json,
            ], env)
            self.assertEqual(code, 3, err)
            self.assertEqual(rep["statut"], "refus", err)
            self.assertEqual(rep["refus"]["code"], "DEJA_PRESENT")

            objet_d0 = json.dumps(objets[0], ensure_ascii=False)
            code, rep, err = _cli(["socle", "decoder", "--objet", objet_d0], env)
            self.assertEqual(code, 3, err)
            self.assertEqual(rep["statut"], "refus", err)
            self.assertEqual(rep["refus"]["code"], "VERSION_DICTIONNAIRE")

            code, rep, err = _cli(
                ["socle", "enregistrer", "Le dragon est dans la maison."], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["statut"], "ok", err)
            enreg = rep["resultat"]
            self.assertEqual(enreg["patchs"], 0)
            self.assertEqual(enreg["version_dictionnaire"], d1)
            self.assertNotIn("dragon", [p["ecart"] for p in enreg["objet"]["corps"]["patchs"]])

            # 5) contrôles négatifs : fait insuffisant puis candidat unique `à`.
            octets_avant = sidecar.read_bytes()
            mtime_avant = sidecar.stat().st_mtime_ns
            code, rep, err = _cli([
                "promotion", "promouvoir",
                "--textes", json.dumps(["Le tigre dort.", "Le tigre mange."],
                                       ensure_ascii=False),
                "--ecart", "tigre",
                "--fait", json.dumps({"porte": True}, ensure_ascii=False),
            ], env)
            self.assertEqual(code, 3, err)
            self.assertEqual(rep["statut"], "refus", err)
            self.assertEqual(rep["refus"]["code"], "FAIT_INSUFFISANT")
            self.assertEqual(sidecar.read_bytes(), octets_avant)
            self.assertEqual(sidecar.stat().st_mtime_ns, mtime_avant)
            code, rep, err = _cli(["socle", "version"], env)
            self.assertEqual(code, 0, err)
            self.assertEqual(_version(rep), ("socle-v1", d1))

            code, rep, err = _cli([
                "promotion", "promouvoir",
                "--textes", json.dumps([TEXTE_A], ensure_ascii=False),
                "--ecart", "à", "--fait", fait_json,
            ], env)
            self.assertEqual(code, 3, err)
            self.assertEqual(rep["statut"], "refus", err)
            self.assertEqual(rep["refus"]["code"], "CANDIDAT_UNIQUE")
            self.assertEqual(sidecar.read_bytes(), octets_avant)
            self.assertEqual(sidecar.stat().st_mtime_ns, mtime_avant)

    def test_sans_socle_promotion_en_memoire_sans_sidecar(self):
        # 4) sans DRAVE_SOCLE : enregistrement et promotion restent en mémoire ;
        # aucun sidecar ni fichier n'est écrit, et un processus neuf reste en D0.
        with tempfile.TemporaryDirectory(prefix="drave_cli_promo_mem_") as d:
            dossier = pathlib.Path(d)
            code, rep, err = _cli(["socle", "enregistrer", "Le dragon dort."], cwd=dossier)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["statut"], "ok", err)
            d0 = rep["resultat"]["version_dictionnaire"]
            self.assertEqual(list(dossier.iterdir()), [])

            code, rep, err = _cli([
                "promotion", "promouvoir",
                "--textes", json.dumps(list(TEXTES_DRAGON), ensure_ascii=False),
                "--ecart", "dragon",
                "--fait", json.dumps(FAIT, ensure_ascii=False),
            ], cwd=dossier)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["statut"], "ok", err)
            promo = rep["resultat"]
            self.assertTrue(promo["ok"])
            self.assertEqual(promo["patchs_resorbes"], 3)
            self.assertNotEqual(promo["dictionnaire_apres"]["version"], d0)
            self.assertEqual(list(dossier.iterdir()), [])

            code, rep, err = _cli(["socle", "version"], cwd=dossier)
            self.assertEqual(code, 0, err)
            self.assertEqual(rep["resultat"]["version_dictionnaire"], d0)
            self.assertEqual(list(dossier.iterdir()), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
