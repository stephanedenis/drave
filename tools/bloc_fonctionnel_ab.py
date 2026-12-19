#!/usr/bin/env python3
"""bloc_fonctionnel_ab.py — A/B réel matriciel dense vs natif événementiel (CPU).

Lit un MLP réel à deux couches dans un DRVM local (par défaut le FFN du bloc b0 de
`work/n2h/base-propre.drvm`), exécute la même fonction en profil `matriciel`
(numpy.matmul dense) et en profil `natif` (listes valuées creuses [indice, valeur]),
compare la sortie à la tolérance déclarée, mesure le temps médian et les
octets/événements, et vérifie des contrôles négatifs nommés. Aucun GPU.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import statistics
import time
from pathlib import Path
from typing import Any

import numpy as np

try:
    from tools import drvm
except ImportError:  # exécution directe : python3 tools/bloc_fonctionnel_ab.py
    import drvm  # type: ignore


class RefusAB(ValueError):
    """Refus nommé d'un profil ou d'une entrée de l'A/B."""


def sha256_fichier(chemin: str | Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def charger_mlp(chemin: str | Path, bloc: str = "b0",
                prefixe: str = "blocks.0.ffn") -> dict[str, Any]:
    """Charge up/down (poids + biais, f32 -> float64) et leurs dimensions."""
    with drvm.read_drvm(chemin) as d:
        noms = [f"{prefixe}.up.weight", f"{prefixe}.up.bias",
                f"{prefixe}.down.weight", f"{prefixe}.down.bias"]
        specs = {}
        for nom in noms:
            if nom not in d.tensors:
                raise RefusAB(f"TENSEUR_ABSENT:{nom}")
            specs[nom] = d.tensors[nom]
        up_w = np.frombuffer(d.tensor(noms[0]), dtype="<f4").reshape(
            [int(x) for x in specs[noms[0]]["shape"]]).astype(np.float64).copy()
        up_b = np.frombuffer(d.tensor(noms[1]), dtype="<f4").astype(np.float64).copy()
        dn_w = np.frombuffer(d.tensor(noms[2]), dtype="<f4").reshape(
            [int(x) for x in specs[noms[2]]["shape"]]).astype(np.float64).copy()
        dn_b = np.frombuffer(d.tensor(noms[3]), dtype="<f4").astype(np.float64).copy()
        modele = d.manifest.get("model", {}).get("name", "")
        octets_poids = sum(int(specs[n]["nbytes"]) for n in noms)
        types_poids = sorted({str(specs[n].get("dtype")) for n in noms})
    if up_w.ndim != 2 or dn_w.ndim != 2:
        raise RefusAB("POIDS_NON_MATRICIEL")
    if up_b.shape[0] != up_w.shape[0] or dn_b.shape[0] != dn_w.shape[0]:
        raise RefusAB("BIAIS_DIMENSION")
    if up_w.shape[1] != dn_w.shape[0]:
        raise RefusAB(f"DIMENSION_COUCHES:{up_w.shape[1]}!={dn_w.shape[0]}")
    couches = [
        {"nom": "ffn_up", "weight": up_w, "bias": up_b, "activation": "relu"},
        {"nom": "ffn_down", "weight": dn_w, "bias": dn_b, "activation": "identite"},
    ]
    return {
        "fichier": str(chemin),
        "sha256": sha256_fichier(chemin),
        "modele": str(modele),
        "bloc": bloc,
        "prefixe": prefixe,
        "tenseurs": {n: {"shape": [int(x) for x in specs[n]["shape"]],
                         "dtype": specs[n].get("dtype"),
                         "nbytes": int(specs[n]["nbytes"])} for n in noms},
        "dimensions": [int(up_w.shape[1]), int(up_w.shape[0]), int(dn_w.shape[0])],
        "octets_poids": int(octets_poids),
        "types_poids": types_poids,
        "couches": couches,
    }


def champ_bloc_fonctionnel(modele: dict[str, Any], tolerance: float = 1e-4,
                           profil_actif: str = "matriciel") -> dict[str, Any]:
    return {
        "surface": {"entree": "surface", "sortie": "rsn"},
        "profils": ["matriciel", "natif"],
        "profil_actif": profil_actif,
        "couches": [{"nom": c["nom"], "activation": c["activation"]}
                    for c in modele["couches"]],
        "surface_exposee": ["surface_entree", "surface_sortie"],
        "trace": {"surface": True, "interne": False},
        "tolerance": float(tolerance),
    }


def appliquer_activation(nom: str | None, valeurs: np.ndarray) -> np.ndarray:
    if nom in (None, "identite", "identity"):
        return valeurs
    if nom == "relu":
        return np.maximum(valeurs, 0.0)
    raise RefusAB(f"ACTIVATION_INCONNUE:{nom}")


def executer_matriciel(couches: list[dict[str, Any]],
                       x: list[float] | np.ndarray) -> np.ndarray:
    courant = np.asarray(x, dtype=np.float64)
    if courant.ndim != 1:
        raise RefusAB("ENTREE_NON_DENSE")
    for i, c in enumerate(couches):
        w, b = c["weight"], c["bias"]
        if w.ndim != 2 or b.ndim != 1 or w.shape[0] != b.shape[0]:
            raise RefusAB(f"POIDS_MALFORME:{i}")
        if courant.shape[0] != w.shape[1]:
            raise RefusAB(f"ENTREE_DIMENSION:{courant.shape[0]}!={w.shape[1]}")
        courant = appliquer_activation(c.get("activation"), w @ courant + b)
    return courant


def normaliser_evenements(events: Any) -> list[list[float]]:
    if not isinstance(events, list):
        raise RefusAB("ENTREE_NON_EVENEMENTS")
    out = []
    for e in events:
        if not isinstance(e, (list, tuple)) or len(e) != 2:
            raise RefusAB("EVENEMENT_MALFORME")
        if isinstance(e[0], bool) or not isinstance(e[0], (int, np.integer)):
            raise RefusAB(f"EVENEMENT_INDICE_INVALIDE:{e[0]!r}")
        i, v = int(e[0]), float(e[1])
        if not math.isfinite(v):
            raise RefusAB(f"EVENEMENT_VALEUR_NON_FINIE:{i}")
        out.append([i, v])
    return out


def executer_natif(couches: list[dict[str, Any]], events: Any,
                   detail: bool = False) -> Any:
    courant = normaliser_evenements(events)
    etages: list[dict[str, Any]] = []
    attendu = couches[0]["weight"].shape[1] if couches else 0
    for j, c in enumerate(couches):
        w, b = c["weight"], c["bias"]
        if w.ndim != 2 or b.ndim != 1 or w.shape[0] != b.shape[0]:
            raise RefusAB(f"POIDS_MALFORME:{j}")
        if w.shape[1] != attendu:
            raise RefusAB(f"DIMENSION_NATIF:{attendu}!={w.shape[1]}")
        vus = set()
        for i, _ in courant:
            if not (0 <= i < w.shape[1]):
                raise RefusAB(f"EVENEMENT_HORS_BORNE:{i}")
            if i in vus:
                raise RefusAB(f"EVENEMENT_DUPLIQUE:{i}")
            vus.add(i)
        acc = b.astype(np.float64, copy=True)
        for i, v in courant:
            acc += v * w[:, i]
        acc = appliquer_activation(c.get("activation"), acc)
        courant = [[k, float(val)] for k, val in enumerate(acc) if val != 0.0]
        etages.append({"couche": c["nom"], "dimension": int(w.shape[0]),
                       "evenements": len(courant)})
        attendu = int(w.shape[0])
    if detail:
        return courant, etages
    return courant


def evenements_vers_dense(events: list[list[float]], n: int) -> np.ndarray:
    out = np.zeros(n, dtype=np.float64)
    vus = set()
    for i, v in events:
        i = int(i)
        if not (0 <= i < n):
            raise RefusAB(f"EVENEMENT_HORS_BORNE:{i}")
        if i in vus:
            raise RefusAB(f"EVENEMENT_DUPLIQUE:{i}")
        vus.add(i)
        out[i] = float(v)
    return out


def executer(couches: list[dict[str, Any]], entree: Any, profil: str) -> Any:
    if profil == "matriciel":
        return executer_matriciel(couches, entree)
    if profil == "natif":
        return executer_natif(couches, entree)
    raise RefusAB(f"PROFIL_INCONNU:{profil}")


def mediane_ms(fn: Any, repetitions: int = 30, echauffement: int = 1) -> dict[str, Any]:
    for _ in range(echauffement):
        fn()
    temps = []
    for _ in range(repetitions):
        t0 = time.perf_counter()
        fn()
        temps.append((time.perf_counter() - t0) * 1e3)
    temps.sort()
    return {
        "repetitions": int(repetitions),
        "echauffement": int(echauffement),
        "mediane_ms": float(statistics.median(temps)),
        "min_ms": float(min(temps)),
        "max_ms": float(max(temps)),
        "p90_ms": float(temps[min(len(temps) - 1, int(0.9 * len(temps)))]),
    }


def _capture_refus(fn: Any) -> str | None:
    try:
        fn()
        return None
    except (RefusAB, drvm.DRVMError) as e:
        return str(e)


def controles_negatifs(modele: dict[str, Any], x: np.ndarray, events: list[list[float]],
                       reference: np.ndarray, tolerance: float,
                       champ: dict[str, Any]) -> dict[str, Any]:
    couches = modele["couches"]
    n_out = int(reference.shape[0])

    modifiees = [{"nom": c["nom"], "weight": c["weight"].copy(),
                  "bias": c["bias"].copy(), "activation": c["activation"]}
                 for c in couches]
    modifiees[0]["weight"][0, 0] += 1.0
    out_mat = executer_matriciel(modifiees, x)
    out_nat = evenements_vers_dense(executer_natif(modifiees, events), n_out)
    ecart_poids_mat = float(np.max(np.abs(out_mat - reference)))
    ecart_poids_nat = float(np.max(np.abs(out_nat - reference)))

    x2 = np.array(x, dtype=np.float64, copy=True)
    x2[0] += 1.0
    events2 = [[i, float(v)] for i, v in enumerate(x2) if float(v) != 0.0]
    out_mat2 = executer_matriciel(couches, x2)
    out_nat2 = evenements_vers_dense(executer_natif(couches, events2), n_out)
    ecart_entree_mat = float(np.max(np.abs(out_mat2 - reference)))
    ecart_entree_nat = float(np.max(np.abs(out_nat2 - reference)))

    x_dim = list(map(float, x)) + [0.0]
    refus_dim = _capture_refus(lambda: executer_matriciel(couches, x_dim))
    refus_bornes = _capture_refus(lambda: executer_natif(
        couches, events + [[int(x.shape[0]), 1.0]]))
    refus_profil = _capture_refus(lambda: executer(couches, x, "inconnu"))
    refus_actif = _capture_refus(lambda: drvm.valide_bloc_fonctionnel(
        dict(champ, profil_actif="inconnu")))
    refus_interne = _capture_refus(lambda: drvm.valide_bloc_fonctionnel(
        dict(champ, trace={"surface": True, "interne": True})))

    return {
        "poids_modifies": {
            "ecart_max_matriciel": ecart_poids_mat,
            "ecart_max_natif": ecart_poids_nat,
            "ok": bool(ecart_poids_mat > tolerance and ecart_poids_nat > tolerance),
        },
        "entree_modifiee": {
            "ecart_max_matriciel": ecart_entree_mat,
            "ecart_max_natif": ecart_entree_nat,
            "ok": bool(ecart_entree_mat > tolerance and ecart_entree_nat > tolerance),
        },
        "dimension_dense": {
            "refus": refus_dim,
            "ok": bool(refus_dim and "ENTREE_DIMENSION" in refus_dim),
        },
        "evenement_hors_bornes": {
            "refus": refus_bornes,
            "ok": bool(refus_bornes and "EVENEMENT_HORS_BORNE" in refus_bornes),
        },
        "profil_inconnu_execution": {
            "refus": refus_profil,
            "ok": bool(refus_profil and "PROFIL_INCONNU" in refus_profil),
        },
        "profil_actif_inconnu_drvm": {
            "refus": refus_actif,
            "ok": bool(refus_actif and "hors profils" in refus_actif),
        },
        "trace_interne_drvm": {
            "refus": refus_interne,
            "ok": bool(refus_interne and "interne" in refus_interne),
        },
    }


def executer_ab(chemin: str | Path = "work/n2h/base-propre.drvm",
                bloc: str = "b0", prefixe: str = "blocks.0.ffn",
                repetitions: int = 30, tolerance: float = 1e-4,
                graine: int = 20261219) -> dict[str, Any]:
    modele = charger_mlp(chemin, bloc=bloc, prefixe=prefixe)
    champ = champ_bloc_fonctionnel(modele, tolerance=tolerance)
    drvm.valide_bloc_fonctionnel(champ)
    couches = modele["couches"]
    n_entree = int(modele["dimensions"][0])
    rng = random.Random(graine)
    x = np.array([rng.uniform(-1.0, 1.0) for _ in range(n_entree)], dtype=np.float64)
    x[x == 0.0] = 1e-6
    events = [[i, float(v)] for i, v in enumerate(x) if float(v) != 0.0]

    sortie_mat = executer_matriciel(couches, x)
    sortie_nat_events, etages = executer_natif(couches, events, detail=True)
    sortie_nat = evenements_vers_dense(sortie_nat_events, int(sortie_mat.shape[0]))
    ecart_max = float(np.max(np.abs(sortie_mat - sortie_nat)))
    equivalence = {
        "ecart_max": ecart_max,
        "tolerance": float(tolerance),
        "dimension_sortie": int(sortie_mat.shape[0]),
        "ok": bool(ecart_max <= tolerance and sortie_mat.shape == sortie_nat.shape),
    }

    temps_mat = mediane_ms(lambda: executer_matriciel(couches, x),
                           repetitions=repetitions, echauffement=1)
    temps_nat = mediane_ms(lambda: executer_natif(couches, events),
                           repetitions=repetitions, echauffement=1)
    temps = {
        "matriciel": temps_mat,
        "natif": temps_nat,
        "rapport_natif_sur_matriciel": (
            float(temps_nat["mediane_ms"] / temps_mat["mediane_ms"])
            if temps_mat["mediane_ms"] > 0 else None),
    }

    # valeurs d'activation traversant les étages : entrée + sorties de chaque couche
    valeurs_denses = n_entree + sum(int(e["dimension"]) for e in etages)
    evenements_par_etage = [{"couche": "entree", "dimension": n_entree,
                             "evenements": len(events)}] + etages
    evenements_total = sum(int(e["evenements"]) for e in evenements_par_etage)
    activations = {
        "matriciel": {
            "valeurs": int(valeurs_denses),
            "octets_4o_par_valeur": int(valeurs_denses * 4),
        },
        "natif": {
            "evenements_par_etage": evenements_par_etage,
            "evenements_total": int(evenements_total),
            "octets_8o_par_evenement": int(evenements_total * 8),
        },
    }

    controles = controles_negatifs(modele, x, events, sortie_mat,
                                   tolerance=tolerance, champ=champ)
    ok = bool(equivalence["ok"] and all(v["ok"] for v in controles.values()))
    return {
        "date": "2026-12-19",
        "dispositif": {
            "cpu_uniquement": True,
            "profil_matriciel": "numpy.matmul dense float64 sur poids f32",
            "profil_natif": "listes valuées creuses [indice, valeur], "
                            "accumulation par événement (numpy par événement)",
            "graine_entree": int(graine),
            "repetitions": int(repetitions),
        },
        "source": {k: v for k, v in modele.items() if k != "couches"},
        "bloc_fonctionnel": champ,
        "equivalence": equivalence,
        "temps_ms": temps,
        "activations": activations,
        "controles_negatifs": controles,
        "ok": ok,
        "limites": [
            "CPU uniquement, un seul MLP réel (FFN 224->2304->224 du bloc b0, "
            "pas le modèle complet)",
            "profil natif mesuré en Python/numpy par événement, pas un noyau natif Rust/C",
            "les deux profils partagent les mêmes poids f32 lus dans le DRVM ; "
            "seule l'activation est creuse en profil natif",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="A/B réel bloc fonctionnel matriciel vs natif")
    ap.add_argument("--drvm", default="work/n2h/base-propre.drvm")
    ap.add_argument("--bloc", default="b0")
    ap.add_argument("--prefixe", default="blocks.0.ffn")
    ap.add_argument("--repetitions", type=int, default=30)
    ap.add_argument("--tolerance", type=float, default=1e-4)
    ap.add_argument("--sortie-json", default="reports/bloc-fonctionnel-drvm.json")
    a = ap.parse_args(argv)
    res = executer_ab(a.drvm, bloc=a.bloc, prefixe=a.prefixe,
                      repetitions=a.repetitions, tolerance=a.tolerance)
    texte = json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False)
    p = Path(a.sortie_json)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texte + "\n", encoding="utf-8")
    print(texte)
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
