#!/usr/bin/env python3
"""a62_flux_int6_graine.py — A6.2 : robustesse int4 G=32 à la graine réelle.

Question : la porte « qualité égale (PPL test int4 <= 1,01 x PPL f32 du même
seed), coût ÷10 (flux <= 931 737,6 o/jeton) » tient-elle quand la politique
linéaire `etat` top-1 est réentraînée avec une INITIALISATION ALÉATOIRE de W,b
pour 3 graines (0, 1, 2) ?

Dispositif : modèle work/n2h/base-propre.drvm (11,8 M, 6 blocs, 8 experts),
corpus data/corpus_en_val.txt, splits 0..2048 / 10000..10512 / 20000..21024,
seq 128, 250 époques, lr 0.05, L2 choisie sur dev (1e-4, 1e-2), init
`0.01 * torch.randn(..., generator=g)`, torch.manual_seed(seed), CPU 1 thread.
Réutilise par import tools/a62_routage_appris.py, tools/a62_flux_int6.py,
tools/a62_flux_quant.py ; ne modifie aucun fichier existant.

Pré-enregistrement : positif si 3/3 graines passent qualité ET flux ; sinon
négatif nommé. Contrôles négatifs : int2 G=32 (par graine), étiquettes
permutées. Déterminisme : même seed => mêmes poids, même PPL.
HONNÊTETÉ : petit modèle, un corpus, 1024 jetons test, PTQ, pas de 30B.

Usage :
  ~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
import pathlib
import sys
import time
from typing import Any

import numpy as np
import torch
import torch.nn.functional as F

RACINE = pathlib.Path(__file__).resolve().parent.parent
for _p in (RACINE, RACINE / "tools"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import tools.a62_routage_appris as a62  # noqa: E402
import tools.a62_flux_int6 as f6  # noqa: E402
import tools.a62_flux_quant as q  # noqa: E402

SCHEMA = "drave.a6.2-int4-graine-reelle"
VERSION = 1
MODELE_DEFAUT = a62.MODELE_DEFAUT
CORPUS_DEFAUT = a62.CORPUS_DEFAUT
JSON_DEFAUT = RACINE / "reports/a6.2-int4-graine-reelle.json"
DOSSIER_TRAVAIL = RACINE / "work/a62-graine-reelle"
SEEDS_DEFAUT = (0, 1, 2)
SEUIL_REL = 0.01
FLUX_INT4_G32_ATTENDU = 727_920
FLUX_SEUIL_DIV10_TOP2 = 931_737.6
INIT_ECHELLE = 0.01
L2_CANDIDATS = (1e-4, 1e-2)
OFFSETS_DEFAUT = (0, 10_000, 20_000)
TAILLES_DEFAUT = (2048, 512, 1024)
SEQ_DEFAUT = 128
EPOCHS_DEFAUT = 250
LR_DEFAUT = 0.05
RefusGraine = q.RefusQuant
# --------------------------------------------------------- validation / refus

def valider_seeds(seeds: Any) -> tuple[int, ...]:
    if not isinstance(seeds, (list, tuple)) or len(seeds) == 0:
        raise RefusGraine("SEEDS_VIDES", "aucune graine fournie")
    out: list[int] = []
    for s in seeds:
        if isinstance(s, bool) or not isinstance(s, int) or s < 0:
            raise RefusGraine("SEED_INVALIDE", str(s))
        out.append(int(s))
    if len(set(out)) != len(out):
        raise RefusGraine("SEEDS_DUPLIQUES", str(out))
    return tuple(out)


def valider_init_echelle(init_echelle: Any) -> float:
    try:
        v = float(init_echelle)
    except (TypeError, ValueError):
        raise RefusGraine("INIT_INVALIDE", str(init_echelle))
    if not math.isfinite(v) or v < 0.0:
        raise RefusGraine("INIT_INVALIDE", str(init_echelle))
    return v


def valider_tailles(n_train: int, n_dev: int, n_test: int, seq: int) -> None:
    if any(int(x) <= 0 for x in (n_train, n_dev, n_test, seq)) or int(seq) < 2:
        raise RefusGraine("TAILLE_INVALIDE", f"{n_train}/{n_dev}/{n_test}/{seq}")
    if int(n_train) % int(seq) or int(n_dev) % int(seq) or int(n_test) % int(seq):
        raise RefusGraine("TAILLE_NON_MULTIPLE_SEQ",
                          f"{n_train}/{n_dev}/{n_test} seq={seq}")


def valider_hparams(epochs: Any, lr: Any) -> tuple[int, float]:
    if isinstance(epochs, bool) or int(epochs) < 1:
        raise RefusGraine("HYPERPARAM_INVALIDE", f"epochs={epochs}")
    try:
        lrf = float(lr)
    except (TypeError, ValueError):
        raise RefusGraine("HYPERPARAM_INVALIDE", f"lr={lr}")
    if not math.isfinite(lrf) or lrf <= 0.0:
        raise RefusGraine("HYPERPARAM_INVALIDE", f"lr={lr}")
    return int(epochs), lrf


# --------------------------------------------------------------- entraînement

def entrainer_lineaire_graine(X: torch.Tensor, cibles: torch.Tensor, l2: float,
                              epochs: int, lr: float, seed: int,
                              init_echelle: float = INIT_ECHELLE
                              ) -> tuple[torch.Tensor, torch.Tensor]:
    """Régression softmax linéaire, INIT ALÉATOIRE (0.01*randn) + Adam pleine passe."""
    ep, lrf = valider_hparams(epochs, lr)
    ech = valider_init_echelle(init_echelle)
    torch.manual_seed(int(seed))
    g = torch.Generator().manual_seed(int(seed))
    n_feat = int(X.shape[1])
    n_cls = int(cibles.shape[1])
    W = (ech * torch.randn((n_feat, n_cls), generator=g,
                           dtype=torch.float32)).requires_grad_(True)
    b = (ech * torch.randn((n_cls,), generator=g,
                           dtype=torch.float32)).requires_grad_(True)
    opt = torch.optim.Adam([W, b], lr=lrf)
    for _ in range(ep):
        logits = X @ W + b
        perte = -(cibles * F.log_softmax(logits, dim=-1)).sum(-1).mean()
        perte = perte + float(l2) * (W * W).sum()
        opt.zero_grad()
        perte.backward()
        opt.step()
    return W.detach(), b.detach()
def entrainer_jeu_graine(modele: a62.ModeleDRVM, donnees: dict[str, Any],
                         epochs: int = EPOCHS_DEFAUT, lr: float = LR_DEFAUT,
                         l2_candidats: tuple[float, ...] = L2_CANDIDATS,
                         seed: int = 0,
                         init_echelle: float = INIT_ECHELLE) -> dict[str, Any]:
    """Même protocole que a62.entrainer_jeu, avec init aléatoire ; L2 choisie sur dev."""
    Htr, Ltr = donnees["Htr"], donnees["Ltr"]
    Hdv, Pdv, Odv = donnees["Hdv"], donnees["Pdv"], donnees["Odv"]
    Ptr = donnees["Ptr"]
    scores: dict[str, float] = {}
    meilleur: dict[str, Any] | None = None
    for l2 in l2_candidats:
        Ws, Bs = [], []
        for b in range(modele.nb):
            X = a62.features_etat(torch.from_numpy(Htr[:, b, :]),
                                  torch.from_numpy(Ptr))
            cibles = torch.softmax(torch.from_numpy(Ltr[:, b, :]), dim=-1)
            s_b = int(seed) + 101 * b + int(round(math.log10(float(l2)) * 100))
            W, biais = entrainer_lineaire_graine(
                X, cibles, float(l2), int(epochs), float(lr), s_b, init_echelle)
            Ws.append(W)
            Bs.append(biais)
        accs = []
        for b in range(modele.nb):
            X = a62.features_etat(torch.from_numpy(Hdv[:, b, :]),
                                  torch.from_numpy(Pdv))
            pred = torch.topk(X @ Ws[b] + Bs[b], 1, dim=-1).indices.numpy()
            accs.append(float(np.mean(pred[:, 0] == Odv[:, b, 0])))
        score = float(np.mean(accs))
        scores[str(float(l2))] = round(score, 4)
        if meilleur is None or score > meilleur["score_dev"]:
            meilleur = {"l2": float(l2), "score_dev": round(score, 4),
                        "Ws": Ws, "Bs": Bs}
    assert meilleur is not None
    meilleur["score_dev_par_l2"] = scores
    return meilleur


def entrainer_permute_graine(modele: a62.ModeleDRVM, donnees: dict[str, Any],
                             l2: float, epochs: int, lr: float, seed: int = 0,
                             init_echelle: float = INIT_ECHELLE) -> dict[str, Any]:
    """Contrôle négatif : mêmes features/init, cibles d'entraînement permutées."""
    Htr, Ltr = donnees["Htr"], donnees["Ltr"]
    Ws, Bs = [], []
    g = torch.Generator().manual_seed(99991)
    for b in range(modele.nb):
        X = a62.features_etat(torch.from_numpy(Htr[:, b, :]),
                              torch.from_numpy(donnees["Ptr"]))
        cibles = torch.softmax(torch.from_numpy(Ltr[:, b, :]), dim=-1)
        perm = torch.randperm(cibles.shape[0], generator=g)
        cibles = cibles[perm]
        W, biais = entrainer_lineaire_graine(
            X, cibles, float(l2), int(epochs), float(lr),
            int(seed) + 37 * b, init_echelle)
        Ws.append(W)
        Bs.append(biais)
    return {"Ws": Ws, "Bs": Bs, "l2": float(l2), "permutation_seed": 99991}
def fidelite_test(donnees_test: dict[str, np.ndarray], pol: a62.PolitiqueApprise,
                  k: int, ne: int) -> dict[str, Any]:
    choix_blocs = []
    for b in range(len(pol.Ws)):
        h = torch.from_numpy(donnees_test["H"][:, b, :])
        feat = a62.features_etat(h, torch.from_numpy(donnees_test["P"]))
        ch = torch.topk(feat @ pol.Ws[b] + pol.Bs[b], int(k), dim=-1).indices.numpy()
        choix_blocs.append(ch.astype(np.int64))
    choix = np.concatenate(choix_blocs, axis=0)
    oracle = np.concatenate([donnees_test["O"][:, b, :]
                             for b in range(len(pol.Ws))], axis=0)
    return a62.fidelite(choix, oracle, int(k), ne)


def empreinte_politique(Ws: list[torch.Tensor], Bs: list[torch.Tensor]) -> str:
    h = hashlib.sha256()
    for W in Ws:
        h.update(W.detach().cpu().contiguous().numpy().astype(np.float32).tobytes())
    for b in Bs:
        h.update(b.detach().cpu().contiguous().numpy().astype(np.float32).tobytes())
    return h.hexdigest()


def empreinte_modele(modele: a62.ModeleDRVM) -> str:
    h = hashlib.sha256()
    for nom in sorted(modele.t):
        h.update(nom.encode("utf-8"))
        h.update(modele.t[nom].detach().cpu().contiguous().numpy()
                 .astype(np.float32).tobytes())
    return h.hexdigest()


def flux_int4_g32(modele: a62.ModeleDRVM) -> dict[str, Any]:
    top2 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 2))
    dense = int(a62.flux_par_jeton(modele.octets_experts_bloc, modele.ne))
    return f6.flux_groupe(modele, 4, 32, 1, top2, dense)


def evaluer_politique(ctx: dict[str, Any], Ws: list[torch.Tensor],
                      Bs: list[torch.Tensor]) -> dict[str, Any]:
    pol = a62.PolitiqueApprise(
        "etat", Ws, Bs, ctx["seq"], ctx["ne"], ctx["d_model"],
        ctx["octets_train"], ctx["norme_max_train"])
    pol_fn = a62.politique_apprise(pol, 1)
    fid = fidelite_test(ctx["donnees_test"], pol, 1, ctx["ne"])
    pp = {
        "f32": a62.eval_perplexite(ctx["modele_f32"], ctx["region_test"],
                                   ctx["seq"], pol_fn),
        "int4_g32": a62.eval_perplexite(ctx["modele_int4"], ctx["region_test"],
                                        ctx["seq"], pol_fn),
        "int2_g32": a62.eval_perplexite(ctx["modele_int2"], ctx["region_test"],
                                        ctx["seq"], pol_fn),
    }
    return {
        "fidelite": fid,
        "ppl": {k: float(v["perplexite"]) for k, v in pp.items()},
        "nll_moyen": {k: float(v["nll_moyen"]) for k, v in pp.items()},
        "tokens_test": int(pp["f32"]["tokens"]),
    }
# ------------------------------------------------------------ contrôles

def controler_refus() -> dict[str, Any]:
    essais = [
        ("seeds_vides", lambda: valider_seeds([])),
        ("seeds_dupliques", lambda: valider_seeds([0, 0])),
        ("seed_negative", lambda: valider_seeds([-1])),
        ("seed_non_entier", lambda: valider_seeds([1.5])),
        ("init_invalide", lambda: valider_init_echelle(-0.01)),
        ("taille_non_multiple_seq", lambda: valider_tailles(127, 64, 64, 64)),
        ("taille_invalide", lambda: valider_tailles(128, 64, 64, 1)),
        ("hyperparam_invalide", lambda: valider_hparams(0, 0.05)),
    ]
    refus: dict[str, Any] = {}
    for nom, fn in essais:
        try:
            fn()
            refus[nom] = {"statut": "NON_LEVE", "code": None, "message": ""}
        except RefusGraine as e:
            refus[nom] = {"statut": "REFUS_NORME", "code": e.code, "message": e.message}
        except Exception as e:  # pragma: no cover - garde-fou de nommage
            refus[nom] = {"statut": "ERREUR_NON_NOMMEE",
                          "code": type(e).__name__, "message": str(e)[:200]}
    return {
        "tous_nommes": bool(all(v["statut"] == "REFUS_NORME" for v in refus.values())),
        "refus": refus,
    }


def controler_json_strict() -> dict[str, bool]:
    def _rejette(valeur: Any) -> bool:
        try:
            a62.json_strict({"x": valeur})
            return False
        except ValueError:
            return True

    ok_ser = False
    try:
        texte = a62.json_strict({"ok": True, "x": 1.25})
        ok_ser = (json.loads(texte) == {"ok": True, "x": 1.25}
                  and "NaN" not in texte and "Infinity" not in texte)
    except Exception:
        ok_ser = False
    return {
        "nan_rejete": _rejette(float("nan")),
        "inf_rejete": _rejette(float("inf")),
        "serialisation_stricte": bool(ok_ser),
    }


def pre_enregistrement(seeds: tuple[int, ...]) -> dict[str, Any]:
    n = len(seeds)
    return {
        "critere_qualite": "PPL test int4_g32 <= 1,01 x PPL test f32 de la politique du même seed",
        "critere_flux": f"flux int4_g32 k=1 <= {FLUX_SEUIL_DIV10_TOP2} o/jeton (÷10 vs top-2 f32 9 317 376)",
        "seuil_relatif_qualite": SEUIL_REL,
        "seuil_flux_octets_par_jeton": FLUX_SEUIL_DIV10_TOP2,
        "positif_si": f"{n}/{n} graines passent qualité ET flux",
        "sinon": "négatif nommé (NEGATIF_..._n_SUR_N) et liste des graines perdantes",
        "graines_prevues": list(seeds),
        "initialisation_politique": "0.01 * torch.randn(..., generator=g), torch.manual_seed(seed)",
        "controles_negatifs_prevus": ["int2_g32 par graine", "étiquettes permutées"],
        "determinisme": "même seed réentraînée => mêmes poids et même PPL",
        "portee": "petit modèle local 11,8 M, corpus anglais de référence ; aucune généralisation au 30B",
    }
# --------------------------------------------------------------------- mesure

def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
            n_train: int = TAILLES_DEFAUT[0], n_dev: int = TAILLES_DEFAUT[1],
            n_test: int = TAILLES_DEFAUT[2], seq: int = SEQ_DEFAUT,
            epochs: int = EPOCHS_DEFAUT, lr: float = LR_DEFAUT,
            seeds: tuple[int, ...] = SEEDS_DEFAUT,
            init_echelle: float = INIT_ECHELLE,
            l2_candidats: tuple[float, ...] = L2_CANDIDATS,
            offsets: tuple[int, int, int] = OFFSETS_DEFAUT,
            device: str = "cpu") -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    seeds_t = valider_seeds(list(seeds))
    valider_tailles(n_train, n_dev, n_test, seq)
    ep, lrf = valider_hparams(epochs, lr)
    ech = valider_init_echelle(init_echelle)
    for chemin, code in ((modele_chemin, "MODELE_ABSENT"),
                         (corpus_chemin, "CORPUS_ABSENT")):
        if not pathlib.Path(chemin).exists():
            raise RefusGraine(code, str(chemin))
    modele_p = pathlib.Path(modele_chemin)
    corpus_p = pathlib.Path(corpus_chemin)
    sha_avant = hashlib.sha256(modele_p.read_bytes()).hexdigest()
    modele = a62.ModeleDRVM.charger(modele_p, device=device, verifier=False)
    empreinte_avant = empreinte_modele(modele)
    corpus = corpus_p.read_bytes()
    slices = a62.decouper_slices(corpus, n_train, n_dev, n_test, offsets)
    fuite = a62.verifier_splits(slices["offsets_octets"])
    if fuite != 0:
        raise RefusGraine("FUITE_SPLIT", str(slices["offsets_octets"]))
    tr = a62.collecter(modele, slices["region"]["train"], seq)
    dv = a62.collecter(modele, slices["region"]["dev"], seq)
    te = a62.collecter(modele, slices["region"]["test"], seq)
    donnees = {
        "Htr": tr["H"], "Ltr": tr["L"], "Otr": tr["O"], "Btr": tr["B"], "Ptr": tr["P"],
        "Hdv": dv["H"], "Ldv": dv["L"], "Odv": dv["O"], "Bdv": dv["B"], "Pdv": dv["P"],
        "Hte": te["H"], "Lte": te["L"], "Ote": te["O"], "Bte": te["B"], "Pte": te["P"],
    }
    octets_train = {int(x) for x in np.unique(tr["B"]).tolist()}
    norme_max_train = float(np.linalg.norm(tr["H"].astype(np.float64),
                                           axis=-1).max())
    modele_int4, _meta4 = f6.quantifier_modele_groupes(modele, 4, 32)
    modele_int2, _meta2 = f6.quantifier_modele_groupes(modele, 2, 32)
    fx4 = flux_int4_g32(modele)
    flux4 = int(fx4["octets_experts_par_jeton"])
    top2 = int(a62.flux_par_jeton(modele.octets_experts_bloc, 2))
    dense = int(a62.flux_par_jeton(modele.octets_experts_bloc, modele.ne))
    fx2 = f6.flux_groupe(modele, 2, 32, 1, top2, dense)
    flux2 = int(fx2["octets_experts_par_jeton"])
    ctx = {
        "modele_f32": modele, "modele_int4": modele_int4,
        "modele_int2": modele_int2, "region_test": slices["region"]["test"],
        "seq": int(seq), "donnees_test": te, "ne": int(modele.ne),
        "d_model": int(modele.d_model), "octets_train": octets_train,
        "norme_max_train": norme_max_train,
    }
    graines: list[dict[str, Any]] = []
    poids: dict[int, tuple[list[torch.Tensor], list[torch.Tensor]]] = {}
    for seed in seeds_t:
        ent = entrainer_jeu_graine(modele, donnees, ep, lrf, tuple(l2_candidats),
                                   seed, ech)
        ev = evaluer_politique(ctx, ent["Ws"], ent["Bs"])
        ref = ev["ppl"]["f32"]
        seuil = round(ref * (1.0 + SEUIL_REL), 6)
        ppl4 = ev["ppl"]["int4_g32"]
        ppl2 = ev["ppl"]["int2_g32"]
        ecart_rel = round((ppl4 - ref) / ref, 6) if ref > 0 else 0.0
        qualite = bool(ppl4 <= seuil + 1e-9)
        flux_ok = bool(flux4 <= FLUX_SEUIL_DIV10_TOP2 + 1e-9)
        chute_int2 = bool(ppl2 > seuil + 1e-9)
        norme_sq = round(float(
            sum(float((W * W).sum().item()) for W in ent["Ws"])
            + sum(float((bb * bb).sum().item()) for bb in ent["Bs"])), 6)
        graines.append({
            "seed": int(seed),
            "l2_selectionnee": float(ent["l2"]),
            "score_dev": float(ent["score_dev"]),
            "score_dev_par_l2": ent["score_dev_par_l2"],
            "init_echelle": float(ech),
            "norme_poids_finale_carree": norme_sq,
            "empreinte_politique_sha256": empreinte_politique(ent["Ws"], ent["Bs"]),
            "fidelite_test_top1": ev["fidelite"],
            "ppl_test_f32": ref,
            "ppl_test_int4_g32": ppl4,
            "ppl_test_int2_g32": ppl2,
            "nll_moyen_test_f32": ev["nll_moyen"]["f32"],
            "nll_moyen_test_int4_g32": ev["nll_moyen"]["int4_g32"],
            "tokens_test": ev["tokens_test"],
            "seuil_qualite_1_01_f32_meme_seed": seuil,
            "ecart_relatif_int4_vs_f32": ecart_rel,
            "ecart_pourcent_int4_vs_f32": round(100.0 * ecart_rel, 3),
            "delta_nll_moyen_int4_vs_f32": round(
                ev["nll_moyen"]["int4_g32"] - ev["nll_moyen"]["f32"], 5),
            "qualite_int4_ok_vs_f32_meme_seed": qualite,
            "flux_int4_g32_par_jeton": flux4,
            "porte_flux_div10_vs_top2_f32": flux_ok,
            "porte_atteinte_qualite_et_flux": bool(qualite and flux_ok),
            "controle_negatif_int2_chute_confirmee": chute_int2,
        })
        poids[int(seed)] = (ent["Ws"], ent["Bs"])
    seed_det = int(seeds_t[0])
    ent_det = entrainer_jeu_graine(modele, donnees, ep, lrf, tuple(l2_candidats),
                                   seed_det, ech)
    ev_det = evaluer_politique(ctx, ent_det["Ws"], ent_det["Bs"])
    Ws0, Bs0 = poids[seed_det]
    ecart_w = max(float((a - b).abs().max().item())
                  for a, b in zip(Ws0, ent_det["Ws"]))
    ecart_b = max(float((a - b).abs().max().item())
                  for a, b in zip(Bs0, ent_det["Bs"]))
    ecart_poids = max(ecart_w, ecart_b)
    g0 = graines[0]
    emp_det = empreinte_politique(ent_det["Ws"], ent_det["Bs"])
    det = {
        "graine_testee": seed_det,
        "l2_identique": bool(float(ent_det["l2"]) == float(g0["l2_selectionnee"])),
        "empreinte_identique": bool(emp_det == g0["empreinte_politique_sha256"]),
        "ecart_max_poids": round(ecart_poids, 12),
        "ppl_f32_premiere": g0["ppl_test_f32"],
        "ppl_f32_seconde": ev_det["ppl"]["f32"],
        "ecart_ppl_f32": round(abs(ev_det["ppl"]["f32"] - g0["ppl_test_f32"]), 6),
        "fidelite_identique": bool(ev_det["fidelite"] == g0["fidelite_test_top1"]),
        "deterministe": bool(
            ecart_poids == 0.0
            and float(ent_det["l2"]) == float(g0["l2_selectionnee"])
            and emp_det == g0["empreinte_politique_sha256"]
            and ev_det["ppl"]["f32"] == g0["ppl_test_f32"]
            and ev_det["fidelite"] == g0["fidelite_test_top1"]),
    }
    ecarts_graines: dict[str, Any] = {}
    for i in range(len(seeds_t)):
        for j in range(i + 1, len(seeds_t)):
            si, sj = int(seeds_t[i]), int(seeds_t[j])
            Wi, Bi = poids[si]
            Wj, Bj = poids[sj]
            mw = max(float((a - b).abs().max().item())
                     for a, b in zip(Wi, Wj))
            mb = max(float((a - b).abs().max().item())
                     for a, b in zip(Bi, Bj))
            ecarts_graines[f"{si}-{sj}"] = {
                "ecart_max_W": round(mw, 8), "ecart_max_b": round(mb, 8)}
    empreintes = [g["empreinte_politique_sha256"] for g in graines]
    variabilite = {
        "graines_poids_distincts": int(len(set(empreintes))),
        "nombre_graines": int(len(seeds_t)),
        "init_aleatoire_non_nulle": bool(
            all(g["norme_poids_finale_carree"] > 0.0 for g in graines)),
        "ecarts_max_poids_entre_graines": ecarts_graines,
        "l2_par_graine": {str(g["seed"]): g["l2_selectionnee"] for g in graines},
        "fidelite_top1_par_graine": {
            str(g["seed"]): g["fidelite_test_top1"]["exactitude_top1"]
            for g in graines},
    }
    l2_perm = float(g0["l2_selectionnee"])
    ent_perm = entrainer_permute_graine(modele, donnees, l2_perm, ep, lrf,
                                        seed_det, ech)
    ev_perm = evaluer_politique(ctx, ent_perm["Ws"], ent_perm["Bs"])
    ppl_perm = ev_perm["ppl"]["f32"]
    seuil_perm = float(g0["seuil_qualite_1_01_f32_meme_seed"])
    perm_ok = bool(ppl_perm > seuil_perm + 1e-9)
    perm_control = {
        "description": "mêmes features, même init aléatoire, cibles d'entraînement permutées",
        "graine": seed_det,
        "l2": l2_perm,
        "permutation_seed": 99991,
        "fidelite_test_top1": ev_perm["fidelite"],
        "ppl_test_f32": ppl_perm,
        "ppl_test_int4_g32": ev_perm["ppl"]["int4_g32"],
        "seuil_qualite_ref_f32_graine_0": seuil_perm,
        "ecart_pourcent_vs_ref_f32_graine_0": round(
            100.0 * (ppl_perm - seuil_perm / 1.01) / (seuil_perm / 1.01), 3),
        "echec_qualite_absolue_vs_ref_f32_graine_0": perm_ok,
        "echec_confirme": bool(
            perm_ok
            and ev_perm["fidelite"]["exactitude_top1"]
            < g0["fidelite_test_top1"]["exactitude_top1"]),
    }
    int2_control = {
        "description": "quantification int2 groupée G=32 (3 niveaux -1/0/+1), politique apprise de chaque graine",
        "ppl_int2_par_graine": {str(g["seed"]): g["ppl_test_int2_g32"] for g in graines},
        "chute_confirmee_par_graine": {
            str(g["seed"]): g["controle_negatif_int2_chute_confirmee"]
            for g in graines},
        "chute_confirmee_toutes_graines": bool(
            all(g["controle_negatif_int2_chute_confirmee"] for g in graines)),
        "flux_int2_g32_par_jeton": flux2,
    }
    n = len(graines)
    gagnantes = [g["seed"] for g in graines if g["porte_atteinte_qualite_et_flux"]]
    qualite_ok = [g["seed"] for g in graines
                  if g["qualite_int4_ok_vs_f32_meme_seed"]]
    flux_ok_all = all(g["porte_flux_div10_vs_top2_f32"] for g in graines)
    negatifs: list[str] = []
    for g in graines:
        if not g["qualite_int4_ok_vs_f32_meme_seed"]:
            negatifs.append(f"GRAINE_{g['seed']}_QUALITE_NON_ATTEINTE")
        if not g["porte_flux_div10_vs_top2_f32"]:
            negatifs.append(f"GRAINE_{g['seed']}_FLUX_NON_ATTEINT")
    if len(gagnantes) == n:
        verdict_nomme = f"POSITIF_GRAINE_{n}_SUR_{n}"
    else:
        if not flux_ok_all:
            base = "NEGATIF_FLUX"
        elif len(qualite_ok) == 0:
            base = "NEGATIF_QUALITE_AUCUNE_GRAINE"
        else:
            base = "NEGATIF_QUALITE_PARTIELLE"
        verdict_nomme = f"{base}_{len(gagnantes)}_SUR_{n}"
        negatifs.append(verdict_nomme)
    ppl_f32 = [float(g["ppl_test_f32"]) for g in graines]
    ppl_int4 = [float(g["ppl_test_int4_g32"]) for g in graines]
    ecarts = [float(g["ecart_relatif_int4_vs_f32"]) for g in graines]
    fids = [float(g["fidelite_test_top1"]["exactitude_top1"]) for g in graines]
    stabilite = {
        "ppl_f32_min": min(ppl_f32), "ppl_f32_max": max(ppl_f32),
        "ppl_f32_etendue": round(max(ppl_f32) - min(ppl_f32), 4),
        "ppl_int4_min": min(ppl_int4), "ppl_int4_max": max(ppl_int4),
        "ppl_int4_etendue": round(max(ppl_int4) - min(ppl_int4), 4),
        "ecart_relatif_min": min(ecarts), "ecart_relatif_max": max(ecarts),
        "ecart_relatif_etendue": round(max(ecarts) - min(ecarts), 6),
        "fidelite_top1_min": min(fids), "fidelite_top1_max": max(fids),
        "fidelite_top1_etendue": round(max(fids) - min(fids), 4),
        "graines_qualite_ok": qualite_ok,
        "graines_porte_atteinte": gagnantes,
        "taux_reussite": f"{len(gagnantes)}/{n}",
    }
    flux_info = {
        "schema": "int4_g32", "bits": 4, "G": 32, "k": 1,
        "octets_experts_par_jeton": flux4,
        "octets_experts_par_jeton_attendu": FLUX_INT4_G32_ATTENDU,
        "flux_conforme_attendu": bool(flux4 == FLUX_INT4_G32_ATTENDU),
        "seuil_div10_vs_top2_f32": FLUX_SEUIL_DIV10_TOP2,
        "porte_flux_par_graine": {
            str(g["seed"]): g["porte_flux_div10_vs_top2_f32"] for g in graines},
        "flux_independant_de_la_graine": True,
        "reduction_flux_vs_top2_f32": fx4["reduction_flux_vs_top2_f32"],
        "reduction_flux_vs_dense_f32": fx4["reduction_flux_vs_dense_f32"],
        "reference_f32_top1_par_jeton": int(
            a62.flux_par_jeton(modele.octets_experts_bloc, 1)),
        "reference_f32_top2_par_jeton": top2,
        "reference_f32_dense_par_jeton": dense,
        "formule": fx4["formule"],
    }
    sha_apres = hashlib.sha256(modele_p.read_bytes()).hexdigest()
    empreinte_apres = empreinte_modele(modele)
    controle_refus = controler_refus()
    controle_strict = controler_json_strict()
    taille_reduite = bool(
        (int(n_train), int(n_dev), int(n_test), int(seq), int(ep))
        != (TAILLES_DEFAUT[0], TAILLES_DEFAUT[1], TAILLES_DEFAUT[2],
            SEQ_DEFAUT, EPOCHS_DEFAUT))
    dispositif = {
        "modele": {
            "chemin": str(modele_p),
            "octets_fichier": int(modele_p.stat().st_size),
            "sha256": sha_avant,
            "n_blocks": int(modele.nb), "n_experts": int(modele.ne),
            "top_k_oracle": int(modele.k_oracle),
            "d_model": int(modele.d_model),
            "expert_hidden": int(modele.expert_hidden),
            "tenseurs_experts_quantifies": list(q.SUFFIXES_EXPERTS),
            "tenseurs_partages_non_quantifies": ["router.weight", "router.bias", "down.bias"],
        },
        "corpus": {
            "chemin": str(corpus_p), "octets_fichier": len(corpus),
            "seq": int(seq),
            "n_train_jetons": int(n_train), "n_dev_jetons": int(n_dev),
            "n_test_jetons": int(n_test),
            "offsets_octets": slices["offsets_octets"],
            "tailles_octets": slices["tailles_octets"],
            "fuite_octets": int(fuite),
            "sha256": slices["sha256"],
        },
        "politique": {
            "type_features": "etat", "k_experts_par_jeton_par_bloc": 1,
            "initialisation": "0.01 * torch.randn(..., generator=g) ; torch.manual_seed(seed)",
            "init_echelle": float(ech), "seeds": list(seeds_t),
            "epochs": int(ep), "lr": float(lrf),
            "l2_candidats": [float(x) for x in l2_candidats],
            "l2_choix": "dev (exactitude top-1 sur oracle dev)",
            "formule_graine_bloc_l2": "seed + 101*bloc + round(log10(l2)*100)",
            "device": str(device), "threads_torch": 1,
        },
        "quantification": {
            "int4_g32": "int4 par groupes de 32 poids, échelle f32/groupe, PTQ sans calibration",
            "int2_g32": "contrôle négatif int2 par groupes de 32 poids",
            "evaluation": "PPL test en boucle fermée sur copie quantifiée avec la politique apprise du même seed",
        },
        "flux": {
            "unite": "octets d'experts routés par jeton",
            "int4_g32": flux4,
            "seuil_div10_vs_top2_f32": FLUX_SEUIL_DIV10_TOP2,
            "reference_top2_f32": top2,
            "reference_dense_f32": dense,
        },
    }
    limites = [
        "petit modèle local 11,8 M (6 blocs, 8 experts), un seul corpus anglais, 1 024 jetons de test",
        "PTQ sans calibration ni réentraînement ; routeur et down.bias restent f32",
        "3 graines seulement, init aléatoire faible (0,01) autour de zéro",
        "le flux est un compte d'octets (données + échelles), pas une mesure matérielle",
        "aucune généralisation au modèle 30B ni aux corpus FR/wikitext2",
        "contrôle étiquettes permutées évalué sur la graine 0 et sa L2",
    ]
    if taille_reduite:
        limites.append("mesure exécutée sur taille réduite (test CLI), non comparable aux chiffres de référence")
    if len(gagnantes) == n:
        prochaine_action = (
            "Tester la robustesse de graine sur d'autres corpus (wikitext2, FR) et avec "
            "calibration/QAT, mesurer latence/coût réel, puis transposer au 30B.")
    else:
        prochaine_action = (
            "La variabilité de graine fait échouer la porte : tester calibration/QAT ou "
            "réentraînement de la politique, et multiplier les graines pour caractériser l'échec.")
    rapport = {
        "schema": SCHEMA, "version": VERSION,
        "date": datetime.date.today().isoformat(),
        "ligne": "A6.2",
        "titre": ("A6.2 — robustesse int4 groupé G=32 à la graine réelle "
                  "(politique à init aléatoire, graines 0/1/2)"),
        "dispositif": dispositif,
        "pre_enregistrement": pre_enregistrement(seeds_t),
        "resultats_par_graine": graines,
        "synthese": {
            "verdict_nomme": verdict_nomme,
            "porte_atteinte_globalement": bool(len(gagnantes) == n),
            "graines_porte_atteinte": gagnantes,
            "graines_qualite_ok": qualite_ok,
            "taux_reussite": f"{len(gagnantes)}/{n}",
            "stabilite": stabilite,
            "variabilite_graine": variabilite,
            "negatifs_nommes": negatifs,
        },
        "controles": {
            "determinisme": det,
            "controle_negatif_int2_g32": int2_control,
            "controle_negatif_etiquettes_permutees": perm_control,
            "flux_int4_g32": flux_info,
            "split": {"fuite_octets": int(fuite),
                      "offsets_octets": slices["offsets_octets"]},
            "modele_original_intact": bool(
                sha_avant == sha_apres and empreinte_avant == empreinte_apres),
            "modele_original_sha256_avant": sha_avant,
            "modele_original_sha256_apres": sha_apres,
            "modele_original_empreinte_avant": empreinte_avant,
            "modele_original_empreinte_apres": empreinte_apres,
            "refus": controle_refus,
            "json_strict": controle_strict,
            "mesure_sur_taille_reduite": taille_reduite,
        },
        "limites": limites,
        "prochaine_action": prochaine_action,
        "duree_mesure_s": round(time.perf_counter() - t0, 3),
        "fichiers": {
            "outil": "tools/a62_flux_int6_graine.py",
            "tests": "tools/tests/test_a62_flux_int6_graine.py",
            "rapport": "reports/rapport-a6.2-int4-graine-reelle.md",
            "json": "reports/a6.2-int4-graine-reelle.json",
            "travail": "work/a62-graine-reelle/",
        },
    }
    return rapport
def _resume_texte(r: dict[str, Any]) -> str:
    s = r["synthese"]
    disp = r["dispositif"]
    controles = r["controles"]
    lignes = [
        f"A6.2 int4 G=32 graine réelle — {s['verdict_nomme']} ({s['taux_reussite']})",
        f"  modèle {disp['modele']['chemin']} · corpus {disp['corpus']['chemin']} · seq {disp['corpus']['seq']}",
        f"  politique etat top-1 init aléatoire {disp['politique']['init_echelle']} · seeds {disp['politique']['seeds']} · epochs {disp['politique']['epochs']} · lr {disp['politique']['lr']}",
        f"  flux int4_g32 = {controles['flux_int4_g32']['octets_experts_par_jeton']} o/jeton (seuil {FLUX_SEUIL_DIV10_TOP2})",
        f"  {'seed':>4s} {'L2':>7s} {'fid_t1':>7s} {'PPL f32':>9s} {'PPL int4':>9s} {'écart%':>8s} {'PPL int2':>9s} {'porte':>6s}",
    ]
    for g in r["resultats_par_graine"]:
        lignes.append(
            f"  {g['seed']:>4d} {g['l2_selectionnee']:>7.0e} "
            f"{g['fidelite_test_top1']['exactitude_top1']:>7.4f} "
            f"{g['ppl_test_f32']:>9.4f} {g['ppl_test_int4_g32']:>9.4f} "
            f"{g['ecart_pourcent_int4_vs_f32']:>+8.3f} "
            f"{g['ppl_test_int2_g32']:>9.4f} "
            f"{'OUI' if g['porte_atteinte_qualite_et_flux'] else 'non':>6s}")
    st = s["stabilite"]
    va = s["variabilite_graine"]
    det = controles["determinisme"]
    int2 = controles["controle_negatif_int2_g32"]
    perm = controles["controle_negatif_etiquettes_permutees"]
    lignes += [
        f"  stabilité PPL f32 [{st['ppl_f32_min']} ; {st['ppl_f32_max']}] étendue {st['ppl_f32_etendue']} · "
        f"PPL int4 [{st['ppl_int4_min']} ; {st['ppl_int4_max']}] étendue {st['ppl_int4_etendue']}",
        f"  fidélité top-1 [{st['fidelite_top1_min']} ; {st['fidelite_top1_max']}] · "
        f"poids distincts {va['graines_poids_distincts']}/{va['nombre_graines']} · "
        f"L2 {va['l2_par_graine']}",
        f"  déterminisme (seed {det['graine_testee']}) : {det['deterministe']} "
        f"(écart poids {det['ecart_max_poids']}, écart PPL {det['ecart_ppl_f32']})",
        f"  contrôle int2 toutes graines chute={int2['chute_confirmee_toutes_graines']} · "
        f"étiquettes permutées : PPL f32 {perm['ppl_test_f32']} "
        f"(fid {perm['fidelite_test_top1']['exactitude_top1']}), "
        f"échec confirmé={perm['echec_confirme']}",
        f"  original intact={controles['modele_original_intact']} · "
        f"refus nommés={controles['refus']['tous_nommes']} · "
        f"JSON strict={all(controles['json_strict'].values())} · "
        f"durée {r['duree_mesure_s']} s",
    ]
    return "\n".join(lignes)
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — int4 G=32 avec graine réelle (politique à init aléatoire)")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-int4-graine-reelle.json)")
    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
    ap.add_argument("--corpus", type=pathlib.Path, default=CORPUS_DEFAUT)
    ap.add_argument("--n-train", type=int, default=TAILLES_DEFAUT[0])
    ap.add_argument("--n-dev", type=int, default=TAILLES_DEFAUT[1])
    ap.add_argument("--n-test", type=int, default=TAILLES_DEFAUT[2])
    ap.add_argument("--seq", type=int, default=SEQ_DEFAUT)
    ap.add_argument("--epochs", type=int, default=EPOCHS_DEFAUT)
    ap.add_argument("--lr", type=float, default=LR_DEFAUT)
    ap.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS_DEFAUT))
    ap.add_argument("--init-echelle", type=float, default=INIT_ECHELLE)
    ap.add_argument("--device", default="cpu")
    args = ap.parse_args(argv)
    if not args.mesure and args.json is None:
        ap.print_help()
        return 0
    try:
        if (args.json is not None
                and pathlib.Path(args.json).resolve() == JSON_DEFAUT.resolve()):
            DOSSIER_TRAVAIL.mkdir(parents=True, exist_ok=True)
            a62.ecrire_json_strict(
                DOSSIER_TRAVAIL / "pre_enregistrement.json",
                pre_enregistrement(valider_seeds(list(args.seeds))))
        r = mesurer(modele_chemin=args.modele, corpus_chemin=args.corpus,
                    n_train=args.n_train, n_dev=args.n_dev, n_test=args.n_test,
                    seq=args.seq, epochs=args.epochs, lr=args.lr,
                    seeds=tuple(args.seeds), init_echelle=args.init_echelle,
                    device=args.device)
    except RefusGraine as e:
        print(f"REFUS {e.code} : {e.message}", file=sys.stderr)
        return 2
    resume = _resume_texte(r)
    print(resume)
    if args.json is not None:
        if pathlib.Path(args.json).resolve() == JSON_DEFAUT.resolve():
            DOSSIER_TRAVAIL.mkdir(parents=True, exist_ok=True)
            (DOSSIER_TRAVAIL / "resume.txt").write_text(
                resume + "\n", encoding="utf-8")
        a62.ecrire_json_strict(args.json, r)
        print(f"  JSON strict : {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
