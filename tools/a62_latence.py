#!/usr/bin/env python3
"""a62_latence.py — A6.2 : latence réelle des régimes de flux (petit MoE, CPU).

Question descriptive (pré-enregistrée dans reports/rapport-a6.2-latence.md avant
exécution) : sur `work/n2h/base-propre.drvm`, corpus `data/corpus_en_val.txt`,
split test 20000..21024, seq 128, politique apprise top-1 k=1, le temps de passage
réel est-il corrélé au flux d'octets d'experts par jeton (int4 G=32 .. dense f32) ?

Le banc réutilise par import le code existant (`a62_routage_appris`,
`a62_flux_quant`, `a62_flux_int6`), sans les modifier :
  * chargement du modèle et découpage des splits identiques aux mesures A6.2 ;
  * politique linéaire `etat` apprise (250 époques, lr 0,05, L2 sur dev, graine 20261218) ;
  * régimes : f32 appris top-1, top-2 f32 oracle, dense f32, int4 groupé G=32,
    int8 par tenseur, contrôle négatif poids d'experts aléatoires ;
  * 2 passes chaudes puis 5 passes chronométrées (`time.perf_counter`) autour de
    `a62.eval_perplexite` sur la région test ; 1 thread torch, CPU uniquement ;
  * PPL et NLL vérifiés identiques à chaque passe (déterminisme) ; le contrôle
    négatif doit changer la PPL ; modèle original inchangé (SHA-256 avant/après) ;
  * JSON strict (`allow_nan=False`), sans seuil caché : la corrélation flux↔temps
    est rapportée à titre descriptif (n=5).

Limites : petit modèle 11,8 M, CPU, overhead Python/torch et log_softmax/NLL
inclus dans la passe, pas de kernel matériel sparse/int, non transposable au 30B.

Usage :
  python3 tools/a62_latence.py --mesure --json reports/a62-latence.json
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import math
import pathlib
import sys
import time
from typing import Any

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parent.parent
for _p in (RACINE, RACINE / "tools"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import tools.a62_routage_appris as a62  # noqa: E402
import tools.a62_flux_quant as q  # noqa: E402
import tools.a62_flux_int6 as f6  # noqa: E402

SCHEMA = "drave.a6.2-latence"
VERSION = 1
MODELE_DEFAUT = a62.MODELE_DEFAUT
CORPUS_DEFAUT = a62.CORPUS_DEFAUT
JSON_DEFAUT = RACINE / "reports/a62-latence.json"
DOSSIER_TRAVAIL = RACINE / "work/a62-latence"

N_TRAIN = 2048
N_DEV = 512
N_TEST = 1024
SEQ_DEFAUT = 128
OFFSETS_DEFAUT = (0, 10_000, 20_000)
EPOCHS_DEFAUT = 250
LR_DEFAUT = 0.05
L2_CANDIDATS_DEFAUT = (1e-4, 1e-2)
SEED_DEFAUT = 20261218
CHAUDES_DEFAUT = 2
REPETITIONS_DEFAUT = 5

PPL_REF_ATTENDUE = f6.PPL_REF_ATTENDUE
PPL_TOP2_ORACLE_ATTENDUE = 35.987
REGIMES_PRINCIPAUX = (
    "f32_appris_top1",
    "f32_oracle_top2",
    "dense_f32",
    "int4_g32_appris_top1",
    "int8_par_tenseur_appris_top1",
)
REGIME_CONTROLE = "poids_aleatoires_appris_top1"


class RefusLatence(Exception):
    """Refus nommé du banc de latence."""

    def __init__(self, code: str, message: str = "") -> None:
        super().__init__(f"{code}{(': ' + message) if message else ''}")
        self.code = code
        self.message = message


def _relatif(chemin: str | pathlib.Path) -> str:
    p = pathlib.Path(chemin).resolve()
    try:
        return str(p.relative_to(RACINE))
    except ValueError:
        return str(chemin)


def json_strict(donnees: dict[str, Any]) -> str:
    """JSON strict réutilisant le contrôle NaN/Inf de l'outil A6.2."""
    return a62.json_strict(donnees)


def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> str:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = json_strict(donnees)
    chemin.write_text(texte + "\n", encoding="utf-8")
    return texte


def sha256_fichier(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def statistiques(durees_s: list[float], jetons: int) -> dict[str, Any]:
    if not durees_s:
        raise RefusLatence("AUCUNE_PASSE")
    jetons = int(jetons)
    if jetons <= 0:
        raise RefusLatence("JETONS_INVALIDES", str(jetons))
    arr = np.asarray(durees_s, dtype=np.float64)
    if not np.isfinite(arr).all() or (arr <= 0).any():
        raise RefusLatence("DUREE_INVALIDE", str(durees_s))
    n = int(arr.size)
    ms_jeton = arr * 1000.0 / jetons
    jetons_s = jetons / arr
    return {
        "n_passes": n,
        "durees_s": [round(float(x), 6) for x in arr],
        "duree_moyenne_s": round(float(arr.mean()), 6),
        "duree_mediane_s": round(float(np.median(arr)), 6),
        "duree_min_s": round(float(arr.min()), 6),
        "duree_max_s": round(float(arr.max()), 6),
        "ecart_type_s": round(float(arr.std(ddof=1)), 6) if n > 1 else 0.0,
        "etendue_s": round(float(arr.max() - arr.min()), 6),
        "ms_par_jeton": [round(float(x), 4) for x in ms_jeton],
        "ms_par_jeton_moyen": round(float(ms_jeton.mean()), 4),
        "ms_par_jeton_median": round(float(np.median(ms_jeton)), 4),
        "ms_par_jeton_ecart_type": round(float(ms_jeton.std(ddof=1)), 4) if n > 1 else 0.0,
        "ms_par_jeton_etendue": round(float(ms_jeton.max() - ms_jeton.min()), 4),
        "jetons_par_s": [round(float(x), 3) for x in jetons_s],
        "jetons_par_s_moyen": round(float(jetons_s.mean()), 3),
        "jetons_par_s_min": round(float(jetons_s.min()), 3),
        "jetons_par_s_max": round(float(jetons_s.max()), 3),
        "jetons_par_passe": jetons,
        "base_ms_par_jeton": "durée murale (s) × 1000 / jetons_par_passe",
    }


def _rangs_moyens(a: list[float]) -> np.ndarray:
    arr = np.asarray(a, dtype=np.float64)
    order = np.argsort(arr, kind="mergesort")
    sa = arr[order]
    n = int(arr.size)
    rangs = np.empty(n, dtype=np.float64)
    i = 0
    while i < n:
        j = i + 1
        while j < n and sa[j] == sa[i]:
            j += 1
        rangs[order[i:j]] = (i + j - 1) / 2.0
        i = j
    return rangs


def _pearson(x: Any, y: Any) -> float | None:
    arr_x = np.asarray(x, dtype=np.float64)
    arr_y = np.asarray(y, dtype=np.float64)
    sx = float(arr_x.std())
    sy = float(arr_y.std())
    if sx == 0.0 or sy == 0.0:
        return None
    r = float(np.mean((arr_x - arr_x.mean()) * (arr_y - arr_y.mean())) / (sx * sy))
    return round(r, 6) if math.isfinite(r) else None


def correlation_flux_temps(flux_par_jeton: list[float],
                           temps_medians_s: list[float]) -> dict[str, Any]:
    if len(flux_par_jeton) != len(temps_medians_s) or len(flux_par_jeton) < 2:
        raise RefusLatence("CORRELATION_ENTREE_INVALIDE",
                           f"{len(flux_par_jeton)}/{len(temps_medians_s)}")
    x = [float(v) for v in flux_par_jeton]
    y = [float(v) for v in temps_medians_s]
    if not all(math.isfinite(v) for v in x + y):
        raise RefusLatence("VALEUR_NON_FINIE", "correlation")
    return {
        "n": len(x),
        "pearson": _pearson(x, y),
        "spearman": _pearson(_rangs_moyens(x), _rangs_moyens(y)),
        "descriptif": True,
        "avertissement": "n=5 : corrélation descriptive, sans seuil ni causalité",
    }


def resume_flux(fx: dict[str, Any]) -> dict[str, Any]:
    cles = (
        "schema", "bits_par_parametre", "echelle", "G",
        "k_experts_par_jeton_par_bloc", "octets_donnees_par_jeton",
        "octets_echelles_par_jeton", "octets_echelles_partagees_par_jeton",
        "octets_echelles_experts_par_jeton", "octets_experts_par_jeton",
        "bits_effectifs_par_parametre", "reference_top2_f32_par_jeton",
        "reference_dense_f32_par_jeton", "reference_top1_f32_par_jeton",
        "reduction_flux_vs_top2_f32", "reduction_flux_vs_dense_f32", "formule",
    )
    return {k: fx[k] for k in cles if k in fx}


def preparer_politique(modele: a62.ModeleDRVM, corpus_chemin: pathlib.Path,
                       n_train: int, n_dev: int, n_test: int,
                       offsets: tuple[int, int, int], seq: int, epochs: int,
                       lr: float, l2_candidats: tuple[float, ...], seed: int
                       ) -> tuple[a62.PolitiqueApprise, bytes, dict[str, Any], dict[str, Any]]:
    corpus_chemin = pathlib.Path(corpus_chemin)
    corpus = corpus_chemin.read_bytes()
    slices = a62.decouper_slices(corpus, int(n_train), int(n_dev), int(n_test), offsets)
    fuite = int(a62.verifier_splits(slices["offsets_octets"]))
    if fuite != 0:
        raise RefusLatence("FUITE_SPLIT", str(fuite))
    info_corpus = {
        "chemin": _relatif(corpus_chemin),
        "octets_fichier": len(corpus),
        "sha256": sha256_fichier(corpus_chemin),
        "slices": {
            "offsets_octets": slices["offsets_octets"],
            "tailles_octets": slices["tailles_octets"],
            "sha256": slices["sha256"],
            "fuite_octets": fuite,
        },
    }
    tr = a62.collecter(modele, slices["region"]["train"], int(seq))
    dv = a62.collecter(modele, slices["region"]["dev"], int(seq))
    donnees = {
        "Htr": tr["H"], "Ltr": tr["L"], "Otr": tr["O"], "Btr": tr["B"], "Ptr": tr["P"],
        "Hdv": dv["H"], "Ldv": dv["L"], "Odv": dv["O"], "Bdv": dv["B"], "Pdv": dv["P"],
    }
    octets_train = {int(x) for x in np.unique(tr["B"]).tolist()}
    norme_max_train = float(np.linalg.norm(tr["H"].astype(np.float64), axis=-1).max())
    p_etat = a62.entrainer_jeu(modele, donnees, "etat", 2, int(epochs),
                               float(lr), tuple(l2_candidats), int(seed))
    pol_etat = a62.PolitiqueApprise("etat", p_etat["Ws"], p_etat["Bs"], int(seq),
                                    modele.ne, modele.d_model, octets_train,
                                    norme_max_train)
    info_politique = {
        "type_features": "etat", "k": 1, "epochs": int(epochs), "lr": float(lr),
        "l2_candidats": [float(x) for x in l2_candidats],
        "l2_choisie": p_etat["l2"], "score_dev": p_etat["score_dev"],
        "graine": int(seed), "entraine_sur": "train 0..2048 (dev pour L2), test jamais lu",
    }
    return pol_etat, slices["region"]["test"], info_corpus, info_politique


def construire_regimes(modele: a62.ModeleDRVM,
                       pol_etat: a62.PolitiqueApprise) -> list[dict[str, Any]]:
    def _regime(nom: str, description: str, m: a62.ModeleDRVM,
                politique: Any, k: int, fx: dict[str, Any],
                stats_quant: dict[str, Any] | None = None,
                attendue: float | None = None,
                controle: bool = False) -> dict[str, Any]:
        return {
            "nom": nom, "description": description, "modele": m,
            "politique": politique, "k": int(k),
            "flux_octets_par_jeton": int(fx["octets_experts_par_jeton"]),
            "flux_detail": resume_flux(fx), "quantification": stats_quant,
            "ppl_attendue": attendue, "controle_negatif": bool(controle),
        }

    fx_f32_1 = q.flux_quantifie(modele, "f32", 1)
    fx_f32_2 = q.flux_quantifie(modele, "f32", 2)
    fx_dense = q.flux_quantifie(modele, "f32", modele.ne)
    pol1 = a62.politique_apprise(pol_etat, 1)
    regimes: list[dict[str, Any]] = []
    regimes.append(_regime(
        "f32_appris_top1", "référence f32, politique apprise top-1 k=1",
        modele, pol1, 1, fx_f32_1, attendue=PPL_REF_ATTENDUE))
    regimes.append(_regime(
        "f32_oracle_top2", "routeur existant top-2 f32 (oracle), k=2",
        modele, a62.politique_oracle(2), 2, fx_f32_2,
        attendue=PPL_TOP2_ORACLE_ATTENDUE))
    regimes.append(_regime(
        "dense_f32", "dense f32 (tous les experts), k=ne",
        modele, a62.politique_dense(modele.ne), modele.ne, fx_dense))
    m_int4, st_int4 = f6.quantifier_modele_groupes(modele, 4, 32)
    fx_int4 = f6.flux_groupe(modele, 4, 32, 1)
    regimes.append(_regime(
        "int4_g32_appris_top1", "experts int4 groupé G=32, politique apprise top-1",
        m_int4, pol1, 1, fx_int4, st_int4, attendue=32.4768))
    m_int8, st_int8 = q.quantifier_modele(modele, "int8_par_tenseur")
    fx_int8 = q.flux_quantifie(modele, "int8_par_tenseur", 1)
    regimes.append(_regime(
        "int8_par_tenseur_appris_top1", "experts int8 échelle par tenseur, politique apprise top-1",
        m_int8, pol1, 1, fx_int8, st_int8, attendue=32.0441))
    m_rand, st_rand = q.degrader_poids_aleatoires(modele)
    regimes.append(_regime(
        REGIME_CONTROLE, "contrôle négatif : poids d'experts aléatoires, politique apprise top-1",
        m_rand, pol1, 1, fx_f32_1, st_rand, attendue=62.6681, controle=True))
    return regimes


def mesurer_regime(regime: dict[str, Any], region_test: bytes, seq: int,
                   chaudes: int = CHAUDES_DEFAUT,
                   repetitions: int = REPETITIONS_DEFAUT) -> dict[str, Any]:
    if int(chaudes) < 0 or int(repetitions) < 1:
        raise RefusLatence("PROTOCOLE_INVALIDE", f"{chaudes}/{repetitions}")
    if len(region_test) < seq or len(region_test) % seq != 0:
        raise RefusLatence("REGION_INVALIDE", f"{len(region_test)}/{seq}")
    modele = regime["modele"]
    politique = regime["politique"]
    ppl_chauffe: list[Any] = []
    for _ in range(int(chaudes)):
        r = a62.eval_perplexite(modele, region_test, int(seq), politique)
        ppl_chauffe.append(r["perplexite"])
    durees: list[float] = []
    passages: list[dict[str, Any]] = []
    for _ in range(int(repetitions)):
        debut = time.perf_counter()
        res = a62.eval_perplexite(modele, region_test, int(seq), politique)
        duree = time.perf_counter() - debut
        durees.append(float(duree))
        passages.append(res)
    ppls = [p["perplexite"] for p in passages]
    if any(p is None for p in ppls):
        raise RefusLatence("PERPLEXITE_INDISPONIBLE", regime["nom"])
    ppl_identique = len(set(ppls)) == 1
    nll0 = passages[0]["nll"]
    nll_bit_identique = True
    ecart_nll_max: float | None = 0.0
    for p in passages[1:]:
        nll = p["nll"]
        if not isinstance(nll, np.ndarray) or nll.shape != nll0.shape:
            nll_bit_identique = False
            ecart_nll_max = None
            break
        if nll.size:
            ecart = float(np.max(np.abs(nll - nll0)))
            ecart_nll_max = max(float(ecart_nll_max or 0.0), ecart)
            if ecart != 0.0:
                nll_bit_identique = False
    ppl_brutes = [
        round(float(math.exp(float(p["nll"].mean()))), 6) if len(p["nll"]) else None
        for p in passages
    ]
    resultat = {k: v for k, v in regime.items() if k not in ("modele", "politique")}
    resultat.update({
        "perplexite_test": ppls[0],
        "perplexite_brute_moyenne_nll": ppl_brutes[0],
        "ppl_chaque_passe": ppls,
        "tokens_nll_par_passe": int(len(nll0)),
        "determinisme": {
            "ppl_identique": bool(ppl_identique),
            "nll_bit_identique": bool(nll_bit_identique),
            "ecart_nll_max": ecart_nll_max,
            "ppl_chauffe": ppl_chauffe,
            "ppl_chauffe_identique_aux_passes": bool(
                all(x == ppls[0] for x in ppl_chauffe) if ppl_chauffe else True),
        },
        "statistiques": statistiques(durees, len(region_test)),
        "mesure": {
            "chaudes": int(chaudes), "repetitions": int(repetitions),
            "jetons_traites_par_passe": int(len(region_test)),
            "fenetres_par_passe": int(len(region_test) // seq), "seq": int(seq),
            "chrono": "time.perf_counter() autour de a62.eval_perplexite (passe complète incluant log_softmax/NLL)",
        },
    })
    return resultat


def modele_intact(modele: a62.ModeleDRVM, modele_chemin: pathlib.Path,
                  device: str = "cpu") -> bool:
    recharge = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    if set(recharge.t) != set(modele.t):
        return False
    for nom, tenseur in modele.t.items():
        if not torch.equal(tenseur.detach().cpu(), recharge.t[nom].detach().cpu()):
            return False
    return True


def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
            seq: int = SEQ_DEFAUT, n_train: int = N_TRAIN, n_dev: int = N_DEV,
            n_test: int = N_TEST, offsets: tuple[int, int, int] = OFFSETS_DEFAUT,
            epochs: int = EPOCHS_DEFAUT, lr: float = LR_DEFAUT,
            l2_candidats: tuple[float, ...] = L2_CANDIDATS_DEFAUT,
            seed: int = SEED_DEFAUT, chaudes: int = CHAUDES_DEFAUT,
            repetitions: int = REPETITIONS_DEFAUT,
            device: str = "cpu") -> dict[str, Any]:
    t0 = time.perf_counter()
    if str(device) != "cpu":
        raise RefusLatence("DEVICE_NON_SUPPORTE", f"{device} (CPU uniquement)")
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    modele_chemin = pathlib.Path(modele_chemin)
    corpus_chemin = pathlib.Path(corpus_chemin)
    for chemin, code in ((modele_chemin, "MODELE_ABSENT"),
                         (corpus_chemin, "CORPUS_ABSENT")):
        if not chemin.exists():
            raise RefusLatence(code, str(chemin))
    if int(seq) < 2 or min(int(n_train), int(n_dev), int(n_test)) <= 0:
        raise RefusLatence("TAILLE_INVALIDE",
                           f"{n_train}/{n_dev}/{n_test}/{seq}")
    if int(n_train) % seq or int(n_dev) % seq or int(n_test) % seq:
        raise RefusLatence("TAILLE_NON_MULTIPLE_SEQ",
                           f"{n_train}/{n_dev}/{n_test} seq={seq}")
    sha_avant = sha256_fichier(modele_chemin)
    modele = a62.ModeleDRVM.charger(modele_chemin, device=str(device), verifier=False)
    pol_etat, region_test, info_corpus, info_pol = preparer_politique(
        modele, corpus_chemin, n_train, n_dev, n_test, offsets, seq,
        epochs, lr, l2_candidats, seed)
    if len(region_test) != int(n_test):
        raise RefusLatence("REGION_TEST_TAILLE", f"{len(region_test)} != {n_test}")
    regimes = construire_regimes(modele, pol_etat)
    resultats: dict[str, Any] = {}
    for reg in regimes:
        r = mesurer_regime(reg, region_test, seq, chaudes, repetitions)
        det = r["determinisme"]
        if not (det["ppl_identique"] and det["nll_bit_identique"]):
            raise RefusLatence("DETERMINISME_ROMPU", reg["nom"])
        resultats[reg["nom"]] = r
    ref_ppl = float(resultats["f32_appris_top1"]["perplexite_test"])
    if abs(ref_ppl - PPL_REF_ATTENDUE) >= 1e-4:
        raise RefusLatence("PPL_REFERENCE_INATTENDUE",
                           f"{ref_ppl} != {PPL_REF_ATTENDUE}")
    ppl_top2 = float(resultats["f32_oracle_top2"]["perplexite_test"])
    if abs(ppl_top2 - PPL_TOP2_ORACLE_ATTENDUE) >= 1e-3:
        raise RefusLatence("PPL_TOP2_INATTENDUE",
                           f"{ppl_top2} != {PPL_TOP2_ORACLE_ATTENDUE}")
    ppl_rand = float(resultats[REGIME_CONTROLE]["perplexite_test"])
    controle_ok = bool(ppl_rand != ref_ppl)
    if not controle_ok:
        raise RefusLatence("CONTROLE_NEGATIF_ECHOUE",
                           f"PPL aleatoire {ppl_rand} == reference {ref_ppl}")
    intact = modele_intact(modele, modele_chemin, device=str(device))
    sha_apres = sha256_fichier(modele_chemin)
    if not intact or sha_avant != sha_apres:
        raise RefusLatence("MODELE_ORIGINAL_MODIFIE",
                           f"intact={intact} sha={sha_avant}/{sha_apres}")

    flux = [resultats[n]["flux_octets_par_jeton"] for n in REGIMES_PRINCIPAUX]
    temps = [resultats[n]["statistiques"]["duree_mediane_s"]
             for n in REGIMES_PRINCIPAUX]
    corr = correlation_flux_temps(flux, temps)
    corr["regimes"] = list(REGIMES_PRINCIPAUX)
    corr["ratio_flux_max_sur_min"] = round(float(max(flux)) / float(min(flux)), 4)
    corr["ratio_temps_median_max_sur_min"] = round(
        float(max(temps)) / float(min(temps)), 4) if min(temps) > 0 else None
    question = (
        "Sur ce petit MoE CPU (test 20000..21024, seq 128, politique apprise "
        "top-1), le temps de passage réel est-il corrélé au flux d'octets "
        "d'experts par jeton (727 920 à 37 269 504 o) ?")
    attendu = (
        "Pas de corrélation causale attendue : le forward existant fait des "
        "matmuls denses f32 sur tous les experts (masquage ensuite) et les "
        "modèles quantifiés sont des copies f32 déquantifiées, sans kernel "
        "sparse/int ; temps du même ordre, corrélation faible ou non monotone "
        "dominée par le bruit. PPL identique à chaque passe ; poids aléatoires "
        "= PPL changée.")
    reponse = (
        f"Flux ×{corr['ratio_flux_max_sur_min']} entre dense f32 et int4 G=32 ; "
        f"temps médian ×{corr['ratio_temps_median_max_sur_min']} ; "
        f"Pearson={corr['pearson']} ; Spearman={corr['spearman']} "
        f"(n=5, descriptif)")
    date_iso = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    ppl_refs = {}
    for nom, res in resultats.items():
        att = res.get("ppl_attendue")
        if att is not None:
            ppl_refs[nom] = {
                "attendue": att, "mesuree": res["perplexite_test"],
                "ecart": round(float(res["perplexite_test"]) - float(att), 4),
            }
    donnees: dict[str, Any] = {
        "schema": SCHEMA, "version": VERSION, "date": date_iso, "ligne": "A6.2",
        "titre": "A6.2 — latence réelle des régimes de flux (f32/top-2/dense/int4 G=32/int8)",
        "preregistrage": {
            "avant_execution": True,
            "fichier": "reports/rapport-a6.2-latence.md",
            "question": question, "attendu": attendu,
            "seuil_cache": None, "nature": "descriptif, sans seuil de corrélation fixé",
        },
        "dispositif": {
            "modele": {
                "chemin": _relatif(modele_chemin),
                "octets_fichier": modele_chemin.stat().st_size,
                "sha256_avant": sha_avant, "sha256_apres": sha_apres,
                "n_blocks": int(modele.nb), "n_experts": int(modele.ne),
                "top_k_oracle": int(modele.k_oracle), "d_model": int(modele.d_model),
                "expert_hidden": int(modele.expert_hidden),
            },
            "corpus": info_corpus,
            "politique": info_pol,
            "protocole": {
                "chronometre": "time.perf_counter() autour de a62_routage_appris.eval_perplexite sur region test (passe complète incluant log_softmax/NLL)",
                "hors_chronometre": ["chargement modele", "collecte train/dev",
                                     "entrainement politique", "quantification/copie",
                                     "verifications"],
                "chaudes": int(chaudes), "repetitions": int(repetitions),
                "threads_torch": int(torch.get_num_threads()), "device": str(device),
                "seq": int(seq), "n_fenetres": int(len(region_test) // seq),
                "jetons_traites_par_passe": int(len(region_test)),
                "jetons_nll_par_passe": int(resultats["f32_appris_top1"]["tokens_nll_par_passe"]),
                "base_ms_par_jeton": "durée / 1024 positions traitées (8 fenêtres × 128), NLL sur 1016 cibles",
            },
        },
        "resultats": resultats,
        "question_flux_temps": {
            "question": question, "attendu_preregistre": attendu,
            "correlation": corr, "reponse_descriptive": reponse,
        },
        "controles": {
            "determinisme_ppl_chaque_regime": bool(all(
                r["determinisme"]["ppl_identique"] and r["determinisme"]["nll_bit_identique"]
                for r in resultats.values())),
            "ppl_vs_references": ppl_refs,
            "controle_negatif": {
                "regime": REGIME_CONTROLE,
                "ppl_reference_f32_top1": ref_ppl,
                "ppl_poids_aleatoires": ppl_rand,
                "ppl_changee": controle_ok,
                "ecart_abs_ppl": round(ppl_rand - ref_ppl, 4),
                "ecart_rel_ppl": round((ppl_rand - ref_ppl) / ref_ppl, 6),
                "latence_mediane_reference_s": resultats["f32_appris_top1"]["statistiques"]["duree_mediane_s"],
                "latence_mediane_controle_s": resultats[REGIME_CONTROLE]["statistiques"]["duree_mediane_s"],
                "critere": "PPL changee (poids aleatoires) ; pas seulement la latence",
            },
            "modele_original_intact": bool(intact),
            "sha256_modele_avant_apres_identique": bool(sha_avant == sha_apres),
            "json_strict_sans_nan": True,
        },
        "limites": [
            "petit modèle 11,8 M, 6 blocs, 8 experts, 1 corpus, 1 split, 1 graine, 1 024 jetons de test",
            "CPU uniquement (1 thread torch), overhead Python/torch dans la passe",
            "le chronomètre englobe a62.eval_perplexite (forward + log_softmax/NLL)",
            "pas de kernel matériel sparse/int4/int8, aucun accès mémoire réel au format quantifié",
            "non transposable au 30B (taille, bande passante, batch, kernels)",
        ],
        "prochaine_action": "concevoir un chemin d'exécution sparse/kernel quantifié (ou mesurer le coût réel d'accès aux échelles et sorties d'experts) avant toute extrapolation au 30B",
        "duree_mesure_s": round(time.perf_counter() - t0, 3),
        "fichiers": {
            "outil": "tools/a62_latence.py",
            "tests": "tools/tests/test_a62_latence.py",
            "rapport": "reports/rapport-a6.2-latence.md",
            "json": "reports/a62-latence.json",
            "travail": "work/a62-latence/",
        },
    }
    _ = json_strict(donnees)
    return donnees


def _resume_texte(r: dict[str, Any]) -> str:
    p = r["dispositif"]["protocole"]
    lignes = [
        f"A6.2 latence — {r['dispositif']['modele']['chemin']} · test "
        f"{r['dispositif']['corpus']['slices']['offsets_octets']['test']} · "
        f"seq {p['seq']} · {p['chaudes']} chaudes + {p['repetitions']} passes",
        "régime                       flux o/j   durée méd s  ms/jeton  jetons/s  écart-type s  étendue s  PPL",
    ]
    for nom, res in r["resultats"].items():
        st = res["statistiques"]
        lignes.append(
            f"{nom:<28s} {res['flux_octets_par_jeton']:>9d} "
            f"{st['duree_mediane_s']:>12.4f} {st['ms_par_jeton_median']:>9.4f} "
            f"{st['jetons_par_s_moyen']:>9.1f} {st['ecart_type_s']:>13.4f} "
            f"{st['etendue_s']:>10.4f} {res['perplexite_test']:>8.4f}")
    c = r["question_flux_temps"]["correlation"]
    lignes.append(
        f"corrélation descriptive n={c['n']} : Pearson={c['pearson']} · "
        f"Spearman={c['spearman']} · flux ×{c['ratio_flux_max_sur_min']} · "
        f"temps médian ×{c['ratio_temps_median_max_sur_min']}")
    neg = r["controles"]["controle_negatif"]
    lignes.append(
        f"contrôle négatif : {neg['regime']} PPL {neg['ppl_poids_aleatoires']} vs "
        f"{neg['ppl_reference_f32_top1']} (changée={neg['ppl_changee']}) · "
        f"déterminisme tous régimes={r['controles']['determinisme_ppl_chaque_regime']}")
    return "\n".join(lignes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — banc de latence réelle (CPU) des régimes de flux")
    ap.add_argument("--mesure", action="store_true", help="exécute le banc et écrit le JSON")
    ap.add_argument("--json", type=pathlib.Path, default=JSON_DEFAUT)
    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
    ap.add_argument("--corpus", type=pathlib.Path, default=CORPUS_DEFAUT)
    ap.add_argument("--seq", type=int, default=SEQ_DEFAUT)
    ap.add_argument("--n-test", type=int, default=N_TEST)
    ap.add_argument("--chaudes", type=int, default=CHAUDES_DEFAUT)
    ap.add_argument("--repetitions", type=int, default=REPETITIONS_DEFAUT)
    ap.add_argument("--device", default="cpu")
    args = ap.parse_args(argv)
    if not args.mesure:
        ap.print_help()
        return 0
    try:
        r = mesurer(modele_chemin=args.modele, corpus_chemin=args.corpus,
                    seq=args.seq, n_test=args.n_test, chaudes=args.chaudes,
                    repetitions=args.repetitions, device=args.device)
    except RefusLatence as e:
        print(f"REFUS {e.code} : {e.message}", file=sys.stderr)
        return 2
    chemin = pathlib.Path(args.json)
    texte = ecrire_json_strict(chemin, r)
    print(_resume_texte(r))
    print(f"JSON strict écrit : {_relatif(chemin)} ({len(texte)} o)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
