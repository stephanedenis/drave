#!/usr/bin/env python3
"""n4_16_multiseed.py — N4.17 : stabilité multi-seed (seeds 1..5) de N4.16.

Seed 1 (N4.16, 76/80, E160 154/160) réutilisé depuis son évaluation existante ;
seeds 2, 3, 4, 5 entraînés ici par une copie paramétrée de la boucle
tools/sft_natif.py (init work/nuit-26-11/q28.pt, 800 pas, lot 4, lr 1e-4,
terminateur, torch.manual_seed(seed), random.Random(seed), GPU 1) sur le corpus
work/n4-diacritiques2/corpus_train_augmente.jsonl (1264 paires), puis évalués
sur E80 et E160 via work/n4-sft-142m/eval_split.py. Agrège moyenne, écart-type
échantillon, min/max ; pré-enregistrement avant tout entraînement.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import random
import statistics
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

CORPUS = RACINE / "work" / "n4-diacritiques2" / "corpus_train_augmente.jsonl"
MANIFESTE = RACINE / "work" / "n4-diacritiques2" / "manifeste.json"
INIT_Q28 = RACINE / "work" / "nuit-26-11" / "q28.pt"
EVAL_E80 = RACINE / "work" / "n4-couverture" / "eval_tenus_canonique.jsonl"
EVAL_E160 = RACINE / "work" / "n4-couverture" / "eval_tenus_deux_casses.jsonl"
EVAL_SPLIT = RACINE / "work" / "n4-sft-142m" / "eval_split.py"
SFT_REF = RACINE / "tools" / "sft_natif.py"
SORTIE_DEFAUT = RACINE / "work" / "n4-16-multiseed"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-17-multiseed.json"
RAPPORT_MD = RACINE / "reports" / "rapport-n4-17-multiseed.md"

EVAL_EXISTANTES = {
    1: {"chemin": RACINE / "work" / "n4-diacritiques2" / "eval_q28-diacritiques-ile.json",
        "torch_manual_seed": 1, "random_seed": 0,
        "source": "N4.16 (tools/sft_natif.py, évaluation existante)"},
}
# Bases q28 : E80 mesurée par N4.16 ; E160 réutilisée de N4.14 (même init q28.pt).
EVAL_BASE_E80 = RACINE / "work" / "n4-diacritiques2" / "eval_base_q28_e80.json"
EVAL_BASE_E160 = RACINE / "work" / "n4-seed2" / "eval_base.json"

SEEDS_TOUS = [1, 2, 3, 4, 5]
SEEDS_NOUVEAUX = [2, 3, 4, 5]
SEED_DETERMINISME = 2
N_PAS = 800
LOT = 4
LR = 1e-4
N_ATTENDU = 1264
N_E80 = 80
N_E160 = 160
SEUIL_EXACT_N = 64  # porte N4 existante (>= 64/80, 80 %), pas un nouveau seuil
NOM_NEGATIF = "NEGATIF_N4_17_SEED_SOUS_64"
NOM_POSITIF = "POSITIF_N4_17_MULTISEED_5SEEDS"


def sha256(chemin: pathlib.Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]


def _refuser_constante(x: str):
    raise ValueError(f"JSON non strict : constante non finie {x}")


def verifier_fini(obj) -> None:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise ValueError(f"valeur non finie : {obj}")
    elif isinstance(obj, dict):
        for v in obj.values():
            verifier_fini(v)
    elif isinstance(obj, list):
        for v in obj:
            verifier_fini(v)


def lire_json_strict(chemin: pathlib.Path):
    obj = json.loads(chemin.read_text(encoding="utf-8"),
                     parse_constant=_refuser_constante)
    verifier_fini(obj)
    return obj


def ecrire_json_strict(obj, chemin: pathlib.Path) -> None:
    verifier_fini(obj)
    texte = json.dumps(obj, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
    json.loads(texte, parse_constant=_refuser_constante)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")


def python_gpu() -> str:
    candidat = pathlib.Path.home() / "gpu-env" / "bin" / "python"
    return str(candidat) if candidat.exists() else sys.executable


def rel(chemin: pathlib.Path) -> str:
    return str(chemin.relative_to(RACINE)) if chemin.is_relative_to(RACINE) else str(chemin)


def exemple(p: dict, maxlen: int = 128, terminateur: bool = True):
    """Même encodage que tools/sft_natif.py."""
    q = ("Q: " + p["q"] + "\nR:").encode()
    r = (" " + p["r"] + ("\n" if terminateur else "")).encode()
    ids = (q + r)[:maxlen]
    n_q = min(len(q), len(ids))
    return list(ids), n_q


def preregistrer(sortie_dir: pathlib.Path, seeds: list[int] | None = None) -> dict:
    """Écrit le pré-enregistrement N4.17 une seule fois (avant tout entraînement)."""
    if seeds is None:
        seeds = list(SEEDS_TOUS)
    chemin = sortie_dir / "preregistrement.md"
    sortie_dir.mkdir(parents=True, exist_ok=True)
    if not chemin.exists():
        texte = (
            "# N4.17 — Pré-enregistrement : stabilité multi-seed (5 seeds) de N4.16\n\n"
            f"**Horodatage d'écriture (UTC)** : {utc()} — rédigé avant l'entraînement des seeds 2, 3, 4, 5.\n\n"
            "## Question et dispositif gelé\n"
            "- Seeds 1..5 : seed 1 (N4.16) réutilisé depuis son évaluation existante ; "
            "seeds 2, 3, 4, 5 entraînés ici par `tools/n4_16_multiseed.py`, boucle copiée de "
            f"`{SFT_REF.relative_to(RACINE)}` (sha256 `{sha256(SFT_REF)}`).\n"
            f"- Corpus : `{CORPUS.relative_to(RACINE)}` ({N_ATTENDU} paires), "
            f"sha256 `{sha256(CORPUS)}`.\n"
            f"- Initialisation : `{INIT_Q28.relative_to(RACINE)}`, sha256 `{sha256(INIT_Q28)}`.\n"
            f"- Hyperparamètres : {N_PAS} pas, lot {LOT}, lr {LR}, terminateur `\\n`, "
            "device cuda (GPU 1 : `CUDA_VISIBLE_DEVICES=1`).\n"
            "- Aléa : seeds 2, 3, 4, 5 via `torch.manual_seed(seed)` et `random.Random(seed)` ; "
            "seed 1 réutilisé avec torch 1 / random 0 (N4.16), tel quel.\n"
            f"- Évaluation : `{EVAL_SPLIT.relative_to(RACINE)}`, greedy 32 octets, arrêt `\\n`.\n"
            f"- E80 : `{EVAL_E80.relative_to(RACINE)}`, sha256 `{sha256(EVAL_E80)}`.\n"
            f"- E160 (indicatif) : `{EVAL_E160.relative_to(RACINE)}`, sha256 `{sha256(EVAL_E160)}`.\n\n"
            "## Critère pré-enregistré (descriptif, sans nouveau seuil caché)\n"
            "- **Primaire** : rapporter l'effectif exact(E80) des 5 seeds, leur moyenne, écart-type "
            "d'échantillon (n-1) et de population (n), min et max, et le détail par règle. Aucun seuil "
            "n'est appliqué à la moyenne : pas de nouveau seuil caché.\n"
            "- **Secondaire (indicatif)** : même agrégation pour E160.\n"
            f"- **Négatif nommé** `{NOM_NEGATIF}` si au moins un seed a exact(E80) < {SEUIL_EXACT_N}/{N_E80} "
            f"(porte N4 existante >= 80,00 %), sans requalification.\n"
            f"- Sinon, si tous les contrôles passent, code `{NOM_POSITIF}` (descriptif de la stabilité).\n\n"
            "## Contrôles pré-enregistrés\n"
            "- Base q28 (0/80 attendu sur E80, 0/160 sur E160) : évaluations existantes "
            f"`{EVAL_BASE_E80.relative_to(RACINE)}` (E80) et `{EVAL_BASE_E160.relative_to(RACINE)}` "
            "(E160, même init q28.pt).\n"
            "- Fuite des 10 mots tenus dans le corpus d'entraînement : 0 occurrence attendue.\n"
            f"- Déterminisme : rejeu complet du seed {SEED_DETERMINISME} (même seed) -> mêmes poids et mêmes "
            "sorties d'évaluation ; JSON strict (aucun NaN/Infinity, allow_nan=False).\n\n"
            "## Limites pré-enregistrées\n"
            "- 5 seeds seulement ; un seul corpus (1264 paires), un seul jeu d'hyperparamètres, 800 pas.\n"
            "- E80 = 80 paires / 10 mots tenus (±1 exemple = ±1,25 point) ; E160 indicatif.\n"
            "- Seed 1 réutilisé depuis N4.16 (couple RNG 1/0) alors que 2-5 suivent (s/s).\n"
        )
        chemin.write_text(texte, encoding="utf-8")
    return {"chemin": rel(chemin), "sha256": sha256(chemin), "ecrit_utc": utc()}


def statistiques(valeurs: list[float]) -> dict:
    """Moyenne, écart-types (échantillon n-1 et population n), min et max."""
    return {
        "n": len(valeurs),
        "valeurs": list(valeurs),
        "moyenne": round(statistics.fmean(valeurs), 6),
        "ecart_type_echantillon": round(statistics.stdev(valeurs), 6) if len(valeurs) > 1 else 0.0,
        "ecart_type_population": round(statistics.pstdev(valeurs), 6),
        "min": min(valeurs),
        "max": max(valeurs),
    }


def entrainer_seed(seed: int, seed_dir: pathlib.Path, pas: int = N_PAS,
                   prereg: pathlib.Path | None = None) -> dict:
    """Copie paramétrée par seed de la boucle tools/sft_natif.py (GPU 1 seul)."""
    if prereg is None:
        prereg = seed_dir.parent / "preregistrement.md"
    if not prereg.exists():
        raise SystemExit("pré-enregistrement absent : lancer --etape prereg")
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "1":
        raise SystemExit("CUDA_VISIBLE_DEVICES=1 requis")
    import torch
    import torch.nn.functional as F
    from tools.native_model import NativeConfig, NativeModel

    seed_dir.mkdir(parents=True, exist_ok=True)
    chemin_log = seed_dir / "train.log"
    debut = utc()
    data = lire_jsonl(CORPUS)
    if len(data) != N_ATTENDU:
        raise AssertionError(f"corpus attendu {N_ATTENDU} paires, trouvé {len(data)}")
    sortie = seed_dir / f"q28-seed{seed}.pt"
    with chemin_log.open("w", encoding="utf-8") as f:
        f.write(f"start {debut}\nseed={seed} pas={pas} lot={LOT} lr={LR} terminateur=True\n")
        f.flush()
        torch.manual_seed(seed)
        ck = torch.load(INIT_Q28, map_location="cpu", weights_only=False)
        cfg = NativeConfig(**{k: v for k, v in ck["config"].items()
                              if k in NativeConfig.__annotations__})
        m = NativeModel(cfg).to("cuda")
        m.load_state_dict(ck["state"], strict=False)
        opt = torch.optim.AdamW(m.parameters(), lr=LR, weight_decay=0.0)
        rng = random.Random(seed)
        for p in range(1, pas + 1):
            m.train()
            ex = [exemple(rng.choice(data), terminateur=True) for _ in range(LOT)]
            L = max(len(x[0]) for x in ex)
            x = torch.zeros((LOT, L), dtype=torch.long, device="cuda")
            y = torch.full((LOT, L), -100, dtype=torch.long, device="cuda")
            for i, (ids, nq) in enumerate(ex):
                x[i, :len(ids)] = torch.tensor(ids, device="cuda")
                y[i, nq - 1:len(ids) - 1] = torch.tensor(ids[nq:], device="cuda")
            logits = m(x)["logits"]
            perte = F.cross_entropy(logits.reshape(-1, 256), y.reshape(-1),
                                    ignore_index=-100)
            opt.zero_grad(); perte.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
            if p % 100 == 0:
                ligne = f"pas {p} · perte {perte.item():.4f}"
                print(f"[seed {seed}] {ligne}", flush=True)
                f.write(ligne + "\n"); f.flush()
        m.eval()
        torch.save({"config": cfg.__dict__, "state": m.state_dict()}, sortie)
        f.write(f"end {utc()}\n")
    info = {
        "debut_utc": debut, "fin_utc": utc(), "seed": seed,
        "torch_manual_seed": seed, "random_seed": seed,
        "pas": pas, "lot": LOT, "lr": LR, "terminateur": True,
        "cuda_visible_devices": "1",
        "corpus": rel(CORPUS), "corpus_sha256": sha256(CORPUS),
        "init_q28": rel(INIT_Q28), "init_q28_sha256": sha256(INIT_Q28),
        "sft_reference": rel(SFT_REF), "sft_reference_sha256": sha256(SFT_REF),
        "prereg_sha256": sha256(prereg),
        "sortie": rel(sortie), "sortie_sha256": sha256(sortie),
        "log": rel(chemin_log),
    }
    ecrire_json_strict(info, seed_dir / "train_meta.json")
    return info


JEUX = [("tenus_canonique", EVAL_E80), ("tenus_deux_casses", EVAL_E160)]


def lancer_eval(modele: pathlib.Path, jeux: list[tuple[str, pathlib.Path]],
                sortie: pathlib.Path, log: pathlib.Path) -> dict:
    specs = [f"{nom}={rel(chemin)}" for nom, chemin in jeux]
    cmd = [python_gpu(), str(EVAL_SPLIT), "--modele", str(modele), "--device", "cuda"]
    for spec in specs:
        cmd += ["--jeu", spec]
    cmd += ["--sortie", str(sortie)]
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONPATH"] = str(RACINE) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("w", encoding="utf-8") as f:
        f.write(f"start {utc()}\ncommande: {' '.join(cmd)}\n"); f.flush()
        subprocess.run(cmd, cwd=RACINE, env=env, stdout=f,
                       stderr=subprocess.STDOUT, check=True)
        f.write(f"end {utc()}\n")
    return lire_json_strict(sortie)


def evaluer_seed(seed: int, seed_dir: pathlib.Path) -> dict:
    modele = seed_dir / f"q28-seed{seed}.pt"
    if not modele.exists():
        raise SystemExit(f"modèle seed={seed} absent : {rel(modele)}")
    return lancer_eval(modele, JEUX, seed_dir / f"eval_seed{seed}.json",
                       seed_dir / f"eval_seed{seed}.log")


def verifier_fuite_corpus() -> dict:
    from tools import generer_consignes_couverture as g
    tenus = lire_json_strict(MANIFESTE)["selection"]["liste_mots_tenus"]
    exemples = lire_jsonl(CORPUS)
    f = g.verifier_fuite(exemples, tenus)
    return {
        "mots_tenus": list(tenus),
        "n_paires": len(exemples),
        "occurrences_train": f["occurrences_train"],
        "occurrences_par_mot": f["occurrences_par_mot"],
        "fuite": bool(f["fuite"]),
        "methode": "sous-chaîne insensible à la casse (casefold) sur q + ' ' + r",
    }


def resumer_eval(resultat: dict, jeu: str) -> dict:
    from tools import generer_consignes_couverture as g
    libelle_vers_regle = {r[1]: r[0] for r in g.REGLES}
    j = resultat["jeux"][jeu]
    det = j["details"]
    par_regle: dict[str, dict] = {}
    for d in det:
        regle = libelle_vers_regle.get(d["q"].split(" : ", 1)[0], "inconnue")
        e = par_regle.setdefault(regle, {"n": 0, "exact_n": 0, "prefixe_n": 0})
        e["n"] += 1; e["exact_n"] += int(bool(d["exact"]))
        e["prefixe_n"] += int(bool(d["prefixe"]))
    for e in par_regle.values():
        e["exact"] = f"{e['exact_n']}/{e['n']}"
        e["prefixe"] = f"{e['prefixe_n']}/{e['n']}"
        e["exact_pct"] = round(100.0 * e["exact_n"] / e["n"], 2)
        e["prefixe_pct"] = round(100.0 * e["prefixe_n"] / e["n"], 2)
    echecs = [
        {"q": d["q"], "attendu": d["attendu"], "obtenu": d["obtenu"],
         "prefixe": bool(d["prefixe"]),
         "regle": libelle_vers_regle.get(d["q"].split(" : ", 1)[0], "inconnue")}
        for d in det if not d["exact"]
    ]
    return {
        "jeu": jeu, "n": j["n"], "exact_n": j["exact_n"],
        "prefixe_n": j["prefixe_n"], "exact": j["exact"], "prefixe": j["prefixe"],
        "exact_pct": round(100.0 * j["exact_n"] / j["n"], 2),
        "prefixe_pct": round(100.0 * j["prefixe_n"] / j["n"], 2),
        "par_regle": {r: par_regle[r] for r in g.LIBELLES if r in par_regle},
        "echecs": echecs,
    }


def chemin_eval_seed(sortie_dir: pathlib.Path, seed: int) -> pathlib.Path:
    if seed in EVAL_EXISTANTES:
        return EVAL_EXISTANTES[seed]["chemin"]
    return sortie_dir / f"seed{seed}" / f"eval_seed{seed}.json"


def collecter_seeds(sortie_dir: pathlib.Path, seeds: list[int]) -> dict:
    depuis = {str(s): EVAL_EXISTANTES[s]["source"] for s in EVAL_EXISTANTES}
    seeds_data: dict[str, dict] = {}
    for seed in seeds:
        chemin = chemin_eval_seed(sortie_dir, seed)
        if not chemin.exists():
            raise SystemExit(f"évaluation seed={seed} absente : {rel(chemin)}")
        ev = lire_json_strict(chemin)
        resume = {
            "source": depuis.get(str(seed), "N4.17 (tools/n4_16_multiseed.py, entraînement + évaluation)"),
            "eval_chemin": rel(chemin), "eval_sha256": sha256(chemin),
            "e80": resumer_eval(ev, "tenus_canonique"),
            "e160": resumer_eval(ev, "tenus_deux_casses"),
        }
        if seed in EVAL_EXISTANTES:
            resume["torch_manual_seed"] = EVAL_EXISTANTES[seed]["torch_manual_seed"]
            resume["random_seed"] = EVAL_EXISTANTES[seed]["random_seed"]
        else:
            meta_chemin = sortie_dir / f"seed{seed}" / "train_meta.json"
            meta = lire_json_strict(meta_chemin) if meta_chemin.exists() else {}
            resume["torch_manual_seed"] = meta.get("torch_manual_seed", seed)
            resume["random_seed"] = meta.get("random_seed", seed)
            resume["modele_chemin"] = meta.get("sortie")
            resume["modele_sha256"] = meta.get("sortie_sha256")
        seeds_data[str(seed)] = resume
    return seeds_data


def agreger(seeds_data: dict, seeds: list[int]) -> dict:
    clefs = [str(s) for s in seeds]
    out: dict = {"n_seeds": len(seeds), "seeds": list(seeds)}
    for jeu, court in [("e80", "e80"), ("e160", "e160")]:
        exact_n = [seeds_data[c][jeu]["exact_n"] for c in clefs]
        pct = [seeds_data[c][jeu]["exact_pct"] for c in clefs]
        out[court] = {
            "n": seeds_data[clefs[0]][jeu]["n"],
            "exact_n": statistiques(exact_n),
            "exact_pct": statistiques(pct),
        }
    par_regle: dict[str, dict] = {"tenus_canonique": {}, "tenus_deux_casses": {}}
    for jeu_long, jeu_court in [("tenus_canonique", "e80"), ("tenus_deux_casses", "e160")]:
        regles = list(seeds_data[clefs[0]][jeu_court]["par_regle"].keys())
        for regle in regles:
            ns = [seeds_data[c][jeu_court]["par_regle"].get(regle, {"exact_n": 0})["exact_n"]
                  for c in clefs]
            n_regle = seeds_data[clefs[0]][jeu_court]["par_regle"][regle]["n"]
            pcts = [round(100.0 * x / n_regle, 2) for x in ns]
            par_regle[jeu_long][regle] = {
                "n": n_regle, "exact_n_par_seed": ns,
                "exact_n": statistiques(ns),
                "exact_pct": statistiques(pcts),
            }
    out["par_regle"] = par_regle
    return out


def controle_bool(x) -> bool:
    return bool(x)


def decider_verdict(seeds_data: dict, base_e80: dict, fuite_occ: int,
                    determinisme_ok: bool = True, json_strict_ok: bool = True) -> dict:
    clefs = list(seeds_data.keys())
    vals_e80 = [seeds_data[c]["e80"]["exact_n"] for c in clefs]
    mean_e80 = round(statistics.fmean(vals_e80), 6)
    std_e80 = round(statistics.stdev(vals_e80), 6) if len(vals_e80) > 1 else 0.0
    if fuite_occ != 0:
        code, positif = "INVALIDE_FUITE", False
        libelle = f"INVALIDE_FUITE : {fuite_occ} occurrence(s) de mots tenus dans le train"
    elif not (base_e80.get("n") == N_E80 and base_e80.get("exact_n") == 0):
        code, positif = "INVALIDE_CONTROLE_BASE", False
        libelle = (f"INVALIDE_CONTROLE_BASE : base q28 = {base_e80.get('exact_n')}/"
                   f"{base_e80.get('n')} (attendu 0/80)")
    elif any(seeds_data[c]["e80"]["n"] != N_E80 for c in clefs):
        code, positif = "INVALIDE_E80", False
        libelle = "INVALIDE_E80 : au moins un seed n'a pas n = 80 sur E80"
    elif not determinisme_ok:
        code, positif = "INVALIDE_DETERMINISME", False
        libelle = "INVALIDE_DETERMINISME : le rejeu du seed 2 diffère du run principal"
    elif not json_strict_ok:
        code, positif = "INVALIDE_JSON", False
        libelle = "INVALIDE_JSON : sortie JSON non stricte"
    else:
        sous_seuil = [int(c) for c in clefs if seeds_data[c]["e80"]["exact_n"] < SEUIL_EXACT_N]
        if sous_seuil:
            code, positif = NOM_NEGATIF, False
            libelle = (f"{NOM_NEGATIF} : seed(s) {sous_seuil} sous {SEUIL_EXACT_N}/{N_E80} "
                       f"(moyenne E80 {mean_e80:.2f}/80, ecart-type {std_e80:.2f})")
        elif len(clefs) != 5:
            code, positif = "INVALIDE_N_SEEDS", False
            libelle = f"INVALIDE_N_SEEDS : {len(clefs)} seeds au lieu de 5"
        else:
            code, positif = NOM_POSITIF, True
            libelle = (f"{NOM_POSITIF} : 5 seeds >= {SEUIL_EXACT_N}/{N_E80}, "
                       f"moyenne E80 {mean_e80:.2f}/80 (ecart-type {std_e80:.2f})")
    return {
        "code": code, "positif": positif,
        "negatif_nomme": None if positif else code,
        "libelle": libelle,
        "critere": ("rapporter moyenne/ecart-type/min/max de l'exact E80 et E160 sur 5 seeds, "
                    "sans seuil sur la moyenne ; negatif nomme "
                    f"{NOM_NEGATIF} si un seed < {SEUIL_EXACT_N}/{N_E80} ; "
                    "base q28 0/80, fuite 0, determinisme et JSON strict"),
        "exact_n_e80_par_seed": {c: seeds_data[c]["e80"]["exact_n"] for c in clefs},
        "moyenne_e80": mean_e80, "ecart_type_e80": std_e80,
        "seuil_exact_n": SEUIL_EXACT_N, "n_e80": N_E80,
        "seeds_sous_seuil": [int(c) for c in clefs
                             if seeds_data[c]["e80"]["exact_n"] < SEUIL_EXACT_N],
        "base_exact_n": base_e80.get("exact_n"), "base_n": base_e80.get("n"),
        "fuite_occurrences": fuite_occ,
        "determinisme_ok": controle_bool(determinisme_ok),
        "json_strict_ok": controle_bool(json_strict_ok),
    }


def comparer_modeles(chemin_a: pathlib.Path, chemin_b: pathlib.Path) -> dict:
    import torch
    a = torch.load(chemin_a, map_location="cpu", weights_only=False)
    b = torch.load(chemin_b, map_location="cpu", weights_only=False)
    sa, sb = a["state"], b["state"]
    memes_cles = list(sa.keys()) == list(sb.keys())
    differentes = []
    if memes_cles:
        for k in sa:
            if not torch.equal(sa[k], sb[k]):
                differentes.append(k)
    return {
        "sha256_identiques": sha256(chemin_a) == sha256(chemin_b),
        "memes_cles": memes_cles,
        "cles_differentes": differentes[:20],
        "n_cles_differentes": len(differentes),
        "etats_identiques": memes_cles and not differentes,
    }


def verifier_determinisme(sortie_dir: pathlib.Path, seed: int = SEED_DETERMINISME,
                          pas: int = N_PAS) -> dict:
    """Rejeu complet du seed choisi : compare poids et sorties d'évaluation."""
    modele = sortie_dir / f"seed{seed}" / f"q28-seed{seed}.pt"
    eval_principal = sortie_dir / f"seed{seed}" / f"eval_seed{seed}.json"
    if not modele.exists() or not eval_principal.exists():
        raise SystemExit(f"run principal seed={seed} incomplet pour le déterminisme")
    rejeu_dir = sortie_dir / "determinisme" / f"seed{seed}-rejeu"
    meta = entrainer_seed(seed, rejeu_dir, pas, prereg=sortie_dir / "preregistrement.md")
    eval_rejeu = rejeu_dir / f"eval_seed{seed}.json"
    lancer_eval(rejeu_dir / f"q28-seed{seed}.pt", JEUX, eval_rejeu,
                rejeu_dir / f"eval_seed{seed}.log")
    ev_a = lire_json_strict(eval_principal)
    ev_b = lire_json_strict(eval_rejeu)
    jeux_ok = {}
    for nom in ["tenus_canonique", "tenus_deux_casses"]:
        ja, jb = ev_a["jeux"][nom], ev_b["jeux"][nom]
        jeux_ok[nom] = {
            "exact_n_principal": ja["exact_n"], "exact_n_rejeu": jb["exact_n"],
            "prefixe_n_principal": ja["prefixe_n"], "prefixe_n_rejeu": jb["prefixe_n"],
            "details_identiques": ja["details"] == jb["details"],
        }
    modeles = comparer_modeles(modele, rejeu_dir / f"q28-seed{seed}.pt")
    eval_identique = all(x["details_identiques"] for x in jeux_ok.values())
    info = {
        "seed_rejoue": seed, "pas": pas,
        "modele_principal": rel(modele), "modele_rejeu": rel(rejeu_dir / f"q28-seed{seed}.pt"),
        "eval_principal": rel(eval_principal), "eval_rejeu": rel(eval_rejeu),
        "modeles": modeles, "jeux": jeux_ok, "eval_identique": eval_identique,
        "ok": bool(modeles["etats_identiques"] and eval_identique),
        "train_meta_rejeu": meta,
    }
    ecrire_json_strict(info, sortie_dir / "determinisme" / "rejeu.json")
    return info


def construire_synthese(sortie_dir: pathlib.Path, seeds: list[int],
                        determinisme: dict, prereg_sha: str | None = None) -> dict:
    ev_base_e80 = lire_json_strict(EVAL_BASE_E80)
    ev_base_e160 = lire_json_strict(EVAL_BASE_E160)
    base_e80 = resumer_eval(ev_base_e80, "tenus_canonique")
    base_e160 = resumer_eval(ev_base_e160, "tenus_deux_casses")
    fuite = verifier_fuite_corpus()
    seeds_data = collecter_seeds(sortie_dir, seeds)
    agregat = agreger(seeds_data, seeds)
    json_strict_ok = True  # toutes les lectures/écritures passent par lire/ecrire_json_strict
    verdict = decider_verdict(seeds_data, base_e80, fuite["occurrences_train"],
                              bool(determinisme.get("ok")), json_strict_ok)
    controles = {
        "base_q28_e80": f"{base_e80['exact_n']}/{base_e80['n']}",
        "base_q28_e160": f"{base_e160['exact_n']}/{base_e160['n']}",
        "base_q28_ok": bool(base_e80["n"] == N_E80 and base_e80["exact_n"] == 0
                            and base_e160["n"] == N_E160 and base_e160["exact_n"] == 0),
        "base_q28_source_e80": rel(EVAL_BASE_E80),
        "base_q28_source_e80_sha256": sha256(EVAL_BASE_E80),
        "base_q28_source_e160": rel(EVAL_BASE_E160),
        "base_q28_source_e160_sha256": sha256(EVAL_BASE_E160),
        "fuite": fuite,
        "fuite_ok": fuite["occurrences_train"] == 0,
        "determinisme": determinisme,
        "determinisme_ok": bool(determinisme.get("ok")),
        "json_strict_ok": json_strict_ok,
        "seeds_e80_n_ok": all(seeds_data[str(s)]["e80"]["n"] == N_E80 for s in seeds),
        "seeds_e160_n_ok": all(seeds_data[str(s)]["e160"]["n"] == N_E160 for s in seeds),
    }
    prereg_chemin = sortie_dir / "preregistrement.md"
    prereg_ecrit = dt.datetime.fromtimestamp(
        prereg_chemin.stat().st_mtime, tz=dt.timezone.utc
    ).strftime("%Y-%m-%d %H:%M:%S UTC")
    synthese = {
        "tache": "N4.17",
        "sujet": "stabilité multi-seed (5 seeds) de N4.16 (30 mots accentués dont î)",
        "ligne_roadmap": "N4",
        "mesure_utc": utc(),
        "hyperparametres": {"pas": N_PAS, "lot": LOT, "lr": LR, "terminateur": True,
                            "device": "cuda", "cuda_visible_devices": "1"},
        "corpus": {"chemin": rel(CORPUS), "n": len(lire_jsonl(CORPUS)),
                   "sha256": sha256(CORPUS)},
        "init_q28": {"chemin": rel(INIT_Q28), "sha256": sha256(INIT_Q28)},
        "eval_e80": {"chemin": rel(EVAL_E80), "n": N_E80, "sha256": sha256(EVAL_E80)},
        "eval_e160": {"chemin": rel(EVAL_E160), "n": N_E160, "sha256": sha256(EVAL_E160)},
        "preregistrement": {"chemin": rel(prereg_chemin),
                            "sha256": prereg_sha or sha256(prereg_chemin),
                            "ecrit_utc": prereg_ecrit},
        "seeds": seeds_data,
        "agregat": agregat,
        "base_q28": {"e80": base_e80, "e160": base_e160},
        "controles": controles,
        "verdict": verdict,
        "limites": [
            "5 seeds seulement (1..5) : borne imparfaite de la variance de seed",
            "un seul corpus (1264 paires), un seul jeu d'hyperparamètres (800 pas, lot 4, lr 1e-4, terminateur)",
            "E80 = 80 paires / 10 mots tenus (±1 exemple = ±1,25 point) ; E160 indicatif (160 paires)",
            "seed 1 réutilisé depuis N4.16 (torch 1 / random 0), seeds 2-5 en (s/s) : conventions RNG mélangées",
            "un seul GPU (GPU 1), pas de mesure d'incertitude d'évaluation (greedy déterministe)",
        ],
    }
    synthese["fichiers"] = {
        "orchestrateur": "tools/n4_16_multiseed.py",
        "test": "tools/tests/test_n4_16_multiseed.py",
        "preregistrement": rel(prereg_chemin),
        "determinisme": rel(sortie_dir / "determinisme" / "rejeu.json"),
        "seeds": {str(s): rel(sortie_dir / f"seed{s}") for s in seeds if s not in EVAL_EXISTANTES},
        "rapport_json": "reports/resultats-n4-17-multiseed.json",
        "rapport_md": "reports/rapport-n4-17-multiseed.md",
    }
    synthese["ligne_en_cours"] = ligne_en_cours(synthese)
    synthese["commit"] = "aucun"
    synthese["blocage"] = "aucun"
    return synthese


def ligne_en_cours(s: dict) -> str:
    v = s["verdict"]
    a = s["agregat"]
    e80 = a["e80"]["exact_n"]
    e160 = a["e160"]["exact_n"]
    det = "ok" if s["controles"]["determinisme_ok"] else "echec"
    return (
        f"N4.17 multi-seed N4.16 (5 seeds) : {v['code']} — E80 moyenne {e80['moyenne']:.2f}/80 "
        f"(ecart-type {e80['ecart_type_echantillon']:.2f}, min {e80['min']}, max {e80['max']}), "
        f"E160 moyenne {e160['moyenne']:.2f}/160 "
        f"(ecart-type {e160['ecart_type_echantillon']:.2f}) ; "
        f"base {s['controles']['base_q28_e80']}, fuite "
        f"{s['controles']['fuite']['occurrences_train']}, determinisme {det} ; "
        "limites : 5 seeds, un corpus/hyperparametres, E80 80 paires."
    )


def _tableaux(s: dict) -> dict:
    seeds = list(s["seeds"].keys())
    lignes_seeds = []
    for cle in seeds:
        d = s["seeds"][cle]
        e80, e160 = d["e80"], d["e160"]
        lignes_seeds.append(
            f"| {cle} | {d['torch_manual_seed']}/{d['random_seed']} | "
            f"{e80['exact']} ({e80['exact_pct']:.2f} %) | "
            f"{e160['exact']} ({e160['exact_pct']:.2f} %) | {d['source']} |"
        )
    a = s["agregat"]
    lignes_agregat = []
    for nom, jeu in [("E80", "e80"), ("E160", "e160")]:
        n = a[jeu]["n"]
        exact_n, pct = a[jeu]["exact_n"], a[jeu]["exact_pct"]
        lignes_agregat.append(
            f"| {nom} | {n} | {exact_n['moyenne']:.2f}/{n} | {exact_n['ecart_type_echantillon']:.2f} "
            f"({exact_n['ecart_type_population']:.2f}) | {pct['moyenne']:.2f} % | "
            f"{exact_n['min']}/{n} – {exact_n['max']}/{n} |"
        )
    lignes_regles = []
    regles = list(a["par_regle"]["tenus_canonique"].keys())
    for r in regles:
        x80 = a["par_regle"]["tenus_canonique"][r]
        x160 = a["par_regle"]["tenus_deux_casses"].get(r)
        c160 = ("—", "—")
        if x160:
            c160 = (
                f"{x160['exact_n']['moyenne']:.2f}/{x160['n']}",
                f"{x160['exact_n']['min']}–{x160['exact_n']['max']}",
            )
        lignes_regles.append(
            f"| `{r}` | {x80['exact_n']['moyenne']:.2f}/{x80['n']} "
            f"(min {x80['exact_n']['min']}, max {x80['exact_n']['max']}) | "
            f"{c160[0]} (min {c160[1].replace('–', ', max ')}) |"
        )
    echecs = []
    for cle in seeds:
        ech = s["seeds"][cle]["e80"]["echecs"]
        if not ech:
            echecs.append(f"- seed {cle} : aucun échec exact E80")
            continue
        detail = " ; ".join(
            f"`{x['q']}` attendu `{x['attendu']}` obtenu `{x['obtenu']}`" for x in ech
        )
        echecs.append(f"- seed {cle} ({len(ech)} échec(s) E80) : {detail}")
    return {"seeds": "\n".join(lignes_seeds), "agregat": "\n".join(lignes_agregat),
            "regles": "\n".join(lignes_regles), "echecs": "\n".join(echecs)}


def texte_rapport(s: dict) -> str:
    v, c, a = s["verdict"], s["controles"], s["agregat"]
    e80n, e160n = a["e80"]["exact_n"], a["e160"]["exact_n"]
    e80p, e160p = a["e80"]["exact_pct"], a["e160"]["exact_pct"]
    t = _tableaux(s)
    det = c["determinisme"]
    etats = det.get("modeles", {}).get("etats_identiques")
    eval_id = det.get("eval_identique")
    base, base160, fuite = c["base_q28_e80"], c["base_q28_e160"], c["fuite"]
    fait = (
        f"Verdict `{v['code']}` — {v['libelle']}. Moyenne E80 = {e80n['moyenne']:.2f}/80 "
        f"({e80p['moyenne']:.2f} %), écart-type échantillon = {e80n['ecart_type_echantillon']:.2f}, "
        f"min {e80n['min']}/80, max {e80n['max']}/80 ; E160 moyenne = {e160n['moyenne']:.2f}/160 "
        f"({e160p['moyenne']:.2f} %), écart-type = {e160n['ecart_type_echantillon']:.2f}, "
        f"min {e160n['min']}/160, max {e160n['max']}/160."
    )
    return f"""# N4.17 — Stabilité multi-seed (5 seeds) de N4.16 : {v['code']}
- **Chiffre** : exact(E80) moyenne **{e80n['moyenne']:.2f}/80** ({e80p['moyenne']:.2f} %), écart-type (échantillon) {e80n['ecart_type_echantillon']:.2f}, min {e80n['min']}/80, max {e80n['max']}/80 ; exact(E160) moyenne {e160n['moyenne']:.2f}/160, écart-type {e160n['ecart_type_echantillon']:.2f}, min {e160n['min']}/160, max {e160n['max']}/160 ; verdict `{v['code']}`.
- **Mesure** : seeds 2, 3, 4, 5 entraînés et évalués ici, seed 1 (N4.16, 76/80, E160 154/160) réutilisé ; `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout` ; GPU 1.
- **Dispositif** : `work/n4-diacritiques2/corpus_train_augmente.jsonl` (1264 paires), init `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur `\\n`, E80 80 paires / E160 160 paires via `work/n4-sft-142m/eval_split.py` (greedy 32 octets).
- **Contrôle négatif** : base q28 = {base} sur E80 ({base160} sur E160) ; fuite mots tenus = {fuite['occurrences_train']} ; rejeu déterministe seed {det.get('seed_rejoue')} : poids identiques={etats}, sorties identiques={eval_id} ; JSON strict ok={c['json_strict_ok']}.
- **Ce qui pourrait le rendre faux** : 5 seeds seulement, seed 1 réutilisé avec couple RNG 1/0 alors que 2-5 suivent (s/s), variance résiduelle d'optimisation/CUDA, E80 = 80 paires (±1 exemple = ±1,25 point), un seul corpus et un seul jeu d'hyperparamètres.
- **Verdict** : {v['libelle']} ; critère : {v['critere']}.
- **Limites** : 5 seeds, un corpus, un jeu d'hyperparamètres, E160 indicatif, pas d'incertitude d'évaluation (greedy déterministe).
- **JSON / tests** : `reports/resultats-n4-17-multiseed.json` (strict, `allow_nan=False`) · `tools/tests/test_n4_16_multiseed.py`.
- **Fichiers** : `reports/rapport-n4-17-multiseed.md`, `reports/resultats-n4-17-multiseed.json`, `tools/n4_16_multiseed.py`, `tools/tests/test_n4_16_multiseed.py`, `work/n4-16-multiseed/` ; aucun fichier existant modifié, aucun commit.

---

## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)

- Fichier : `work/n4-16-multiseed/preregistrement.md`, sha256 `{s['preregistrement']['sha256']}`, horodatage d'écriture `{s.get('preregistrement', {}).get('ecrit_utc', 'voir fichier')}`.
- Critère gelé : descriptif (moyenne, écart-type échantillon, min/max E80 et E160), aucun seuil sur la moyenne ; négatif nommé `{NOM_NEGATIF}` si un seed < {SEUIL_EXACT_N}/{N_E80} (porte N4 ≥ 80 %) ; positif `{NOM_POSITIF}` sinon si contrôles ok.

## 1. Fait
{fait}

## 2. Fichiers
- Créés : `tools/n4_16_multiseed.py`, `tools/tests/test_n4_16_multiseed.py`, `work/n4-16-multiseed/` (pré-enregistrement, checkpoints seeds 2-5, logs, évaluations, rejeu déterministe), `reports/rapport-n4-17-multiseed.md`, `reports/resultats-n4-17-multiseed.json`.
- Modifiés : aucun. Commit : aucun (pas de `git add`).

## 3. Mesure
Commande :
```
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout
```
| Seed | RNG torch/random | E80 exact | E160 exact | Source |
|---|---|---|---|---|
{t['seeds']}

| Jeu | n | Exact moyen | Écart-type échantillon (pop.) | Exact % moyen | Min – max |
|---|---|---|---|---|---|
{t['agregat']}

| Règle | E80 exact moyen (min, max) | E160 exact moyen (min, max) |
|---|---|---|
{t['regles']}

Échecs exacts E80 :
{t['echecs']}

## 4. Contrôles négatifs
- Base q28 non entraînée : E80 = **{base}** (`{c['base_q28_source_e80']}`), E160 = **{base160}** (`{c['base_q28_source_e160']}`, même init q28.pt) — ok={c['base_q28_ok']}.
- Fuite des mots tenus dans le corpus : **{fuite['occurrences_train']}** occurrence(s) sur {fuite['n_paires']} paires ({fuite['methode']}) — ok={c['fuite_ok']}.
- Déterminisme : rejeu complet du seed {det.get('seed_rejoue')} (`{det.get('modele_rejeu')}`) ; poids identiques={etats}, sha256 identiques={det.get('modeles', {}).get('sha256_identiques')}, sorties d'évaluation identiques={eval_id} — ok={c['determinisme_ok']}.
- JSON strict : lectures et écritures avec `allow_nan=False`, refus NaN/Infinity et relecture validée — ok={c['json_strict_ok']}.
- Critère pré-enregistré : {v['critere']}.

## 5. Ce qui pourrait le rendre faux
- Variance estimée sur 5 seeds seulement ; un seed isolé sous la porte N4 déclenche le négatif nommé `{NOM_NEGATIF}` (seeds sous seuil = {v['seeds_sous_seuil']}).
- Seed 1 réutilisé depuis N4.16 (couple RNG torch 1 / random 0) alors que 2-5 suivent (s/s) : conventions RNG mélangées.
- Non-déterminisme matériel/CUDA résiduel hors rejeu testé, et variabilité d'échantillonnage aux frontières (greedy).
- E80 = 80 paires / 10 mots tenus : ±1 exemple = ±1,25 point ; E160 est indicatif.
- Un seul corpus et un seul jeu d'hyperparamètres : rien ne dit que la stabilité tient ailleurs.

## 6. Limites (non testé)
{chr(10).join('- ' + x for x in s['limites'])}
- Autres corpus, autres couples lot/lr/pas, autres jeux E80/E160, généralisation zéro-shot, oubli catastrophique, calibration, latence.

## 7. Prochaine action
Étendre la mesure à d'autres couples d'hyperparamètres et à un corpus élargi, puis consigner la variance inter-seed comme borne empirique de N4.16 (5 seeds, un corpus, E80 = 80 paires), sans introduire de nouveau seuil.

## 8. Diff d'état — ligne pour en-cours (≤ 60 mots)
{s['ligne_en_cours']}

## 9. Commit
Aucun (pas de `git add`).

## 10. Blocage
Aucun.
"""


def ecrire_rapports(sortie_dir: pathlib.Path, synthese: dict) -> dict:
    ecrire_json_strict(synthese, RAPPORT_JSON)
    texte = texte_rapport(synthese)
    RAPPORT_MD.parent.mkdir(parents=True, exist_ok=True)
    RAPPORT_MD.write_text(texte, encoding="utf-8")
    lire_json_strict(RAPPORT_JSON)
    return synthese


def rapport(sortie_dir: pathlib.Path, seeds: list[int]) -> dict:
    prereg = sortie_dir / "preregistrement.md"
    det_chemin = sortie_dir / "determinisme" / "rejeu.json"
    if not prereg.exists():
        raise SystemExit("pré-enregistrement absent : lancer --etape prereg")
    if not det_chemin.exists():
        raise SystemExit("contrôle de déterminisme absent : lancer --etape determiner")
    determinisme = lire_json_strict(det_chemin)
    synthese = construire_synthese(sortie_dir, seeds, determinisme, sha256(prereg))
    return ecrire_rapports(sortie_dir, synthese)


def parser_seeds(texte: str) -> list[int]:
    seeds = [int(x.strip()) for x in texte.split(",") if x.strip()]
    if not seeds or len(set(seeds)) != len(seeds):
        raise SystemExit("liste de seeds invalide")
    return seeds


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--etape", choices=["prereg", "entrainer", "evaluer", "determiner",
                                       "rapport", "tout"], default="tout")
    ap.add_argument("--sortie-dir", default=str(SORTIE_DEFAUT))
    ap.add_argument("--seeds", default="1,2,3,4,5")
    ap.add_argument("--seed-determinisme", type=int, default=SEED_DETERMINISME)
    ap.add_argument("--pas", type=int, default=N_PAS)
    a = ap.parse_args()
    sortie_dir = pathlib.Path(a.sortie_dir)
    if not sortie_dir.is_absolute():
        sortie_dir = RACINE / sortie_dir
    seeds = parser_seeds(a.seeds)
    if a.etape in ("prereg", "tout"):
        print(json.dumps(preregistrer(sortie_dir, seeds), ensure_ascii=False))
    if a.etape in ("entrainer", "tout"):
        for seed in seeds:
            if seed in EVAL_EXISTANTES:
                continue
            meta = entrainer_seed(seed, sortie_dir / f"seed{seed}", a.pas,
                                  prereg=sortie_dir / "preregistrement.md")
            print(json.dumps({"seed": seed, "sortie": meta["sortie"],
                              "sha256": meta["sortie_sha256"]}, ensure_ascii=False), flush=True)
    if a.etape in ("evaluer", "tout"):
        for seed in seeds:
            if seed in EVAL_EXISTANTES:
                continue
            ev = evaluer_seed(seed, sortie_dir / f"seed{seed}")
            print(json.dumps({"seed": seed,
                              "e80": ev["jeux"]["tenus_canonique"]["exact"],
                              "e160": ev["jeux"]["tenus_deux_casses"]["exact"]},
                             ensure_ascii=False), flush=True)
    if a.etape in ("determiner", "tout"):
        det = verifier_determinisme(sortie_dir, a.seed_determinisme, a.pas)
        print(json.dumps({"determinisme_ok": det["ok"],
                          "etats_identiques": det["modeles"]["etats_identiques"],
                          "eval_identique": det["eval_identique"]}, ensure_ascii=False))
    if a.etape in ("rapport", "tout"):
        s = rapport(sortie_dir, seeds)
        print(json.dumps({"verdict": s["verdict"], "ligne_en_cours": s["ligne_en_cours"]},
                         ensure_ascii=False))


if __name__ == "__main__":
    main()
