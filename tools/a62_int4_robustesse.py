#!/usr/bin/env python3
"""A6.2 — orchestrateur mince de robustesse int4 groupé G=32 (graine A, corpus FR B).

Réutilise le CLI existant `tools/a62_flux_int6.py` sans le modifier. Recalcule les
portes sur la référence f32 du même run (le CLI utilise SEUIL_PPL en dur) et agrège
les JSON en un JSON strict sans NaN/Inf.
"""
import argparse
import datetime
import json
import math
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLI = ROOT / "tools/a62_flux_int6.py"
OFFSETS = (0, 10_000, 20_000)
TAILLES = (2048, 512, 1024)
SEUIL_REL = 0.01
CONFIGS = (
    {"id": "A", "description": "autre graine de politique (seed=7), corpus anglais",
     "corpus": "data/corpus_en_val.txt", "seed": 7, "json": "mesure_A_seed7_en.json"},
    {"id": "B", "description": "autre corpus français, graine par défaut",
     "corpus": "data/corpus_fr_val.txt", "seed": None, "json": "mesure_B_seed20261218_fr.json"},
)


def verifier_prealable_corpus(chemin: pathlib.Path) -> dict | None:
    """Vérifie existence, tranches 0..2048 / 10000..10512 / 20000..21024 et UTF-8."""
    if not chemin.exists():
        return {"code": "PREALABLE_CORPUS_ABSENT", "message": str(chemin)}
    octets = chemin.read_bytes()
    besoin = max(o + t for o, t in zip(OFFSETS, TAILLES))
    if len(octets) < besoin:
        return {"code": "PREALABLE_CORPUS_SLICES",
                "message": f"{len(octets)} o < {besoin} o requis"}
    try:
        octets.decode("utf-8")
    except UnicodeDecodeError as exc:
        return {"code": "PREALABLE_CORPUS_NON_UTF8", "message": str(exc)[:160]}
    return None


def _charger_json_strict(chemin: pathlib.Path) -> dict:
    def _rejeter(constante: str):
        raise ValueError(f"constante non finie interdite: {constante}")
    texte = chemin.read_text(encoding="utf-8")
    return json.loads(texte, parse_constant=_rejeter)


def _refus_stderr(stderr: str) -> dict:
    m = re.search(r"REFUS\s+([A-Z0-9_]+)\s*:\s*(.*)", stderr or "")
    if m:
        return {"code": m.group(1), "message": m.group(2).strip()[:300]}
    return {"code": "ECHEC_CLI", "message": (stderr or "").strip()[-300:]}


def _resultat_refus(cfg: dict, code: str, message: str, commande: list[str]) -> dict:
    return {"id": cfg["id"], "description": cfg["description"], "statut": "REFUS",
            "corpus": cfg["corpus"], "graine_demandee": cfg["seed"],
            "commande": commande, "code_refus": code, "message_refus": message,
            "porte_atteinte": False, "verdict_nomme": f"REFUS_{code}",
            "negatifs_nommes": [f"REFUS_{code}"]}


def executer_config(cfg: dict, work_dir: pathlib.Path, python_exe: str,
                    timeout: float) -> dict:
    """Vérifie le préalable puis appelle le CLI existant et agrège le JSON du run."""
    prealable = verifier_prealable_corpus(ROOT / cfg["corpus"])
    if prealable is not None:
        return _resultat_refus(cfg, prealable["code"], prealable["message"], [])
    sortie = work_dir / cfg["json"]
    commande = [python_exe, str(CLI), "--mesure", "--json", str(sortie)]
    if cfg["seed"] is not None:
        commande += ["--seed", str(cfg["seed"])]
    commande += ["--corpus", cfg["corpus"]]
    try:
        proc = subprocess.run(commande, cwd=ROOT, capture_output=True,
                              text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return _resultat_refus(cfg, "TIMEOUT_CLI", f"> {timeout} s", commande)
    if proc.returncode != 0:
        refus = _refus_stderr(proc.stderr)
        return _resultat_refus(cfg, refus["code"], refus["message"], commande)
    if not sortie.exists():
        return _resultat_refus(cfg, "MESURE_SANS_JSON", str(sortie), commande)
    try:
        return analyser_mesure(cfg, sortie, commande)
    except (ValueError, KeyError, TypeError) as exc:
        return _resultat_refus(cfg, "JSON_INVALIDE", str(exc)[:300], commande)


def _pct(valeur: float, reference: float) -> float | None:
    return round((valeur - reference) / reference * 100.0, 4) if reference > 0 else None


def analyser_mesure(cfg: dict, chemin_json: pathlib.Path,
                    commande: list[str]) -> dict:
    """Recalcule les portes relatives à la référence f32 du même run."""
    d = _charger_json_strict(chemin_json)
    res = d["resultats"]
    ref = float(res["controle_f32_appris_top1"]["perplexite_test"])
    seuil = round(ref * (1.0 + SEUIL_REL), 6)
    r4 = res["int4_g32_appris_top1"]
    r2 = res["int2_g32_appris_top1"]
    ppl4 = float(r4["perplexite_test"])
    flux4 = int(r4["octets_experts_par_jeton"])
    flux_f32 = d["dispositif"]["flux_f32"]
    top2 = int(flux_f32["flux_top2_par_jeton"])
    seuil_flux = top2 / 10.0
    qualite_ok = bool(ppl4 <= seuil + 1e-9)
    flux_ok = bool(flux4 <= seuil_flux + 1e-9)
    porte = bool(qualite_ok and flux_ok)
    ppl2 = float(r2["perplexite_test"])
    int2_chute = bool(ppl2 > seuil + 1e-9)
    cli_r4 = r4
    cli_qual = bool(cli_r4.get("porte_qualite_ppl_le_1_01_fois_32_2952",
                               cli_r4.get("qualite_egale_vs_reference")))
    cli_porte = bool(cli_r4.get("porte_atteinte_qualite_et_flux_vs_top2_f32"))
    ctr = d.get("controles", {})
    cli_int2 = bool(ctr.get("quantification_grossiere_int2", {})
                    .get("chute_confirmee", False))
    negatifs: list[str] = []
    if not qualite_ok:
        negatifs.append("PORTE_NON_ATTEINTE_QUALITE")
    if not flux_ok:
        negatifs.append("PORTE_NON_ATTEINTE_FLUX")
    if not int2_chute:
        negatifs.append("CONTROLE_INT2_NON_CONCLUANT")
    if cli_qual != qualite_ok:
        negatifs.append("INCOHERENCE_SEUIL_QUALITE_CLI")
    if cli_porte != porte:
        negatifs.append("INCOHERENCE_PORTE_CLI")
    if cli_int2 != int2_chute:
        negatifs.append("INCOHERENCE_CONTROLE_INT2_CLI")
    if porte:
        verdict_nomme = "PORTE_ATTEINTE"
    elif not qualite_ok and not flux_ok:
        verdict_nomme = "PORTE_NON_ATTEINTE_QUALITE_ET_FLUX"
    elif not qualite_ok:
        verdict_nomme = "PORTE_NON_ATTEINTE_QUALITE"
    else:
        verdict_nomme = "PORTE_NON_ATTEINTE_FLUX"
    refus = ctr.get("refus", {})
    refus_nommes = bool(refus) and all(v.get("statut") != "ACCEPTE"
                                      for v in refus.values())
    try:
        json_rel = str(chemin_json.resolve().relative_to(ROOT))
    except ValueError:
        json_rel = str(chemin_json)
    return {
        "id": cfg["id"], "description": cfg["description"], "statut": "MESURE",
        "corpus": cfg["corpus"],
        "graine_politique": int(d["dispositif"]["politique"]["seed"]),
        "graine_demandee": cfg["seed"], "commande": commande,
        "json_mesure": json_rel, "duree_mesure_s": d.get("duree_mesure_s"),
        "reference_f32": {
            "perplexite_test": ref,
            "seuil_qualite_1_01_ref": seuil,
            "formule": "PPL_test <= 1,01 * PPL(f32 appris top-1 du même run)",
            "corpus_sha256_test": d["dispositif"]["corpus"]["sha256"]["test"],
        },
        "int4_g32": {
            "perplexite_test": ppl4,
            "ecart_ppl_vs_ref_pct": _pct(ppl4, ref),
            "ecart_relatif_ppl_vs_ref": r4.get(
                "ecart_relatif_ppl_vs_controle_f32_appris_top1"),
            "delta_nll_vs_ref": r4.get(
                "delta_nll_vs_controle_f32_appris_top1"),
            "flux_octets_par_jeton": flux4,
            "reference_top2_f32_par_jeton": top2,
            "ratio_flux_div_top2": round(top2 / flux4, 4),
            "ratio_flux_div_dense": r4.get("reduction_flux_vs_dense_f32"),
            "seuil_flux_allegement": seuil_flux,
            "qualite_ok": qualite_ok, "flux_ok": flux_ok,
            "porte_atteinte": porte,
        },
        "controle_int2": {
            "perplexite_test": ppl2,
            "ecart_ppl_vs_ref_pct": _pct(ppl2, ref),
            "chute_confirmee": int2_chute,
            "critere": f"PPL_int2 > {seuil}",
        },
        "cli": {
            "seuil_qualite_verdict": d.get("verdict", {}).get("seuil_qualite_ppl"),
            "seuil_qualite_mesure": d.get("verdict", {}).get(
                "seuil_qualite_ppl_mesure"),
            "booleen_qualite": cli_qual, "booleen_porte": cli_porte,
            "booleen_int2_chute": cli_int2,
            "coherent_qualite": cli_qual == qualite_ok,
            "coherent_porte": cli_porte == porte,
            "coherent_int2": cli_int2 == int2_chute,
        },
        "controles_cli": {
            "determinisme": ctr.get("determinisme", {}).get("deterministe"),
            "modele_original_intact": ctr.get("modele_original_intact"),
            "refus_tous_nommes": refus_nommes,
            "json_strict_serialisation": ctr.get("json_strict", {})
            .get("serialisation_stricte"),
            "split_fuite_octets": ctr.get("split", {}).get("fuite_octets"),
        },
        "verdict_nomme": verdict_nomme, "negatifs_nommes": negatifs,
    }


def verifier_fini(obj, chemin: str = "racine") -> None:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise ValueError(f"valeur non finie à {chemin}: {obj}")
    elif isinstance(obj, dict):
        for cle, val in obj.items():
            if not isinstance(cle, str):
                raise TypeError(f"clé non str à {chemin}: {cle!r}")
            verifier_fini(val, f"{chemin}.{cle}")
    elif isinstance(obj, (list, tuple)):
        for i, val in enumerate(obj):
            verifier_fini(val, f"{chemin}[{i}]")
    elif obj is None or isinstance(obj, (str, bool, int)):
        return
    else:
        raise TypeError(f"type non strict à {chemin}: {type(obj).__name__}")


def ecrire_json_strict(chemin: pathlib.Path, obj: dict) -> None:
    verifier_fini(obj)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False)
    def _rejeter(c: str):
        raise ValueError(f"constante non finie: {c}")
    json.loads(texte, parse_constant=_rejeter)
    chemin.write_text(texte + "\n", encoding="utf-8")


def orchestrer(configs: tuple = CONFIGS, work_dir: pathlib.Path | None = None,
               python_exe: str | None = None, timeout: float = 300.0) -> dict:
    work_dir = work_dir or (ROOT / "work/a6.2-int4-robustesse")
    python_exe = python_exe or sys.executable
    work_dir.mkdir(parents=True, exist_ok=True)
    resultats = [executer_config(dict(c), work_dir, python_exe, timeout)
                 for c in configs]
    mesures = [r for r in resultats if r["statut"] == "MESURE"]
    porte_ids = [r["id"] for r in mesures if r["int4_g32"]["porte_atteinte"]]
    refuses = [r["id"] for r in resultats if r["statut"] != "MESURE"]
    negatifs = [f"{r['id']}:{n}" for r in resultats
                for n in r.get("negatifs_nommes", [])]
    deux = len(resultats) == 2 and len(mesures) == 2 and len(porte_ids) == 2
    return {
        "schema": "drave.a6.2-int4-robustesse", "version": 1,
        "date": datetime.date.today().isoformat(), "ligne": "A6.2",
        "titre": ("A6.2 — robustesse de int4 groupé G=32 : autre graine (A) "
                  "et autre corpus français (B)"),
        "dispositif": {
            "outil_reutilise": "tools/a62_flux_int6.py (non modifié)",
            "orchestrateur": "tools/a62_int4_robustesse.py",
            "modele": "work/n2h/base-propre.drvm",
            "corpus": list(dict.fromkeys(c["corpus"] for c in configs)),
            "tranches_octets": {"train": [0, 2048], "dev": [10000, 10512],
                                "test": [20000, 21024]},
            "seq": 128, "device": "cpu",
            "seuil_qualite": "PPL_int4 <= 1,01 * PPL_f32_appris_top1 du même run",
            "seuil_flux": "flux <= 931737,6 o/jeton ou ratio / top-2 f32 >= 10",
        },
        "configuration": {
            "A": "autre graine de politique (--seed 7), corpus data/corpus_en_val.txt",
            "B": "autre corpus français data/corpus_fr_val.txt (graine par défaut)",
        },
        "commandes_pre_enregistrees": [
            "~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json "
            "work/a6.2-int4-robustesse/mesure_A_seed7_en.json --seed 7 "
            "--corpus data/corpus_en_val.txt",
            "~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json "
            "work/a6.2-int4-robustesse/mesure_B_seed20261218_fr.json "
            "--corpus data/corpus_fr_val.txt",
        ],
        "resultats": resultats,
        "verdict_global": {
            "critere": "porte tenue ssi qualité (PPL <= 1,01 x réf f32 du run) "
                       "ET flux (<= 931737,6 o ou ratio >= 10) ET mesure non refusée",
            "porte_tient_sur_les_deux": bool(deux),
            "configurations_porte_atteinte": porte_ids,
            "configurations_en_negatif_ou_refus": [r["id"] for r in resultats
                                                   if r["id"] not in porte_ids],
            "configurations_refusees": refuses,
            "negatifs_nommes": negatifs,
            "note": (f"{len(porte_ids)}/2 configuration(s) satisfont la porte "
                     + ("; négatifs : " + ", ".join(negatifs) if negatifs else "")),
        },
        "limites": [
            "petit modèle local 11,8 M (6 blocs, 8 experts, top-2), pas le 30B",
            "quantification post-entraînement (PTQ) sans calibration ni réentraînement",
            "1 024 jetons de test par configuration (8 séquences de 128), un seul corpus par config",
            "le CLI --seed ne modifie pas les poids de la politique (init zéro, Adam pleine passe "
            "déterministe) : A reproduit exactement les métriques de la référence, seule la graine "
            "du bootstrap change ; la robustesse à une vraie variation de politique n'est pas testée",
            "le CLI utilise SEUIL_PPL en dur (32,618152) pour ses booléens qualité/porte et int2 ; "
            "en FR il déclare à tort qualité/porte vraies et int2 non concluant ; l'orchestrateur "
            "recalcule relativement à la référence f32 du même run",
            "le contrôle reference_f32 du CLI est calibré sur le corpus anglais et vaut faux en FR ; "
            "il n'est pas utilisé comme critère de verdict ici",
            "le flux est un compte d'octets, pas une mesure matérielle (latence, bande passante, lots)",
            "corpus FR court (231 694 octets) et très prévisible (PPL f32 de référence 3,9254) : "
            "la marge relative qualité y est plus fragile (+1,64 % pour int4 G=32)",
        ],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — robustesse int4 groupé G=32 (graine A, corpus FR B)")
    ap.add_argument("--json", type=pathlib.Path,
                    default=ROOT / "reports/a6.2-int4-robustesse.json")
    ap.add_argument("--work-dir", type=pathlib.Path,
                    default=ROOT / "work/a6.2-int4-robustesse")
    ap.add_argument("--python", default=sys.executable)
    ap.add_argument("--timeout", type=float, default=300.0)
    args = ap.parse_args(argv)
    work_dir = args.work_dir if args.work_dir.is_absolute() else ROOT / args.work_dir
    r = orchestrer(work_dir=work_dir, python_exe=args.python, timeout=args.timeout)
    ecrire_json_strict(args.json, r)
    for c in r["resultats"]:
        if c["statut"] == "MESURE":
            i4 = c["int4_g32"]
            i2 = c["controle_int2"]
            print(f"{c['id']} {c['corpus']} seed={c['graine_politique']} : "
                  f"ref_f32={c['reference_f32']['perplexite_test']} "
                  f"seuil={c['reference_f32']['seuil_qualite_1_01_ref']} | "
                  f"int4_g32 PPL={i4['perplexite_test']} "
                  f"({i4['ecart_ppl_vs_ref_pct']:+.2f}%) "
                  f"flux={i4['flux_octets_par_jeton']} "
                  f"÷top2={i4['ratio_flux_div_top2']} | "
                  f"qualité={i4['qualite_ok']} flux={i4['flux_ok']} "
                  f"porte={i4['porte_atteinte']} | int2 PPL={i2['perplexite_test']} "
                  f"chute={i2['chute_confirmee']} | {c['verdict_nomme']} "
                  f"négatifs={c['negatifs_nommes']}")
        else:
            print(f"{c['id']} REFUS {c['code_refus']} : {c['message_refus']}")
    print("GLOBAL :", r["verdict_global"]["note"],
          "| porte_tient_sur_les_deux =",
          r["verdict_global"]["porte_tient_sur_les_deux"])
    print("JSON strict :", args.json)
    return 0 if not r["verdict_global"]["configurations_refusees"] else 2


if __name__ == "__main__":
    sys.exit(main())
