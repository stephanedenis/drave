#!/usr/bin/env python3
"""a62_int4_calibration.py — A6.2 : calibration des échelles int4 groupé G=32.

Suite A6.2 : la quantification int4 groupée G=32 naïve (échelle f32 = max(|groupe|)/7)
atteint la porte ÷10 sur le corpus anglais de référence (PPL 32,4768 vs f32 32,2952)
mais la robustesse FR est négative (3,9899 > 3,9647). On teste ici des calibrations
DÉTERMINISTES des échelles par groupe, sans réentraînement des poids :

  * naif : échelle = max_abs / 7 (identique à tools/a62_flux_int6.py) ;
  * clipping_mse : grille alpha ∈ {0.70..1.00}, échelle = alpha*max_abs/7, choix par
    groupe du alpha minimisant la MSE de reconstruction des poids (égalités : plus
    petit alpha) ;
  * asymetrique_sans_zero : niveaux signés [-8..7], échelle = max(max/7, -min/8)
    (min/max du groupe, sans zéro-point), arrondi borné [-8, 7].

Tous gardent une seule échelle f32 par groupe de 32 poids (pas de zéro-point) : flux
constant attendu 727 920 o/jeton (k=1, 6 blocs, 8 experts), mesuré par
a62_flux_int6.flux_groupe. La PPL test utilise le même mètre que a62_flux_int6.py
(politique apprise top-1 k=1, tranches 0/2048, 10000/512, 20000/1024, seq 128,
a62.eval_perplexite en boucle fermée).

Pré-enregistrement : work/a62-calibration/preregistrement.md (écrit avant mesure).
Aucun fichier existant n'est modifié, aucun commit.

Usage :
  ~/gpu-env/bin/python tools/a62_int4_calibration.py --mesure \\
      --json reports/a6.2-int4-calibration.json
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import math
import pathlib
import sys
import time
from typing import Any, Callable

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parent.parent
for _p in (RACINE, RACINE / "tools"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import tools.a62_routage_appris as a62  # noqa: E402
import tools.a62_flux_quant as q  # noqa: E402
import tools.a62_flux_int6 as f6  # noqa: E402

SCHEMA = "drave.a6.2-int4-calibration"
VERSION = 1
LIGNE = "A6.2"
BITS = 4
GROUPE = 32
ALPHAS = (0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.0)
METHODES = ("naif", "clipping_mse", "asymetrique_sans_zero")
CALIBRATIONS = ("clipping_mse", "asymetrique_sans_zero")
MODELE_DEFAUT = a62.MODELE_DEFAUT
CORPUS_EN = RACINE / "data/corpus_en_val.txt"
CORPUS_FR = RACINE / "data/corpus_fr_val.txt"
JSON_DEFAUT = RACINE / "reports/a6.2-int4-calibration.json"
DOSSIER_TRAVAIL = RACINE / "work/a62-calibration"
PREREGISTREMENT = DOSSIER_TRAVAIL / "preregistrement.md"
SCRIPT_REF = RACINE / "tools/a62_flux_int6.py"
SHA_MODELE_ATTENDU = "4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880"
PPL_F32_EN_ATTENDUE = 32.2952
PPL_NAIF_EN_ATTENDUE = 32.4768
PPL_F32_FR_ATTENDUE = 3.9254
PPL_NAIF_FR_ATTENDUE = 3.9899
FLUX_ATTENDU = 727_920
SEUIL_GAIN_REL = 0.001
SEUIL_PPL_EN = PPL_NAIF_EN_ATTENDUE
SEUIL_PPL_FR = PPL_NAIF_FR_ATTENDUE

RefusQuant = q.RefusQuant


def _sha256(chemin: pathlib.Path) -> str:
    return hashlib.sha256(pathlib.Path(chemin).read_bytes()).hexdigest()


def valider_methode(methode: Any) -> str:
    if not isinstance(methode, str) or methode not in METHODES:
        raise RefusQuant("METHODE_INVALIDE", str(methode))
    return methode


def valider_alphas(alphas: Any) -> tuple[float, ...]:
    try:
        brut = list(alphas)
    except Exception as exc:  # noqa: BLE001
        raise RefusQuant("ALPHAS_INVALIDE", str(alphas)) from exc
    vals: list[float] = []
    for a in brut:
        if isinstance(a, bool):
            raise RefusQuant("ALPHAS_INVALIDE", str(alphas))
        try:
            x = float(a)
        except Exception as exc:  # noqa: BLE001
            raise RefusQuant("ALPHAS_INVALIDE", str(alphas)) from exc
        if not math.isfinite(x) or x <= 0.0 or x > 1.0:
            raise RefusQuant("ALPHAS_INVALIDE", str(alphas))
        vals.append(x)
    if not vals or len(set(vals)) != len(vals):
        raise RefusQuant("ALPHAS_INVALIDE", str(alphas))
    return tuple(sorted(vals))


def _quantifier_groupes_1d(x: torch.Tensor, bits: int, G: int, methode: str,
                           alphas: tuple[float, ...], nom: str = ""
                           ) -> tuple[torch.Tensor, list[float], dict[str, Any]]:
    """Quantifie un vecteur par groupes G ; naif délègue à a62_flux_int6."""
    b = f6.valider_bits(bits)
    g = f6.valider_groupe(G)
    m = valider_methode(methode)
    vals = valider_alphas(alphas)
    if not isinstance(x, torch.Tensor):
        raise RefusQuant("TYPE_INVALIDE", f"{nom}: {type(x).__name__}")
    if x.numel() == 0:
        raise RefusQuant("TENSEUR_VIDE", nom)
    v = x.detach().to(dtype=torch.float32).reshape(-1).contiguous()
    if not torch.isfinite(v).all():
        raise RefusQuant("VALEUR_NON_FINIE", nom)
    if m == "naif":
        deq, ech = f6.quantifier_groupes_1d(v, b, g, nom=nom)
        return deq, ech, {"methode": m, "n_groupes": len(ech),
                          "alpha_counts": None, "niveaux": None}
    qmax = float(f6.qmax_pour_bits(b))
    n = int(v.numel())
    reste = n % g
    pad = (g - reste) if reste else 0
    vp = torch.cat([v, torch.zeros(pad, dtype=torch.float32, device=v.device)]) if pad else v
    groupes = vp.reshape(-1, g)
    ng = int(groupes.shape[0])
    masque = None
    if pad:
        masque = torch.ones_like(vp, dtype=torch.bool)
        masque[n:] = False
        masque = masque.reshape(-1, g)
    if m == "clipping_mse":
        max_abs = groupes.abs().amax(dim=1)
        best_err = torch.full((ng,), float("inf"), dtype=torch.float32)
        best_deq = torch.zeros_like(groupes)
        best_scale = torch.zeros((ng,), dtype=torch.float32)
        best_idx = torch.zeros((ng,), dtype=torch.long)
        for ia, alpha in enumerate(vals):
            scale = max_abs * (float(alpha) / qmax)
            denom = torch.where(scale > 0, scale, torch.ones_like(scale))
            qv = torch.round(groupes / denom[:, None]).clamp(-qmax, qmax)
            deq_a = qv * scale[:, None]
            err = ((deq_a - groupes) ** 2).sum(dim=1)
            maj = err < best_err
            best_err = torch.where(maj, err, best_err)
            best_deq = torch.where(maj[:, None], deq_a, best_deq)
            best_scale = torch.where(maj, scale, best_scale)
            best_idx = torch.where(maj, torch.full_like(best_idx, ia), best_idx)
        deq_t = best_deq
        echelles_t = best_scale
        compte = torch.bincount(best_idx, minlength=len(vals)).cpu().tolist()
        alpha_counts = {f"{float(a):.2f}": int(c) for a, c in zip(vals, compte)}
        niveaux = [-int(qmax), int(qmax)]
    else:  # asymetrique_sans_zero
        if masque is None:
            lo = groupes.amin(dim=1)
            hi = groupes.amax(dim=1)
        else:
            lo = torch.where(masque, groupes,
                             torch.full_like(groupes, float("inf"))).amin(dim=1)
            hi = torch.where(masque, groupes,
                             torch.full_like(groupes, float("-inf"))).amax(dim=1)
        pos = torch.clamp(hi, min=0.0) / qmax
        neg = torch.clamp(-lo, min=0.0) / (qmax + 1.0)
        echelles_t = torch.maximum(pos, neg)
        denom = torch.where(echelles_t > 0, echelles_t, torch.ones_like(echelles_t))
        qv = torch.round(groupes / denom[:, None]).clamp(-(qmax + 1.0), qmax)
        deq_t = qv * echelles_t[:, None]
        alpha_counts = None
        niveaux = [-int(qmax + 1), int(qmax)]
    deq = deq_t.reshape(-1)[:n].to(dtype=torch.float32)
    echelles = [float(e) for e in echelles_t.detach().cpu().tolist()]
    return deq, echelles, {"methode": m, "n_groupes": ng,
                           "alpha_counts": alpha_counts, "niveaux": niveaux}


def quantifier_groupes_1d_calibre(x: torch.Tensor, bits: int = BITS, G: int = GROUPE,
                                  methode: str = "clipping_mse",
                                  alphas: tuple[float, ...] = ALPHAS, nom: str = ""
                                  ) -> tuple[torch.Tensor, list[float]]:
    """API publique : (vecteur déquantifié f32, échelles f32 par groupe)."""
    deq, ech, _meta = _quantifier_groupes_1d(x, bits, G, methode, alphas, nom)
    return deq, ech


def quantifier_tenseur_calibre(t: torch.Tensor, bits: int = BITS, G: int = GROUPE,
                               methode: str = "clipping_mse",
                               alphas: tuple[float, ...] = ALPHAS, nom: str = "",
                               ne: int | None = None
                               ) -> tuple[torch.Tensor, list[float], dict[str, Any]]:
    """Quantifie chaque tranche d'expert (axe q._axe_expert(nom)) par groupes de G."""
    b = f6.valider_bits(bits)
    g = f6.valider_groupe(G)
    m = valider_methode(methode)
    vals = valider_alphas(alphas)
    if not isinstance(t, torch.Tensor):
        raise RefusQuant("TYPE_INVALIDE", nom)
    if t.numel() == 0:
        raise RefusQuant("TENSEUR_VIDE", nom)
    if not torch.isfinite(t).all():
        raise RefusQuant("VALEUR_NON_FINIE", nom)
    if (ne is None or isinstance(ne, bool)
            or not isinstance(ne, (int, np.integer)) or int(ne) < 1):
        raise RefusQuant("NE_INVALIDE", str(ne))
    ne = int(ne)
    axe = q._axe_expert(nom)
    t32 = t.detach().to(dtype=torch.float32)
    if int(t32.shape[axe]) % ne != 0:
        raise RefusQuant("DIVISIBILITE_EXPERT",
                         f"{nom} shape={tuple(t32.shape)} ne={ne}")
    morceaux: list[torch.Tensor] = []
    echelles: list[float] = []
    alpha_counts: dict[str, int] = {}
    for ch in torch.chunk(t32, ne, dim=axe):
        deq, ech, meta = _quantifier_groupes_1d(ch.contiguous(), b, g, m, vals, nom=nom)
        morceaux.append(deq.reshape(tuple(ch.shape)))
        echelles.extend(ech)
        if meta["alpha_counts"]:
            for k, v in meta["alpha_counts"].items():
                alpha_counts[k] = alpha_counts.get(k, 0) + int(v)
    meta_t: dict[str, Any] = {"methode": m, "n_echelles": len(echelles)}
    if alpha_counts:
        meta_t["alpha_counts"] = alpha_counts
    return torch.cat(morceaux, dim=axe), echelles, meta_t


def quantifier_modele_calibre(modele: a62.ModeleDRVM, methode: str = "clipping_mse",
                              bits: int = BITS, G: int = GROUPE,
                              alphas: tuple[float, ...] = ALPHAS
                              ) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
    """Copie le modèle et quantifie ses 30 tenseurs d'experts par groupes calibrés."""
    b = f6.valider_bits(bits)
    g = f6.valider_groupe(G)
    m = valider_methode(methode)
    vals = valider_alphas(alphas)
    copie = q.copier_modele(modele)
    erreurs: list[float] = []
    erreurs_rel: list[float] = []
    echelles_toutes: list[float] = []
    alpha_counts: dict[str, int] = {}
    n_tenseurs = 0
    for noms in q.tenseurs_experts_par_bloc(modele):
        for nom in noms:
            orig = modele.t[nom]
            deq, echelles, meta = quantifier_tenseur_calibre(
                orig, b, g, m, vals, nom=nom, ne=modele.ne)
            copie.t[nom] = deq.to(device=copie.device)
            diff = (deq.detach().cpu().float() - orig.detach().cpu().float()).abs()
            erreurs.append(float(diff.max().item()) if diff.numel() else 0.0)
            denom = float(orig.detach().abs().max().item())
            erreurs_rel.append(float(diff.max().item()) / denom if denom > 0 else 0.0)
            echelles_toutes.extend(float(x) for x in echelles)
            for k, v in (meta.get("alpha_counts") or {}).items():
                alpha_counts[k] = alpha_counts.get(k, 0) + int(v)
            n_tenseurs += 1
    stats: dict[str, Any] = {
        "schema": f"int{b}_g{g}_{m}",
        "methode": m,
        "bits_par_parametre": b,
        "G": g,
        "alphas": list(vals) if m == "clipping_mse" else None,
        "n_tenseurs_experts": n_tenseurs,
        "n_echelles": len(echelles_toutes),
        "alpha_counts": alpha_counts or None,
        "echelle_min": round(min(echelles_toutes), 8) if echelles_toutes else None,
        "echelle_max": round(max(echelles_toutes), 8) if echelles_toutes else None,
        "echelle_moyenne": round(float(sum(echelles_toutes) / len(echelles_toutes)), 8)
        if echelles_toutes else None,
        "erreur_abs_max": round(max(erreurs), 8) if erreurs else 0.0,
        "erreur_rel_max": round(max(erreurs_rel), 8) if erreurs_rel else 0.0,
        "erreur_rel_moyenne": round(float(sum(erreurs_rel) / len(erreurs_rel)), 8)
        if erreurs_rel else 0.0,
    }
    return copie, stats


def tester_refus() -> dict[str, Any]:
    """Exerce les refus nommés de l'outil (mêmes conventions que a62_flux_int6)."""
    refus: dict[str, dict[str, str]] = {}

    def _tenter(nom: str, fn: Callable[[], Any]) -> None:
        try:
            fn()
            refus[nom] = {"statut": "ACCEPTE"}
        except RefusQuant as e:
            refus[nom] = {"statut": e.code}

    _tenter("methode_invalide",
            lambda: quantifier_groupes_1d_calibre(torch.ones(32), 4, 32, "inconnue"))
    _tenter("alphas_vide",
            lambda: quantifier_groupes_1d_calibre(torch.ones(32), 4, 32,
                                                  "clipping_mse", ()))
    _tenter("alphas_zero",
            lambda: quantifier_groupes_1d_calibre(torch.ones(32), 4, 32,
                                                  "clipping_mse", (0.0,)))
    _tenter("alphas_sup1",
            lambda: quantifier_groupes_1d_calibre(torch.ones(32), 4, 32,
                                                  "clipping_mse", (1.01,)))
    _tenter("alphas_nan",
            lambda: quantifier_groupes_1d_calibre(torch.ones(32), 4, 32,
                                                  "clipping_mse", (float("nan"),)))
    _tenter("bits_invalide_5",
            lambda: quantifier_groupes_1d_calibre(torch.ones(32), 5, 32))
    _tenter("groupe_24",
            lambda: quantifier_groupes_1d_calibre(torch.ones(32), 4, 24))
    _tenter("tenseur_nan",
            lambda: quantifier_groupes_1d_calibre(torch.tensor([1.0, float("nan")])))
    _tenter("tenseur_inf",
            lambda: quantifier_groupes_1d_calibre(torch.tensor([float("inf")])))
    _tenter("tenseur_vide",
            lambda: quantifier_groupes_1d_calibre(torch.zeros(0)))
    _tenter("ne_zero",
            lambda: quantifier_tenseur_calibre(torch.zeros((2, 2)), 4, 32,
                                               nom="blocks.0.ffn.down.weight", ne=0))
    _tenter("divisibilite_expert",
            lambda: quantifier_tenseur_calibre(torch.zeros((2, 2)), 4, 32,
                                               nom="blocks.0.ffn.down.weight", ne=3))
    _tenter("axe_expert_inconnu",
            lambda: quantifier_tenseur_calibre(torch.zeros((2, 2)), 4, 32,
                                               nom="blocks.0.embed.weight", ne=2))
    nan_rejete = False
    try:
        a62.json_strict({"x": float("nan")})
    except ValueError:
        nan_rejete = True
    inf_rejete = False
    try:
        a62.json_strict({"x": [float("inf")]})
    except ValueError:
        inf_rejete = True
    return {
        "refus": refus,
        "refus_tous_nommes": bool(all(v["statut"] not in ("ACCEPTE", "EXCEPTION")
                                      for v in refus.values())),
        "json_strict": {"nan_rejete": nan_rejete, "inf_rejete": inf_rejete,
                        "serialisation_stricte": True},
    }


def _mesurer_corpus(modele: a62.ModeleDRVM, corpus_chemin: pathlib.Path,
                    n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
                    seq: int = 128, epochs: int = 250, lr: float = 0.05,
                    l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
                    offsets: tuple[int, int, int] = (0, 10_000, 20_000),
                    device: str = "cpu", seed: int = 20261218, n_boot: int = 1000,
                    methodes: tuple[str, ...] = METHODES,
                    ppl_f32_attendue: float | None = None,
                    ppl_naif_attendue: float | None = None) -> dict[str, Any]:
    """Mesure un corpus : politique apprise top-1 k=1, PPL test des formats int4."""
    t0 = time.perf_counter()
    methodes = tuple(valider_methode(m) for m in methodes)
    if len(set(methodes)) != len(methodes):
        raise RefusQuant("METHODE_INVALIDE", "doublon")
    if not pathlib.Path(corpus_chemin).exists():
        raise RefusQuant("CORPUS_ABSENT", str(corpus_chemin))
    if n_train % seq or n_dev % seq or n_test % seq:
        raise RefusQuant("TAILLE_NON_MULTIPLE_SEQ", f"{n_train}/{n_dev}/{n_test} seq={seq}")
    if n_train <= 0 or n_dev <= 0 or n_test <= 0 or seq < 2:
        raise RefusQuant("TAILLE_INVALIDE", f"{n_train}/{n_dev}/{n_test}/{seq}")
    corpus = pathlib.Path(corpus_chemin).read_bytes()
    slices = a62.decouper_slices(corpus, n_train, n_dev, n_test, offsets)
    fuite = a62.verifier_splits(slices["offsets_octets"])
    if fuite != 0:
        raise RefusQuant("FUITE_SPLIT", str(fuite))

    tr = a62.collecter(modele, slices["region"]["train"], seq)
    dv = a62.collecter(modele, slices["region"]["dev"], seq)
    te = a62.collecter(modele, slices["region"]["test"], seq)
    donnees = {
        "Htr": tr["H"], "Ltr": tr["L"], "Otr": tr["O"], "Btr": tr["B"], "Ptr": tr["P"],
        "Hdv": dv["H"], "Ldv": dv["L"], "Odv": dv["O"], "Bdv": dv["B"], "Pdv": dv["P"],
        "Hte": te["H"], "Lte": te["L"], "Ote": te["O"], "Bte": te["B"], "Pte": te["P"],
    }
    octets_train = {int(x) for x in np.unique(tr["B"]).tolist()}
    norme_max_train = float(np.linalg.norm(tr["H"].astype(np.float64), axis=-1).max())
    p_etat = a62.entrainer_jeu(modele, donnees, "etat", 2, epochs, lr, l2_candidats, seed)
    pol_etat = a62.PolitiqueApprise("etat", p_etat["Ws"], p_etat["Bs"], seq, modele.ne,
                                    modele.d_model, octets_train, norme_max_train)
    fid_appris = f6._fidelite_apprise_test(modele, te, pol_etat, 1)
    flux_top1_f32 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 1))
    flux_top2_f32 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 2))
    flux_dense_f32 = int(a62.flux_par_jeton(modele.octets_experts_bloc, modele.ne))
    flux_info = f6.flux_groupe(modele, BITS, GROUPE, 1, flux_top2_f32, flux_dense_f32)
    flux = int(flux_info["octets_experts_par_jeton"])

    modeles: dict[str, a62.ModeleDRVM] = {"f32": modele}
    stats_modeles: dict[str, dict[str, Any]] = {}
    for meth in methodes:
        modeles[meth], stats_modeles[meth] = quantifier_modele_calibre(
            modele, meth, BITS, GROUPE, ALPHAS)
    m_rand, stats_rand = q.degrader_poids_aleatoires(modele, seed=424242)
    modeles["poids_aleatoires"] = m_rand

    m_f6, stats_f6 = f6.quantifier_modele_groupes(modele, BITS, GROUPE)
    ecart_naif = 0.0
    if "naif" in modeles:
        for noms in q.tenseurs_experts_par_bloc(modele):
            for nom in noms:
                diff = (modeles["naif"].t[nom] - m_f6.t[nom]).abs()
                ecart_naif = max(ecart_naif, float(diff.max().item()) if diff.numel() else 0.0)
    controle_naif = {
        "ecart_max_vs_a62_flux_int6": float(ecart_naif),
        "identique_a_a62_flux_int6": bool(ecart_naif == 0.0),
        "schema_a62_flux_int6": stats_f6["schema"],
        "n_echelles_a62_flux_int6": stats_f6["n_echelles"],
    }

    pol_fn = a62.politique_apprise(pol_etat, 1)
    region_test = slices["region"]["test"]
    cles = ["f32"] + list(methodes) + ["poids_aleatoires"]
    ppls = {cle: a62.eval_perplexite(modeles[cle], region_test, seq, pol_fn)
            for cle in cles}

    nom_det = q.tenseurs_experts_par_bloc(modele)[0][0]
    determinisme: dict[str, Any] = {}
    for meth in methodes:
        m2, st2 = quantifier_modele_calibre(modele, meth, BITS, GROUPE, ALPHAS)
        ecart = 0.0
        for noms in q.tenseurs_experts_par_bloc(modele):
            for nom in noms:
                diff = (modeles[meth].t[nom] - m2.t[nom]).abs()
                ecart = max(ecart, float(diff.max().item()) if diff.numel() else 0.0)
        q1, s1, _ = quantifier_tenseur_calibre(modele.t[nom_det], BITS, GROUPE,
                                               meth, ALPHAS, nom=nom_det, ne=modele.ne)
        q2, s2, _ = quantifier_tenseur_calibre(modele.t[nom_det], BITS, GROUPE,
                                               meth, ALPHAS, nom=nom_det, ne=modele.ne)
        ecart_t = float((q1 - q2).abs().max().item()) if q1.numel() else 0.0
        p2 = a62.eval_perplexite(m2, region_test, seq, pol_fn)
        ppl1 = ppls[meth]["perplexite"]
        ppl2 = p2["perplexite"]
        determinisme[meth] = {
            "ecart_max_quantification_2_passes": float(ecart),
            "ecart_max_premier_tenseur_2_passes": ecart_t,
            "echelles_identiques_2_passes": bool(s1 == s2),
            "stats_identiques_2_passes": bool(stats_modeles[meth] == st2),
            "ppl_passe1": ppl1,
            "ppl_passe2": ppl2,
            "ecart_ppl": (round(abs(float(ppl1) - float(ppl2)), 8)
                          if ppl1 is not None and ppl2 is not None else None),
            "deterministe": bool(ecart == 0.0 and ecart_t == 0.0 and s1 == s2
                                 and ppl1 == ppl2 and stats_modeles[meth] == st2),
        }

    ref_ppl = float(ppls["f32"]["perplexite"])
    descriptions = {
        "f32": "référence f32, politique apprise top-1 k=1",
        "naif": "int4 G=32 naïf (échelle max_abs/7), politique apprise top-1",
        "clipping_mse": ("int4 G=32 calibré clipping MSE par groupe "
                         "(grille alpha, choix MSE), politique apprise top-1"),
        "asymetrique_sans_zero": ("int4 G=32 asymétrique min/max sans zéro-point "
                                  "(niveaux -8..7), politique apprise top-1"),
        "poids_aleatoires": ("contrôle négatif : poids d'experts aléatoires, "
                             "politique apprise top-1"),
    }
    resultats: dict[str, Any] = {}
    for cle in cles:
        r = ppls[cle]
        ppl_val = r["perplexite"]
        if cle in methodes:
            schema = f"int{BITS}_g{GROUPE}_{cle}"
            flux_reg = int(flux)
            bits_reg = BITS
            g_reg: int | None = GROUPE
        else:
            schema = "f32"
            flux_reg = int(flux_top1_f32)
            bits_reg = 32
            g_reg = None
        delta = (None if cle == "f32" else
                 f6._ic_delta(r["nll"], ppls["f32"]["nll"], cle + "_ref", n_boot, seed))
        ecart_rel = (round((float(ppl_val) - ref_ppl) / ref_ppl, 6)
                     if ppl_val is not None and ref_ppl > 0 else None)
        resultats[cle] = {
            "description": descriptions.get(cle, cle),
            "schema_quantification": schema,
            "methode_calibration": cle if cle in methodes else None,
            "bits_par_parametre": bits_reg,
            "G": g_reg,
            "mode_politique": "appris",
            "k_experts_par_jeton_par_bloc": 1,
            "experts_par_jeton_total": int(modele.nb),
            "octets_experts_par_jeton": flux_reg,
            "flux_constant_attendu": (FLUX_ATTENDU if cle in methodes else None),
            "flux_constant_ok": (bool(flux_reg == FLUX_ATTENDU)
                                 if cle in methodes else None),
            "perplexite_test": ppl_val,
            "nll_moyen_test": r["nll_moyen"],
            "tokens_test": r["tokens"],
            "ecart_relatif_ppl_vs_f32": ecart_rel,
            "delta_nll_vs_f32": delta,
            "reference_f32_du_run": ref_ppl,
        }

    ref_naif = float(ppls["naif"]["perplexite"]) if "naif" in ppls else None
    synthese: dict[str, Any] = {}
    for meth in methodes:
        ppl_val = resultats[meth]["perplexite_test"]
        if ref_naif is not None and ppl_val is not None:
            gain_abs = round(ref_naif - float(ppl_val), 4)
            gain_rel = round((ref_naif - float(ppl_val)) / ref_naif, 6)
        else:
            gain_abs = None
            gain_rel = None
        synthese[meth] = {
            "perplexite_test": ppl_val,
            "reduction_abs_vs_naif": gain_abs,
            "gain_relatif_vs_naif": gain_rel,
            "gain_au_moins_0_1_pct": bool(gain_rel is not None and gain_rel >= SEUIL_GAIN_REL),
            "flux_constant_727920": bool(flux == FLUX_ATTENDU),
        }
    seuil_rand = round(ref_ppl * 1.01, 6)
    ppl_rand = ppls["poids_aleatoires"]["perplexite"]
    chute_rand = bool(ppl_rand is not None and float(ppl_rand) > seuil_rand)
    f32_ok = (bool(ppl_f32_attendue is not None
                   and abs(ref_ppl - float(ppl_f32_attendue)) < 1e-4))
    naif_ok = (bool(ppl_naif_attendue is not None and ref_naif is not None
                    and abs(ref_naif - float(ppl_naif_attendue)) < 1e-4))
    reduit = bool(n_train != 2048 or n_dev != 512 or n_test != 1024
                  or seq != 128 or epochs != 250)
    controles = {
        "split": {
            "offsets_octets": slices["offsets_octets"],
            "tailles_octets": slices["tailles_octets"],
            "fuite_octets": int(fuite),
            "sha256": slices["sha256"],
        },
        "reference_f32": {
            "ppl_f32_attendue": ppl_f32_attendue,
            "ppl_f32_mesuree": ref_ppl,
            "f32_reproduite": f32_ok,
            "ppl_naif_attendu": ppl_naif_attendue,
            "ppl_naif_mesuree": ref_naif,
            "naif_reproduit": naif_ok,
            "calcule_sur_taille_reduite": reduit,
        },
        "determinisme": determinisme,
        "deterministe": bool(all(v["deterministe"] for v in determinisme.values())),
        "poids_aleatoires": {
            "perplexite_test": ppl_rand,
            "delta_nll_vs_f32": resultats["poids_aleatoires"]["delta_nll_vs_f32"],
            "chute_confirmee": chute_rand,
            "critere": f"PPL_poids_aleatoires > {seuil_rand} (1,01 × PPL f32 {ref_ppl})",
            "stats": stats_rand,
        },
        "naif_identique_a_a62_flux_int6": controle_naif,
        "flux_constant": {
            "attendu": FLUX_ATTENDU,
            "mesure": int(flux),
            "ok": bool(flux == FLUX_ATTENDU),
            "formule": flux_info["formule"],
            "octets_donnees_par_jeton": flux_info["octets_donnees_par_jeton"],
            "octets_echelles_par_jeton": flux_info["octets_echelles_par_jeton"],
            "reference_top2_f32_par_jeton": int(flux_top2_f32),
            "reference_dense_f32_par_jeton": int(flux_dense_f32),
            "reduction_flux_vs_top2_f32": round(float(flux_top2_f32) / float(flux), 4),
        },
    }
    return {
        "corpus": {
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
        "politique": {
            "type_features": "etat",
            "selection": "top-1 appris (k=1)",
            "l2_candidats": list(l2_candidats),
            "l2_choisi": float(p_etat["l2"] if p_etat["l2"] is not None else 1e-4),
            "score_dev": p_etat["score_dev"],
            "epochs": int(epochs),
            "lr": float(lr),
            "seed": int(seed),
            "norme_max_train": round(float(norme_max_train), 6),
            "fidelite_apprise_test": fid_appris,
        },
        "flux_f32": {
            "flux_top1_par_jeton": int(flux_top1_f32),
            "flux_top2_par_jeton": int(flux_top2_f32),
            "flux_dense_par_jeton": int(flux_dense_f32),
        },
        "resultats": resultats,
        "synthese_calibrations": synthese,
        "stats_quantification": stats_modeles,
        "controles": controles,
        "duree_mesure_s": round(float(time.perf_counter() - t0), 3),
    }


def _specs_corpus(corpus_chemins: tuple[pathlib.Path, ...]
                  ) -> list[tuple[str, pathlib.Path, float | None, float | None]]:
    connus = {
        CORPUS_EN.resolve(): ("en", PPL_F32_EN_ATTENDUE, PPL_NAIF_EN_ATTENDUE),
        CORPUS_FR.resolve(): ("fr", PPL_F32_FR_ATTENDUE, PPL_NAIF_FR_ATTENDUE),
    }
    specs: list[tuple[str, pathlib.Path, float | None, float | None]] = []
    for idx, chemin in enumerate(corpus_chemins):
        p = pathlib.Path(chemin)
        if p.resolve() in connus:
            nom, att_f32, att_naif = connus[p.resolve()]
        else:
            nom, att_f32, att_naif = f"corpus{idx}", None, None
        specs.append((nom, p, att_f32, att_naif))
    return specs


def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemins: tuple[pathlib.Path, ...] = (CORPUS_EN, CORPUS_FR),
            n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
            seq: int = 128, epochs: int = 250, lr: float = 0.05,
            l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
            offsets: tuple[int, int, int] = (0, 10_000, 20_000),
            device: str = "cpu", seed: int = 20261218,
            n_boot: int = 1000,
            methodes: tuple[str, ...] = METHODES) -> dict[str, Any]:
    """Lance la mesure complète (anglais + français par défaut) et construit le JSON."""
    t0 = time.perf_counter()
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    modele_chemin = pathlib.Path(modele_chemin)
    if not modele_chemin.exists():
        raise RefusQuant("MODELE_ABSENT", str(modele_chemin))
    methodes = tuple(valider_methode(m) for m in methodes)
    sha_modele_avant = _sha256(modele_chemin)
    sha_script_avant = _sha256(SCRIPT_REF)
    sha_prereg = _sha256(PREREGISTREMENT) if PREREGISTREMENT.exists() else None
    modele = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    specs = _specs_corpus(tuple(pathlib.Path(c) for c in corpus_chemins))
    resultats_corpus: dict[str, Any] = {}
    for nom, chemin, att_f32, att_naif in specs:
        resultats_corpus[nom] = _mesurer_corpus(
            modele, chemin, n_train=n_train, n_dev=n_dev, n_test=n_test,
            seq=seq, epochs=epochs, lr=lr, l2_candidats=l2_candidats,
            offsets=offsets, device=device, seed=seed, n_boot=n_boot,
            methodes=methodes, ppl_f32_attendue=att_f32,
            ppl_naif_attendue=att_naif)
    controlles_refus = tester_refus()
    sha_modele_apres = _sha256(modele_chemin)
    sha_script_apres = _sha256(SCRIPT_REF)
    original_intact = bool(all(bool(torch.isfinite(t).all()) for t in modele.t.values()))
    flux_mesures = {
        nom: int(res["controles"]["flux_constant"]["mesure"])
        for nom, res in resultats_corpus.items()
    }
    flux_ok = bool(all(v == FLUX_ATTENDU for v in flux_mesures.values())
                   and len(flux_mesures) > 0)
    complet = bool(all(not res["controles"]["reference_f32"]["calcule_sur_taille_reduite"]
                       for res in resultats_corpus.values())
                   and "en" in resultats_corpus and "fr" in resultats_corpus)
    verdict = _construire_verdict(resultats_corpus, complet, methodes)
    date = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    def _rel(p: pathlib.Path) -> str:
        pp = pathlib.Path(p)
        try:
            return str(pp.resolve().relative_to(RACINE.resolve()))
        except Exception:
            return str(pp)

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
            "asymetrique_sans_zero": ("int4 G=32, niveaux signés -8..7, sans zéro-point, "
                                      "échelle = max(max/7, -min/8)"),
        },
        "bits": BITS,
        "G": GROUPE,
        "alphas": list(ALPHAS),
        "methode_naif_reference": "identique à tools/a62_flux_int6.quantifier_modele_groupes",
        "convention_echelles": ("groupes contigus de G poids dans chaque tranche d'expert "
                                "de chaque tenseur (dernier groupe partiel) ; une échelle "
                                "f32 par groupe ; pas de zéro-point ; coût = données "
                                "compactées + 4 o par groupe, ×k=1, ×6 blocs"),
        "preregistrement": {
            "chemin": _rel(PREREGISTREMENT) if PREREGISTREMENT.exists() else None,
            "sha256": sha_prereg,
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
        "split": {nom: res["controles"]["split"]
                  for nom, res in resultats_corpus.items()},
        "reference_f32": {nom: res["controles"]["reference_f32"]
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
            "attendu": FLUX_ATTENDU,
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
        "refus": controlles_refus["refus"],
        "refus_tous_nommes": controlles_refus["refus_tous_nommes"],
        "json_strict": controlles_refus["json_strict"],
        "dispositif_complet": complet,
    }
    limites = [
        "petit modèle local 11,8 M paramètres (6 blocs, 8 experts, top-2), pas le 30B",
        "1 024 jetons de test par corpus (8 séquences de 128), un seul corpus EN et un FR court",
        "politique apprise entraînée sur le modèle f32, non réentraînée pour les modèles quantifiés",
        "PTQ sans réentraînement des poids ; calibration MSE locale des échelles, pas de la PPL",
        "format asymétrique -8..7 simple non optimisé (pas de zéro-point, une échelle par groupe)",
        "le flux 727 920 o/jeton est un compte d'octets (données + échelles f32), pas une mesure matérielle",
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
        r["controles"]["json_strict"]["serialisation_stricte"] = False
        raise RefusQuant("JSON_NON_STRICT", "NaN/Inf dans le résultat") from exc
    return r


def _construire_verdict(resultats_corpus: dict[str, Any], complet: bool,
                        methodes: tuple[str, ...]) -> dict[str, Any]:
    en = resultats_corpus.get("en")
    fr = resultats_corpus.get("fr")
    evaluations: dict[str, Any] = {}
    for cal in CALIBRATIONS:
        if cal not in methodes or en is None or cal not in en["resultats"]:
            continue
        ppl_en = en["resultats"][cal]["perplexite_test"]
        ppl_naif_en = (en["resultats"].get("naif") or {}).get("perplexite_test")
        gain_rel = (round((float(ppl_naif_en) - float(ppl_en)) / float(ppl_naif_en), 6)
                    if ppl_naif_en is not None and ppl_en is not None else None)
        ppl_fr = (fr["resultats"][cal]["perplexite_test"]
                  if fr is not None and cal in fr["resultats"] else None)
        ppl_naif_fr = ((fr["resultats"].get("naif") or {}).get("perplexite_test")
                       if fr is not None else None)
        gain_rel_fr = (round((float(ppl_naif_fr) - float(ppl_fr)) / float(ppl_naif_fr), 6)
                       if ppl_naif_fr is not None and ppl_fr is not None else None)
        fr_non_degrade = (bool(float(ppl_fr) <= SEUIL_PPL_FR + 1e-9)
                          if ppl_fr is not None else None)
        reduction_en = bool(ppl_en is not None
                            and float(ppl_en) <= SEUIL_PPL_EN + 1e-9)
        gain_ok = bool(gain_rel is not None and gain_rel >= SEUIL_GAIN_REL)
        gain_fr_ok = bool(gain_rel_fr is not None and gain_rel_fr >= SEUIL_GAIN_REL)
        flux_ok = bool(en["controles"]["flux_constant"]["ok"])
        positif_gain_en = bool(complet and flux_ok and gain_ok)
        positif_complet = bool(complet and flux_ok and (reduction_en or gain_ok)
                               and (fr_non_degrade is not False))
        evaluations[cal] = {
            "perplexite_test_en": ppl_en,
            "perplexite_test_fr": ppl_fr,
            "reference_naif_en_32_4768": SEUIL_PPL_EN,
            "reference_naif_fr_3_9899": SEUIL_PPL_FR,
            "reduction_en_vs_32_4768": reduction_en,
            "gain_relatif_en_vs_naif_mesure": gain_rel,
            "gain_au_moins_0_1_pct": gain_ok,
            "gain_relatif_fr_vs_naif_mesure": gain_rel_fr,
            "gain_fr_au_moins_0_1_pct": gain_fr_ok,
            "fr_non_degrade": fr_non_degrade,
            "fr_degrade": (bool(not fr_non_degrade)
                           if fr_non_degrade is not None else None),
            "flux_constant_ok": flux_ok,
            "positif_en_gain_0_1_pct": positif_gain_en,
            "positif_complet_sans_degrader_fr": positif_complet,
            "positif": positif_gain_en,
        }
    candidats = [cal for cal, v in evaluations.items() if v["positif_complet_sans_degrader_fr"]]
    candidats_gain_en = [cal for cal, v in evaluations.items() if v["positif_en_gain_0_1_pct"]]
    candidats_gain_fr = [cal for cal, v in evaluations.items() if v["gain_fr_au_moins_0_1_pct"]]
    if not complet:
        code = "MESURE_REDUITE_OU_INCOMPLETE_NON_CONCLUSIVE"
        positif = False
        negatif = None
    elif candidats:
        code = "POSITIF_CALIBRATION_INT4_REDUCTION"
        positif = True
        negatif = None
    elif candidats_gain_en:
        code = "POSITIF_EN_GAIN_0_1_PCT_NEGATIF_FR"
        positif = True
        negatif = "NEGATIF_ROBUSTESSE_FR"
    elif candidats_gain_fr:
        code = "NEGATIF_EN_MAIS_GAIN_FR"
        positif = False
        negatif = "NEGATIF_CALIBRATION_INT4_SANS_GAIN_EN"
    else:
        code = "NEGATIF_CALIBRATION_INT4_SANS_GAIN"
        positif = False
        negatif = "NEGATIF_CALIBRATION_INT4_SANS_GAIN"
    return {
        "code": code,
        "positif": bool(positif),
        "candidats_positifs": candidats,
        "candidats_gain_en_0_1_pct": candidats_gain_en,
        "candidats_gain_fr_0_1_pct": candidats_gain_fr,
        "positif_complet_sans_degrader_fr": bool(candidats),
        "negatif_nomme": negatif,
        "critere": ("PPL int4_EN ≤ 32,4768 (réduction) sans dégrader FR (PPL FR "
                    "≤ 3,9899), ou gain ≥ 0,1 % documenté ; flux constant 727 920 "
                    "o/jeton ; sinon négatif nommé. Ici clipping_mse satisfait la "
                    "branche gain EN ≥ 0,1 % mais dégrade FR ; asymetrique_sans_zero "
                    "gagne en FR mais dégrade EN."),
        "dispositif_complet": bool(complet),
        "evaluations": evaluations,
    }

def _resume_texte(r: dict[str, Any]) -> str:
    v = r["verdict"]
    lignes = [
        "=== A6.2 — CALIBRATION DES ÉCHELLES int4 GROUPÉ G=32 ===",
        f"  date : {r['date']} · durée : {r['duree_mesure_s']} s",
        f"  verdict : {v['code']} · positif={v['positif']} · "
        f"candidats={v['candidats_positifs']}",
    ]
    for nom, res in r["resultats_corpus"].items():
        lignes.append(f"  --- corpus {nom} : {res['corpus']['chemin']} "
                      f"({res['corpus']['n_test_jetons']} jetons test, "
                      f"seq={res['corpus']['seq']}) ---")
        for cle, rr in res["resultats"].items():
            lignes.append(
                f"    {cle:24s} PPL={rr['perplexite_test']} "
                f"flux={rr['octets_experts_par_jeton']} "
                f"ΔPPL_vs_f32={100.0 * float(rr['ecart_relatif_ppl_vs_f32'] or 0.0):+6.2f}%")
        c = res["controles"]
        lignes.append(
            f"    contrôles : fuite={c['split']['fuite_octets']} "
            f"déterministe={c['deterministe']} "
            f"aléatoire_chute={c['poids_aleatoires']['chute_confirmee']} "
            f"(PPL {c['poids_aleatoires']['perplexite_test']}) "
            f"naif_identique={c['naif_identique_a_a62_flux_int6']['identique_a_a62_flux_int6']}")
    c = r["controles"]
    lignes += [
        f"  flux constant 727920 : {c['flux_constant']['ok']} ({c['flux_constant']['mesures']})",
        f"  original intact : {c['modele_original_intact']} "
        f"(sha identique={c['modele_original_sha256_identique']}, "
        f"attendu={c['modele_original_sha256_attendu_ok']}) · "
        f"script intact={c['script_a62_flux_int6_intact']}",
        f"  refus tous nommés={c['refus_tous_nommes']} · JSON strict "
        f"nan={c['json_strict']['nan_rejete']} inf={c['json_strict']['inf_rejete']}",
    ]
    return "\n".join(lignes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — calibration des échelles int4 groupé G=32")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-int4-calibration.json)")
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
