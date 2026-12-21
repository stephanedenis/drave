#!/usr/bin/env python3
"""porte_bloc_fonctionnel.py — porte shell P0 du contrat de bloc fonctionnel (P1–P6).

Vérifie, sans réseau :
  P1 équivalence : profil `matriciel` Rust == référence Python f64 ; profil `natif`
     événementiel == `matriciel` (même sortie bit à bit) ; A/B réel si la source locale
     `work/n2h/base-propre.drvm` est présente.
  P2 surface seule : un seul bloc dans le graphe, seules les surfaces exposées ; toute
     couche interne (`--couche h0`) ou inconnue est refusée nommément (code 3).
  P3 trace/rejeu : trace DRVF v4 de surface, SHA original == SHA rejeu, écart 0 ;
     trace altérée hors tolérance refusée.
  P4 substitution : POC Python `tools/bloc_fonctionnel.py --porte` (profils natif/matriciel)
     et même sortie natif/matriciel côté Rust.
  P5 contrôles négatifs : profil inconnu, entrée non finie, dimension fausse, tenseur
     absent/activation/dimension (tests Rust), trace version 99/tronquée (tests Rust).
  P6 non-fuite de surface : validation DRVM stricte (10 refus) et garde moteur/GGUF
     (tests Python/Rust existants).

Sortie : JSON strict si `--json CHEMIN`, puis dernière ligne « PORTE TENUE : ... ».
"""
from __future__ import annotations

import argparse
import json
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.bloc_fonctionnel_exec import (  # noqa: E402
    BINAIRE, SOURCE_MLP, ab_reel, ecrire_drvm_executable, executer_reference, lancer,
)
from tools import drvm  # noqa: E402


def _cmd(args: list[str], timeout: int = 600) -> tuple[int, str, str]:
    p = subprocess.run(args, cwd=str(RACINE), capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def _petit() -> list[dict]:
    return [
        {"nom": "h0", "activation": "relu",
         "poids": [[2.0, -1.0], [0.5, 1.0]], "biais": [0.0, 0.25]},
        {"nom": "h1", "activation": "identite",
         "poids": [[1.5, 2.0], [-1.0, 0.5]], "biais": [0.1, -0.2]},
    ]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Porte P0 bloc fonctionnel (P1–P6)")
    ap.add_argument("--json", dest="json_path")
    a = ap.parse_args(argv)
    details: dict[str, object] = {}
    echecs: list[str] = []

    # 0. binaire + tests Rust ciblés
    if not BINAIRE.exists():
        echecs.append(f"binaire Rust absent : {BINAIRE}")
    rc_rust, out_rust, err_rust = _cmd(
        ["cargo", "test", "--release", "--manifest-path", "drave-core/Cargo.toml",
         "bloc_fonctionnel"])
    m = re.search(r"(\d+) passed; (\d+) failed", out_rust + err_rust)
    passed = int(m.group(1)) if m else 0
    failed = int(m.group(2)) if m else 1
    details["rust"] = {"code": rc_rust, "passed": passed, "failed": failed}
    if rc_rust != 0 or failed != 0 or passed < 5:
        echecs.append(f"tests Rust bloc_fonctionnel : code {rc_rust}, {passed} passed, {failed} failed")

    # 1. tests Python P0 (valide DRVM strict, profil natif, CLI, A/B)
    rc_py, out_py, err_py = _cmd(
        [sys.executable, "-m", "unittest",
         "tools.tests.test_bloc_fonctionnel",
         "tools.tests.test_drvm_bloc_fonctionnel",
         "tools.tests.test_bloc_fonctionnel_executable"])
    m = re.search(r"Ran (\d+) tests", out_py + err_py)
    details["python"] = {"code": rc_py, "tests": int(m.group(1)) if m else 0}
    if rc_py != 0:
        echecs.append(f"tests Python P0 échoués (code {rc_py})")

    # 2. POC Python P1–P6
    rc_poc, out_poc, err_poc = _cmd([sys.executable, "tools/bloc_fonctionnel.py", "--porte"])
    details["poc"] = {"code": rc_poc, "ok": rc_poc == 0 and "code 0" in out_poc}
    if rc_poc != 0 or "code 0" not in out_poc:
        echecs.append("POC Python --porte non vert")

    # 3. petit bloc synthétique : P1/P2/P3/P5 côté CLI Rust
    p1 = p2 = p3 = p5 = False
    p2_detail: dict[str, object] = {}
    p3_detail: dict[str, object] = {}
    with tempfile.TemporaryDirectory(prefix="porte-bf-") as td:
        td = Path(td)
        modele = td / "petit.drvm"
        fixture = ecrire_drvm_executable(modele, _petit())
        entree = [0.5, -1.0]
        ref = executer_reference(_petit(), entree)
        with drvm.read_drvm(modele) as d:
            man = d.manifest
        blocs = man["graph"]["blocks"]
        bf = blocs[0]["bloc_fonctionnel"]
        p1 = bool(fixture["bloc"] == "b0" and len(blocs) == 1
                  and bf["surface_exposee"] == ["surface_entree", "surface_sortie"]
                  and bf["trace"] == {"surface": True, "interne": False}
                  and set(man["tensors"][n]["name"] for n in []) == set())
        trace = td / "surface.drvf"
        rc, out, err = lancer(BINAIRE, [
            "--drvm-bloc-executer", str(modele), "b0", "--entree", "0.5,-1.0",
            "--trace", str(trace)])
        if rc != 0:
            echecs.append(f"exécution petit bloc code {rc} : {err.strip()}")
        else:
            res = json.loads(out)
            mat = [float(v) for v in res["sortie"]]
            ecart_ref = max(abs(x - y) for x, y in zip(ref, mat))
            rc_n, out_n, err_n = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0", "--profil", "natif",
                "--entree", "0.5,-1.0"])
            nat = [float(v) for v in json.loads(out_n)["sortie"]] if rc_n == 0 else []
            ecart_nat = max((abs(x - y) for x, y in zip(mat, nat)), default=1.0)
            p1 = p1 and ecart_ref <= 1e-6 and rc_n == 0 and nat == mat and ecart_nat <= 1e-12
            p1_detail = {"ecart_ref": ecart_ref, "ecart_nat": ecart_nat,
                         "profil_matriciel": res["profil"], "profil_natif": "natif" if rc_n == 0 else "erreur"}

            # P2 : refus des couches internes / inconnues
            rc_h, _, err_h = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0", "--entree", "0.5,-1.0",
                "--couche", "h0"])
            rc_i, _, err_i = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0", "--entree", "0.5,-1.0",
                "--couche", "inconnue"])
            p2 = bool(rc_h == 3 and "couche non exposée" in err_h
                      and rc_i == 3 and "couche non exposée" in err_i)
            p2_detail = {"couche_h0_code": rc_h, "couche_h0_refus": "couche non exposée" in err_h,
                         "couche_inconnue_code": rc_i}

            # P3 : trace v4 + rejeu identique + trace altérée refusée
            brut = trace.read_bytes()
            trace_v4 = len(brut) >= 6 and brut[:4] == b"DRVF" and struct.unpack("<H", brut[4:6])[0] == 4
            rc_r, out_r, err_r = lancer(BINAIRE, [
                "--drvm-bloc-rejouer", str(modele), "b0", str(trace),
                "--trace-sortie", str(td / "surface2.drvf")])
            rep = json.loads(out_r) if rc_r == 0 else {}
            rc_rn, out_rn, err_rn = lancer(BINAIRE, [
                "--drvm-bloc-rejouer", str(modele), "b0", str(trace),
                "--profil", "natif", "--trace-sortie", str(td / "surface-nat.drvf")])
            rep_n = json.loads(out_rn) if rc_rn == 0 else {}
            # altération de la sortie tracée hors tolérance
            alt = bytearray(brut)
            p = len(alt) - 2 - 8
            v = struct.unpack("<d", alt[p:p + 8])[0] + 0.01
            alt[p:p + 8] = struct.pack("<d", v)
            ta = td / "altere.drvf"
            ta.write_bytes(alt)
            rc_a, _, err_a = lancer(BINAIRE, [
                "--drvm-bloc-rejouer", str(modele), "b0", str(ta)])
            p3 = bool(trace_v4 and rc_r == 0 and rep.get("trace_sha256_identique")
                      and rep.get("ecart_max", 1.0) <= 1e-9
                      and rc_rn == 0 and rep_n.get("trace_sha256_identique")
                      and rc_a == 3 and "rejeu hors tolérance" in err_a)
            p3_detail = {"trace_version": 4 if trace_v4 else None,
                         "sha_original": res.get("trace_sha256"),
                         "sha_rejeu": rep.get("trace_sha256_rejeu"),
                         "sha_identique": bool(rep.get("trace_sha256_identique")),
                         "natif_sha_identique": bool(rep_n.get("trace_sha256_identique")),
                         "altere_code": rc_a, "altere_refus": "rejeu hors tolérance" in err_a}

            # P5 : négatifs CLI
            rc_p, _, err_p = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0", "--profil", "inconnu",
                "--entree", "0.5,-1.0"])
            rc_d, _, err_d = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0", "--entree", "0.5"])
            rc_nan, _, err_nan = lancer(BINAIRE, [
                "--drvm-bloc-executer", str(modele), "b0", "--entree", "nan,1"])
            p5 = bool(rc_p == 3 and "profil inconnu" in err_p
                      and rc_d == 3 and "dimension d'entrée invalide" in err_d
                      and rc_nan == 3 and "entrée non finie" in err_nan)
        if not p1:
            echecs.append("P1 équivalence échouée")
        if not p2:
            echecs.append("P2 surface seule échouée")
        if not p3:
            echecs.append("P3 trace/rejeu échouée")
        if not p5:
            echecs.append("P5 contrôles négatifs CLI échoués")
        details["cli_synthetique"] = {"P1": p1, "P1_detail": p1_detail, "P2": p2,
                                      "P2_detail": p2_detail, "P3": p3,
                                      "P3_detail": p3_detail, "P5": p5,
                                      "fixture_sha256": fixture["sha256"]}

    # 4. A/B réel si la source locale est présente (sinon skip explicite)
    if SOURCE_MLP.exists() and BINAIRE.exists():
        try:
            reel = ab_reel()
            details["ab_reel"] = {"ok": reel["ok"],
                                  "ecart_max": reel["ecart_max_rust_vs_python"],
                                  "ecart_natif": reel["profil_natif"]["ecart_max_rust_vs_python"],
                                  "trace_sha256_identique": reel["trace_sha256_identique"],
                                  "sha_natif_identique": reel["profil_natif"]["sha_identique_au_matriciel"]}
            if not reel["ok"]:
                echecs.append("A/B réel MLP 224→2304→224 non vert")
        except Exception as e:  # pragma: no cover
            details["ab_reel"] = {"ok": False, "erreur": str(e)[:200]}
            echecs.append(f"A/B réel en erreur : {type(e).__name__}")
    else:
        details["ab_reel"] = {"ok": None, "skip": "source work/n2h/base-propre.drvm absente"}

    p6 = bool(rc_rust == 0 and rc_py == 0)
    p4 = bool(rc_poc == 0 and "code 0" in out_poc and p1)
    details["P1_equivalence"] = bool(p1)
    details["P2_surface_seule"] = bool(p2)
    details["P3_trace_rejeu"] = bool(p3)
    details["P4_substitution"] = p4
    details["P5_controles_negatifs"] = bool(p5)
    details["P6_non_fuite_surface"] = p6
    ok = not echecs and all([p1, p2, p3, p4, p5, p6])
    details["ok"] = ok
    details["echecs"] = echecs
    js = json.dumps(details, ensure_ascii=False, indent=1, allow_nan=False)
    json.loads(js, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    if a.json_path:
        p = Path(a.json_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(js + "\n", encoding="utf-8")
    if not ok:
        print("❌ porte bloc fonctionnel ROUGE : " + " ; ".join(echecs))
        return 1
    inv = (f"P1 équivalence (matriciel==réf, natif==matriciel) · P2 surface seule · "
           f"P3 trace/rejeu DRVF v4 SHA identique · P4 substitution · P5 refus nommés · "
           f"P6 non-fuite ; {passed} tests Rust ciblés, {details['python']['tests']} tests Python P0")
    print("PORTE TENUE : " + inv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
