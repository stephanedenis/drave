#!/usr/bin/env python3
"""A6.2 — orchestrateur mince de robustesse int4 groupé G=32 sur second corpus anglais.

Réutilise le CLI existant `tools/a62_flux_int6.py` sans le modifier. Vérifie le
préalable corpus, lance la mesure `data/wikitext2_test.txt`, puis le repli
`data/corpus_en.txt` seulement si le premier échoue ou est trop court. Recalcule
les portes sur la référence f32 du même run et agrège un JSON strict sans NaN/Inf.
"""
import argparse
import datetime
import hashlib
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
SEUIL_FLUX = 931_737.6
CONFIGS = (
    {"id": "W", "role": "principal", "corpus": "data/wikitext2_test.txt",
     "mesure": "mesure_wikitext2.json",
     "description": "second corpus anglais wikitext2_test.txt"},
    {"id": "E", "role": "second_choix", "corpus": "data/corpus_en.txt",
     "mesure": "mesure_corpus_en.json",
     "description": "repli corpus_en.txt (si le principal échoue ou est trop court)"},
)


def verifier_prealable_corpus(chemin: pathlib.Path) -> dict | None:
    """Vérifie existence, tranches 0..2048 / 10000..10512 / 20000..21024 et UTF-8."""
    if not chemin.exists():
        return {"code": "PREALABLE_CORPUS_ABSENT", "message": str(chemin)}
    taille = chemin.stat().st_size
    besoin = max(o + t for o, t in zip(OFFSETS, TAILLES))
    if taille < besoin:
        return {"code": "PREALABLE_CORPUS_SLICES",
                "message": f"{taille} o < {besoin} o requis"}
    try:
        with chemin.open("r", encoding="utf-8") as flux:
            while flux.read(1 << 20):
                pass
    except UnicodeDecodeError as exc:
        return {"code": "PREALABLE_CORPUS_NON_UTF8", "message": str(exc)[:160]}
    return None


def sha256_fichier(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with chemin.open("rb") as flux:
        for bloc in iter(lambda: flux.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def _charger_json_strict(chemin: pathlib.Path) -> dict:
    def _rejeter(constante: str):
        raise ValueError(f"constante non finie interdite: {constante}")
    return json.loads(chemin.read_text(encoding="utf-8"), parse_constant=_rejeter)


def _refus_stderr(stderr: str) -> dict:
    m = re.search(r"REFUS\s+([A-Z0-9_]+)\s*:\s*(.*)", stderr or "")
    if m:
        return {"code": m.group(1), "message": m.group(2).strip()[:300]}
    return {"code": "ECHEC_CLI", "message": (stderr or "").strip()[-300:]}


def _resultat_refus(cfg: dict, code: str, message: str, commande: list[str]) -> dict:
    return {"id": cfg["id"], "role": cfg["role"], "description": cfg["description"],
            "statut": "REFUS", "corpus": cfg["corpus"], "commande": commande,
            "code_refus": code, "message_refus": message,
            "porte_atteinte": False, "verdict_nomme": f"REFUS_{code}",
            "negatifs_nommes": [f"REFUS_{code}"]}


def _pct(valeur: float, reference: float) -> float | None:
    return round((valeur - reference) / reference * 100.0, 4) if reference > 0 else None


def analyser_mesure(cfg: dict, chemin_json: pathlib.Path,
                    commande: list[str], json_reutilise: bool = False) -> dict:
    """Recalcule les portes relatives à la référence f32 du même run."""
    d = _charger_json_strict(chemin_json)
    res = d["resultats"]
    ref = float(res["controle_f32_appris_top1"]["perplexite_test"])
    seuil = round(ref * (1.0 + SEUIL_REL), 6)
    r4 = res["int4_g32_appris_top1"]
    r2 = res["int2_g32_appris_top1"]
    ppl4 = float(r4["perplexite_test"])
    flux4 = int(r4["octets_experts_par_jeton"])
    top2 = int(d["dispositif"]["flux_f32"]["flux_top2_par_jeton"])
    seuil_flux = top2 / 10.0
    qualite_ok = bool(ppl4 <= seuil + 1e-9)
    flux_ok = bool(flux4 <= seuil_flux + 1e-9)
    porte = bool(qualite_ok and flux_ok)
    ppl2 = float(r2["perplexite_test"])
    int2_chute = bool(ppl2 > seuil + 1e-9)
    cli_qual = bool(r4.get("porte_qualite_ppl_le_1_01_fois_32_2952",
                           r4.get("qualite_egale_vs_reference")))
    cli_porte = bool(r4.get("porte_atteinte_qualite_et_flux_vs_top2_f32"))
    ctr = d.get("controles", {})
    cli_int2 = bool(ctr.get("quantification_grossiere_int2", {})
                    .get("chute_confirmee", False))
    seuil_cli = d.get("verdict", {}).get("seuil_qualite_ppl_mesure")
    seuil_cli_ok = bool(seuil_cli is not None
                        and abs(float(seuil_cli) - seuil) <= 1e-6)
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
    if not seuil_cli_ok:
        negatifs.append("INCOHERENCE_SEUIL_RELATIF_CLI")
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
    r_rand = res.get("poids_aleatoires_appris_top1", {})
    ppl_rand = r_rand.get("perplexite_test")
    rand_chute = bool(ppl_rand is not None and float(ppl_rand) > seuil + 1e-9)
    return {
        "id": cfg["id"], "role": cfg["role"], "description": cfg["description"],
        "statut": "MESURE", "corpus": cfg["corpus"], "commande": commande,
        "json_reutilise": bool(json_reutilise),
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
            "delta_nll_vs_ref": r4.get("delta_nll_vs_controle_f32_appris_top1"),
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
        "poids_aleatoires": {
            "perplexite_test": ppl_rand,
            "ecart_ppl_vs_ref_pct": (_pct(float(ppl_rand), ref)
                                     if ppl_rand is not None else None),
            "chute_confirmee": rand_chute,
            "critere": f"PPL_poids_aleatoires > {seuil}",
        },
        "cli": {
            "seuil_qualite_mesure": seuil_cli,
            "seuil_relatif_coherent": seuil_cli_ok,
            "booleen_qualite": cli_qual, "booleen_porte": cli_porte,
            "booleen_int2_chute": cli_int2,
            "coherent_qualite": cli_qual == qualite_ok,
            "coherent_porte": cli_porte == porte,
            "coherent_int2": cli_int2 == int2_chute,
            "note_reference_f32_constante": (
                "f32_reference_reproduite=false attendu : le CLI compare la PPL f32 "
                "aux constantes du corpus de référence historique, pas au seuil relatif"),
            "f32_reference_reproduite_constante": ctr.get(
                "reference_f32", {}).get("f32_reference_reproduite"),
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


def executer_mesure(cfg: dict, work_dir: pathlib.Path, python_exe: str,
                    timeout: float, reutiliser: bool = False) -> dict:
    prealable = verifier_prealable_corpus(ROOT / cfg["corpus"])
    if prealable is not None:
        return _resultat_refus(cfg, prealable["code"], prealable["message"], [])
    sortie = work_dir / cfg["mesure"]
    commande = [python_exe, str(CLI), "--mesure", "--json", str(sortie),
                "--corpus", cfg["corpus"]]
    if reutiliser and sortie.exists():
        try:
            return analyser_mesure(cfg, sortie, commande, json_reutilise=True)
        except (ValueError, KeyError, TypeError) as exc:
            return _resultat_refus(cfg, "JSON_INVALIDE", str(exc)[:300], commande)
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


def verifier_fini(obj, chemin: str = "racine") -> None:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise ValueError(f"valeur non finie interdite: {chemin}")
    elif isinstance(obj, dict):
        for cle, valeur in obj.items():
            verifier_fini(valeur, f"{chemin}.{cle}")
    elif isinstance(obj, list):
        for i, valeur in enumerate(obj):
            verifier_fini(valeur, f"{chemin}[{i}]")


def construire_rapport(resultats: list[dict], second_choix_execute: bool,
                       second_choix_raison: str) -> dict:
    par_id = {r["id"]: r for r in resultats}
    rw = par_id.get("W", {})
    re_ = par_id.get("E", {})
    w_porte = bool(rw.get("statut") == "MESURE"
                   and rw.get("int4_g32", {}).get("porte_atteinte"))
    if w_porte:
        verdict_global = "ROBUSTESSE_POSITIVE"
    elif rw.get("statut") != "MESURE":
        if re_.get("statut") == "MESURE" and re_.get("int4_g32", {}).get("porte_atteinte"):
            verdict_global = "PRINCIPAL_REFUSE_REPLI_PORTE_ATTEINTE"
        elif re_.get("statut") == "MESURE":
            verdict_global = "ROBUSTESSE_NEGATIVE_REPLI_INCLUS"
        else:
            verdict_global = "ROBUSTESSE_NON_CONCLUANTE_REFUS"
    elif re_.get("statut") == "MESURE":
        if re_.get("int4_g32", {}).get("porte_atteinte"):
            verdict_global = "ROBUSTESSE_NEGATIVE_SUR_PRINCIPAL_POSITIVE_SUR_REPLI"
        else:
            verdict_global = "ROBUSTESSE_NEGATIVE"
    elif re_.get("statut") == "REFUS":
        verdict_global = "ROBUSTESSE_NEGATIVE_AVEC_REPLI_REFUSE"
    else:
        verdict_global = "ROBUSTESSE_NEGATIVE"
    negatifs_globaux: list[str] = []
    synthese: list[dict] = []
    for r in resultats:
        rid = r["id"]
        for neg in r.get("negatifs_nommes", []):
            negatifs_globaux.append(f"{rid}:{neg}")
        if r.get("statut") == "MESURE":
            synthese.append({
                "id": rid, "corpus": r["corpus"],
                "ref_f32_ppl": r["reference_f32"]["perplexite_test"],
                "seuil_1_01_ref": r["reference_f32"]["seuil_qualite_1_01_ref"],
                "int4_ppl": r["int4_g32"]["perplexite_test"],
                "int4_ecart_pct": r["int4_g32"]["ecart_ppl_vs_ref_pct"],
                "flux_octets_par_jeton": r["int4_g32"]["flux_octets_par_jeton"],
                "ratio_flux_div_top2": r["int4_g32"]["ratio_flux_div_top2"],
                "qualite_ok": r["int4_g32"]["qualite_ok"],
                "flux_ok": r["int4_g32"]["flux_ok"],
                "porte_atteinte": r["int4_g32"]["porte_atteinte"],
                "int2_ppl": r["controle_int2"]["perplexite_test"],
                "int2_chute_confirmee": r["controle_int2"]["chute_confirmee"],
                "verdict_nomme": r["verdict_nomme"],
            })
        else:
            synthese.append({"id": rid, "corpus": r["corpus"],
                             "statut": "REFUS", "code_refus": r["code_refus"],
                             "verdict_nomme": r["verdict_nomme"]})
    return {
        "schema": "drave.a6.2-int4-robustesse-en2", "version": 1,
        "date": datetime.date.today().isoformat(), "ligne": "A6.2",
        "titre": ("A6.2 — robustesse int4 groupé G=32 sur second corpus anglais "
                  "(wikitext2_test.txt, repli corpus_en.txt si échec)"),
        "dispositif": {
            "modele": "work/n2h/base-propre.drvm (11,8 M, 6 blocs, 8 experts, top-2)",
            "tranches_octets": {k: [o, o + t] for k, o, t in
                                zip(("train", "dev", "test"), OFFSETS, TAILLES)},
            "seq": 128, "device": "cpu", "graine_politique_defaut": 20261218,
            "quantification": "PTQ int4 groupé G=32 (int2 groupé G=32 en négatif)",
        },
        "pre_enregistrement": {
            "fichier": "reports/rapport-a6.2-int4-robustesse-en2.md",
            "critere_qualite": "PPL_int4 <= 1,01 * PPL(f32 appris top-1 du même run)",
            "critere_flux": "octets_experts_par_jeton <= 931737.6 (= top-2 f32 / 10)",
            "critere_porte": "qualité ET flux",
            "critere_controle_negatif_int2": (
                "PPL_int2 > 1,01 * PPL(f32 appris top-1 du même run)"),
            "second_choix": ("data/corpus_en.txt seulement si wikitext2_test.txt "
                             "échoue ou est trop court"),
        },
        "commandes_pre_enregistrees": [
            {"id": r["id"], "commande": r["commande"]} for r in resultats
            if r.get("commande")
        ],
        "second_choix_execute": bool(second_choix_execute),
        "second_choix_raison": second_choix_raison,
        "resultats": resultats,
        "synthese": synthese,
        "verdict_global": verdict_global,
        "negatifs_globaux": negatifs_globaux,
        "limites": [
            "petit modèle 11,8 M (pas 30B)",
            "PTQ naïf sans calibration ni QAT",
            "1 024 jetons de test par configuration",
            "un seul modèle et une seule architecture",
            "graine par défaut déterministe : variabilité de graine non testée ici",
            "flux = compte d'octets, pas mesure matérielle ni latence",
        ],
        "prochaine_action": ("qualifier la qualité int4 (calibration/QAT, marge de "
                             "seuil) et transposer à l'échelle 30B avant de conclure"),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — robustesse int4 G=32 sur second corpus anglais")
    ap.add_argument("--work-dir", default="work/a6.2-int4-robustesse-en2")
    ap.add_argument("--json", default="reports/a6.2-int4-robustesse-en2.json")
    ap.add_argument("--python", default=sys.executable)
    ap.add_argument("--timeout", type=float, default=300.0)
    ap.add_argument("--reutiliser", action="store_true",
                    help="réutilise les JSON de mesure déjà présents dans --work-dir")
    args = ap.parse_args(argv)
    work_dir = pathlib.Path(args.work_dir)
    if not work_dir.is_absolute():
        work_dir = ROOT / work_dir
    sortie = pathlib.Path(args.json)
    if not sortie.is_absolute():
        sortie = ROOT / sortie
    work_dir.mkdir(parents=True, exist_ok=True)
    resultats = []
    rw = executer_mesure(CONFIGS[0], work_dir, args.python, args.timeout,
                         args.reutiliser)
    resultats.append(rw)
    if rw.get("statut") != "MESURE" or not rw.get("int4_g32", {}).get("porte_atteinte"):
        re_ = executer_mesure(CONFIGS[1], work_dir, args.python, args.timeout,
                              args.reutiliser)
        resultats.append(re_)
        second_execute = True
        second_raison = ("principal_refuse" if rw.get("statut") != "MESURE"
                         else "echec_porte_qualite_ou_flux_sur_principal")
    else:
        second_execute = False
        second_raison = "non_execute_porte_atteinte_sur_principal"
    rapport = construire_rapport(resultats, second_execute, second_raison)
    verifier_fini(rapport)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(
        json.dumps(rapport, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8")
    print(f"verdict_global={rapport['verdict_global']}")
    for s in rapport["synthese"]:
        if "int4_ppl" in s:
            print(f"{s['id']} {s['corpus']} ref={s['ref_f32_ppl']} "
                  f"seuil={s['seuil_1_01_ref']} int4={s['int4_ppl']} "
                  f"({s['int4_ecart_pct']:+.2f}%) flux={s['flux_octets_par_jeton']} "
                  f"porte={s['porte_atteinte']} int2={s['int2_ppl']} "
                  f"chute_int2={s['int2_chute_confirmee']}")
        else:
            print(f"{s['id']} {s['corpus']} REFUS {s['code_refus']}")
    print(f"negatifs_globaux={rapport['negatifs_globaux']}")
    print(f"json={sortie}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
