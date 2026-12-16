#!/usr/bin/env python3
"""test_reports_json_valides.py — A241 : santé des JSON de résultats du dépôt.

Vérifie sans réécrire les fichiers que :
- tous les `reports/*.json` sont du JSON strict, objets ou listes, sans NaN/Infinity,
  sauf 3 fichiers hérités hors programme I explicitement listés (`NAN_CONNUS`) ;
- les JSON du programme I présents sont non vides, déterministes et portent une clé de mesure ;
- `verifier_json` détecte un JSON cassé ou scalaire nu et accepte un JSON valide.
"""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
# 3 résultats hérités hors programme I contiennent des NaN non standard (constat A241) :
NAN_CONNUS = {
    "atomes-prediction-mesures.json",
    "atomes-prediction.json",
    "ecart-natif-nipada.json",
}

# Fichiers et motifs du programme I attendus dans reports/.
ATTENDUS_PROGRAMME_I = (
    "rapport-i01-formats.json",
    "rapport-i05-modules.json",
    "rapport-i07-*.json",
    "rapport-i08-promotion.json",
    "rapport-i09*.json",
    "rapport-i12-adaptateurs.json",
    "i10*.json",
)

# Clés de mesure acceptées pour un résultat du programme I.
CLES_MESURE = {
    "ok", "mesures", "resultats", "controles", "parite_ok", "n_ok",
    "format", "version", "schema", "total", "bilan", "dispositif",
    "parite", "refus_ok", "securite_ok", "controle_negatif",
}


def _refuser_constante(texte: str):
    raise ValueError(f"constante JSON non standard : {texte}")


def verifier_json(chemin):
    """Charge un JSON strict et renvoie ses données ; lève ValueError si invalide.

    Refuse le JSON mal formé, les scalaires nus, NaN/Infinity et toute valeur
    non sérialisable en JSON standard (`allow_nan=False`).
    """
    p = pathlib.Path(chemin)
    try:
        texte = p.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"lecture impossible : {exc}") from exc
    try:
        donnees = json.loads(texte, parse_constant=_refuser_constante)
    except (json.JSONDecodeError, ValueError) as exc:
        raise ValueError(f"JSON invalide : {exc}") from exc
    if not isinstance(donnees, (dict, list)):
        raise ValueError(f"JSON scalaire nu : {type(donnees).__name__}")
    try:
        json.dumps(donnees, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"JSON non standard : {exc}") from exc
    return donnees


def _fichiers_programme_i():
    """Renvoie (présents triés, manquants listés) pour le programme I."""
    presents = set()
    for motif in ATTENDUS_PROGRAMME_I:
        presents.update((RACINE / "reports").glob(motif))
    presents = sorted(p for p in presents if p.is_file())

    manquants = []
    for motif in ATTENDUS_PROGRAMME_I:
        if not list((RACINE / "reports").glob(motif)):
            manquants.append(motif)
    return presents, manquants


class TestReportsJsonValides(unittest.TestCase):
    def test_tous_les_reports_json_sont_valides(self):
        fichiers = sorted((RACINE / "reports").glob("*.json"))
        self.assertGreater(len(fichiers), 0, "aucun JSON dans reports/")
        invalides = []
        for p in fichiers:
            try:
                verifier_json(p)
            except ValueError as exc:
                if p.name in NAN_CONNUS:
                    continue
                invalides.append(f"{p.name} ({exc})")
        self.assertEqual(
            invalides,
            [],
            f"{len(invalides)} JSON invalides sur {len(fichiers)} : "
            + ", ".join(invalides),
        )

    def test_programme_i_non_vide_deterministe_et_mesure(self):
        presents, manquants = _fichiers_programme_i()
        if manquants:
            # Signalé sans échouer, conformément à la mission.
            sys.stderr.write(
                "Programme I absent (signalé sans échec) : "
                + ", ".join(manquants)
                + "\n"
            )
        self.assertGreater(len(presents), 0, "aucun JSON du programme I présent")

        for p in presents:
            with self.subTest(fichier=p.name):
                d1 = verifier_json(p)
                d2 = verifier_json(p)
                self.assertTrue(d1, f"{p.name} est vide")
                self.assertEqual(
                    d1, d2, f"{p.name} n'est pas déterministe à la relecture"
                )
                if isinstance(d1, dict):
                    self.assertTrue(
                        CLES_MESURE.intersection(d1),
                        f"{p.name} sans clé de mesure parmi {sorted(CLES_MESURE)}",
                    )

    def test_controle_negatif_json_casse_et_scalaire_nu(self):
        with tempfile.TemporaryDirectory() as tmp:
            dossier = pathlib.Path(tmp)
            cas = {
                "casse.json": "{ ceci n'est pas du JSON",
                "scalaire.json": "42",
                "chaine.json": '"texte nu"',
                "nan.json": '{"mesure": NaN}',
                "inf.json": '{"mesure": Infinity}',
            }
            for nom, contenu in cas.items():
                p = dossier / nom
                p.write_text(contenu, encoding="utf-8")
                with self.subTest(cas=nom):
                    with self.assertRaises(ValueError):
                        verifier_json(p)

    def test_controle_positif_json_valide(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "valide.json"
            attendu = {"ok": True, "mesures": [1, 2, 3], "version": 1}
            p.write_text(
                json.dumps(attendu, ensure_ascii=False), encoding="utf-8"
            )
            self.assertEqual(verifier_json(p), attendu)


if __name__ == "__main__":
    unittest.main(verbosity=2)
