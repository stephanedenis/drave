#!/usr/bin/env python3
"""traduction_rsn_t1.py — chantier T1 (R53) : baseline RSN/interlingua sur le banc T0.

Applique, sans entraînement ni réseau, le pipeline pré-enregistré (T1-RSN-PREREG-V1) aux
exemples **test** du banc T0, dans les deux sens (en→X et X→en) :

    surface → RSN (n1_surface.encoder) → RSN → surface (n1_surface.decoder)   [bras RSN]
            → pivot interlingua (projeter_rsn / deprojet_rsn) → surface format (console-texte)
                                                                              [bras RSN+interlingua]

Mesure le chrF contre la référence humaine et le plancher copie source de T0, avec les
contrôles négatifs : surface source, sortie vide, langue cible permutée, paragraphes mélangés.
Écrit un JSON strict versionné `reports/traduction-rsn-t1.json`, la fiche est séparée.

Usage :
  python3 tools/traduction_rsn_t1.py
  python3 tools/traduction_rsn_t1.py --paires alice-au-pays-des-merveilles_en-fr --sans-json
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import pathlib
from pathlib import Path
import sys
import time
from collections import Counter, defaultdict

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import traduction_rsn_commun as C  # noqa: E402
from tools import n1_surface as N  # noqa: E402
from tools.interactions import interlingua as IL  # noqa: E402
from tools.interactions import formats as F  # noqa: E402

SCHEMA = "drave.traduction-rsn.t1"
VERSION = 1
PREREG_REL = "work/traduction-rsn/t1/prereg-t1.md"


def _sha(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def _sha_fichier(chemin: pathlib.Path) -> str:
    return hashlib.sha256(pathlib.Path(chemin).read_bytes()).hexdigest()


def executer_pipeline(texte: str, langue_src: str, langue_tgt: str,
                      langue_permutee: str | None = None) -> dict:
    """Pipeline pré-enregistré sur UN paragraphe ; retourne sorties et trace.

    `langue_permutee` (contrôle) refait la dernière étape de rendu avec une autre langue
    cible ; comme `n1_surface.encoder`/`decoder` et `creer_objet`/`projeter_rsn` ne
    dépendent pas de la langue cible, c'est exactement le même pipeline avec une autre
    langue demandée à l'étape `formats.rendre`.
    """
    etat = N.encoder(texte, langue_src)
    n_candidats = len(etat.candidats)
    n_pred = sum(1 for c in etat.candidats if c.corps.get("type") == "predication")
    n_faits = sum(1 for c in etat.candidats if c.corps.get("type") == "fait")
    if etat.statut == "refus" or not etat.candidats:
        return {
            "refus": True, "n_candidats": n_candidats, "n_predications": n_pred,
            "n_faits": n_faits, "sortie_rsn": "", "sortie_pleine": "",
            "sortie_permutee": "", "interlingua_ok": None, "format_ok": False,
            "format_permute_ok": False,
        }
    try:
        canon = N.corps_canonique(etat)
        sortie_rsn = N.decoder(etat)
        corps_doc = {
            "type": "document",
            "titre": "rsn",
            "paragraphes": [sortie_rsn] if sortie_rsn else [],
            "liste": [],
        }
        annotations = [{
            "role": "note", "valeur": canon, "source": "n1_surface.corps_canonique",
            "confiance": 1.0,
        }]
        obj = IL.creer_objet("document", corps_doc, annotations,
                             {"source": "traduction-rsn-t1"})
        corps_rsn = IL.projeter_rsn(obj)
        obj2 = IL.deprojet_rsn(corps_rsn)
        interlingua_ok = bool(IL.equivalents(obj, obj2))
        rendu = F.rendre(obj2["corps"], "console-texte", langue=langue_tgt)
        format_ok = bool(rendu.get("ok"))
        sortie_pleine = rendu.get("surface", "") if format_ok else ""
        sortie_permutee = sortie_pleine
        format_permute_ok = format_ok
        if langue_permutee is not None:
            rendu_p = F.rendre(obj2["corps"], "console-texte", langue=langue_permutee)
            format_permute_ok = bool(rendu_p.get("ok"))
            sortie_permutee = rendu_p.get("surface", "") if format_permute_ok else ""
        return {
            "refus": False, "n_candidats": n_candidats, "n_predications": n_pred,
            "n_faits": n_faits, "sortie_rsn": sortie_rsn, "sortie_pleine": sortie_pleine,
            "sortie_permutee": sortie_permutee, "interlingua_ok": interlingua_ok,
            "format_ok": format_ok, "format_permute_ok": format_permute_ok,
        }
    except Exception as exc:  # refus nommé ou erreur : sortie vide, tracée
        return {
            "refus": True, "n_candidats": n_candidats, "n_predications": n_pred,
            "n_faits": n_faits, "sortie_rsn": "", "sortie_pleine": "",
            "sortie_permutee": "", "interlingua_ok": False, "format_ok": False,
            "format_permute_ok": False, "erreur": f"{type(exc).__name__}: {exc}"[:200],
        }


def ic_diff_appariee(a: list[float], b: list[float], n_tirages: int = 2000,
                     graine: int = 0) -> list[float]:
    """IC 95 % de la moyenne de (a_i - b_i) par bootstrap apparié."""
    if not a:
        return [0.0, 0.0]
    import numpy as np
    rng = np.random.default_rng(graine)
    x = np.asarray(a, dtype=float)
    y = np.asarray(b, dtype=float)
    d = x - y
    if len(d) < 2:
        return [round(float(d.mean()), 2)] * 2
    m = np.array([rng.choice(d, size=len(d), replace=True).mean() for _ in range(n_tirages)])
    return [round(float(np.percentile(m, 2.5)), 2), round(float(np.percentile(m, 97.5)), 2)]


def metriques_direction(recs: list[dict], sorties: list[dict]) -> dict:
    """Agrège une direction (même paire, même sens) sur ses exemples test."""
    n = len(recs)
    if n == 0:
        return {}
    refs = [r["target"] for r in recs]
    srcs = [r["source"] for r in recs]
    planchers = [C.chrf(s, t) for s, t in zip(srcs, refs)]
    rsn = [C.chrf(o["sortie_rsn"], t) for o, t in zip(sorties, refs)]
    plein = [C.chrf(o["sortie_pleine"], t) for o, t in zip(sorties, refs)]
    perm = [C.chrf(o["sortie_permutee"], t) for o, t in zip(sorties, refs)]
    if n > 1:
        melange = [C.chrf(o["sortie_pleine"], refs[(i + 1) % n])
                   for i, o in enumerate(sorties)]
    else:
        melange = plein[:]
    vides_rsn = sum(1 for o in sorties if not o["sortie_rsn"])
    vides_plein = sum(1 for o in sorties if not o["sortie_pleine"])
    refus = sum(1 for o in sorties if o["refus"])
    inter_ok = sum(1 for o in sorties if o["interlingua_ok"] is True)
    inter_null = sum(1 for o in sorties if o["interlingua_ok"] is None)
    format_ok = sum(1 for o in sorties if o["format_ok"])
    non_vides = [i for i, o in enumerate(sorties) if o["sortie_pleine"]]
    changement_perm = sum(1 for i in non_vides
                          if sorties[i]["sortie_pleine"] != sorties[i]["sortie_permutee"])
    taux_changement_perm = changement_perm / max(1, len(non_vides))
    # nombre d'exemples où le bras dépasse le plancher
    gagne_plein = sum(1 for p, f in zip(planchers, plein) if f > p)
    gagne_rsn = sum(1 for p, r in zip(planchers, rsn) if r > p)
    lo_f, hi_f = C.ic_bootstrap(plein, 2000, C.GRAINE)
    lo_r, hi_r = C.ic_bootstrap(rsn, 2000, C.GRAINE)
    lo_p, hi_p = C.ic_bootstrap(planchers, 2000, C.GRAINE)
    return {
        "n": n,
        "plancher": {
            "moyenne": round(sum(planchers) / n, 2),
            "ic95": [round(lo_p, 2), round(hi_p, 2)],
        },
        "rsn": {
            "moyenne": round(sum(rsn) / n, 2),
            "ic95": [round(lo_r, 2), round(hi_r, 2)],
            "delta_vs_plancher": round((sum(rsn) - sum(planchers)) / n, 2),
            "delta_ic95": ic_diff_appariee(rsn, planchers),
            "gagne_plancher": gagne_rsn,
        },
        "plein": {
            "moyenne": round(sum(plein) / n, 2),
            "ic95": [round(lo_f, 2), round(hi_f, 2)],
            "delta_vs_plancher": round((sum(plein) - sum(planchers)) / n, 2),
            "delta_ic95": ic_diff_appariee(plein, planchers),
            "gagne_plancher": gagne_plein,
        },
        "delta_plein_vs_rsn": round((sum(plein) - sum(rsn)) / n, 2),
        "controles": {
            "surface_source": round(sum(planchers) / n, 2),
            "sortie_vide": 0.0,
            "reference_decalee": round(sum(melange) / n, 2),
            "langue_cible_permutee": {
                "moyenne": round(sum(perm) / n, 2),
                "taux_changement_parmi_non_vides": round(taux_changement_perm, 4),
                "changements": changement_perm,
                "non_vides": len(non_vides),
            },
        },
        "couverture": {
            "refus_rsn": refus,
            "sorties_rsn_vides": vides_rsn,
            "sorties_pleines_vides": vides_plein,
            "interlingua_ok": inter_ok,
            "interlingua_null": inter_null,
            "format_ok": format_ok,
            "candidats_moyens": round(sum(o["n_candidats"] for o in sorties) / n, 2),
            "predications_moyennes": round(sum(o["n_predications"] for o in sorties) / n, 2),
            "faits_moyens": round(sum(o["n_faits"] for o in sorties) / n, 2),
            "caracteres_sortie_pleine_moyens": round(
                sum(len(o["sortie_pleine"]) for o in sorties) / n, 1),
            "caracteres_sortie_rsn_moyens": round(
                sum(len(o["sortie_rsn"]) for o in sorties) / n, 1),
        },
    }


def lancer(args) -> int:
    t0 = time.time()
    work = Path(args.work)
    bench_dir = work / "bench"
    manifeste = json.loads((work / "bench-manifest.json").read_text(encoding="utf-8"))
    prereg = RACINE / PREREG_REL
    prereg_info = {
        "chemin": PREREG_REL,
        "sha256": _sha_fichier(prereg) if prereg.exists() else None,
        "mtime": datetime.datetime.fromtimestamp(prereg.stat().st_mtime).isoformat()
        if prereg.exists() else None,
    }
    ids = args.paires.split(",") if args.paires else list(manifeste["paires"].keys())
    exemplaires = []
    paires_rapport = {}
    brut_par_exemple = []
    diag_langue = defaultdict(lambda: {
        "n": 0, "refus": 0, "rsn_vide": 0, "plein_vide": 0,
        "candidats": 0, "predications": 0, "faits": 0, "interlingua_ok": 0,
        "interlingua_null": 0, "format_ok": 0, "caracteres_src": 0,
    })
    tout = {
        "directions_banc_v1": [],
        "directions_exploratoires": [],
        "directions_positives": 0,
    }

    for pid in ids:
        chemin_bench = RACINE / manifeste["paires"][pid]["bench"]
        tous = [json.loads(l) for l in chemin_bench.read_text(encoding="utf-8").splitlines()]
        cfg = next((c for c in C.PAIRES if c["id"] == pid), None)
        statut = manifeste["paires"][pid].get("statut") or (cfg["statut"] if cfg else "?")
        test = [r for r in tous if r.get("split") == "test"]
        if not test:
            continue
        rap_paire = {"statut": statut, "oeuvre": test[0]["oeuvre"],
                     "langues": [test[0]["src"], test[0]["tgt"]], "directions": {}}
        directions = []
        for direction, (src_l, tgt_l, champ_src, champ_tgt) in (
            (f"{test[0]['src']}->{test[0]['tgt']}", (test[0]["src"], test[0]["tgt"], "source", "target")),
            (f"{test[0]['tgt']}->{test[0]['src']}", (test[0]["tgt"], test[0]["src"], "target", "source")),
        ):
            recs = [{
                "id": r["id"], "unite": r["unite"], "split": r["split"],
                "source": r[champ_src], "target": r[champ_tgt],
                "paire": pid, "direction": direction,
            } for r in test]
            sorties = []
            for r in recs:
                o = executer_pipeline(r["source"], src_l, tgt_l, langue_permutee=src_l)
                sorties.append(o)
                dl = diag_langue[src_l]
                dl["n"] += 1
                dl["refus"] += int(bool(o["refus"]))
                dl["rsn_vide"] += int(not o["sortie_rsn"])
                dl["plein_vide"] += int(not o["sortie_pleine"])
                dl["candidats"] += o["n_candidats"]
                dl["predications"] += o["n_predications"]
                dl["faits"] += o["n_faits"]
                dl["interlingua_ok"] += int(o["interlingua_ok"] is True)
                dl["interlingua_null"] += int(o["interlingua_ok"] is None)
                dl["format_ok"] += int(bool(o["format_ok"]))
                dl["caracteres_src"] += len(r["source"])
            met = metriques_direction(recs, sorties)
            met["direction"] = direction
            met["src"] = src_l
            met["tgt"] = tgt_l
            rap_paire["directions"][direction] = met
            directions.append(direction)
            brut_par_exemple.extend({
                "id": r["id"], "paire": pid, "direction": direction, "unite": r["unite"],
                "source_langue": src_l, "cible_langue": tgt_l,
                "refus": o["refus"], "n_candidats": o["n_candidats"],
                "n_predications": o["n_predications"], "n_faits": o["n_faits"],
                "interlingua_ok": o["interlingua_ok"], "format_ok": o["format_ok"],
                "sha_source": _sha(r["source"]), "sha_reference": _sha(r["target"]),
                "sha_sortie_rsn": _sha(o["sortie_rsn"]),
                "sha_sortie_pleine": _sha(o["sortie_pleine"]),
                "sha_sortie_permutee": _sha(o["sortie_permutee"]),
                "chrF_plancher": round(C.chrf(r["source"], r["target"]), 4),
                "chrF_rsn": round(C.chrf(o["sortie_rsn"], r["target"]), 4),
                "chrF_plein": round(C.chrf(o["sortie_pleine"], r["target"]), 4),
                "chrF_permutee": round(C.chrf(o["sortie_permutee"], r["target"]), 4),
            } if not args.sans_trace else {})
            # échantillon lisible : 2 exemples par direction (début/milieu)
            if len(recs) >= 2:
                for frac in (0.25, 0.75):
                    k = int(frac * (len(recs) - 1))
                    exemplaires.append((pid, direction, frac, recs[k], sorties[k]))
            cle = "directions_banc_v1" if statut == "banc_v1" else "directions_exploratoires"
            tout[cle].append(met)
            if statut == "banc_v1" and met["plein"]["moyenne"] > met["plancher"]["moyenne"]:
                tout["directions_positives"] += 1
        paires_rapport[pid] = rap_paire
        print(f"  {pid:36s} {directions[0]:9s} plancher={rap_paire['directions'][directions[0]]['plancher']['moyenne']:5.2f} "
              f"rsn={rap_paire['directions'][directions[0]]['rsn']['moyenne']:5.2f} "
              f"plein={rap_paire['directions'][directions[0]]['plein']['moyenne']:5.2f} | "
              f"{directions[1]:9s} plancher={rap_paire['directions'][directions[1]]['plancher']['moyenne']:5.2f} "
              f"rsn={rap_paire['directions'][directions[1]]['rsn']['moyenne']:5.2f} "
              f"plein={rap_paire['directions'][directions[1]]['plein']['moyenne']:5.2f}",
              flush=True)

    def macro(direction_list, cle):
        vals = [d[cle]["moyenne"] for d in direction_list]
        return round(sum(vals) / len(vals), 2) if vals else None

    def micro(direction_list, cle, sous=None):
        num = den = 0
        for d in direction_list:
            n = d["n"]
            v = d[cle][sous]["moyenne"] if sous else d[cle]["moyenne"]
            num += v * n
            den += n
        return round(num / den, 2) if den else None

    v1 = tout["directions_banc_v1"]
    exp = tout["directions_exploratoires"]
    def _groupes(direction_list):
        par_groupe = {}
        for d in direction_list:
            g = d["direction"]
            acc = par_groupe.setdefault(g, {"directions": 0, "n": 0, "plancher": [],
                                            "rsn": [], "plein": [], "decale": [],
                                            "changement": []})
            acc["directions"] += 1
            acc["n"] += d["n"]
            acc["plancher"].append(d["plancher"]["moyenne"])
            acc["rsn"].append(d["rsn"]["moyenne"])
            acc["plein"].append(d["plein"]["moyenne"])
            acc["decale"].append(d["controles"]["reference_decalee"])
            acc["changement"].append(
                d["controles"]["langue_cible_permutee"]["taux_changement_parmi_non_vides"])
        out = {}
        for g, acc in sorted(par_groupe.items()):
            out[g] = {
                "directions": acc["directions"], "n": acc["n"],
                "plancher_moyen": round(sum(acc["plancher"]) / acc["directions"], 2),
                "rsn_moyen": round(sum(acc["rsn"]) / acc["directions"], 2),
                "plein_moyen": round(sum(acc["plein"]) / acc["directions"], 2),
                "reference_decalee_moyenne": round(sum(acc["decale"]) / acc["directions"], 2),
                "taux_changement_langue_permutee_max": max(acc["changement"]),
            }
        return out
    groupes = _groupes(v1 + exp)
    groupes_v1 = _groupes(v1)
    diag = {}
    for lang, s in sorted(diag_langue.items()):
        n = max(1, s["n"])
        diag[lang] = {
            "n": s["n"],
            "taux_refus_rsn": round(s["refus"] / n, 4),
            "taux_sorties_rsn_vides": round(s["rsn_vide"] / n, 4),
            "taux_sorties_pleines_vides": round(s["plein_vide"] / n, 4),
            "candidats_moyens": round(s["candidats"] / n, 2),
            "predications_moyennes": round(s["predications"] / n, 2),
            "faits_moyens": round(s["faits"] / n, 2),
            "interlingua_ok": s["interlingua_ok"],
            "interlingua_null": s["interlingua_null"],
            "format_ok": s["format_ok"],
            "caracteres_source_moyens": round(s["caracteres_src"] / n, 1),
        }
    directions_possibles = len(v1)
    verdict = "positif" if (directions_possibles and
                            tout["directions_positives"] == directions_possibles and
                            all(d["controles"]["langue_cible_permutee"]["taux_changement_parmi_non_vides"] > 0
                                for d in v1)) else "negatif"
    # sortie disque (work) : trace par exemple + échantillon
    t1dir = work / "t1"
    t1dir.mkdir(parents=True, exist_ok=True)
    trace_sha = None
    if not args.sans_trace:
        chemin_trace = t1dir / "resultats-par-exemple.jsonl"
        contenu = "\n".join(json.dumps(x, ensure_ascii=False, sort_keys=True)
                            for x in brut_par_exemple) + "\n"
        chemin_trace.write_text(contenu, encoding="utf-8")
        trace_sha = _sha(contenu)
    echant_txt = ["# T1 — échantillon d'hypothèses (2 par direction : 25 %, 75 %)\n"]
    for pid, direction, frac, r, o in exemplaires:
        echant_txt.append(f"\n## {pid} · {direction} · {frac} · {r['id']}\n\n")
        echant_txt.append("**SOURCE** : " + r["source"][:400] + "\n\n")
        echant_txt.append("**RÉFÉRENCE** : " + r["target"][:400] + "\n\n")
        echant_txt.append("**RSN** : " + o["sortie_rsn"][:400] + "\n\n")
        echant_txt.append("**RSN+INTERLINGUA** : " + o["sortie_pleine"][:400] + "\n\n")
    chemin_ech = t1dir / "echantillon-t1.md"
    chemin_ech.write_text("".join(echant_txt), encoding="utf-8")

    chemin_trace = t1dir / "resultats-par-exemple.jsonl"
    respecte = bool(prereg.exists() and chemin_trace.exists()
                    and prereg.stat().st_mtime < chemin_trace.stat().st_mtime)
    mtime_trace = (datetime.datetime.fromtimestamp(chemin_trace.stat().st_mtime).isoformat()
                   if chemin_trace.exists() else None)
    controles_macro_v1 = {
        "directions_banc_v1": len(v1),
        "surface_source_macro_v1": macro(v1, "plancher"),
        "sortie_vide": 0.0,
        "reference_decalee_macro_v1": round(
            sum(d["controles"]["reference_decalee"] for d in v1) / len(v1), 2) if v1 else None,
        "directions_reference_decalee_inferieure": sum(
            1 for d in v1 if d["controles"]["reference_decalee"] < d["plein"]["moyenne"]),
        "directions_avec_changement_langue_permutee": sum(
            1 for d in v1 if d["controles"]["langue_cible_permutee"]
            ["taux_changement_parmi_non_vides"] > 0),
        "taux_changement_langue_permutee_max": max(
            (d["controles"]["langue_cible_permutee"]["taux_changement_parmi_non_vides"]
             for d in v1), default=0.0),
        "interlingua_ok_total": sum(d["couverture"]["interlingua_ok"] for d in v1),
        "format_ok_total": sum(d["couverture"]["format_ok"] for d in v1),
        "refus_rsn_total": sum(d["couverture"]["refus_rsn"] for d in v1),
        "sorties_rsn_vides_total": sum(d["couverture"]["sorties_rsn_vides"] for d in v1),
        "sorties_pleines_vides_total": sum(d["couverture"]["sorties_pleines_vides"] for d in v1),
        "n_exemples_directions_v1": sum(d["n"] for d in v1),
    }
    rapport = {
        "schema": SCHEMA, "version": VERSION,
        "date": datetime.date.today().isoformat(),
        "ligne_roadmap": "T1 / R53",
        "graine": C.GRAINE,
        "pre_enregistrement": {
            **prereg_info,
            "marqueur": "T1-RSN-PREREG-V1",
            "mtime_trace": mtime_trace,
            "respecte": respecte,
        },
        "banc": {
            "manifeste": str(work / "bench-manifest.json"),
            "sha256_canonique": manifeste.get("sha256_canonique"),
            "split": "test",
            "paires": list(ids),
            "directions": 2,
        },
        "pipeline": {
            "surface_vers_rsn": "tools.n1_surface.encoder(texte, langue_src)",
            "projection_canonique": "tools.n1_surface.corps_canonique(etat)",
            "rsn_vers_surface": "tools.n1_surface.decoder(etat)",
            "pivot_interlingua": "tools.interactions.interlingua creer_objet -> projeter_rsn -> "
                                 "deprojet_rsn (equivalents vérifié)",
            "surface_formate": "tools.interactions.formats.rendre(corps, 'console-texte', "
                               "langue=langue_tgt)",
            "reseau": False, "entrainement": False,
        },
        "paires": paires_rapport,
        "groupes_directions": groupes,
        "groupes_directions_banc_v1": groupes_v1,
        "diagnostic_langues_source": diag,
        "totaux": {
            "paires_mesurees": len(paires_rapport),
            "directions_banc_v1": len(v1),
            "directions_exploratoires": len(exp),
            "directions_positives_banc_v1": tout["directions_positives"],
            "plancher_macro_v1": macro(v1, "plancher"),
            "rsn_macro_v1": macro(v1, "rsn"),
            "plein_macro_v1": macro(v1, "plein"),
            "plancher_micro_v1": micro(v1, "plancher"),
            "rsn_micro_v1": micro(v1, "rsn"),
            "plein_micro_v1": micro(v1, "plein"),
            "plancher_exploratoire": macro(exp, "plancher"),
            "rsn_exploratoire": macro(exp, "rsn"),
            "plein_exploratoire": macro(exp, "plein"),
            "delta_plein_moins_plancher_macro_v1": round(
                (macro(v1, "plein") or 0) - (macro(v1, "plancher") or 0), 2),
            "delta_rsn_moins_plancher_macro_v1": round(
                (macro(v1, "rsn") or 0) - (macro(v1, "plancher") or 0), 2),
            "verdict": verdict,
        },
        "controles_macro_banc_v1": controles_macro_v1,
        "controles": {
            "surface_source": "copie source = plancher par direction (colonne plancher)",
            "sortie_vide": 0.0,
            "langue_cible_permutee": "même pipeline avec langue_tgt=langue_src ; "
                                     "taux_changement_parmi_non_vides par direction",
            "paragraphes_melanges": "chrF(sortie_pleine_i, référence_{i+1}) dans chaque direction",
        },
        "limites": [
            "aucun module existant ne réalise une surface en langue cible : le décodeur RSN "
            "n1_surface.decoder rend les formes de la langue source, et l'étape interlingua "
            "n'ajoute qu'un contrat de transport/format (console-texte) ; les scores sont donc "
            "un plancher de ce qui manque (T2/T3)",
            "n1_surface.encoder est l'heuristique linguistique existante (rôles v3), sans modèle "
            "d'apprentissage ; sa couverture par langue est rapportée dans diagnostic_langues_source",
            "le rendu console-texte ajoute TITRE:/PARAGRAPHE: autour du texte : l'écart "
            "plein − rsn mesure ce conteneur, pas une traduction",
            "mesure sur le split test du banc T0 uniquement, sans réglage ni sélection ; "
            "paires exploratoires Pride EN→DE rapportées à part du macro",
            "chrF mesure la surface ; une sortie inverse (langue source) peut conserver des "
            "cognates/ponctuation sans aucun transfert de langue",
            "le pipeline ne lit que des paragraphes 1:1 du banc T0 ; les paires 1:2/2:1 restent "
            "hors mesure",
        ],
        "prochaine_action": "T2 — modules langue (analyse + réalisation) pour en/fr puis de/es : "
                            "lexique, morphologie, rôles et réalisation RSN→surface par langue, "
                            "mesurer la couverture lexicale avant de rebrancher le décodeur.",
        "fichiers_work": {
            "prereg": PREREG_REL,
            "trace_par_exemple": str((t1dir / "resultats-par-exemple.jsonl").relative_to(RACINE))
            if (t1dir / "resultats-par-exemple.jsonl").is_relative_to(RACINE)
            else str(t1dir / "resultats-par-exemple.jsonl"),
            "trace_sha256": trace_sha,
            "echantillon": str(chemin_ech.relative_to(RACINE)) if chemin_ech.is_relative_to(RACINE)
            else str(chemin_ech),
            "echantillon_sha256": _sha_fichier(chemin_ech),
        },
        "secondes": round(time.time() - t0, 2),
    }
    if not args.sans_json:
        chemin_json = Path(args.json)
        chemin_json.parent.mkdir(parents=True, exist_ok=True)
        chemin_json.write_text(
            json.dumps(rapport, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False) + "\n",
            encoding="utf-8")
    print("\n=== T1 — synthèse ===")
    print(f"verdict {verdict} · directions positives {tout['directions_positives']}/{len(v1)}")
    print(f"V1 macro : plancher {rapport['totaux']['plancher_macro_v1']} · rsn {rapport['totaux']['rsn_macro_v1']} "
          f"· plein {rapport['totaux']['plein_macro_v1']} · delta plein-plancher "
          f"{rapport['totaux']['delta_plein_moins_plancher_macro_v1']}")
    print(f"V1 micro : plancher {rapport['totaux']['plancher_micro_v1']} · rsn {rapport['totaux']['rsn_micro_v1']} "
          f"· plein {rapport['totaux']['plein_micro_v1']}")
    for g, v in groupes.items():
        print(f"  {g:8s} n={v['n']:5d} plancher={v['plancher_moyen']:5.2f} rsn={v['rsn_moyen']:5.2f} "
              f"plein={v['plein_moyen']:5.2f} decale={v['reference_decalee_moyenne']:5.2f} "
              f"chg_perm_max={v['taux_changement_langue_permutee_max']:.3f}")
    print("durée", rapport["secondes"], "s")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--work", default=str(RACINE / "work" / "traduction-rsn"))
    ap.add_argument("--json", default=str(RACINE / "reports" / "traduction-rsn-t1.json"))
    ap.add_argument("--paires", default="", help="liste d'ids séparés par des virgules (défaut : toutes)")
    ap.add_argument("--sans-json", action="store_true")
    ap.add_argument("--sans-trace", action="store_true")
    return lancer(ap.parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
