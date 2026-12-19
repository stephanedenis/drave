#!/usr/bin/env python3
"""n4_diacritiques3.py — N4.18 : variante 1354 paires (+3 paires par mot).

Mêmes 30 mots accentués N4.16 (sélection gelée réutilisée), même base N4.11
(784 paires), mêmes 8 règles × 30 × 2 casses (480 paires), plus 3 paires
supplémentaires par mot (30 × 3 = 90) = 1354 paires. Pré-enregistrement écrit
avant entraînement : POSITIF_N4_18 si exact(E80) >= 78/80 (>= N4.13), base q28
0/80 et fuite 0 ; sinon NEGATIF_N4_18_BAISSE (64..77) ou NEGATIF_N4_18_PORTE
(< 64). Protocole : init q28.pt, 800 pas, lot 4, lr 1e-4, terminateur, seed
torch 1 / random 0, GPU 1 ; évaluation E80 et E160 via eval_split.py.
Définition gelée des 90 paires : pour chaque mot, forme à capitale initiale
`Mot` sous 3 règles (repete, maj, min) : `Répète : Mot`→`Mot`,
`Mets en majuscules : Mot`→`MOT`, `Mets en minuscules : Mot`→`mot`.
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import pathlib
import random
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
from tools import generer_consignes_couverture as g  # noqa: E402
from tools import n4_diacritiques as n13  # noqa: E402
from tools import n4_diacritiques2 as n16  # noqa: E402

CORPUS_N411 = n16.CORPUS_N411
EVAL_E80 = n16.EVAL_E80
EVAL_E160 = n16.EVAL_E160
INIT_Q28 = n16.INIT_Q28
SFT = n16.SFT
EVAL_SPLIT = n16.EVAL_SPLIT
CORPUS_N416 = RACINE / "work" / "n4-diacritiques2" / "corpus_train_augmente.jsonl"
SORTIE_DEFAUT = RACINE / "work" / "n4-diacritiques3"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-18-variante-1354.json"
N_BASE_N411 = 784
N_MOTS = 30
N_PAS = 800
LOT = 4
LR = 1e-4
GRAINE = 0
N_AJOUTE_8REG = 8 * N_MOTS * 2
N_AJOUTE_3FORMES = 3 * N_MOTS
N_TOTAL = N_BASE_N411 + N_AJOUTE_8REG + N_AJOUTE_3FORMES
REF_N = 80
PORTE_80_N = 64
REF_N4_13_EXACT = 78
REF_N4_16_EXACT = 76
MODEL_NOM = "q28-diacritiques-1354.pt"
FORMES_3 = [
    ("repete", "Répète", lambda m: m),
    ("maj", "Mets en majuscules", lambda m: m.upper()),
    ("min", "Mets en minuscules", lambda m: m.lower()),
]


def sha256(chemin: pathlib.Path) -> str:
    return n13.sha256(chemin)


def utc() -> str:
    return n13.utc()


def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
    return n13.lire_jsonl(chemin)


def ecrire_jsonl(exemples: list[dict], chemin: pathlib.Path) -> None:
    n13.ecrire_jsonl(exemples, chemin)


def selection_et_verification() -> dict:
    sel = n16.selection_et_verification()
    mots = [m["mot"] for m in sel["mots_selectionnes"]]
    if len(mots) != N_MOTS or not sel["verification"]["conforme"]:
        raise AssertionError(f"sélection N4.16 non conforme : {sel['verification']}")
    return sel


def forme_capitale(mot: str) -> str:
    return mot[:1].upper() + mot[1:]


def paires_3_formes(mots: list[str]) -> list[dict]:
    """90 paires : forme capitalisée `Mot` sous repete, maj, min."""
    exemples = []
    for mot in mots:
        forme = forme_capitale(mot)
        for regle, libelle, transfo in FORMES_3:
            exemples.append({"q": f"{libelle} : {forme}", "r": transfo(forme),
                             "regle": regle})
    if len(exemples) != N_AJOUTE_3FORMES:
        raise AssertionError(f"compte 3 formes inattendu : {len(exemples)}")
    return exemples


def paires_8_regles(mots: list[str]) -> list[dict]:
    exemples = []
    for regle, libelle, transfo in g.REGLES:
        for mot in mots:
            for forme in (mot, mot.upper()):
                exemples.append({"q": f"{libelle} : {forme}",
                                 "r": transfo(forme), "regle": regle})
    if len(exemples) != N_AJOUTE_8REG:
        raise AssertionError(f"compte 8 regles inattendu : {len(exemples)}")
    return exemples


def generer_corpus_augmente(base: list[dict], mots: list[str],
                            tenus: list[str], graine: int = GRAINE) -> dict:
    if len(base) != N_BASE_N411:
        raise AssertionError(f"base N4.11 attendue {N_BASE_N411}, {len(base)}")
    nouveaux = paires_8_regles(mots) + paires_3_formes(mots)
    random.Random(graine).shuffle(nouveaux)
    augmente = list(base) + nouveaux
    if len(nouveaux) != N_AJOUTE_8REG + N_AJOUTE_3FORMES or len(augmente) != N_TOTAL:
        raise AssertionError(f"volume inattendu : {len(augmente)}")
    qs = [e["q"] for e in augmente]
    if len(set(qs)) != len(qs):
        raise AssertionError("questions dupliquées dans le corpus augmenté")
    fuite = n13.verifier_fuite_detaillee(augmente, tenus)
    if fuite["fuite"]:
        raise AssertionError(f"fuite dans le corpus augmenté : {fuite}")
    par_regle = collections.Counter(e["regle"] for e in augmente)
    return {
        "augmente": augmente, "ajoute": nouveaux, "fuite": fuite,
        "par_regle": {r: par_regle[r] for r in g.LIBELLES},
        "n_base": len(base), "n_ajoute": len(nouveaux),
        "n_ajoute_8_regles": N_AJOUTE_8REG,
        "n_ajoute_3_formes": N_AJOUTE_3FORMES,
        "n_total": len(augmente),
    }


def controles_fuite(mots: list[str], tenus: list[str], base: list[dict],
                    e80: list[dict], e160: list[dict],
                    augmente: list[dict]) -> dict:
    return n16.controles_fuite(mots, tenus, base, e80, e160, augmente)


def rediger_preregistrement(sel: dict, gen: dict, controles: dict,
                            chemin_corpus: pathlib.Path,
                            chemin_ajoute: pathlib.Path,
                            timestamp: str) -> str:
    mots = [m["mot"] for m in sel["mots_selectionnes"]]
    lignes = [
        "# N4.18 — Pré-enregistrement : variante 1354 paires (+3 paires par mot)",
        "",
        f"**Horodatage d'écriture (UTC)** : {timestamp} — rédigé avant tout entraînement.",
        "",
        "## Question",
        "La variante 1354 paires de N4.16 (mêmes 30 mots accentués dont `î`, mêmes 8 règles "
        "× 30 × 2 casses = 480 paires, plus 3 paires supplémentaires par mot = 90 paires) "
        "atteint-elle exact(E80) >= 78/80 (>= N4.13, 78/80) ? Comparaisons : N4.16 = 76/80, "
        "N4.11 = 73/80.",
        "",
        "## Définition gelée des 90 paires (+3 formes par mot)",
        "- Pour chacun des 30 mots N4.16, forme à capitale initiale `Mot` (ex. `Chaîne`, `Où`), "
        "sous 3 règles : `Répète : Mot` -> `Mot`, `Mets en majuscules : Mot` -> `MOT`, "
        "`Mets en minuscules : Mot` -> `mot`.",
        "- Les 480 paires des 8 règles × 30 mots × 2 casses (minuscule, MAJUSCULE) sont "
        "inchangées ; l'ensemble 480 + 90 = 570 paires est mélangé avec `random.Random(0)` "
        "puis concaténé à la base N4.11 (784 paires, ordre conservé).",
        "",
        "## Sélection (gelée, identique N4.16)",
        f"- Règle : {sel['regle']}.",
        f"- 30 mots retenus : {', '.join(mots)}.",
        f"- Couverture des accents : {json.dumps(sel['verification']['couverture_accents'], ensure_ascii=False)}.",
        f"- Mots avec `î` : {sel['verification']['nb_mots_avec_ile']} ; "
        f"vérification conforme : {sel['verification']['conforme']}.",
        f"- Mots tenus exclus : {', '.join(sel['liste_mots_tenus'])}.",
        "",
        "## Corpus",
        f"- Base N4.11 : 784 paires (`{CORPUS_N411.relative_to(RACINE)}`, sha256 "
        f"`{sha256(CORPUS_N411)}`), ordre conservé.",
        f"- Ajout : {gen['n_ajoute']} paires  "
        f"({gen['n_ajoute_8_regles']} paires 8 règles × 30 × 2 casses + "
        f"{gen['n_ajoute_3_formes']} paires +3 formes par mot), mélangées avec "
        f"`random.Random({GRAINE})`, puis concaténées à la base.",
        f"- Total : {gen['n_total']} paires (`{chemin_corpus.relative_to(RACINE)}`, "
        f"sha256 `{sha256(chemin_corpus)}`) ; ajout seul "
        f"(`{chemin_ajoute.relative_to(RACINE)}`, sha256 `{sha256(chemin_ajoute)}`).",
        f"- Fuite : tenus dans train augmenté = "
        f"{controles['tenus_train_augmente']['occurrences_train']}, tenus dans base N4.11 = "
        f"{controles['tenus_base_n411']['total']}, mots sélectionnés dans base = "
        f"{controles['mots_selectionnes_base_n411']['total']}, dans E80 = "
        f"{controles['mots_selectionnes_e80']['total']}, dans E160 = "
        f"{controles['mots_selectionnes_e160']['total']} — attendu 0 partout.",
        "",
        "## Entraînement (gelé)",
        "- `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py "
        "--init work/nuit-26-11/q28.pt --data work/n4-diacritiques3/corpus_train_augmente.jsonl "
        "--pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur "
        "--sortie work/n4-diacritiques3/q28-diacritiques-1354.pt`",
        "- Mêmes graines internes que N4.13/N4.16 : `tools/sft_natif.py` "
        "`torch.manual_seed(1)`, `random.Random(0)` ; 800 pas, lot 4, lr 1e-4. "
        "Si OOM sur GPU 1 : réessai autorisé sur `CUDA_VISIBLE_DEVICES=0`.",
        "",
        "## Évaluation (gelée)",
        f"- `work/n4-sft-142m/eval_split.py --device cuda` greedy 32 octets, arrêt sur `\\n`, "
        f"E80 = `work/n4-couverture/eval_tenus_canonique.jsonl` "
        f"(sha256 `{sha256(EVAL_E80)}`), E160 = "
        f"`work/n4-couverture/eval_tenus_deux_casses.jsonl` "
        f"(sha256 `{sha256(EVAL_E160)}`).",
        "- Exact et préfixe globaux + par règle ; exemples des échecs restants.",
        "",
        "## Critère pré-enregistré (gelé avant run)",
        "- **Contrôles obligatoires** : base q28 non entraînée sur E80 = 0/80 ; fuite = 0 ; "
        "sélection conforme.",
        "- **Positif** `POSITIF_N4_18` si et seulement si `exact(E80) >= 78/80` "
        "(>= N4.13 78/80, donc porte >= 80 % atteinte) et contrôles valides.",
        "- **Négatif nommé** : `NEGATIF_N4_18_BAISSE` si `64/80 <= exact(E80) < 78/80` "
        "(baisse vs N4.13 ; sous N4.16 76/80 si < 76) ; `NEGATIF_N4_18_PORTE` si "
        "`exact(E80) < 64/80`. Sinon invalide (`INVALIDE_*`) si contrôle échoue.",
        "- Aucune requalification ; E160 et comparaisons N4.16/N4.13 sont rapportés mais "
        "ne changent pas le verdict.",
        "",
        "## Limites (pré-enregistrées)",
        "- Un seul seed (torch 1 / random 0), un seul couple lot/lr, 800 pas, un seul run.",
        "- E80 = 80 paires / 10 mots tenus : 1 item = 1,25 point ; E160 indicatif.",
        "- Définition des 90 paires (forme capitalisée sous 3 règles) choisie et gelée ici ; "
        "elle ne couvre pas d'autres interprétations possibles de « +3 formes par mot ».",
        "- Sélection orientée `î`/accents et volume accru de 90 paires : ne distingue pas "
        "l'effet volume de l'effet formes ; aucune prétention multi-seed ni zéro-shot.",
    ]
    return "\n".join(lignes) + "\n"


def preparer(sortie_dir: pathlib.Path) -> dict:
    sortie_dir = sortie_dir.resolve()
    sortie_dir.mkdir(parents=True, exist_ok=True)
    prereg = sortie_dir / "preregistrement.md"
    if prereg.exists():
        raise SystemExit(f"pré-enregistrement déjà présent ({prereg}) : refus de réécrire")
    timestamp = utc()
    sel = selection_et_verification()
    mots = [m["mot"] for m in sel["mots_selectionnes"]]
    base = lire_jsonl(CORPUS_N411)
    e80, e160 = lire_jsonl(EVAL_E80), lire_jsonl(EVAL_E160)
    gen = generer_corpus_augmente(base, mots, sel["liste_mots_tenus"], GRAINE)
    controles = controles_fuite(mots, sel["liste_mots_tenus"], base, e80, e160,
                                gen["augmente"])
    if controles["fuite"]:
        raise AssertionError(f"contrôle de fuite échoué : {controles}")
    chemin_corpus = sortie_dir / "corpus_train_augmente.jsonl"
    chemin_ajoute = sortie_dir / "corpus_train_accentue_ajoute.jsonl"
    ecrire_jsonl(gen["augmente"], chemin_corpus)
    ecrire_jsonl(gen["ajoute"], chemin_ajoute)
    texte_prereg = rediger_preregistrement(sel, gen, controles, chemin_corpus,
                                            chemin_ajoute, timestamp)
    prereg.write_text(texte_prereg, encoding="utf-8")
    manifeste = {
        "tache": "N4.18 — variante 1354 paires (+3 formes par mot) de N4.16",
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
            "n_base": gen["n_base"], "n_ajoute": gen["n_ajoute"],
            "n_ajoute_8_regles": gen["n_ajoute_8_regles"],
            "n_ajoute_3_formes": gen["n_ajoute_3_formes"],
            "n_total": gen["n_total"], "par_regle": gen["par_regle"],
            "corpus_augmente": str(chemin_corpus.relative_to(RACINE)),
            "corpus_augmente_sha256": sha256(chemin_corpus),
            "ajout_seul": str(chemin_ajoute.relative_to(RACINE)),
            "ajout_seul_sha256": sha256(chemin_ajoute),
            "fuite": gen["fuite"], "controles_fuite": controles,
            "graine_ajout": GRAINE,
            "definition_3_formes": (
                "30 mots × 3 paires = 90 : forme capitalisée `Mot` sous les règles "
                "repete (-> Mot), maj (-> MOT), min (-> mot) ; mélangées aux 480 "
                "paires des 8 règles × 30 × 2 casses avec random.Random(0), puis "
                "concaténées à la base N4.11 (784) conservée"
            ),
            "ordre": "base N4.11 (784) conservée puis ajout (570) mélangé avec Random(0)",
        },
        "eval_e80": {"chemin": str(EVAL_E80.relative_to(RACINE)),
                     "sha256": sha256(EVAL_E80), "n": len(e80)},
        "eval_e160": {"chemin": str(EVAL_E160.relative_to(RACINE)),
                      "sha256": sha256(EVAL_E160), "n": len(e160)},
        "init_q28": {"chemin": str(INIT_Q28.relative_to(RACINE)),
                     "sha256": sha256(INIT_Q28)},
        "hyperparametres": {"pas": N_PAS, "lot": LOT, "lr": LR, "terminateur": True,
                            "device": "cuda", "cuda_visible_devices": "1",
                            "graines_internes": {"torch_manual_seed": 1,
                                                 "random_seed": 0}},
        "reference_n4_11": {"exact_n": n13.REF_EXACT_N, "n": REF_N, "exact_pct": 91.25},
        "reference_n4_13": {"exact_n": REF_N4_13_EXACT, "n": REF_N, "exact_pct": 97.5},
        "reference_n4_16": {"exact_n": REF_N4_16_EXACT, "n": REF_N, "exact_pct": 95.0},
        "critere": ("POSITIF_N4_18 si exact(E80) >= 78/80 (>= N4.13), base q28 0/80, "
                    "fuite 0, selection conforme ; NEGATIF_N4_18_BAISSE si 64..77 ; "
                    "NEGATIF_N4_18_PORTE si < 64 ; sinon INVALIDE_*"),
    }
    (sortie_dir / "manifeste.json").write_text(
        json.dumps(manifeste, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return manifeste


def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS,
              gpu: str = "1") -> dict:
    sortie_dir = sortie_dir.resolve()
    prereg = sortie_dir / "preregistrement.md"
    if not prereg.exists():
        raise SystemExit("pré-enregistrement absent : lancer --etape preparer avant")
    corpus = sortie_dir / "corpus_train_augmente.jsonl"
    sortie = sortie_dir / MODEL_NOM
    log = sortie_dir / "train.log"
    meta = sortie_dir / "train_meta.json"
    debut = utc()
    cmd = [
        n13.python_gpu(), str(SFT), "--init", str(INIT_Q28), "--data", str(corpus),
        "--pas", str(pas), "--lot", str(LOT), "--lr", str(LR), "--device", "cuda",
        "--terminateur", "--sortie", str(sortie),
    ]
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = gpu
    env["PYTHONPATH"] = str(RACINE) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    with log.open("w", encoding="utf-8") as f:
        f.write(f"start {debut}\ncommande: {' '.join(cmd)}\n")
        f.flush()
        subprocess.run(cmd, cwd=RACINE, env=env, stdout=f,
                       stderr=subprocess.STDOUT, check=True)
        f.write(f"end {utc()}\n")
    info = {
        "debut_utc": debut, "fin_utc": utc(),
        "prereg_sha256": sha256(prereg),
        "commande": cmd, "cuda_visible_devices": gpu,
        "torch_manual_seed": 1, "random_seed": 0,
        "sortie": str(sortie.relative_to(RACINE)), "sortie_sha256": sha256(sortie),
        "log": str(log.relative_to(RACINE)),
    }
    meta.write_text(json.dumps(info, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                    encoding="utf-8")
    return info


def lancer_eval(modele: pathlib.Path, jeux: list[tuple[str, pathlib.Path]],
                sortie: pathlib.Path, log: pathlib.Path, gpu: str = "1") -> dict:
    specs = [f"{nom}={chemin.relative_to(RACINE)}" for nom, chemin in jeux]
    cmd = [n13.python_gpu(), str(EVAL_SPLIT), "--modele", str(modele), "--device", "cuda"]
    for spec in specs:
        cmd += ["--jeu", spec]
    cmd += ["--sortie", str(sortie)]
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = gpu
    env["PYTHONPATH"] = str(RACINE) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    with log.open("w", encoding="utf-8") as f:
        f.write(f"start {utc()}\ncommande: {' '.join(cmd)}\n")
        f.flush()
        subprocess.run(cmd, cwd=RACINE, env=env, stdout=f,
                       stderr=subprocess.STDOUT, check=True)
        f.write(f"end {utc()}\n")
    return json.loads(sortie.read_text(encoding="utf-8"))


def decider_verdict(e80: dict, base: dict, fuite_occ: int,
                    selection_conforme: bool = True) -> dict:
    exact_n, n = e80["exact_n"], e80["n"]
    base_exact_n, base_n = base["exact_n"], base["n"]
    critere = (
        "POSITIF_N4_18 si exact(E80) >= 78/80 (>= N4.13), base q28 0/80, fuite 0, "
        "selection conforme ; NEGATIF_N4_18_BAISSE si 64/80 <= exact < 78/80 ; "
        "NEGATIF_N4_18_PORTE si < 64/80 ; sinon INVALIDE_*"
    )
    if not selection_conforme:
        code, positif = "INVALIDE_SELECTION", False
        libelle = "INVALIDE_SELECTION : sélection non conforme"
    elif fuite_occ != 0:
        code, positif = "INVALIDE_FUITE", False
        libelle = f"INVALIDE_FUITE : {fuite_occ} occurrence(s) de fuite"
    elif not (base_n == REF_N and base_exact_n == 0):
        code, positif = "INVALIDE_CONTROLE_BASE", False
        libelle = (f"INVALIDE_CONTROLE_BASE : base q28 = {base_exact_n}/{base_n} "
                   "(attendu 0/80)")
    elif n != REF_N:
        code, positif = "INVALIDE_E80", False
        libelle = f"INVALIDE_E80 : n = {n} (attendu 80)"
    elif exact_n < PORTE_80_N:
        code, positif = "NEGATIF_N4_18_PORTE", False
        libelle = (f"NEGATIF_N4_18_PORTE : exact(E80) = {exact_n}/{n} "
                   f"({e80['exact_pct']:.2f} %) < 64/80")
    elif exact_n < REF_N4_13_EXACT:
        code, positif = "NEGATIF_N4_18_BAISSE", False
        libelle = (f"NEGATIF_N4_18_BAISSE : exact(E80) = {exact_n}/{n} "
                   f"({e80['exact_pct']:.2f} %) < N4.13 {REF_N4_13_EXACT}/80 "
                   f"(N4.16 {REF_N4_16_EXACT}/80)")
    else:
        code, positif = "POSITIF_N4_18", True
        libelle = (f"POSITIF_N4_18 : exact(E80) = {exact_n}/{n} "
                   f"({e80['exact_pct']:.2f} %) >= 78/80 (N4.13)")
    return {
        "code": code, "positif": positif,
        "negatif_nomme": None if positif else code,
        "libelle": libelle, "critere": critere,
        "exact_n": exact_n, "n": n,
        "reference_n4_11": {"exact_n": n13.REF_EXACT_N, "n": REF_N, "exact_pct": 91.25},
        "reference_n4_13": {"exact_n": REF_N4_13_EXACT, "n": REF_N, "exact_pct": 97.5},
        "reference_n4_16": {"exact_n": REF_N4_16_EXACT, "n": REF_N, "exact_pct": 95.0},
        "delta_vs_n4_16": exact_n - REF_N4_16_EXACT,
        "delta_vs_n4_13": exact_n - REF_N4_13_EXACT,
        "porte_80_pct": {"seuil_exact_n": PORTE_80_N, "n": REF_N, "pct": 80.0},
        "base_exact_n": base_exact_n, "base_n": base_n,
        "fuite_occurrences": fuite_occ, "selection_conforme": selection_conforme,
    }


def evaluer(sortie_dir: pathlib.Path, gpu: str = "1") -> dict:
    sortie_dir = sortie_dir.resolve()
    prereg = sortie_dir / "preregistrement.md"
    modele = sortie_dir / MODEL_NOM
    if not prereg.exists() or not modele.exists():
        raise SystemExit("pré-enregistrement ou modèle absent : preparer puis entrainer")
    manifeste = json.loads((sortie_dir / "manifeste.json").read_text(encoding="utf-8"))
    base_res = lancer_eval(
        INIT_Q28, [("tenus_canonique", EVAL_E80)],
        sortie_dir / "eval_base_q28_e80.json",
        sortie_dir / "eval_base_q28_e80.log", gpu,
    )
    train_res = lancer_eval(
        modele, [("tenus_canonique", EVAL_E80), ("tenus_deux_casses", EVAL_E160)],
        sortie_dir / "eval_q28-diacritiques-1354.json",
        sortie_dir / "eval_q28-diacritiques-1354.log", gpu,
    )
    base = n13.resumer_eval(base_res, "tenus_canonique")
    e80 = n13.resumer_eval(train_res, "tenus_canonique")
    e160 = n13.resumer_eval(train_res, "tenus_deux_casses")
    cf = manifeste["corpus"]["controles_fuite"]
    fuite_occ = int(
        cf["tenus_train_augmente"]["occurrences_train"]
        + cf["tenus_base_n411"]["total"]
        + cf["mots_selectionnes_base_n411"]["total"]
        + cf["mots_selectionnes_e80"]["total"]
        + cf["mots_selectionnes_e160"]["total"]
    )
    sel_ok = bool(manifeste["selection"]["verification"]["conforme"])
    verdict = decider_verdict(e80, base, fuite_occ, sel_ok)
    synthese = {
        "tache": manifeste["tache"],
        "eval_utc": utc(),
        "base_q28_e80": base, "e80": e80, "e160": e160, "verdict": verdict,
        "fuite_occurrences_totales": fuite_occ,
        "fichiers_eval": {
            "base_q28_e80": "work/n4-diacritiques3/eval_base_q28_e80.json",
            "q28_diacritiques_1354":
                "work/n4-diacritiques3/eval_q28-diacritiques-1354.json",
        },
        "sha256": {
            "eval_base_q28_e80": sha256(sortie_dir / "eval_base_q28_e80.json"),
            "eval_q28_diacritiques_1354": sha256(
                sortie_dir / "eval_q28-diacritiques-1354.json"),
        },
    }
    (sortie_dir / "synthese.json").write_text(
        json.dumps(synthese, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return synthese


def generer_rapport_json(sortie_dir: pathlib.Path,
                         tests_resultat: str = "non renseigné") -> dict:
    sortie_dir = sortie_dir.resolve()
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
            "graines_internes": {"torch_manual_seed": 1, "random_seed": 0},
            "protocole_identique_n4_13_et_n4_16": True,
            "difference_vs_n4_16": ("+90 paires (3 par mot, forme capitalisée sous "
                                    "repete/maj/min) -> 1354 paires"),
            "evaluation": ("work/n4-sft-142m/eval_split.py, greedy 32 octets, arrêt sur \\n, "
                           "device cuda"),
            "eval_e80": manifeste["eval_e80"],
            "eval_e160": manifeste["eval_e160"],
            "reference_n4_11": manifeste["reference_n4_11"],
            "reference_n4_13": manifeste["reference_n4_13"],
            "reference_n4_16": manifeste["reference_n4_16"],
        },
        "resultats": {
            "base_q28_e80": sans_echecs(base),
            "e80": e80,
            "e160": e160,
        },
        "comparaisons": {
            "n4_11_e80_exact_n": n13.REF_EXACT_N,
            "n4_16_e80_exact_n": REF_N4_16_EXACT,
            "n4_13_e80_exact_n": REF_N4_13_EXACT,
            "delta_n4_18_vs_n4_16": e80["exact_n"] - REF_N4_16_EXACT,
            "delta_n4_18_vs_n4_13": e80["exact_n"] - REF_N4_13_EXACT,
            "delta_e160_vs_n4_16": e160["exact_n"] - 154,
        },
        "controles_negatifs": {
            "base_q28_non_entrainee_e80": {
                "exact": base["exact"], "prefixe": base["prefixe"],
                "exact_n": base["exact_n"], "n": base["n"],
            },
            "fuite_mots_tenus_train_augmente":
                manifeste["corpus"]["controles_fuite"]["tenus_train_augmente"],
            "fuite_tenus_base_n411":
                manifeste["corpus"]["controles_fuite"]["tenus_base_n411"],
            "mots_selectionnes_dans_e80":
                manifeste["corpus"]["controles_fuite"]["mots_selectionnes_e80"],
            "mots_selectionnes_dans_e160":
                manifeste["corpus"]["controles_fuite"]["mots_selectionnes_e160"],
            "mots_selectionnes_dans_base_n411":
                manifeste["corpus"]["controles_fuite"]["mots_selectionnes_base_n411"],
        },
        "verdict": verdict,
        "limites": [
            "un seul seed (torch.manual_seed(1), random.Random(0))",
            "800 pas, lot 4, lr 1e-4, un seul run",
            "30 mots accentués, 1354 paires (784 + 480 + 90), E80 = 80 paires / 10 mots tenus",
            "définition des 90 paires (+3 par mot) gelée : forme capitalisée sous repete/maj/min",
            "volume +90 paires : ne sépare pas effet volume et effet formes",
            "aucune prétention sur la généralisation zéro-shot ou la stabilité multi-seed",
        ],
        "tests": {
            "chemin": "tools/tests/test_n4_diacritiques3.py",
            "commande": "python3 -m pytest tools/tests/test_n4_diacritiques3.py -q",
            "resultat": tests_resultat,
        },
        "fichiers": {
            "outil": "tools/n4_diacritiques3.py",
            "test": "tools/tests/test_n4_diacritiques3.py",
            "rapport": "reports/rapport-n4-18-variante-1354.md",
            "resultats_json": "reports/resultats-n4-18-variante-1354.json",
            "work": "work/n4-diacritiques3/",
        },
        "sha256_fichiers": {
            "corpus_train_augmente": sha256(sortie_dir / "corpus_train_augmente.jsonl"),
            "preregistrement": sha256(sortie_dir / "preregistrement.md"),
            "modele": sha256(sortie_dir / MODEL_NOM),
            "eval_base_q28_e80": sha256(sortie_dir / "eval_base_q28_e80.json"),
            "eval_q28_diacritiques_1354": sha256(
                sortie_dir / "eval_q28-diacritiques-1354.json"),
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
    ap.add_argument("--gpu", default="1")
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
                       "n_ajoute": m["corpus"]["n_ajoute"],
                       "fuite": m["corpus"]["controles_fuite"]["fuite"]},
        }, ensure_ascii=False))
    if a.etape in ("entrainer", "tout"):
        info = entrainer(sortie_dir, a.pas, a.gpu)
        print(json.dumps({"entrainement": info}, ensure_ascii=False))
    if a.etape in ("evaluer", "tout"):
        s = evaluer(sortie_dir, a.gpu)
        print(json.dumps({"e80_exact": s["e80"]["exact"],
                          "e160_exact": s["e160"]["exact"],
                          "verdict": s["verdict"]["libelle"]}, ensure_ascii=False))
    if a.etape in ("rapport", "tout"):
        r = generer_rapport_json(sortie_dir, a.tests_resultat)
        print(json.dumps({"rapport": r["fichier"],
                          "verdict": r["verdict"]["libelle"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
