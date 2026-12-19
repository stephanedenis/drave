#!/usr/bin/env python3
"""a62_politique_quantifiee.py — A6.2 : politique apprise réentraînée sur int4 G=32.

Suite A6.2 de la calibration int4 G=32 (`reports/rapport-a6.2-int4-calibration.md`) :
la politique apprise top-1 k=1 y était entraînée sur le modèle f32 puis appliquée aux
modèles quantifiés. On teste ici le réentraînement de cette politique sur le modèle
quantifié lui-même (features d'état du modèle quantifié, routage oracle du modèle
quantifié, sélection L2 sur dev), pour les trois formats int4 G=32 :

  * naif (cible principale, identique à a62_flux_int6) ;
  * clipping_mse (grille alpha, MSE par groupe, a62_int4_calibration) ;
  * asymetrique_sans_zero (niveaux -8..7, a62_int4_calibration).

Pour chaque corpus EN/FR et chaque format, on mesure la PPL test en boucle fermée :
  - politique f32 (références publiées : f32 32,2952/3,9254 ; naïf 32,4768/3,9899 ;
    clipping 31,8228/4,0371 ; asymétrique 32,6215/3,9698) ;
  - politique réentraînée sur le modèle quantifié du même format.
Contrôles : alpha=1/naïf reproduit 32,4768/3,9899 ; flux constant 727 920 o/jeton ;
déterminisme 2 passes (quantification, politique, évaluation) ; poids aléatoires
chutent ; SHA modèle intact ; JSON strict ; refus nommés.

Pré-enregistrement : work/a62-politique-q/preregistrement.md (écrit avant mesure).
Aucun fichier existant n'est modifié, aucun commit.

Usage :
  ~/gpu-env/bin/python tools/a62_politique_quantifiee.py --mesure \\
      --json reports/a6.2-politique-quantifiee.json
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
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
import tools.a62_int4_calibration as cal  # noqa: E402

SCHEMA = "drave.a6.2-politique-quantifiee"
VERSION = 1
LIGNE = "A6.2"
BITS = 4
GROUPE = 32
ALPHAS = cal.ALPHAS
METHODES = cal.METHODES
METHODE_PRINCIPALE = "naif"
MODELE_DEFAUT = a62.MODELE_DEFAUT
CORPUS_EN = RACINE / "data/corpus_en_val.txt"
CORPUS_FR = RACINE / "data/corpus_fr_val.txt"
JSON_DEFAUT = RACINE / "reports/a6.2-politique-quantifiee.json"
DOSSIER_TRAVAIL = RACINE / "work/a62-politique-q"
PREREGISTREMENT = DOSSIER_TRAVAIL / "preregistrement.md"
SCRIPT_REF = RACINE / "tools/a62_flux_int6.py"
SHA_MODELE_ATTENDU = "4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880"
REFS_F32 = {"en": 32.2952, "fr": 3.9254}
REFS_NAIF = {"en": 32.4768, "fr": 3.9899}
REFS_CAL = {
    "clipping_mse": {"en": 31.8228, "fr": 4.0371},
    "asymetrique_sans_zero": {"en": 32.6215, "fr": 3.9698},
}
FLUX_ATTENDU = 727_920
TOL_REF = 1e-4
SEUIL_RAND = 1.01

RefusQuant = cal.RefusQuant


def _sha256(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def _rel(p: pathlib.Path) -> str:
    pp = pathlib.Path(p)
    try:
        return str(pp.resolve().relative_to(RACINE.resolve()))
    except Exception:
        return str(pp)


def _nom_corpus(chemin: pathlib.Path) -> str:
    nom = pathlib.Path(chemin).name
    if nom == CORPUS_FR.name or "_fr_" in nom or nom.endswith("_fr.txt"):
        return "fr"
    return "en"


def _valider_methodes(methodes: Any) -> tuple[str, ...]:
    if not isinstance(methodes, (tuple, list)) or not methodes:
        raise RefusQuant("METHODES_INVALIDES", str(methodes))
    vals = tuple(cal.valider_methode(m) for m in methodes)
    if len(set(vals)) != len(vals):
        raise RefusQuant("METHODES_INVALIDES", "doublon")
    return vals


def _max_ecart_modele(m1: a62.ModeleDRVM, m2: a62.ModeleDRVM,
                      modele: a62.ModeleDRVM) -> float:
    ecart = 0.0
    for noms in q.tenseurs_experts_par_bloc(modele):
        for nom in noms:
            d = (m1.t[nom] - m2.t[nom]).abs()
            ecart = max(ecart, float(d.max().item()) if d.numel() else 0.0)
    return ecart


def _ecart_politiques(p1: dict[str, Any], p2: dict[str, Any]) -> tuple[float, float]:
    ew = 0.0
    for w1, w2 in zip(p1["Ws"], p2["Ws"]):
        ew = max(ew, float((w1 - w2).abs().max().item()))
    eb = 0.0
    for b1, b2 in zip(p1["Bs"], p2["Bs"]):
        eb = max(eb, float((b1 - b2).abs().max().item()))
    return ew, eb


def _collecter_splits(modele: a62.ModeleDRVM, slices: dict[str, Any],
                      seq: int) -> tuple[dict[str, Any], dict[str, Any]]:
    tr = a62.collecter(modele, slices["region"]["train"], seq)
    dv = a62.collecter(modele, slices["region"]["dev"], seq)
    te = a62.collecter(modele, slices["region"]["test"], seq)
    donnees = {
        "Htr": tr["H"], "Ltr": tr["L"], "Otr": tr["O"], "Btr": tr["B"], "Ptr": tr["P"],
        "Hdv": dv["H"], "Ldv": dv["L"], "Odv": dv["O"], "Bdv": dv["B"], "Pdv": dv["P"],
        "Hte": te["H"], "Lte": te["L"], "Ote": te["O"], "Bte": te["B"], "Pte": te["P"],
    }
    meta = {
        "octets_train": {int(x) for x in np.unique(tr["B"]).tolist()},
        "norme_max_train": float(np.linalg.norm(tr["H"].astype(np.float64), axis=-1).max()),
    }
    return donnees, meta


def _entrainer(modele: a62.ModeleDRVM, donnees: dict[str, Any], meta: dict[str, Any],
               seq: int, epochs: int, lr: float,
               l2_candidats: tuple[float, ...], seed: int
               ) -> tuple[a62.PolitiqueApprise, dict[str, Any]]:
    p = a62.entrainer_jeu(modele, donnees, "etat", 2, epochs, lr, l2_candidats, seed)
    if p["l2"] is None:
        raise RefusQuant("ENTRAINEMENT_ECHOUE", "aucun l2 retenu")
    pol = a62.PolitiqueApprise("etat", p["Ws"], p["Bs"], seq, modele.ne,
                               modele.d_model, meta["octets_train"],
                               meta["norme_max_train"])
    return pol, p


def _evaluer(modele: a62.ModeleDRVM, slices: dict[str, Any], seq: int,
             pol: a62.PolitiqueApprise) -> dict[str, Any]:
    return a62.eval_perplexite(modele, slices["region"]["test"], seq,
                               a62.politique_apprise(pol, 1))


def _fidelite(modele: a62.ModeleDRVM, donnees: dict[str, Any],
              pol: a62.PolitiqueApprise) -> dict[str, Any]:
    dt = {"H": donnees["Hte"], "O": donnees["Ote"], "P": donnees["Pte"]}
    return f6._fidelite_apprise_test(modele, dt, pol, 1)


def _info_politique(p: dict[str, Any], meta: dict[str, Any], fid: dict[str, Any],
                    l2_candidats: tuple[float, ...], epochs: int, lr: float,
                    seed: int) -> dict[str, Any]:
    return {
        "type_features": "etat",
        "selection": "top-1 appris (k=1)",
        "l2_candidats": [float(x) for x in l2_candidats],
        "l2_choisi": float(p["l2"]),
        "score_dev": p["score_dev"],
        "epochs": int(epochs),
        "lr": float(lr),
        "seed": int(seed),
        "norme_max_train": round(float(meta["norme_max_train"]), 6),
        "fidelite_apprise_test": fid,
    }


def _resultat(cle: str, r: dict[str, Any], nll_ref: np.ndarray, ref_ppl: float,
              flux: int, *, description: str, modele_base: str,
              politique_source: str, bits_par_parametre: int, G: int | None,
              int4: bool, n_boot: int, seed: int) -> dict[str, Any]:
    ppl = r["perplexite"]
    delta = f6._ic_delta(r["nll"], nll_ref, cle, n_boot, seed)
    ecart_rel = (round((float(ppl) - ref_ppl) / ref_ppl, 6)
                 if ppl is not None and ref_ppl > 0 else None)
    return {
        "description": description,
        "modele_base": modele_base,
        "politique_source": politique_source,
        "bits_par_parametre": int(bits_par_parametre),
        "G": G,
        "mode_politique": "appris",
        "k_experts_par_jeton_par_bloc": 1,
        "experts_par_jeton_total": 6,
        "octets_experts_par_jeton": int(flux),
        "flux_constant_attendu": int(FLUX_ATTENDU) if int4 else None,
        "flux_constant_ok": bool(flux == FLUX_ATTENDU) if int4 else None,
        "perplexite_test": ppl,
        "nll_moyen_test": r["nll_moyen"],
        "tokens_test": int(r["tokens"]),
        "ecart_relatif_ppl_vs_f32": ecart_rel,
        "delta_nll_vs_f32": delta,
        "reference_f32_du_run": ref_ppl,
    }


def _controle_determinisme(modele: a62.ModeleDRVM, mq: a62.ModeleDRVM,
                           stats_q: dict[str, Any], methode: str, slices: dict[str, Any],
                           donnees: dict[str, Any], meta: dict[str, Any], r1: dict[str, Any],
                           pol1: a62.PolitiqueApprise, p1: dict[str, Any], *,
                           seq: int, epochs: int, lr: float,
                           l2_candidats: tuple[float, ...], seed: int) -> dict[str, Any]:
    mq2, st2 = cal.quantifier_modele_calibre(modele, methode, BITS, GROUPE, ALPHAS)
    ecart_q = _max_ecart_modele(mq, mq2, modele)
    stats_id = bool(stats_q == st2)
    pol2, p2 = _entrainer(mq, donnees, meta, seq, epochs, lr, l2_candidats, seed)
    ew, eb = _ecart_politiques(p1, p2)
    r1b = _evaluer(mq, slices, seq, pol1)
    r2 = _evaluer(mq, slices, seq, pol2)
    e_eval = abs(float(r1["perplexite"]) - float(r1b["perplexite"]))
    e_pol = abs(float(r1["perplexite"]) - float(r2["perplexite"]))
    det = bool(ecart_q == 0.0 and stats_id and ew == 0.0 and eb == 0.0
               and p1["l2"] == p2["l2"] and p1["score_dev"] == p2["score_dev"]
               and e_eval == 0.0 and e_pol == 0.0)
    return {
        "quantification": {
            "ecart_max_tenseurs_2_passes": float(ecart_q),
            "stats_identiques_2_passes": stats_id,
            "echelles_identiques_2_passes": stats_id,
        },
        "politique_reentrainee": {
            "ecart_max_Ws_2_passes": float(ew),
            "ecart_max_Bs_2_passes": float(eb),
            "l2_choisi_passe1": p1["l2"],
            "l2_choisi_passe2": p2["l2"],
            "l2_identique": bool(p1["l2"] == p2["l2"]),
            "score_dev_passe1": p1["score_dev"],
            "score_dev_passe2": p2["score_dev"],
        },
        "evaluation": {
            "ppl_passe1": r1["perplexite"],
            "ppl_passe2_meme_politique": r1b["perplexite"],
            "ppl_passe2_politique_reentrainee": r2["perplexite"],
            "ecart_ppl_meme_politique": round(float(e_eval), 8),
            "ecart_ppl_politique_reentrainee": round(float(e_pol), 8),
        },
        "deterministe": det,
    }


def _mesurer_corpus(modele: a62.ModeleDRVM, corpus_chemin: pathlib.Path,
                    n_train: int, n_dev: int, n_test: int, seq: int, epochs: int,
                    lr: float, l2_candidats: tuple[float, ...],
                    offsets: tuple[int, int, int], seed: int, n_boot: int,
                    methodes: tuple[str, ...]) -> dict[str, Any]:
    t0 = time.perf_counter()
    nom = _nom_corpus(corpus_chemin)
    if not pathlib.Path(corpus_chemin).exists():
        raise RefusQuant("CORPUS_ABSENT", str(corpus_chemin))
    if n_train <= 0 or n_dev <= 0 or n_test <= 0 or seq < 2:
        raise RefusQuant("TAILLE_INVALIDE", f"{n_train}/{n_dev}/{n_test}/{seq}")
    if n_train % seq or n_dev % seq or n_test % seq:
        raise RefusQuant("TAILLE_NON_MULTIPLE_SEQ", f"{n_train}/{n_dev}/{n_test} seq={seq}")
    if not l2_candidats:
        raise RefusQuant("L2_INVALIDE", "liste vide")
    corpus = pathlib.Path(corpus_chemin).read_bytes()
    slices = a62.decouper_slices(corpus, n_train, n_dev, n_test, offsets)
    fuite = a62.verifier_splits(slices["offsets_octets"])
    if fuite != 0:
        raise RefusQuant("FUITE_SPLIT", str(fuite))

    flux_top1 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 1))
    flux_top2 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 2))
    flux_dense = int(a62.flux_par_jeton(modele.octets_experts_bloc, modele.ne))
    flux_info = f6.flux_groupe(modele, BITS, GROUPE, 1, flux_top2, flux_dense)
    flux = int(flux_info["octets_experts_par_jeton"])

    d_f32, meta_f32 = _collecter_splits(modele, slices, seq)
    pol_f32, p_f32 = _entrainer(modele, d_f32, meta_f32, seq, epochs, lr,
                                l2_candidats, seed)
    r_f32 = _evaluer(modele, slices, seq, pol_f32)
    fid_f32 = _fidelite(modele, d_f32, pol_f32)
    ref_ppl = float(r_f32["perplexite"])
    nll_ref = r_f32["nll"]
    resultats: dict[str, Any] = {}
    resultats["f32_pol_f32"] = _resultat(
        "f32_pol_f32", r_f32, nll_ref, ref_ppl, flux_top1,
        description="référence f32, politique apprise f32 top-1 k=1",
        modele_base="f32", politique_source="f32", bits_par_parametre=32, G=None,
        int4=False, n_boot=n_boot, seed=seed)

    modeles_q: dict[str, a62.ModeleDRVM] = {}
    stats_q: dict[str, Any] = {}
    for meth in methodes:
        mq, stq = cal.quantifier_modele_calibre(modele, meth, BITS, GROUPE, ALPHAS)
        modeles_q[meth], stats_q[meth] = mq, stq
        rq = _evaluer(mq, slices, seq, pol_f32)
        resultats[f"{meth}_pol_f32"] = _resultat(
            f"{meth}_pol_f32", rq, nll_ref, ref_ppl, flux,
            description=f"{meth} int4 G=32, politique apprise f32 top-1 k=1",
            modele_base=meth, politique_source="f32", bits_par_parametre=BITS,
            G=GROUPE, int4=True, n_boot=n_boot, seed=seed)

    # Contrôle alpha=1 : clipping_mse restreint à alpha=1.0, PPL vs naïf.
    m_a1, st_a1 = cal.quantifier_modele_calibre(modele, "clipping_mse", BITS, GROUPE,
                                                (1.0,))
    ecart_a1 = _max_ecart_modele(modeles_q["naif"], m_a1, modele)
    r_a1 = _evaluer(m_a1, slices, seq, pol_f32)
    resultats["alpha1_pol_f32"] = _resultat(
        "alpha1_pol_f32", r_a1, nll_ref, ref_ppl, flux,
        description="contrôle alpha=1 (clipping_mse ALPHAS=(1.0,)), politique f32",
        modele_base="clipping_mse_alpha1", politique_source="f32",
        bits_par_parametre=BITS, G=GROUPE, int4=True, n_boot=n_boot, seed=seed)

    politiques_q: dict[str, Any] = {}
    determinisme: dict[str, Any] = {}
    for meth in methodes:
        mq = modeles_q[meth]
        dq, metaq = _collecter_splits(mq, slices, seq)
        pol1, p1 = _entrainer(mq, dq, metaq, seq, epochs, lr, l2_candidats, seed)
        r1 = _evaluer(mq, slices, seq, pol1)
        fid1 = _fidelite(mq, dq, pol1)
        resultats[f"{meth}_pol_quant"] = _resultat(
            f"{meth}_pol_quant", r1, nll_ref, ref_ppl, flux,
            description=(f"{meth} int4 G=32, politique RÉENTRAÎNÉE sur ce modèle "
                         f"quantifié, top-1 k=1"),
            modele_base=meth, politique_source=f"quant:{meth}",
            bits_par_parametre=BITS, G=GROUPE, int4=True, n_boot=n_boot, seed=seed)
        politiques_q[meth] = _info_politique(p1, metaq, fid1, l2_candidats,
                                             epochs, lr, seed)
        det = _controle_determinisme(
            modele, mq, stats_q[meth], meth, slices, dq, metaq, r1, pol1, p1,
            seq=seq, epochs=epochs, lr=lr, l2_candidats=l2_candidats, seed=seed)
        det["l2_choisi"] = p1["l2"]
        det["ppl_reference_passe1"] = r1["perplexite"]
        determinisme[meth] = det

    # Contrôle naïf identique à a62_flux_int6.
    m_f6, st_f6 = f6.quantifier_modele_groupes(modele, BITS, GROUPE)
    ecart_naif = _max_ecart_modele(modeles_q["naif"], m_f6, modele)
    controle_naif = {
        "ecart_max_vs_a62_flux_int6": float(ecart_naif),
        "identique_a_a62_flux_int6": bool(ecart_naif == 0.0),
        "n_echelles_a62_flux_int6": int(st_f6["n_echelles"]),
    }

    # Contrôle négatif : poids d'experts aléatoires (même graine que A6.2).
    m_rand, stats_rand = q.degrader_poids_aleatoires(modele, seed=424242)
    r_rand_f32 = _evaluer(m_rand, slices, seq, pol_f32)
    d_rand, meta_rand = _collecter_splits(m_rand, slices, seq)
    pol_rand, p_rand = _entrainer(m_rand, d_rand, meta_rand, seq, epochs, lr,
                                  l2_candidats, seed)
    r_rand_quant = _evaluer(m_rand, slices, seq, pol_rand)
    resultats["poids_aleatoires_pol_f32"] = _resultat(
        "poids_aleatoires_pol_f32", r_rand_f32, nll_ref, ref_ppl, flux_top1,
        description="contrôle négatif : poids d'experts aléatoires, politique f32",
        modele_base="poids_aleatoires", politique_source="f32",
        bits_par_parametre=32, G=None, int4=False, n_boot=n_boot, seed=seed)
    resultats["poids_aleatoires_pol_quant"] = _resultat(
        "poids_aleatoires_pol_quant", r_rand_quant, nll_ref, ref_ppl, flux_top1,
        description=("contrôle négatif renforcé : poids d'experts aléatoires, "
                     "politique réentraînée sur ce modèle corrompu"),
        modele_base="poids_aleatoires", politique_source="poids_aleatoires",
        bits_par_parametre=32, G=None, int4=False, n_boot=n_boot, seed=seed)
    seuil_rand = round(ref_ppl * SEUIL_RAND, 6)
    chute_f32 = bool(r_rand_f32["perplexite"] is not None
                     and float(r_rand_f32["perplexite"]) > seuil_rand)
    chute_quant = bool(r_rand_quant["perplexite"] is not None
                       and float(r_rand_quant["perplexite"]) > seuil_rand)
    poids_aleatoires = {
        "perplexite_pol_f32": r_rand_f32["perplexite"],
        "perplexite_pol_reentrainee": r_rand_quant["perplexite"],
        "seuil_chute": seuil_rand,
        "critere": f"PPL_poids_aleatoires > {seuil_rand} (1,01 × PPL f32 {ref_ppl})",
        "chute_pol_f32": chute_f32,
        "chute_pol_reentrainee": chute_quant,
        "chute_confirmee": bool(chute_f32 and chute_quant),
        "stats": stats_rand,
    }

    reduit = bool(n_train != 2048 or n_dev != 512 or n_test != 1024
                  or seq != 128 or epochs != 250)
    att_f32 = REFS_F32.get(nom)
    att_naif = REFS_NAIF.get(nom)
    f32_ok = (bool(att_f32 is not None
                   and abs(ref_ppl - float(att_f32)) < TOL_REF))
    refs = {
        "f32_pol_f32": {
            "attendu": att_f32,
            "mesure": ref_ppl,
            "reproduit": f32_ok if att_f32 is not None else None,
        }
    }
    for meth in methodes:
        att = att_naif if meth == "naif" else REFS_CAL[meth].get(nom)
        mes = resultats[f"{meth}_pol_f32"]["perplexite_test"]
        refs[f"{meth}_pol_f32"] = {
            "attendu": att,
            "mesure": mes,
            "reproduit": (bool(abs(float(mes) - float(att)) < TOL_REF)
                          if att is not None and mes is not None else None),
        }
    naif_mes = resultats["naif_pol_f32"]["perplexite_test"]
    alpha1 = {
        "methode": "clipping_mse ALPHAS=(1.0,)",
        "ecart_max_tenseurs_vs_naif": float(ecart_a1),
        "identique_bit_a_bit_vs_naif": bool(ecart_a1 == 0.0),
        "n_echelles": int(st_a1["n_echelles"]),
        "ppl_mesuree": r_a1["perplexite"],
        "ppl_naif_attendu": att_naif,
        "ppl_naif_mesure": naif_mes,
        "ppl_reproduite": (bool(att_naif is not None and naif_mes is not None
                                and r_a1["perplexite"] is not None
                                and abs(float(r_a1["perplexite"]) - float(att_naif)) < TOL_REF
                                and abs(float(naif_mes) - float(att_naif)) < TOL_REF)),
        "note": ("contrôle PPL : alpha=1 et naïf reproduisent la référence ; "
                 "l'égalité bit-à-bit des tenseurs dépend de l'ordre des opérations "
                 "flottantes (alpha/qmax vs max_abs/qmax)"),
    }
    flux_constant = {
        "attendu": int(FLUX_ATTENDU),
        "mesure": int(flux),
        "ok": bool(flux == FLUX_ATTENDU),
        "formule": flux_info.get("formule"),
        "octets_donnees_par_jeton": int(flux_info["octets_donnees_par_jeton"]),
        "octets_echelles_par_jeton": int(flux_info["octets_echelles_par_jeton"]),
        "reference_top1_f32_par_jeton": int(flux_top1),
        "reference_top2_f32_par_jeton": int(flux_top2),
        "reference_dense_f32_par_jeton": int(flux_dense),
    }
    controles = {
        "split": {
            "offsets_octets": slices["offsets_octets"],
            "tailles_octets": slices["tailles_octets"],
            "fuite_octets": int(fuite),
            "sha256": slices["sha256"],
        },
        "reference_f32": {
            "ppl_f32_attendue": att_f32,
            "ppl_f32_mesuree": ref_ppl,
            "f32_reproduite": f32_ok,
            "ppl_naif_attendu": att_naif,
            "ppl_naif_mesuree": naif_mes,
            "naif_reproduit": bool(refs["naif_pol_f32"]["reproduit"]),
            "references_formats": refs,
            "calcule_sur_taille_reduite": reduit,
        },
        "alpha1_naif": alpha1,
        "determinisme": determinisme,
        "deterministe": bool(all(v["deterministe"] for v in determinisme.values())),
        "poids_aleatoires": poids_aleatoires,
        "naif_identique_a_a62_flux_int6": controle_naif,
        "flux_constant": flux_constant,
    }
    return {
        "corpus": {
            "nom": nom,
            "chemin": str(pathlib.Path(corpus_chemin)),
            "octets_fichier": int(len(corpus)),
            "seq": int(seq),
            "n_train_jetons": int(n_train),
            "n_dev_jetons": int(n_dev),
            "n_test_jetons": int(n_test),
            "offsets_octets": slices["offsets_octets"],
            "tailles_octets": slices["tailles_octets"],
            "fuite_octets": int(fuite),
            "sha256": slices["sha256"],
        },
        "politique_f32": _info_politique(p_f32, meta_f32, fid_f32, l2_candidats,
                                         epochs, lr, seed),
        "politiques_reentrainees": politiques_q,
        "flux_f32": {
            "flux_top1_par_jeton": int(flux_top1),
            "flux_top2_par_jeton": int(flux_top2),
            "flux_dense_par_jeton": int(flux_dense),
        },
        "resultats": resultats,
        "stats_quantifications": stats_q,
        "controles": controles,
        "duree_mesure_s": round(float(time.perf_counter() - t0), 3),
    }


def _construire_verdict(resultats_corpus: dict[str, Any], complet: bool,
                        methodes: tuple[str, ...]) -> dict[str, Any]:
    seuils = {"EN_max": REFS_NAIF["en"], "FR_max": REFS_NAIF["fr"]}
    synthese: dict[str, Any] = {}
    for meth in methodes:
        cle = f"{meth}_pol_quant"
        en = resultats_corpus.get("en", {}).get("resultats", {}).get(cle, {}).get(
            "perplexite_test")
        fr = resultats_corpus.get("fr", {}).get("resultats", {}).get(cle, {}).get(
            "perplexite_test")
        en_ok = bool(en is not None and float(en) <= seuils["EN_max"])
        fr_ok = bool(fr is not None and float(fr) <= seuils["FR_max"])
        manques = []
        if en is None:
            manques.append("en_absent")
        elif not en_ok:
            manques.append(f"en>{seuils['EN_max']}")
        if fr is None:
            manques.append("fr_absent")
        elif not fr_ok:
            manques.append(f"fr>{seuils['FR_max']}")
        naif_en = resultats_corpus.get("en", {}).get("resultats", {}).get(
            "naif_pol_f32", {}).get("perplexite_test")
        naif_fr = resultats_corpus.get("fr", {}).get("resultats", {}).get(
            "naif_pol_f32", {}).get("perplexite_test")
        synthese[meth] = {
            "cle": cle,
            "perplexite_en": en,
            "perplexite_fr": fr,
            "en_ok": en_ok,
            "fr_ok": fr_ok,
            "positif_conjoint": bool(en_ok and fr_ok),
            "gain_abs_vs_naif_en": (round(float(seuils["EN_max"]) - float(en), 4)
                                    if en is not None else None),
            "gain_abs_vs_naif_fr": (round(float(seuils["FR_max"]) - float(fr), 4)
                                    if fr is not None else None),
            "gain_relatif_vs_naif_en": (
                round((float(seuils["EN_max"]) - float(en)) / float(seuils["EN_max"]), 6)
                if en is not None else None),
            "gain_relatif_vs_naif_fr": (
                round((float(seuils["FR_max"]) - float(fr)) / float(seuils["FR_max"]), 6)
                if fr is not None else None),
            "naif_mesure_en": naif_en,
            "naif_mesure_fr": naif_fr,
            "seuils_manques": manques,
        }
    principal = (METHODE_PRINCIPALE if METHODE_PRINCIPALE in methodes
                 else methodes[0])
    candidats = [m for m in methodes if synthese[m]["positif_conjoint"]]
    principal_ok = bool(synthese[principal]["positif_conjoint"])
    secondaires_positifs = [m for m in candidats if m != principal]
    positif_secondaire = bool(not principal_ok and secondaires_positifs)
    if not complet:
        code = "MESURE_REDUITE_OU_INCOMPLETE_NON_CONCLUSIVE"
        positif = False
    elif principal_ok:
        code = "POSITIF_POLITIQUE_QUANTIFIEE_EN_ET_FR"
        positif = True
    elif secondaires_positifs:
        code = "POSITIF_SECONDAIRE_SANS_PRINCIPAL"
        positif = False
    else:
        code = "NEGATIF_POLITIQUE_QUANTIFIEE_SANS_GAIN_CONJOINT"
        positif = False
    return {
        "code": code,
        "positif": bool(positif),
        "positif_principal": bool(principal_ok and complet),
        "positif_secondaire": bool(positif_secondaire and complet),
        "methode_principale": principal,
        "candidats_positifs": candidats,
        "secondaires_positifs": secondaires_positifs,
        "critere": ("PPL test EN <= 32.4768 ET PPL test FR <= 3.9899 "
                    "(références naïf, politique f32)"),
        "seuils": seuils,
        "tableau_reentrainees": synthese,
        "note": ("le verdict principal porte sur naif_pol_quant ; les formats "
                 "clipping_mse et asymetrique_sans_zero sont exploratoires et "
                 "jugés sur le même critère conjoint"),
    }


def tester_refus() -> dict[str, Any]:
    """Refus nommés (réutilise ceux de a62_int4_calibration) + JSON strict."""
    r = cal.tester_refus()
    r["json_strict"]["serialisation_stricte"] = True
    return r


def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemins: tuple[pathlib.Path, ...] = (CORPUS_EN, CORPUS_FR),
            n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
            seq: int = 128, epochs: int = 250, lr: float = 0.05,
            l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
            offsets: tuple[int, int, int] = (0, 10_000, 20_000),
            device: str = "cpu", seed: int = 20261218, n_boot: int = 1000,
            methodes: tuple[str, ...] = METHODES,
            preregistrement: pathlib.Path = PREREGISTREMENT) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    methodes = _valider_methodes(methodes)
    modele_chemin = pathlib.Path(modele_chemin)
    if not modele_chemin.exists():
        raise RefusQuant("MODELE_ABSENT", str(modele_chemin))
    prereg = pathlib.Path(preregistrement)
    if not prereg.exists():
        raise RefusQuant("PREREGISTREMENT_ABSENT", str(prereg))
    for c in corpus_chemins:
        if not pathlib.Path(c).exists():
            raise RefusQuant("CORPUS_ABSENT", str(c))
    sha_modele_avant = _sha256(modele_chemin)
    sha_script_avant = _sha256(SCRIPT_REF)
    sha_prereg_avant = _sha256(prereg)
    modele = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    resultats_corpus: dict[str, Any] = {}
    for chemin in corpus_chemins:
        nom = _nom_corpus(pathlib.Path(chemin))
        if nom in resultats_corpus:
            raise RefusQuant("CORPUS_DOUBLE", nom)
        resultats_corpus[nom] = _mesurer_corpus(
            modele, pathlib.Path(chemin), n_train=n_train, n_dev=n_dev,
            n_test=n_test, seq=seq, epochs=epochs, lr=lr,
            l2_candidats=l2_candidats, offsets=offsets, seed=seed, n_boot=n_boot,
            methodes=methodes)
    controles_refus = tester_refus()
    sha_modele_apres = _sha256(modele_chemin)
    sha_script_apres = _sha256(SCRIPT_REF)
    sha_prereg_apres = _sha256(prereg)
    original_intact = bool(all(bool(torch.isfinite(t).all()) for t in modele.t.values()))
    flux_mesures = {nom: int(res["controles"]["flux_constant"]["mesure"])
                    for nom, res in resultats_corpus.items()}
    flux_ok = bool(all(v == FLUX_ATTENDU for v in flux_mesures.values())
                   and len(flux_mesures) > 0)
    complet = bool(
        "en" in resultats_corpus and "fr" in resultats_corpus
        and all(not res["controles"]["reference_f32"]["calcule_sur_taille_reduite"]
                for res in resultats_corpus.values()))
    verdict = _construire_verdict(resultats_corpus, complet, methodes)
    date = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    dispositif = {
        "modele": {
            "chemin": _rel(modele_chemin),
            "octets_fichier": int(modele_chemin.stat().st_size),
            "sha256": sha_modele_avant,
            "n_blocks": int(modele.nb),
            "n_experts": int(modele.ne),
            "top_k_oracle": int(modele.k_oracle),
            "d_model": int(modele.d_model),
            "expert_hidden": int(modele.expert_hidden),
            "parametres_experts_par_expert_et_par_bloc":
                f6.parametres_experts_par_bloc(modele),
            "tenseurs_experts_quantifies": list(q.SUFFIXES_EXPERTS),
            "tenseurs_partages_non_quantifies": ["router.weight", "router.bias",
                                                 "down.bias"],
        },
        "formats": {
            "naif": "int4 symétrique G=32, échelle f32 = max(|groupe|)/7",
            "clipping_mse": ("int4 symétrique G=32, échelle = alpha*max(|groupe|)/7, "
                             "alpha choisi par groupe sur la MSE de reconstruction"),
            "asymetrique_sans_zero": ("int4 G=32, niveaux signés -8..7, sans "
                                      "zéro-point, échelle = max(max/7, -min/8)"),
        },
        "politique": {
            "type_features": "etat",
            "selection": "top-1 appris (k=1)",
            "reentrainement": ("sur chaque modèle quantifié : collecte train/dev/test "
                               "en routage oracle du modèle quantifié, sélection L2 sur "
                               "dev, évaluation boucle fermée sur test"),
            "seed": int(seed),
            "epochs": int(epochs),
            "lr": float(lr),
            "l2_candidats": [float(x) for x in l2_candidats],
        },
        "bits": BITS,
        "G": GROUPE,
        "alphas": list(ALPHAS),
        "methode_principale": METHODE_PRINCIPALE,
        "methode_naif_reference": ("identique à tools/a62_flux_int6."
                                   "quantifier_modele_groupes"),
        "preregistrement": {
            "chemin": _rel(prereg),
            "sha256_avant": sha_prereg_avant,
            "sha256_apres": sha_prereg_apres,
            "identique_avant_apres": bool(sha_prereg_avant == sha_prereg_apres),
        },
        "appareil": {
            "device": str(device),
            "torch": str(torch.__version__),
            "numpy": str(np.__version__),
            "nb_threads_torch": int(torch.get_num_threads()),
            "n_boot": int(n_boot),
        },
    }
    controles = {
        "reference_f32": {nom: res["controles"]["reference_f32"]
                          for nom, res in resultats_corpus.items()},
        "alpha1_naif": {nom: res["controles"]["alpha1_naif"]
                        for nom, res in resultats_corpus.items()},
        "determinisme": {nom: res["controles"]["determinisme"]
                         for nom, res in resultats_corpus.items()},
        "deterministe": bool(all(res["controles"]["deterministe"]
                                 for res in resultats_corpus.values())),
        "poids_aleatoires": {
            nom: {k: v for k, v in res["controles"]["poids_aleatoires"].items()
                  if k != "stats"}
            for nom, res in resultats_corpus.items()
        },
        "poids_aleatoires_chute_confirmee": bool(all(
            res["controles"]["poids_aleatoires"]["chute_confirmee"]
            for res in resultats_corpus.values())),
        "naif_identique_a_a62_flux_int6": {
            nom: res["controles"]["naif_identique_a_a62_flux_int6"]
            for nom, res in resultats_corpus.items()
        },
        "flux_constant": {
            "attendu": int(FLUX_ATTENDU),
            "mesures": flux_mesures,
            "ok": flux_ok,
        },
        "modele_original_intact": original_intact,
        "modele_original_sha256_avant": sha_modele_avant,
        "modele_original_sha256_apres": sha_modele_apres,
        "modele_original_sha256_identique": bool(sha_modele_avant == sha_modele_apres),
        "modele_original_sha256_attendu": SHA_MODELE_ATTENDU,
        "modele_original_sha256_attendu_ok": bool(sha_modele_avant == SHA_MODELE_ATTENDU),
        "script_a62_flux_int6_sha256_avant": sha_script_avant,
        "script_a62_flux_int6_sha256_apres": sha_script_apres,
        "script_a62_flux_int6_intact": bool(sha_script_avant == sha_script_apres),
        "refus": controles_refus["refus"],
        "refus_tous_nommes": controles_refus["refus_tous_nommes"],
        "json_strict": controles_refus["json_strict"],
        "dispositif_complet": complet,
    }
    limites = [
        "petit modèle local 11,8 M paramètres (6 blocs, 8 experts, top-2), pas le 30B",
        "1 024 jetons de test par corpus (8 séquences de 128), un seul corpus EN et un FR court",
        "une seule graine ; politique réentraînée sur train/dev du modèle quantifié, "
        "risque de sur-ajustement au petit corpus",
        "PTQ sans réentraînement des poids ; politique linéaire par bloc (features d'état)",
        "le flux 727 920 o/jeton est un compte d'octets (données + échelles f32), "
        "pas une mesure matérielle",
    ]
    r: dict[str, Any] = {
        "schema": SCHEMA,
        "version": VERSION,
        "ligne": LIGNE,
        "date": date,
        "duree_mesure_s": round(float(time.perf_counter() - t0), 3),
        "dispositif": dispositif,
        "resultats_corpus": resultats_corpus,
        "verdict": verdict,
        "controles": controles,
        "limites": limites,
    }
    try:
        a62.json_strict(r)
    except ValueError as exc:
        raise RefusQuant("JSON_NON_STRICT", "NaN/Inf dans le résultat") from exc
    return r


def _resume_texte(r: dict[str, Any]) -> str:
    v = r["verdict"]
    lignes = [
        "=== A6.2 — POLITIQUE APPRISE RÉENTRAÎNÉE SUR MODÈLE QUANTIFIÉ int4 G=32 ===",
        f"  date : {r['date']} · durée : {r['duree_mesure_s']} s",
        f"  verdict : {v['code']} · positif={v['positif']} "
        f"(principal={v['positif_principal']}, secondaire={v['positif_secondaire']}) · "
        f"candidats={v['candidats_positifs']}",
    ]
    for nom, res in r["resultats_corpus"].items():
        lignes.append(f"  --- corpus {nom} : {res['corpus']['chemin']} "
                      f"({res['corpus']['n_test_jetons']} jetons test, "
                      f"seq={res['corpus']['seq']}) ---")
        for cle, rr in res["resultats"].items():
            lignes.append(
                f"    {cle:30s} PPL={rr['perplexite_test']} "
                f"flux={rr['octets_experts_par_jeton']} "
                f"ΔPPL_vs_f32={100.0 * float(rr['ecart_relatif_ppl_vs_f32'] or 0.0):+6.2f}%")
        c = res["controles"]
        lignes.append(
            f"    contrôles : fuite={c['split']['fuite_octets']} "
            f"déterministe={c['deterministe']} "
            f"aléatoire_chute={c['poids_aleatoires']['chute_confirmee']} "
            f"(f32 {c['poids_aleatoires']['perplexite_pol_f32']} / "
            f"réentraînée {c['poids_aleatoires']['perplexite_pol_reentrainee']}) "
            f"alpha1_ppl={c['alpha1_naif']['ppl_reproduite']} "
            f"naif_identique={c['naif_identique_a_a62_flux_int6']['identique_a_a62_flux_int6']}")
    c = r["controles"]
    lignes += [
        f"  flux constant 727920 : {c['flux_constant']['ok']} ({c['flux_constant']['mesures']})",
        f"  original intact : {c['modele_original_intact']} "
        f"(sha identique={c['modele_original_sha256_identique']}, "
        f"attendu={c['modele_original_sha256_attendu_ok']}) · "
        f"script intact={c['script_a62_flux_int6_intact']} · "
        f"preregistrement intact={r['dispositif']['preregistrement']['identique_avant_apres']}",
        f"  refus tous nommés={c['refus_tous_nommes']} · JSON strict "
        f"nan={c['json_strict']['nan_rejete']} inf={c['json_strict']['inf_rejete']}",
        "  tableau réentraînées (critère EN<=32.4768 ET FR<=3.9899) :",
    ]
    for meth, s in v["tableau_reentrainees"].items():
        lignes.append(
            f"    {meth:24s} EN={s['perplexite_en']} ({s['en_ok']}) "
            f"FR={s['perplexite_fr']} ({s['fr_ok']}) "
            f"conjoint={s['positif_conjoint']} manques={s['seuils_manques']}")
    return "\n".join(lignes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — politique apprise réentraînée sur modèle quantifié int4 G=32")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-politique-quantifiee.json)")
    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
    ap.add_argument("--corpus", choices=("en", "fr", "both"), default="both",
                    help="corpus à mesurer (défaut : en + fr)")
    ap.add_argument("--n-train", type=int, default=2048)
    ap.add_argument("--n-dev", type=int, default=512)
    ap.add_argument("--n-test", type=int, default=1024)
    ap.add_argument("--seq", type=int, default=128)
    ap.add_argument("--epochs", type=int, default=250)
    ap.add_argument("--lr", type=float, default=0.05)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--seed", type=int, default=20261218)
    ap.add_argument("--boot", type=int, default=1000)
    args = ap.parse_args(argv)
    if not args.mesure and args.json is None:
        ap.print_help()
        return 0
    chemins = {"en": (CORPUS_EN,), "fr": (CORPUS_FR,),
               "both": (CORPUS_EN, CORPUS_FR)}[args.corpus]
    try:
        r = mesurer(modele_chemin=args.modele, corpus_chemins=chemins,
                    n_train=args.n_train, n_dev=args.n_dev, n_test=args.n_test,
                    seq=args.seq, epochs=args.epochs, lr=args.lr,
                    device=args.device, seed=args.seed, n_boot=args.boot)
    except RefusQuant as e:
        print(f"REFUS {e.code} : {e.message}", file=sys.stderr)
        return 2
    resume = _resume_texte(r)
    print(resume)
    if (args.mesure and args.json is not None
            and pathlib.Path(args.json).resolve() == JSON_DEFAUT.resolve()):
        DOSSIER_TRAVAIL.mkdir(parents=True, exist_ok=True)
        (DOSSIER_TRAVAIL / "resume.txt").write_text(resume + "\n", encoding="utf-8")
    if args.json:
        a62.ecrire_json_strict(args.json, r)
        print(f"  JSON strict : {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
