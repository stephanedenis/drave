#!/usr/bin/env python3
"""n4_diacritiques2.py — N4.16 : 30 mots accentués variés incluant `î`, ajoutés au train N4.11.

Sélection déterministe dans data/corpus_fr_train.txt, pré-enregistrée avant
entraînement : couvre é/è/ê/à/â/ç/ù/ô/î (au moins 3 mots avec î), hors vus
N4.11 + 30 mots N4.13 + 10 tenus, et hors sous-chaînes des tenus et des mots
N4.13 (dans les deux sens). Exception documentée : « où » (len 2) est le seul
mot à ù du corpus. Volume identique à N4.13 : 784 + 8 règles × 30 × 2 = 1264
paires (variante « +3 formes par mot = +90 paires → 1354 » documentée, non
exécutée pour garder le volume et le protocole comparables).

Critère pré-enregistré : POSITIF si exact(E80) > 73/80 strictement, avec
base q28 0/80 et fuite 0 ; sinon NÉGATIF NOMMÉ (NEGATIF_N4_16).
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
from tools import generer_consignes_couverture as g  # noqa: E402
from tools import n4_diacritiques as n  # noqa: E402

DATA_TRAIN = n.DATA_TRAIN
DATA_VAL = n.DATA_VAL
CORPUS_FR = n.CORPUS_FR
CORPUS_N411 = n.CORPUS_N411
EVAL_E80 = n.EVAL_E80
EVAL_E160 = n.EVAL_E160
INIT_Q28 = n.INIT_Q28
SFT = n.SFT
EVAL_SPLIT = n.EVAL_SPLIT
SORTIE_DEFAUT = RACINE / "work" / "n4-diacritiques2"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-16-diacritiques-ile.json"

ACCENTS_REQUIS = ["é", "è", "ê", "à", "â", "ç", "ù", "ô", "î"]
ACCENT_ILE = "î"
MIN_MOTS_ILE = 3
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
VARIANTE_3_FORMES = N_TOTAL + 3 * N_MOTS

MOTS_N413 = (
    "même", "modèle", "écart", "mesuré", "était", "tête", "état", "perplexité",
    "été", "déjà", "après", "référence", "être", "coûte", "écrit", "résultat",
    "fidélité", "entrée", "mémoire", "échelle", "dépôt", "coût", "clés",
    "défaut", "nœud", "événements", "mêmes", "complète", "modèles", "réseau",
)


def sha256(chemin: pathlib.Path) -> str:
    return n.sha256(chemin)


def utc() -> str:
    return n.utc()


def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
    return n.lire_jsonl(chemin)


def ecrire_jsonl(exemples: list[dict], chemin: pathlib.Path) -> None:
    n.ecrire_jsonl(exemples, chemin)


def compter_mots_corpus(texte: str):
    return n.compter_mots_corpus(texte)


def est_accentue(mot: str) -> bool:
    return n.est_accentue(mot)


def mots_tenus() -> list[str]:
    return g.mots_uniques(DATA_VAL)


def mots_vus() -> list[str]:
    return g.mots_uniques(DATA_TRAIN)


def mot_exclu(mot: str, vus: set[str], tenus: set[str],
              n413: set[str]) -> bool:
    """Exclut vus/tenus/N4.13 et sous-chaînes des tenus ou des mots N4.13."""
    if mot in vus or mot in tenus or mot in n413:
        return True
    if any(t in mot or mot in t for t in tenus):
        return True
    if any(x in mot or mot in x for x in n413):
        return True
    return False


def est_candidat(mot: str, vus: set[str], tenus: set[str],
                 n413: set[str]) -> bool:
    if not mot.isalpha() or not est_accentue(mot):
        return False
    if mot_exclu(mot, vus, tenus, n413):
        return False
    if len(mot) >= 3:
        return True
    # Exception pré-enregistrée : seul mot à « ù » du corpus = « où » (len 2).
    return "ù" in mot and len(mot) >= 2


def selectionner_mots(corpus_texte: str, mots_vus_liste: list[str],
                      mots_tenus_liste: list[str], mots_n413_liste: list[str],
                      n_mots: int = N_MOTS) -> list[str]:
    """Sélection stratifiée déterministe : quotas par accent puis fréquence."""
    vus, tenus, n413 = set(mots_vus_liste), set(mots_tenus_liste), set(mots_n413_liste)
    comptes = compter_mots_corpus(corpus_texte)
    candidats = sorted(
        [m for m in comptes if est_candidat(m, vus, tenus, n413)],
        key=lambda m: (-comptes[m], m),
    )
    choisis: set[str] = set()
    for accent in ACCENTS_REQUIS:
        if accent == ACCENT_ILE:
            continue
        pour_accent = [m for m in candidats if accent in m]
        if not pour_accent:
            raise AssertionError(f"aucun candidat pour l'accent {accent}")
        choisis.add(pour_accent[0])
    avec_ile = [m for m in candidats if ACCENT_ILE in m]
    if len(avec_ile) < MIN_MOTS_ILE:
        raise AssertionError(f"moins de {MIN_MOTS_ILE} candidats avec {ACCENT_ILE}")
    choisis.update(avec_ile[:MIN_MOTS_ILE])
    for m in candidats:
        if len(choisis) >= n_mots:
            break
        choisis.add(m)
    if len(choisis) != n_mots:
        raise AssertionError(f"sélection de {len(choisis)} mots au lieu de {n_mots}")
    # Ordre final = fréquence décroissante puis lexicographique (comme N4.13).
    return sorted(choisis, key=lambda m: (-comptes[m], m))


def verifier_selection(mots: list[str], corpus_texte: str,
                       mots_vus_liste: list[str], mots_tenus_liste: list[str],
                       mots_n413_liste: list[str], n_mots: int = N_MOTS) -> dict:
    comptes = compter_mots_corpus(corpus_texte)
    vus, tenus, n413 = set(mots_vus_liste), set(mots_tenus_liste), set(mots_n413_liste)
    couverture = {a: sum(1 for m in mots if a in m) for a in ACCENTS_REQUIS}
    resultat = {
        "n": len(mots),
        "n_attendu": n_mots,
        "uniques": len(set(mots)) == len(mots),
        "tous_accentues": all(est_accentue(m) for m in mots),
        "tous_dans_corpus": all(m in comptes for m in mots),
        "aucun_vu": not (set(mots) & vus),
        "aucun_tenu": not (set(mots) & tenus),
        "aucun_n413": not (set(mots) & n413),
        "mots_contenant_un_tenu": [m for m in mots if any(t in m for t in tenus)],
        "mots_sous_chaine_d_un_tenu": [m for m in mots if any(m in t for t in tenus)],
        "mots_en_relation_avec_n413": [
            m for m in mots if any(x in m or m in x for x in n413)
        ],
        "mots_len_2_exception": [m for m in mots if len(m) < 3],
        "exception_len_2_valide": all("ù" in m for m in mots if len(m) < 3),
        "couverture_accents": couverture,
        "accents_requis_couverts": all(couverture[a] >= 1 for a in ACCENTS_REQUIS),
        "nb_mots_avec_ile": couverture[ACCENT_ILE],
        "nb_mots_ile_min": MIN_MOTS_ILE,
        "au_moins_3_mots_avec_ile": couverture[ACCENT_ILE] >= MIN_MOTS_ILE,
    }
    resultat["conforme"] = bool(
        len(mots) == n_mots and resultat["uniques"] and resultat["tous_accentues"]
        and resultat["tous_dans_corpus"] and resultat["aucun_vu"]
        and resultat["aucun_tenu"] and resultat["aucun_n413"]
        and not resultat["mots_contenant_un_tenu"]
        and not resultat["mots_sous_chaine_d_un_tenu"]
        and not resultat["mots_en_relation_avec_n413"]
        and resultat["exception_len_2_valide"]
        and resultat["accents_requis_couverts"]
        and resultat["au_moins_3_mots_avec_ile"]
    )
    return resultat


def paires_accentuees(mots: list[str], graine: int = GRAINE) -> list[dict]:
    return n.paires_accentuees(mots, graine)


def _occurrences_mots(exemples: list[dict], mots: list[str]) -> dict:
    texte = " ".join(e["q"] + " " + e["r"] for e in exemples).casefold()
    par_mot = {m: texte.count(m.casefold()) for m in mots}
    return {
        "total": sum(par_mot.values()),
        "par_mot": {m: c for m, c in par_mot.items() if c > 0},
    }


def controles_fuite(mots: list[str], tenus: list[str], base: list[dict],
                    e80: list[dict], e160: list[dict],
                    augmente: list[dict]) -> dict:
    tenus_aug = n.verifier_fuite_detaillee(augmente, tenus)
    tenus_base = _occurrences_mots(base, tenus)
    sel_base = _occurrences_mots(base, mots)
    sel_e80 = _occurrences_mots(e80, mots)
    sel_e160 = _occurrences_mots(e160, mots)
    fuite = bool(tenus_aug["occurrences_train"] or tenus_base["total"]
                 or sel_base["total"] or sel_e80["total"] or sel_e160["total"])
    return {
        "mots_tenus": list(tenus),
        "tenus_train_augmente": tenus_aug,
        "tenus_base_n411": tenus_base,
        "mots_selectionnes_base_n411": sel_base,
        "mots_selectionnes_e80": sel_e80,
        "mots_selectionnes_e160": sel_e160,
        "e80_n": len(e80), "e160_n": len(e160), "base_n": len(base),
        "fuite": fuite,
        "methode": ("sous-chaîne insensible à la casse (casefold) sur q + ' ' + r ; "
                    "tenus absents du train augmenté et de la base N4.11 ; mots "
                    "sélectionnés absents de la base N4.11, E80 et E160"),
    }


def generer_corpus_augmente(base: list[dict], mots: list[str], mots_tenus_liste: list[str],
                            graine: int = GRAINE) -> dict:
    gen = n.generer_corpus_augmente(base, mots, mots_tenus_liste, graine)
    return {
        "augmente": gen["augmente"], "ajoute": gen["ajoute"],
        "fuite": gen["fuite"], "par_regle": gen["par_regle"],
        "n_base": gen["n_base"], "n_ajoute": gen["n_ajoute"],
        "n_total": gen["n_total"],
    }


def selection_et_verification() -> dict:
    corpus_texte = CORPUS_FR.read_text(encoding="utf-8")
    vus, tenus, n413 = mots_vus(), mots_tenus(), list(MOTS_N413)
    mots = selectionner_mots(corpus_texte, vus, tenus, n413, N_MOTS)
    verif = verifier_selection(mots, corpus_texte, vus, tenus, n413, N_MOTS)
    if not verif["conforme"]:
        raise AssertionError(f"sélection non conforme : {verif}")
    comptes = compter_mots_corpus(corpus_texte)
    return {
        "regle": (
            "mots alphabétiques uniques du corpus data/corpus_fr_train.txt, accentués, "
            "hors 49 vus N4.11 + 30 mots N4.13 + 10 tenus, hors sous-chaînes des tenus "
            "et des mots N4.13 (dans les deux sens) ; quotas déterministes : un mot le "
            "plus fréquent par accent requis (é/è/ê/à/â/ç/ù/ô), puis les 3 mots les plus "
            "fréquents contenant î, puis complément par fréquence décroissante puis "
            "lexicographique jusqu'à 30 mots ; ordre final fréquence décroissante puis "
            "lexicographique ; exception unique documentée : « où » (len 2), seul mot à ù"
        ),
        "corpus_source": "data/corpus_fr_train.txt",
        "corpus_source_sha256": sha256(CORPUS_FR),
        "accents_requis": list(ACCENTS_REQUIS),
        "nb_mots_ile_min": MIN_MOTS_ILE,
        "mots_vus": len(vus),
        "mots_tenus": len(tenus),
        "mots_n413": len(n413),
        "liste_mots_tenus": tenus,
        "liste_mots_vus": vus,
        "liste_mots_n413": n413,
        "mots_selectionnes": [
            {"mot": m, "frequence": comptes[m],
             "accents": sorted({c for c in m.casefold() if c in n.ACCENTUES}),
             "contient_ile": ACCENT_ILE in m}
            for m in mots
        ],
        "verification": verif,
    }


def rediger_preregistrement(sel: dict, gen: dict, controles: dict,
                            chemin_corpus: pathlib.Path, chemin_ajoute: pathlib.Path,
                            timestamp: str) -> str:
    mots = [m["mot"] for m in sel["mots_selectionnes"]]
    lignes = [
        "# N4.16 — Pré-enregistrement : 30 mots accentués variés (dont î) ajoutés au train N4.11",
        "",
        f"**Horodatage d'écriture (UTC)** : {timestamp} — rédigé avant tout entraînement.",
        "",
        "## Question",
        "L'ajout au corpus N4.11 de 30 mots accentués variés incluant au moins 3 mots avec `î`",
        "(8 règles × 30 × 2 casses = 480 paires ; volume total identique à N4.13 = 1264 paires)",
        "améliore-t-il strictement l'exact sur E80 (80 paires, 10 mots tenus) par rapport à N4.13",
        "(78/80) et à N4.11 (73/80) ?",
        "",
        "## Sélection déterministe (gelée)",
        f"- Règle : {sel['regle']}.",
        f"- 30 mots retenus : {', '.join(mots)}.",
        f"- Couverture des accents : {json.dumps(sel['verification']['couverture_accents'], ensure_ascii=False)}.",
        f"- Mots avec `î` : {sel['verification']['nb_mots_avec_ile']} "
        f"(minimum {sel['verification']['nb_mots_ile_min']}) ; "
        f"exception len 2 : {sel['verification']['mots_len_2_exception']}.",
        f"- Vérification : {json.dumps(sel['verification'], ensure_ascii=False)}",
        f"- Mots tenus exclus (liste) : {', '.join(sel['liste_mots_tenus'])}.",
        f"- 30 mots N4.13 exclus (chemins inclus) : {', '.join(sel['liste_mots_n413'])}.",
        "",
        "## Corpus",
        f"- Base N4.11 : 784 paires (`work/n4-couverture/corpus_train_couverture.jsonl`, "
        f"sha256 `{sha256(CORPUS_N411)}`), ordre conservé.",
        f"- Ajout : {gen['n_ajoute']} paires (8 règles × 30 mots × 2 casses), mélangées avec "
        f"`random.Random({GRAINE})`, puis concaténées à la base.",
        f"- Total : {gen['n_total']} paires (`{chemin_corpus.relative_to(RACINE)}`, "
        f"sha256 `{sha256(chemin_corpus)}`) ; ajout seul "
        f"(`{chemin_ajoute.relative_to(RACINE)}`, sha256 `{sha256(chemin_ajoute)}`).",
        f"- Note de volume : N4.13 = 784 + 8 règles × 30 × 2 casses = 1264 paires. La variante "
        f"« + 3 formes par mot = + 90 paires → {VARIANTE_3_FORMES} paires » est documentée "
        "mais non exécutée, afin de conserver volume et protocole strictement comparables à N4.13.",
        f"- Fuite (contrôles) : tenus dans train augmenté = "
        f"{controles['tenus_train_augmente']['occurrences_train']}, tenus dans base N4.11 = "
        f"{controles['tenus_base_n411']['total']}, mots sélectionnés dans base = "
        f"{controles['mots_selectionnes_base_n411']['total']}, dans E80 = "
        f"{controles['mots_selectionnes_e80']['total']}, dans E160 = "
        f"{controles['mots_selectionnes_e160']['total']} — attendu 0 partout.",
        "",
        "## Entraînement (gelé)",
        "- `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py "
        "--init work/nuit-26-11/q28.pt --data work/n4-diacritiques2/corpus_train_augmente.jsonl "
        "--pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur "
        "--sortie work/n4-diacritiques2/q28-diacritiques-ile.pt`",
        "- Même protocole et mêmes graines internes que N4.13 : `tools/sft_natif.py` "
        "`torch.manual_seed(1)`, `random.Random(0)` ; 800 pas, lot 4, lr 1e-4.",
        "",
        "## Évaluation (gelée)",
        f"- `work/n4-sft-142m/eval_split.py --device cuda` greedy 32 octets, arrêt sur `\\n`, "
        f"E80 = `work/n4-couverture/eval_tenus_canonique.jsonl` "
        f"(sha256 `{sha256(EVAL_E80)}`), E160 = "
        f"`work/n4-couverture/eval_tenus_deux_casses.jsonl` "
        f"(sha256 `{sha256(EVAL_E160)}`).",
        "- Exact et préfixe globaux + par règle ; exemples des échecs restants.",
        "",
        "## Critère pré-enregistré",
        "- **Porte** : `exact(E80) >= 80 %` soit `>= 64/80` (même porte que N4.11), avec "
        "contrôle base q28 = 0/80 et fuite = 0.",
        "- **Comparaison N4.13** : si `exact(E80) < 78/80` (baisse par rapport à N4.13), "
        "verdict négatif nommé honnête `NEGATIF_N4_16_BAISSE` ; si `exact(E80) < 64/80`, "
        "`NEGATIF_N4_16_PORTE`.",
        "- **Positif** `POSITIF_N4_16` si et seulement si `exact(E80) >= 78/80` (donc porte "
        "≥ 80 % atteinte et aucune baisse vs N4.13), base q28 0/80 et fuite 0.",
        "- Sinon **négatif nommé**, sans requalification.",
        "- Contrôles : base q28 non entraînée sur E80 (attendu 0/80) ; fuite (attendu 0).",
        "",
        "## Limites (pré-enregistrées)",
        "- Un seul seed (torch 1 / random 0), un seul couple lot/lr, 800 pas, 30 mots ajoutés.",
        "- E80 = 80 paires / 10 mots tenus : 1 item = 1,25 point ; un seul run.",
        "- Sélection orientée pour inclure `î` (et couvrir tous les accents requis) : risque de "
        "sur-ajustement à ce jeu et à ces accents, non représentatif d'un gain général.",
        "- Aucune prétention sur la généralisation zéro-shot des règles ni sur la stabilité multi-seed.",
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
        "tache": "N4.16 — 30 mots accentués variés (dont î) ajoutés au train N4.11",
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
            "n_total": gen["n_total"], "par_regle": gen["par_regle"],
            "corpus_augmente": str(chemin_corpus.relative_to(RACINE)),
            "corpus_augmente_sha256": sha256(chemin_corpus),
            "ajout_seul": str(chemin_ajoute.relative_to(RACINE)),
            "ajout_seul_sha256": sha256(chemin_ajoute),
            "fuite": gen["fuite"], "controles_fuite": controles,
            "graine_ajout": GRAINE,
            "ordre": "base N4.11 (784) conservée puis ajout (480) mélangé avec Random(0)",
            "variante_3_formes_non_executee": {
                "n_paires": VARIANTE_3_FORMES,
                "raison": "volume et protocole identiques à N4.13 conservés (1264)",
            },
        },
        "eval_e80": {
            "chemin": str(EVAL_E80.relative_to(RACINE)), "sha256": sha256(EVAL_E80),
            "n": len(e80),
        },
        "eval_e160": {
            "chemin": str(EVAL_E160.relative_to(RACINE)), "sha256": sha256(EVAL_E160),
            "n": len(e160),
        },
        "init_q28": {"chemin": str(INIT_Q28.relative_to(RACINE)), "sha256": sha256(INIT_Q28)},
        "hyperparametres": {"pas": N_PAS, "lot": LOT, "lr": LR, "terminateur": True,
                            "device": "cuda", "cuda_visible_devices": "1",
                            "graines_internes": {"torch_manual_seed": 1, "random_seed": 0}},
        "reference_n4_11": {"exact_n": REF_EXACT_N, "n": REF_N, "exact_pct": 91.25},
        "reference_n4_13": {"exact_n": 78, "n": REF_N, "exact_pct": 97.5},
        "critere": ("porte >= 80 % exact E80 (>= 64/80) et pas de baisse vs N4.13 "
                    "(exact(E80) >= 78/80), base q28 0/80, fuite 0 ; sinon negatif nomme"),
    }
    (sortie_dir / "manifeste.json").write_text(
        json.dumps(manifeste, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return manifeste


def python_gpu() -> str:
    return n.python_gpu()


def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
    sortie_dir = sortie_dir.resolve()
    prereg = sortie_dir / "preregistrement.md"
    if not prereg.exists():
        raise SystemExit("pré-enregistrement absent : lancer --etape preparer avant")
    corpus = sortie_dir / "corpus_train_augmente.jsonl"
    sortie = sortie_dir / "q28-diacritiques-ile.pt"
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
        subprocess.run(cmd, cwd=RACINE, env=env, stdout=f,
                       stderr=subprocess.STDOUT, check=True)
        f.write(f"end {utc()}\n")
    info = {
        "debut_utc": debut, "fin_utc": utc(),
        "prereg_sha256": sha256(prereg),
        "commande": cmd, "cuda_visible_devices": "1",
        "torch_manual_seed": 1, "random_seed": 0,
        "sortie": str(sortie.relative_to(RACINE)), "sortie_sha256": sha256(sortie),
        "log": str(log.relative_to(RACINE)),
    }
    meta.write_text(json.dumps(info, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                    encoding="utf-8")
    return info


N_PASS_EXACT = 64
N_PASS_PCT = 80.0
REF_N413_EXACT = 78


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
        subprocess.run(cmd, cwd=RACINE, env=env, stdout=f,
                       stderr=subprocess.STDOUT, check=True)
        f.write(f"end {utc()}\n")
    return json.loads(sortie.read_text(encoding="utf-8"))


def resumer_eval(resultat: dict, jeu: str) -> dict:
    return n.resumer_eval(resultat, jeu)


def decider_verdict(e80: dict, base: dict, fuite_occ: int,
                    selection_conforme: bool = True) -> dict:
    exact_n, n = e80["exact_n"], e80["n"]
    base_exact_n, base_n = base["exact_n"], base["n"]
    critere = (
        "porte >= 80 % exact E80 (>= 64/80) ET pas de baisse vs N4.13 "
        "(exact(E80) >= 78/80), base q28 0/80, fuite 0, selection conforme"
    )
    if not selection_conforme:
        code, positif = "INVALIDE_SELECTION", False
        libelle = "INVALIDE_SELECTION : sélection non conforme"
    elif fuite_occ != 0:
        code, positif = "INVALIDE_FUITE", False
        libelle = f"INVALIDE_FUITE : {fuite_occ} occurrence(s) de fuite dans le train"
    elif not (base_n == REF_N and base_exact_n == 0):
        code, positif = "INVALIDE_CONTROLE_BASE", False
        libelle = f"INVALIDE_CONTROLE_BASE : base q28 = {base_exact_n}/{base_n} (attendu 0/80)"
    elif n != REF_N:
        code, positif = "INVALIDE_E80", False
        libelle = f"INVALIDE_E80 : n = {n} (attendu 80)"
    elif exact_n < N_PASS_EXACT:
        code, positif = "NEGATIF_N4_16_PORTE", False
        libelle = (f"NEGATIF_N4_16_PORTE : exact(E80) = {exact_n}/{n} "
                   f"({e80['exact_pct']:.2f} %) < {N_PASS_PCT:.0f} % (64/80)")
    elif exact_n < REF_N413_EXACT:
        code, positif = "NEGATIF_N4_16_BAISSE", False
        libelle = (f"NEGATIF_N4_16_BAISSE : exact(E80) = {exact_n}/{n} "
                   f"({e80['exact_pct']:.2f} %) < N4.13 {REF_N413_EXACT}/80 "
                   "— baisse par rapport à N4.13 malgré porte ≥ 80 %")
    else:
        code, positif = "POSITIF_N4_16", True
        libelle = (f"POSITIF_N4_16 : exact(E80) = {exact_n}/{n} "
                   f"({e80['exact_pct']:.2f} %) >= 78/80 (N4.13) et porte ≥ 80 %")
    return {
        "code": code, "positif": positif,
        "negatif_nomme": None if positif else code,
        "libelle": libelle, "critere": critere,
        "exact_n": exact_n, "n": n,
        "reference_n4_11": {"exact_n": REF_EXACT_N, "n": REF_N, "exact_pct": 91.25},
        "reference_n4_13": {"exact_n": REF_N413_EXACT, "n": REF_N, "exact_pct": 97.5},
        "porte_80_pct": {"seuil_exact_n": N_PASS_EXACT, "n": REF_N, "pct": N_PASS_PCT},
        "base_exact_n": base_exact_n, "base_n": base_n,
        "fuite_occurrences": fuite_occ, "selection_conforme": selection_conforme,
    }


def evaluer(sortie_dir: pathlib.Path) -> dict:
    sortie_dir = sortie_dir.resolve()
    prereg = sortie_dir / "preregistrement.md"
    modele = sortie_dir / "q28-diacritiques-ile.pt"
    if not prereg.exists() or not modele.exists():
        raise SystemExit("pré-enregistrement ou modèle absent : preparer puis entrainer")
    manifeste = json.loads((sortie_dir / "manifeste.json").read_text(encoding="utf-8"))
    base_res = lancer_eval(
        INIT_Q28, [("tenus_canonique", EVAL_E80)],
        sortie_dir / "eval_base_q28_e80.json", sortie_dir / "eval_base_q28_e80.log",
    )
    train_res = lancer_eval(
        modele, [("tenus_canonique", EVAL_E80), ("tenus_deux_casses", EVAL_E160)],
        sortie_dir / "eval_q28-diacritiques-ile.json",
        sortie_dir / "eval_q28-diacritiques-ile.log",
    )
    base = resumer_eval(base_res, "tenus_canonique")
    e80 = resumer_eval(train_res, "tenus_canonique")
    e160 = resumer_eval(train_res, "tenus_deux_casses")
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
            "base_q28_e80": "work/n4-diacritiques2/eval_base_q28_e80.json",
            "q28_diacritiques_ile": "work/n4-diacritiques2/eval_q28-diacritiques-ile.json",
        },
        "sha256": {
            "eval_base_q28_e80": sha256(sortie_dir / "eval_base_q28_e80.json"),
            "eval_q28_diacritiques_ile": sha256(
                sortie_dir / "eval_q28-diacritiques-ile.json"),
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
            "protocole_identique_n4_13": True,
            "evaluation": ("work/n4-sft-142m/eval_split.py, greedy 32 octets, arrêt sur \\n, "
                           "device cuda"),
            "eval_e80": manifeste["eval_e80"],
            "eval_e160": manifeste["eval_e160"],
            "reference_n4_11": manifeste["reference_n4_11"],
            "reference_n4_13": manifeste["reference_n4_13"],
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
            "800 pas, lot 4, lr 1e-4, un seul run, protocole identique à N4.13",
            "30 mots accentués ajoutés (480 paires, total 1264), E80 = 80 paires / 10 mots tenus",
            "variante + 3 formes par mot (+90 paires = 1354) documentée mais non exécutée",
            "sélection orientée pour inclure î (3 mots) et couvrir tous les accents requis : "
            "risque de sur-ajustement à ce jeu et à ces accents",
            "aucune prétention sur la généralisation zéro-shot des règles ni la stabilité multi-seed",
        ],
        "tests": {
            "chemin": "tools/tests/test_n4_diacritiques2.py",
            "commande": "python3 -m pytest tools/tests/test_n4_diacritiques2.py -q",
            "resultat": tests_resultat,
        },
        "fichiers": {
            "outil": "tools/n4_diacritiques2.py",
            "test": "tools/tests/test_n4_diacritiques2.py",
            "rapport": "reports/rapport-n4-16-diacritiques-ile.md",
            "resultats_json": "reports/resultats-n4-16-diacritiques-ile.json",
            "work": "work/n4-diacritiques2/",
        },
        "sha256_fichiers": {
            "corpus_train_augmente": sha256(sortie_dir / "corpus_train_augmente.jsonl"),
            "preregistrement": sha256(sortie_dir / "preregistrement.md"),
            "modele": sha256(sortie_dir / "q28-diacritiques-ile.pt"),
            "eval_base_q28_e80": sha256(sortie_dir / "eval_base_q28_e80.json"),
            "eval_q28_diacritiques_ile": sha256(
                sortie_dir / "eval_q28-diacritiques-ile.json"),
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
            "accents": m["selection"]["verification"]["couverture_accents"],
            "corpus": {"n_total": m["corpus"]["n_total"],
                       "fuite": m["corpus"]["controles_fuite"]["fuite"]},
        }, ensure_ascii=False))
    if a.etape in ("entrainer", "tout"):
        info = entrainer(sortie_dir, a.pas)
        print(json.dumps({"entrainement": info}, ensure_ascii=False))
    if a.etape in ("evaluer", "tout"):
        s = evaluer(sortie_dir)
        print(json.dumps({"e80_exact": s["e80"]["exact"],
                          "verdict": s["verdict"]["libelle"]}, ensure_ascii=False))
    if a.etape in ("rapport", "tout"):
        r = generer_rapport_json(sortie_dir, a.tests_resultat)
        print(json.dumps({"rapport": r["fichier"],
                          "verdict": r["verdict"]["libelle"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
