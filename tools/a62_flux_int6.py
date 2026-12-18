#!/usr/bin/env python3
"""a62_flux_int6.py — A6.2 : quantification par groupes int6/int4 des experts.

Question : sur le petit MoE local `work/n2h/base-propre.drvm` (11,8 M paramètres,
6 blocs, 8 experts, top-2), la quantification **par groupes** (int6 : 6 bits/paramètre,
échelle f32 par groupe de G poids, G ∈ {16, 32, 64} ; int4 : 4 bits, G=32) des
tenseurs d'experts (gate.weight/bias, up.weight/bias, down.weight par bloc) permet-elle
d'atteindre la porte « qualité égale, coût ÷10 » vs le routeur top-2 f32 (9 317 376 o/jeton,
seuil 931 737,6) ?

Dispositif identique à A6.2 / A6.2-flux-quant :
  * modèle `work/n2h/base-propre.drvm`, corpus `data/corpus_en_val.txt`, seq 128,
    tranches disjointes train 0..2048, dev 10000..10512, test 20000..21024 ;
  * politique linéaire apprise `etat` top-1 k=1, mêmes graines/hyperparamètres ;
  * PPL test en boucle fermée (`a62.eval_perplexite`) sur copie du modèle aux
    tenseurs d'experts quantifiés (routeur et `down.bias` restent f32) ;
  * coût : par tenseur et par expert, données = ceil(n_params × bits / 8),
    échelles f32 = ceil(n_params / G) × 4 o, ×k=1, ×6 blocs ; comparaison aux
    références top-2 f32 (9 317 376) et dense f32 (37 269 504) ;
  * contrôles négatifs : int2 groupé, poids aléatoires, déterminisme de la
    quantification, original intact bit-à-bit, refus nommés, JSON strict.

HONNÊTETÉ : petit modèle 11,8 M, un seul corpus, 1 024 jetons de test, PTQ sans
calibration ni réentraînement, pas de run 30B. Ne modifie aucun fichier existant.

Usage :
  ~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json
"""
from __future__ import annotations

import argparse
import datetime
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

SCHEMA = "drave.a6.2-flux-int6"
VERSION = 1
MODELE_DEFAUT = a62.MODELE_DEFAUT
CORPUS_DEFAUT = a62.CORPUS_DEFAUT
JSON_DEFAUT = RACINE / "reports/a6.2-flux-int6.json"
DOSSIER_TRAVAIL = RACINE / "work/a62-flux-int6"

OCTETS_ECHELLE = q.OCTETS_ECHELLE
BITS_VALIDES = (2, 4, 6)
GROUPES_VALIDES = (16, 32, 64)
REGIMES_GROUPES: tuple[tuple[str, int, int, str], ...] = (
    ("int6_g16", 6, 16, "int6 par groupes de 16 poids, échelle f32 par groupe"),
    ("int6_g32", 6, 32, "int6 par groupes de 32 poids, échelle f32 par groupe"),
    ("int6_g64", 6, 64, "int6 par groupes de 64 poids, échelle f32 par groupe"),
    ("int4_g32", 4, 32, "int4 par groupes de 32 poids, échelle f32 par groupe"),
)
REGIME_NEGATIF_INT2 = ("int2_g32", 2, 32, "contrôle négatif : int2 groupé G=32, 3 niveaux -1/0/+1")

PPL_REF_ATTENDUE = 32.2952
SEUIL_QUALITE_REL = 0.01
SEUIL_PPL = round(PPL_REF_ATTENDUE * (1.0 + SEUIL_QUALITE_REL), 6)
FLUX_TOP2_F32_ATTENDU = 9_317_376
FLUX_DENSE_F32_ATTENDU = 37_269_504
FLUX_SEUIL_DIV10_TOP2 = FLUX_TOP2_F32_ATTENDU / 10.0

RefusQuant = q.RefusQuant


# ------------------------------------------------------------- validation / refus

def valider_bits(bits: Any) -> int:
    """Refuse nommément un nombre de bits hors {2, 4, 6}."""
    if isinstance(bits, bool) or not isinstance(bits, (int, np.integer)):
        raise RefusQuant("BITS_INVALIDE", f"{bits!r} (attendu entier dans {BITS_VALIDES})")
    b = int(bits)
    if b not in BITS_VALIDES:
        raise RefusQuant("BITS_INVALIDE", f"{b} (attendu dans {BITS_VALIDES})")
    return b


def valider_groupe(G: Any) -> int:
    """Refuse nommément un groupe non entier, non positif ou non puissance de 2."""
    if isinstance(G, bool) or not isinstance(G, (int, np.integer)):
        raise RefusQuant("GROUPE_INVALIDE", f"{G!r} (attendu entier puissance de 2 >= 1)")
    g = int(G)
    if g < 1 or (g & (g - 1)) != 0:
        raise RefusQuant("GROUPE_INVALIDE", f"{g} (attendu entier puissance de 2 >= 1)")
    return g


def qmax_pour_bits(bits: Any) -> int:
    """Niveau maximal symétrique : int6 -> 31, int4 -> 7, int2 -> 1."""
    b = valider_bits(bits)
    return (1 << (b - 1)) - 1


# ------------------------------------------------------- quantification groupée

def quantifier_groupes_1d(x: torch.Tensor, bits: int, G: int,
                          nom: str = "") -> tuple[torch.Tensor, list[float]]:
    """Quantifie un vecteur f32 par groupes contigus de G poids (échelle f32/groupe).

    Symétrique signé : q ∈ [-(2^(b-1)-1), +(2^(b-1)-1)], échelle = max(|groupe|)/qmax,
    déquantifié = q × échelle. Le dernier groupe peut être partiel (ceil(n/G)).
    Retourne (vecteur f32 déquantifié, liste des échelles f32 dans l'ordre des groupes).
    """
    b = valider_bits(bits)
    g = valider_groupe(G)
    if not isinstance(x, torch.Tensor):
        raise RefusQuant("TYPE_INVALIDE", f"{nom}: {type(x).__name__}")
    if x.numel() == 0:
        raise RefusQuant("TENSEUR_VIDE", nom)
    v = x.detach().to(dtype=torch.float32).reshape(-1).contiguous()
    if not torch.isfinite(v).all():
        raise RefusQuant("VALEUR_NON_FINIE", nom)
    qmax = float(qmax_pour_bits(b))
    n = int(v.numel())
    reste = n % g
    pad = (g - reste) if reste else 0
    vp = torch.cat([v, torch.zeros(pad, dtype=torch.float32, device=v.device)]) if pad else v
    groupes = vp.reshape(-1, g)
    max_abs = groupes.abs().amax(dim=1)
    echelles_t = max_abs / qmax
    denom = torch.where(echelles_t > 0, echelles_t, torch.ones_like(echelles_t))
    actif = (echelles_t > 0)[:, None]
    sans_echelle = torch.where(actif, groupes / denom[:, None],
                               torch.zeros_like(groupes))
    qv = torch.round(sans_echelle).clamp(-qmax, qmax)
    deq = (qv * echelles_t[:, None]).reshape(-1)[:n].to(dtype=torch.float32)
    echelles = [float(e) for e in echelles_t.detach().cpu().tolist()]
    return deq, echelles


def quantifier_tenseur_groupes(t: torch.Tensor, bits: int, G: int, nom: str = "",
                               ne: int | None = None) -> tuple[torch.Tensor, list[float]]:
    """Quantifie chaque tranche d'expert (axe `q._axe_expert(nom)`) par groupes de G.

    Les groupes ne traversent jamais une frontière d'expert ni de tenseur.
    Retourne (tenseur f32 déquantifié, échelles de toutes les tranches dans l'ordre).
    """
    b = valider_bits(bits)
    g = valider_groupe(G)
    if not isinstance(t, torch.Tensor):
        raise RefusQuant("TYPE_INVALIDE", f"{nom}: {type(t).__name__}")
    if t.numel() == 0:
        raise RefusQuant("TENSEUR_VIDE", nom)
    if not torch.isfinite(t).all():
        raise RefusQuant("VALEUR_NON_FINIE", nom)
    if ne is None or isinstance(ne, bool) or not isinstance(ne, (int, np.integer)) or int(ne) < 1:
        raise RefusQuant("NE_INVALIDE", str(ne))
    ne = int(ne)
    axe = q._axe_expert(nom)
    t32 = t.detach().to(dtype=torch.float32)
    if int(t32.shape[axe]) % ne != 0:
        raise RefusQuant("DIVISIBILITE_EXPERT",
                         f"{nom} shape={tuple(t32.shape)} ne={ne}")
    morceaux: list[torch.Tensor] = []
    echelles: list[float] = []
    for ch in torch.chunk(t32, ne, dim=axe):
        deq, ech = quantifier_groupes_1d(ch.contiguous(), b, g, nom=nom)
        morceaux.append(deq.reshape(tuple(ch.shape)))
        echelles.extend(ech)
    return torch.cat(morceaux, dim=axe), echelles


# --------------------------------------------------------------- formule d'octets

def parametres_experts_par_bloc(modele: a62.ModeleDRVM) -> list[int]:
    """Paramètres propres aux experts par bloc (somme des tenseurs d'experts)."""
    out: list[int] = []
    ne = int(modele.ne)
    for noms in q.tenseurs_experts_par_bloc(modele):
        total = 0
        for nom in noms:
            t = modele.t.get(nom)
            if t is None:
                raise RefusQuant("TENSEUR_ABSENT", nom)
            n = int(t.numel())
            if n % ne != 0:
                raise RefusQuant("DIVISIBILITE_EXPERT", f"{nom} : {n} non divisible par {ne}")
            total += n // ne
        out.append(total)
    return out


def octets_groupes_tenseur_expert(n_params: int, bits: int, G: int) -> dict[str, int]:
    """Coût d'un tenseur d'expert : données compactées + échelles f32 par groupe.

    donnees = ceil(n_params * bits / 8) ; echelles = ceil(n_params / G) * 4.
    """
    b = valider_bits(bits)
    g = valider_groupe(G)
    if isinstance(n_params, bool) or not isinstance(n_params, (int, np.integer)) \
            or int(n_params) < 0:
        raise RefusQuant("PARAMETRES_INVALIDES", str(n_params))
    n = int(n_params)
    donnees = (n * b + 7) // 8
    n_echelles = (n + g - 1) // g if n > 0 else 0
    echelles = n_echelles * OCTETS_ECHELLE
    return {
        "n_params": n, "bits": b, "G": g,
        "donnees": int(donnees), "n_echelles": int(n_echelles),
        "echelles": int(echelles), "total": int(donnees + echelles),
    }


def flux_groupe(modele: a62.ModeleDRVM, bits: int, G: int, k: int = 1,
                octets_top2_f32: int | None = None,
                octets_dense_f32: int | None = None) -> dict[str, Any]:
    """Flux d'experts routés par jeton, quantification par groupes de G poids.

    Convention principale : groupes par tenseur ET par tranche d'expert (les groupes
    ne traversent ni un tenseur ni un expert), somme par bloc, ×k.
    Une variante agrégée par bloc (`formule_agregee`) est aussi rapportée : elle
    fusionne les 5 tenseurs d'un expert en un seul pool (écart borné à quelques
    octets d'échelle, utile pour comparer à la formule littérale).
    """
    b = valider_bits(bits)
    g = valider_groupe(G)
    k = int(k)
    if k < 1:
        raise RefusQuant("K_INVALIDE", str(k))
    ne = int(modele.ne)
    noms_par_bloc = q.tenseurs_experts_par_bloc(modele)
    donnees_bloc: list[int] = []
    echelles_bloc: list[int] = []
    n_echelles_bloc: list[int] = []
    donnees_agregees_bloc: list[int] = []
    echelles_agregees_bloc: list[int] = []
    for noms in noms_par_bloc:
        d = e = nn = n_pool = 0
        for nom in noms:
            t = modele.t.get(nom)
            if t is None:
                raise RefusQuant("TENSEUR_ABSENT", nom)
            n = int(t.numel())
            if n % ne != 0:
                raise RefusQuant("DIVISIBILITE_EXPERT",
                                 f"{nom} : {n} non divisible par {ne}")
            n_exp = n // ne
            info = octets_groupes_tenseur_expert(n_exp, b, g)
            d += info["donnees"]
            e += info["echelles"]
            nn += info["n_echelles"]
            n_pool += n_exp
        donnees_bloc.append(d)
        echelles_bloc.append(e)
        n_echelles_bloc.append(nn)
        donnees_agregees_bloc.append((n_pool * b + 7) // 8)
        echelles_agregees_bloc.append(((n_pool + g - 1) // g) * OCTETS_ECHELLE)
    octets_donnees = int(k * sum(donnees_bloc))
    octets_echelles = int(k * sum(echelles_bloc))
    flux = int(octets_donnees + octets_echelles)
    flux_agrege = int(k * (sum(donnees_agregees_bloc) + sum(echelles_agregees_bloc)))
    octets_top2 = int(octets_top2_f32 if octets_top2_f32 is not None
                      else a62.flux_par_jeton(modele.octets_experts_bloc, 2))
    octets_dense = int(octets_dense_f32 if octets_dense_f32 is not None
                       else a62.flux_par_jeton(modele.octets_experts_bloc, ne))
    octets_top1 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 1))
    n_params_effectifs = int(k * sum(parametres_experts_par_bloc(modele)))
    return {
        "schema": f"int{b}_g{g}",
        "bits_par_parametre": b,
        "G": g,
        "echelle": "par_groupe",
        "octets_echelle": OCTETS_ECHELLE,
        "k_experts_par_jeton_par_bloc": k,
        "experts_par_jeton_total": int(k * modele.nb),
        "convention_echelles": "par tenseur d'expert et par tranche d'expert, groupes de G poids contigus",
        "parametres_experts_par_bloc": parametres_experts_par_bloc(modele),
        "n_echelles_par_expert_par_bloc": n_echelles_bloc,
        "octets_donnees_par_expert_par_bloc": donnees_bloc,
        "octets_echelles_par_expert_par_bloc": echelles_bloc,
        "octets_donnees_par_jeton": octets_donnees,
        "octets_echelles_par_jeton": octets_echelles,
        "octets_experts_par_jeton": flux,
        "bits_effectifs_par_parametre": round(8.0 * flux / max(1, n_params_effectifs), 4),
        "reference_top2_f32_par_jeton": octets_top2,
        "reference_dense_f32_par_jeton": octets_dense,
        "reference_top1_f32_par_jeton": octets_top1,
        "reduction_flux_vs_top2_f32": round(float(octets_top2) / float(flux), 4),
        "reduction_flux_vs_dense_f32": round(float(octets_dense) / float(flux), 4),
        "reduction_flux_vs_top1_f32": round(float(octets_top1) / float(flux), 4),
        "formule": "flux = k * somme_blocs(somme_tenseurs(ceil(n_exp*bits/8) + ceil(n_exp/G)*4))",
        "formule_agregee": {
            "description": "variante littérale : les 5 tenseurs d'un expert par bloc sont agrégés en un pool",
            "donnees_par_expert_par_bloc": donnees_agregees_bloc,
            "echelles_par_expert_par_bloc": echelles_agregees_bloc,
            "octets_experts_par_jeton": flux_agrege,
            "reduction_flux_vs_top2_f32": round(float(octets_top2) / float(flux_agrege), 4),
        },
    }


# ------------------------------------------------------ modèle quantifié groupé

def quantifier_modele_groupes(modele: a62.ModeleDRVM, bits: int, G: int) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
    """Copie le modèle et quantifie ses 30 tenseurs d'experts par groupes de G poids."""
    b = valider_bits(bits)
    g = valider_groupe(G)
    m = q.copier_modele(modele)
    erreurs: list[float] = []
    erreurs_rel: list[float] = []
    echelles_toutes: list[float] = []
    n_tenseurs = 0
    for noms in q.tenseurs_experts_par_bloc(modele):
        for nom in noms:
            orig = modele.t[nom]
            deq, echelles = quantifier_tenseur_groupes(orig, b, g, nom=nom, ne=modele.ne)
            m.t[nom] = deq.to(device=m.device)
            diff = (deq.detach().cpu().float() - orig.detach().cpu().float()).abs()
            erreurs.append(float(diff.max().item()) if diff.numel() else 0.0)
            denom = float(orig.detach().abs().max().item())
            erreurs_rel.append(float(diff.max().item()) / denom if denom > 0 else 0.0)
            echelles_toutes.extend(float(x) for x in echelles)
            n_tenseurs += 1
    stats = {
        "schema": f"int{b}_g{g}",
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
    return m, stats


# ------------------------------------------------------------------ utilitaires

def _ic_delta(nll_a: np.ndarray, nll_ref: np.ndarray, nom: str, n_boot: int,
              seed: int) -> dict[str, float]:
    if len(nll_a) != len(nll_ref):
        raise RefusQuant("LONGUEURS_INCOHERENTES", f"{len(nll_a)} != {len(nll_ref)}")
    diff = np.asarray(nll_a, dtype=np.float64) - np.asarray(nll_ref, dtype=np.float64)
    graine_nom = sum((i + 1) * ord(c) for i, c in enumerate(nom))
    return a62.bootstrap_ic(diff, n_boot=int(n_boot), seed=int(seed) + graine_nom % 10_000)


def _fidelite_apprise_test(modele: a62.ModeleDRVM, donnees_test: dict[str, np.ndarray],
                           pol: a62.PolitiqueApprise, k: int) -> dict[str, Any]:
    choix_blocs = []
    for b in range(modele.nb):
        h = torch.from_numpy(donnees_test["H"][:, b, :])
        feat = a62.features_etat(h, torch.from_numpy(donnees_test["P"]))
        ch = torch.topk(feat @ pol.Ws[b] + pol.Bs[b], int(k), dim=-1).indices.numpy()
        choix_blocs.append(ch.astype(np.int64))
    choix = np.concatenate(choix_blocs, axis=0)
    oracle = np.concatenate([donnees_test["O"][:, b, :] for b in range(modele.nb)], axis=0)
    return a62.fidelite(choix, oracle, int(k), modele.ne)


# --------------------------------------------------------------------- mesure

def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
            n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
            seq: int = 128, epochs: int = 250, lr: float = 0.05,
            l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
            offsets: tuple[int, int, int] = (0, 10_000, 20_000),
            device: str = "cpu", seed: int = 20261218,
            n_boot: int = 1000) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    for chemin, code in ((modele_chemin, "MODELE_ABSENT"), (corpus_chemin, "CORPUS_ABSENT")):
        if not pathlib.Path(chemin).exists():
            raise RefusQuant(code, str(chemin))
    if n_train % seq or n_dev % seq or n_test % seq:
        raise RefusQuant("TAILLE_NON_MULTIPLE_SEQ", f"{n_train}/{n_dev}/{n_test} seq={seq}")
    if n_train <= 0 or n_dev <= 0 or n_test <= 0 or seq < 2:
        raise RefusQuant("TAILLE_INVALIDE", f"{n_train}/{n_dev}/{n_test}/{seq}")

    import hashlib
    sha_avant = hashlib.sha256(pathlib.Path(modele_chemin).read_bytes()).hexdigest()
    modele = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    corpus = pathlib.Path(corpus_chemin).read_bytes()
    slices = a62.decouper_slices(corpus, n_train, n_dev, n_test, offsets)
    fuite = a62.verifier_splits(slices["offsets_octets"])
    if fuite != 0:
        raise RefusQuant("FUITE_SPLIT", str(fuite))

    # --- collecte (états oracle du modèle f32) et politique apprise ---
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
    fid_appris = _fidelite_apprise_test(modele, te, pol_etat, 1)

    # --- déterminisme : réentraînement bloc 0 + quantification répétée ---
    l2_ref = float(p_etat["l2"] if p_etat["l2"] is not None else 1e-4)
    X0 = a62.features_etat(torch.from_numpy(tr["H"][:, 0, :]), torch.from_numpy(tr["P"]))
    C0 = torch.softmax(torch.from_numpy(tr["L"][:, 0, :]), dim=-1)
    W0a, b0a = a62.entrainer_lineaire(X0, C0, l2_ref, epochs, lr, seed)
    W0b, b0b = a62.entrainer_lineaire(X0, C0, l2_ref, epochs, lr, seed)
    ecart_det_politique = float(max((W0a - W0b).abs().max().item(),
                                    (b0a - b0b).abs().max().item()))
    nom_det = q.tenseurs_experts_par_bloc(modele)[0][0]
    ecarts_quant: dict[str, float] = {}
    deterministe_quant = True
    for nom_r, bits_r, G_r, _d in REGIMES_GROUPES + (REGIME_NEGATIF_INT2,):
        q1, s1 = quantifier_tenseur_groupes(modele.t[nom_det], bits_r, G_r, nom=nom_det,
                                            ne=modele.ne)
        q2, s2 = quantifier_tenseur_groupes(modele.t[nom_det], bits_r, G_r, nom=nom_det,
                                            ne=modele.ne)
        ecart = float((q1 - q2).abs().max().item())
        ecarts_quant[nom_r] = ecart
        deterministe_quant = bool(deterministe_quant and ecart == 0.0 and s1 == s2)
    ecart_det_quant = max(ecarts_quant.values()) if ecarts_quant else 0.0

    # --- copies quantifiées / dégradées ---
    flux_top1_f32 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 1))
    flux_top2_f32 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 2))
    flux_dense_f32 = int(a62.flux_par_jeton(modele.octets_experts_bloc, modele.ne))

    def _flux_f32(k: int) -> dict[str, Any]:
        flux = int(a62.flux_par_jeton(modele.octets_experts_bloc, int(k)))
        return {
            "schema": "f32", "bits_par_parametre": 32, "G": None, "echelle": None,
            "k_experts_par_jeton_par_bloc": int(k),
            "experts_par_jeton_total": int(k * modele.nb),
            "octets_experts_par_jeton": flux,
            "reference_top2_f32_par_jeton": flux_top2_f32,
            "reference_dense_f32_par_jeton": flux_dense_f32,
            "reference_top1_f32_par_jeton": flux_top1_f32,
            "reduction_flux_vs_top2_f32": round(float(flux_top2_f32) / float(flux), 4),
            "reduction_flux_vs_dense_f32": round(float(flux_dense_f32) / float(flux), 4),
        }

    specs_modeles: dict[str, tuple[a62.ModeleDRVM, dict[str, Any]]] = {
        "f32": (modele, {"schema": "f32", "bits_par_parametre": 32, "G": None,
                         "n_tenseurs_experts": 0, "n_echelles": 0}),
    }
    for nom_r, bits_r, G_r, _desc in REGIMES_GROUPES:
        specs_modeles[nom_r] = quantifier_modele_groupes(modele, bits_r, G_r)
    specs_modeles["int2_g32"] = quantifier_modele_groupes(modele, 2, 32)
    specs_modeles["poids_aleatoires"] = q.degrader_poids_aleatoires(modele, seed=424242)

    regimes_spec: list[tuple[str, str, int | None, int | None, int, str, str, str]] = [
        ("controle_f32_appris_top1", "f32", None, None, 1, "appris",
         "référence : f32, politique apprise top-1", "f32"),
        ("controle_f32_oracle_top2", "f32", None, None, 2, "oracle",
         "référence : routeur existant top-2 f32 (oracle)", "f32"),
    ]
    for nom_r, bits_r, G_r, desc_r in REGIMES_GROUPES:
        regimes_spec.append((f"{nom_r}_appris_top1", nom_r, bits_r, G_r, 1, "appris",
                             desc_r + ", politique apprise top-1", "groupe"))
    regimes_spec.append(("int2_g32_appris_top1", "int2_g32", 2, 32, 1, "appris",
                         REGIME_NEGATIF_INT2[3] + ", politique apprise top-1", "groupe"))
    regimes_spec.append(("poids_aleatoires_appris_top1", "poids_aleatoires", None, None, 1,
                         "appris", "contrôle négatif : poids d'experts aléatoires, politique apprise top-1",
                         "f32_controle"))

    region_test = slices["region"]["test"]
    pol_fn = a62.politique_apprise(pol_etat, 1)
    ppls: dict[str, dict[str, Any]] = {}
    for nom, cle, _bits_r, _G_r, k, mode_pol, _desc, _kind in regimes_spec:
        mv = specs_modeles[cle][0]
        pol: Callable = a62.politique_oracle(int(k)) if mode_pol == "oracle" else pol_fn
        ppls[nom] = a62.eval_perplexite(mv, region_test, seq, pol)

    # --- résultats par régime ---
    ref_nom = "controle_f32_appris_top1"
    ref_nll = ppls[ref_nom]["nll"]
    ref_ppl = float(ppls[ref_nom]["perplexite"])
    o2_nll = ppls["controle_f32_oracle_top2"]["nll"]
    seuil_ppl_mesure = round(ref_ppl * (1.0 + SEUIL_QUALITE_REL), 6)
    resultats: dict[str, Any] = {}
    for nom, cle, bits_r, G_r, k, mode_pol, desc, kind in regimes_spec:
        r = ppls[nom]
        if kind == "groupe":
            schema_quant = f"int{bits_r}_g{G_r}"
            fx = flux_groupe(modele, int(bits_r), int(G_r), int(k),
                             flux_top2_f32, flux_dense_f32)
        else:
            schema_quant = "f32"
            fx = _flux_f32(int(k))
            if kind == "f32_controle":
                fx["note"] = ("poids aléatoires : le coût affiché est celui du schéma f32 "
                              "pour la politique k (contrôle négatif de qualité, pas un format)")
        delta_ref = _ic_delta(r["nll"], ref_nll, nom + "_ref", n_boot, seed)
        delta_o2 = _ic_delta(r["nll"], o2_nll, nom + "_o2", n_boot, seed)
        ppl_val = r["perplexite"]
        ecart_rel = (round((float(ppl_val) - ref_ppl) / ref_ppl, 6)
                     if ppl_val is not None and ref_ppl > 0 else None)
        qualite = bool(ppl_val is not None and float(ppl_val) <= seuil_ppl_mesure + 1e-9)
        flux = int(fx["octets_experts_par_jeton"])
        ratio_top2 = round(float(flux_top2_f32) / float(flux), 4)
        ratio_dense = round(float(flux_dense_f32) / float(flux), 4)
        porte_flux_top2 = bool(flux <= FLUX_SEUIL_DIV10_TOP2)
        porte_flux_dense = bool(flux_dense_f32 / 10.0 >= flux)
        resultats[nom] = {
            "description": desc,
            "schema_quantification": schema_quant,
            "bits_par_parametre": int(bits_r) if bits_r is not None else 32,
            "G": int(G_r) if G_r is not None else None,
            "mode_politique": mode_pol,
            "k_experts_par_jeton_par_bloc": int(k),
            "experts_par_jeton_total": int(k * modele.nb),
            "flux": fx,
            "octets_experts_par_jeton": flux,
            "reduction_flux_vs_top2_f32": ratio_top2,
            "reduction_flux_vs_dense_f32": ratio_dense,
            "perplexite_test": ppl_val,
            "nll_moyen_test": r["nll_moyen"],
            "tokens_test": r["tokens"],
            "ecart_relatif_ppl_vs_controle_f32_appris_top1": ecart_rel,
            "delta_nll_vs_controle_f32_appris_top1": delta_ref,
            "delta_nll_vs_oracle_top2_f32": delta_o2,
            "qualite_egale_vs_reference": qualite,
            "porte_qualite_ppl_le_1_01_fois_32_2952": qualite,
            "porte_flux_div10_vs_top2_f32": porte_flux_top2,
            "porte_flux_div10_vs_dense_f32": porte_flux_dense,
            "porte_div10_vs_top2_f32": bool(qualite and porte_flux_top2),
            "porte_div10_vs_dense_f32": bool(qualite and porte_flux_dense),
            "porte_atteinte_qualite_et_flux_vs_top2_f32": bool(qualite and porte_flux_top2),
            "fidelite_apprise_test": fid_appris if mode_pol == "appris" and k == 1 else None,
        }

    # --- verdict explicite ---
    candidats = [f"{nom_r}_appris_top1" for nom_r, *_ in REGIMES_GROUPES]
    qualifiants = [n for n in candidats
                   if resultats[n]["porte_atteinte_qualite_et_flux_vs_top2_f32"]]
    qualite_ok = [n for n in candidats
                  if resultats[n]["porte_qualite_ppl_le_1_01_fois_32_2952"]]
    flux_ok = [n for n in candidats if resultats[n]["porte_flux_div10_vs_top2_f32"]]

    def _plus_bas_flux(noms: list[str]) -> str | None:
        return min(noms, key=lambda n: resultats[n]["octets_experts_par_jeton"]) if noms else None

    meilleur_porte = _plus_bas_flux(qualifiants)
    meilleur_qualite = _plus_bas_flux(qualite_ok)
    meilleur_flux = (min(flux_ok, key=lambda n: (resultats[n]["perplexite_test"]
                                                 if resultats[n]["perplexite_test"] is not None
                                                 else 1e9)) if flux_ok else None)
    gate_top2 = bool(qualifiants)
    gate_dense = any(bool(resultats[n]["porte_div10_vs_dense_f32"]) for n in candidats)
    params_expert_total = int(sum(parametres_experts_par_bloc(modele)))
    bits_max_div10_top2_k1 = round(
        8.0 * ((float(flux_top2_f32) / 10.0) / float(params_expert_total)), 4)
    if gate_top2:
        rb = resultats[meilleur_porte]
        note = (
            "÷10 vs top-2 f32 ATTEINTE par " + str(meilleur_porte)
            + f" : PPL {rb['perplexite_test']} <= {seuil_ppl_mesure} et flux "
            + f"{rb['octets_experts_par_jeton']} <= {FLUX_SEUIL_DIV10_TOP2} "
            + f"(÷{rb['reduction_flux_vs_top2_f32']} vs top-2, "
            + f"÷{rb['reduction_flux_vs_dense_f32']} vs dense)."
        )
    else:
        parts = ["÷10 vs top-2 f32 NON ATTEINTE"]
        if meilleur_qualite:
            rq = resultats[meilleur_qualite]
            parts.append(
                f"meilleur candidat qualité ({meilleur_qualite}) : PPL {rq['perplexite_test']} "
                f"<= {seuil_ppl_mesure} mais flux {rq['octets_experts_par_jeton']} > "
                f"{FLUX_SEUIL_DIV10_TOP2} (÷{rq['reduction_flux_vs_top2_f32']} vs top-2)"
            )
        else:
            parts.append(f"aucun candidat avec PPL <= {seuil_ppl_mesure}")
        if meilleur_flux:
            rf = resultats[meilleur_flux]
            parts.append(
                f"candidat sous le seuil de flux ({meilleur_flux}) : flux "
                f"{rf['octets_experts_par_jeton']} <= {FLUX_SEUIL_DIV10_TOP2} "
                f"(÷{rf['reduction_flux_vs_top2_f32']} vs top-2) mais PPL "
                f"{rf['perplexite_test']} > {seuil_ppl_mesure}"
            )
        else:
            parts.append(f"aucun candidat avec flux <= {FLUX_SEUIL_DIV10_TOP2}")
        note = " ; ".join(parts) + "."
    verdict = {
        "reference_qualite": ref_nom,
        "perplexite_reference_f32": ref_ppl,
        "seuil_qualite_ppl": seuil_ppl_mesure,
        "seuil_qualite_formule": f"PPL_test <= 1.01 * {ref_ppl} = {seuil_ppl_mesure}",
        "seuil_qualite_ppl_mesure": seuil_ppl_mesure,
        "seuil_reduction_div10": 10.0,
        "reference_cout_top2_f32_par_jeton": flux_top2_f32,
        "reference_cout_dense_f32_par_jeton": flux_dense_f32,
        "seuil_flux_div10_vs_top2_f32": FLUX_SEUIL_DIV10_TOP2,
        "candidats_groupes": candidats,
        "candidats_porte_atteinte_vs_top2_f32": qualifiants,
        "candidats_porte_qualite": qualite_ok,
        "candidats_porte_flux_div10_vs_top2_f32": flux_ok,
        "porte_div10_atteinte_vs_top2_f32": gate_top2,
        "porte_div10_atteinte_vs_dense_f32": gate_dense,
        "meilleur_regime_porte_atteinte": meilleur_porte,
        "meilleur_regime_qualite_egale": meilleur_qualite,
        "meilleur_regime_flux_div10_vs_top2": meilleur_flux,
        "bits_max_pour_div10_vs_top2_a_k1": bits_max_div10_top2_k1,
        "note": note,
    }

    # --- contrôles négatifs et refus ---
    ppl_int2 = resultats["int2_g32_appris_top1"]["perplexite_test"]
    ppl_rand = resultats["poids_aleatoires_appris_top1"]["perplexite_test"]
    chute_int2 = bool(ppl_int2 is not None and float(ppl_int2) > seuil_ppl_mesure)
    chute_rand = bool(ppl_rand is not None and float(ppl_rand) > seuil_ppl_mesure)
    refus: dict[str, Any] = {}

    def _tenter_refus(nom_refus: str, fn: Callable[[], Any]) -> None:
        try:
            fn()
            refus[nom_refus] = {"statut": "ACCEPTE"}
        except RefusQuant as e:
            refus[nom_refus] = {"statut": e.code}

    _tenter_refus("bits_invalide_5", lambda: quantifier_groupes_1d(torch.ones(8), 5, 32, "x"))
    _tenter_refus("bits_invalide_0", lambda: quantifier_groupes_1d(torch.ones(8), 0, 32, "x"))
    _tenter_refus("bits_invalide_3", lambda: quantifier_groupes_1d(torch.ones(8), 3, 32, "x"))
    _tenter_refus("groupe_0", lambda: quantifier_groupes_1d(torch.ones(8), 6, 0, "x"))
    _tenter_refus("groupe_24", lambda: quantifier_groupes_1d(torch.ones(8), 6, 24, "x"))
    _tenter_refus("groupe_negatif", lambda: quantifier_groupes_1d(torch.ones(8), 6, -16, "x"))
    _tenter_refus("groupe_non_entier", lambda: quantifier_groupes_1d(torch.ones(8), 6, 1.5, "x"))
    _tenter_refus("tenseur_nan",
                  lambda: quantifier_groupes_1d(torch.tensor([1.0, float("nan")]), 6, 32, "nan"))
    _tenter_refus("tenseur_inf",
                  lambda: quantifier_groupes_1d(torch.tensor([float("inf")]), 6, 32, "inf"))
    _tenter_refus("tenseur_vide", lambda: quantifier_groupes_1d(torch.zeros(0), 6, 32, "vide"))
    _tenter_refus("divisibilite_expert",
                  lambda: quantifier_tenseur_groupes(torch.zeros((2, 2)), 6, 32,
                                                     nom="blocks.0.ffn.down.weight", ne=3))
    _tenter_refus("axe_expert_inconnu",
                  lambda: quantifier_tenseur_groupes(torch.zeros((2, 2)), 6, 32,
                                                     nom="blocks.0.embed.weight", ne=2))
    _tenter_refus("parametres_negatifs",
                  lambda: octets_groupes_tenseur_expert(-1, 6, 32))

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

    # original intact après toutes les copies/quantifications, bit-à-bit
    original_intact = all(bool(torch.isfinite(t).all()) for t in modele.t.values())
    recharge = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    for nom, t in modele.t.items():
        if not torch.equal(t.detach().cpu(), recharge.t[nom].detach().cpu()):
            original_intact = False
            break
    del recharge
    sha_apres = hashlib.sha256(pathlib.Path(modele_chemin).read_bytes()).hexdigest()
    sha_identique = bool(sha_avant == sha_apres)
    original_intact = bool(original_intact and sha_identique)

    # --- référence f32 et contrôles ---
    attendus = {
        "ppl_f32_appris_top1_attendue": PPL_REF_ATTENDUE,
        "ppl_f32_oracle_top2_attendue": 35.987,
        "flux_f32_top1_attendu": 4_658_688,
        "flux_f32_top2_attendu": FLUX_TOP2_F32_ATTENDU,
        "flux_f32_dense_attendu": FLUX_DENSE_F32_ATTENDU,
    }
    controle_reference = {
        "attendus_rapport_a6_2_flux_quant": attendus,
        "ppl_f32_appris_top1_mesuree": ref_ppl,
        "ppl_f32_oracle_top2_mesuree": resultats["controle_f32_oracle_top2"]["perplexite_test"],
        "flux_f32_top1_mesure": int(resultats[ref_nom]["octets_experts_par_jeton"]),
        "flux_f32_top2_mesure": int(resultats["controle_f32_oracle_top2"]["octets_experts_par_jeton"]),
        "flux_f32_dense_mesure": int(flux_dense_f32),
        "fidelite_apprise_top1_test": fid_appris,
        "f32_reference_reproduite": bool(
            abs(ref_ppl - PPL_REF_ATTENDUE) < 1e-4
            and int(resultats[ref_nom]["octets_experts_par_jeton"]) == 4_658_688
            and int(resultats["controle_f32_oracle_top2"]["octets_experts_par_jeton"])
            == FLUX_TOP2_F32_ATTENDU
            and int(flux_dense_f32) == FLUX_DENSE_F32_ATTENDU
        ),
        "calcule_sur_taille_reduite": bool(
            n_train != 2048 or n_dev != 512 or n_test != 1024
            or seq != 128 or epochs != 250
        ),
    }
    controles = {
        "split": {
            "offsets_octets": slices["offsets_octets"],
            "tailles_octets": slices["tailles_octets"],
            "fuite_octets": int(fuite),
            "sha256": slices["sha256"],
        },
        "reference_f32": controle_reference,
        "determinisme": {
            "ecart_max_reentrainement_politique_bloc0": ecart_det_politique,
            "ecart_max_quantification_repetee": ecart_det_quant,
            "ecarts_quantification_par_regime": ecarts_quant,
            "deterministe_quantification": bool(deterministe_quant),
            "deterministe": bool(ecart_det_politique == 0.0 and deterministe_quant),
            "l2_choisi": l2_ref,
            "score_dev_politique": p_etat["score_dev"],
        },
        "quantification_grossiere_int2": {
            "perplexite_test": ppl_int2,
            "delta_nll_vs_controle_f32_appris_top1":
                resultats["int2_g32_appris_top1"]["delta_nll_vs_controle_f32_appris_top1"],
            "chute_confirmee": chute_int2,
            "critere": f"PPL_int2 > {seuil_ppl_mesure} (1,01 × {ref_ppl})",
        },
        "poids_aleatoires": {
            "perplexite_test": ppl_rand,
            "delta_nll_vs_controle_f32_appris_top1":
                resultats["poids_aleatoires_appris_top1"]["delta_nll_vs_controle_f32_appris_top1"],
            "chute_confirmee": chute_rand,
            "critere": f"PPL_poids_aleatoires > {seuil_ppl_mesure} (1,01 × {ref_ppl})",
        },
        "refus": refus,
        "refus_tous_nommes": bool(
            all(v.get("statut") not in ("ACCEPTE", "EXCEPTION") for v in refus.values())
        ),
        "json_strict": {
            "nan_rejete": bool(nan_rejete),
            "inf_rejete": bool(inf_rejete),
            "serialisation_stricte": True,
        },
        "modele_original_intact": bool(original_intact),
        "modele_original_sha256_avant": sha_avant,
        "modele_original_sha256_apres": sha_apres,
        "modele_original_sha256_identique": sha_identique,
        "stats_quantification": {
            cle: specs_modeles[cle][1]
            for cle in [nom_r for nom_r, *_ in REGIMES_GROUPES] + ["int2_g32"]
        },
    }

    # --- dispositif ---
    def _rel(p: pathlib.Path) -> str:
        pp = pathlib.Path(p)
        try:
            return str(pp.resolve().relative_to(RACINE.resolve()))
        except Exception:
            return str(pp)

    dispositif = {
        "modele": {
            "chemin": _rel(modele_chemin),
            "octets_fichier": int(pathlib.Path(modele_chemin).stat().st_size),
            "sha256": sha_avant,
            "n_blocks": int(modele.nb),
            "n_experts": int(modele.ne),
            "top_k_oracle": int(modele.k_oracle),
            "d_model": int(modele.d_model),
            "expert_hidden": int(modele.expert_hidden),
            "n_heads": int(modele.cfg["n_heads"]),
            "kwta": float(modele.cfg["kwta"]),
            "fenetre": int(modele.cfg["window"]),
            "parametres_experts_par_expert_et_par_bloc": parametres_experts_par_bloc(modele),
            "parametres_par_expert_total": int(sum(parametres_experts_par_bloc(modele))),
            "tenseurs_experts_quantifies": list(q.SUFFIXES_EXPERTS),
            "tenseurs_partages_non_quantifies": ["router.weight", "router.bias", "down.bias"],
        },
        "corpus": {
            "chemin": _rel(corpus_chemin),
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
            "features": "état d'entrée routeur (d_model) + position normalisée",
            "selection": "top-1 appris (k=1)",
            "l2_candidats": list(l2_candidats),
            "l2_choisi": l2_ref,
            "score_dev": p_etat["score_dev"],
            "epochs": int(epochs),
            "lr": float(lr),
            "seed": int(seed),
            "norme_max_train": round(float(norme_max_train), 6),
            "octets_train_distincts": len(octets_train),
        },
        "flux_f32": {
            "formule": "k * somme_blocs(octets_propres_expert)",
            "octets_experts_par_bloc": list(modele.octets_experts_bloc),
            "octets_partages_par_jeton": int(sum(modele.octets_partages_bloc)),
            "flux_top1_par_jeton": flux_top1_f32,
            "flux_top2_par_jeton": flux_top2_f32,
            "flux_dense_par_jeton": flux_dense_f32,
            "note": "routeur, down.bias et activations hors flux experts routés",
        },
        "formats_groupes": {
            nom_r: {
                "bits_par_parametre": bits_r,
                "G": G_r,
                "echelle": "f32 par groupe de G poids",
                "octets_echelle": OCTETS_ECHELLE,
                "description": desc_r,
                "flux_k1_par_jeton": int(flux_groupe(modele, bits_r, G_r, 1,
                                                     flux_top2_f32, flux_dense_f32)["octets_experts_par_jeton"]),
            } for nom_r, bits_r, G_r, desc_r in REGIMES_GROUPES + (REGIME_NEGATIF_INT2,)
        },
        "convention_echelles": (
            "groupes contigus de G poids dans chaque tranche d'expert de chaque tenseur "
            "(le dernier groupe peut être partiel) ; échelle f32 = max(|groupe|)/qmax ; "
            "coût = données compactées + 4 o par groupe, par expert et par bloc, ×k=1"
        ),
        "appareil": {
            "device": str(device),
            "torch": str(torch.__version__),
            "numpy": str(np.__version__),
            "nb_threads_torch": int(torch.get_num_threads()),
            "n_boot": int(n_boot),
        },
    }

    limites = [
        "petit modèle local 11,8 M paramètres (6 blocs, 8 experts, top-2), pas le 30B",
        "un seul corpus (data/corpus_en_val.txt), 1 024 jetons de test (8 séquences de 128)",
        "aucun run 30B : les conclusions 30B restent non testées",
        "politique apprise entraînée sur le modèle f32, évaluée en boucle fermée sur modèle quantifié",
        "quantification post-entraînement (PTQ) sans calibration ni réentraînement",
        "le débit est un compte d'octets (données + échelles f32 par groupe), pas une mesure matérielle "
        "(latence, bande passante, surcoût d'accès aux échelles, activations, lots)",
        "groupes contigus par tranche d'expert et par tenseur : un autre découpage (groupes partagés "
        "entre tenseurs, par ligne/colonne) déplace le coût de quelques octets d'échelle",
        "une seule graine pour la politique et les contrôles ; pas de mesure de latence",
    ]
    if gate_top2:
        prochaine_action = (
            f"Qualifier {meilleur_porte} sur d'autres graines/corpus et avec calibration ou "
            "réentraînement, mesurer latence et coût réel d'accès aux échelles, puis vérifier "
            "la transposition au 30B."
        )
    elif meilleur_qualite:
        prochaine_action = (
            f"Franchir le seuil de flux 931 737,6 o/jeton avec le candidat qualité "
            f"({meilleur_qualite}) : tester G=128 ou un partage d'échelles (int6 G=64 coûte "
            "6,50 bits/param effectifs, au-dessus des 6,4 exigés), et vérifier la qualité."
        )
    elif meilleur_flux:
        prochaine_action = (
            f"Améliorer la qualité du candidat sous le seuil de flux ({meilleur_flux}) par "
            "calibration/réentraînement ou politique réentraînée, ou tester int6/int5 groupé "
            "avec un G plus grand (G=128) pour rester sous 931 737,6 o/jeton."
        )
    else:
        prochaine_action = (
            "Aucun candidat ne passe ni qualité ni flux : tester calibration/QAT, politique "
            "réentraînée et formats int5/int6 avec G=128 ou partage d'échelles."
        )
    titre = (
        "A6.2 — quantification par groupes int6/int4 des tenseurs d'experts : "
        + ("porte ÷10 vs top-2 f32 ATTEINTE" if gate_top2 else "porte ÷10 vs top-2 f32 NON ATTEINTE")
    )
    fichiers = {
        "outil": "tools/a62_flux_int6.py",
        "tests": "tools/tests/test_a62_flux_int6.py",
        "rapport": "reports/rapport-a6.2-flux-int6.md",
        "json": "reports/a6.2-flux-int6.json",
    }
    r = {
        "schema": SCHEMA,
        "version": VERSION,
        "date": datetime.date.today().isoformat(),
        "ligne": "A6.2",
        "titre": titre,
        "dispositif": dispositif,
        "resultats": resultats,
        "verdict": verdict,
        "controles": controles,
        "limites": limites,
        "prochaine_action": prochaine_action,
        "duree_mesure_s": round(time.perf_counter() - t0, 3),
        "fichiers": fichiers,
    }
    try:
        a62.json_strict(r)
    except ValueError:
        r["controles"]["json_strict"]["serialisation_stricte"] = False
        raise RefusQuant("JSON_NON_STRICT", "NaN/Inf dans le résultat")
    return r


# --------------------------------------------------------------------- sortie

def _resume_texte(r: dict[str, Any]) -> str:
    v = r["verdict"]
    lignes = [
        "=== A6.2 — FLUX D'EXPERTS QUANTIFIÉ PAR GROUPES (int6 G=16/32/64, int4 G=32) ===",
        f"  modèle : {r['dispositif']['modele']['chemin']} "
        f"({r['dispositif']['modele']['n_blocks']} blocs, "
        f"{r['dispositif']['modele']['n_experts']} experts, top-"
        f"{r['dispositif']['modele']['top_k_oracle']})",
        f"  corpus : {r['dispositif']['corpus']['chemin']} · "
        f"train/dev/test = {r['dispositif']['corpus']['n_train_jetons']} / "
        f"{r['dispositif']['corpus']['n_dev_jetons']} / "
        f"{r['dispositif']['corpus']['n_test_jetons']} jetons · "
        f"seq={r['dispositif']['corpus']['seq']} · fuite={r['dispositif']['corpus']['fuite_octets']} o",
        f"  flux f32 : top1 {r['dispositif']['flux_f32']['flux_top1_par_jeton']} · "
        f"top2 {r['dispositif']['flux_f32']['flux_top2_par_jeton']} · "
        f"dense {r['dispositif']['flux_f32']['flux_dense_par_jeton']} o/jeton",
        "",
        f"  {'régime':32s} {'schéma':10s} {'k':>2s} {'flux o/jet':>11s} "
        f"{'÷top2':>7s} {'÷dense':>7s} {'PPL':>9s} {'ΔPPL%':>7s} {'qual.':>5s} "
        f"{'÷10/top2':>8s} {'÷10/dense':>9s}",
    ]
    for nom, res in r["resultats"].items():
        ppl = res["perplexite_test"]
        ecart = float(res["ecart_relatif_ppl_vs_controle_f32_appris_top1"] or 0.0)
        lignes.append(
            f"  {nom:32s} {str(res['schema_quantification']):10s} "
            f"{res['k_experts_par_jeton_par_bloc']:>2d} "
            f"{res['octets_experts_par_jeton']:>11d} "
            f"{res['reduction_flux_vs_top2_f32']:>7.2f} "
            f"{res['reduction_flux_vs_dense_f32']:>7.2f} "
            f"{str(ppl):>9s} {100.0 * ecart:>7.2f} "
            f"{'oui' if res['porte_qualite_ppl_le_1_01_fois_32_2952'] else 'non':>5s} "
            f"{'OUI' if res['porte_div10_vs_top2_f32'] else 'non':>8s} "
            f"{'OUI' if res['porte_div10_vs_dense_f32'] else 'non':>9s}"
        )
    c = r["controles"]
    refus_txt = ", ".join(f"{k}={val['statut']}" for k, val in c["refus"].items())
    lignes += [
        "",
        f"  verdict : ÷10 vs top-2 f32 = {v['porte_div10_atteinte_vs_top2_f32']} · "
        f"{v['note']}",
        f"  contrôles : fuite={c['split']['fuite_octets']} · "
        f"int2 chute={c['quantification_grossiere_int2']['chute_confirmee']} "
        f"(PPL {c['quantification_grossiere_int2']['perplexite_test']}) · "
        f"aléatoire chute={c['poids_aleatoires']['chute_confirmee']} "
        f"(PPL {c['poids_aleatoires']['perplexite_test']}) · "
        f"déterminisme={c['determinisme']['deterministe']} · "
        f"référence f32={c['reference_f32']['f32_reference_reproduite']} · "
        f"original intact={c['modele_original_intact']}",
        f"  refus : {refus_txt} · JSON strict nan={c['json_strict']['nan_rejete']} "
        f"inf={c['json_strict']['inf_rejete']}",
        f"  durée : {r['duree_mesure_s']} s",
    ]
    return "\n".join(lignes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — flux d'experts quantifié par groupes (int6/int4)")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-flux-int6.json)")
    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
    ap.add_argument("--corpus", type=pathlib.Path, default=CORPUS_DEFAUT)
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
    try:
        r = mesurer(modele_chemin=args.modele, corpus_chemin=args.corpus,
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
