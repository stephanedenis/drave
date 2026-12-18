#!/usr/bin/env python3
"""chef_v14_serialiser.py — N6.6f/v14 pièce 1 : sérialiser le chef v14 MLP torch.

POURQUOI. Le banc `tools/chef_v14_mlp_torch.py` calcule les métriques du MLP torch
(384→64→14, ReLU, dropout 0.2, arrêt précoce) sur `Z_mots`, mais ne conserve aucun
poids. Cette pièce fige les 5 modèles de folds (poids + scalers d'entrée) dans un
`.npz` compact et un `.meta.json` (sha256 du `.npz`, hyperparamètres, scalers,
métriques par fold), puis recharge le tout sans torch et vérifie que l'inférence
reproduit les prédictions et les métriques d'entraînement.

PÉRIMÈTRE. Le chef reste **sous le lexique** (MRR 0,0209 vs 0,0262) et **non intégré**.
Aucun checkpoint existant n'est touché. Entraînement CPU uniquement.

USAGE.
  work/venv-torch/bin/python tools/chef_v14_serialiser.py serialiser
  python3 tools/chef_v14_serialiser.py verifier
  python3 tools/chef_v14_serialiser.py controles

SORTIES (serialiser). `reports/chef-v14-mlp-torch.npz`,
`reports/chef-v14-mlp-torch.meta.json`, `reports/chef-v14-checkpoint.json`,
`reports/rapport-chef-v14-checkpoint.md`, et
`work/chef-v14/predictions-entrainement.npz` (prédictions de référence).

"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import pathlib
import random
import sys
import tempfile

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.chef_v14 import corr_centree, mrr  # noqa: E402

SCHEMA_META = "drave.chef-v14-mlp-torch.meta"
SCHEMA_CHECKPOINT = "drave.chef-v14-checkpoint"
VERSION = 1
TOLERANCE_MAX_ABS = 1e-5
TOLERANCE_MOYENNE_ABS = 1e-6

DEFAUTS = {
    "etats": RACINE / "work/nuit-27-11/etats-2k.npz",
    "source": RACINE / "work/nuit-27-11/paires-30k.json",
    "npz": RACINE / "reports/chef-v14-mlp-torch.npz",
    "meta": RACINE / "reports/chef-v14-mlp-torch.meta.json",
    "predictions": RACINE / "work/chef-v14/predictions-entrainement.npz",
    "reference_json": RACINE / "reports/chef-v14-mlp-torch.json",
    "checkpoint_json": RACINE / "reports/chef-v14-checkpoint.json",
    "rapport": RACINE / "reports/rapport-chef-v14-checkpoint.md",
}


class RefusCheckpoint(Exception):
    """Refus nommé : le code est stable, le message est explicite et préfixé REFUS[code]."""

    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"REFUS[{code}] {message}")


def sha256_fichier(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def ecrire_json_strict(chemin: pathlib.Path, obj) -> None:
    """Écrit un JSON strict : pas de NaN/Infinity, sérialisation vérifiée avant écriture."""
    texte = json.dumps(obj, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")


def chemin_relatif(p: pathlib.Path) -> str:
    p = pathlib.Path(p).resolve()
    try:
        return str(p.relative_to(RACINE))
    except ValueError:
        return str(p)


def _cle(d, nom: str, ctx: str = ""):
    if not isinstance(d, dict) or nom not in d:
        raise RefusCheckpoint("meta_invalide", f"clé absente : {ctx}{nom}")
    return d[nom]


def _entier_positif(v, nom: str) -> int:
    if isinstance(v, bool) or not isinstance(v, int) or v <= 0:
        raise RefusCheckpoint("meta_invalide", f"{nom} doit être un entier positif")
    return v


def _nombre_fini(v, nom: str) -> float:
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not np.isfinite(float(v)):
        raise RefusCheckpoint("meta_invalide", f"{nom} doit être un nombre fini")
    return float(v)


def valider_meta(meta) -> None:
    if not isinstance(meta, dict):
        raise RefusCheckpoint("meta_invalide", "le meta doit être un objet JSON")
    if meta.get("schema") != SCHEMA_META:
        raise RefusCheckpoint("schema_invalide", f"schéma meta {meta.get('schema')!r} != {SCHEMA_META!r}")
    if meta.get("version") != VERSION:
        raise RefusCheckpoint("version_invalide", f"version meta {meta.get('version')!r} != {VERSION}")
    if "sha256" not in meta:
        raise RefusCheckpoint("sha256_absent", "sha256 absent du meta")
    sha = meta["sha256"]
    if (not isinstance(sha, str) or len(sha) != 64
            or any(c not in "0123456789abcdefABCDEF" for c in sha)):
        raise RefusCheckpoint("sha256_invalide", "sha256 mal formé (64 caractères hexadécimaux attendus)")
    dispositif = _cle(meta, "dispositif")
    if not isinstance(dispositif, dict):
        raise RefusCheckpoint("meta_invalide", "dispositif doit être un objet")
    folds = _entier_positif(_cle(dispositif, "folds"), "dispositif.folds")
    hyper = _cle(meta, "hyperparametres")
    if not isinstance(hyper, dict):
        raise RefusCheckpoint("meta_invalide", "hyperparametres doit être un objet")
    for cle in ("entree", "cache", "sortie"):
        _entier_positif(_cle(hyper, cle, "hyperparametres."), f"hyperparametres.{cle}")
    _entier_positif(_cle(hyper, "epoques_max", "hyperparametres."), "hyperparametres.epoques_max")
    _entier_positif(_cle(hyper, "patience", "hyperparametres."), "hyperparametres.patience")
    for cle in ("dropout", "lr", "weight_decay"):
        _nombre_fini(_cle(hyper, cle, "hyperparametres."), f"hyperparametres.{cle}")
    scalers = _cle(meta, "scalers")
    if not isinstance(scalers, dict) or not isinstance(scalers.get("par_fold"), dict):
        raise RefusCheckpoint("meta_invalide", "scalers.par_fold doit être un objet")
    par_fold = _cle(meta, "par_fold")
    if not isinstance(par_fold, list) or len(par_fold) != folds:
        raise RefusCheckpoint("meta_invalide", f"par_fold doit être une liste de {folds} folds")
    entree = hyper["entree"]
    for f in range(folds):
        entree_f = par_fold[f]
        if not isinstance(entree_f, dict) or entree_f.get("fold") != f:
            raise RefusCheckpoint("meta_invalide", f"par_fold[{f}] doit décrire le fold {f}")
        indices = _cle(entree_f, "test_indices", f"par_fold[{f}].")
        if (not isinstance(indices, list) or not indices
                or any(isinstance(i, bool) or not isinstance(i, int) or i < 0 for i in indices)):
            raise RefusCheckpoint("meta_invalide", f"par_fold[{f}].test_indices invalide")
        n_test = _cle(entree_f, "n_test", f"par_fold[{f}].")
        if n_test != len(indices):
            raise RefusCheckpoint("meta_invalide", f"par_fold[{f}].n_test != len(test_indices)")
        _entier_positif(entree_f.get("n_train"), f"par_fold[{f}].n_train")
        _nombre_fini(_cle(entree_f, "mrr", f"par_fold[{f}]."), f"par_fold[{f}].mrr")
        _nombre_fini(_cle(entree_f, "corr", f"par_fold[{f}]."), f"par_fold[{f}].corr")
        sc = scalers["par_fold"].get(f"f{f}")
        if not isinstance(sc, dict):
            raise RefusCheckpoint("meta_invalide", f"scalers.par_fold.f{f} absent")
        for nom in ("mean", "std"):
            arr = sc.get(nom)
            if not isinstance(arr, list) or len(arr) != entree:
                raise RefusCheckpoint("meta_invalide", f"scalers.par_fold.f{f}.{nom} doit avoir {entree} valeurs")
            for j, v in enumerate(arr):
                _nombre_fini(v, f"scalers.par_fold.f{f}.{nom}[{j}]")
    metriques = _cle(meta, "metriques")
    if not isinstance(metriques, dict) or "mlp_torch" not in metriques:
        raise RefusCheckpoint("meta_invalide", "metriques.mlp_torch absent")


def charger_meta(meta_path: pathlib.Path) -> dict:
    meta_path = pathlib.Path(meta_path)
    if not meta_path.is_file():
        raise RefusCheckpoint("meta_absent", f"meta introuvable : {meta_path}")
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise RefusCheckpoint("meta_invalide", f"lecture JSON impossible : {exc}") from exc
    valider_meta(meta)
    return meta


def charger_checkpoint(npz_path: pathlib.Path, meta_path: pathlib.Path) -> dict:
    """Charge et valide le checkpoint : sha256, tenseurs requis, formes, finitude, scalers."""
    npz_path, meta_path = pathlib.Path(npz_path), pathlib.Path(meta_path)
    meta = charger_meta(meta_path)
    if not npz_path.is_file():
        raise RefusCheckpoint("npz_absent", f"fichier npz introuvable : {npz_path}")
    sha_observe = sha256_fichier(npz_path)
    if sha_observe != meta["sha256"].lower():
        raise RefusCheckpoint(
            "sha256_altere",
            f"sha256 du npz {sha_observe} != sha256 du meta {meta['sha256'].lower()}",
        )
    hyper = meta["hyperparametres"]
    entree, cache, sortie = hyper["entree"], hyper["cache"], hyper["sortie"]
    folds = meta["dispositif"]["folds"]
    attendus = [
        ("w1", (cache, entree)),
        ("b1", (cache,)),
        ("w2", (sortie, cache)),
        ("b2", (sortie,)),
        ("x_mean", (entree,)),
        ("x_std", (entree,)),
    ]
    resultat_folds = []
    nb_tenseurs = 0
    try:
        with np.load(npz_path, allow_pickle=False) as z:
            fichiers = list(z.files)
            for f in range(folds):
                donnees = {"fold": f,
                           "test_indices": np.asarray(meta["par_fold"][f]["test_indices"], dtype=np.int64)}
                for suffixe, forme in attendus:
                    nom = f"f{f}_{suffixe}"
                    if nom not in fichiers:
                        raise RefusCheckpoint("tenseur_manquant", f"tenseur manquant : {nom}")
                    arr = np.asarray(z[nom])
                    if tuple(arr.shape) != tuple(forme):
                        raise RefusCheckpoint(
                            "forme_invalide",
                            f"tenseur {nom} : forme {tuple(arr.shape)} != attendue {tuple(forme)}",
                        )
                    if not np.issubdtype(arr.dtype, np.floating):
                        raise RefusCheckpoint("type_invalide", f"tenseur {nom} : dtype flottant attendu, reçu {arr.dtype}")
                    if not np.all(np.isfinite(arr)):
                        raise RefusCheckpoint("valeur_non_finie", f"tenseur {nom} contient NaN/Inf")
                    donnees[suffixe] = np.asarray(arr, dtype=np.float64 if suffixe.startswith("x_") else np.float32)
                    nb_tenseurs += 1
                # Cohérence des scalers entre le meta et le npz.
                sc_meta = meta["scalers"]["par_fold"][f"f{f}"]
                for nom_s, cle_s in (("x_mean", "mean"), ("x_std", "std")):
                    arr_meta = np.asarray(sc_meta[cle_s], dtype=np.float64)
                    if not np.array_equal(donnees[nom_s], arr_meta):
                        raise RefusCheckpoint(
                            "scalers_divergents",
                            f"scalers divergents pour f{f} ({cle_s}) entre le meta et le npz",
                        )
                if np.any(donnees["x_std"] <= 0):
                    raise RefusCheckpoint("scalers_invalides", f"scalers f{f} : x_std doit être strictement positif")
                resultat_folds.append(donnees)
    except RefusCheckpoint:
        raise
    except Exception as exc:
        raise RefusCheckpoint("npz_invalide", f"lecture npz impossible : {exc}") from exc
    return {
        "meta": meta,
        "sha256": sha_observe,
        "taille_octets": int(npz_path.stat().st_size),
        "nb_tenseurs": nb_tenseurs,
        "folds": resultat_folds,
    }


def inferer_fold(checkpoint: dict, fold: int, Z: np.ndarray) -> np.ndarray:
    """Inférence numpy (float64) d'un fold : standardisation, MLP ReLU, clamp, normalisation."""
    donnees = checkpoint["folds"][fold]
    Z = np.asarray(Z, dtype=np.float64)
    if Z.ndim != 2 or Z.shape[1] != donnees["x_mean"].shape[0]:
        raise RefusCheckpoint(
            "forme_entree_invalide",
            f"entrée {tuple(Z.shape)} incompatible avec {donnees['x_mean'].shape[0]} traits",
        )
    x = (Z - donnees["x_mean"]) / donnees["x_std"]
    w1 = donnees["w1"].astype(np.float64)
    b1 = donnees["b1"].astype(np.float64)
    w2 = donnees["w2"].astype(np.float64)
    b2 = donnees["b2"].astype(np.float64)
    h = np.maximum(0.0, x @ w1.T + b1)
    out = h @ w2.T + b2
    o = np.maximum(out, 0.0)
    s = o.sum(axis=1, keepdims=True)
    s = np.where(s == 0.0, 1.0, s)
    return o / s


def _agreger(resultats: dict) -> dict:
    agregat = {}
    for nom, v in resultats.items():
        agregat[nom] = {
            "mrr_moyen": round(float(np.mean(v["mrr"])), 4),
            "mrr_ecart": round(float(np.std(v["mrr"])), 4),
            "mrr_par_fold": [float(x) for x in v["mrr"]],
        }
        if "corr" in v:
            agregat[nom]["corr_moyenne"] = round(float(np.mean(v["corr"])), 4)
    return agregat


def comparer_avec_reference(agregat: dict, reference: dict) -> list[str]:
    ecarts = []
    ref_ag = reference.get("agregat", {})
    for nom in ("lexique", "ridge", "mlp_torch", "mlp_torch_nul"):
        if nom not in ref_ag:
            ecarts.append(f"référence sans {nom}")
            continue
        for cle in ("mrr_moyen", "mrr_ecart", "mrr_par_fold", "corr_moyenne"):
            if cle in ref_ag[nom]:
                if agregat.get(nom, {}).get(cle) != ref_ag[nom][cle]:
                    ecarts.append(
                        f"{nom}.{cle}: obtenu {agregat.get(nom, {}).get(cle)!r} "
                        f"!= référence {ref_ag[nom][cle]!r}"
                    )
    ref_comp = reference.get("comparaison", {})
    attendu_comp = {
        "torch_bat_ridge": bool(agregat["mlp_torch"]["mrr_moyen"] > agregat["ridge"]["mrr_moyen"]),
        "torch_bat_lexique": bool(agregat["mlp_torch"]["mrr_moyen"] > agregat["lexique"]["mrr_moyen"]),
    }
    for cle, val in attendu_comp.items():
        if cle in ref_comp and bool(ref_comp[cle]) != val:
            ecarts.append(f"comparaison.{cle}: obtenu {val!r} != référence {ref_comp[cle]!r}")
    return ecarts


def verifier_rechargement(
    npz_path: pathlib.Path,
    meta_path: pathlib.Path,
    predictions_path: pathlib.Path,
    etats_path: pathlib.Path,
) -> dict:
    """Recharge le checkpoint et vérifie prédictions et métriques contre l'entraînement."""
    ckpt = charger_checkpoint(npz_path, meta_path)
    meta = ckpt["meta"]
    predictions_path, etats_path = pathlib.Path(predictions_path), pathlib.Path(etats_path)
    if not predictions_path.is_file():
        raise RefusCheckpoint("predictions_absentes", f"prédictions de référence introuvables : {predictions_path}")
    if not etats_path.is_file():
        raise RefusCheckpoint("etats_absents", f"états introuvables : {etats_path}")
    with np.load(etats_path, allow_pickle=False) as d:
        Y = np.asarray(d["Y"], dtype=np.float64)
        Z = np.asarray(d["Z_mots"], dtype=np.float64)
    with np.load(predictions_path, allow_pickle=False) as p:
        fichiers_pred = set(p.files)
        pred_ref = {f: np.asarray(p[f"f{f}_P"], dtype=np.float64) for f in range(len(ckpt["folds"])) if f"f{f}_P" in fichiers_pred}
        idx_ref = {f: np.asarray(p[f"f{f}_test_idx"], dtype=np.int64) for f in range(len(ckpt["folds"])) if f"f{f}_test_idx" in fichiers_pred}

    max_global = 0.0
    somme_abs = 0.0
    n_total = 0
    folds_res = []
    mrrs, corrs = [], []
    paires_vues = set()
    for f in range(len(ckpt["folds"])):
        donnees = ckpt["folds"][f]
        if f not in pred_ref:
            raise RefusCheckpoint("prediction_manquante", f"prédictions manquantes : f{f}_P")
        if f in idx_ref and not np.array_equal(idx_ref[f], donnees["test_indices"]):
            raise RefusCheckpoint("indices_divergents", f"indices de test divergents pour le fold {f}")
        tid = donnees["test_indices"]
        if np.any(tid >= len(Y)):
            raise RefusCheckpoint("indice_hors_bornes", f"fold {f} : indice de test >= {len(Y)}")
        P_ref = pred_ref[f]
        P_new = inferer_fold(ckpt, f, Z[tid])
        if P_new.shape != P_ref.shape:
            raise RefusCheckpoint(
                "forme_prediction_invalide",
                f"fold {f} : prédictions {P_new.shape} != référence {P_ref.shape}",
            )
        diff = np.abs(P_new - P_ref)
        max_f = float(diff.max()) if diff.size else 0.0
        moy_f = float(diff.mean()) if diff.size else 0.0
        max_global = max(max_global, max_f)
        somme_abs += float(diff.sum())
        n_total += int(diff.size)
        if max_f > TOLERANCE_MAX_ABS or moy_f > TOLERANCE_MOYENNE_ABS:
            raise RefusCheckpoint(
                "prediction_divergente",
                f"fold {f} : max_abs={max_f:.3e} (tol {TOLERANCE_MAX_ABS:.1e}), "
                f"moyenne_abs={moy_f:.3e} (tol {TOLERANCE_MOYENNE_ABS:.1e})",
            )
        mrr_f = round(mrr(P_new, Y[tid]), 4)
        corr_f = round(corr_centree(P_new, Y[tid]), 4)
        mrr_meta = float(meta["par_fold"][f]["mrr"])
        corr_meta = float(meta["par_fold"][f]["corr"])
        if mrr_f != mrr_meta or corr_f != corr_meta:
            raise RefusCheckpoint(
                "metrique_divergente",
                f"fold {f} : mrr={mrr_f} (meta {mrr_meta}), corr={corr_f} (meta {corr_meta})",
            )
        mrrs.append(mrr_f)
        corrs.append(corr_f)
        paires_vues.update(int(i) for i in tid)
        folds_res.append({
            "fold": f,
            "n_test": int(len(tid)),
            "max_abs_diff": max_f,
            "moyenne_abs_diff": moy_f,
            "mrr": mrr_f,
            "corr": corr_f,
            "mrr_meta": mrr_meta,
            "corr_meta": corr_meta,
        })
    moyenne_globale = somme_abs / n_total if n_total else 0.0
    recalcule = _agreger({"mlp_torch": {"mrr": mrrs, "corr": corrs}})["mlp_torch"]
    recalcule["corr_par_fold"] = corrs
    attendu = dict(meta["metriques"]["mlp_torch"])
    if recalcule != attendu:
        raise RefusCheckpoint(
            "metrique_divergente",
            f"agrégat mlp_torch recalculé {recalcule!r} != meta {attendu!r}",
        )
    return {
        "ok": True,
        "sha256_verifie": True,
        "sha256": ckpt["sha256"],
        "tenseurs_verifies": True,
        "nb_tenseurs": ckpt["nb_tenseurs"],
        "npz_taille_octets": ckpt["taille_octets"],
        "tolerance": {"max_abs": TOLERANCE_MAX_ABS, "moyenne_abs": TOLERANCE_MOYENNE_ABS},
        "max_abs_diff": max_global,
        "moyenne_abs_diff": moyenne_globale,
        "paires_verifiees": len(paires_vues),
        "predictions_reproduites": True,
        "metriques_reproduites": True,
        "folds": folds_res,
        "metriques_recalculees": {"mlp_torch": recalcule},
    }


def _reconstruire_npz(src: pathlib.Path, dest: pathlib.Path, supprimer=None, forme=None, perturbation=None) -> None:
    with np.load(src, allow_pickle=False) as z:
        arrays = {k: np.array(z[k]) for k in z.files}
    if supprimer is not None:
        arrays.pop(supprimer)
    if forme is not None:
        nom, nouvelle_forme = forme
        arrays[nom] = np.zeros(nouvelle_forme, dtype=arrays[nom].dtype)
    if perturbation is not None:
        nom, delta = perturbation
        arrays[nom] = arrays[nom] + delta
    np.savez_compressed(dest, **arrays)


def _ecrire_meta_copie(meta: dict, dest: pathlib.Path, sha: str) -> None:
    copie = json.loads(json.dumps(meta))
    copie["sha256"] = sha
    ecrire_json_strict(dest, copie)


def _attendre_refus(fonction, code_attendu: str) -> dict:
    try:
        fonction()
    except RefusCheckpoint as exc:
        if exc.code != code_attendu:
            raise AssertionError(f"refus {exc.code} au lieu de {code_attendu}: {exc}") from exc
        return {
            "refus_attendu": code_attendu,
            "refus_obtenu": exc.code,
            "nomme": True,
            "message": str(exc)[:300],
        }
    raise AssertionError(f"aucun refus émis ; {code_attendu} attendu")


def controles_negatifs(
    npz_path: pathlib.Path,
    meta_path: pathlib.Path,
    predictions_path: pathlib.Path,
    etats_path: pathlib.Path,
) -> dict:
    """Exécute les contrôles négatifs sur des copies temporaires, sans toucher aux originaux."""
    npz_path, meta_path = pathlib.Path(npz_path), pathlib.Path(meta_path)
    meta = charger_meta(meta_path)
    resultats = {}
    with tempfile.TemporaryDirectory(prefix="chef-v14-controles-") as tmp:
        tmp = pathlib.Path(tmp)

        # 1. sha256 altéré dans le meta -> refus nommé sha256_altere.
        sha = meta["sha256"]
        sha_altere = ("0" if sha[0] != "0" else "1") + sha[1:]
        meta_sha = tmp / "meta-sha-altere.json"
        _ecrire_meta_copie(meta, meta_sha, sha_altere)
        resultats["sha256_altere"] = _attendre_refus(
            lambda: charger_checkpoint(npz_path, meta_sha), "sha256_altere"
        )

        # 2. tenseur manquant (f0_w1) avec sha du npz modifié recalculé -> refus nommé tenseur_manquant.
        npz_manquant = tmp / "npz-tenseur-manquant.npz"
        _reconstruire_npz(npz_path, npz_manquant, supprimer="f0_w1")
        meta_manquant = tmp / "meta-tenseur-manquant.json"
        _ecrire_meta_copie(meta, meta_manquant, sha256_fichier(npz_manquant))
        resultats["tenseur_manquant"] = _attendre_refus(
            lambda: charger_checkpoint(npz_manquant, meta_manquant), "tenseur_manquant"
        )

        # 3. mauvaise forme (f1_w2 : (14, 64) -> (14, 63)) -> refus nommé forme_invalide.
        npz_forme = tmp / "npz-forme-invalide.npz"
        _reconstruire_npz(npz_path, npz_forme, forme=("f1_w2", (14, 63)))
        meta_forme = tmp / "meta-forme-invalide.json"
        _ecrire_meta_copie(meta, meta_forme, sha256_fichier(npz_forme))
        resultats["forme_invalide"] = _attendre_refus(
            lambda: charger_checkpoint(npz_forme, meta_forme), "forme_invalide"
        )

        # 4. poids altéré (f0_b2 + 0,05) avec sha recalculé -> l'inférence diverge, refus nommé.
        npz_perturbe = tmp / "npz-prediction-divergente.npz"
        _reconstruire_npz(npz_path, npz_perturbe, perturbation=("f0_b2", 0.05))
        meta_perturbe = tmp / "meta-prediction-divergente.json"
        _ecrire_meta_copie(meta, meta_perturbe, sha256_fichier(npz_perturbe))
        resultats["prediction_divergente"] = _attendre_refus(
            lambda: verifier_rechargement(npz_perturbe, meta_perturbe, predictions_path, etats_path),
            "prediction_divergente",
        )
    return resultats


def serialiser(args) -> dict:
    """Entraîne selon la recette du banc, sérialise, recharge, vérifie et écrit les rapports."""
    try:
        import torch
        import torch.nn as nn
    except Exception as exc:  # pragma: no cover
        raise SystemExit(
            "torch requis pour la sérialisation ; utiliser work/venv-torch/bin/python "
            f"(erreur : {exc})"
        ) from exc
    from tools.chef_v14 import chef_ridge
    from tools.v14_francais import construire_lexique, mots_fr, predire as predire_lexique

    etats_path = pathlib.Path(args.etats)
    source_path = pathlib.Path(args.source)
    npz_path = pathlib.Path(args.npz)
    meta_path = pathlib.Path(args.meta)
    predictions_path = pathlib.Path(args.predictions)
    reference_path = pathlib.Path(args.reference_json)
    checkpoint_path = pathlib.Path(args.checkpoint_json)
    rapport_path = pathlib.Path(args.rapport)

    if not etats_path.is_file():
        raise RefusCheckpoint("etats_absents", f"états introuvables : {etats_path}")
    if not source_path.is_file():
        raise RefusCheckpoint("source_absente", f"source introuvable : {source_path}")
    if not reference_path.is_file():
        raise RefusCheckpoint("reference_absente", f"JSON de référence introuvable : {reference_path}")
    reference = json.loads(reference_path.read_text(encoding="utf-8"))

    d = np.load(etats_path, allow_pickle=False)
    Y = d["Y"]
    Z = d["Z_mots"]
    if Z.shape[1] != 384 or Y.shape[1] != 14:
        raise RefusCheckpoint(
            "dimensions_inattendues",
            f"Z_mots {Z.shape} / Y {Y.shape} != attendus (2000,384) / (2000,14)",
        )
    raw = json.loads(source_path.read_text(encoding="utf-8"))
    random.Random(args.graine).shuffle(raw)
    docs = [mots_fr(p["fr"]) for p in raw[: len(Y)] if p.get("fr") and p.get("en")]
    idx = list(range(len(Y)))
    random.Random(args.graine).shuffle(idx)
    taille = len(idx) // args.folds
    splits = [
        (idx[: f * taille] + idx[(f + 1) * taille:], idx[f * taille: (f + 1) * taille])
        for f in range(args.folds)
    ]

    res = {
        "lexique": {"mrr": [], "corr": []},
        "ridge": {"mrr": [], "corr": []},
        "mlp_torch": {"mrr": [], "corr": []},
        "mlp_torch_nul": {"mrr": []},
    }
    arrays_npz = {}
    arrays_pred = {}
    par_fold = []
    scalers_meta = {}

    for f, (train, test) in enumerate(splits):
        m, e = Z[train].mean(0), Z[train].std(0)
        e = np.where(e == 0, 1.0, e)
        Xtr, Xte = (Z[train] - m) / e, (Z[test] - m) / e
        Ytr, Yte = Y[train], Y[test]
        vocab = sorted({w for i in train for w in docs[i]})
        vi = {w: j for j, w in enumerate(vocab)}
        Ybar, L = construire_lexique(docs, Y, vi, train)
        Pl = np.array([predire_lexique(docs[i], Ybar, L, vi) for i in test])
        res["lexique"]["mrr"].append(round(mrr(Pl, Yte), 4))
        res["lexique"]["corr"].append(round(corr_centree(Pl, Yte), 4))
        Pr, _ = chef_ridge(Z[train], Ytr, Z[test], 20, 10.0)
        res["ridge"]["mrr"].append(round(mrr(Pr, Yte), 4))
        res["ridge"]["corr"].append(round(corr_centree(Pr, Yte), 4))

        class MLP(nn.Module):
            def __init__(self):
                super().__init__()
                self.net = nn.Sequential(
                    nn.Linear(384, args.h), nn.ReLU(), nn.Dropout(args.dropout), nn.Linear(args.h, 14)
                )

            def forward(self, x):
                return self.net(x)

        def entrainer(cible, capturer=False):
            torch.manual_seed(args.graine + f)
            modele = MLP()
            opt = torch.optim.Adam(modele.parameters(), lr=args.lr, weight_decay=args.wd)
            nval = max(1, int(0.1 * len(Xtr)))
            Xv = torch.tensor(Xtr[-nval:], dtype=torch.float32)
            Yv = torch.tensor(cible[-nval:], dtype=torch.float32)
            Xa = torch.tensor(Xtr[:-nval], dtype=torch.float32)
            Ya = torch.tensor(cible[:-nval], dtype=torch.float32)
            meilleur, patience = 1e9, 0
            for ep in range(args.epoques):
                modele.train()
                opt.zero_grad()
                out = modele(Xa)
                o = torch.clamp(out, min=0)
                s = o.sum(1, keepdim=True)
                s[s == 0] = 1
                ((o / s - Ya) ** 2).mean().backward()
                opt.step()
                modele.eval()
                with torch.no_grad():
                    ov = modele(Xv)
                    ov = torch.clamp(ov, min=0)
                    sv = ov.sum(1, keepdim=True)
                    sv[sv == 0] = 1
                    perte = float(((ov / sv - Yv) ** 2).mean())
                if perte < meilleur - 1e-6:
                    meilleur, patience = perte, 0
                else:
                    patience += 1
                    if patience >= args.patience:
                        break
            modele.eval()
            with torch.no_grad():
                out = modele(torch.tensor(Xte, dtype=torch.float32))
                o = torch.clamp(out, min=0)
                s = o.sum(1, keepdim=True)
                s[s == 0] = 1
                P = (o / s).numpy()
            if capturer:
                etat = {k: v.detach().cpu().numpy().copy() for k, v in modele.state_dict().items()}
                infos = {
                    "epoques_effectuees": int(ep + 1) if args.epoques > 0 else 0,
                    "meilleure_perte_validation": float(meilleur),
                }
                return P, etat, infos
            return P

        Pm, etat_f, infos_f = entrainer(Ytr, capturer=True)
        res["mlp_torch"]["mrr"].append(round(mrr(Pm, Yte), 4))
        res["mlp_torch"]["corr"].append(round(corr_centree(Pm, Yte), 4))
        perm = np.random.default_rng(args.graine + 100 + f).permutation(len(train))
        Pn = entrainer(Y[perm])
        res["mlp_torch_nul"]["mrr"].append(round(mrr(Pn, Yte), 4))

        arrays_npz[f"f{f}_w1"] = np.asarray(etat_f["net.0.weight"], dtype=np.float32)
        arrays_npz[f"f{f}_b1"] = np.asarray(etat_f["net.0.bias"], dtype=np.float32)
        arrays_npz[f"f{f}_w2"] = np.asarray(etat_f["net.3.weight"], dtype=np.float32)
        arrays_npz[f"f{f}_b2"] = np.asarray(etat_f["net.3.bias"], dtype=np.float32)
        arrays_npz[f"f{f}_x_mean"] = np.asarray(m, dtype=np.float64)
        arrays_npz[f"f{f}_x_std"] = np.asarray(e, dtype=np.float64)
        arrays_pred[f"f{f}_P"] = np.asarray(Pm, dtype=np.float32)
        arrays_pred[f"f{f}_test_idx"] = np.asarray(test, dtype=np.int64)
        scalers_meta[f"f{f}"] = {
            "mean": [float(x) for x in np.asarray(m, dtype=np.float64)],
            "std": [float(x) for x in np.asarray(e, dtype=np.float64)],
        }
        par_fold.append({
            "fold": f,
            "n_train": int(len(train)),
            "n_test": int(len(test)),
            "test_indices": [int(i) for i in test],
            "tenseurs": {
                "w1": f"f{f}_w1", "b1": f"f{f}_b1", "w2": f"f{f}_w2", "b2": f"f{f}_b2",
                "x_mean": f"f{f}_x_mean", "x_std": f"f{f}_x_std",
            },
            "mrr": res["mlp_torch"]["mrr"][-1],
            "corr": res["mlp_torch"]["corr"][-1],
            "epoques_effectuees": infos_f["epoques_effectuees"],
            "meilleure_perte_validation": round(infos_f["meilleure_perte_validation"], 8),
        })
        print(
            f"[torch] fold {f} : lexique {res['lexique']['mrr'][-1]:.4f} · ridge {res['ridge']['mrr'][-1]:.4f} · "
            f"torch {res['mlp_torch']['mrr'][-1]:.4f} (corr {res['mlp_torch']['corr'][-1]:+.3f}) · "
            f"nul {res['mlp_torch_nul']['mrr'][-1]:.4f}",
            file=sys.stderr, flush=True,
        )

    agregat = _agreger(res)
    ecarts = comparer_avec_reference(agregat, reference)
    if ecarts:
        raise RefusCheckpoint("reproduction_non_conforme", "; ".join(ecarts[:6]))

    npz_path.parent.mkdir(parents=True, exist_ok=True)
    predictions_path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(npz_path, **arrays_npz)
    np.savez_compressed(predictions_path, **arrays_pred)
    sha = sha256_fichier(npz_path)
    taille_octets = int(npz_path.stat().st_size)
    nb_poids = int(args.folds * (64 * 384 + 64 + 14 * 64 + 14))
    nb_scalers = int(args.folds * (384 + 384))

    metriques = json.loads(json.dumps(agregat))
    metriques["mlp_torch"]["corr_par_fold"] = [float(x) for x in res["mlp_torch"]["corr"]]
    metriques["lexique"]["corr_par_fold"] = [float(x) for x in res["lexique"]["corr"]]
    metriques["ridge"]["corr_par_fold"] = [float(x) for x in res["ridge"]["corr"]]
    comparaison = {
        "torch_bat_ridge": bool(agregat["mlp_torch"]["mrr_moyen"] > agregat["ridge"]["mrr_moyen"]),
        "torch_bat_lexique": bool(agregat["mlp_torch"]["mrr_moyen"] > agregat["lexique"]["mrr_moyen"]),
        "sous_lexique": bool(agregat["mlp_torch"]["mrr_moyen"] < agregat["lexique"]["mrr_moyen"]),
        "integre": False,
        "verdict": "sous_le_lexique_non_integre",
        "ecart_mrr_lexique_moins_torch": round(
            float(agregat["lexique"]["mrr_moyen"] - agregat["mlp_torch"]["mrr_moyen"]), 4
        ),
    }
    date_jour = datetime.date.today().isoformat()
    meta = {
        "schema": SCHEMA_META,
        "version": VERSION,
        "date": date_jour,
        "chef": "v14-mlp-torch",
        "statut": "sous_le_lexique_non_integre",
        "sous_lexique": True,
        "integre": False,
        "fichier_npz": chemin_relatif(npz_path),
        "sha256": sha,
        "npz_taille_octets": taille_octets,
        "dispositif": {
            "paires": int(len(Y)),
            "features": "Z_mots",
            "etats": chemin_relatif(etats_path),
            "source": chemin_relatif(source_path),
            "torch": str(torch.__version__),
            "graine": int(args.graine),
            "folds": int(args.folds),
            "cpu_uniquement": True,
        },
        "hyperparametres": {
            "architecture": f"384->{args.h}->14",
            "entree": 384,
            "cache": int(args.h),
            "sortie": 14,
            "activation": "ReLU",
            "dropout": float(args.dropout),
            "optimiseur": "Adam",
            "lr": float(args.lr),
            "weight_decay": float(args.wd),
            "epoques_max": int(args.epoques),
            "patience": int(args.patience),
            "fraction_validation": 0.1,
            "perte": "MSE sur distribution normalisee (clamp >= 0, somme = 1)",
            "arret_precoce": (
                "perte de validation, patience 20, delta 1e-6, poids finaux conserves "
                "(pas de restauration du meilleur poids)"
            ),
            "restauration_meilleur_poids": False,
            "graine_par_fold": "graine + fold",
            "decoupage": "random.Random(graine).shuffle(range(2000)), 5 folds contigus de 400",
            "standardisation": "ajustee sur le train du fold, std nul remplace par 1.0",
        },
        "scalers": {
            "type": "zscore",
            "formule": "(Z - mean) / std",
            "ajustement": "train_fold_uniquement",
            "stockage_npz": {"mean": "f{f}_x_mean", "std": "f{f}_x_std"},
            "par_fold": scalers_meta,
        },
        "par_fold": par_fold,
        "metriques": metriques,
        "comparaison": comparaison,
        "reference_json": chemin_relatif(reference_path),
        "reference_json_identique": True,
        "predictions_entrainement": chemin_relatif(predictions_path),
        "tolerance_rechargement": {
            "max_abs": TOLERANCE_MAX_ABS,
            "moyenne_abs": TOLERANCE_MOYENNE_ABS,
            "unite": "probabilite par paire (écart inference numpy float64 vs prédictions torch float32)",
            "comparaison_metriques": "égalité exacte après arrondi à 4 décimales",
        },
        "nb_flottants_poids": nb_poids,
        "nb_flottants_scalers": nb_scalers,
    }
    ecrire_json_strict(meta_path, meta)

    verification = verifier_rechargement(npz_path, meta_path, predictions_path, etats_path)
    controles = controles_negatifs(npz_path, meta_path, predictions_path, etats_path)
    checkpoint = {
        "schema": SCHEMA_CHECKPOINT,
        "version": VERSION,
        "date": date_jour,
        "piece": "N6.6f/v14 piece 1",
        "chef": "v14-mlp-torch",
        "statut": "sous_le_lexique_non_integre",
        "sous_lexique": True,
        "integre": False,
        "fichiers": {
            "npz": chemin_relatif(npz_path),
            "meta": chemin_relatif(meta_path),
            "predictions_entrainement": chemin_relatif(predictions_path),
            "reference_json": chemin_relatif(reference_path),
            "rapport": chemin_relatif(rapport_path),
        },
        "sha256_npz": sha,
        "npz_taille_octets": taille_octets,
        "nb_flottants_poids": nb_poids,
        "nb_flottants_scalers": nb_scalers,
        "dispositif": meta["dispositif"],
        "hyperparametres": meta["hyperparametres"],
        "verification": verification,
        "metriques": metriques,
        "comparaison": comparaison,
        "reference_json_identique": True,
        "controles_negatifs": controles,
        "limites": [
            "inférence vérifiée sur les 2 000 paires de work/nuit-27-11/etats-2k.npz "
            "(chaque paire est test dans exactement un fold) ; pas de nouvelles entrées",
            "chargement numpy float64 à partir de poids float32 : écart borné par la tolérance documentée",
            "sha256 couvre le .npz ; le .meta n'est pas scellé cryptographiquement (pas de signature)",
            "dropout 0.2 actif à l'entraînement seulement ; inférence en mode eval",
            "le chef reste sous le lexique et non intégré ; aucun checkpoint existant modifié",
            "reproduction dépendante de torch 2.15.0+cpu, du découpage et de la graine (testée avec work/venv-torch)",
        ],
    }
    ecrire_json_strict(checkpoint_path, checkpoint)
    rapport_path.parent.mkdir(parents=True, exist_ok=True)
    rapport_path.write_text(_rapport_markdown(checkpoint), encoding="utf-8")
    return checkpoint


def _rapport_markdown(checkpoint: dict) -> str:
    v = checkpoint["verification"]
    m = checkpoint["metriques"]
    c = checkpoint["comparaison"]
    def fmt(x):
        return f"{float(x):.4f}".replace(".", ",")
    lignes = [
        "# Rapport — chef v14 MLP torch : checkpoint sérialisé et rechargé",
        "",
        f"Date : {checkpoint['date']} · pièce **N6.6f/v14 pièce 1** · statut : **sous le lexique, non intégré**.",
        "",
        "## Verdict",
        "",
        "Le chef v14 MLP torch (384→64→14, ReLU, dropout 0,2, arrêt précoce, 5 folds, graine 0) "
        "est sérialisé dans un `.npz` compact avec `.meta.json` (sha256, hyperparamètres, scalers, "
        "métriques par fold). Le rechargement sans torch reproduit les prédictions d'entraînement "
        f"(écart max absolu {v['max_abs_diff']:.3e} ≤ tolérance {v['tolerance']['max_abs']:.1e} ; "
        f"moyenne {v['moyenne_abs_diff']:.3e} ≤ {v['tolerance']['moyenne_abs']:.1e}) et les métriques "
        "par fold et agrégées (égalité exacte après arrondi à 4 décimales).",
        "",
        "**Le chef reste sous le lexique et n'est pas intégré** : "
        f"MRR MLP torch {fmt(m['mlp_torch']['mrr_moyen'])} (corr. {m['mlp_torch']['corr_moyenne']:+.4f}) "
        f"< lexique {fmt(m['lexique']['mrr_moyen'])} (corr. {m['lexique']['corr_moyenne']:+.4f}), "
        f"écart MRR {fmt(c['ecart_mrr_lexique_moins_torch'])}. "
        f"Le MLP bat le ridge ({fmt(m['ridge']['mrr_moyen'])}) et le nul ({fmt(m['mlp_torch_nul']['mrr_moyen'])}) "
        "mais pas l'instrument lexique.",
        "",
        "## Chiffres et dispositif",
        "",
        "| lecture | MRR moyen | écart | corr. moyenne |",
        "|---|---:|---:|---:|",
        f"| lexique | {fmt(m['lexique']['mrr_moyen'])} | {fmt(m['lexique']['mrr_ecart'])} | {m['lexique']['corr_moyenne']:+.4f} |",
        f"| ridge | {fmt(m['ridge']['mrr_moyen'])} | {fmt(m['ridge']['mrr_ecart'])} | {m['ridge']['corr_moyenne']:+.4f} |",
        f"| mlp_torch | {fmt(m['mlp_torch']['mrr_moyen'])} | {fmt(m['mlp_torch']['mrr_ecart'])} | {m['mlp_torch']['corr_moyenne']:+.4f} |",
        f"| mlp_torch_nul | {fmt(m['mlp_torch_nul']['mrr_moyen'])} | {fmt(m['mlp_torch_nul']['mrr_ecart'])} | — |",
        "",
        f"- Dispositif : {checkpoint['dispositif']['paires']} paires, features `Z_mots` (384), "
        f"5 folds, graine {checkpoint['dispositif']['graine']}, torch {checkpoint['dispositif']['torch']}, CPU uniquement.",
        f"- Métriques par fold MLP torch : MRR {m['mlp_torch']['mrr_par_fold']} ; "
        f"corr. {m['mlp_torch'].get('corr_par_fold')}.",
        f"- Identiques au JSON de référence `reports/chef-v14-mlp-torch.json` : "
        f"**{checkpoint['reference_json_identique']}** (lexique, ridge, MLP torch, nul, comparaison).",
        f"- Checkpoint : `{checkpoint['fichiers']['npz']}` — {checkpoint['npz_taille_octets']} octets, "
        f"{checkpoint['nb_flottants_poids']} flottants de poids "
        f"({checkpoint['nb_flottants_poids'] // checkpoint['dispositif']['folds']} par fold × {checkpoint['dispositif']['folds']}) "
        f"+ {checkpoint['nb_flottants_scalers']} de scalers ; sha256 `{checkpoint['sha256_npz']}`.",
        f"- Métadonnées : `{checkpoint['fichiers']['meta']}` ; prédictions de référence : "
        f"`{checkpoint['fichiers']['predictions_entrainement']}`.",
        "",
        "## Mesure",
        "",
        "```",
        "work/venv-torch/bin/python tools/chef_v14_serialiser.py serialiser",
        "python3 tools/chef_v14_serialiser.py verifier",
        "python3 -m pytest tools/tests/test_chef_v14_serialiser.py -q",
        "```",
        "",
        f"- Rechargement : {v['paires_verifiees']} paires vérifiées, {v['nb_tenseurs']} tenseurs contrôlés "
        f"(formes, dtypes, finitude), sha256 vérifié ; écart max {v['max_abs_diff']:.3e}, "
        f"moyenne {v['moyenne_abs_diff']:.3e}.",
        "- Inférence de rechargement : numpy float64 (poids float32 relus) ; entraînement torch en float32. "
        "La tolérance est documentée dans le meta (`tolerance_rechargement`).",
        "",
        "## Contrôles négatifs",
        "",
        "| cas | refus nommé | message |",
        "|---|---|---|",
    ]
    for nom, ctrl in checkpoint["controles_negatifs"].items():
        msg = str(ctrl["message"]).replace("|", "\\|")[:180]
        lignes.append(f"| {nom} | `{ctrl['refus_obtenu']}` | {msg} |")
    lignes += [
        "",
        "## Ce qui pourrait le rendre faux",
        "",
        "- Reproduction dépendante de `torch 2.15.0+cpu`, du nombre de threads CPU, de la graine et "
        "de l'ordre de tirage ; toute variation de version ou de matériel peut changer les poids.",
        "- L'arrêt précoce conserve les **poids finaux**, pas le meilleur poids de validation : "
        "c'est le comportement du banc d'origine, documenté dans le meta ; le changer changerait les métriques.",
        "- L'inférence de rechargement fait les produits matrice-vecteur en float64 à partir de poids float32 ; "
        "un accord plus lâche que la tolérance (1e-5 max, 1e-6 moyenne) signalerait un checkpoint altéré.",
        "- Le sha256 lie le `.npz` au `.meta`, mais le `.meta` n'est pas signé : un attaquant qui réécrit "
        "le meta et recalcule le sha peut fabriquer un autre checkpoint cohérent (pas de signature).",
        "- Les prédictions de référence d'entraînement vivent dans `work/chef-v14/` ; le contrôle de "
        "non-régression les utilise et rejoue les métriques contre `etats-2k.npz`.",
        "",
        "## Limites — non testé",
        "",
        "- Pas de test sur des entrées hors `work/nuit-27-11/etats-2k.npz` ni sur d'autres features "
        "(`Z_moyenne`, `Z_derniere`, `Z_max`).",
        "- Pas de format d'export tiers (ONNX, safetensors), pas de GPU, pas de parallélisation.",
        "- Pas de signature cryptographique du meta ni de scellement de l'historique d'entraînement.",
        "- Pas d'intégration au chef : c'est volontaire, le MLP reste sous le lexique ; aucun checkpoint "
        "existant n'a été touché.",
        "",
        "## Prochaine action",
        "",
        "Passer à la pièce suivante de N6.6f/v14 ; ne pas intégrer ce chef tant qu'il reste sous le lexique.",
        "",
        f"Fichier JSON strict : `{chemin_relatif(pathlib.Path(checkpoint['fichiers']['rapport']).parent / 'chef-v14-checkpoint.json')}`.",
        "",
    ]
    return "\n".join(lignes)


def _construire_parseur() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Sérialiser et vérifier le chef v14 MLP torch (CPU).")
    sub = ap.add_subparsers(dest="commande", required=True)

    p_ser = sub.add_parser("serialiser", help="entraîner, sérialiser, recharger, vérifier, écrire les rapports")
    p_ser.add_argument("--etats", default=str(DEFAUTS["etats"]))
    p_ser.add_argument("--source", default=str(DEFAUTS["source"]))
    p_ser.add_argument("--folds", type=int, default=5)
    p_ser.add_argument("--epoques", type=int, default=300)
    p_ser.add_argument("--patience", type=int, default=20)
    p_ser.add_argument("--h", type=int, default=64)
    p_ser.add_argument("--dropout", type=float, default=0.2)
    p_ser.add_argument("--lr", type=float, default=1e-3)
    p_ser.add_argument("--wd", type=float, default=1e-4)
    p_ser.add_argument("--graine", type=int, default=0)
    p_ser.add_argument("--npz", default=str(DEFAUTS["npz"]))
    p_ser.add_argument("--meta", default=str(DEFAUTS["meta"]))
    p_ser.add_argument("--predictions", default=str(DEFAUTS["predictions"]))
    p_ser.add_argument("--reference-json", default=str(DEFAUTS["reference_json"]))
    p_ser.add_argument("--checkpoint-json", default=str(DEFAUTS["checkpoint_json"]))
    p_ser.add_argument("--rapport", default=str(DEFAUTS["rapport"]))

    p_ver = sub.add_parser("verifier", help="recharger et vérifier sans réentraîner")
    p_ver.add_argument("--npz", default=str(DEFAUTS["npz"]))
    p_ver.add_argument("--meta", default=str(DEFAUTS["meta"]))
    p_ver.add_argument("--predictions", default=str(DEFAUTS["predictions"]))
    p_ver.add_argument("--etats", default=str(DEFAUTS["etats"]))

    p_ctrl = sub.add_parser("controles", help="exécuter les contrôles négatifs sur copies temporaires")
    p_ctrl.add_argument("--npz", default=str(DEFAUTS["npz"]))
    p_ctrl.add_argument("--meta", default=str(DEFAUTS["meta"]))
    p_ctrl.add_argument("--predictions", default=str(DEFAUTS["predictions"]))
    p_ctrl.add_argument("--etats", default=str(DEFAUTS["etats"]))
    return ap


def main(argv=None) -> int:
    args = _construire_parseur().parse_args(argv)
    try:
        if args.commande == "serialiser":
            checkpoint = serialiser(args)
            v = checkpoint["verification"]
            print(f"npz   : {checkpoint['fichiers']['npz']} ({checkpoint['npz_taille_octets']} octets)")
            print(f"sha256: {checkpoint['sha256_npz']}")
            print(f"mlp_torch MRR {checkpoint['metriques']['mlp_torch']['mrr_moyen']:.4f} "
                  f"· lexique {checkpoint['metriques']['lexique']['mrr_moyen']:.4f} "
                  f"· sous_lexique={checkpoint['comparaison']['sous_lexique']} "
                  f"· integre={checkpoint['comparaison']['integre']}")
            print(f"rechargement : max_abs={v['max_abs_diff']:.3e} moyenne_abs={v['moyenne_abs_diff']:.3e} "
                  f"paires={v['paires_verifiees']}")
            print(f"contrôles négatifs : {', '.join(checkpoint['controles_negatifs'])}")
            print(f"JSON strict : {chemin_relatif(pathlib.Path(args.checkpoint_json))}")
            print(f"rapport     : {chemin_relatif(pathlib.Path(args.rapport))}")
        elif args.commande == "verifier":
            res = verifier_rechargement(pathlib.Path(args.npz), pathlib.Path(args.meta),
                                        pathlib.Path(args.predictions), pathlib.Path(args.etats))
            print(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False))
        elif args.commande == "controles":
            res = controles_negatifs(pathlib.Path(args.npz), pathlib.Path(args.meta),
                                     pathlib.Path(args.predictions), pathlib.Path(args.etats))
            print(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False))
    except RefusCheckpoint as exc:
        print(str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
