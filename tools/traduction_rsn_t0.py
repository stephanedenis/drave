#!/usr/bin/env python3
"""traduction_rsn_t0.py — chantier T0 (R53) : inventaire, alignement et banc Gutenberg au paragraphe.

Construit de façon déterministe, hors réseau :
  1. l'inventaire des œuvres / langues / paires et leurs défauts d'édition ;
  2. l'alignement au paragraphe (Gale-Church + similarité de n-grammes rares) ;
  3. le banc figé : paires 1:1 uniquement, splits train/val/test par chapitre/bloc, empreintes ;
  4. le plancher chrF « copie source » par paire, ses contrôles (référence décalée, sortie vide) ;
  5. le contrôle de fuite (doublons exacts et quasi-doublons 5-grammes).

Sorties :
  - ``work/traduction-rsn/inventaire.json``
  - ``work/traduction-rsn/bench/<paire>.jsonl`` (reconstructible, non versionné)
  - ``work/traduction-rsn/bench-manifest.json``
  - ``reports/traduction-rsn-t0.json`` (JSON strict, versionné)

Usage :
  CUDA_VISIBLE_DEVICES="" python3 tools/traduction_rsn_t0.py
  python3 tools/traduction_rsn_t0.py --paires alice-au-pays-des-merveilles_en-fr --sans-json
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import sys
import time
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import traduction_rsn_commun as C  # noqa: E402


def _arrondi(x: float, n: int = 3) -> float:
    return round(float(x), n)


def _scores_floors(exemples: list[dict], shift: int = 1):
    """Plancher chrF copie source, inverse, et contrôle référence décalée."""
    if not exemples:
        return None
    directs = [C.chrf(e["source"], e["target"]) for e in exemples]
    inverses = [C.chrf(e["target"], e["source"]) for e in exemples]
    if len(exemples) > 1:
        decales = [C.chrf(e["source"], exemples[(i + shift) % len(exemples)]["target"])
                   for i, e in enumerate(exemples)]
    else:
        decales = [0.0]
    lo, hi = C.ic_bootstrap(directs, 2000, C.GRAINE)
    return {
        "n": len(exemples),
        "moyenne": _arrondi(sum(directs) / len(directs), 2),
        "ic95": [_arrondi(lo, 2), _arrondi(hi, 2)],
        "inverse_moyenne": _arrondi(sum(inverses) / len(inverses), 2),
        "reference_decalee_moyenne": _arrondi(sum(decales) / len(decales), 2),
        "sortie_vide": 0.0,
        "copie_source": _arrondi(sum(directs) / len(directs), 2),
    }


def _ecrire_jsonl(chemin: Path, exemples: list[dict], cfg: dict) -> str:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    lignes = []
    for e in exemples:
        rec = {
            "id": f"{cfg['id']}:{e['index_src']}",
            "oeuvre": cfg["oeuvre"],
            "paire": cfg["id"],
            "statut": cfg["statut"],
            "genre": cfg["genre"],
            "src": cfg["src"],
            "tgt": cfg["tgt"],
            "unite": str(e["unite"]),
            "split": e["split"],
            "index_src": e["index_src"],
            "index_tgt": e["index_tgt"],
            "source": e["source"],
            "target": e["target"],
            "sha_source": C.hacher_texte(e["source"]),
            "sha_target": C.hacher_texte(e["target"]),
        }
        lignes.append(json.dumps(rec, ensure_ascii=False, sort_keys=True))
    contenu = "\n".join(lignes) + ("\n" if lignes else "")
    chemin.write_text(contenu, encoding="utf-8")
    return hashlib.sha256(contenu.encode("utf-8")).hexdigest()




def _ecrire_echantillon(chemin: Path, exemples_par_paire: dict[str, list[dict]]) -> str:
    """Échantillon lisible : 2 paires par paire (30 % et 70 %), pour contrôle humain."""
    blocs = ["# Échantillon d'alignement T0 — 2 paires par paire (30 %, 70 %)\n"]
    for pid in sorted(exemples_par_paire):
        recs = exemples_par_paire[pid]
        if not recs:
            continue
        blocs.append(f"\n## {pid} ({len(recs)} paires 1:1)\n")
        for frac in (0.3, 0.7):
            r = recs[int(frac * (len(recs) - 1))]
            blocs.append(f"\n### {frac} · {r['unite']} · split={r['split']}\n\n")
            blocs.append("**S** : " + " ".join(r["source"].split())[:400] + "\n\n")
            blocs.append("**T** : " + " ".join(r["target"].split())[:400] + "\n\n")
    contenu = "".join(blocs)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(contenu, encoding="utf-8")
    return hashlib.sha256(contenu.encode("utf-8")).hexdigest()


def lancer(args) -> int:
    t_depart = time.time()
    sortie = Path(args.sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    inventaire = C.inventaire_corpus()
    (sortie / "inventaire.json").write_text(
        json.dumps(inventaire, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    cfg_par_id = {c["id"]: c for c in C.PAIRES}
    ids = args.paires.split(",") if args.paires else [c["id"] for c in C.PAIRES]
    for pid in ids:
        if pid not in cfg_par_id:
            raise SystemExit(f"[ERREUR] paire inconnue : {pid}")

    brut = {}
    stats_alignement = {}
    for pid in ids:
        t0 = time.time()
        cfg = cfg_par_id[pid]
        print(f"  alignement {pid} ...", flush=True)
        res = C.aligner_paire_complete(cfg, lam=args.lam, seuil=args.seuil)
        exemples = res["exemples"]
        for e in exemples:
            e["source_lang"] = cfg["src"]
            e["target_lang"] = cfg["tgt"]
        avant, info_split = C.attribuer_splits(exemples, pid, graine=args.graine)
        stats_alignement[pid] = {
            "stats": res["stats"],
            "split_avant_fuite": {
                "train": info_split.get("train", 0),
                "val": info_split.get("val", 0),
                "test": info_split.get("test", 0),
                "unites": info_split.get("unites", 0),
                "unites_par_split": info_split.get("unites_par_split", {}),
            },
            "secondes": round(time.time() - t0, 2),
        }
        brut[pid] = avant
        print(
            f"    {res['stats'].get('mode')} · 1:1={len(avant)} "
            f"(%s/%s/%s) · t={stats_alignement[pid]['secondes']}s"
            % (info_split.get("train", 0), info_split.get("val", 0), info_split.get("test", 0)),
            flush=True,
        )

    # Contrôle de fuite global (toutes paires confondues)
    apres, stats_fuite = C.controler_fuite(brut)

    # Bench JSONL + planchers par paire
    bench_dir = sortie / "bench"
    paires_rapport = {}
    manifeste = {"schema": "drave.traduction-rsn.bench", "version": 1, "graine": args.graine,
                 "paires": {}}
    totaux_splits = Counter()
    totaux_1_1 = 0
    planchers_v1_test = []
    planchers_v1_inverse = []
    planchers_v1_decalee = []
    micro_num = 0
    micro_den = 0
    for pid in ids:
        cfg = cfg_par_id[pid]
        exs = apres.get(pid, [])
        sha = _ecrire_jsonl(bench_dir / f"{pid}.jsonl", exs, cfg)
        rel = str((bench_dir / f"{pid}.jsonl").relative_to(RACINE)) if (bench_dir / f"{pid}.jsonl").is_relative_to(RACINE) else str(bench_dir / f"{pid}.jsonl")
        par_split = {s: [e for e in exs if e["split"] == s] for s in ("train", "val", "test")}
        floors = {s: _scores_floors(par_split[s]) for s in ("train", "val", "test")}
        for s, v in par_split.items():
            totaux_splits[s] += len(v)
        totaux_1_1 += len(exs)
        st_align = stats_alignement[pid]
        retires_train = max(0, st_align["split_avant_fuite"]["train"] - len(par_split["train"]))
        paire_info = {
            "oeuvre": cfg["oeuvre"],
            "src": cfg["src"],
            "tgt": cfg["tgt"],
            "genre": cfg["genre"],
            "statut": cfg["statut"],
            "reserves": cfg["reserves"],
            "alignement": st_align["stats"],
            "splits": {
                "train": len(par_split["train"]),
                "val": len(par_split["val"]),
                "test": len(par_split["test"]),
                "total": len(exs),
                "unites": st_align["split_avant_fuite"]["unites"],
                "unites_par_split": st_align["split_avant_fuite"]["unites_par_split"],
                "retires_train_fuite": retires_train,
            },
            "plancher": floors,
            "sha256_bench": sha,
            "bench": rel,
        }
        paires_rapport[pid] = paire_info
        manifeste["paires"][pid] = {
            "bench": rel, "sha256": sha, "n": len(exs),
            "splits": {s: len(par_split[s]) for s in ("train", "val", "test")},
            "statut": cfg["statut"],
        }
        if cfg["statut"] == "banc_v1" and floors["test"]:
            planchers_v1_test.append(floors["test"]["moyenne"])
            planchers_v1_inverse.append(floors["test"]["inverse_moyenne"])
            planchers_v1_decalee.append(floors["test"]["reference_decalee_moyenne"])
            micro_num += floors["test"]["moyenne"] * len(par_split["test"])
            micro_den += len(par_split["test"])

    # manifeste de bench
    manifeste["sha256_canonique"] = hashlib.sha256(
        json.dumps({k: v["sha256"] for k, v in manifeste["paires"].items()},
                   sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    (sortie / "bench-manifest.json").write_text(
        json.dumps(manifeste, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    echantillon_sha = _ecrire_echantillon(sortie / "echantillon.md", apres)

    macro_v1 = _arrondi(sum(planchers_v1_test) / len(planchers_v1_test), 2) if planchers_v1_test else None
    macro_inv = _arrondi(sum(planchers_v1_inverse) / len(planchers_v1_inverse), 2) if planchers_v1_inverse else None
    macro_dec = _arrondi(sum(planchers_v1_decalee) / len(planchers_v1_decalee), 2) if planchers_v1_decalee else None
    micro_v1 = _arrondi(micro_num / micro_den, 2) if micro_den else None

    rapport = {
        "schema": "drave.traduction-rsn.t0",
        "version": 1,
        "date": datetime.date.today().isoformat(),
        "ligne_roadmap": "T0 / R53",
        "graine": args.graine,
        "parametres": {
            "lambda_contenu": args.lam,
            "seuil_ngrammes_rares": args.seuil,
            "n_grammes": list(C.NS_NGRAMMES),
            "priorites_gale_church": {f"{k[0]}:{k[1]}": v for k, v in sorted(C.PRIORITES.items())},
            "bootstrap_tirages": 2000,
            "shingle_quasi_doublon": 5,
            "seuil_jaccard": 0.8,
        },
        "methodes": {
            "nettoyage": "suppression des marqueurs/en-têtes/pieds Project Gutenberg ; blocs séparés par "
                         "ligne vide (Gutenberg, Standard Ebooks, Projekt Gutenberg-DE) ; Wikisource FR : "
                         "lignes recollées si la précédente ne finit pas par une ponctuation terminale ; "
                         "paragraphes < 20 caractères ou sans 3 lettres exclus ; titres de chapitres exclus.",
            "chapitres": "titres CHAPTER/CHAPITRE/PART/ACT/SCENE/Letter/N. Brief/N. Kapitel/ordinal "
                         "allemand/romain seul ; TOC filtrée par la longueur du bloc suivant (≥ 800 "
                         "caractères) ; sous-titres courts sautés après un titre.",
            "alignement": "programmation dynamique de Gale-Church au paragraphe (perles 1:1, 1:2, 2:1, "
                          "1:3, 3:1, 2:2, 1:0, 0:1) avec coût log-longueur + prior - λ·cosinus TF-IDF "
                          "de n-grammes de caractères (3–4) rares (df ≤ seuil, lettres seules) ; "
                          "chapitre à chapitre quand les deux côtés ont le même nombre d'unités, sinon "
                          "global ; Crime et Châtiment : parties 1–5 chapitre à chapitre, partie 6 en "
                          "bloc, épilogue en 2 unités.",
            "validation": "n-grammes de caractères rares séparés par parité de hash : moitié pour le "
                          "score, moitié tenue à l'écart pour la validation (rappel exact et à ±1 perle, "
                          "contrôle par mélange des perles cibles) ; rappel des nombres (langue-"
                          "indépendants, exclus du score) ; échantillon humain de lecture des paires.",
            "banc": "seules les perles 1:1 (un paragraphe source, un paragraphe cible) sont retenues ; "
                    "les perles multi-paragraphes et non appariées sont comptées et écartées ; splits "
                    "train/val/test 70/10/20 par unité (chapitre ou bloc synthétique de 20 paragraphes) "
                    "après mélange déterministe (graine par paire).",
            "chrF": "chrF de tools/llm/mesure.py (n-grammes de caractères 1..6, β=2, échelle 0–100) ; "
                    "plancher = chrF(surface source, référence cible) sur le test ; contrôle = "
                    "référence décalée d'un paragraphe, sortie vide (0), copie source (= plancher par "
                    "définition).",
            "fuite": "hash sha256 du texte normalisé (casse/espaces) sur source et cible entre tous "
                     "les splits ; quasi-doublons 5-grammes de mots normalisés (Jaccard ≥ 0,8) par "
                     "langue et par côté ; les exemples de train touchés sont retirés du train.",
        },
        "corpus": inventaire,
        "banc": {
            "sha256_canonique": manifeste["sha256_canonique"],
            "paires": paires_rapport,
            "totaux": {
                "paires_configurees": len(ids),
                "paires_banc_v1": sum(1 for c in C.PAIRES if c["id"] in ids and c["statut"] == "banc_v1"),
                "paires_exploratoires": sum(1 for c in C.PAIRES if c["id"] in ids and c["statut"] == "exploratoire"),
                "paires_bloquees": len(C.PAIRES_BLOQUEES),
                "paires_1_1_total": totaux_1_1,
                "train": totaux_splits.get("train", 0),
                "val": totaux_splits.get("val", 0),
                "test": totaux_splits.get("test", 0),
                "plancher_test_macro_banc_v1": macro_v1,
                "plancher_test_micro_banc_v1": micro_v1,
                "plancher_inverse_macro_banc_v1": macro_inv,
                "controle_reference_decalee_macro_banc_v1": macro_dec,
            },
        },
        "verdict": (
            f"banc T0 figé : {sum(1 for c in C.PAIRES if c['statut'] == 'banc_v1')} paires banc V1 "
            f"+ 1 exploratoire + 1 bloquée ; {totaux_1_1} paires 1:1 ; plancher test macro V1 {macro_v1} ; "
            f"fuite exacte résiduelle {stats_fuite['fuite_exacte_residuelle_train_vs_val_test']}"
        ),
        "fuite": stats_fuite,
        "controles_t0": {
            "copie_source": "le plancher EST chrF(source, référence) ; toute traduction doit le dépasser",
            "sortie_vide": 0.0,
            "reference_decalee": "plancher par paire sur le test avec la cible décalée d'un paragraphe",
            "fuite_exacte_residuelle_train_vs_val_test": stats_fuite["fuite_exacte_residuelle_train_vs_val_test"],
            "echantillon": {
                "fichier": str((sortie / "echantillon.md").relative_to(RACINE))
                if (sortie / "echantillon.md").is_relative_to(RACINE) else str(sortie / "echantillon.md"),
                "sha256": echantillon_sha,
                "regle": "2 paires par paire à 30 % et 70 % du bench",
            },
        },
        "limites": [
            "les paires 1:1 écartent les découpes d'édition (1:2/2:1) ; la couverture est rapportée par paire",
            "alignement sans modèle : la similarité de n-grammes rares est faible entre langues éloignées "
            "(EN-DE) ; l'échantillon et la validation tenue à l'écart le quantifient",
            "les textes Gutenberg sont du domaine public et peuvent être présents dans des corpus "
            "d'entraînement antérieurs (N1/N2) : la fuite contrôlée ici est interne au banc ; un contrôle "
            "contre les corpus d'entraînement reste à faire en T3/T4",
            "petits N pour metamorphosis (70 paires) et genres mêlés (Romeo = théâtre versifié)",
            "le plancher dépend de l'implémentation chrF du dépôt et de l'orientation source→cible",
            "un seul langage cible par œuvre (pas de généralisation multi-cibles par œuvre)",
            "les évaluations humaines et l'élargissement du corpus restent en T2/T4",
        ],
        "prochaine_action": "T1 — baseline RSN/interlingua sur le banc T0 (en→fr puis fr→en) avec "
                            "contrôles surface source, langue permutée et paragraphes mélangés.",
        "fichiers_work": {
            "inventaire": str((sortie / "inventaire.json").relative_to(RACINE))
            if (sortie / "inventaire.json").is_relative_to(RACINE) else str(sortie / "inventaire.json"),
            "bench_manifest": str((sortie / "bench-manifest.json").relative_to(RACINE))
            if (sortie / "bench-manifest.json").is_relative_to(RACINE) else str(sortie / "bench-manifest.json"),
            "echantillon": str((sortie / "echantillon.md").relative_to(RACINE))
            if (sortie / "echantillon.md").is_relative_to(RACINE) else str(sortie / "echantillon.md"),
        },
        "secondes_totales": round(time.time() - t_depart, 2),
    }

    if not args.sans_json:
        chemin_json = Path(args.json)
        chemin_json.parent.mkdir(parents=True, exist_ok=True)
        chemin_json.write_text(
            json.dumps(rapport, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False) + "\n",
            encoding="utf-8",
        )

    print("\n=== T0 — synthèse ===")
    for pid in ids:
        p = paires_rapport[pid]
        ft = p["plancher"]["test"]
        if ft:
            al = p["alignement"]
            print(
                f"{pid:36s} {p['statut']:11s} 1:1={p['splits']['total']:5d} "
                f"({p['splits']['train']}/{p['splits']['val']}/{p['splits']['test']}) "
                f"plancher_test={ft['moyenne']:5.2f} [{ft['ic95'][0]:.1f},{ft['ic95'][1]:.1f}] "
                f"decale={ft['reference_decalee_moyenne']:5.2f} "
                f"valid={al['valid_r0']:.3f}/{al['valid_r1']:.3f} ctrl={al['valid_ctrl']:.3f} "
                f"num={al['num_r0']:.2f}"
            )
    print(f"macro banc_v1 : plancher test {macro_v1} · inverse {macro_inv} · décalée {macro_dec} · micro {micro_v1}")
    print(f"1:1 total={totaux_1_1} · train/val/test={totaux_splits.get('train',0)}/"
          f"{totaux_splits.get('val',0)}/{totaux_splits.get('test',0)} · fuite={stats_fuite}")
    print(f"durée {rapport['secondes_totales']} s")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sortie", default=str(RACINE / "work" / "traduction-rsn"))
    ap.add_argument("--json", default=str(RACINE / "reports" / "traduction-rsn-t0.json"))
    ap.add_argument("--paires", default="", help="liste d'ids séparés par des virgules (défaut : toutes)")
    ap.add_argument("--graine", type=int, default=C.GRAINE)
    ap.add_argument("--lam", type=float, default=C.LAMBDA_CONTENU)
    ap.add_argument("--seuil", type=int, default=C.SEUIL_NGRAMMES)
    ap.add_argument("--sans-json", action="store_true")
    return lancer(ap.parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
