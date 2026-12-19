#!/usr/bin/env python3
"""a62_int4_alpha.py — A6.2 : compromis par alpha fixe de clipping int4 groupé G=32.

Suite de `tools/a62_int4_calibration.py` : `clipping_mse` (alpha choisi par groupe
selon la MSE) gagne en PPL test EN mais dégrade FR ; l'asymétrique fait l'inverse.
On teste ici un compromis simple : UN alpha fixe pour tout le modèle,
alpha ∈ {0.80, 0.85, 0.90, 0.95, 1.00}, avec la même convention de quantification
que l'outil existant pour chaque groupe de 32 poids :

    scale = alpha * max_abs / 7   (expression float de clipping_mse)
    q     = clamp(round(x / scale), -7, 7)     (groupe nul -> 0)
    deq   = q * scale

Groupes contigus de G poids dans chaque tranche d'expert de chaque tenseur d'expert
(dernier groupe partiel complété par des zéros), une échelle f32 par groupe, pas de
zéro-point. Pour alpha = 1.00, la quantification délègue à `a62_flux_int6` (échelle
max_abs / 7) afin de reproduire le naïf bit-à-bit ; la convention est identique.

La PPL test utilise le même mètre que `tools/a62_flux_int6.py` (politique apprise
top-1 k=1, tranches 0/2048, 10000/512, 20000/1024, seq 128, boucle fermée).
Pré-enregistrement : work/a62-alpha/preregistrement.md (écrit avant mesure).
Aucun fichier existant n'est modifié, aucun commit.

Usage :
  ~/gpu-env/bin/python tools/a62_int4_alpha.py --mesure \\
      --json reports/a6.2-int4-alpha.json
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
import tools.a62_int4_calibration as cal  # noqa: E402

SCHEMA = "drave.a6.2-int4-alpha"
VERSION = 1
LIGNE = "A6.2"
BITS = 4
GROUPE = 32
ALPHAS = (0.80, 0.85, 0.90, 0.95, 1.00)
CANDIDATS = tuple(a for a in ALPHAS if abs(a - 1.0) > 1e-12)
MODELE_DEFAUT = a62.MODELE_DEFAUT
CORPUS_EN = RACINE / "data/corpus_en_val.txt"
CORPUS_FR = RACINE / "data/corpus_fr_val.txt"
JSON_DEFAUT = RACINE / "reports/a6.2-int4-alpha.json"
DOSSIER_TRAVAIL = RACINE / "work/a62-alpha"
PREREGISTREMENT = DOSSIER_TRAVAIL / "preregistrement.md"
SCRIPT_FLUX = RACINE / "tools/a62_flux_int6.py"
SCRIPT_CAL = RACINE / "tools/a62_int4_calibration.py"
SHA_MODELE_ATTENDU = cal.SHA_MODELE_ATTENDU
PPL_F32_EN_ATTENDUE = cal.PPL_F32_EN_ATTENDUE
PPL_NAIF_EN_ATTENDUE = cal.PPL_NAIF_EN_ATTENDUE
PPL_F32_FR_ATTENDUE = cal.PPL_F32_FR_ATTENDUE
PPL_NAIF_FR_ATTENDUE = cal.PPL_NAIF_FR_ATTENDUE
FLUX_ATTENDU = cal.FLUX_ATTENDU
TOLERANCE_NAIF = 1e-4
TOLERANCE_F32 = 1e-4

RefusQuant = q.RefusQuant


def _sha256(chemin: pathlib.Path) -> str:
    return hashlib.sha256(pathlib.Path(chemin).read_bytes()).hexdigest()


def _rel(p: pathlib.Path) -> str:
    pp = pathlib.Path(p)
    try:
        return str(pp.resolve().relative_to(RACINE.resolve()))
    except Exception:
        return str(pp)


def valider_alpha(alpha: Any) -> float:
    if isinstance(alpha, bool):
        raise RefusQuant("ALPHA_INVALIDE", str(alpha))
    try:
        x = float(alpha)
    except Exception as exc:  # noqa: BLE001
        raise RefusQuant("ALPHA_INVALIDE", str(alpha)) from exc
    if not math.isfinite(x) or x <= 0.0 or x > 1.0:
        raise RefusQuant("ALPHA_INVALIDE", str(alpha))
    return x


def cle_alpha(alpha: Any) -> str:
    return f"alpha_{valider_alpha(alpha):.2f}"


# --------------------------------------------------------------- quantification

def quantifier_groupes_1d_alpha(x: torch.Tensor, bits: int = BITS, G: int = GROUPE,
                                alpha: float = 1.0, nom: str = ""
                                ) -> tuple[torch.Tensor, list[float]]:
    """Quantifie un vecteur par groupes G avec échelle = alpha*max_abs/qmax."""
    b = f6.valider_bits(bits)
    g = f6.valider_groupe(G)
    a = valider_alpha(alpha)
    if a == 1.0:
        return f6.quantifier_groupes_1d(x, b, g, nom=nom)
    if not isinstance(x, torch.Tensor):
        raise RefusQuant("TYPE_INVALIDE", f"{nom}: {type(x).__name__}")
    if x.numel() == 0:
        raise RefusQuant("TENSEUR_VIDE", nom)
    v = x.detach().to(dtype=torch.float32).reshape(-1).contiguous()
    if not torch.isfinite(v).all():
        raise RefusQuant("VALEUR_NON_FINIE", nom)
    qmax = float(f6.qmax_pour_bits(b))
    n = int(v.numel())
    reste = n % g
    pad = (g - reste) if reste else 0
    vp = torch.cat([v, torch.zeros(pad, dtype=torch.float32, device=v.device)]) if pad else v
    groupes = vp.reshape(-1, g)
    max_abs = groupes.abs().amax(dim=1)
    echelles_t = max_abs * (a / qmax)
    denom = torch.where(echelles_t > 0, echelles_t, torch.ones_like(echelles_t))
    actif = (echelles_t > 0)[:, None]
    sans_echelle = torch.where(actif, groupes / denom[:, None],
                               torch.zeros_like(groupes))
    qv = torch.round(sans_echelle).clamp(-qmax, qmax)
    deq = (qv * echelles_t[:, None]).reshape(-1)[:n].to(dtype=torch.float32)
    echelles = [float(e) for e in echelles_t.detach().cpu().tolist()]
    return deq, echelles


def quantifier_tenseur_alpha(t: torch.Tensor, bits: int = BITS, G: int = GROUPE,
                             alpha: float = 1.0, nom: str = "",
                             ne: int | None = None
                             ) -> tuple[torch.Tensor, list[float]]:
    """Quantifie chaque tranche d'expert (axe q._axe_expert(nom)) par groupes de G."""
    b = f6.valider_bits(bits)
    g = f6.valider_groupe(G)
    a = valider_alpha(alpha)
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
    if a == 1.0:
        return f6.quantifier_tenseur_groupes(t, b, g, nom=nom, ne=ne)
    morceaux: list[torch.Tensor] = []
    echelles: list[float] = []
    for ch in torch.chunk(t32, ne, dim=axe):
        deq, ech = quantifier_groupes_1d_alpha(ch.contiguous(), b, g, a, nom=nom)
        morceaux.append(deq.reshape(tuple(ch.shape)))
        echelles.extend(ech)
    return torch.cat(morceaux, dim=axe), echelles


def quantifier_modele_alpha(modele: a62.ModeleDRVM, alpha: float,
                            bits: int = BITS, G: int = GROUPE
                            ) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
    """Copie le modèle et quantifie ses 30 tenseurs d'experts avec un alpha fixe."""
    b = f6.valider_bits(bits)
    g = f6.valider_groupe(G)
    a = valider_alpha(alpha)
    copie = q.copier_modele(modele)
    erreurs: list[float] = []
    erreurs_rel: list[float] = []
    echelles_toutes: list[float] = []
    n_tenseurs = 0
    for noms in q.tenseurs_experts_par_bloc(modele):
        for nom in noms:
            orig = modele.t[nom]
            deq, echelles = quantifier_tenseur_alpha(orig, b, g, a, nom=nom,
                                                     ne=modele.ne)
            copie.t[nom] = deq.to(device=copie.device)
            diff = (deq.detach().cpu().float() - orig.detach().cpu().float()).abs()
            erreurs.append(float(diff.max().item()) if diff.numel() else 0.0)
            denom = float(orig.detach().abs().max().item())
            erreurs_rel.append(float(diff.max().item()) / denom if denom > 0 else 0.0)
            echelles_toutes.extend(float(x) for x in echelles)
            n_tenseurs += 1
    stats: dict[str, Any] = {
        "schema": f"int{b}_g{g}_alpha_{a:.2f}",
        "methode": "alpha_fixe",
        "alpha": float(a),
        "bits_par_parametre": b,
        "G": g,
        "n_tenseurs_experts": n_tenseurs,
        "n_echelles": len(echelles_toutes),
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


# --------------------------------------------------------------------- refus

def tester_refus() -> dict[str, Any]:
    refus: dict[str, Any] = {}

    def _tenter(nom: str, fn: Callable[[], Any]) -> None:
        try:
            fn()
            refus[nom] = {"statut": "ACCEPTE", "code": None}
        except RefusQuant as exc:
            refus[nom] = {"statut": "REFUS", "code": exc.code, "message": exc.message}
        except Exception as exc:  # noqa: BLE001
            refus[nom] = {"statut": "EXCEPTION", "code": type(exc).__name__,
                          "message": str(exc)}

    x = torch.linspace(-2.0, 2.0, 64)
    _tenter("alpha_zero", lambda: quantifier_groupes_1d_alpha(x, 4, 32, 0.0))
    _tenter("alpha_negatif", lambda: quantifier_groupes_1d_alpha(x, 4, 32, -0.5))
    _tenter("alpha_superieur_1", lambda: quantifier_groupes_1d_alpha(x, 4, 32, 1.01))
    _tenter("alpha_nan", lambda: quantifier_groupes_1d_alpha(x, 4, 32, float("nan")))
    _tenter("alpha_inf", lambda: quantifier_groupes_1d_alpha(x, 4, 32, float("inf")))
    _tenter("alpha_bool", lambda: quantifier_groupes_1d_alpha(x, 4, 32, True))
    _tenter("alpha_none", lambda: quantifier_groupes_1d_alpha(x, 4, 32, None))
    _tenter("bits_invalide", lambda: quantifier_groupes_1d_alpha(x, 3, 32, 0.9))
    _tenter("groupe_invalide", lambda: quantifier_groupes_1d_alpha(x, 4, 0, 0.9))
    _tenter("type_invalide", lambda: quantifier_groupes_1d_alpha([1.0], 4, 32, 0.9))
    _tenter("tenseur_vide", lambda: quantifier_groupes_1d_alpha(
        torch.zeros(0), 4, 32, 0.9))
    _tenter("valeur_non_finie", lambda: quantifier_groupes_1d_alpha(
        torch.tensor([1.0, float("nan")]), 4, 32, 0.9))
    _tenter("ne_invalide", lambda: quantifier_tenseur_alpha(
        torch.ones((4, 4)), 4, 32, 0.9, nom="blocks.0.ffn.gate.weight", ne=None))
    _tenter("divisibilite_expert", lambda: quantifier_tenseur_alpha(
        torch.ones((3, 4)), 4, 32, 0.9, nom="blocks.0.ffn.gate.weight", ne=2))
    _tenter("axe_expert_inconnu", lambda: quantifier_tenseur_alpha(
        torch.ones((4, 4)), 4, 32, 0.9, nom="blocks.0.router.weight", ne=2))

    nan_rejete = False
    inf_rejete = False
    try:
        a62.json_strict({"x": float("nan")})
    except ValueError:
        nan_rejete = True
    try:
        a62.json_strict({"x": float("inf")})
    except ValueError:
        inf_rejete = True
    a62.json_strict({"ok": [1, 2.5, "x"]})
    return {
        "refus": refus,
        "refus_tous_nommes": bool(all(v["statut"] not in ("ACCEPTE", "EXCEPTION")
                                      for v in refus.values())),
        "json_strict": {"nan_rejete": nan_rejete, "inf_rejete": inf_rejete,
                        "serialisation_stricte": True},
    }


# ------------------------------------------------------------------ mesure

def _mesurer_corpus(modele: a62.ModeleDRVM, corpus_chemin: pathlib.Path,
                    alphas: tuple[float, ...] = ALPHAS,
                    n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
                    seq: int = 128, epochs: int = 250, lr: float = 0.05,
                    l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
                    offsets: tuple[int, int, int] = (0, 10_000, 20_000),
                    device: str = "cpu", seed: int = 20261218,
                    ppl_f32_attendue: float | None = None,
                    ppl_naif_attendue: float | None = None) -> dict[str, Any]:
    """Mesure un corpus : politique top-1 k=1, PPL test f32, naïf et chaque alpha."""
    t0 = time.perf_counter()
    alphas = tuple(sorted(valider_alpha(a) for a in alphas))
    if not alphas or len(set(alphas)) != len(alphas):
        raise RefusQuant("ALPHAS_INVALIDE", str(alphas))
    if not pathlib.Path(corpus_chemin).exists():
        raise RefusQuant("CORPUS_ABSENT", str(corpus_chemin))
    if n_train % seq or n_dev % seq or n_test % seq:
        raise RefusQuant("TAILLE_NON_MULTIPLE_SEQ",
                         f"{n_train}/{n_dev}/{n_test} seq={seq}")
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

    cles_alpha = [cle_alpha(a) for a in alphas]
    cles = ["f32", "naif"] + cles_alpha + ["poids_aleatoires"]
    modeles: dict[str, a62.ModeleDRVM] = {"f32": modele}
    stats_modeles: dict[str, dict[str, Any]] = {}
    m_naif, st_naif = f6.quantifier_modele_groupes(modele, BITS, GROUPE)
    modeles["naif"] = m_naif
    stats_modeles["naif"] = st_naif
    for a, cle in zip(alphas, cles_alpha):
        modeles[cle], stats_modeles[cle] = quantifier_modele_alpha(
            modele, a, BITS, GROUPE)
    m_rand, stats_rand = q.degrader_poids_aleatoires(modele, seed=424242)
    modeles["poids_aleatoires"] = m_rand

    ecart_naif_a62 = 0.0
    for noms in q.tenseurs_experts_par_bloc(modele):
        for nom in noms:
            diff = (modeles["naif"].t[nom] - m_naif.t[nom]).abs()
            ecart_naif_a62 = max(ecart_naif_a62,
                                 float(diff.max().item()) if diff.numel() else 0.0)
    controle_alpha1: dict[str, Any] = {}
    for a, cle in zip(alphas, cles_alpha):
        if abs(a - 1.0) <= 1e-12:
            ecart = 0.0
            for noms in q.tenseurs_experts_par_bloc(modele):
                for nom in noms:
                    diff = (modeles[cle].t[nom] - m_naif.t[nom]).abs()
                    ecart = max(ecart, float(diff.max().item()) if diff.numel() else 0.0)
            controle_alpha1 = {
                "cle": cle,
                "ecart_max_vs_naif_a62_flux_int6": float(ecart),
                "identique_bit_a_bit": bool(ecart == 0.0),
            }

    pol_fn = a62.politique_apprise(pol_etat, 1)
    region_test = slices["region"]["test"]
    ppls = {cle: a62.eval_perplexite(modeles[cle], region_test, seq, pol_fn)
            for cle in cles}

    nom_det = q.tenseurs_experts_par_bloc(modele)[0][0]
    determinisme: dict[str, Any] = {}
    for a, cle in zip(alphas, cles_alpha):
        m2, st2 = quantifier_modele_alpha(modele, a, BITS, GROUPE)
        ecart = 0.0
        for noms in q.tenseurs_experts_par_bloc(modele):
            for nom in noms:
                diff = (modeles[cle].t[nom] - m2.t[nom]).abs()
                ecart = max(ecart, float(diff.max().item()) if diff.numel() else 0.0)
        q1, s1 = quantifier_tenseur_alpha(modele.t[nom_det], BITS, GROUPE, a,
                                          nom=nom_det, ne=modele.ne)
        q2, s2 = quantifier_tenseur_alpha(modele.t[nom_det], BITS, GROUPE, a,
                                          nom=nom_det, ne=modele.ne)
        ecart_t = float((q1 - q2).abs().max().item()) if q1.numel() else 0.0
        p2 = a62.eval_perplexite(m2, region_test, seq, pol_fn)
        ppl1 = ppls[cle]["perplexite"]
        ppl2 = p2["perplexite"]
        determinisme[cle] = {
            "alpha": float(a),
            "ecart_max_quantification_2_passes": float(ecart),
            "ecart_max_premier_tenseur_2_passes": ecart_t,
            "echelles_identiques_2_passes": bool(s1 == s2),
            "stats_identiques_2_passes": bool(stats_modeles[cle] == st2),
            "ppl_passe1": ppl1,
            "ppl_passe2": ppl2,
            "ecart_ppl": (round(abs(float(ppl1) - float(ppl2)), 8)
                          if ppl1 is not None and ppl2 is not None else None),
            "deterministe": bool(ecart == 0.0 and ecart_t == 0.0 and s1 == s2
                                 and ppl1 == ppl2 and stats_modeles[cle] == st2),
        }

    ref_ppl = float(ppls["f32"]["perplexite"])
    ref_naif = float(ppls["naif"]["perplexite"])
    resultats: dict[str, Any] = {}
    for cle in cles:
        r = ppls[cle]
        ppl_val = r["perplexite"]
        ecart_rel = (round((float(ppl_val) - ref_ppl) / ref_ppl, 6)
                     if ppl_val is not None and ref_ppl > 0 else None)
        ecart_naif = (round((float(ppl_val) - ref_naif) / ref_naif, 6)
                      if ppl_val is not None and ref_naif > 0 else None)
        delta_naif = (round(ref_naif - float(ppl_val), 4)
                      if ppl_val is not None else None)
        if cle in cles_alpha:
            a_val = alphas[cles_alpha.index(cle)]
            resultats[cle] = {
                "description": (f"int4 G=32, alpha fixe {a_val:.2f} "
                                f"(échelle {a_val:.2f}*max_abs/7), politique apprise top-1"),
                "methode_calibration": "alpha_fixe",
                "alpha": float(a_val),
                "schema_quantification": f"int{BITS}_g{GROUPE}_alpha_{a_val:.2f}",
                "bits_par_parametre": BITS,
                "G": GROUPE,
                "mode_politique": "appris",
                "k_experts_par_jeton_par_bloc": 1,
                "experts_par_jeton_total": int(modele.nb),
                "octets_experts_par_jeton": int(flux),
                "flux_constant_attendu": FLUX_ATTENDU,
                "flux_constant_ok": bool(flux == FLUX_ATTENDU),
                "perplexite_test": ppl_val,
                "nll_moyen_test": r["nll_moyen"],
                "tokens_test": r["tokens"],
                "ecart_relatif_ppl_vs_f32": ecart_rel,
                "ecart_relatif_ppl_vs_naif": ecart_naif,
                "gain_abs_vs_naif": delta_naif,
                "reference_f32_du_run": ref_ppl,
                "reference_naif_du_run": ref_naif,
                "stats_quantification": stats_modeles[cle],
            }
        elif cle == "naif":
            resultats[cle] = {
                "description": "int4 G=32 naïf (échelle max_abs/7), politique apprise top-1",
                "methode_calibration": "naif",
                "alpha": None,
                "schema_quantification": f"int{BITS}_g{GROUPE}_naif",
                "bits_par_parametre": BITS,
                "G": GROUPE,
                "mode_politique": "appris",
                "k_experts_par_jeton_par_bloc": 1,
                "experts_par_jeton_total": int(modele.nb),
                "octets_experts_par_jeton": int(flux),
                "flux_constant_attendu": FLUX_ATTENDU,
                "flux_constant_ok": bool(flux == FLUX_ATTENDU),
                "perplexite_test": ppl_val,
                "nll_moyen_test": r["nll_moyen"],
                "tokens_test": r["tokens"],
                "ecart_relatif_ppl_vs_f32": ecart_rel,
                "ecart_relatif_ppl_vs_naif": 0.0,
                "gain_abs_vs_naif": 0.0,
                "reference_f32_du_run": ref_ppl,
                "reference_naif_du_run": ref_naif,
                "stats_quantification": stats_modeles["naif"],
            }
        elif cle == "f32":
            resultats[cle] = {
                "description": "référence f32, politique apprise top-1 k=1",
                "methode_calibration": None,
                "alpha": None,
                "schema_quantification": "f32",
                "bits_par_parametre": 32,
                "G": None,
                "mode_politique": "appris",
                "k_experts_par_jeton_par_bloc": 1,
                "experts_par_jeton_total": int(modele.nb),
                "octets_experts_par_jeton": int(flux_top1_f32),
                "flux_constant_attendu": None,
                "flux_constant_ok": None,
                "perplexite_test": ppl_val,
                "nll_moyen_test": r["nll_moyen"],
                "tokens_test": r["tokens"],
                "ecart_relatif_ppl_vs_f32": 0.0,
                "ecart_relatif_ppl_vs_naif": ecart_naif,
                "gain_abs_vs_naif": delta_naif,
                "reference_f32_du_run": ref_ppl,
                "reference_naif_du_run": ref_naif,
            }
        else:
            resultats[cle] = {
                "description": ("contrôle négatif : poids d'experts aléatoires, "
                                "politique apprise top-1"),
                "methode_calibration": None,
                "alpha": None,
                "schema_quantification": "f32",
                "bits_par_parametre": 32,
                "G": None,
                "mode_politique": "appris",
                "k_experts_par_jeton_par_bloc": 1,
                "experts_par_jeton_total": int(modele.nb),
                "octets_experts_par_jeton": int(flux_top1_f32),
                "flux_constant_attendu": None,
                "flux_constant_ok": None,
                "perplexite_test": ppl_val,
                "nll_moyen_test": r["nll_moyen"],
                "tokens_test": r["tokens"],
                "ecart_relatif_ppl_vs_f32": ecart_rel,
                "ecart_relatif_ppl_vs_naif": ecart_naif,
                "gain_abs_vs_naif": delta_naif,
                "reference_f32_du_run": ref_ppl,
                "reference_naif_du_run": ref_naif,
            }

    seuil_rand = round(ref_ppl * 1.01, 6)
    ppl_rand = ppls["poids_aleatoires"]["perplexite"]
    chute_rand = bool(ppl_rand is not None and float(ppl_rand) > seuil_rand)
    f32_ok = bool(ppl_f32_attendue is not None
                  and abs(ref_ppl - float(ppl_f32_attendue)) <= TOLERANCE_F32)
    naif_ok = bool(ppl_naif_attendue is not None
                   and abs(ref_naif - float(ppl_naif_attendue)) <= TOLERANCE_NAIF)
    alpha1_info: dict[str, Any] = {}
    if controle_alpha1:
        cle1 = str(controle_alpha1["cle"])
        ppl1 = ppls[cle1]["perplexite"]
        alpha1_info = {
            "cle": cle1,
            "perplexite_test": ppl1,
            "ppl_naif_mesuree": ref_naif,
            "ppl_naif_attendue": ppl_naif_attendue,
            "ecart_ppl_vs_naif_mesure": (round(abs(float(ppl1) - ref_naif), 8)
                                         if ppl1 is not None else None),
            "ecart_vs_attendue": (round(abs(float(ppl1) - float(ppl_naif_attendue)), 8)
                                  if ppl1 is not None and ppl_naif_attendue is not None
                                  else None),
            "reproduit_naif_1e_4": bool(
                ppl1 is not None and ppl_naif_attendue is not None
                and abs(float(ppl1) - float(ppl_naif_attendue)) <= TOLERANCE_NAIF),
            "identique_bit_a_bit_a62_flux_int6": bool(
                controle_alpha1["identique_bit_a_bit"]),
        }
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
            "calcule_sur_taille_reduite": bool(
                n_train != 2048 or n_dev != 512 or n_test != 1024
                or seq != 128 or epochs != 250),
        },
        "alpha_1_00_reproduit_naif": alpha1_info,
        "determinisme": determinisme,
        "deterministe": bool(all(v["deterministe"] for v in determinisme.values())),
        "poids_aleatoires": {
            "perplexite_test": ppl_rand,
            "chute_confirmee": chute_rand,
            "critere": f"PPL_poids_aleatoires > {seuil_rand} (1,01 × PPL f32 {ref_ppl})",
            "stats": stats_rand,
        },
        "naif_identique_a_a62_flux_int6": {
            "ecart_max_vs_a62_flux_int6": float(ecart_naif_a62),
            "identique_a_a62_flux_int6": bool(ecart_naif_a62 == 0.0),
            "schema_a62_flux_int6": st_naif["schema"],
            "n_echelles_a62_flux_int6": st_naif["n_echelles"],
        },
        "flux_constant": {
            "attendu": FLUX_ATTENDU,
            "mesure": int(flux),
            "ok": bool(flux == FLUX_ATTENDU),
            "formule": flux_info["formule"],
            "octets_donnees_par_jeton": flux_info["octets_donnees_par_jeton"],
            "octets_echelles_par_jeton": flux_info["octets_echelles_par_jeton"],
            "reference_top2_f32_par_jeton": int(flux_top2_f32),
            "reference_top1_f32_par_jeton": int(flux_top1_f32),
            "reference_dense_f32_par_jeton": int(flux_dense_f32),
        },
    }
    return {
        "corpus": {
            "chemin": _rel(pathlib.Path(corpus_chemin)),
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
        "controles": controles,
        "duree_mesure_s": round(float(time.perf_counter() - t0), 3),
    }


def _construire_verdict(resultats_corpus: dict[str, Any], complet: bool,
                        alphas: tuple[float, ...]) -> dict[str, Any]:
    en = resultats_corpus.get("en")
    fr = resultats_corpus.get("fr")
    evaluations: dict[str, Any] = {}
    tableau: list[dict[str, Any]] = []
    candidats_positifs: list[str] = []
    for a in alphas:
        cle = cle_alpha(a)
        candidat = bool(abs(a - 1.0) > 1e-12)
        ppl_en = (en["resultats"][cle]["perplexite_test"]
                  if en is not None and cle in en["resultats"] else None)
        ppl_fr = (fr["resultats"][cle]["perplexite_test"]
                  if fr is not None and cle in fr["resultats"] else None)
        naif_en = (en["resultats"]["naif"]["perplexite_test"]
                   if en is not None and "naif" in en["resultats"] else None)
        naif_fr = (fr["resultats"]["naif"]["perplexite_test"]
                   if fr is not None and "naif" in fr["resultats"] else None)
        en_ok = (bool(ppl_en is not None
                      and float(ppl_en) <= PPL_NAIF_EN_ATTENDUE)
                 if ppl_en is not None else None)
        fr_ok = (bool(ppl_fr is not None
                      and float(ppl_fr) <= PPL_NAIF_FR_ATTENDUE)
                 if ppl_fr is not None else None)
        flux_ok = bool(
            en is not None and fr is not None
            and en["resultats"][cle]["flux_constant_ok"]
            and fr["resultats"][cle]["flux_constant_ok"])
        gain_rel_en = (round((float(naif_en) - float(ppl_en)) / float(naif_en), 6)
                       if naif_en is not None and ppl_en is not None else None)
        gain_rel_fr = (round((float(naif_fr) - float(ppl_fr)) / float(naif_fr), 6)
                       if naif_fr is not None and ppl_fr is not None else None)
        positif = bool(complet and candidat and flux_ok and en_ok is True
                       and fr_ok is True)
        if positif:
            candidats_positifs.append(cle)
        entree = {
            "alpha": float(a),
            "cle": cle,
            "candidat": candidat,
            "perplexite_test_en": ppl_en,
            "perplexite_test_fr": ppl_fr,
            "reference_naif_en_32_4768": PPL_NAIF_EN_ATTENDUE,
            "reference_naif_fr_3_9899": PPL_NAIF_FR_ATTENDUE,
            "borne_en_ok": en_ok,
            "borne_fr_ok": fr_ok,
            "gain_relatif_en_vs_naif_mesure": gain_rel_en,
            "gain_relatif_fr_vs_naif_mesure": gain_rel_fr,
            "flux_constant_ok": flux_ok,
            "positif": positif,
        }
        evaluations[cle] = entree
        tableau.append(entree)
    if not complet:
        code = "MESURE_REDUITE_OU_INCOMPLETE_NON_CONCLUSIVE"
        positif_global = False
        negatif_nomme = None
    elif candidats_positifs:
        code = "POSITIF_ALPHA_AMELIORE_EN_ET_FR"
        positif_global = True
        negatif_nomme = None
    else:
        code = "NEGATIF_TRADE_OFF_ALPHA"
        positif_global = False
        negatif_nomme = "NEGATIF_TRADE_OFF_ALPHA"
    return {
        "code": code,
        "positif": bool(positif_global),
        "negatif_nomme": negatif_nomme,
        "alphas_positifs": candidats_positifs,
        "critere": (
            "positif si un alpha candidat dans {0.80,0.85,0.90,0.95} a PPL test EN "
            "≤ 32,4768 ET PPL test FR ≤ 3,9899 (bornes naïves, PPL arrondies 4 "
            "décimales), flux 727 920 o/jeton et contrôles valides ; alpha=1.00 est "
            "le contrôle naïf, pas un candidat ; sinon négatif nommé "
            "NEGATIF_TRADE_OFF_ALPHA. Aucun autre seuil."),
        "dispositif_complet": bool(complet),
        "evaluations": evaluations,
        "tableau": tableau,
    }


def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemins: tuple[pathlib.Path, ...] = (CORPUS_EN, CORPUS_FR),
            alphas: tuple[float, ...] = ALPHAS,
            n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
            seq: int = 128, epochs: int = 250, lr: float = 0.05,
            l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
            offsets: tuple[int, int, int] = (0, 10_000, 20_000),
            device: str = "cpu", seed: int = 20261218) -> dict[str, Any]:
    """Lance la mesure complète (EN et FR par défaut) et construit le JSON."""
    t0 = time.perf_counter()
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    modele_chemin = pathlib.Path(modele_chemin)
    if not modele_chemin.exists():
        raise RefusQuant("MODELE_ABSENT", str(modele_chemin))
    if not PREREGISTREMENT.exists():
        raise RefusQuant("PREREGISTREMENT_ABSENT", _rel(PREREGISTREMENT))
    alphas = tuple(sorted(valider_alpha(a) for a in alphas))
    if not alphas or len(set(alphas)) != len(alphas):
        raise RefusQuant("ALPHAS_INVALIDE", str(alphas))
    sha_modele_avant = _sha256(modele_chemin)
    sha_flux_avant = _sha256(SCRIPT_FLUX)
    sha_cal_avant = _sha256(SCRIPT_CAL)
    sha_prereg_avant = _sha256(PREREGISTREMENT)
    modele = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    specs = cal._specs_corpus(tuple(pathlib.Path(c) for c in corpus_chemins))
    resultats_corpus: dict[str, Any] = {}
    for nom, chemin, att_f32, att_naif in specs:
        resultats_corpus[nom] = _mesurer_corpus(
            modele, chemin, alphas=alphas, n_train=n_train, n_dev=n_dev,
            n_test=n_test, seq=seq, epochs=epochs, lr=lr,
            l2_candidats=l2_candidats, offsets=offsets, device=device, seed=seed,
            ppl_f32_attendue=att_f32, ppl_naif_attendue=att_naif)
    controles_refus = tester_refus()
    sha_modele_apres = _sha256(modele_chemin)
    sha_flux_apres = _sha256(SCRIPT_FLUX)
    sha_cal_apres = _sha256(SCRIPT_CAL)
    sha_prereg_apres = _sha256(PREREGISTREMENT)
    original_intact = bool(all(bool(torch.isfinite(t).all()) for t in modele.t.values()))
    flux_mesures = {nom: int(res["controles"]["flux_constant"]["mesure"])
                    for nom, res in resultats_corpus.items()}
    flux_ok = bool(all(v == FLUX_ATTENDU for v in flux_mesures.values())
                   and len(flux_mesures) > 0)
    complet = bool(all(not res["controles"]["reference_f32"]["calcule_sur_taille_reduite"]
                       for res in resultats_corpus.values())
                   and "en" in resultats_corpus and "fr" in resultats_corpus)
    verdict = _construire_verdict(resultats_corpus, complet, alphas)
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
        },
        "formats": {
            "alpha_fixe": (
                "int4 symétrique G=32, une échelle f32 par groupe = "
                "alpha*max(|groupe|)/7, q=clamp(round(x/scale),-7,7), "
                "déquantifié q*scale ; alpha fixe pour tout le modèle ; "
                "alpha=1.00 délègue à a62_flux_int6 (identique bit-à-bit au naïf)"),
            "naif": "int4 symétrique G=32, échelle f32 = max(|groupe|)/7",
        },
        "bits": BITS,
        "G": GROUPE,
        "alphas": list(alphas),
        "alphas_candidats": [a for a in alphas if abs(a - 1.0) > 1e-12],
        "convention_echelles": (
            "groupes contigus de G poids dans chaque tranche d'expert de chaque "
            "tenseur (dernier groupe partiel complété par des zéros) ; une échelle "
            "f32 par groupe ; pas de zéro-point ; coût = données compactées + 4 o "
            "par groupe, ×k=1, ×6 blocs"),
        "preregistrement": {
            "chemin": _rel(PREREGISTREMENT),
            "sha256": sha_prereg_avant,
            "sha256_avant": sha_prereg_avant,
            "sha256_apres": sha_prereg_apres,
            "intact": bool(sha_prereg_avant == sha_prereg_apres),
        },
        "appareil": {
            "device": str(device),
            "torch": str(torch.__version__),
            "numpy": str(np.__version__),
            "nb_threads_torch": int(torch.get_num_threads()),
        },
    }
    controles = {
        "split": {nom: res["controles"]["split"]
                  for nom, res in resultats_corpus.items()},
        "reference_f32": {nom: res["controles"]["reference_f32"]
                          for nom, res in resultats_corpus.items()},
        "alpha_1_00_reproduit_naif": {
            nom: res["controles"]["alpha_1_00_reproduit_naif"]
            for nom, res in resultats_corpus.items()},
        "alpha_1_00_tous_reproduisent_naif": bool(all(
            res["controles"]["alpha_1_00_reproduit_naif"].get("reproduit_naif_1e_4",
                                                              False)
            for res in resultats_corpus.values())),
        "determinisme": {nom: res["controles"]["determinisme"]
                         for nom, res in resultats_corpus.items()},
        "deterministe": bool(all(res["controles"]["deterministe"]
                                 for res in resultats_corpus.values())),
        "poids_aleatoires": {
            nom: {k: v for k, v in res["controles"]["poids_aleatoires"].items()
                  if k != "stats"}
            for nom, res in resultats_corpus.items()},
        "poids_aleatoires_chute_confirmee": bool(all(
            res["controles"]["poids_aleatoires"]["chute_confirmee"]
            for res in resultats_corpus.values())),
        "naif_identique_a_a62_flux_int6": {
            nom: res["controles"]["naif_identique_a_a62_flux_int6"]
            for nom, res in resultats_corpus.items()},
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
        "script_a62_flux_int6_sha256_avant": sha_flux_avant,
        "script_a62_flux_int6_sha256_apres": sha_flux_apres,
        "script_a62_flux_int6_intact": bool(sha_flux_avant == sha_flux_apres),
        "script_a62_int4_calibration_sha256_avant": sha_cal_avant,
        "script_a62_int4_calibration_sha256_apres": sha_cal_apres,
        "script_a62_int4_calibration_intact": bool(sha_cal_avant == sha_cal_apres),
        "preregistrement_intact": bool(sha_prereg_avant == sha_prereg_apres),
        "refus": controles_refus["refus"],
        "refus_tous_nommes": controles_refus["refus_tous_nommes"],
        "json_strict": controles_refus["json_strict"],
        "dispositif_complet": complet,
    }
    limites = [
        "petit modèle local 11,8 M paramètres (6 blocs, 8 experts, top-2), pas le 30B",
        "1 024 jetons de test par corpus (8 séquences de 128), un seul corpus EN et un FR court",
        "politique apprise entraînée sur le modèle f32, non réentraînée pour les modèles quantifiés",
        "PTQ sans réentraînement ; alpha fixe global unique, pas de choix par groupe",
        "5 alphas seulement, sans intervalles de confiance bootstrap",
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


def _resume_texte(r: dict[str, Any]) -> str:
    v = r["verdict"]
    lignes = [
        "=== A6.2 — COMPROMIS PAR ALPHA FIXE DE CLIPPING int4 G=32 ===",
        f"  date : {r['date']} · durée : {r['duree_mesure_s']} s",
        f"  verdict : {v['code']} · positif={v['positif']} · "
        f"alphas_positifs={v['alphas_positifs']}",
    ]
    for nom, res in r["resultats_corpus"].items():
        lignes.append(f"  --- corpus {nom} : {res['corpus']['chemin']} "
                      f"({res['corpus']['n_test_jetons']} jetons test, "
                      f"seq={res['corpus']['seq']}) ---")
        for cle, rr in res["resultats"].items():
            lignes.append(
                f"    {cle:20s} PPL={rr['perplexite_test']} "
                f"flux={rr['octets_experts_par_jeton']} "
                f"ΔPPL_vs_f32={100.0 * float(rr['ecart_relatif_ppl_vs_f32'] or 0.0):+6.2f}% "
                f"ΔPPL_vs_naif={100.0 * float(rr['ecart_relatif_ppl_vs_naif'] or 0.0):+6.2f}%")
        c = res["controles"]
        lignes.append(
            f"    contrôles : fuite={c['split']['fuite_octets']} "
            f"déterministe={c['deterministe']} "
            f"aléatoire_chute={c['poids_aleatoires']['chute_confirmee']} "
            f"(PPL {c['poids_aleatoires']['perplexite_test']}) "
            f"alpha1_reproduit_naif="
            f"{c['alpha_1_00_reproduit_naif'].get('reproduit_naif_1e_4')}")
    c = r["controles"]
    lignes += [
        f"  flux constant 727920 : {c['flux_constant']['ok']} "
        f"({c['flux_constant']['mesures']})",
        f"  original intact : {c['modele_original_intact']} "
        f"(sha identique={c['modele_original_sha256_identique']}, "
        f"attendu={c['modele_original_sha256_attendu_ok']}) · "
        f"flux intact={c['script_a62_flux_int6_intact']} · "
        f"calibration intact={c['script_a62_int4_calibration_intact']} · "
        f"prereg intact={c['preregistrement_intact']}",
        f"  refus tous nommés={c['refus_tous_nommes']} · JSON strict "
        f"nan={c['json_strict']['nan_rejete']} inf={c['json_strict']['inf_rejete']}",
    ]
    return "\n".join(lignes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — compromis par alpha fixe de clipping int4 groupé G=32")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-int4-alpha.json)")
    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
    ap.add_argument("--corpus", choices=("en", "fr", "both"), default="both")
    ap.add_argument("--n-train", type=int, default=2048)
    ap.add_argument("--n-dev", type=int, default=512)
    ap.add_argument("--n-test", type=int, default=1024)
    ap.add_argument("--seq", type=int, default=128)
    ap.add_argument("--epochs", type=int, default=250)
    ap.add_argument("--lr", type=float, default=0.05)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--seed", type=int, default=20261218)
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
                    device=args.device, seed=args.seed)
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
