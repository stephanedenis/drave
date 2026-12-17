#!/usr/bin/env python3
"""test_porte_n2.py — garde de la porte N2 (re-pin 2,6835, archive 2,7856).

Sans GPU par défaut : vérifie les constantes épinglées, les identités des checkpoints
(sha256, taille, sidecar) quand les artefacts locaux existent, le contrôle de permutation
(histogramme identique, mode identité), et les codes d'erreur rapides de la porte.
Avec `--integration` : exécute la porte complète par défaut (~57 s GPU) et vérifie le
JSON : val = val_bis = 2,6835, test = 2,7368, permutation > 100, non-régression tenue,
seuil 2,5 non atteint (manque 0,1835).
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

import tools.porte_n2 as pn  # noqa: E402


def test_constantes():
    assert pn.REF_PT == "work/n2-clean-nuit/142m_rope_8k.pt"
    assert pn.REF_SHA == "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f"
    assert pn.REF_OCTETS == 567785178 and pn.REF_PARAMS == 141935400
    assert pn.REF_VAL_1024 == 2.6835 and pn.REF_TEST_1024 == 2.7368
    assert pn.ARCHIVE_PT == "work/n2ac/propre512-8k.pt"
    assert pn.ARCHIVE_SHA == "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc"
    assert pn.ARCHIVE_VAL_1024 == 2.7856 and pn.ARCHIVE_TEST_1024 == 2.8566
    assert pn.reference_epinglee("active")["val"] == 2.6835
    assert pn.reference_epinglee("archive")["val"] == 2.7856
    assert pn.SEUIL_NR == 2.80 and pn.SEUIL_CHANTIER == 2.5
    assert abs((pn.REF_VAL_1024 - pn.SEUIL_CHANTIER) - 0.1835) < 1e-9
    assert pn.REF_VAL_1024 <= pn.SEUIL_NR
    assert pn.ARCHIVE_VAL_1024 <= pn.SEUIL_NR
    print("OK constantes : active 2,6835 (manque 0,1835), archive 2,7856, seuils 2,80/2,5")


def verifier_identite(ref: dict) -> bool:
    pt = RACINE / ref["pt"]
    if not pt.is_file():
        print(f"SKIP identité {ref['nom']} : {ref['pt']} absent (work/ non suivi)")
        return False
    assert pt.stat().st_size == ref["octets"], (ref["pt"], pt.stat().st_size, ref["octets"])
    assert pn.sha256(pt) == ref["sha256"], ref["pt"]
    side_pt = pt.with_name(pt.name + ".json")
    assert side_pt.is_file(), side_pt
    side = json.loads(side_pt.read_text(encoding="utf-8"))
    assert side.get("parametres") == ref["params"], side.get("parametres")
    assert side.get("window") == ref["window"], side.get("window")
    assert side.get("positions") == ref["positions"], side.get("positions")
    assert side.get("corpus") == ref["corpus"], side.get("corpus")
    return True


def test_identites():
    n = sum(1 for nom in ("active", "archive") if verifier_identite(pn.reference_epinglee(nom)))
    print(f"OK identités : {n}/2 checkpoint(s) local(aux) vérifié(s)")


def test_permutation():
    val = RACINE / pn.CORPUS / "val.txt"
    canal = RACINE / pn.CORPUS / "val.canal"
    if not (val.is_file() and canal.is_file()):
        print("SKIP permutation : corpus_propre absent")
        return
    src = val.read_bytes()
    ancien = os.environ.pop("N2_PERMUTATION", None)
    try:
        with tempfile.TemporaryDirectory() as d:
            d1 = pn.dossier_permute(pathlib.Path(d))
            perm = (d1 / "val.txt").read_bytes()
            assert len(perm) == len(src)
            assert sorted(perm) == sorted(src), "la permutation change le multiensemble"
            assert perm != src, "la permutation est l'identité"
            assert (d1 / "val.canal").read_bytes() == canal.read_bytes()
        os.environ["N2_PERMUTATION"] = "identite"
        with tempfile.TemporaryDirectory() as d:
            d2 = pn.dossier_permute(pathlib.Path(d))
            assert (d2 / "val.txt").read_bytes() == src, "le mode identité doit être l'identité"
    finally:
        if ancien is not None:
            os.environ["N2_PERMUTATION"] = ancien
        else:
            os.environ.pop("N2_PERMUTATION", None)
    print("OK permutation : même multiensemble, canal inchangé, mode identité = identité")


def lancer(args: list[str], env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", "tools/porte-n2.sh", *args], cwd=RACINE,
                          capture_output=True, text=True,
                          env={**os.environ, **(env or {})})


def test_cli_rapide():
    r = lancer(["--help"])
    assert r.returncode == 0, r.stdout + r.stderr
    assert "142m_rope_8k.pt" in r.stdout and "--archive" in r.stdout
    assert "2,6835" in r.stdout and "0,1835" in r.stdout
    if not ((RACINE / "work/n2ac/eval_longueurs.py").is_file()
            and (RACINE / pn.CORPUS / "val.txt").is_file()):
        print("OK CLI : --help seulement (artefacts locaux absents)")
        return
    r = lancer(["work/checkpoint-inexistant.pt", "--mode", "mesure"])
    assert r.returncode == 2, (r.returncode, r.stdout + r.stderr)
    assert "checkpoint absent" in r.stdout, r.stdout + r.stderr
    r = lancer(["--longueur", "512", "--sans-controle"])
    assert r.returncode == 2, (r.returncode, r.stdout + r.stderr)
    assert "seuils sont calibrés à 1 024" in r.stdout, r.stdout + r.stderr
    print("OK CLI : --help, checkpoint absent code 2, longueur non calibrée code 2")


def test_integration():
    if not (RACINE / "work/n2ac/eval_longueurs.py").is_file():
        print("SKIP intégration : mètre absent")
        return
    with tempfile.TemporaryDirectory() as d:
        sortie = pathlib.Path(d) / "porte.json"
        r = lancer(["--json", str(sortie)])
        assert r.returncode == 0, r.stdout + r.stderr
        donnees = json.loads(sortie.read_text(encoding="utf-8"))
        assert donnees["version"] == 2
        assert donnees["reference_active"]["val_1024"] == 2.6835
        assert donnees["checkpoint"]["reference_nom"] == "active"
        assert donnees["checkpoint"]["sidecar_conforme"] is True
        m = donnees["mesures"]
        assert m["val"] == m["val_bis"] == 2.6835, m
        assert m["test"] == 2.7368, m
        assert m["permute"] > pn.PERM_SEUIL, m
        v = donnees["verdict"]
        assert v["code"] == 0 and v["non_regression"] is True, v
        assert v["porte_chantier_atteinte"] is False, v
        assert v["manque_chantier"] == 0.1835, v
        assert "non-régression tenue" in r.stdout and "manque 0,1835" in r.stdout
        print("OK intégration : 2,6835 / test 2,7368 / permuté > 100 / manque 0,1835")


if __name__ == "__main__":
    test_constantes()
    test_identites()
    test_permutation()
    test_cli_rapide()
    if "--integration" in sys.argv:
        test_integration()
    print("PORTE N2 : garde verte")
