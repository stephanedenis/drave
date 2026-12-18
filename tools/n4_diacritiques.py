#!/usr/bin/env python3
"""n4_diacritiques.py — N4.13 : 30 mots accentués supplémentaires dans le train N4.11.

Sélection déterministe dans data/corpus_fr_train.txt : mots alphabétiques uniques
(>= 3 lettres) contenant au moins un accent, hors 49 mots vus et hors 10 mots tenus
(et hors toute sous-chaîne des mots tenus, dans les deux sens), classés par
fréquence décroissante puis lexicographiquement ; les 30 premiers.

Corpus augmenté = 784 paires N4.11 conservées + 8 règles × 30 mots × 2 casses
= 480 paires (mêmes transformations que tools/generer_consignes_couverture.py),
mélangées avec Random(0) puis ajoutées. Fuite des 10 mots tenus vérifiée à 0
(sous-chaîne insensible à la casse).

Critère pré-enregistré : POSITIF si exact(E80) > 73/80 strictement, avec base
q28 0/80 et fuite 0 ; sinon NÉGATIF NOMMÉ.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import os
import pathlib
import random
import re
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
from tools import generer_consignes_couverture as g  # noqa: E402

DATA_TRAIN = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL = RACINE / "data" / "consignes_val.jsonl"
CORPUS_FR = RACINE / "data" / "corpus_fr_train.txt"
CORPUS_N411 = RACINE / "work" / "n4-couverture" / "corpus_train_couverture.jsonl"
EVAL_E80 = RACINE / "work" / "n4-couverture" / "eval_tenus_canonique.jsonl"
EVAL_E160 = RACINE / "work" / "n4-couverture" / "eval_tenus_deux_casses.jsonl"
INIT_Q28 = RACINE / "work" / "nuit-26-11" / "q28.pt"
SORTIE_DEFAUT = RACINE / "work" / "n4-diacritiques"
SFT = RACINE / "tools" / "sft_natif.py"
EVAL_SPLIT = RACINE / "work" / "n4-sft-142m" / "eval_split.py"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-13-diacritiques.json"

ACCENTUES = "àâäçéèêëîïôöùûüÿœæ"
GRAINE = 0
N_MOTS = 30
N_PAS = 800
LOT = 4
LR = 1e-4
REF_EXACT_N = 73
REF_N = 80
N_BASE_N411 = 784
N_AJOUTE = 8 * N_MOTS * 2
N_TOTAL = N_BASE_N411 + N_AJOUTE
REGEX_MOT = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿŒœ]+")


def sha256(chemin: pathlib.Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]


def ecrire_jsonl(exemples: list[dict], chemin: pathlib.Path) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in exemples),
                      encoding="utf-8")


def compter_mots_corpus(texte: str) -> collections.Counter:
    return collections.Counter(m.casefold() for m in REGEX_MOT.findall(texte))


def est_accentue(mot: str) -> bool:
    return any(c in ACCENTUES for c in mot.casefold())


def mot_exclu(mot: str, mots_vus: set[str], mots_tenus: set[str]) -> bool:
    """Exclut vu/tenu et tout mot contenant un mot tenu ou contenu dans un mot tenu."""
    if mot in mots_vus or mot in mots_tenus:
        return True
    if any(t in mot for t in mots_tenus):
        return True
    if any(mot in t for t in mots_tenus):
        return True
    return False


def selectionner_mots(corpus_texte: str, mots_vus: list[str], mots_tenus: list[str],
                      n: int = N_MOTS) -> list[str]:
    """Sélection déterministe : fréquence décroissante puis lexicographique."""
    vus, tenus = set(mots_vus), set(mots_tenus)
    comptes = compter_mots_corpus(corpus_texte)
    candidats = [
        m for m in comptes
        if len(m) >= 3 and m.isalpha() and est_accentue(m) and not mot_exclu(m, vus, tenus)
    ]
    candidats.sort(key=lambda m: (-comptes[m], m))
    return candidats[:n]


def verifier_selection(mots: list[str], corpus_texte: str, mots_vus: list[str],
                       mots_tenus: list[str], n: int = N_MOTS) -> dict:
    comptes = compter_mots_corpus(corpus_texte)
    vus, tenus = set(mots_vus), set(mots_tenus)
    resultat = {
        "n": len(mots),
        "n_attendu": n,
        "uniques": len(set(mots)) == len(mots),
        "tous_accentues": all(est_accentue(m) for m in mots),
        "tous_dans_corpus": all(m in comptes for m in mots),
        "aucun_vu": not (set(mots) & vus),
        "aucun_tenu": not (set(mots) & tenus),
        "mots_contenant_un_tenu": [m for m in mots if any(t in m for t in tenus)],
        "mots_sous_chaine_d_un_tenu": [m for m in mots if any(m in t for t in tenus)],
    }
    resultat["conforme"] = bool(
        len(mots) == n and resultat["uniques"] and resultat["tous_accentues"]
        and resultat["tous_dans_corpus"] and resultat["aucun_vu"] and resultat["aucun_tenu"]
        and not resultat["mots_contenant_un_tenu"]
        and not resultat["mots_sous_chaine_d_un_tenu"]
    )
    return resultat


def paires_accentuees(mots: list[str], graine: int = GRAINE) -> list[dict]:
    """8 règles × n mots × 2 casses, mélangées avec Random(graine)."""
    exemples: list[dict] = []
    for regle, libelle, transfo in g.REGLES:
        for mot in mots:
            for forme in (mot, mot.upper()):
                exemples.append({
                    "q": f"{libelle} : {forme}",
                    "r": transfo(forme),
                    "regle": regle,
                })
    if len(exemples) != 8 * len(mots) * 2:
        raise AssertionError(f"compte inattendu : {len(exemples)}")
    random.Random(graine).shuffle(exemples)
    return exemples


def verifier_fuite_detaillee(exemples: list[dict], mots_tenus: list[str]) -> dict:
    """Fuite = occurrences (sous-chaîne insensible à la casse) dans q + ' ' + r."""
    base = g.verifier_fuite(exemples, mots_tenus)
    return {
        "mots_tenus": list(mots_tenus),
        "occurrences_train": base["occurrences_train"],
        "occurrences_par_mot": base["occurrences_par_mot"],
        "fuite": bool(base["fuite"]),
        "methode": "sous-chaîne insensible à la casse (casefold) sur q + ' ' + r",
    }


def generer_corpus_augmente(base: list[dict], mots: list[str], mots_tenus: list[str],
                            graine: int = GRAINE) -> dict:
    """Retourne base (784, ordre N4.11 conservé) + 480 paires accentuées."""
    if len(base) != N_BASE_N411:
        raise AssertionError(f"base N4.11 attendue {N_BASE_N411}, trouvée {len(base)}")
    nouveaux = paires_accentuees(mots, graine)
    augmente = list(base) + nouveaux
    if len(augmente) != N_TOTAL:
        raise AssertionError(f"corpus augmenté attendu {N_TOTAL}, {len(augmente)}")
    qs = [e["q"] for e in augmente]
    if len(set(qs)) != len(qs):
        raise AssertionError("questions dupliquées dans le corpus augmenté")
    fuite = verifier_fuite_detaillee(augmente, mots_tenus)
    if fuite["fuite"]:
        raise AssertionError(f"fuite de mots tenus dans le corpus augmenté : {fuite}")
    par_regle = collections.Counter(e["regle"] for e in augmente)
    return {
        "augmente": augmente,
        "ajoute": nouveaux,
        "fuite": fuite,
        "par_regle": {r: par_regle[r] for r in g.LIBELLES},
        "n_base": len(base),
        "n_ajoute": len(nouveaux),
        "n_total": len(augmente),
    }


def selection_et_verification() -> dict:
    corpus_texte = CORPUS_FR.read_text(encoding="utf-8")
    vus = g.mots_uniques(DATA_TRAIN)
    tenus = g.mots_uniques(DATA_VAL)
    mots = selectionner_mots(corpus_texte, vus, tenus, N_MOTS)
    verif = verifier_selection(mots, corpus_texte, vus, tenus, N_MOTS)
    if not verif["conforme"]:
        raise AssertionError(f"sélection non conforme : {verif}")
    comptes = compter_mots_corpus(corpus_texte)
    return {
        "regle": ("mots alphabétiques uniques (len >= 3) contenant au moins un accent "
                  "(àâäçéèêëîïôöùûüÿœæ), hors 49 mots vus et hors 10 mots tenus ni leurs "
                  "sous-chaînes (dans les deux sens), triés par fréquence décroissante dans "
                  "data/corpus_fr_train.txt puis ordre lexicographique ; 30 premiers"),
        "corpus_source": "data/corpus_fr_train.txt",
        "corpus_source_sha256": sha256(CORPUS_FR),
        "mots_vus": len(vus),
        "mots_tenus": len(tenus),
        "liste_mots_tenus": tenus,
        "mots_selectionnes": [
            {"mot": m, "frequence": comptes[m],
             "accents": sorted({c for c in m.casefold() if c in ACCENTUES})}
            for m in mots
        ],
        "verification": verif,
    }


def rediger_preregistrement(sel: dict, gen: dict, chemin_corpus: pathlib.Path,
                            chemin_ajoute: pathlib.Path, timestamp: str) -> str:
    mots = [m["mot"] for m in sel["mots_selectionnes"]]
    lignes = [
        "# N4.13 — Pré-enregistrement : 30 mots accentués ajoutés au train N4.11",
        "",
        f"**Horodatage d'écriture (UTC)** : {timestamp} — rédigé avant tout entraînement.",
        "",
        "## Question",
        "L'ajout au corpus N4.11 de 30 mots accentués supplémentaires (8 règles × 30 × 2 casses",
        "= 480 paires) améliore-t-il strictement l'exact sur E80 (80 paires, 10 mots tenus) ?",
        "",
        "## Sélection déterministe (gelée)",
        f"- Règle : {sel['regle']}.",
        f"- 30 mots retenus : {', '.join(mots)}.",
        f"- Vérification : {json.dumps(sel['verification'], ensure_ascii=False)}",
        f"- Mots tenus exclus (liste) : {', '.join(sel['liste_mots_tenus'])}.",
        "",
        "## Corpus",
        f"- Base N4.11 : 784 paires (`work/n4-couverture/corpus_train_couverture.jsonl`, "
        f"sha256 `{sha256(CORPUS_N411)}`), ordre conservé.",
        f"- Ajout : {gen['n_ajoute']} paires, mélangées avec `random.Random({GRAINE})`, "
        f"puis concaténées à la base.",
        f"- Total : {gen['n_total']} paires (`{chemin_corpus.relative_to(RACINE)}`, "
        f"sha256 `{sha256(chemin_corpus)}`) ; ajout seul (`{chemin_ajoute.relative_to(RACINE)}`, "
        f"sha256 `{sha256(chemin_ajoute)}`).",
        f"- Fuite mots tenus : {gen['fuite']['occurrences_train']} occurrence(s) "
        f"(sous-chaîne insensible à la casse) — attendu 0.",
        "",
        "## Entraînement (gelé)",
        "- `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py "
        "--init work/nuit-26-11/q28.pt --data work/n4-diacritiques/corpus_train_augmente.jsonl "
        "--pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur "
        "--sortie work/n4-diacritiques/q28-diacritiques.pt`",
        "- Un seul seed (graines internes de `sft_natif.py` : `torch.manual_seed(1)`, "
        "`random.Random(0)`), 800 pas, lot 4, lr 1e-4.",
        "",
        "## Évaluation (gelée)",
        f"- `work/n4-sft-142m/eval_split.py --device cuda` greedy 32 octets, arrêt sur `\\n`, "
        f"E80 = `work/n4-couverture/eval_tenus_canonique.jsonl` "
        f"(sha256 `{sha256(EVAL_E80)}`), et E160 indicatif si rapide.",
        "- Exact et préfixe globaux + par règle ; exemples des échecs restants.",
        "",
        "## Critère pré-enregistré",
        f"- **Positif** si et seulement si `exact(E80) > {REF_EXACT_N}/{REF_N}` strictement "
        f"(référence N4.11 = 73/80 = 91,25 %), avec contrôle base q28 = 0/80 et fuite = 0.",
        "- Sinon **négatif nommé** (`NEGATIF_N4_13`), sans requalification.",
        "- Contrôles : base q28 non entraînée sur E80 (attendu 0/80) ; fuite mots tenus (attendu 0).",
        "",
        "## Limites (pré-enregistrées)",
        "- Un seul seed, un seul couple lot/lr, 800 pas, 30 mots ajoutés, E80 = 80 paires.",
        "- Aucune prétention sur la généralisation zéro-shot des règles ni sur la stabilité multi-seed.",
    ]
    return "\n".join(lignes) + "\n"


def preparer(sortie_dir: pathlib.Path) -> dict:
    sortie_dir.mkdir(parents=True, exist_ok=True)
    prereg = sortie_dir / "preregistrement.md"
    if prereg.exists():
        raise SystemExit(f"pré-enregistrement déjà présent ({prereg}) : refus de réécrire")
    timestamp = utc()
    sel = selection_et_verification()
    mots = [m["mot"] for m in sel["mots_selectionnes"]]
    base = lire_jsonl(CORPUS_N411)
    gen = generer_corpus_augmente(base, mots, sel["liste_mots_tenus"], GRAINE)
    chemin_corpus = sortie_dir / "corpus_train_augmente.jsonl"
    chemin_ajoute = sortie_dir / "corpus_train_accentue_ajoute.jsonl"
    ecrire_jsonl(gen["augmente"], chemin_corpus)
    ecrire_jsonl(gen["ajoute"], chemin_ajoute)
    prereg.write_text(
        rediger_preregistrement(sel, gen, chemin_corpus, chemin_ajoute, timestamp),
        encoding="utf-8",
    )
    manifeste = {
        "tache": "N4.13 — mots accentués supplémentaires dans le train N4.11",
        "prepare_utc": timestamp,
        "pre_enregistrement": {
            "fichier": str(prereg.relative_to(RACINE)),
            "sha256": sha256(prereg),
            "gele_avant_entrainement": True,
        },
        "selection": sel,
        "corpus": {
            "base_n4_11": str(CORPUS_N411.relative_to(RACINE)),
            "base_sha256": sha256(CORPUS_N411),
            "n_base": gen["n_base"], "n_ajoute": gen["n_ajoute"], "n_total": gen["n_total"],
            "par_regle": gen["par_regle"],
            "corpus_augmente": str(chemin_corpus.relative_to(RACINE)),
            "corpus_augmente_sha256": sha256(chemin_corpus),
            "ajout_seul": str(chemin_ajoute.relative_to(RACINE)),
            "ajout_seul_sha256": sha256(chemin_ajoute),
            "fuite": gen["fuite"], "graine_ajout": GRAINE,
            "ordre": "base N4.11 (784) conservée puis ajout (480) mélangé avec Random(0)",
        },
        "eval_e80": {
            "chemin": str(EVAL_E80.relative_to(RACINE)), "sha256": sha256(EVAL_E80),
            "n": len(lire_jsonl(EVAL_E80)),
        },
        "eval_e160": {
            "chemin": str(EVAL_E160.relative_to(RACINE)), "sha256": sha256(EVAL_E160),
            "n": len(lire_jsonl(EVAL_E160)),
        },
        "init_q28": {"chemin": str(INIT_Q28.relative_to(RACINE)), "sha256": sha256(INIT_Q28)},
        "hyperparametres": {"pas": N_PAS, "lot": LOT, "lr": LR, "terminateur": True,
                            "device": "cuda", "cuda_visible_devices": "1"},
        "reference_n4_11": {"exact_n": REF_EXACT_N, "n": REF_N, "exact_pct": 91.25},
        "critere": "exact(E80) > 73/80 strictement, base 0/80, fuite 0",
    }
    (sortie_dir / "manifeste.json").write_text(
        json.dumps(manifeste, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return manifeste


def python_gpu() -> str:
    candidat = pathlib.Path.home() / "gpu-env" / "bin" / "python"
    return str(candidat) if candidat.exists() else sys.executable


def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
    prereg = sortie_dir / "preregistrement.md"
    if not prereg.exists():
        raise SystemExit("pré-enregistrement absent : lancer --etape preparer avant")
    corpus = sortie_dir / "corpus_train_augmente.jsonl"
    sortie = sortie_dir / "q28-diacritiques.pt"
    log = sortie_dir / "train.log"
    meta = sortie_dir / "train_meta.json"
    debut = utc()
    cmd = [
        python_gpu(), str(SFT), "--init", str(INIT_Q28), "--data", str(corpus),
        "--pas", str(pas), "--lot", str(LOT), "--lr", str(LR), "--device", "cuda",
        "--terminateur", "--sortie", str(sortie),
    ]
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "1"
    env["PYTHONPATH"] = str(RACINE) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    with log.open("w", encoding="utf-8") as f:
        f.write(f"start {debut}\ncommande: {' '.join(cmd)}\n")
        f.flush()
        subprocess.run(cmd, cwd=RACINE, env=env, stdout=f, stderr=subprocess.STDOUT, check=True)
        f.write(f"end {utc()}\n")
    info = {
        "debut_utc": debut, "fin_utc": utc(),
        "prereg_sha256": sha256(prereg),
        "commande": cmd, "cuda_visible_devices": "1",
        "sortie": str(sortie.relative_to(RACINE)), "sortie_sha256": sha256(sortie),
        "log": str(log.relative_to(RACINE)),
    }
    meta.write_text(json.dumps(info, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                    encoding="utf-8")
    return info


def lancer_eval(modele: pathlib.Path, jeux: list[tuple[str, pathlib.Path]],
                sortie: pathlib.Path, log: pathlib.Path) -> dict:
    specs = [f"{nom}={chemin.relative_to(RACINE)}" for nom, chemin in jeux]
    cmd = [python_gpu(), str(EVAL_SPLIT), "--modele", str(modele), "--device", "cuda"]
    for spec in specs:
        cmd += ["--jeu", spec]
    cmd += ["--sortie", str(sortie)]
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "1"
    env["PYTHONPATH"] = str(RACINE) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    with log.open("w", encoding="utf-8") as f:
        f.write(f"start {utc()}\ncommande: {' '.join(cmd)}\n")
        f.flush()
        subprocess.run(cmd, cwd=RACINE, env=env, stdout=f, stderr=subprocess.STDOUT, check=True)
        f.write(f"end {utc()}\n")
    return json.loads(sortie.read_text(encoding="utf-8"))


LIBELLE_VERS_REGLE = {r[1]: r[0] for r in g.REGLES}


def resumer_eval(resultat: dict, jeu: str) -> dict:
    j = resultat["jeux"][jeu]
    det = j["details"]
    par_regle: dict[str, dict] = {}
    for d in det:
        regle = LIBELLE_VERS_REGLE.get(d["q"].split(" : ", 1)[0], "inconnue")
        e = par_regle.setdefault(regle, {"n": 0, "exact_n": 0, "prefixe_n": 0})
        e["n"] += 1
        e["exact_n"] += int(bool(d["exact"]))
        e["prefixe_n"] += int(bool(d["prefixe"]))
    for e in par_regle.values():
        e["exact"] = f"{e['exact_n']}/{e['n']}"
        e["prefixe"] = f"{e['prefixe_n']}/{e['n']}"
        e["exact_pct"] = round(100.0 * e["exact_n"] / e["n"], 2)
        e["prefixe_pct"] = round(100.0 * e["prefixe_n"] / e["n"], 2)
    echecs = [
        {"q": d["q"], "attendu": d["attendu"], "obtenu": d["obtenu"],
         "prefixe": bool(d["prefixe"]),
         "regle": LIBELLE_VERS_REGLE.get(d["q"].split(" : ", 1)[0], "inconnue")}
        for d in det if not d["exact"]
    ]
    return {
        "jeu": jeu, "n": j["n"], "exact_n": j["exact_n"], "prefixe_n": j["prefixe_n"],
        "exact": j["exact"], "prefixe": j["prefixe"],
        "exact_pct": round(100.0 * j["exact_n"] / j["n"], 2),
        "prefixe_pct": round(100.0 * j["prefixe_n"] / j["n"], 2),
        "par_regle": {r: par_regle[r] for r in g.LIBELLES if r in par_regle},
        "echecs": echecs,
    }


def decider_verdict(e80: dict, base: dict, fuite_occ: int) -> dict:
    exact_n, n = e80["exact_n"], e80["n"]
    base_exact_n, base_n = base["exact_n"], base["n"]
    ref_pct = round(100.0 * REF_EXACT_N / REF_N, 2)
    if fuite_occ != 0:
        code, positif = "INVALIDE_FUITE", False
        libelle = f"INVALIDE_FUITE : {fuite_occ} occurrence(s) de mots tenus dans le train"
    elif not (base_n == REF_N and base_exact_n == 0):
        code, positif = "INVALIDE_CONTROLE_BASE", False
        libelle = f"INVALIDE_CONTROLE_BASE : base q28 = {base_exact_n}/{base_n} (attendu 0/80)"
    elif n != REF_N:
        code, positif = "INVALIDE_E80", False
        libelle = f"INVALIDE_E80 : n = {n} (attendu 80)"
    elif exact_n > REF_EXACT_N:
        code, positif = "POSITIF_N4_13", True
        libelle = (f"POSITIF_N4_13 : exact(E80) = {exact_n}/{n} ({e80['exact_pct']:.2f} %) "
                   f"> {REF_EXACT_N}/{REF_N} ({ref_pct:.2f} %)")
    else:
        code, positif = "NEGATIF_N4_13", False
        libelle = (f"NEGATIF_N4_13 : exact(E80) = {exact_n}/{n} ({e80['exact_pct']:.2f} %) "
                   f"<= {REF_EXACT_N}/{REF_N} ({ref_pct:.2f} %) — pas d'amélioration stricte")
    return {
        "code": code, "positif": positif, "negatif_nomme": None if positif else code,
        "libelle": libelle,
        "critere": "exact(E80) > 73/80 strictement, avec base q28 0/80 et fuite 0",
        "exact_n": exact_n, "n": n, "reference_exact_n": REF_EXACT_N, "reference_n": REF_N,
        "base_exact_n": base_exact_n, "base_n": base_n, "fuite_occurrences": fuite_occ,
    }


def evaluer(sortie_dir: pathlib.Path) -> dict:
    prereg = sortie_dir / "preregistrement.md"
    modele = sortie_dir / "q28-diacritiques.pt"
    if not prereg.exists() or not modele.exists():
        raise SystemExit("pré-enregistrement ou modèle absent : lancer preparer puis entrainer")
    manifeste = json.loads((sortie_dir / "manifeste.json").read_text(encoding="utf-8"))
    base_res = lancer_eval(
        INIT_Q28, [("tenus_canonique", EVAL_E80)],
        sortie_dir / "eval_base_q28_e80.json", sortie_dir / "eval_base_q28_e80.log",
    )
    train_res = lancer_eval(
        modele, [("tenus_canonique", EVAL_E80), ("tenus_deux_casses", EVAL_E160)],
        sortie_dir / "eval_q28-diacritiques.json", sortie_dir / "eval_q28-diacritiques.log",
    )
    base = resumer_eval(base_res, "tenus_canonique")
    e80 = resumer_eval(train_res, "tenus_canonique")
    e160 = resumer_eval(train_res, "tenus_deux_casses")
    fuite_occ = manifeste["corpus"]["fuite"]["occurrences_train"]
    verdict = decider_verdict(e80, base, fuite_occ)
    synthese = {
        "tache": "N4.13 — mots accentués supplémentaires dans le train N4.11",
        "eval_utc": utc(),
        "base_q28_e80": base, "e80": e80, "e160": e160, "verdict": verdict,
        "fichiers_eval": {
            "base_q28_e80": "work/n4-diacritiques/eval_base_q28_e80.json",
            "q28_diacritiques": "work/n4-diacritiques/eval_q28-diacritiques.json",
        },
        "sha256": {
            "eval_base_q28_e80": sha256(sortie_dir / "eval_base_q28_e80.json"),
            "eval_q28_diacritiques": sha256(sortie_dir / "eval_q28-diacritiques.json"),
        },
    }
    (sortie_dir / "synthese.json").write_text(
        json.dumps(synthese, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return synthese


def generer_rapport_json(sortie_dir: pathlib.Path,
                         tests_resultat: str = "non renseigné") -> dict:
    manifeste = json.loads((sortie_dir / "manifeste.json").read_text(encoding="utf-8"))
    train_meta = json.loads((sortie_dir / "train_meta.json").read_text(encoding="utf-8"))
    synthese = json.loads((sortie_dir / "synthese.json").read_text(encoding="utf-8"))
    base, e80, e160 = synthese["base_q28_e80"], synthese["e80"], synthese["e160"]
    verdict = synthese["verdict"]
    sans_echecs = lambda x: {k: v for k, v in x.items() if k != "echecs"}
    rapport = {
        "tache": manifeste["tache"],
        "ligne_roadmap": "N4",
        "date_utc": synthese["eval_utc"],
        "pre_enregistrement": {
            **manifeste["pre_enregistrement"],
            "horodatage_section_utc": manifeste["prepare_utc"],
            "debut_entrainement_utc": train_meta["debut_utc"],
            "fin_entrainement_utc": train_meta["fin_utc"],
            "seuils_inchanges": True,
            "critere": manifeste["critere"],
            "prereg_sha256_verifie_avant_train":
                train_meta["prereg_sha256"] == manifeste["pre_enregistrement"]["sha256"],
        },
        "selection": manifeste["selection"],
        "corpus": manifeste["corpus"],
        "dispositif": {
            "init": manifeste["init_q28"],
            "hyperparametres": manifeste["hyperparametres"],
            "commande_entrainement": [
                c.replace(str(RACINE) + "/", "") for c in train_meta["commande"]
            ],
            "cuda_visible_devices": train_meta["cuda_visible_devices"],
            "evaluation": ("work/n4-sft-142m/eval_split.py, greedy 32 octets, arrêt sur \\n, "
                           "device cuda"),
            "eval_e80": manifeste["eval_e80"],
            "eval_e160": manifeste["eval_e160"],
            "reference_n4_11": manifeste["reference_n4_11"],
        },
        "resultats": {
            "base_q28_e80": sans_echecs(base),
            "e80": e80,
            "e160": e160,
        },
        "controles_negatifs": {
            "base_q28_non_entrainee_e80": {
                "exact": base["exact"], "prefixe": base["prefixe"],
                "exact_n": base["exact_n"], "n": base["n"],
            },
            "fuite_mots_tenus_train_augmente": manifeste["corpus"]["fuite"],
        },
        "verdict": verdict,
        "limites": [
            "un seul seed (torch.manual_seed(1), random.Random(0))",
            "800 pas, lot 4, lr 1e-4, un seul run",
            "30 mots accentués ajoutés (480 paires), E80 = 80 paires / 10 mots tenus",
            "sélection par fréquence dans corpus_fr_train.txt : un seul dispositif",
            "aucune prétention sur la généralisation zéro-shot des règles ni la stabilité multi-seed",
        ],
        "tests": {
            "chemin": "tools/tests/test_n4_diacritiques.py",
            "commande": "python3 -m pytest tools/tests/test_n4_diacritiques.py -q",
            "resultat": tests_resultat,
        },
        "fichiers": {
            "outil": "tools/n4_diacritiques.py",
            "test": "tools/tests/test_n4_diacritiques.py",
            "rapport": "reports/rapport-n4-13-diacritiques.md",
            "resultats_json": "reports/resultats-n4-13-diacritiques.json",
            "work": "work/n4-diacritiques/",
        },
        "sha256_fichiers": {
            "corpus_train_augmente": sha256(sortie_dir / "corpus_train_augmente.jsonl"),
            "preregistrement": sha256(sortie_dir / "preregistrement.md"),
            "modele": sha256(sortie_dir / "q28-diacritiques.pt"),
            "eval_base_q28_e80": sha256(sortie_dir / "eval_base_q28_e80.json"),
            "eval_q28_diacritiques": sha256(sortie_dir / "eval_q28-diacritiques.json"),
        },
    }
    RAPPORT_JSON.parent.mkdir(parents=True, exist_ok=True)
    RAPPORT_JSON.write_text(
        json.dumps(rapport, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    rapport["fichier"] = str(RAPPORT_JSON.relative_to(RACINE))
    return rapport


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--etape", choices=["preparer", "entrainer", "evaluer", "rapport", "tout"],
                    default="tout")
    ap.add_argument("--sortie-dir", default=str(SORTIE_DEFAUT))
    ap.add_argument("--pas", type=int, default=N_PAS)
    ap.add_argument("--tests-resultat", default="non renseigné")
    a = ap.parse_args()
    sortie_dir = pathlib.Path(a.sortie_dir)
    if a.etape in ("preparer", "tout"):
        m = preparer(sortie_dir)
        print(json.dumps({
            "prepare_utc": m["prepare_utc"],
            "prereg_sha256": m["pre_enregistrement"]["sha256"],
            "mots": [x["mot"] for x in m["selection"]["mots_selectionnes"]],
            "corpus": {"n_total": m["corpus"]["n_total"],
                       "fuite_occurrences": m["corpus"]["fuite"]["occurrences_train"]},
        }, ensure_ascii=False))
    if a.etape in ("entrainer", "tout"):
        info = entrainer(sortie_dir, a.pas)
        print(json.dumps({"entrainement": info}, ensure_ascii=False))
    if a.etape in ("evaluer", "tout"):
        s = evaluer(sortie_dir)
        print(json.dumps({"e80_exact": s["e80"]["exact"], "verdict": s["verdict"]["libelle"]},
                         ensure_ascii=False))
    if a.etape in ("rapport", "tout"):
        r = generer_rapport_json(sortie_dir, a.tests_resultat)
        print(json.dumps({"rapport": r["fichier"], "verdict": r["verdict"]["libelle"]},
                         ensure_ascii=False))


if __name__ == "__main__":
    main()
