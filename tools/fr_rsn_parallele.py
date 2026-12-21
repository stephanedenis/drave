#!/usr/bin/env python3
"""fr_rsn_parallele.py — banc T2 fr-RSN parallèle (multiprocessus) et mesure du rendement (F9).

Le banc T2 séquentiel (`traduction_rsn_t2_fr_rsn.py`) évalue les paragraphes test T0 un par
un sur **un seul thread** alors que la machine offre 40 threads. Ce module parallélise
l'évaluation des paragraphes par **processus** (fork Linux, tables et lexiques hérités en
copy-on-write, pas de sérialisation des tables) et agrège les résultats **dans l'ordre
exact du séquentiel** pour garantir des métriques identiques au bit près (hors temps).

Ce qui est mesuré :
  - temps de construction des tables (phase non parallélisée dans ce cycle) ;
  - temps mural et CPU (parent + enfants) de l'évaluation pour jobs = 1, 8, 16 ;
  - speedup et efficacité parallèle par langue ;
  - **égalité stricte** des métriques scientifiques avec le banc T2 séquentiel
    (`reports/fr-rsn-t2.json`) et entre jobs.

Usage :
  python3 tools/fr_rsn_parallele.py --mesurer --jobs 1,8,16 --json reports/fr-rsn-rendement.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import multiprocessing as mp
import os
import pathlib
import platform
import resource
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import fr_rsn  # noqa: E402
from tools import rsn_codec  # noqa: E402
from tools import traduction_rsn_t2_fr_rsn as t2  # noqa: E402

_ETAT: dict = {}


def _init_worker(langue: str, table: dict):
    _ETAT["langue"] = langue
    _ETAT["table"] = table


def _evaluer_un(index: int, texte: str) -> tuple[int, dict]:
    langue = _ETAT["langue"]
    table = _ETAT["table"]
    t0 = time.perf_counter()
    try:
        doc = t2.analyser(texte, langue)
    except fr_rsn.RefusFrRSN as e:
        return index, {"refus": e.code}
    ta = time.perf_counter() - t0
    ann = doc["annotation"]
    rec = {
        "refus": None,
        "valide": rsn_codec.verifier(doc) == [],
        "couverture": ann["couverture"], "inconnu": ann["inconnu"],
        "confiance": ann["confiance"] if ann["confiance"] is not None else 0.0,
        "jetons": len(doc["corps"]["ordre"]),
        "temps_analyse": ta,
    }
    t0 = time.perf_counter()
    out_c = t2.realiser(doc, "complet")
    rec["temps_complet"] = time.perf_counter() - t0
    rec["exact"] = int(out_c == texte)
    rec["chrf_complet"] = fr_rsn.chrf(out_c, texte)
    t0 = time.perf_counter()
    out_s = t2.realiser(doc, "semantique", table=table)
    rec["temps_sem"] = time.perf_counter() - t0
    rec["chrf_sem"] = fr_rsn.chrf(out_s, texte)
    doc_s = t2.analyser(out_s, langue)
    rec["lignes_sem"] = int(doc_s["annotation"]["structure"]["lignes"] == ann["structure"]["lignes"])
    rec["hash_sem"] = int(doc_s.get("sha256") == doc.get("sha256"))
    rec["accord_atomes"] = fr_rsn.mesurer_rejeu(texte, out_s, doc, doc_s)["accord_atomes"]
    out_nu = t2.realiser(doc, "semantique_nu", table=table)
    rec["chrf_nu"] = fr_rsn.chrf(out_nu, texte)
    return index, rec


def _evaluer_bloc(taches: list[tuple[int, str]]) -> list[tuple[int, dict]]:
    return [_evaluer_un(i, t) for i, t in taches]


def _agreger(records: list[dict], langue: str, n: int, octets: int,
             texte_train: str, fuite: int, table_entrees: int, duree_table: float,
             determinisme: dict, duree_wall: float) -> dict:
    rsn_valides = 0
    couverture = inconnu = confiance = 0.0
    jetons = 0
    exacts = 0
    chrf_complet, chrf_sem, chrf_nu = [], [], []
    lignes_complet = lignes_sem = hash_sem = 0
    accord_sem = []
    ta = tc = ts = 0.0
    refus_doc = []
    for r in records:
        if r["refus"] is not None:
            refus_doc.append(r["refus"])
            continue
        rsn_valides += int(r["valide"])
        couverture += r["couverture"]
        inconnu += r["inconnu"]
        confiance += r["confiance"]
        jetons += r["jetons"]
        exacts += r["exact"]
        chrf_complet.append(r["chrf_complet"])
        lignes_complet += r["exact"]
        chrf_sem.append(r["chrf_sem"])
        lignes_sem += r["lignes_sem"]
        hash_sem += r["hash_sem"]
        accord_sem.append(r["accord_atomes"])
        chrf_nu.append(r["chrf_nu"])
        ta += r["temps_analyse"]; tc += r["temps_complet"]; ts += r["temps_sem"]
    denom = max(1, n - len(refus_doc))
    return {
        "langue": langue,
        "n_paragraphes_test": n,
        "octets_test": octets,
        "octets_train_table": len(texte_train.encode("utf-8")),
        "table": {"entrees": table_entrees, "duree_s": round(duree_table, 3),
                  "fuite_lignes_longues_train_test": fuite},
        "analyse": {
            "rsn_valides": rsn_valides, "taux_rsn_valides": round(rsn_valides / denom, 4),
            "jetons_corps_total": jetons,
            "couverture_moyenne": round(couverture / denom, 4),
            "inconnu_moyen": round(inconnu / denom, 4),
            "confiance_moyenne": round(confiance / denom, 4),
            "determinisme_echantillon": determinisme,
            "duree_analyse_s": round(ta, 3),
            "refus": refus_doc,
        },
        "realisation_complet": {
            "texte_exact": exacts, "taux_exact": round(exacts / denom, 4),
            "lignes_identiques": lignes_complet,
            "chrf_moyen": t2._chrf_moyen(chrf_complet),
            "duree_s": round(tc, 3),
        },
        "realisation_semantique": {
            "chrf_moyen": t2._chrf_moyen(chrf_sem),
            "lines_structure_identiques": lignes_sem,
            "taux_lignes_identiques": round(lignes_sem / denom, 4),
            "miroir_hash_identique": hash_sem, "taux_miroir_hash": round(hash_sem / denom, 4),
            "accord_atomes_moyen": round(sum(accord_sem) / max(1, len(accord_sem)), 4),
            "duree_s": round(ts, 3),
        },
        "ablation_semantique_nu": {
            "chrf_moyen": t2._chrf_moyen(chrf_nu),
            "delta_semantique_moins_nu": round(t2._chrf_moyen(chrf_sem) - t2._chrf_moyen(chrf_nu), 4),
        },
        "_wall_eval_s": round(duree_wall, 3),
    }


def evaluer_langue_parallele(langue: str, train_textes: list[str], test_textes: list[str],
                             jobs: int = 1, limite: int | None = None,
                             echantillon_det: int = 50, table: dict | None = None,
                             taille_bloc: int = 64) -> dict:
    """Évalue une langue avec `jobs` processus ; agrégation dans l'ordre séquentiel."""
    t0 = time.perf_counter()
    texte_train = "\n\n".join(train_textes) + "\n"
    if table is None:
        table = t2.table_depuis_textes(texte_train, langue)
    duree_table = time.perf_counter() - t0
    lignes_train = {l.strip() for l in texte_train.splitlines() if len(l.strip()) >= 40}
    a_evaluer = test_textes if limite is None else test_textes[:limite]
    lignes_test = set()
    for txt in a_evaluer:
        for l in txt.splitlines():
            if len(l.strip()) >= 40:
                lignes_test.add(l.strip())
    fuite = len(lignes_train & lignes_test)
    n = len(a_evaluer)
    octets = sum(len(t.encode("utf-8")) for t in a_evaluer)
    # déterminisme de l'analyse sur échantillon (séquentiel, identique pour tous jobs)
    det_ok = det_n = 0
    for texte in a_evaluer[:echantillon_det]:
        try:
            d1 = t2.analyser(texte, langue)
            d2 = t2.analyser(texte, langue)
        except fr_rsn.RefusFrRSN:
            continue
        det_n += 1
        det_ok += int(d1 == d2)
    determinisme = {"n": det_n, "identiques": det_ok}
    taches = list(enumerate(a_evaluer))
    blocs = [taches[i:i + taille_bloc] for i in range(0, len(taches), taille_bloc)]
    _init_worker(langue, table)
    t0 = time.perf_counter()
    u0 = resource.getrusage(resource.RUSAGE_SELF)
    c0 = resource.getrusage(resource.RUSAGE_CHILDREN)
    if jobs <= 1:
        paires = []
        for b in blocs:
            paires.extend(_evaluer_bloc(b))
    else:
        ctx = mp.get_context("fork")
        with ctx.Pool(processes=jobs, initializer=_init_worker, initargs=(langue, table)) as pool:
            paires = []
            for res in pool.map(_evaluer_bloc, blocs):
                paires.extend(res)
    wall = time.perf_counter() - t0
    u1 = resource.getrusage(resource.RUSAGE_SELF)
    c1 = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu_s = ((u1.ru_utime - u0.ru_utime) + (u1.ru_stime - u0.ru_stime)
             + (c1.ru_utime - c0.ru_utime) + (c1.ru_stime - c0.ru_stime))
    paires.sort(key=lambda p: p[0])
    records = [r for _, r in paires]
    res = _agreger(records, langue, n, octets, texte_train, fuite, len(table),
                   duree_table, determinisme, wall)
    res["_rendement"] = {
        "jobs": jobs, "wall_eval_s": round(wall, 3), "cpu_s": round(cpu_s, 3),
        "cpu_par_wall": round(cpu_s / wall, 2) if wall > 0 else None,
        "n_blocs": len(blocs), "taille_bloc": taille_bloc,
    }
    return res


def _scientifique(res: dict) -> dict:
    """Retire les champs de temps pour comparer les métriques au bit près."""
    out = json.loads(json.dumps(res))
    out.pop("_rendement", None)
    out.pop("_wall_eval_s", None)
    if "table" in out:
        out["table"] = {k: v for k, v in out["table"].items() if k != "duree_s"}
    if "analyse" in out:
        out["analyse"].pop("duree_analyse_s", None)
    for k in ("realisation_complet", "realisation_semantique"):
        if k in out:
            out[k].pop("duree_s", None)
    if "table" in out:
        out["table"].pop("duree_s", None)
    return out


def _cpu_machine() -> dict:
    try:
        lscpu = pathlib.Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="ignore")
        model = next((l.split(":", 1)[1].strip() for l in lscpu.splitlines()
                      if l.startswith("model name")), "")
    except OSError:
        model = ""
    return {
        "cpu_logiques": os.cpu_count(),
        "modele": model,
        "plateforme": platform.platform(),
        "python": platform.python_version(),
        "ram_go": round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1024**3, 1)
        if hasattr(os, "sysconf") else None,
    }


def _empreinte_code_tables() -> str:
    """Empreinte SHA-256 des sources qui déterminent la table (invalidation auto)."""
    fichiers = ("tools/fr_rsn.py", "tools/fr_rsn_lex_en.py", "tools/fr_rsn_lex_fr.py",
                "tools/traduction_rsn_t2_fr_rsn.py")
    h = hashlib.sha256()
    for rel in fichiers:
        p = RACINE / rel
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(p.read_bytes() if p.exists() else b"")
    return h.hexdigest()


def table_avec_cache(langue: str, texte_train: str,
                     cache_dir: pathlib.Path) -> tuple[dict, dict]:
    """Construit la table, écrit le cache disque (atomique), puis la recharge (chaud).

    La clé inclut la version du format, la langue, l'empreinte SHA-256 du code des
    constructeurs de tables et le SHA-256 du texte d'entraînement : toute modification
    de code invalide donc automatiquement les anciens fichiers.
    """
    empreinte_code = _empreinte_code_tables()
    sha = hashlib.sha256(("fr-rsn-table-v2|" + langue + "|" + empreinte_code + "|"
                          + texte_train).encode()).hexdigest()
    chemin = cache_dir / f"table-{langue}-{sha[:16]}.json"
    t0 = time.perf_counter()
    table = t2.table_depuis_textes(texte_train, langue)
    d_froide = time.perf_counter() - t0
    obj = {"schema": "fr-rsn.table-cache", "version": 2, "langue": langue,
           "sha256_code": empreinte_code, "sha256_train": sha,
           "entrees": len(table), "table": fr_rsn.table_serialisable(table)}
    cache_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    temporaire = cache_dir / f".table-{langue}-{os.getpid()}-{time.time_ns()}.tmp"
    temporaire.write_text(json.dumps(obj, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":"), allow_nan=False) + "\n",
                          encoding="utf-8")
    os.replace(temporaire, chemin)
    d_ecriture = time.perf_counter() - t0
    t0 = time.perf_counter()
    obj_lu = json.loads(chemin.read_text(encoding="utf-8"))
    if obj_lu.get("sha256_code") != empreinte_code:
        raise fr_rsn.RefusFrRSN("FR_RSN_CACHE", "empreinte de code du cache périmée")
    table_chaude = fr_rsn.charger_table(chemin)
    d_chaude = time.perf_counter() - t0
    equivalentes = fr_rsn._normaliser_table(table) == table_chaude
    return table, {
        "fichier": str(chemin), "octets": chemin.stat().st_size,
        "sha256_code": empreinte_code,
        "table_froide": table, "duree_froide_s": d_froide, "duree_ecriture_s": d_ecriture,
        "duree_chaude_s": d_chaude, "entrees": len(table),
        "tables_equivalentes": equivalentes, "table_chaude": table_chaude,
    }


def mesurer(work: pathlib.Path, jobs_list: tuple[int, ...] = (1, 8, 16),
            limite: int | None = None, reference: pathlib.Path | None = None,
            taille_bloc: int = 64, cache_dir: pathlib.Path | None = None) -> dict:
    data = t2.charger_t0(work)
    cache_info = {} if cache_dir is not None else None
    ref = None
    if reference is not None and reference.exists():
        ref = json.loads(reference.read_text(encoding="utf-8"))
    t_tot = time.perf_counter()
    langues = {}
    for langue in t2.LANGUES_COUVERTES:
        texte_train = "\n\n".join(data["train"][langue]) + "\n"
        if cache_dir is not None:
            t0 = time.perf_counter()
            _, ci = table_avec_cache(langue, texte_train, cache_dir)
            table = ci["table_chaude"]
            duree_table = ci["duree_chaude_s"]
            cache_info[langue] = {
                "fichier": ci["fichier"], "octets": ci["octets"],
                "sha256_code": ci["sha256_code"],
                "entrees": ci["entrees"],
                "duree_construction_froide_s": round(ci["duree_froide_s"], 3),
                "duree_ecriture_cache_s": round(ci["duree_ecriture_s"], 3),
                "duree_chargement_chaud_s": round(ci["duree_chaude_s"], 3),
                "tables_equivalentes": ci["tables_equivalentes"],
            }
        else:
            t0 = time.perf_counter()
            table = t2.table_depuis_textes(texte_train, langue)
            duree_table = time.perf_counter() - t0
        runs = {}
        res_seq = None
        for jobs in jobs_list:
            res = evaluer_langue_parallele(
                langue, data["train"][langue], data["test"][langue],
                jobs=jobs, limite=limite, table=table, taille_bloc=taille_bloc)
            res["table"]["duree_s"] = round(duree_table, 3)
            sci = _scientifique(res)
            if res_seq is None:
                res_seq = sci
            runs[str(jobs)] = {
                "resultat": sci,
                "wall_eval_s": res["_rendement"]["wall_eval_s"],
                "cpu_s": res["_rendement"]["cpu_s"],
                "cpu_par_wall": res["_rendement"]["cpu_par_wall"],
                "speedup_vs_1": None,
                "efficacite": None,
                "egal_sequentiel_1": sci == res_seq,
            }
        base_wall = runs[str(jobs_list[0])]["wall_eval_s"]
        for jobs in jobs_list:
            r = runs[str(jobs)]
            r["speedup_vs_1"] = round(base_wall / r["wall_eval_s"], 2) if r["wall_eval_s"] > 0 else None
            r["efficacite"] = (round(r["speedup_vs_1"] / jobs, 3)
                               if r["speedup_vs_1"] is not None and jobs > 0 else None)
        egal_ref = None
        if ref is not None:
            rref = ref["resultats"][langue]
            egal_ref = runs[str(jobs_list[0])]["resultat"] == _scientifique(rref)
        entree_langue = {
            "n_paragraphes": len(data["test"][langue]) if limite is None else min(limite, len(data["test"][langue])),
            "table_entrees": len(table), "table_duree_s": round(duree_table, 3),
            "runs": runs, "egal_reference_t2": egal_ref,
        }
        if cache_info is not None:
            ci = cache_info[langue]
            base1 = runs[str(jobs_list[0])]["wall_eval_s"]
            base_last = runs[str(jobs_list[-1])]["wall_eval_s"]
            entree_langue["cache"] = {
                **ci,
                "total_froid_1job_s": round(ci["duree_construction_froide_s"] + base1, 3),
                "total_chaud_1job_s": round(ci["duree_chargement_chaud_s"] + base1, 3),
                "total_froid_dernier_job_s": round(ci["duree_construction_froide_s"] + base_last, 3),
                "total_chaud_dernier_job_s": round(ci["duree_chargement_chaud_s"] + base_last, 3),
            }
        langues[langue] = entree_langue
    return {
        "schema": "drave.fr-rsn-rendement", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "modele": fr_rsn.VERSION_MODELE,
        "machine": _cpu_machine(),
        "dispositif": {
            "commande": "python3 tools/fr_rsn_parallele.py --mesurer --jobs 1,8,16 --json reports/fr-rsn-rendement.json",
            "principe": "multiprocessus fork Linux par blocs de paragraphes (table et lexiques "
                        "hérités en copy-on-write) ; agrégation ordonnée par index ; "
                        "comparaison stricte au banc T2 séquentiel ; jobs = 1, 8, 16.",
            "jobs": list(jobs_list), "limite": limite, "taille_bloc": taille_bloc,
            "phase_non_parallelisee": "construction des tables de réalisation (mesurée à part)",
            "cache_tables": (str(cache_dir) if cache_dir is not None else None),
        },
        "langues": langues,
        "cache": (None if cache_dir is None else {"dossier": str(cache_dir),
                                                   "langues": cache_info}),
        "controles": {
            "egalite_strict_entre_jobs": all(
                all(v["egal_sequentiel_1"] for v in l["runs"].values())
                for l in langues.values()),
            "egalite_strict_reference_t2": {
                l: langues[l]["egal_reference_t2"] for l in langues
            },
            "egalite_tables_froide_chaude": (None if cache_dir is None else {
                l: cache_info[l]["tables_equivalentes"] for l in cache_info}),
            "invalidation_code": (None if cache_dir is None else {
                "schema": "fr-rsn-table-cache/v2",
                "cle": "version+langue+sha256(fr_rsn.py,fr_rsn_lex_en.py,fr_rsn_lex_fr.py,traduction_rsn_t2_fr_rsn.py)+sha256(train)",
                "ecriture": "temporaire + os.replace",
                "sha256_code": cache_info[next(iter(cache_info))]["sha256_code"] if cache_info else None}),
            "determinisme_analyse": {
                l: langues[l]["runs"][str(jobs_list[0])]["resultat"]["analyse"]["determinisme_echantillon"]
                for l in langues
            },
        },
        "duree_totale_banc_s": round(time.perf_counter() - t_tot, 3),
        "limites": [
            "La construction des tables (12–15 s par langue) reste séquentielle dans ce cycle ; elle peut être mise en cache ou parallélisée en F9-bis.",
            "Pool fork Linux uniquement (pas de portabilité Windows/macOS testée) ; tables et lexiques hérités en copy-on-write, mémoire par processus non mesurée.",
            "Gain mesuré sur l'évaluation seule (jobs = 1, 8, 16) ; le speedup inclut la fusion et l'agrégation dans le processus principal.",
            "Aucune modification du modèle : l'égalité stricte des métriques scientifiques (hors temps) est exigée et contrôlée.",
            "La machine peut être partagée avec d'autres sessions ; les temps muraux varient, le CPU par wall et le speedup sont des mesures ponctuelles.",
        ],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Banc T2 fr-RSN parallèle et rendement (F9)")
    ap.add_argument("--mesurer", action="store_true")
    ap.add_argument("--work", default=str(RACINE / "work/traduction-rsn"))
    ap.add_argument("--json", default=str(RACINE / "reports/fr-rsn-rendement.json"))
    ap.add_argument("--reference", default=str(RACINE / "reports/fr-rsn-t2.json"))
    ap.add_argument("--jobs", default="1,8,16")
    ap.add_argument("--limite", type=int, default=None)
    ap.add_argument("--taille-bloc", type=int, default=64)
    ap.add_argument("--cache-dir", default=None,
                    help="activer le cache disque des tables (ex. work/traduction-rsn/cache/tables)")
    a = ap.parse_args(argv)
    if not a.mesurer:
        ap.print_help()
        return 0
    jobs = tuple(int(x) for x in a.jobs.split(",") if x.strip())
    res = mesurer(pathlib.Path(a.work), jobs_list=jobs, limite=a.limite,
                  reference=pathlib.Path(a.reference), taille_bloc=a.taille_bloc,
                  cache_dir=pathlib.Path(a.cache_dir) if a.cache_dir else None)
    chemin = pathlib.Path(a.json)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                      encoding="utf-8")
    for langue, l in res["langues"].items():
        print(f"{langue} : table {l['table_duree_s']} s ; " + " ; ".join(
            f"j{k} {v['wall_eval_s']} s x{v['speedup_vs_1']}" for k, v in l["runs"].items()))
    print(f"égalité référence T2 : {res['controles']['egalite_strict_reference_t2']}")
    print(f"JSON strict : {chemin}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
