#!/usr/bin/env python3
"""a62_flux_quant.py — A6.2 : payload d'experts quantifié (f16 / int8 / int2).

Question : sur le petit MoE local `work/n2h/base-propre.drvm` (11,8 M paramètres,
6 blocs, 8 experts, top-2), la quantification du payload d'experts (gate/up/down
par bloc, f16 ou int8 symétrique par tenseur/expert, éventuellement int2 comme
contrôle négatif) permet-elle d'atteindre la porte « qualité égale, coût ÷10 » ?
Référence : A6.2 (`reports/rapport-a6.2-routage-appris.md`) définit ÷10 contre
le routeur existant top-2 f32 ; on rapporte aussi ÷10 contre le dense f32.

Dispositif identique à A6.2 :
  * modèle `work/n2h/base-propre.drvm` (47,28 Mo, f32, DRVM v0) ;
  * corpus `data/corpus_en_val.txt`, fenêtres de 128 octets, tranches disjointes
    train 0..2048, dev 10000..10512, test 20000..21024 (fuite = 0) ;
  * politique linéaire apprise `etat` (état d'entrée routeur + position), entraînée
    par `a62_routage_appris.entrainer_jeu` (mêmes graines/hyperparamètres) ;
  * perplexité test en boucle fermée (`a62_routage_appris.eval_perplexite`) avec
    routage appris top-1 sur une COPIE du modèle aux tenseurs d'experts quantifiés ;
    le routeur et `down.bias` (partagés, hors flux experts) restent en f32 ;
  * flux = k × données d'experts routés + échelles du format quantifié ; l'octet
    de flux est comparé au top-2 f32 (9 317 376 o/jeton) et au dense f32
    (37 269 504 o/jeton) ;
  * contrôles négatifs : référence f32 exacte, déterminisme, quantification
    grossière int2, poids d'experts réinitialisés aléatoirement, refus nommés,
    JSON strict sans NaN/Inf, modèle original intact.

HONNÊTETÉ : petit modèle 11,8 M, un seul corpus, 1 024 jetons de test, un seul
run ; aucun run 30B. Ne modifie aucun checkpoint ni fichier existant.

Usage :
  python3 tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json
"""
from __future__ import annotations

import argparse
import copy
import datetime
import math
import pathlib
import sys
import time
from typing import Any, Callable

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import a62_routage_appris as a62  # noqa: E402

SCHEMA = "drave.a6.2-flux-quant"
VERSION = 1
MODELE_DEFAUT = a62.MODELE_DEFAUT
CORPUS_DEFAUT = a62.CORPUS_DEFAUT
JSON_DEFAUT = RACINE / "reports/a6.2-flux-quant.json"
DOSSIER_TRAVAIL = RACINE / "work/a62-flux-quant"

SUFFIXES_EXPERTS = (
    "ffn.gate.weight",
    "ffn.gate.bias",
    "ffn.up.weight",
    "ffn.up.bias",
    "ffn.down.weight",
)

OCTETS_ECHELLE = 4  # échelle f32 par tenseur ou par expert

SCHEMAS_QUANT: dict[str, dict[str, Any]] = {
    "f32": {
        "bits": 32, "echelle": None,
        "description": "référence non quantifiée (f32)",
    },
    "f16": {
        "bits": 16, "echelle": None,
        "description": "cast f16 (2 o/paramètre, sans échelle)",
    },
    "int8_par_tenseur": {
        "bits": 8, "echelle": "par_tenseur",
        "description": "int8 symétrique, une échelle f32 par tenseur (par bloc)",
    },
    "int8_par_expert": {
        "bits": 8, "echelle": "par_expert",
        "description": "int8 symétrique, une échelle f32 par tranche d'expert",
    },
    "int2_par_tenseur": {
        "bits": 2, "echelle": "par_tenseur",
        "description": "contrôle négatif : int2 grossier symétrique (3 niveaux -1/0/+1), 0,25 o/paramètre",
    },
}


class RefusQuant(Exception):
    """Refus nommé d'une entrée / schéma de quantification invalide."""

    def __init__(self, code: str, message: str = "") -> None:
        super().__init__(f"{code}{(': ' + message) if message else ''}")
        self.code = code
        self.message = message


# --------------------------------------------------------------------- formules

def tenseurs_experts_par_bloc(modele: a62.ModeleDRVM) -> list[list[str]]:
    return [[f"blocks.{b}.{s}" for s in SUFFIXES_EXPERTS] for b in range(modele.nb)]


def parametres_experts_par_bloc(modele: a62.ModeleDRVM) -> list[int]:
    """Paramètres propres aux experts par bloc (gate/up/down + biais gate/up)."""
    out: list[int] = []
    for noms in tenseurs_experts_par_bloc(modele):
        total = 0
        for nom in noms:
            t = modele.t.get(nom)
            if t is None:
                raise RefusQuant("TENSEUR_ABSENT", nom)
            total += int(t.numel())
        out.append(total)
    return out


def octets_bruts_par_parametre(schema: str) -> int:
    if schema not in SCHEMAS_QUANT:
        raise RefusQuant("SCHEME_INCONNU", str(schema))
    return 32 if schema not in SCHEMAS_QUANT else int(SCHEMAS_QUANT[schema]["bits"])


def octets_tenseur_quantifie(n_params: int, schema: str, n_echelles: int = 0) -> int:
    """Octets d'un tenseur quantifié : données compactées + échelles f32."""
    spec = _spec_schema(schema)
    n_params = int(n_params)
    if n_params < 0:
        raise RefusQuant("PARAMETRES_NEGATIFS", str(n_params))
    if n_echelles < 0:
        raise RefusQuant("ECHELLES_NEGATIVES", str(n_echelles))
    bits = int(spec["bits"])
    donnees = (n_params * bits + 7) // 8
    echelles = int(n_echelles) * OCTETS_ECHELLE if spec["echelle"] else 0
    return int(donnees + echelles)


def _spec_schema(schema: str) -> dict[str, Any]:
    if schema not in SCHEMAS_QUANT:
        raise RefusQuant("SCHEME_INCONNU", str(schema))
    return SCHEMAS_QUANT[schema]


def flux_quantifie(modele: a62.ModeleDRVM, schema: str, k: int,
                   octets_top2_f32: int | None = None,
                   octets_dense_f32: int | None = None) -> dict[str, Any]:
    """Flux d'experts routés par jeton pour un schéma quantifié.

    Formule : k × Σ_blocs(données d'un expert) + échelles lues au jeton.
      - échelles par tenseur (partagées entre experts du bloc) : lues une fois
        par bloc et par jeton (indépendantes de k) ;
      - échelles par expert : lues pour chaque expert routé (× k) ;
      - f16/f32 : aucune échelle.
    """
    spec = _spec_schema(schema)
    k = int(k)
    if k < 1:
        raise RefusQuant("K_INVALIDE", str(k))
    ne = int(modele.ne)
    bits = int(spec["bits"])
    noms_par_bloc = tenseurs_experts_par_bloc(modele)
    donnees_expert_bloc: list[int] = []
    echelles_partagees_bloc: list[int] = []
    echelles_expert_bloc: list[int] = []
    for b, noms in enumerate(noms_par_bloc):
        octets_exp = 0
        n_ech_part = 0
        n_ech_exp = 0
        for nom in noms:
            t = modele.t.get(nom)
            if t is None:
                raise RefusQuant("TENSEUR_ABSENT", nom)
            n = int(t.numel())
            if n % ne != 0:
                raise RefusQuant("DIVISIBILITE_EXPERT", f"{nom} : {n} non divisible par {ne}")
            octets_exp += octets_tenseur_quantifie(n // ne, schema, 0)
            if spec["echelle"] == "par_tenseur":
                n_ech_part += 1
            elif spec["echelle"] == "par_expert":
                n_ech_exp += 1
        donnees_expert_bloc.append(octets_exp)
        echelles_partagees_bloc.append(n_ech_part * OCTETS_ECHELLE)
        echelles_expert_bloc.append(n_ech_exp * OCTETS_ECHELLE)
    octets_echelles_partagees = int(sum(echelles_partagees_bloc))
    octets_echelles_experts = int(k * sum(echelles_expert_bloc))
    octets_donnees = int(k * sum(donnees_expert_bloc))
    flux = int(octets_donnees + octets_echelles_partagees + octets_echelles_experts)
    octets_top2 = int(octets_top2_f32 if octets_top2_f32 is not None
                      else a62.flux_par_jeton(modele.octets_experts_bloc, 2))
    octets_dense = int(octets_dense_f32 if octets_dense_f32 is not None
                       else a62.flux_par_jeton(modele.octets_experts_bloc, ne))
    octets_top1 = a62.flux_par_jeton(modele.octets_experts_bloc, 1)
    return {
        "schema": schema,
        "bits_par_parametre": bits,
        "echelle": spec["echelle"],
        "k_experts_par_jeton_par_bloc": k,
        "experts_par_jeton_total": int(k * modele.nb),
        "octets_donnees_par_expert_par_bloc": donnees_expert_bloc,
        "octets_donnees_par_jeton": octets_donnees,
        "octets_echelles_partagees_par_jeton": octets_echelles_partagees,
        "octets_echelles_experts_par_jeton": octets_echelles_experts,
        "octets_experts_par_jeton": flux,
        "octets_experts_par_passe_128": int(flux * 128),
        "reference_top2_f32_par_jeton": octets_top2,
        "reference_dense_f32_par_jeton": octets_dense,
        "reference_top1_f32_par_jeton": int(octets_top1),
        "reduction_flux_vs_top2_f32": round(float(octets_top2) / float(flux), 4),
        "reduction_flux_vs_dense_f32": round(float(octets_dense) / float(flux), 4),
        "reduction_flux_vs_top1_f32": round(float(octets_top1) / float(flux), 4),
        "formule": (
            "flux = k * somme_blocs(octets_donnees_expert) "
            "+ somme_blocs(octets_echelles_partagees) "
            "+ k * somme_blocs(octets_echelles_expert)"
        ),
    }


# ------------------------------------------------------------------ quantification

def _verifier_tenseur(t: torch.Tensor, nom: str = "") -> None:
    if not isinstance(t, torch.Tensor):
        raise RefusQuant("TYPE_INVALIDE", f"{nom}: {type(t).__name__}")
    if t.numel() == 0:
        raise RefusQuant("TENSEUR_VIDE", nom)
    if not torch.isfinite(t).all():
        raise RefusQuant("VALEUR_NON_FINIE", nom)


def _quantifier_int8_sym(t: torch.Tensor) -> tuple[torch.Tensor, float]:
    """Quantification int8 symétrique par tenseur : q in [-127,127], f32 retour."""
    mx = float(t.detach().abs().max().item())
    if mx == 0.0:
        return torch.zeros_like(t, dtype=torch.float32), 0.0
    echelle = mx / 127.0
    q = torch.round(t / echelle).clamp(-127.0, 127.0)
    return (q * echelle).to(dtype=torch.float32), float(echelle)


def _quantifier_int2_sym(t: torch.Tensor) -> tuple[torch.Tensor, float]:
    """Contrôle négatif grossier : 3 niveaux {-1, 0, +1}, 2 bits/paramètre."""
    mx = float(t.detach().abs().max().item())
    if mx == 0.0:
        return torch.zeros_like(t, dtype=torch.float32), 0.0
    echelle = mx
    q = torch.round(t / echelle).clamp(-1.0, 1.0)
    return (q * echelle).to(dtype=torch.float32), float(echelle)


def _axe_expert(nom: str) -> int:
    suffixe = nom.split(".", 2)[-1] if nom.startswith("blocks.") else nom
    if suffixe.endswith("ffn.down.weight"):
        return 1
    if suffixe.endswith("ffn.gate.weight") or suffixe.endswith("ffn.up.weight"):
        return 0
    if suffixe.endswith("ffn.gate.bias") or suffixe.endswith("ffn.up.bias"):
        return 0
    raise RefusQuant("AXE_EXPERT_INCONNU", nom)


def quantifier_tenseur(t: torch.Tensor, schema: str, nom: str = "",
                       ne: int | None = None) -> tuple[torch.Tensor, list[float]]:
    """Retourne (tenseur déquantifié en f32 sur le même device, liste d'échelles)."""
    spec = _spec_schema(schema)
    _verifier_tenseur(t, nom)
    t32 = t.detach().to(dtype=torch.float32)
    if schema == "f32":
        return t32.clone(), []
    if schema == "f16":
        q = t32.to(torch.float16)
        if not torch.isfinite(q).all():
            raise RefusQuant("DEBORDEMENT_F16", nom)
        return q.to(dtype=torch.float32), []
    if schema == "int8_par_tenseur":
        deq, echelle = _quantifier_int8_sym(t32)
        return deq, [echelle]
    if schema == "int2_par_tenseur":
        deq, echelle = _quantifier_int2_sym(t32)
        return deq, [echelle]
    if schema == "int8_par_expert":
        if ne is None or int(ne) < 1:
            raise RefusQuant("NE_INVALIDE", str(ne))
        ne = int(ne)
        axe = _axe_expert(nom)
        if t32.shape[axe] % ne != 0:
            raise RefusQuant("DIVISIBILITE_EXPERT", f"{nom} shape={tuple(t32.shape)} ne={ne}")
        morceaux, echelles = [], []
        for ch in torch.chunk(t32, ne, dim=axe):
            deq, echelle = _quantifier_int8_sym(ch)
            morceaux.append(deq)
            echelles.append(float(echelle))
        return torch.cat(morceaux, dim=axe), echelles
    raise RefusQuant("SCHEME_INCONNU", schema)


def copier_modele(modele: a62.ModeleDRVM) -> a62.ModeleDRVM:
    """Copie indépendante (les tenseurs de l'original ne sont jamais modifiés)."""
    nouveau = object.__new__(a62.ModeleDRVM)
    nouveau.manifest = copy.deepcopy(modele.manifest)
    nouveau.cfg = dict(modele.cfg)
    nouveau.device = modele.device
    nouveau.t = {k: v.detach().clone().to(modele.device) for k, v in modele.t.items()}
    nouveau.octets_experts_bloc = list(modele.octets_experts_bloc)
    nouveau.octets_partages_bloc = list(modele.octets_partages_bloc)
    nouveau.ne = int(modele.ne)
    nouveau.nb = int(modele.nb)
    nouveau.k_oracle = int(modele.k_oracle)
    nouveau.d_model = int(modele.d_model)
    nouveau.expert_hidden = int(modele.expert_hidden)
    return nouveau


def quantifier_modele(modele: a62.ModeleDRVM, schema: str) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
    """Copie le modèle et quantifie ses tenseurs d'experts (payload routé)."""
    _spec_schema(schema)
    m = copier_modele(modele)
    erreurs: list[float] = []
    erreurs_rel: list[float] = []
    echelles_toutes: list[float] = []
    n_tenseurs = 0
    for b, noms in enumerate(tenseurs_experts_par_bloc(modele)):
        for nom in noms:
            orig = modele.t[nom]
            deq, echelles = quantifier_tenseur(orig, schema, nom=nom, ne=modele.ne)
            m.t[nom] = deq.to(device=m.device)
            diff = (deq.cpu().float() - orig.detach().cpu().float()).abs()
            erreurs.append(float(diff.max().item()) if diff.numel() else 0.0)
            denom = float(orig.detach().abs().max().item())
            erreurs_rel.append(float(diff.max().item()) / denom if denom > 0 else 0.0)
            echelles_toutes.extend(float(x) for x in echelles)
            n_tenseurs += 1
    stats = {
        "schema": schema,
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


def degrader_poids_aleatoires(modele: a62.ModeleDRVM, seed: int = 424242,
                              facteur: float = 1.0) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
    """Contrôle négatif : réinitialise les tenseurs d'experts aléatoirement (même échelle)."""
    m = copier_modele(modele)
    g = torch.Generator().manual_seed(int(seed))
    max_abs = 0.0
    for noms in tenseurs_experts_par_bloc(modele):
        for nom in noms:
            orig = modele.t[nom].detach().cpu().float()
            ecart = float(orig.std().item()) if orig.numel() > 1 else float(orig.abs().mean().item())
            bruit = torch.randn(tuple(orig.shape), generator=g, dtype=torch.float32)
            bruit = bruit * (max(ecart, 1e-6) * float(facteur))
            bruit = bruit + float(orig.mean().item())
            if not torch.isfinite(bruit).all():
                raise RefusQuant("VALEUR_NON_FINIE", f"degradation:{nom}")
            m.t[nom] = bruit.to(device=m.device, dtype=torch.float32)
            max_abs = max(max_abs, float(bruit.abs().max().item()))
    return m, {"seed": int(seed), "facteur": float(facteur),
               "erreur_abs_max": round(max_abs, 6),
               "description": "poids d'experts réinitialisés aléatoirement (même moyenne/écart-type)"}


# --------------------------------------------------------------------- mesure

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
        raise RefusQuant("TAILLE_NON_MULTIPLE_SEQ",
                         f"{n_train}/{n_dev}/{n_test} seq={seq}")
    if n_train <= 0 or n_dev <= 0 or n_test <= 0 or seq < 2:
        raise RefusQuant("TAILLE_INVALIDE", f"{n_train}/{n_dev}/{n_test}/{seq}")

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

    # --- déterminisme : réentraînement du bloc 0 + quantification répétée ---
    l2_ref = float(p_etat["l2"] if p_etat["l2"] is not None else 1e-4)
    X0 = a62.features_etat(torch.from_numpy(tr["H"][:, 0, :]), torch.from_numpy(tr["P"]))
    C0 = torch.softmax(torch.from_numpy(tr["L"][:, 0, :]), dim=-1)
    W0a, b0a = a62.entrainer_lineaire(X0, C0, l2_ref, epochs, lr, seed)
    W0b, b0b = a62.entrainer_lineaire(X0, C0, l2_ref, epochs, lr, seed)
    ecart_det_politique = float(max((W0a - W0b).abs().max().item(),
                                    (b0a - b0b).abs().max().item()))
    nom_det = f"blocks.0.{SUFFIXES_EXPERTS[0]}"
    q1, s1 = quantifier_tenseur(modele.t[nom_det], "int8_par_tenseur", nom=nom_det,
                               ne=modele.ne)
    q2, s2 = quantifier_tenseur(modele.t[nom_det], "int8_par_tenseur", nom=nom_det,
                               ne=modele.ne)
    ecart_det_quant = float((q1 - q2).abs().max().item())
    deterministe_quant = bool(ecart_det_quant == 0.0 and s1 == s2)

    # --- copies quantifiées / dégradées ---
    specs_modeles: dict[str, tuple[a62.ModeleDRVM, dict[str, Any]]] = {
        "f32": (modele, {"schema": "f32", "n_tenseurs_experts": 0, "n_echelles": 0,
                         "echelle_min": None, "echelle_max": None, "echelle_moyenne": None,
                         "erreur_abs_max": 0.0, "erreur_rel_max": 0.0,
                         "erreur_rel_moyenne": 0.0}),
    }
    for schema in ("f16", "int8_par_tenseur", "int8_par_expert", "int2_par_tenseur"):
        specs_modeles[schema] = quantifier_modele(modele, schema)
    specs_modeles["poids_aleatoires"] = degrader_poids_aleatoires(modele)

    flux_top1_f32 = a62.flux_par_jeton(modele.octets_experts_bloc, 1)
    flux_top2_f32 = a62.flux_par_jeton(modele.octets_experts_bloc, 2)
    flux_dense_f32 = a62.flux_par_jeton(modele.octets_experts_bloc, modele.ne)

    regimes_spec: list[tuple[str, str, int, str, str]] = [
        ("controle_f32_appris_top1", "f32", 1, "appris", "référence : f32, politique apprise top-1"),
        ("controle_f32_oracle_top1", "f32", 1, "oracle", "référence : f32, oracle top-1"),
        ("controle_f32_oracle_top2", "f32", 2, "oracle", "référence : routeur existant top-2 f32"),
        ("f16_appris_top1", "f16", 1, "appris", "experts f16, politique apprise top-1"),
        ("int8_par_tenseur_appris_top1", "int8_par_tenseur", 1, "appris",
         "experts int8 échelle par tenseur, politique apprise top-1"),
        ("int8_par_expert_appris_top1", "int8_par_expert", 1, "appris",
         "experts int8 échelle par expert, politique apprise top-1"),
        ("f16_appris_top2", "f16", 2, "appris", "experts f16, politique apprise top-2"),
        ("int8_par_tenseur_appris_top2", "int8_par_tenseur", 2, "appris",
         "experts int8 échelle par tenseur, politique apprise top-2"),
        ("int2_par_tenseur_appris_top1", "int2_par_tenseur", 1, "appris",
         "contrôle négatif : experts int2 grossiers, politique apprise top-1"),
        ("poids_aleatoires_appris_top1", "poids_aleatoires", 1, "appris",
         "contrôle négatif : poids d'experts aléatoires dégradés, politique apprise top-1"),
    ]

    region_test = slices["region"]["test"]
    ppls: dict[str, dict[str, Any]] = {}
    for nom, schema_modele, k, mode_pol, _desc in regimes_spec:
        mv = specs_modeles[schema_modele][0]
        if mode_pol == "oracle":
            pol: Callable = a62.politique_oracle(int(k))
        else:
            pol = a62.politique_apprise(pol_etat, int(k))
        ppls[nom] = a62.eval_perplexite(mv, region_test, seq, pol)

    ref_nom = "controle_f32_appris_top1"
    ref_nll = ppls[ref_nom]["nll"]
    ref_ppl = float(ppls[ref_nom]["perplexite"])
    oracle_top2_nll = ppls["controle_f32_oracle_top2"]["nll"]
    octets_top2_f32 = int(flux_top2_f32)
    octets_dense_f32 = int(flux_dense_f32)
    seuil_qualite = 0.01  # écart relatif de PPL toléré pour « qualité égale »
    flux_ref = {s: flux_quantifie(modele, s, 1, octets_top2_f32, octets_dense_f32)["octets_experts_par_jeton"]
                for s in SCHEMAS_QUANT}
    resultats: dict[str, Any] = {}
    for nom, schema_modele, k, mode_pol, desc in regimes_spec:
        r = ppls[nom]
        schema_flux = schema_modele if schema_modele in SCHEMAS_QUANT else "f32"
        fx = flux_quantifie(modele, schema_flux, k, octets_top2_f32, octets_dense_f32)
        if schema_modele == "poids_aleatoires":
            fx["note"] = ("poids aléatoires : le coût affiché est celui du schéma f32 "
                          "pour la politique k (contrôle négatif de qualité, pas un format)")
        delta_ref = _ic_delta(r["nll"], ref_nll, nom + "_ref", n_boot, seed)
        delta_o2 = _ic_delta(r["nll"], oracle_top2_nll, nom + "_o2", n_boot, seed)
        ppl_val = r["perplexite"]
        if ppl_val is None:
            ecart_rel = None
            qualite_egale = False
        else:
            ecart_rel = round((float(ppl_val) - ref_ppl) / ref_ppl, 6) if ref_ppl > 0 else 0.0
            qualite_egale = bool(float(ppl_val) <= ref_ppl * (1.0 + seuil_qualite))
        flux = int(fx["octets_experts_par_jeton"])
        ratio_top2 = round(float(octets_top2_f32) / float(flux), 4)
        ratio_dense = round(float(octets_dense_f32) / float(flux), 4)
        resultats[nom] = {
            "description": desc,
            "schema_quantification": schema_modele,
            "schema_flux": schema_flux,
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
            "qualite_egale_vs_controle_f32_appris_top1": qualite_egale,
            "porte_div10_vs_top2_f32": bool(qualite_egale and ratio_top2 >= 10.0),
            "porte_div10_vs_dense_f32": bool(qualite_egale and ratio_dense >= 10.0),
            "fidelite_apprise_test": fid_appris if mode_pol == "appris" and k == 1 else None,
        }

    # --- verdict explicite ---
    candidats = [
        "f16_appris_top1",
        "int8_par_tenseur_appris_top1",
        "int8_par_expert_appris_top1",
    ]
    meilleurs = sorted(candidats, key=lambda n: (
        not resultats[n]["qualite_egale_vs_controle_f32_appris_top1"],
        resultats[n]["octets_experts_par_jeton"],
    ))
    meilleur = meilleurs[0]
    rm = resultats[meilleur]
    gate_top2 = bool(rm["porte_div10_vs_top2_f32"])
    gate_dense = bool(rm["porte_div10_vs_dense_f32"])
    params_expert_total = int(sum(parametres_experts_par_bloc(modele)) // modele.ne)
    bits_max_div10_top2_k1 = round(
        8.0 * ((float(octets_top2_f32) / 10.0) / float(params_expert_total)), 4)
    verdict = {
        "reference_qualite": ref_nom,
        "perplexite_reference_f32": ref_ppl,
        "seuil_qualite_ecart_relatif_ppl": seuil_qualite,
        "seuil_reduction_div10": 10.0,
        "reference_cout_top2_f32_par_jeton": octets_top2_f32,
        "reference_cout_dense_f32_par_jeton": octets_dense_f32,
        "meilleur_regime_qualite_egale": meilleur,
        "meilleur_schema": rm["schema_quantification"],
        "meilleur_k": int(rm["k_experts_par_jeton_par_bloc"]),
        "meilleur_ppl_test": rm["perplexite_test"],
        "meilleur_flux_par_jeton": rm["octets_experts_par_jeton"],
        "meilleur_reduction_vs_top2_f32": rm["reduction_flux_vs_top2_f32"],
        "meilleur_reduction_vs_dense_f32": rm["reduction_flux_vs_dense_f32"],
        "porte_div10_atteinte_vs_top2_f32": gate_top2,
        "porte_div10_atteinte_vs_dense_f32": gate_dense,
        "bits_max_pour_div10_vs_top2_a_k1": bits_max_div10_top2_k1,
        "note": (
            "÷10 vs routeur existant top-2 f32 : " + ("ATTEINT" if gate_top2 else "NON ATTEINT")
            + " ; ÷10 vs dense f32 : " + ("ATTEINT" if gate_dense else "NON ATTEINT")
            + ". À k=1, diviser le flux top-2 f32 par 10 exige <= "
            + f"{bits_max_div10_top2_k1} bits/paramètre (hors échelles) ; "
            + "int8 donne ~÷8, f16 ~÷4."
        ),
    }

    # --- contrôles négatifs et refus ---
    ppl_int2 = resultats["int2_par_tenseur_appris_top1"]["perplexite_test"]
    ppl_rand = resultats["poids_aleatoires_appris_top1"]["perplexite_test"]
    chute_int2 = bool(ppl_int2 is not None and ppl_int2 > ref_ppl * (1.0 + seuil_qualite))
    chute_rand = bool(ppl_rand is not None and ppl_rand > ref_ppl * (1.0 + seuil_qualite))
    refus: dict[str, Any] = {}
    try:
        flux_quantifie(modele, "int3_inconnu", 1)
        refus["schema_inconnu"] = {"statut": "ACCEPTE"}
    except RefusQuant as e:
        refus["schema_inconnu"] = {"statut": e.code}
    try:
        quantifier_tenseur(torch.tensor([1.0, float("nan")]), "int8_par_tenseur", nom="nan")
        refus["tenseur_nan"] = {"statut": "ACCEPTE"}
    except RefusQuant as e:
        refus["tenseur_nan"] = {"statut": e.code}
    try:
        quantifier_tenseur(torch.tensor([float("inf")]), "f16", nom="inf")
        refus["tenseur_inf"] = {"statut": "ACCEPTE"}
    except RefusQuant as e:
        refus["tenseur_inf"] = {"statut": e.code}
    try:
        quantifier_tenseur(torch.zeros((2, 2)), "int8_par_expert", nom="blocks.0.ffn.down.weight", ne=3)
        refus["divisibilite_expert"] = {"statut": "ACCEPTE"}
    except RefusQuant as e:
        refus["divisibilite_expert"] = {"statut": e.code}
    try:
        x = torch.zeros((1, pol_etat.d_model + 1))
        x[0, 0] = float("nan")
        pol_etat.verifier_entree(x)
        refus["politique_nan"] = {"statut": "ACCEPTE"}
    except a62.RefusRouteur as e:
        refus["politique_nan"] = {"statut": e.code}
    try:
        pol_etat.verifier_entree(torch.zeros((1, pol_etat.d_model)))
        refus["politique_dimension"] = {"statut": "ACCEPTE"}
    except a62.RefusRouteur as e:
        refus["politique_dimension"] = {"statut": e.code}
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

    # original intact après toutes les copies/quantifications
    original_intact = True
    for nom, t in modele.t.items():
        if not torch.isfinite(t).all():
            original_intact = False
            break
    # vérification bit-à-bit par rapport à un rechargement disque
    recharge = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    for nom, t in modele.t.items():
        if not torch.equal(t.detach().cpu(), recharge.t[nom].detach().cpu()):
            original_intact = False
            break
    del recharge

    attendus = {
        "ppl_f32_appris_top1_attendue": 32.2952,
        "ppl_f32_oracle_top2_attendue": 35.987,
        "flux_f32_top1_attendu": 4_658_688,
        "flux_f32_top2_attendu": 9_317_376,
        "flux_f32_dense_attendu": 37_269_504,
    }
    controle_reference = {
        "attendus_rapport_a6_2": attendus,
        "ppl_f32_appris_top1_mesuree": ref_ppl,
        "ppl_f32_oracle_top2_mesuree": resultats["controle_f32_oracle_top2"]["perplexite_test"],
        "ppl_f32_oracle_top1_mesuree": resultats["controle_f32_oracle_top1"]["perplexite_test"],
        "flux_f32_top1_mesure": int(resultats[ref_nom]["octets_experts_par_jeton"]),
        "flux_f32_top2_mesure": int(resultats["controle_f32_oracle_top2"]["octets_experts_par_jeton"]),
        "flux_f32_dense_mesure": int(flux_dense_f32),
        "fidelite_apprise_top1_test": fid_appris,
        "f32_reference_reproduite": bool(
            abs(ref_ppl - attendus["ppl_f32_appris_top1_attendue"]) < 1e-4
            and int(resultats[ref_nom]["octets_experts_par_jeton"]) == attendus["flux_f32_top1_attendu"]
            and int(resultats["controle_f32_oracle_top2"]["octets_experts_par_jeton"]) == attendus["flux_f32_top2_attendu"]
            and int(flux_dense_f32) == attendus["flux_f32_dense_attendu"]
        ),
        "calcule_sur_taille_reduite": bool(n_train != 2048 or n_dev != 512 or n_test != 1024
                                           or seq != 128 or epochs != 250),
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
            "deterministe": bool(ecart_det_politique == 0.0 and deterministe_quant),
            "l2_choisi": l2_ref,
            "score_dev_politique": p_etat["score_dev"],
        },
        "quantification_grossiere_int2": {
            "perplexite_test": ppl_int2,
            "delta_nll_vs_controle_f32_appris_top1": resultats["int2_par_tenseur_appris_top1"]["delta_nll_vs_controle_f32_appris_top1"],
            "chute_confirmee": chute_int2,
            "critere": f"PPL_int2 > PPL_ref * {1.0 + seuil_qualite:.2f}",
        },
        "poids_aleatoires": {
            "perplexite_test": ppl_rand,
            "delta_nll_vs_controle_f32_appris_top1": resultats["poids_aleatoires_appris_top1"]["delta_nll_vs_controle_f32_appris_top1"],
            "chute_confirmee": chute_rand,
            "critere": f"PPL_poids_aleatoires > PPL_ref * {1.0 + seuil_qualite:.2f}",
        },
        "refus": refus,
        "json_strict": {
            "nan_rejete": bool(nan_rejete),
            "inf_rejete": bool(inf_rejete),
            "serialisation_stricte": True,
        },
        "modele_original_intact": bool(original_intact),
        "stats_quantification": {
            s: specs_modeles[s][1] for s in
            ("f16", "int8_par_tenseur", "int8_par_expert", "int2_par_tenseur", "poids_aleatoires")
        },
    }

    dispositif = {
        "modele": {
            "chemin": str(modele_chemin.relative_to(RACINE) if pathlib.Path(modele_chemin).is_absolute()
                          and str(modele_chemin).startswith(str(RACINE)) else modele_chemin),
            "octets_fichier": int(pathlib.Path(modele_chemin).stat().st_size),
            "n_blocks": int(modele.nb),
            "n_experts": int(modele.ne),
            "top_k_oracle": int(modele.k_oracle),
            "d_model": int(modele.d_model),
            "expert_hidden": int(modele.expert_hidden),
            "n_heads": int(modele.cfg["n_heads"]),
            "kwta": float(modele.cfg["kwta"]),
            "fenetre": int(modele.cfg["window"]),
            "parametres_experts_par_bloc": parametres_experts_par_bloc(modele),
            "parametres_par_expert_total": params_expert_total,
            "tenseurs_experts_quantifies": list(SUFFIXES_EXPERTS),
            "tenseurs_partages_non_quantifies": ["router.weight", "router.bias", "down.bias"],
        },
        "corpus": {
            "chemin": str(corpus_chemin.relative_to(RACINE) if pathlib.Path(corpus_chemin).is_absolute()
                          and str(corpus_chemin).startswith(str(RACINE)) else corpus_chemin),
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
            "selection": "top-k appris (k=1 ou 2)",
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
            "flux_top1_par_jeton": int(flux_top1_f32),
            "flux_top2_par_jeton": int(flux_top2_f32),
            "flux_dense_par_jeton": int(flux_dense_f32),
            "note": "routeur, down.bias et activations hors flux experts routés",
        },
        "formats_quantifies": {
            s: {
                "bits_par_parametre": int(SCHEMAS_QUANT[s]["bits"]),
                "echelle": SCHEMAS_QUANT[s]["echelle"],
                "octets_echelle": OCTETS_ECHELLE if SCHEMAS_QUANT[s]["echelle"] else 0,
                "description": SCHEMAS_QUANT[s]["description"],
                "flux_k1_par_jeton": int(flux_ref[s]),
            } for s in SCHEMAS_QUANT
        },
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
        "aucun run 30B : les conclusions 30B restent dérivées des fiches A6.2",
        "politique apprise entraînée sur le modèle f32, évaluée en boucle fermée sur modèle quantifié",
        "quantification post-entraînement sans calibration ni réentraînement (PTQ naïf)",
        "le format int8 ne modélise pas le surcoût d'accès aux échelles partagées au-delà de 4 o/échelle",
        "un seul tirage de graine pour la politique et les contrôles",
        "int2 est un contrôle négatif (3 niveaux emballés 2 bits), pas un format candidat",
    ]
    prochaine_action = (
        "Mesurer un format <=6,4 bits/paramètre (int6/int4 par groupe avec calibration ou "
        "réentraînement) à k=1, ou attaquer le budget par sélection d'experts plus fine "
        "(k<1 par bloc, early exit, partage de payload) pour viser ÷10 vs top-2 f32 ; "
        "sinon acter que la porte ÷10 vs top-2 n'est pas atteinte par la quantification seule."
    )
    titre = (
        "A6.2 — payload d'experts quantifié (f16/int8/int2) sur le petit MoE local : "
        + ("porte ÷10 vs top-2 ATTEINTE" if gate_top2 else "porte ÷10 vs top-2 NON ATTEINTE")
    )
    fichiers = {
        "outil": "tools/a62_flux_quant.py",
        "tests": "tools/tests/test_a62_flux_quant.py",
        "rapport": "reports/rapport-a6.2-flux-quant.md",
        "json": "reports/a6.2-flux-quant.json",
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
    return r


# --------------------------------------------------------------------- sortie

def _resume_texte(r: dict[str, Any]) -> str:
    v = r["verdict"]
    lignes = [
        "=== A6.2 — FLUX D'EXPERTS QUANTIFIÉ (f16 / int8 / int2) ===",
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
        f"  {'régime':32s} {'schéma':16s} {'k':>2s} {'flux o/jet':>11s} "
        f"{'÷top2':>7s} {'÷dense':>7s} {'PPL':>9s} {'ΔPPL%':>7s} {'qual.':>5s} "
        f"{'÷10/top2':>8s} {'÷10/dense':>9s}",
    ]
    for nom, res in r["resultats"].items():
        lignes.append(
            f"  {nom:32s} {str(res['schema_quantification']):16s} "
            f"{res['k_experts_par_jeton_par_bloc']:>2d} "
            f"{res['octets_experts_par_jeton']:>11d} "
            f"{res['reduction_flux_vs_top2_f32']:>7.2f} "
            f"{res['reduction_flux_vs_dense_f32']:>7.2f} "
            f"{str(res['perplexite_test']):>9s} "
            f"{(100.0 * float(res['ecart_relatif_ppl_vs_controle_f32_appris_top1'] or 0.0)):>7.2f} "
            f"{'oui' if res['qualite_egale_vs_controle_f32_appris_top1'] else 'non':>5s} "
            f"{'OUI' if res['porte_div10_vs_top2_f32'] else 'non':>8s} "
            f"{'OUI' if res['porte_div10_vs_dense_f32'] else 'non':>9s}"
        )
    c = r["controles"]
    lignes += [
        "",
        f"  verdict : ÷10 vs top-2 f32 = {v['porte_div10_atteinte_vs_top2_f32']} "
        f"(meilleur {v['meilleur_regime_qualite_egale']} : "
        f"÷{v['meilleur_reduction_vs_top2_f32']} vs top-2, "
        f"÷{v['meilleur_reduction_vs_dense_f32']} vs dense) ; "
        f"÷10 vs dense = {v['porte_div10_atteinte_vs_dense_f32']}",
        f"  contrôles : fuite={c['split']['fuite_octets']} · "
        f"int2 chute={c['quantification_grossiere_int2']['chute_confirmee']} "
        f"(PPL {c['quantification_grossiere_int2']['perplexite_test']}) · "
        f"aléatoire chute={c['poids_aleatoires']['chute_confirmee']} "
        f"(PPL {c['poids_aleatoires']['perplexite_test']}) · "
        f"déterminisme={c['determinisme']['deterministe']} · "
        f"référence f32={c['reference_f32']['f32_reference_reproduite']} · "
        f"original intact={c['modele_original_intact']}",
        f"  refus : {', '.join(f'{k}={v_['statut']}' for k, v_ in c['refus'].items())} · "
        f"JSON strict nan={c['json_strict']['nan_rejete']} inf={c['json_strict']['inf_rejete']}",
        f"  durée : {r['duree_mesure_s']} s",
    ]
    return "\n".join(lignes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="A6.2 — flux d'experts quantifié (f16/int8/int2)")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-flux-quant.json)")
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
    print(_resume_texte(r))
    if args.json:
        a62.ecrire_json_strict(args.json, r)
        print(f"  JSON strict : {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
