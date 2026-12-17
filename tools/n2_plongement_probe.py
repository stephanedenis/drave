#!/usr/bin/env python3
"""n2_plongement_probe.py — probe légère (ridge/MLP) sur les états poolés du natif q28.

Suite bornée de `tools/n2_plongement.py` (qui mesure le cosinus natif). Ici on teste
l'**accessibilité linéaire** du signal de retrieval RSN : une projection ridge (forme close)
ou un MLP à une couche cachée est entraînée sur des paires (source → cible) issues des
splits train existants, puis évaluée à l'identique (top-1/top-5/MRR, hasard analytique,
20 permutations des étiquettes de test, et contrôle « étiquettes d'entraînement permutées »).

Tâches d'évaluation (identiques à n2_plongement, + holdout en extension) :
  - `gold_requete_rsn_fait` (25 requêtes RSN → 34 faits gold) : probe entraînée sur des
    paires requête→fait synthétiques déduites de `work/n1-neural/corpus_grand/train.jsonl`
    (décontaminé des faits/textes gold et holdout) ;
  - `gold_question_fait` (21 questions gold → 34 faits) : probe entraînée sur des questions
    gabarits générées depuis le corpus synthétique décontaminé ;
  - `reel61_texte_rsn` (61 phrases réelles) et `naturel300_texte_rsn` (300 phrases tenues) :
    probe entraînée sur `work/n1-neural/corpus_naturel/train.jsonl` (splits train.txt vs
    test.txt / test_reel_64, sans recouvrement) ;
  - `holdout_question_fait` (extension) : 18 questions holdout → 30 faits extraits par
    N1Surface depuis `holdout.json` (aucun texte/fait holdout dans l'entraînement).

USAGE.
  python3 tools/n2_plongement_probe.py extraire --device cuda:1
  ~/gpu-env/bin/python tools/n2_plongement_probe.py eval --json reports/n2-plongement-probe.json
  python3 tools/tests/test_n2_plongement_probe.py
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import random
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import numpy as np  # noqa: E402

from tools.n2_plongement import (CHECKPOINTS_DEFAUT, GOLD, METHODES, RACINE as _R,  # noqa: E402
                                 charger_modele, charger_taches, controle_permute, cosinus,
                                 evaluer_baseline, evaluer_scores, hasard_attendu, metriques,
                                 normaliser, normaliser_lignes, pooler_masque,
                                 serialiser_fait, serialiser_requete, tfidf_cosinus)

WORK = RACINE / "work/n2-plongement-probe"
TRAIN_NATUREL = RACINE / "work/n1-neural/corpus_naturel/train.jsonl"
VAL_NATUREL = RACINE / "work/n1-neural/corpus_naturel/val.jsonl"
TRAIN_SYNTH = RACINE / "work/n1-neural/corpus_grand/train.jsonl"
VAL_SYNTH = RACINE / "work/n1-neural/corpus_grand/val.jsonl"
HOLDOUT = RACINE / "tools/tests/trois_niveaux/holdout.json"
REEL = RACINE / "work/n1-neural/test_reel_64.jsonl"
NATUREL = RACINE / "work/n1-neural/corpus_naturel/test.jsonl"

ESPACES = ("thought", "rsn")
CLES_ETATS = tuple(f"{e}_{m}" for e in ESPACES for m in METHODES)
ROLES_CIBLES = ("agent", "patient", "lieu", "predicat")
GRILLE_LAMBDA = (0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0)


# --------------------------------------------------------------------------- io utilitaires
def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]


def arrondir(obj, decimales: int = 4):
    if isinstance(obj, float):
        return round(obj, decimales)
    if isinstance(obj, dict):
        return {k: arrondir(v, decimales) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [arrondir(v, decimales) for v in obj]
    if isinstance(obj, (np.floating, np.integer)):
        return arrondir(obj.item(), decimales)
    return obj


# --------------------------------------------------------------------------- jeux de données
def question_gabarit(corps: list[dict], graine: int = 0) -> tuple[str, str]:
    """Copie de `tools.n1_neural_rsn.question_depuis_corps` (gabarits N1) sans import lourd."""
    par_role = {b["role"]: b for b in corps}
    if "agent" in par_role and "predicat" not in par_role:
        raise ValueError("corps sans predicat")
    agent = par_role.get("agent", {}).get("forme", "")
    predicat = par_role.get("predicat", {}).get("forme", "")
    if "patient" in par_role and "agent" in par_role and "predicat" in par_role:
        patient = par_role["patient"]["forme"]
        if graine % 2 == 0:
            return f"Que {predicat} {agent} ?", patient
        return f"Qui {predicat} {patient} ?", agent
    if "lieu" in par_role and "agent" in par_role and "predicat" in par_role:
        lieu = par_role["lieu"]["forme"]
        if graine % 2 == 0:
            return f"Où {predicat} {agent} ?", lieu
        return f"Que fait {agent} ?", predicat
    if "agent" in par_role and "predicat" in par_role:
        if graine % 2 == 0:
            return f"Que fait {agent} ?", predicat
        return f"Qui {predicat} ?", agent
    raise ValueError(f"question impossible pour {sorted(par_role)}")


def _faits_depuis_corps(corps: list[dict]) -> list[tuple[str, str, str]]:
    vus, out = set(), []
    for b in corps or []:
        if not isinstance(b, dict) or not all(k in b for k in ("role", "forme", "cible")):
            continue
        f = (str(b["role"]), str(b["forme"]), str(b["cible"]))
        if f not in vus:
            vus.add(f)
            out.append(f)
    return out


def taches_holdout() -> dict:
    """Tâche d'extension : questions holdout → faits extraits par N1Surface (18 valides)."""
    from tools.modele_natif_3niveaux import N1Surface
    hold = json.loads(HOLDOUT.read_text(encoding="utf-8"))
    n1 = N1Surface()
    faits = set()
    for i, p in enumerate(hold["phrases"]):
        try:
            preds = n1.encoder_texte(p, f"h{i}")
        except Exception:
            preds = []
        for x in preds:
            c = x["corps"]
            faits.add((str(c["role"]), str(c["forme"]), str(c["cible"])))
    faits = sorted(faits)
    docs = [{"id": f"hf{i:02d}", "texte": serialiser_fait(*f)} for i, f in enumerate(faits)]
    reqs = []
    for q in hold["questions"]:
        if q.get("attendu") is None:
            continue
        try:
            req = n1.requete_texte(q["texte"])
        except Exception:
            continue
        rel = [i for i, f in enumerate(faits)
               if f[0] == req["demande"] and normaliser(f[1]) == normaliser(q["attendu"])]
        if rel:
            reqs.append({"id": f"hq{len(reqs):02d}", "texte": q["texte"], "pertinents": rel})
    return {"nom": "holdout_question_fait",
            "description": "question naturelle holdout → fait RSN unique (30 faits holdout)",
            "docs": docs, "requetes": reqs}


def _forbidden_sets(taches: list[dict]):
    """Textes/faits interdits à l'entraînement : tous les tests + gold/holdout complets."""
    gold = json.loads(GOLD.read_text(encoding="utf-8"))
    hold = json.loads(HOLDOUT.read_text(encoding="utf-8"))
    textes_test = set()
    for t in taches:
        textes_test |= {d["texte"] for d in t["docs"]}
        textes_test |= {q["texte"] for q in t["requetes"]}
    faits_gold = {tuple(str(x) for x in p) for st in gold["statements"] for p in st["predications"]}
    textes_gold = {st["texte"] for st in gold["statements"]}
    textes_gold |= {q["texte"] for q in gold["questions"]}
    textes_gold |= {serialiser_requete(q["requete"]) for q in gold["queries"]}
    # holdout : textes + faits dérivés par N1Surface
    textes_hold = {p for p in hold["phrases"]} | {q["texte"] for q in hold["questions"]}
    faits_hold = set()
    try:
        from tools.modele_natif_3niveaux import N1Surface
        n1 = N1Surface()
        for i, p in enumerate(hold["phrases"]):
            try:
                for x in n1.encoder_texte(p, f"h{i}"):
                    c = x["corps"]
                    faits_hold.add((str(c["role"]), str(c["forme"]), str(c["cible"])))
            except Exception:
                pass
    except Exception:
        pass
    textes_interdits = textes_test | textes_gold | textes_hold
    return {
        "textes_exacts": textes_interdits,
        "textes_normalises": {normaliser(x) for x in textes_interdits},
        "faits": faits_gold | faits_hold,
        "faits_gold": faits_gold,
        "faits_hold": faits_hold,
    }


def _paires_synthetiques(rows: list[dict], interdits: dict, n_requete: int, n_question: int,
                         graine: int = 0):
    """Génère des paires requête→fait et question→fait décontaminées depuis corpus_grand."""
    rng = random.Random(graine)
    indices = list(range(len(rows)))
    rng.shuffle(indices)
    paires_req, paires_q = [], []
    stats = {"lignes_vues": 0, "lignes_exclues_texte": 0, "lignes_exclues_fait": 0,
             "requetes_exclues_fuite": 0, "questions_exclues_fuite": 0}
    for idx in indices:
        if len(paires_req) >= n_requete and len(paires_q) >= n_question:
            break
        r = rows[idx]
        stats["lignes_vues"] += 1
        texte, compact = r.get("texte", ""), r.get("compact", "")
        if (texte in interdits["textes_exacts"] or compact in interdits["textes_exacts"]
                or normaliser(texte) in interdits["textes_normalises"]):
            stats["lignes_exclues_texte"] += 1
            continue
        faits = _faits_depuis_corps(r.get("corps", []))
        if any(f in interdits["faits"] for f in faits):
            stats["lignes_exclues_fait"] += 1
            continue
        # ---- requêtes RSN synthétiques (une ou deux, gabarit gold)
        if len(paires_req) < n_requete:
            vus_req = set()
            for target in faits:
                if len(paires_req) >= n_requete:
                    break
                if target[0] not in ROLES_CIBLES:
                    continue
                autres = [f for f in faits if f[0] != target[0] and f[0] in ROLES_CIBLES]
                autres_tries = sorted(autres, key=lambda x: (x[0], x[1], x[2]))
                combinaisons = []
                if autres_tries:
                    combinaisons.append({autres_tries[0][0]: autres_tries[0][1]})
                if len(autres_tries) >= 2 and autres_tries[1][0] != autres_tries[0][0]:
                    combinaisons.append({autres_tries[0][0]: autres_tries[0][1],
                                         autres_tries[1][0]: autres_tries[1][1]})
                for filtres in combinaisons:
                    if len(paires_req) >= n_requete:
                        break
                    qtxt = serialiser_requete({"demande": target[0], "filtres": filtres})
                    if (qtxt in vus_req or qtxt in interdits["textes_exacts"]
                            or normaliser(qtxt) in interdits["textes_normalises"]):
                        stats["requetes_exclues_fuite"] += 1
                        continue
                    vus_req.add(qtxt)
                    paires_req.append({"id": f"synreq-{r.get('id', idx)}-{len(paires_req)}",
                                       "source": qtxt,
                                       "target": serialiser_fait(*target),
                                       "source_id": r.get("id"), "fact": list(target)})
        # ---- question naturelle gabarit N1
        if len(paires_q) < n_question:
            try:
                qtxt, rep = question_gabarit(r.get("corps", []), graine=idx)
            except Exception:
                qtxt, rep = None, None
            if qtxt is not None:
                cible = None
                for f in faits:
                    if f[0] in ROLES_CIBLES and normaliser(f[1]) == normaliser(rep):
                        cible = f
                        break
                if (cible is not None and qtxt not in interdits["textes_exacts"]
                        and normaliser(qtxt) not in interdits["textes_normalises"]):
                    paires_q.append({"id": f"synq-{r.get('id', idx)}-{len(paires_q)}",
                                     "source": qtxt,
                                     "target": serialiser_fait(*cible),
                                     "source_id": r.get("id"), "fact": list(cible)})
                else:
                    stats["questions_exclues_fuite"] += 1
    stats["n_requete"] = len(paires_req)
    stats["n_question"] = len(paires_q)
    return paires_req, paires_q, stats


def _paires_naturelles(rows: list[dict], interdits: dict, max_n: int,
                       graine: int = 0) -> tuple[list[dict], dict]:
    rng = random.Random(graine)
    indices = list(range(len(rows)))
    rng.shuffle(indices)
    paires, stats = [], {"lignes_vues": 0, "exclues": 0}
    for idx in indices:
        if len(paires) >= max_n:
            break
        r = rows[idx]
        stats["lignes_vues"] += 1
        t, c = r.get("texte", ""), r.get("compact", "")
        if (t in interdits["textes_exacts"] or c in interdits["textes_exacts"]
                or normaliser(t) in interdits["textes_normalises"]):
            stats["exclues"] += 1
            continue
        paires.append({"id": r.get("id", f"n{idx}"), "source": t, "target": c,
                       "source_id": r.get("id"), "document": r.get("document")})
    stats["n"] = len(paires)
    return paires, stats


def construire_jeux(n_naturel_train: int = 2000, n_naturel_val: int = 300,
                    n_synth_train: int = 1500, n_synth_val: int = 300,
                    graine: int = 0) -> dict:
    """Construit tous les jeux (paires train/val, tâches de test) sans fuite de test."""
    taches = charger_taches()
    hold_t = taches_holdout()
    toutes_taches = taches + [hold_t]
    interdits = _forbidden_sets(toutes_taches)

    nat_train, st_nt = _paires_naturelles(lire_jsonl(TRAIN_NATUREL), interdits,
                                          n_naturel_train, graine=graine)
    nat_val, st_nv = _paires_naturelles(lire_jsonl(VAL_NATUREL), interdits,
                                        n_naturel_val, graine=graine + 1)
    syn_req_tr, syn_q_tr, st_st = _paires_synthetiques(
        lire_jsonl(TRAIN_SYNTH), interdits, n_synth_train, n_synth_train, graine=graine + 2)
    syn_req_val, syn_q_val, st_sv = _paires_synthetiques(
        lire_jsonl(VAL_SYNTH), interdits, n_synth_val, n_synth_val, graine=graine + 3)
    return {
        "graine": graine,
        "decontamination": {
            "naturel_train": st_nt, "naturel_val": st_nv,
            "synthetique_train": st_st, "synthetique_val": st_sv,
            "faits_interdits_gold": len(interdits["faits_gold"]),
            "faits_interdits_holdout": len(interdits["faits_hold"]),
            "textes_interdits": len(interdits["textes_exacts"]),
        },
        "paires": {
            "naturel_train": nat_train, "naturel_val": nat_val,
            "synthetique_requete_train": syn_req_tr,
            "synthetique_requete_val": syn_req_val,
            "synthetique_question_train": syn_q_tr,
            "synthetique_question_val": syn_q_val,
        },
        "taches": toutes_taches,
    }


def textes_uniques(jeux: dict) -> list[str]:
    textes = set()
    for paires in jeux["paires"].values():
        for p in paires:
            textes.add(p["source"])
            textes.add(p["target"])
    for t in jeux["taches"]:
        for d in t["docs"]:
            textes.add(d["texte"])
        for q in t["requetes"]:
            textes.add(q["texte"])
    return sorted(textes)


# --------------------------------------------------------------------------- extraction
def extraire_embeddings(modele, textes: list[str], device: str = "cpu",
                        lot: int = 16) -> dict[str, np.ndarray]:
    """Passe avant unique : pooling de `thought` (896) et `rsn` (120), dernier/moyenne."""
    import torch

    max_pos = int(modele.cfg.max_pos)
    encodages = []
    for t in textes:
        octets = list(str(t).encode("utf-8"))[:max_pos]
        if not octets:
            octets = [32]
        encodages.append(octets)
    ordre = sorted(range(len(encodages)), key=lambda i: (len(encodages[i]), i))
    pool = {cle: [None] * len(encodages) for cle in CLES_ETATS}
    with torch.no_grad():
        for debut in range(0, len(ordre), lot):
            indices = ordre[debut:debut + lot]
            longueurs = [len(encodages[i]) for i in indices]
            s = max(longueurs)
            x = torch.zeros((len(indices), s), dtype=torch.long, device=device)
            for b, i in enumerate(indices):
                x[b, :len(encodages[i])] = torch.tensor(encodages[i], dtype=torch.long,
                                                        device=device)
            sortie = modele(x)
            for espace in ESPACES:
                etats = sortie[espace].detach().cpu().numpy()
                for methode in METHODES:
                    v = pooler_masque(etats, longueurs, methode)
                    cle = f"{espace}_{methode}"
                    for b, i in enumerate(indices):
                        pool[cle][i] = v[b]
    return {cle: np.stack(pool[cle], axis=0).astype(np.float32) for cle in CLES_ETATS}


def executer_extraction(device: str, lot: int = 16, checkpoints=None,
                        n_naturel_train: int = 2000, n_naturel_val: int = 300,
                        n_synth_train: int = 1500, n_synth_val: int = 300,
                        graine: int = 0) -> dict:
    checkpoints = checkpoints or list(CHECKPOINTS_DEFAUT)
    WORK.mkdir(parents=True, exist_ok=True)
    jeux = construire_jeux(n_naturel_train=n_naturel_train, n_naturel_val=n_naturel_val,
                           n_synth_train=n_synth_train, n_synth_val=n_synth_val,
                           graine=graine)
    textes = textes_uniques(jeux)
    (WORK / "jeux.json").write_text(json.dumps(jeux, ensure_ascii=False, indent=1) + "\n",
                                    encoding="utf-8")
    (WORK / "textes.json").write_text(json.dumps(textes, ensure_ascii=False) + "\n",
                                      encoding="utf-8")
    meta = {"textes": len(textes), "checkpoints": {}}
    for nom, chemin_rel in checkpoints:
        t0 = time.time()
        modele, cfg = charger_modele(RACINE / chemin_rel, device)
        emb = extraire_embeddings(modele, textes, device=device, lot=lot)
        duree = time.time() - t0
        np.savez(WORK / f"emb_{nom}.npz", **emb)
        meta["checkpoints"][nom] = {"chemin": chemin_rel, "duree_s": round(duree, 2),
                                    "n_textes": len(textes),
                                    "formes": {k: list(v.shape) for k, v in emb.items()}}
        print(f"  {nom}: {len(textes)} textes, {duree:.1f} s", flush=True)
        del modele
        try:
            import torch
            if str(device).startswith("cuda") and torch.cuda.is_available():
                torch.cuda.empty_cache()
        except Exception:
            pass
    meta["decontamination"] = jeux["decontamination"]
    (WORK / "extraction.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n",
                                          encoding="utf-8")
    return meta


# --------------------------------------------------------------------------- probe ridge
class RidgeGrille:
    """Ridge linéaire multi-cibles (forme close) réutilisant une seule SVD de X centré."""

    def __init__(self, X: np.ndarray, Y: np.ndarray):
        X = np.asarray(X, dtype=np.float64)
        Y = np.asarray(Y, dtype=np.float64)
        self.mu_x = X.mean(axis=0)
        self.mu_y = Y.mean(axis=0)
        Xc = X - self.mu_x
        Yc = Y - self.mu_y
        self.U, self.s, self.Vt = np.linalg.svd(Xc, full_matrices=False)
        self.UtY = self.U.T @ Yc
        self.Y_mean = self.mu_y

    def poids(self, lam: float, Y_perm: np.ndarray | None = None):
        if Y_perm is None:
            UtY = self.UtY
            mu_y = self.mu_y
        else:
            Yp = np.asarray(Y_perm, dtype=np.float64)
            mu_y = Yp.mean(axis=0)
            UtY = self.U.T @ (Yp - mu_y)
        coef = self.s / (self.s ** 2 + float(lam))
        W = self.Vt.T @ (coef[:, None] * UtY)
        b = mu_y - self.mu_x @ W
        return W.astype(np.float32), b.astype(np.float32)


def ajuster_ridge(X: np.ndarray, Y: np.ndarray, lam: float):
    """Ridge fermé avec intercept : X (n,d), Y (n,k) → W (d,k), b (k,)."""
    grille = RidgeGrille(X, Y)
    return grille.poids(lam)


def predire(X: np.ndarray, W: np.ndarray, b: np.ndarray) -> np.ndarray:
    return (np.asarray(X, dtype=np.float32) @ W + b).astype(np.float32)


def scores_cosinus(Q: np.ndarray, D: np.ndarray) -> np.ndarray:
    return cosinus(Q, D)


def scores_euclidiens(Q: np.ndarray, D: np.ndarray) -> np.ndarray:
    """Score = -distance² (classement par proximité euclidienne)."""
    Q = np.asarray(Q, dtype=np.float64)
    D = np.asarray(D, dtype=np.float64)
    return (-(np.sum(Q * Q, axis=1, keepdims=True)
              + np.sum(D * D, axis=1, keepdims=True).T
              - 2.0 * (Q @ D.T))).astype(np.float32)


# --------------------------------------------------------------------------- probe MLP
class MLP1:
    """MLP à une couche cachée (ReLU) — entraînement torch si dispo, repli numpy sinon."""

    def __init__(self, D: int, H: int = 256, graine: int = 0):
        self.D, self.H, self.graine = int(D), int(H), int(graine)

    # -- torch
    def _entrainer_torch(self, X, Y, Xv, Yv, epochs, batch, lr, wd, patience):
        import torch
        import torch.nn as nn

        torch.manual_seed(self.graine)
        mu_x = X.mean(axis=0)
        sd_x = X.std(axis=0) + 1e-5
        Xn = ((X - mu_x) / sd_x).astype(np.float32)
        Xvn = ((Xv - mu_x) / sd_x).astype(np.float32)
        Yf = np.asarray(Y, dtype=np.float32)
        model = nn.Sequential(nn.Linear(self.D, self.H), nn.ReLU(),
                              nn.Linear(self.H, self.D))
        opt = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=wd)
        perte = nn.MSELoss()
        Xt = torch.from_numpy(Xn)
        Yt = torch.from_numpy(Yf)
        Xvt = torch.from_numpy(Xvn)
        Yvt = torch.from_numpy(np.asarray(Yv, dtype=np.float32))
        n = Xt.shape[0]
        meilleur = (float("inf"), None, -1)
        attente = 0
        rng = np.random.default_rng(self.graine)
        for ep in range(int(epochs)):
            model.train()
            ordre = rng.permutation(n)
            for debut in range(0, n, int(batch)):
                idx = ordre[debut:debut + int(batch)]
                xb, yb = Xt[idx], Yt[idx]
                opt.zero_grad()
                l = perte(model(xb), yb)
                l.backward()
                opt.step()
            model.eval()
            with torch.no_grad():
                lv = float(perte(model(Xvt), Yvt).item())
            if lv < meilleur[0] - 1e-7:
                meilleur = (lv, {k: v.detach().clone() for k, v in model.state_dict().items()}, ep)
                attente = 0
            else:
                attente += 1
                if attente >= int(patience):
                    break
        if meilleur[1] is not None:
            model.load_state_dict(meilleur[1])
        self._torch = model
        self._mu_x, self._sd_x = mu_x, sd_x
        self._backend = "torch"
        self._val_loss = meilleur[0]
        self._epoch_best = meilleur[2]

    def _predire_torch(self, X):
        import torch
        self._torch.eval()
        Xn = ((np.asarray(X, dtype=np.float32) - self._mu_x) / self._sd_x).astype(np.float32)
        with torch.no_grad():
            return self._torch(torch.from_numpy(Xn)).cpu().numpy().astype(np.float32)

    # -- numpy (tests sans torch, petites matrices)
    def _entrainer_numpy(self, X, Y, Xv, Yv, epochs, batch, lr, wd, patience):
        rng = np.random.default_rng(self.graine)
        X = np.asarray(X, dtype=np.float64)
        Y = np.asarray(Y, dtype=np.float64)
        Xv = np.asarray(Xv, dtype=np.float64)
        Yv = np.asarray(Yv, dtype=np.float64)
        mu_x, sd_x = X.mean(axis=0), X.std(axis=0) + 1e-5
        Xn = (X - mu_x) / sd_x
        Xvn = (Xv - mu_x) / sd_x
        D, H = self.D, self.H
        W1 = rng.normal(0, math.sqrt(2.0 / D), size=(D, H))
        b1 = np.zeros(H)
        W2 = rng.normal(0, math.sqrt(2.0 / H), size=(H, D))
        b2 = np.zeros(D)
        params = [W1, b1, W2, b2]
        ms = [np.zeros_like(p) for p in params]
        vs = [np.zeros_like(p) for p in params]
        t = 0
        meilleur = (float("inf"), None, -1)
        attente = 0
        n = len(Xn)
        b1_eps, b2_eps = 0.9, 0.999
        for ep in range(int(epochs)):
            ordre = rng.permutation(n)
            for debut in range(0, n, int(batch)):
                idx = ordre[debut:debut + int(batch)]
                xb, yb = Xn[idx], Y[idx]
                z1 = xb @ W1 + b1
                h1 = np.maximum(z1, 0.0)
                yhat = h1 @ W2 + b2
                dy = 2.0 * (yhat - yb) / yb.size
                gW2 = h1.T @ dy
                gb2 = dy.sum(axis=0)
                dh = dy @ W2.T
                dz1 = dh * (z1 > 0)
                gW1 = xb.T @ dz1
                gb1 = dz1.sum(axis=0)
                grads = [gW1, gb1, gW2, gb2]
                t += 1
                for i, (p, g) in enumerate(zip(params, grads)):
                    g = g + wd * p if i in (0, 2) else g
                    ms[i] = b1_eps * ms[i] + (1 - b1_eps) * g
                    vs[i] = b2_eps * vs[i] + (1 - b2_eps) * (g * g)
                    mhat = ms[i] / (1 - b1_eps ** t)
                    vhat = vs[i] / (1 - b2_eps ** t)
                    p -= lr * mhat / (np.sqrt(vhat) + 1e-8)
            h1v = np.maximum(Xvn @ W1 + b1, 0.0)
            lv = float(np.mean((h1v @ W2 + b2 - Yv) ** 2))
            if lv < meilleur[0] - 1e-7:
                meilleur = (lv, [p.copy() for p in params], ep)
                attente = 0
            else:
                attente += 1
                if attente >= int(patience):
                    break
        if meilleur[1] is not None:
            W1, b1, W2, b2 = meilleur[1]
        self._poids = [W1, b1, W2, b2]
        self._mu_x, self._sd_x = mu_x, sd_x
        self._backend = "numpy"
        self._val_loss = meilleur[0]
        self._epoch_best = meilleur[2]

    def _predire_numpy(self, X):
        W1, b1, W2, b2 = self._poids
        Xn = (np.asarray(X, dtype=np.float64) - self._mu_x) / self._sd_x
        return (np.maximum(Xn @ W1 + b1, 0.0) @ W2 + b2).astype(np.float32)

    def entrainer(self, X, Y, Xv, Yv, epochs: int = 80, batch: int = 128,
                  lr: float = 1e-3, wd: float = 1e-4, patience: int = 8,
                  backend: str = "auto"):
        try:
            import torch  # noqa: F401
            dispo = True
        except Exception:
            dispo = False
        if backend == "numpy" or not dispo:
            self._entrainer_numpy(X, Y, Xv, Yv, epochs, batch, lr, wd, patience)
        else:
            self._entrainer_torch(X, Y, Xv, Yv, epochs, batch, lr, wd, patience)
        return self

    def predire(self, X):
        if self._backend == "torch":
            return self._predire_torch(X)
        return self._predire_numpy(X)


# --------------------------------------------------------------------------- helpers évaluation
class EspaceTextes:
    """Accès aux embeddings par texte : index global → vecteurs d'un état `espace_methode`."""

    def __init__(self, textes: list[str], emb: dict[str, np.ndarray], cle: str):
        self.index = {t: i for i, t in enumerate(textes)}
        self.emb = np.asarray(emb[cle], dtype=np.float32)

    def vecteurs(self, textes: list[str]) -> np.ndarray:
        return np.stack([self.emb[self.index[t]] for t in textes], axis=0)


def _tache_depuis_paires(paires: list[dict], nom: str) -> dict:
    """Tâche de validation (identité) : docs = cibles uniques, requêtes = sources."""
    docs_textes = sorted({p["target"] for p in paires})
    pos = {t: i for i, t in enumerate(docs_textes)}
    docs = [{"id": f"v{i}", "texte": t} for i, t in enumerate(docs_textes)]
    reqs = [{"id": p["id"], "texte": p["source"], "pertinents": [pos[p["target"]]]}
            for p in paires]
    return {"nom": nom, "docs": docs, "requetes": reqs}


def evaluer_scores_tache(Q: np.ndarray, D: np.ndarray, pertinents, tirages: int = 20,
                         graine: int = 0) -> dict:
    scores = scores_cosinus(Q, D)
    return evaluer_scores(scores, pertinents, tirages=tirages, graine=graine)


def _construire_tache_test(tache: dict, esp: EspaceTextes) -> tuple[np.ndarray, np.ndarray, list]:
    Q = esp.vecteurs([q["texte"] for q in tache["requetes"]])
    D = esp.vecteurs([d["texte"] for d in tache["docs"]])
    pertinents = [q["pertinents"] for q in tache["requetes"]]
    return Q, D, pertinents


def choisir_lambda_et_poids(Xtr, Ytr, Xv, Dv, pertinents_v, lambdas=GRILLE_LAMBDA):
    """Choisit λ par MRR de validation (identité) ; renvoie (λ, W, b, validation)."""
    grille = RidgeGrille(Xtr, Ytr)
    meilleur = None
    for lam in lambdas:
        W, b = grille.poids(lam)
        Qv = predire(Xv, W, b)
        ev = metriques(scores_cosinus(Qv, Dv), pertinents_v)
        cle = (ev["mrr"], ev["top1"], ev["top5"], -float(lam))
        if meilleur is None or cle > meilleur[0]:
            meilleur = (cle, float(lam), W, b, ev)
    _, lam, W, b, ev_v = meilleur
    return lam, W, b, ev_v, grille


def evaluer_probe_sur_taches(W, b, taches_eval: list[tuple[dict, np.ndarray, np.ndarray, list]],
                             tirages_perm: int = 20, graine: int = 0) -> dict:
    out = {}
    for tache, Q, D, pertinents in taches_eval:
        P = predire(Q, W, b)
        scores = scores_cosinus(P, D)
        ev = evaluer_scores(scores, pertinents, tirages=tirages_perm, graine=graine)
        eu = metriques(scores_euclidiens(P, D), pertinents, k=5)
        out[tache["nom"]] = {**ev, "score_euclidien": {
            "top1": eu["top1"], "top5": eu["top5"], "mrr": eu["mrr"]}}
    return out


def controler_entrainement_permute_ridge(grille: RidgeGrille, Ytr: np.ndarray, lam: float,
                                         taches_eval: list[tuple[dict, np.ndarray, np.ndarray, list]],
                                         tirages: int = 5, graine: int = 0) -> dict:
    """Contrôle négatif : cibles d'entraînement permutées (même λ, même sonde)."""
    rng = np.random.default_rng(graine)
    par_tache = {}
    for tache, Q, D, pertinents in taches_eval:
        vals = []
        for _ in range(tirages):
            perm = rng.permutation(len(Ytr))
            W, b = grille.poids(lam, Y_perm=Ytr[perm])
            P = predire(Q, W, b)
            m = metriques(scores_cosinus(P, D), pertinents, k=5)
            vals.append(m)
        for cle in ("top1", "top5", "mrr"):
            arr = [v[cle] for v in vals]
            par_tache.setdefault(tache["nom"], {})[cle] = float(np.mean(arr))
            par_tache[tache["nom"]][cle + "_ecart_type"] = float(np.std(arr))
        par_tache[tache["nom"]]["tirages"] = tirages
    return par_tache


def entrainer_et_evaluer_mlp(Xtr, Ytr, Xv, Yv, pertinents_v,
                             taches_eval, H: int = 256, epochs: int = 80,
                             graine: int = 0, backend: str = "auto") -> tuple[dict, MLP1]:
    """MLP 1 couche : sélection du meilleur état par perte MSE de validation."""
    mlp = MLP1(Xtr.shape[1], H=H, graine=graine)
    mlp.entrainer(Xtr, Ytr, Xv, Yv, epochs=epochs, backend=backend)
    res = evaluer_probe_sur_taches_tout(mlp, taches_eval)
    meta = {"backend": mlp._backend, "hidden": H, "epochs_max": epochs,
            "epoch_meilleur": int(mlp._epoch_best), "val_mse": round(float(mlp._val_loss), 6)}
    return {"meta": meta, "resultats": res}, mlp


def evaluer_probe_sur_taches_tout(probe, taches_eval: list[tuple[dict, np.ndarray, np.ndarray, list]],
                                  tirages_perm: int = 20, graine: int = 0) -> dict:
    out = {}
    for tache, Q, D, pertinents in taches_eval:
        P = probe.predire(Q)
        scores = scores_cosinus(P, D)
        ev = evaluer_scores(scores, pertinents, tirages=tirages_perm, graine=graine)
        eu = metriques(scores_euclidiens(P, D), pertinents, k=5)
        out[tache["nom"]] = {**ev, "score_euclidien": {
            "top1": eu["top1"], "top5": eu["top5"], "mrr": eu["mrr"]}}
    return out


def controler_entrainement_permute_mlp(Xtr, Ytr, Xv, Yv, taches_eval,
                                       H=256, epochs=80, graine=0,
                                       backend="auto", tirages=2) -> dict:
    rng = np.random.default_rng(graine)
    par_tache = {}
    for k in range(tirages):
        perm = rng.permutation(len(Ytr))
        mlp = MLP1(Xtr.shape[1], H=H, graine=graine + 100 + k)
        mlp.entrainer(Xtr, Ytr[perm], Xv, Yv, epochs=epochs, backend=backend)
        for tache, Q, D, pertinents in taches_eval:
            P = mlp.predire(Q)
            m = metriques(scores_cosinus(P, D), pertinents, k=5)
            d = par_tache.setdefault(tache["nom"], {})
            for cle in ("top1", "top5", "mrr"):
                d.setdefault(cle, []).append(m[cle])
    out = {}
    for tache, d in par_tache.items():
        out[tache] = {"tirages": tirages}
        for cle, vals in d.items():
            out[tache][cle] = float(np.mean(vals))
            out[tache][cle + "_ecart_type"] = float(np.std(vals))
    return out


# --------------------------------------------------------------------------- eval complète
def _verifier_natif_rapport(res_natif: dict, chemin_rapport: pathlib.Path) -> dict:
    """Compare le cosinus natif recalculé aux chiffres du rapport N2 précédent (thought)."""
    if not chemin_rapport.exists():
        return {"verifie": False, "raison": "rapport précédent absent"}
    prev = json.loads(chemin_rapport.read_text(encoding="utf-8"))
    attendus = {}
    for nom, c in prev.get("checkpoints", {}).items():
        for r in c.get("resultats", []):
            attendus[(nom, r["tache"], r["methode"])] = r
    ecarts, compares = [], 0
    for nom, par_etat in res_natif.items():
        for cle, par_tache in par_etat.items():
            if not cle.startswith("thought_"):
                continue
            methode = cle.split("_", 1)[1]
            for tache, ev in par_tache.items():
                att = attendus.get((nom, tache, methode))
                if att is None:
                    continue
                compares += 1
                for k in ("top1", "top5", "mrr"):
                    ecarts.append(abs(float(ev[k]) - float(att[k])))
    max_ecart = max(ecarts) if ecarts else None
    return {"verifie": bool(compares and max_ecart is not None and max_ecart <= 1e-4),
            "n_compare": compares, "ecart_max": max_ecart}


def executer_eval(device: str = "cpu", mlp: bool = True, tirages_perm: int = 20,
                  graine: int = 0, checkpoints=None, taches_noms: list[str] | None = None,
                  mlp_checkpoints: list[str] | None = None) -> dict:
    """Charge les embeddings extraits, entraîne les probes et évalue sur les tâches."""
    checkpoints = checkpoints or list(CHECKPOINTS_DEFAUT)
    jeux = json.loads((WORK / "jeux.json").read_text(encoding="utf-8"))
    textes = json.loads((WORK / "textes.json").read_text(encoding="utf-8"))
    taches = jeux["taches"]
    if taches_noms:
        taches = [t for t in taches if t["nom"] in set(taches_noms)]
    taches_par_nom = {t["nom"]: t for t in taches}

    # baseline lexicale (mêmes métriques/contrôles que n2_plongement)
    baseline = evaluer_baseline(taches, tirages_perm=tirages_perm, graine=graine)
    baseline = {k: arrondir(v) for k, v in baseline.items()}

    # tâches de validation (identité) par sonde
    paires = jeux["paires"]
    val_taches = {
        "naturel": _tache_depuis_paires(paires["naturel_val"], "naturel_val"),
        "synthetique_requete": _tache_depuis_paires(
            paires["synthetique_requete_val"], "synthetique_requete_val"),
        "synthetique_question": _tache_depuis_paires(
            paires["synthetique_question_val"], "synthetique_question_val"),
    }
    trains = {
        "naturel": paires["naturel_train"],
        "synthetique_requete": paires["synthetique_requete_train"],
        "synthetique_question": paires["synthetique_question_train"],
    }
    tests_par_sonde = {
        "naturel": [t for t in taches if t["nom"] in ("reel61_texte_rsn",
                                                       "naturel300_texte_rsn")],
        "synthetique_requete": [t for t in taches if t["nom"] == "gold_requete_rsn_fait"],
        "synthetique_question": [t for t in taches if t["nom"] in (
            "gold_question_fait", "holdout_question_fait")],
    }
    mlp = bool(mlp)
    res = {
        "schema": "drave.n2-plongement-probe",
        "version": 1,
        "date": "2026-12-17",
        "ligne": "N — N2 plongement neuronal (probe légère sur états poolés q28)",
        "dispositif": {
            "modele": "drave-n0 q28 (NativeModel, octets, d_model=896, thought=896, rsn=120)",
            "etats": "thought (896) et rsn/head_rsn (120), pooling dernier ou moyenne "
                     "des positions réelles",
            "probe_ridge": "projection linéaire source→cible, ridge fermé avec intercept, "
                           "λ choisi sur validation (val naturel / val synthétique) par MRR",
            "probe_mlp": "MLP 1 couche cachée ReLU (H=256), MSE, Adam lr=1e-3 wd=1e-4, "
                         "arrêt anticipé (patience 8, 60 époques max), entrées standardisées",
            "score": "cosinus entre requête projetée et document cible (comparable au "
                     "cosinus natif et TF-IDF) ; score euclidien négatif en contrôle",
            "metriques": "top-1, top-5, MRR ; hasard analytique ; 20 permutations des "
                         "étiquettes de test (graine 0) ; contrôle des cibles "
                         "d'entraînement permutées (ridge: 5 tirages, MLP: 1 tirage)",
            "splits": {
                "naturel": "work/n1-neural/corpus_naturel/train.jsonl (source train.txt) et "
                           "val.jsonl (val.txt) ; test = corpus_naturel/test.jsonl (test.txt) "
                           "et test_reel_64.jsonl, tenus à part",
                "synthetique_gold": "work/n1-neural/corpus_grand/train.jsonl et val.jsonl "
                                    "décontaminés des faits/textes gold et holdout ; "
                                    "gold et holdout intégralement tenus à part",
            },
            "controles": "hasard analytique, permutations des étiquettes de test, cibles "
                         "d'entraînement permutées, baseline TF-IDF, cosinus natif recalculé",
            "tirages_perm": tirages_perm,
            "graine": graine,
        },
        "decontamination": jeux.get("decontamination", {}),
        "donnees": {
            "n_textes_uniques": len(textes),
            "paires_train": {k: len(v) for k, v in trains.items()},
            "paires_val": {k: len(paires[f"{k}_val"]) for k in trains},
            "taches": {t["nom"]: {"n_requetes": len(t["requetes"]),
                                  "n_docs": len(t["docs"])} for t in taches},
        },
        "baseline_tfidf": baseline,
        "resultats": {},
    }
    res_natif_global = {}
    for nom, chemin_rel in checkpoints:
        fpath = WORK / f"emb_{nom}.npz"
        if not fpath.exists():
            raise FileNotFoundError(f"embeddings manquants : {fpath} (lancer extraire)")
        emb = dict(np.load(fpath))
        res_ck = {}
        for cle in CLES_ETATS:
            esp = EspaceTextes(textes, emb, cle)
            # ---- cosinus natif
            natif = {}
            for tache in taches:
                Q, D, pertinents = _construire_tache_test(tache, esp)
                natif[tache["nom"]] = arrondir(evaluer_scores_tache(
                    Q, D, pertinents, tirages=tirages_perm, graine=graine))
            res_natif_global.setdefault(nom, {})[cle] = natif
            # ---- préparation des tâches d'évaluation par sonde
            eval_par_sonde = {}
            for sonde, nom_sonde in (("naturel", "naturel"),
                                     ("synthetique_requete", "synthetique_requete"),
                                     ("synthetique_question", "synthetique_question")):
                val_t = val_taches[nom_sonde]
                Qv, Dv, pv = _construire_tache_test(val_t, esp)
                taches_eval = []
                for t in tests_par_sonde[sonde]:
                    Q, D, p = _construire_tache_test(t, esp)
                    # pour la validation du MLP : les sources de train sont des paires,
                    # la validation utilise la tâche d'identité construite ci-dessus
                    taches_eval.append((t, Q, D, p))
                Xtr = esp.vecteurs([p["source"] for p in trains[sonde]])
                Ytr = esp.vecteurs([p["target"] for p in trains[sonde]])
                eval_par_sonde[sonde] = (Xtr, Ytr, Qv, Dv, pv, taches_eval)
            # ---- ridge
            ridge_res, mlp_res = {}, {}
            for sonde in ("naturel", "synthetique_requete", "synthetique_question"):
                Xtr, Ytr, Qv, Dv, pv, taches_eval = eval_par_sonde[sonde]
                lam, W, b, ev_v, grille = choisir_lambda_et_poids(Xtr, Ytr, Qv, Dv, pv)
                ev_test = evaluer_probe_sur_taches(W, b, taches_eval,
                                                   tirages_perm=tirages_perm, graine=graine)
                perm_tr = controler_entrainement_permute_ridge(
                    grille, Ytr, lam, taches_eval, tirages=5, graine=graine)
                for t in tests_par_sonde[sonde]:
                    nom_t = t["nom"]
                    ridge_res[nom_t] = {
                        "sonde": sonde, "lambda": lam,
                        "val": arrondir(ev_v),
                        "resultat": arrondir(ev_test[nom_t]),
                        "controle_cibles_permutees": arrondir(perm_tr.get(nom_t, {})),
                    }
                # ---- MLP
                if mlp and (mlp_checkpoints is None or nom in mlp_checkpoints):
                    # validation du MLP : perte MSE sur la tâche d'identité de validation
                    Xv = Qv
                    Yv = np.stack([Dv[p[0]] for p in pv], axis=0)
                    mlp_out, mlp_obj = entrainer_et_evaluer_mlp(
                        Xtr, Ytr, Xv, Yv, pv, taches_eval,
                        H=256, epochs=60, graine=graine)
                    perm_mlp = controler_entrainement_permute_mlp(
                        Xtr, Ytr, Xv, Yv, taches_eval, H=256, epochs=60,
                        graine=graine, tirages=1)
                    for t in tests_par_sonde[sonde]:
                        nom_t = t["nom"]
                        mlp_res[nom_t] = {
                            "sonde": sonde, "meta": mlp_out["meta"],
                            "resultat": arrondir(mlp_out["resultats"][nom_t]),
                            "controle_cibles_permutees": arrondir(perm_mlp.get(nom_t, {})),
                        }
            res_ck[cle] = {
                "natif": arrondir(natif),
                "ridge": arrondir(ridge_res),
                "mlp": arrondir(mlp_res),
            }
        res["resultats"][nom] = res_ck
        print(f"évalué {nom}", flush=True)
    res["verification_natif"] = _verifier_natif_rapport(
        res_natif_global, RACINE / "reports/n2-plongement.json")
    return res


# --------------------------------------------------------------------------- CLI
def main() -> None:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    e = sp.add_parser("extraire", help="construit les jeux et extrait les embeddings")
    e.add_argument("--device", default="cuda:1")
    e.add_argument("--lot", type=int, default=16)
    e.add_argument("--graine", type=int, default=0)
    e.add_argument("--n-naturel-train", type=int, default=2000)
    e.add_argument("--n-naturel-val", type=int, default=300)
    e.add_argument("--n-synth-train", type=int, default=1500)
    e.add_argument("--n-synth-val", type=int, default=300)
    e.add_argument("--checkpoint", action="append", default=None,
                   help="nom=chemin (répétable ; défaut : les 3 checkpoints q28)")
    ev = sp.add_parser("eval", help="entraîne et évalue les probes sur les embeddings extraits")
    ev.add_argument("--device", default="cpu")
    ev.add_argument("--sans-mlp", action="store_true")
    ev.add_argument("--tirages-perm", type=int, default=20)
    ev.add_argument("--graine", type=int, default=0)
    ev.add_argument("--checkpoint", action="append", default=None)
    ev.add_argument("--tache", action="append", default=None)
    ev.add_argument("--json", default="reports/n2-plongement-probe.json")
    a = ap.parse_args()
    if a.cmd == "extraire":
        ckpts = [tuple(x.split("=", 1)) for x in a.checkpoint] if a.checkpoint else None
        meta = executer_extraction(a.device, lot=a.lot, checkpoints=ckpts,
                                   n_naturel_train=a.n_naturel_train,
                                   n_naturel_val=a.n_naturel_val,
                                   n_synth_train=a.n_synth_train,
                                   n_synth_val=a.n_synth_val, graine=a.graine)
        print(json.dumps({"textes": meta["textes"],
                          "decontamination": meta["decontamination"]},
                         ensure_ascii=False, indent=1))
    elif a.cmd == "eval":
        ckpts = [tuple(x.split("=", 1)) for x in a.checkpoint] if a.checkpoint else None
        t0 = time.time()
        res = executer_eval(a.device, mlp=not a.sans_mlp, tirages_perm=a.tirages_perm,
                            graine=a.graine, checkpoints=ckpts, taches_noms=a.tache)
        res["duree_eval_s"] = round(time.time() - t0, 1)
        chemin = pathlib.Path(a.json)
        if not chemin.is_absolute():
            chemin = RACINE / chemin
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(json.dumps(arrondir(res), ensure_ascii=False, indent=1) + "\n",
                          encoding="utf-8")
        print(f"écrit {chemin} en {res['duree_eval_s']} s")
        for tache, b in res["baseline_tfidf"].items():
            print(f"  TF-IDF {tache:24s} top1={b['top1']:.3f} MRR={b['mrr']:.3f}")
        for nom, par_cle in res["resultats"].items():
            for cle, bloc in par_cle.items():
                for tache, r in bloc["ridge"].items():
                    rr = r["resultat"]
                    print(f"  {nom:16s} {cle:16s} {tache:24s} ridge λ={r['lambda']:<7g} "
                          f"top1={rr['top1']:.3f} MRR={rr['mrr']:.3f}")
                for tache, r in bloc["mlp"].items():
                    rr = r["resultat"]
                    print(f"  {nom:16s} {cle:16s} {tache:24s} MLP          "
                          f"top1={rr['top1']:.3f} MRR={rr['mrr']:.3f}")


if __name__ == "__main__":
    main()
