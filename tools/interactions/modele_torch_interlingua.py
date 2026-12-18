#!/usr/bin/env python3
"""modele_torch_interlingua.py — T-1 : baseline PyTorch GPU/CPU pour C4 Interlingua.

Quatre blocs, mêmes corpus et contrôles que C4c (`modele_interlingua.py`), avec de petits
modèles **PyTorch** (MLP à une couche cachée ou linéaire), device auto `cuda` si disponible,
fallback CPU, graines déterministes :

1. **Encodeur sémantique** : sac de mots neutre (`formats.lire` -> features du corps) ->
   classe, 5 folds disjoints C3, 3 seeds, A/B contre Naïve Bayes (`sondes.sonde`) et numpy
   C4c (`modele_interlingua.EncodeurSemantique`). Mesuré aussi sur C3c bruité et C3d réel.
2. **Interpréteur d'action stratifié** : `exemples_actions_stratifies()` (84 ex. 28/28/28),
   capacité (3), action sémantique (9) et action canonique (12), A/B classique/numpy/torch.
3. **Politique d'interaction** : `traces_interaction(60)`, famille (5 classes) et acte final
   (3 classes), split temporel 40/20, A/B majoritaire/NB/numpy/torch, rejeu identique/altéré.
4. **Décodeur symbolique** : baseline `formats.rendre` (360/360 attendu), aucune prétention
   neuronale ; limite déclarée.

Contrôles négatifs : fuite=0, étiquettes permutées, corpus permuté, invariance 6 formats,
abstention/HORS_DOMAINE, PORT_NON_ENTRAINE, labels absents des features, déterminisme, JSON
strict sans NaN. Aucune écriture dans `reports/` hors CLI explicite `--mesure`.

Usage :
  python3 -m tools.interactions.modele_torch_interlingua --mesure reports/interlingua-torch.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import sys
import time
from typing import Any

import numpy as np
import torch
import torch.nn as nn

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import corpus_interlingua as C  # noqa: E402
from tools.interactions import corpus_reel_interlingua as CR  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modele_interlingua as M  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.sondes import sonde  # noqa: E402

CLASSES = tuple(M.CLASSES)
SEUIL_ABSTENTION = M.SEUIL_ABSTENTION
COUVERTURE_MIN = M.COUVERTURE_MIN
COUVERTURE_ACTION_MIN = M.COUVERTURE_ACTION_MIN
COUVERTURE_POLITIQUE_MIN = M.COUVERTURE_POLITIQUE_MIN
FAMILLES = tuple(C.FAMILLES)
HIDDEN_DEFAUT = 16
EPOCHS_DEFAUT = 40
LR_DEFAUT = 0.05
WEIGHT_DECAY_DEFAUT = 1e-4
PATIENCE_DEFAUT = 12


# --------------------------------------------------------------------------- device / graines

def resoudre_device(device: str | torch.device | None = None) -> torch.device:
    """Device auto : `cuda` si disponible, sinon `cpu` ; demande `cuda` indisponible -> cpu."""
    if device is None:
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    d = torch.device(str(device))
    if d.type == "cuda" and not torch.cuda.is_available():
        return torch.device("cpu")
    return d


def graine_tout(seed: int) -> None:
    """Fixe les graines Python/torch/CUDA pour un entraînement déterministe."""
    seed = int(seed)
    random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def _sync(device: torch.device) -> None:
    if device.type == "cuda" and torch.cuda.is_available():
        torch.cuda.synchronize()


def decrire_device(device: torch.device | str | None = None) -> dict:
    d = resoudre_device(device)
    info: dict[str, Any] = {
        "torch": torch.__version__,
        "torch_cuda": torch.version.cuda,
        "cuda_disponible": bool(torch.cuda.is_available()),
        "device": str(d),
        "gpu_utilise": d.type == "cuda",
        "gpu": None,
        "gpu_count": 0,
        "gpu_memoire_go": None,
    }
    if torch.cuda.is_available():
        info["gpu_count"] = torch.cuda.device_count()
        if d.type == "cuda":
            idx = d.index if d.index is not None else 0
            info["gpu"] = torch.cuda.get_device_name(idx)
            info["gpu_memoire_go"] = round(
                torch.cuda.get_device_properties(idx).total_memory / 1e9, 2)
    return info


# --------------------------------------------------------------------------- modèle torch

class ModeleTorch:
    """Petit classifieur PyTorch : MLP (1 couche cachée ReLU) ou linéaire, Adam pleine batch."""

    def __init__(self, n_classes: int = 0, seed: int = 0,
                 hidden: int = HIDDEN_DEFAUT, epochs: int = EPOCHS_DEFAUT,
                 lr: float = LR_DEFAUT, weight_decay: float = WEIGHT_DECAY_DEFAUT,
                 patience: int = PATIENCE_DEFAUT, architecture: str = "mlp",
                 device: str | torch.device | None = None) -> None:
        self.n_classes = int(n_classes)
        self.seed = int(seed)
        self.hidden = int(hidden)
        self.epochs = int(epochs)
        self.lr = float(lr)
        self.weight_decay = float(weight_decay)
        self.patience = int(patience)
        self.architecture = str(architecture)
        if self.architecture not in ("mlp", "linear"):
            raise ValueError(f"architecture inconnue : {self.architecture!r}")
        self.device = resoudre_device(device)
        self.vocab: list[str] = []
        self.classes: list[str] = []
        self.net: nn.Module | None = None
        self.entraine = False
        self.epochs_effectifs = 0
        self.n_params = 0

    def _exige(self) -> None:
        if not self.entraine or self.net is None:
            raise Refus("PORT_NON_ENTRAINE", "modèle torch non entraîné")

    def _mat(self, features: list[dict[str, int]]) -> torch.Tensor:
        idx = {w: i for i, w in enumerate(self.vocab)}
        X = torch.zeros((len(features), len(self.vocab)), dtype=torch.float32)
        for i, f in enumerate(features):
            for w, n in f.items():
                j = idx.get(w)
                if j is not None:
                    X[i, j] = float(n)
        normes = X.norm(dim=1, keepdim=True)
        X = X / torch.where(normes > 0, normes, torch.ones_like(normes))
        return X.to(self.device)

    def _construire(self, d: int) -> nn.Module:
        if self.architecture == "linear":
            return nn.Linear(d, self.n_classes).to(self.device)
        return nn.Sequential(
            nn.Linear(d, self.hidden),
            nn.ReLU(),
            nn.Linear(self.hidden, self.n_classes),
        ).to(self.device)

    def _sauver(self) -> dict[str, torch.Tensor]:
        assert self.net is not None
        return {k: v.detach().clone().cpu() for k, v in self.net.state_dict().items()}

    def fit(self, features: list[dict[str, int]], labels: list[str],
            dev_features: list[dict[str, int]] | None = None,
            dev_labels: list[str] | None = None) -> "ModeleTorch":
        if not features or len(features) != len(labels):
            raise Refus("ENTRAINEMENT_INVALIDE",
                        "features/labels vides ou de tailles différentes")
        self.classes = sorted(set(labels))
        self.n_classes = len(self.classes)
        self.vocab = sorted({w for f in features for w, n in f.items() if n})
        X = self._mat(features)
        y = torch.tensor([self.classes.index(y_) for y_ in labels],
                         dtype=torch.long, device=self.device)
        graine_tout(self.seed)
        self.net = self._construire(len(self.vocab))
        opt = torch.optim.Adam(self.net.parameters(), lr=self.lr,
                               weight_decay=self.weight_decay)
        perte_fn = nn.CrossEntropyLoss()
        Xd = yd = None
        if dev_features and dev_labels is not None and len(dev_features) == len(dev_labels):
            Xd = self._mat(dev_features)
            yd = torch.tensor([self.classes.index(y_) for y_ in dev_labels],
                              dtype=torch.long, device=self.device)
        meilleur: dict[str, torch.Tensor] | None = None
        meilleure_perte = float("inf")
        sans_amelioration = 0
        self.epochs_effectifs = 0
        for ep in range(1, self.epochs + 1):
            self.net.train()
            opt.zero_grad()
            logits = self.net(X)
            perte = perte_fn(logits, y)
            perte.backward()
            opt.step()
            self.epochs_effectifs = ep
            if Xd is not None and yd is not None:
                self.net.eval()
                with torch.no_grad():
                    pdev = float(perte_fn(self.net(Xd), yd).item())
                if pdev < meilleure_perte - 1e-6:
                    meilleure_perte = pdev
                    sans_amelioration = 0
                    meilleur = self._sauver()
                else:
                    sans_amelioration += 1
                    if sans_amelioration >= self.patience:
                        break
        if meilleur is not None:
            self.net.load_state_dict(
                {k: v.to(self.device) for k, v in meilleur.items()})
        self.net.eval()
        self.n_params = sum(p.numel() for p in self.net.parameters())
        self.entraine = True
        return self

    def proba(self, features: list[dict[str, int]]) -> np.ndarray:
        self._exige()
        X = self._mat(features)
        with torch.no_grad():
            p = torch.softmax(self.net(X), dim=1)
        return p.detach().cpu().numpy().astype(np.float64)

    def predict(self, features: list[dict[str, int]]) -> list[int]:
        return [int(i) for i in np.argmax(self.proba(features), axis=1)]

    def etat(self) -> dict:
        self._exige()
        h = hashlib.sha256()
        for k, v in self.net.state_dict().items():
            h.update(k.encode("utf-8"))
            h.update(np.ascontiguousarray(
                v.detach().cpu().numpy().astype(np.float32)).tobytes())
        return {
            "device": str(self.device),
            "architecture": self.architecture,
            "n_classes": self.n_classes,
            "n_params": self.n_params,
            "n_vocab": len(self.vocab),
            "epochs_effectifs": self.epochs_effectifs,
            "parametres_sha256": h.hexdigest(),
        }


def _couverture(features: dict[str, int], vocab: set[str]) -> float:
    total = sum(features.values())
    if total <= 0:
        return 0.0
    return sum(n for w, n in features.items() if w in vocab) / total


def _predire_abstention_torch(modele: ModeleTorch, classes: list[str],
                              features: dict[str, int], seuil: float,
                              couverture_min: float) -> dict:
    modele._exige()
    cov = _couverture(features, set(modele.vocab))
    if cov < couverture_min:
        raise Refus("HORS_DOMAINE",
                    f"couverture vocabulaire {cov:.3f} < {couverture_min:.3f}")
    p = modele.proba([features])[0]
    i = int(np.argmax(p))
    conf = float(p[i])
    if conf < seuil:
        raise Refus("HORS_DOMAINE",
                    f"confiance {conf:.3f} < seuil {seuil:.3f} (abstention)")
    return {"classe": classes[i], "confiance": round(conf, 4),
            "couverture": round(cov, 4)}


# --------------------------------------------------------------------------- 1. encodeur

class EncodeurSemantiqueTorch:
    def __init__(self, classes: tuple[str, ...] = CLASSES, seed: int = 0,
                 seuil_abstention: float = SEUIL_ABSTENTION,
                 couverture_min: float = COUVERTURE_MIN,
                 device: str | torch.device | None = None, **kwargs: Any) -> None:
        self.classes = list(classes)
        self.seuil_abstention = float(seuil_abstention)
        self.couverture_min = float(couverture_min)
        self.modele = ModeleTorch(len(self.classes), seed=seed, device=device, **kwargs)

    def fit(self, features: list[dict[str, int]], labels: list[str],
            dev_features: list[dict[str, int]] | None = None,
            dev_labels: list[str] | None = None) -> "EncodeurSemantiqueTorch":
        self.modele.fit(features, labels, dev_features, dev_labels)
        self.classes = list(self.modele.classes)
        return self

    def predire_features(self, features: dict[str, int]) -> dict:
        return _predire_abstention_torch(self.modele, self.classes, features,
                                         self.seuil_abstention, self.couverture_min)

    def encode(self, surface: str, format_id: str | None = None) -> dict:
        self.modele._exige()
        features = M.features_surface(surface, format_id)
        return self.predire_features(features)


# --------------------------------------------------------------------------- 2. décodeur

def projeter(objet: dict, format_id: str) -> dict:
    """Décodeur baseline symbolique (formats.rendre) — aucune prétention neuronale."""
    return M.projeter(objet, format_id)


def decoder(objet: dict, format_id: str) -> dict:
    return M.decoder(objet, format_id)


# --------------------------------------------------------------------------- 3. actions

class InterpreteurActionTorch:
    def __init__(self, classes: list[str] | None = None, seed: int = 0,
                 seuil_abstention: float = SEUIL_ABSTENTION,
                 couverture_min: float = COUVERTURE_ACTION_MIN,
                 cible: str = "capacite",
                 device: str | torch.device | None = None, **kwargs: Any) -> None:
        self.classes = list(classes or [])
        self.seuil_abstention = float(seuil_abstention)
        self.couverture_min = float(couverture_min)
        self.cible = str(cible)
        self.modele = ModeleTorch(len(self.classes), seed=seed, device=device, **kwargs)

    def fit(self, features: list[dict[str, int]], labels: list[str],
            dev_features: list[dict[str, int]] | None = None,
            dev_labels: list[str] | None = None) -> "InterpreteurActionTorch":
        self.modele.fit(features, labels, dev_features, dev_labels)
        self.classes = list(self.modele.classes)
        return self

    def interpreter(self, surface: str) -> dict:
        self.modele._exige()
        features = (M.features_action_neutres(surface)
                    if self.cible != "capacite" else M.features_action(surface))
        res = _predire_abstention_torch(self.modele, self.classes, features,
                                        self.seuil_abstention, self.couverture_min)
        cle = "action" if self.cible != "capacite" else "capacite"
        return {cle: res["classe"], "confiance": res["confiance"],
                "couverture": res["couverture"]}


# --------------------------------------------------------------------------- 4. politique

class PolitiqueInteractionTorch:
    def __init__(self, seed: int = 0, seuil_abstention: float = SEUIL_ABSTENTION,
                 couverture_min: float = COUVERTURE_POLITIQUE_MIN,
                 device: str | torch.device | None = None, **kwargs: Any) -> None:
        self.classes = list(FAMILLES)
        self.seuil_abstention = float(seuil_abstention)
        self.couverture_min = float(couverture_min)
        self.modele = ModeleTorch(len(self.classes), seed=seed, device=device, **kwargs)

    def fit(self, features: list[dict[str, int]], labels: list[str]) -> "PolitiqueInteractionTorch":
        self.modele.fit(features, labels)
        self.classes = list(self.modele.classes)
        return self

    def predire_acte(self, evenement: dict) -> dict:
        self.modele._exige()
        features = M.features_evenement(evenement)
        res = _predire_abstention_torch(self.modele, self.classes, features,
                                        self.seuil_abstention, self.couverture_min)
        return {"acte": res["classe"], "confiance": res["confiance"],
                "couverture": res["couverture"]}

    def predire_famille(self, evenement: dict) -> dict:
        r = self.predire_acte(evenement)
        return {"famille": r["acte"], "confiance": r["confiance"],
                "couverture": r["couverture"]}


# --------------------------------------------------------------------------- utils mesures

def _exactitude(attendus: list[str], predits: list[str]) -> float:
    if not attendus:
        return 0.0
    return round(sum(int(a == p) for a, p in zip(attendus, predits)) / len(attendus), 4)


def _moy(valeurs: list[float]) -> float:
    return round(sum(valeurs) / len(valeurs), 4) if valeurs else 0.0


def _majoritaire(y_train: list[str]) -> str:
    compte: dict[str, int] = {}
    for y in y_train:
        compte[y] = compte.get(y, 0) + 1
    return sorted(compte.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]


def _params_modele(modele: ModeleTorch) -> int:
    return int(modele.n_params)


# --------------------------------------------------------------------------- 1. encodeur C3

def _evaluer_encodeur_seed(seed: int, n: int = 60,
                           device: str | torch.device | None = None) -> dict:
    cs = C.corpus_semantique(n, seed)
    docs = cs["documents"]
    formats = list(cs["formats"])
    par_doc = {d["id"]: [M.features_surface(d["surfaces"][fid], fid) for fid in formats]
               for d in docs}
    train_acc, dev_acc, te_t, te_n, te_cl = [], [], [], [], []
    perm_acc, mel_acc = [], []
    invariance_ok = invariance_tot = 0
    fuite = 0
    determinisme = True
    n_params_max = 0

    def exemples(sel: list[dict]) -> tuple[list[dict[str, int]], list[str]]:
        feats, labs = [], []
        for d in sel:
            for f in par_doc[d["id"]]:
                feats.append(f)
                labs.append(d["classe"])
        return feats, labs

    for fold in range(C.NB_FOLDS):
        test = [d for d in docs if d["fold"] == fold]
        dev = [d for d in docs if d["fold"] == (fold + 1) % C.NB_FOLDS]
        train = [d for d in docs if d["fold"] not in (fold, (fold + 1) % C.NB_FOLDS)]
        fuite += len({d["id"] for d in train} & {d["id"] for d in test})
        fuite += len({d["id"] for d in train} & {d["id"] for d in dev})
        fuite += len({d["id"] for d in dev} & {d["id"] for d in test})
        f_tr, y_tr = exemples(train)
        f_dev, y_dev = exemples(dev)
        f_te, y_te = exemples(test)
        enc = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
        enc.fit(f_tr, y_tr, f_dev, y_dev)
        n_params_max = max(n_params_max, _params_modele(enc.modele))
        train_acc.append(_exactitude(
            y_tr, [enc.classes[i] for i in enc.modele.predict(f_tr)]))
        dev_acc.append(_exactitude(
            y_dev, [enc.classes[i] for i in enc.modele.predict(f_dev)]))
        te_t.append(_exactitude(
            y_te, [enc.classes[i] for i in enc.modele.predict(f_te)]))
        # baseline numpy C4c, mêmes features/split
        enc_np = M.EncodeurSemantique(seed=seed * 100003 + fold)
        enc_np.fit(f_tr, y_tr, f_dev, y_dev)
        te_n.append(_exactitude(
            y_te, [enc_np.classes[i] for i in enc_np.modele.predict(f_te)]))
        # baseline Naïve Bayes classique
        s_nb = sonde(list(zip(f_tr, y_tr)), list(zip(f_te, y_te)), lambda x: x)
        te_cl.append(s_nb["exactitude"])
        for d in test:
            preds = {enc.classes[enc.modele.predict([f])[0]] for f in par_doc[d["id"]]}
            invariance_tot += 1
            invariance_ok += int(len(preds) == 1)
        classes = sorted(CLASSES)
        tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
        enc_perm = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
        enc_perm.fit(f_tr, [tourne[y] for y in y_tr])
        perm_acc.append(_exactitude(
            y_te, [enc_perm.classes[i] for i in enc_perm.modele.predict(f_te)]))
        rng = random.Random(seed * 1009 + fold)
        y_mel = list(y_tr)
        rng.shuffle(y_mel)
        enc_mel = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
        enc_mel.fit(f_tr, y_mel)
        mel_acc.append(_exactitude(
            y_te, [enc_mel.classes[i] for i in enc_mel.modele.predict(f_te)]))
        if fold == 0:
            enc_bis = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
            enc_bis.fit(f_tr, y_tr, f_dev, y_dev)
            determinisme = bool(enc.modele.etat() == enc_bis.modele.etat()
                                and enc.modele.predict(f_te) == enc_bis.modele.predict(f_te))
    f_all, y_all = exemples(docs)
    enc_all = EncodeurSemantiqueTorch(seed=seed * 100003, device=device)
    enc_all.fit(f_all, y_all)
    confs, abstentions = [], 0
    for f in par_doc[docs[0]["id"]]:
        try:
            confs.append(enc_all.predire_features(f)["confiance"])
        except Refus as exc:
            if exc.code == "HORS_DOMAINE":
                abstentions += 1
            else:
                raise
    strict = EncodeurSemantiqueTorch(seed=0, seuil_abstention=1.01, device=device)
    strict.fit(f_all, y_all)
    try:
        strict.predire_features(f_all[0])
        seuil_ok = False
    except Refus as exc:
        seuil_ok = exc.code == "HORS_DOMAINE"
    refus = {}
    try:
        EncodeurSemantiqueTorch(device=device).encode(
            docs[0]["surfaces"]["markdown"], "markdown")
        refus["non_entraine"] = False
    except Refus as exc:
        refus["non_entraine"] = exc.code == "PORT_NON_ENTRAINE"
    for nom, surface, fid in (
            ("corrompue", "<document><titre>incomplet", "xml"),
            ("hors_domaine", "bonjour le monde ceci est un texte inconnu",
             "console-texte")):
        try:
            enc_all.encode(surface, fid)
            refus[nom] = False
        except Refus as exc:
            refus[nom] = exc.code == "HORS_DOMAINE"
    refus["labels_absents_features"] = all(
        not (set(f) & set(CLASSES)) for d in docs[:5] for f in par_doc[d["id"]])
    tt, tn, tc = _moy(te_t), _moy(te_n), _moy(te_cl)
    pm, mm = _moy(perm_acc), _moy(mel_acc)
    inv = round(invariance_ok / max(1, invariance_tot), 4)
    return {
        "seed": seed, "n_folds": C.NB_FOLDS,
        "train": _moy(train_acc), "dev": _moy(dev_acc),
        "torch_test": tt, "numpy_test": tn, "classique_test": tc,
        "delta_torch_moins_classique": round(tt - tc, 4),
        "delta_torch_moins_numpy": round(tt - tn, 4),
        "invariance": inv,
        "determinisme": bool(determinisme),
        "etiquettes_permutees": pm,
        "corpus_permute": mm,
        "chute_etiquettes_permutees": round(tt - pm, 4),
        "chute_corpus_permute": round(tt - mm, 4),
        "fuite": fuite,
        "confiance_moyenne": _moy(confs),
        "abstentions": abstentions,
        "seuil_abstention_ok": bool(seuil_ok),
        "n_params_max": n_params_max,
        "refus": refus,
        "controles": {
            "fuite_zero": fuite == 0,
            "invariance_6_formats": invariance_ok == invariance_tot and invariance_tot > 0,
            "determinisme": bool(determinisme),
            "torch_reussit": tt >= 0.85,
            "etiquettes_permutees_chutent": pm <= 0.6 and tt - pm >= 0.3,
            "corpus_permute_chute": mm <= 0.6 and tt - mm >= 0.3,
            "seuil_abstention": bool(seuil_ok),
            "refus": all(refus.values()),
        },
    }


def evaluer_encodeur(seeds: tuple[int, ...] = (0, 1, 2), n: int = 60,
                     device: str | torch.device | None = None, **kwargs: Any) -> dict:
    d = resoudre_device(device)
    t0 = time.perf_counter()
    par_seed = [_evaluer_encodeur_seed(s, n, device=d) for s in seeds]
    _sync(d)
    moy = lambda cle: _moy([p[cle] for p in par_seed])  # noqa: E731
    return {
        "source": "C3 corpus_semantique (60 docs × 6 formats, 5 folds disjoints)",
        "seeds": list(seeds), "n_docs": n, "n_formats": len(F.formats_ids()),
        "n_exemples_par_seed": n * 6,
        "device": str(d),
        "architecture": "torch MLP 1 couche cachée (hidden=16, ReLU) ; Adam pleine batch",
        "torch_test": moy("torch_test"), "numpy_test": moy("numpy_test"),
        "classique_test": moy("classique_test"),
        "delta_torch_moins_classique": moy("delta_torch_moins_classique"),
        "delta_torch_moins_numpy": moy("delta_torch_moins_numpy"),
        "train": moy("train"), "dev": moy("dev"),
        "invariance": moy("invariance"),
        "etiquettes_permutees": moy("etiquettes_permutees"),
        "corpus_permute": moy("corpus_permute"),
        "chute_etiquettes_permutees": moy("chute_etiquettes_permutees"),
        "chute_corpus_permute": moy("chute_corpus_permute"),
        "fuite": sum(p["fuite"] for p in par_seed),
        "confiance_moyenne": moy("confiance_moyenne"),
        "n_params_max": max(p["n_params_max"] for p in par_seed) if par_seed else 0,
        "par_seed": par_seed,
        "controles": {k: all(p["controles"][k] for p in par_seed)
                      for k in par_seed[0]["controles"]} if par_seed else {},
        "temps_s": round(time.perf_counter() - t0, 4),
    }


# --------------------------------------------------------------------------- 1b. encodeur bruité

def _evaluer_encodeur_bruite_seed(seed: int, n: int = 60,
                                  device: str | torch.device | None = None) -> dict:
    cs = C.corpus_semantique(n, seed)
    cb = C.corpus_semantique_bruite(n, seed)
    docs = cs["documents"]
    variantes = cb["variantes"]
    formats = list(F.formats_ids())
    classe_par_id = {d["id"]: d["classe"] for d in docs}
    par_doc = {d["id"]: [M.features_surface(d["surfaces"][fid], fid) for fid in formats]
               for d in docs}
    par_var = {v["doc_id"]: [M.features_surface(v["surfaces"][fid], fid)
                             for fid in formats] for v in variantes}

    def ex(sel: list[dict], cle: str, index: dict) -> tuple[list[dict[str, int]], list[str]]:
        feats, labs = [], []
        for x in sel:
            for f in index[x[cle]]:
                feats.append(f)
                labs.append(x["classe"])
        return feats, labs

    t_c, t_b, n_c, n_b, c_c, c_b, perm_acc = [], [], [], [], [], [], []
    fuite = 0
    determinisme = True
    labels_absents = True
    n_params_max = 0
    for fold in range(C.NB_FOLDS):
        train = [d for d in docs if d["fold"] != fold]
        test = [d for d in docs if d["fold"] == fold]
        test_b = [v for v in variantes if v["fold"] == fold]
        fuite += len({d["id"] for d in train} & {v["doc_id"] for v in test_b})
        f_tr, y_tr = ex(train, "id", par_doc)
        f_te_c, y_te_c = ex(test, "id", par_doc)
        f_te_b, y_te_b = ex(test_b, "doc_id", par_var)
        labels_absents = labels_absents and all(
            not (set(f) & (set(CLASSES) | M._CLES_FEATURES_INTERDITES))
            for f in f_tr + f_te_c + f_te_b)
        enc = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
        enc.fit(f_tr, y_tr)
        n_params_max = max(n_params_max, _params_modele(enc.modele))
        t_c.append(_exactitude(
            y_te_c, [enc.classes[i] for i in enc.modele.predict(f_te_c)]))
        t_b.append(_exactitude(
            y_te_b, [enc.classes[i] for i in enc.modele.predict(f_te_b)]))
        enc_np = M.EncodeurSemantique(classes=tuple(sorted(CLASSES)),
                                      seed=seed * 100003 + fold)
        enc_np.fit(f_tr, y_tr)
        n_c.append(_exactitude(
            y_te_c, [enc_np.classes[i] for i in enc_np.modele.predict(f_te_c)]))
        n_b.append(_exactitude(
            y_te_b, [enc_np.classes[i] for i in enc_np.modele.predict(f_te_b)]))
        c_c.append(sonde(list(zip(f_tr, y_tr)), list(zip(f_te_c, y_te_c)),
                         lambda x: x)["exactitude"])
        c_b.append(sonde(list(zip(f_tr, y_tr)), list(zip(f_te_b, y_te_b)),
                         lambda x: x)["exactitude"])
        classes = sorted(CLASSES)
        tourne = {classes[i]: classes[(i + 1) % len(classes)]
                  for i in range(len(classes))}
        enc_perm = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
        enc_perm.fit(f_tr, [tourne[y] for y in y_tr])
        perm_acc.append(_exactitude(
            y_te_b, [enc_perm.classes[i] for i in enc_perm.modele.predict(f_te_b)]))
        if fold == 0:
            enc_bis = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
            enc_bis.fit(f_tr, y_tr)
            determinisme = bool(enc.modele.etat() == enc_bis.modele.etat()
                                and enc.modele.predict(f_te_b)
                                == enc_bis.modele.predict(f_te_b))
    propriete, bruite = _moy(t_c), _moy(t_b)
    nb_prop, nb_bruit = _moy(c_c), _moy(c_b)
    numpy_prop, numpy_bruit = _moy(n_c), _moy(n_b)
    perm = _moy(perm_acc)
    gold_conserve = all(v["classe"] == classe_par_id[v["doc_id"]] for v in variantes)
    non_entraine = False
    try:
        EncodeurSemantiqueTorch(device=device).encode(
            docs[0]["surfaces"]["markdown"], "markdown")
    except Refus as exc:
        non_entraine = exc.code == "PORT_NON_ENTRAINE"
    hors_domaine = False
    try:
        EncodeurSemantiqueTorch(seed=seed, device=device).fit(f_tr, y_tr).encode(
            "bonjour le monde ceci est un texte inconnu", "console-texte")
    except Refus as exc:
        hors_domaine = exc.code == "HORS_DOMAINE"
    return {
        "seed": seed, "n_folds": C.NB_FOLDS,
        "torch_propre_test": propriete, "torch_bruite_test": bruite,
        "chute_bruite": round(propriete - bruite, 4),
        "robustesse": round(bruite / propriete, 4) if propriete > 0 else 0.0,
        "numpy_propre_test": numpy_prop, "numpy_bruite_test": numpy_bruit,
        "nb_propre_test": nb_prop, "nb_bruite_test": nb_bruit,
        "delta_torch_moins_classique_bruite": round(bruite - nb_bruit, 4),
        "delta_torch_moins_numpy_bruite": round(bruite - numpy_bruit, 4),
        "etiquettes_permutees": perm,
        "chute_etiquettes_permutees": round(bruite - perm, 4),
        "fuite": fuite, "gold_conserve": bool(gold_conserve),
        "determinisme": bool(determinisme),
        "labels_absents_features": bool(labels_absents),
        "n_params_max": n_params_max,
        "refus": {"non_entraine": non_entraine, "hors_domaine": hors_domaine},
        "controles": {
            "fuite_zero": fuite == 0,
            "gold_conserve": bool(gold_conserve),
            "torch_propre_reussit": propriete >= 0.85,
            "torch_bruite_reussit": bruite >= 0.85,
            "robustesse_elevee": round(propriete - bruite, 4) <= 0.15,
            "etiquettes_permutees_chutent": perm <= 0.6 and bruite - perm >= 0.3,
            "determinisme": bool(determinisme),
            "labels_absents_features": bool(labels_absents),
            "refus": non_entraine and hors_domaine,
        },
    }


def evaluer_encodeur_bruite(seeds: tuple[int, ...] = (0, 1, 2), n: int = 60,
                            device: str | torch.device | None = None, **kwargs: Any) -> dict:
    d = resoudre_device(device)
    t0 = time.perf_counter()
    par_seed = [_evaluer_encodeur_bruite_seed(s, n, device=d) for s in seeds]
    _sync(d)
    moy = lambda cle: _moy([p[cle] for p in par_seed])  # noqa: E731
    return {
        "source": "C3c corpus_semantique_bruite (variantes bruitées, gold conservé)",
        "seeds": list(seeds), "n_docs": n, "n_formats": 6,
        "n_exemples_par_seed": n * 6,
        "device": str(d),
        "torch_propre_test": moy("torch_propre_test"),
        "torch_bruite_test": moy("torch_bruite_test"),
        "chute_bruite": moy("chute_bruite"), "robustesse": moy("robustesse"),
        "numpy_propre_test": moy("numpy_propre_test"),
        "numpy_bruite_test": moy("numpy_bruite_test"),
        "nb_propre_test": moy("nb_propre_test"), "nb_bruite_test": moy("nb_bruite_test"),
        "delta_torch_moins_classique_bruite": moy("delta_torch_moins_classique_bruite"),
        "delta_torch_moins_numpy_bruite": moy("delta_torch_moins_numpy_bruite"),
        "etiquettes_permutees": moy("etiquettes_permutees"),
        "chute_etiquettes_permutees": moy("chute_etiquettes_permutees"),
        "fuite": sum(p["fuite"] for p in par_seed),
        "gold_conserve": all(p["gold_conserve"] for p in par_seed),
        "n_params_max": max(p["n_params_max"] for p in par_seed) if par_seed else 0,
        "par_seed": par_seed,
        "controles": {k: all(p["controles"][k] for p in par_seed)
                      for k in par_seed[0]["controles"]} if par_seed else {},
        "temps_s": round(time.perf_counter() - t0, 4),
    }


# --------------------------------------------------------------------------- 1c. encodeur C3d réel

def _evaluer_encodeur_reel_seed(seed: int, n: int = 90,
                                device: str | torch.device | None = None) -> dict:
    cr = CR.corpus_reel(n, seed)
    docs = cr["documents"]
    formats = list(cr["formats"])
    par_doc = {d["id"]: [M.features_surface(d["surfaces"][fid], fid) for fid in formats]
               for d in docs}
    par_bruit = {d["id"]: [M.features_surface(d["surfaces_bruitees"][fid], fid)
                           for fid in formats] for d in docs}
    t_c, t_b, n_c, n_b, c_c, c_b, perm_acc = [], [], [], [], [], [], []
    invariance_ok = invariance_tot = 0
    fuite_ids = fuite_surfaces = 0
    determinisme = True
    n_params_max = 0
    classes = sorted(CR.CLASSES)
    tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
    for fold in range(CR.NB_FOLDS):
        train = [d for d in docs if d["fold"] != fold]
        test = [d for d in docs if d["fold"] == fold]
        fuite_ids += len({d["id"] for d in train} & {d["id"] for d in test})
        fuite_surfaces += len(
            {s for d in train for s in d["surfaces"].values()}
            & {s for d in test for s in d["surfaces"].values()})
        f_tr = [f for d in train for f in par_doc[d["id"]]]
        y_tr = [d["classe"] for d in train for _ in par_doc[d["id"]]]
        f_te_c = [f for d in test for f in par_doc[d["id"]]]
        y_te_c = [d["classe"] for d in test for _ in par_doc[d["id"]]]
        f_te_b = [f for d in test for f in par_bruit[d["id"]]]
        y_te_b = [d["classe"] for d in test for _ in par_bruit[d["id"]]]
        enc = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
        enc.fit(f_tr, y_tr)
        n_params_max = max(n_params_max, _params_modele(enc.modele))
        t_c.append(_exactitude(
            y_te_c, [enc.classes[i] for i in enc.modele.predict(f_te_c)]))
        t_b.append(_exactitude(
            y_te_b, [enc.classes[i] for i in enc.modele.predict(f_te_b)]))
        enc_np = M.EncodeurSemantique(classes=tuple(sorted(CR.CLASSES)),
                                      seed=seed * 100003 + fold)
        enc_np.fit(f_tr, y_tr)
        n_c.append(_exactitude(
            y_te_c, [enc_np.classes[i] for i in enc_np.modele.predict(f_te_c)]))
        n_b.append(_exactitude(
            y_te_b, [enc_np.classes[i] for i in enc_np.modele.predict(f_te_b)]))
        c_c.append(sonde(list(zip(f_tr, y_tr)), list(zip(f_te_c, y_te_c)),
                         lambda x: x)["exactitude"])
        c_b.append(sonde(list(zip(f_tr, y_tr)), list(zip(f_te_b, y_te_b)),
                         lambda x: x)["exactitude"])
        for d in test:
            preds = {enc.classes[enc.modele.predict([f])[0]] for f in par_doc[d["id"]]}
            invariance_tot += 1
            invariance_ok += int(len(preds) == 1)
        enc_perm = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
        enc_perm.fit(f_tr, [tourne[y] for y in y_tr])
        perm_acc.append(_exactitude(
            y_te_b, [enc_perm.classes[i] for i in enc_perm.modele.predict(f_te_b)]))
        if fold == 0:
            enc_bis = EncodeurSemantiqueTorch(seed=seed * 100003 + fold, device=device)
            enc_bis.fit(f_tr, y_tr)
            determinisme = bool(enc.modele.etat() == enc_bis.modele.etat()
                                and enc.modele.predict(f_te_b)
                                == enc_bis.modele.predict(f_te_b))
    tmp = _moy(t_c)
    tbru = _moy(t_b)
    perm = _moy(perm_acc)
    return {
        "seed": seed, "n_folds": CR.NB_FOLDS, "n_docs": cr["n_docs"],
        "torch_propre_test": tmp, "torch_bruite_test": tbru,
        "chute_bruite": round(tmp - tbru, 4),
        "numpy_propre_test": _moy(n_c), "numpy_bruite_test": _moy(n_b),
        "nb_propre_test": _moy(c_c), "nb_bruite_test": _moy(c_b),
        "delta_torch_moins_classique_propre": round(tmp - _moy(c_c), 4),
        "delta_torch_moins_numpy_propre": round(tmp - _moy(n_c), 4),
        "delta_torch_moins_classique_bruite": round(tbru - _moy(c_b), 4),
        "delta_torch_moins_numpy_bruite": round(tbru - _moy(n_b), 4),
        "invariance": round(invariance_ok / max(1, invariance_tot), 4),
        "etiquettes_permutees": perm,
        "chute_etiquettes_permutees": round(tbru - perm, 4),
        "fuite": fuite_ids + fuite_surfaces, "fuite_ids": fuite_ids,
        "fuite_surfaces": fuite_surfaces,
        "determinisme": bool(determinisme),
        "n_params_max": n_params_max,
        "controles": {
            "fuite_zero": fuite_ids == 0 and fuite_surfaces == 0,
            "invariance_6_formats": invariance_ok == invariance_tot and invariance_tot > 0,
            "torch_reussit": tmp >= 0.70 and tbru >= 0.70,
            "etiquettes_permutees_chutent": perm <= 0.6 and tbru - perm >= 0.2,
            "determinisme": bool(determinisme),
        },
    }


def evaluer_encodeur_reel(seeds: tuple[int, ...] = (0, 1, 2), n: int = 90,
                          device: str | torch.device | None = None) -> dict:
    d = resoudre_device(device)
    t0 = time.perf_counter()
    try:
        par_seed = [_evaluer_encodeur_reel_seed(s, n, device=d) for s in seeds]
    except CR.SourcesIndisponibles as exc:
        return {
            "source": "C3d corpus_reel (sources locales indisponibles)",
            "disponible": False, "raison": str(exc),
            "seeds": list(seeds), "device": str(d),
            "par_seed": [], "controles": {},
            "temps_s": round(time.perf_counter() - t0, 4),
        }
    _sync(d)
    moy = lambda cle: _moy([p[cle] for p in par_seed])  # noqa: E731
    return {
        "source": "C3d corpus_reel (90 docs × 6 formats, 3 folds, sources réelles locales)",
        "disponible": True,
        "seeds": list(seeds), "n_docs": n, "n_formats": 6,
        "n_exemples_par_seed": n * 6,
        "device": str(d),
        "torch_propre_test": moy("torch_propre_test"),
        "torch_bruite_test": moy("torch_bruite_test"),
        "chute_bruite": moy("chute_bruite"),
        "numpy_propre_test": moy("numpy_propre_test"),
        "numpy_bruite_test": moy("numpy_bruite_test"),
        "nb_propre_test": moy("nb_propre_test"),
        "nb_bruite_test": moy("nb_bruite_test"),
        "delta_torch_moins_classique_propre": moy("delta_torch_moins_classique_propre"),
        "delta_torch_moins_numpy_propre": moy("delta_torch_moins_numpy_propre"),
        "delta_torch_moins_classique_bruite": moy("delta_torch_moins_classique_bruite"),
        "delta_torch_moins_numpy_bruite": moy("delta_torch_moins_numpy_bruite"),
        "invariance": moy("invariance"),
        "etiquettes_permutees": moy("etiquettes_permutees"),
        "chute_etiquettes_permutees": moy("chute_etiquettes_permutees"),
        "fuite": sum(p["fuite"] for p in par_seed),
        "n_params_max": max(p["n_params_max"] for p in par_seed) if par_seed else 0,
        "par_seed": par_seed,
        "controles": {k: all(p["controles"][k] for p in par_seed)
                      for k in par_seed[0]["controles"]} if par_seed else {},
        "temps_s": round(time.perf_counter() - t0, 4),
    }


# --------------------------------------------------------------------------- 2. interpréteur stratifié

def evaluer_interpreteur_stratifie(seeds: tuple[int, ...] = (0, 1, 2),
                                   device: str | torch.device | None = None,
                                   **kwargs: Any) -> dict:
    d = resoudre_device(device)
    t0 = time.perf_counter()
    eas = C.exemples_actions_stratifies()
    ex = eas["exemples"]
    tr = [e for e in ex if e["split"] == "train"]
    dev = [e for e in ex if e["split"] == "dev"]
    te = [e for e in ex if e["split"] == "test"]
    ids = {s: {e["id"] for e in ex if e["split"] == s} for s in C.SPLITS_ACTIONS}
    cles = {s: {(e["surface"], e["format"]) for e in ex if e["split"] == s}
            for s in C.SPLITS_ACTIONS}
    fuite = (sum(len(ids[a] & ids[b])
                 for i, a in enumerate(C.SPLITS_ACTIONS)
                 for b in C.SPLITS_ACTIONS[i + 1:])
             + sum(len(cles[a] & cles[b])
                   for i, a in enumerate(C.SPLITS_ACTIONS)
                   for b in C.SPLITS_ACTIONS[i + 1:]))
    f_tr = [M.features_action_neutres(e["surface"]) for e in tr]
    f_dev = [M.features_action_neutres(e["surface"]) for e in dev]
    f_te = [M.features_action_neutres(e["surface"]) for e in te]
    labels_absents = all(
        not (set(f) & (M._CLES_METADONNEES_INTERDITES | M._CLES_FEATURES_INTERDITES))
        for f in f_tr + f_dev + f_te)
    cibles_fn = {
        "capacite": lambda e: e["capacite"],
        "action_semantique": lambda e: M._label_action_semantique(e["action"]),
        "action_12": lambda e: str(e["index_action"]),
    }
    classique_cap, classique_act = [], []
    for e in te:
        r = A.interpreter(e["surface"], e["format"])
        if not r["ok"]:
            classique_cap.append("__refus__")
            classique_act.append("__refus__")
        else:
            classique_cap.append(r["capacite"])
            classique_act.append(M._label_action_semantique(r["corps"]))
    y_te_cap = [cibles_fn["capacite"](e) for e in te]
    y_te_act = [cibles_fn["action_semantique"](e) for e in te]
    classiques = {
        "capacite": _exactitude(y_te_cap, classique_cap),
        "action_semantique": _exactitude(y_te_act, classique_act),
        "action_12": None,
    }
    resultats: dict[str, dict] = {}
    n_params_max = 0
    for cible, fn in cibles_fn.items():
        y_tr = [fn(e) for e in tr]
        y_dev = [fn(e) for e in dev]
        y_te = [fn(e) for e in te]
        cible_modele = "capacite" if cible == "capacite" else "action"
        classes_ref = sorted(set(y_tr))
        tourne = {classes_ref[i]: classes_ref[(i + 1) % len(classes_ref)]
                  for i in range(len(classes_ref))}
        par_seed = []
        for seed in seeds:
            it = InterpreteurActionTorch(seed=seed, cible=cible_modele, device=d)
            it.fit(f_tr, y_tr, f_dev, y_dev)
            n_params_max = max(n_params_max, _params_modele(it.modele))
            preds = [it.classes[i] for i in it.modele.predict(f_te)]
            acc = _exactitude(y_te, preds)
            refuses, confs = 0, []
            for e in te:
                try:
                    confs.append(it.interpreter(e["surface"])["confiance"])
                except Refus as exc:
                    if exc.code != "HORS_DOMAINE":
                        raise
                    refuses += 1
            it_np = M.InterpreteurAction(seed=seed, cible=cible_modele)
            it_np.fit(f_tr, y_tr, f_dev, y_dev)
            acc_np = _exactitude(
                y_te, [it_np.classes[i] for i in it_np.modele.predict(f_te)])
            it_perm = InterpreteurActionTorch(seed=seed, cible=cible_modele, device=d)
            it_perm.fit(f_tr, [tourne[y] for y in y_tr])
            perm = _exactitude(
                y_te, [it_perm.classes[i] for i in it_perm.modele.predict(f_te)])
            refus = {}
            try:
                it.interpreter("voler case:0")
                refus["action_inconnue"] = False
            except Refus as exc:
                refus["action_inconnue"] = exc.code == "HORS_DOMAINE"
            try:
                InterpreteurActionTorch(cible=cible_modele, device=d).interpreter(
                    te[0]["surface"])
                refus["non_entraine"] = False
            except Refus as exc:
                refus["non_entraine"] = exc.code == "PORT_NON_ENTRAINE"
            strict = InterpreteurActionTorch(
                seed=seed, cible=cible_modele, seuil_abstention=1.01, device=d)
            strict.fit(f_tr, y_tr)
            try:
                strict.interpreter(te[0]["surface"])
                refus["seuil_abstention"] = False
            except Refus as exc:
                refus["seuil_abstention"] = exc.code == "HORS_DOMAINE"
            par_seed.append({
                "seed": seed, "torch_test": acc, "numpy_test": acc_np,
                "refus_test": refuses,
                "confiance_moyenne": _moy(confs),
                "etiquettes_permutees": perm,
                "chute_etiquettes_permutees": round(acc - perm, 4),
                "refus": refus,
                "controles": {"refus": all(refus.values())},
            })
        torch_acc = _moy([p["torch_test"] for p in par_seed])
        numpy_acc = _moy([p["numpy_test"] for p in par_seed])
        perm_moy = _moy([p["etiquettes_permutees"] for p in par_seed])
        clas = classiques[cible]
        ctrl = {
            "refus": all(p["controles"]["refus"] for p in par_seed),
            "labels_absents_features": bool(labels_absents),
            "etiquettes_permutees_chutent": (
                perm_moy <= 0.6 and round(torch_acc - perm_moy, 4) >= 0.3),
        }
        if clas is not None:
            ctrl["classique_reussit"] = clas >= 0.9
        resultats[cible] = {
            "n_classes": len(set(y_tr)),
            "torch_test": torch_acc,
            "numpy_test": numpy_acc,
            "classique_test": clas,
            "delta_torch_moins_classique": (
                round(torch_acc - clas, 4) if clas is not None else None),
            "delta_torch_moins_numpy": round(torch_acc - numpy_acc, 4),
            "refus_test_moyen": round(
                sum(p["refus_test"] for p in par_seed) / max(1, len(par_seed)), 2),
            "etiquettes_permutees": perm_moy,
            "chute_etiquettes_permutees": round(torch_acc - perm_moy, 4),
            "seeds": list(seeds), "par_seed": par_seed,
            "controles": ctrl,
        }
    resultats["action_12"]["note"] = (
        "12 actions canoniques mais 9 labels sémantiques distincts : la règle classique "
        "ne peut pas produire l'index canonique, seul numpy/torch sont mesurés sur 12 classes")
    controles_globaux = {
        "fuite_zero": fuite == 0,
        "disjoints": eas["disjoints"] and fuite == 0,
        "toutes_actions_vues": (
            set(eas["splits"]["train"]) == set(range(eas["n_actions"]))
            and set(eas["splits"]["dev"]) == set(range(eas["n_actions"]))
            and set(eas["splits"]["test"]) == set(range(eas["n_actions"]))),
        "labels_absents_features": bool(labels_absents),
        "refus": all(resultats[c]["controles"]["refus"]
                     for c in ("capacite", "action_semantique", "action_12")),
        "etiquettes_permutees_chutent": all(
            resultats[c]["controles"]["etiquettes_permutees_chutent"]
            for c in ("capacite", "action_semantique", "action_12")),
        "classique_reussit": all(
            resultats[c]["controles"].get("classique_reussit", True)
            for c in ("capacite", "action_semantique")),
        "torch_capacite_reussit": resultats["capacite"]["torch_test"] >= 0.85,
    }
    _sync(d)
    return {
        "source": "C3c exemples_actions_stratifies (84 exemples, 28/28/28, 12 actions vues)",
        "n_actions_canoniques": eas["n_actions"],
        "n_exemples": eas["n_exemples"],
        "n_train": len(tr), "n_dev": len(dev), "n_test": len(te),
        "splits": eas["splits"], "split_disjoint_par_action": False,
        "fuite": fuite,
        "device": str(d),
        "n_params_max": n_params_max,
        "capacite": resultats["capacite"],
        "action_semantique": resultats["action_semantique"],
        "action_12": resultats["action_12"],
        "cibles": resultats,
        "controles": controles_globaux,
        "temps_s": round(time.perf_counter() - t0, 4),
    }


# --------------------------------------------------------------------------- 3. politique

def evaluer_politique(seeds: tuple[int, ...] = (0, 1, 2), n_traces: int = 60,
                      device: str | torch.device | None = None,
                      **kwargs: Any) -> dict:
    d = resoudre_device(device)
    t0 = time.perf_counter()
    ti = C.traces_interaction(n_traces)
    traces = ti["traces"]
    coupure = int(len(traces) * 2 / 3)
    train, test = traces[:coupure], traces[coupure:]
    f_tr = [M.features_evenement(t["evenements"][0]) for t in train]
    y_tr = [t["famille"] for t in train]
    f_te = [M.features_evenement(t["evenements"][0]) for t in test]
    y_te = [t["famille"] for t in test]
    ids_tr, ids_te = {t["id"] for t in train}, {t["id"] for t in test}
    compte_fam: dict[str, int] = {}
    for t in traces:
        compte_fam[t["famille"]] = compte_fam.get(t["famille"], 0) + 1
    compte_fam_test: dict[str, int] = {}
    for t in test:
        compte_fam_test[t["famille"]] = compte_fam_test.get(t["famille"], 0) + 1
    famille_equilibree = (max(compte_fam.values()) - min(compte_fam.values()) <= 1
                          and max(compte_fam_test.values())
                          - min(compte_fam_test.values()) <= 1)
    majorite = _majoritaire(y_tr)
    maj_acc = _exactitude(y_te, [majorite] * len(y_te))
    nb = sonde(list(zip(f_tr, y_tr)), list(zip(f_te, y_te)), lambda x: x)
    classes_ref = sorted(set(y_tr))
    tourne = {classes_ref[i]: classes_ref[(i + 1) % len(classes_ref)]
              for i in range(len(classes_ref))}
    par_seed = []
    n_params_max = 0
    for seed in seeds:
        pol = PolitiqueInteractionTorch(seed=seed, device=d)
        pol.fit(f_tr, y_tr)
        n_params_max = max(n_params_max, _params_modele(pol.modele))
        preds, refuses, confs = [], 0, []
        for t in test:
            try:
                r = pol.predire_famille(t["evenements"][0])
                preds.append(r["famille"])
                confs.append(r["confiance"])
            except Refus as exc:
                if exc.code != "HORS_DOMAINE":
                    raise
                refuses += 1
                preds.append("__refus__")
        pol_np = M.PolitiqueInteraction(seed=seed)
        pol_np.fit(f_tr, y_tr)
        np_acc = _exactitude(y_te, [pol_np.classes[i]
                                    for i in pol_np.modele.predict(f_te)])
        refus = {}
        try:
            pol.predire_acte({"type": "demande", "surface": "xyzzy plugh quux"})
            refus["hors_domaine"] = False
        except Refus as exc:
            refus["hors_domaine"] = exc.code == "HORS_DOMAINE"
        try:
            PolitiqueInteractionTorch(device=d).predire_acte(test[0]["evenements"][0])
            refus["non_entraine"] = False
        except Refus as exc:
            refus["non_entraine"] = exc.code == "PORT_NON_ENTRAINE"
        strict = PolitiqueInteractionTorch(
            seed=seed, seuil_abstention=1.01, device=d)
        strict.fit(f_tr, y_tr)
        try:
            strict.predire_acte(test[0]["evenements"][0])
            refus["seuil_abstention"] = False
        except Refus as exc:
            refus["seuil_abstention"] = exc.code == "HORS_DOMAINE"
        pol_perm = PolitiqueInteractionTorch(seed=seed, device=d)
        pol_perm.fit(f_tr, [tourne[y] for y in y_tr])
        perm_acc = _exactitude(y_te, [pol_perm.classes[i]
                                      for i in pol_perm.modele.predict(f_te)])
        par_seed.append({
            "seed": seed, "torch_test": _exactitude(y_te, preds),
            "numpy_test": np_acc, "refus_test": refuses,
            "confiance_moyenne": _moy(confs),
            "etiquettes_permutees": perm_acc, "refus": refus,
            "controles": {"refus": all(refus.values())},
        })
    torch_acc = _moy([p["torch_test"] for p in par_seed])
    numpy_acc = _moy([p["numpy_test"] for p in par_seed])
    perm_moy = _moy([p["etiquettes_permutees"] for p in par_seed])
    # Cible secondaire : acte final (dernier acte de la trace, 3 classes)
    y_act_tr = [t["actes"][-1] for t in train]
    y_act_te = [t["actes"][-1] for t in test]
    maj_act = _majoritaire(y_act_tr)
    maj_act_acc = _exactitude(y_act_te, [maj_act] * len(y_act_te))
    nb_act = sonde(list(zip(f_tr, y_act_tr)), list(zip(f_te, y_act_te)), lambda x: x)
    classes_act = sorted(set(y_act_tr))
    tourne_act = {classes_act[i]: classes_act[(i + 1) % len(classes_act)]
                  for i in range(len(classes_act))}
    par_seed_act = []
    for seed in seeds:
        pol_act = PolitiqueInteractionTorch(seed=seed, device=d)
        pol_act.fit(f_tr, y_act_tr)
        n_params_max = max(n_params_max, _params_modele(pol_act.modele))
        acc_act = _exactitude(
            y_act_te, [pol_act.classes[i] for i in pol_act.modele.predict(f_te)])
        pol_np = M.PolitiqueInteraction(seed=seed)
        pol_np.fit(f_tr, y_act_tr)
        acc_np = _exactitude(
            y_act_te, [pol_np.classes[i] for i in pol_np.modele.predict(f_te)])
        pol_perm = PolitiqueInteractionTorch(seed=seed, device=d)
        pol_perm.fit(f_tr, [tourne_act[y] for y in y_act_tr])
        perm_act = _exactitude(
            y_act_te, [pol_perm.classes[i] for i in pol_perm.modele.predict(f_te)])
        par_seed_act.append({
            "seed": seed, "torch_test": acc_act, "numpy_test": acc_np,
            "etiquettes_permutees": perm_act,
            "chute_etiquettes_permutees": round(acc_act - perm_act, 4),
        })
    torch_act = _moy([p["torch_test"] for p in par_seed_act])
    numpy_act = _moy([p["numpy_test"] for p in par_seed_act])
    perm_act_moy = _moy([p["etiquettes_permutees"] for p in par_seed_act])
    _sync(d)
    return {
        "n_traces": n_traces, "n_train": len(train), "n_test": len(test),
        "coupure_temporelle": coupure,
        "cible": "famille (5 classes équilibrées) ; acte_final (3 classes) en secondaire",
        "n_familles": len(compte_fam), "n_actes": len(ti["actes"]),
        "actes_couverts": ti["actes_couverts"],
        "tailles_par_famille": compte_fam,
        "tailles_par_famille_test": compte_fam_test,
        "tailles_par_acte": ti["tailles"]["par_acte"],
        "device": str(d), "n_params_max": n_params_max,
        "majorite": majorite, "majoritaire_test": maj_acc,
        "classique_test": nb["exactitude"],
        "torch_test": torch_acc, "numpy_test": numpy_acc,
        "delta_torch_moins_classique": round(torch_acc - nb["exactitude"], 4),
        "delta_torch_moins_numpy": round(torch_acc - numpy_acc, 4),
        "delta_torch_moins_majoritaire": round(torch_acc - maj_acc, 4),
        "etiquettes_permutees": perm_moy,
        "chute_etiquettes_permutees": round(torch_acc - perm_moy, 4),
        "acte_final": {
            "n_classes": len(set(y_act_tr)),
            "majoritaire_test": maj_act_acc,
            "classique_test": nb_act["exactitude"],
            "numpy_test": numpy_act,
            "torch_test": torch_act,
            "delta_torch_moins_classique": round(torch_act - nb_act["exactitude"], 4),
            "delta_torch_moins_numpy": round(torch_act - numpy_act, 4),
            "delta_torch_moins_majoritaire": round(torch_act - maj_act_acc, 4),
            "etiquettes_permutees": perm_act_moy,
            "chute_etiquettes_permutees": round(torch_act - perm_act_moy, 4),
            "seeds": list(seeds), "par_seed": par_seed_act,
        },
        "rejeu_identique": ti["rejeu_identique"],
        "rejeu_altere_different": ti["rejeu_altere_different"],
        "rejeu": {"identique": ti["rejeu_identique"],
                  "altere_different": ti["rejeu_altere_different"]},
        "seeds": list(seeds), "par_seed": par_seed,
        "controles": {
            "temporel_disjoint": len(ids_tr & ids_te) == 0,
            "familles_equilibrees": bool(famille_equilibree),
            "actes_6_couverts": set(ti["actes_couverts"]) == set(C.ACTES_TRACE),
            "rejeu_identique": ti["rejeu_identique"],
            "rejeu_altere_different": ti["rejeu_altere_different"],
            "etiquettes_permutees_chutent": (
                perm_moy <= 0.6 and round(torch_acc - perm_moy, 4) >= 0.2),
            "acte_final_permute_chutent": (
                perm_act_moy <= 0.6
                and round(torch_act - perm_act_moy, 4) >= 0.2),
            "refus": all(p["controles"]["refus"] for p in par_seed),
            "labels_absents_features": all(
                not (set(f) & M._CLES_FEATURES_INTERDITES) for f in f_tr + f_te),
        },
        "temps_s": round(time.perf_counter() - t0, 4),
    }


# --------------------------------------------------------------------------- 4. décodeur

def evaluer_decodeur(n: int = 60, seed: int = 0) -> dict:
    """Baseline symbolique `formats.rendre` : 60 objets × 6 formats = 360/360 attendu."""
    base = M.evaluer_decodeur(n, seed)
    base["pretention_neuronale"] = False
    base["note"] = ("décodeur symbolique formats.rendre : aucune prétention neuronale, "
                    "aucun apprentissage ; limite déclarée")
    base["device"] = "cpu (symbolique, sans tenseur)"
    return base


# --------------------------------------------------------------------------- temps

def _mesurer_temps_modele(device: str | torch.device | None = None,
                          repetitions: int = 5) -> dict:
    d = resoudre_device(device)
    cs = C.corpus_semantique(30, 0)
    docs = cs["documents"]
    train = [x for x in docs if x["fold"] != 0]
    f_tr = [M.features_surface(x["surfaces"]["markdown"], "markdown") for x in train]
    y_tr = [x["classe"] for x in train]
    f_te = [M.features_surface(x["surfaces"]["markdown"], "markdown")
            for x in docs if x["fold"] == 0]
    _sync(d)
    t0 = time.perf_counter()
    modele = None
    for _ in range(repetitions):
        modele = ModeleTorch(seed=0, device=d)
        modele.fit(f_tr, y_tr)
    _sync(d)
    t_fit = (time.perf_counter() - t0) / max(1, repetitions)
    _sync(d)
    t1 = time.perf_counter()
    for _ in range(20):
        assert modele is not None
        modele.predict(f_te)
    _sync(d)
    t_inf = (time.perf_counter() - t1) / 20
    return {
        "device": str(d),
        "gpu_utilise": d.type == "cuda",
        "repetitions": repetitions,
        "fit_moyen_ms": round(t_fit * 1000, 3),
        "inference_moyenne_ms": round(t_inf * 1000, 3),
        "n_exemples_fit": len(f_tr),
        "n_exemples_inference": len(f_te),
        "synchronisation": "torch.cuda.synchronize" if d.type == "cuda" else "horloge CPU",
    }


# --------------------------------------------------------------------------- mesure globale

def mesurer(seeds: tuple[int, ...] = (0, 1, 2), n: int = 60, n_traces: int = 60,
            n_reel: int = 90, device: str | torch.device | None = None) -> dict:
    d = resoudre_device(device)
    t0 = time.perf_counter()
    enc = evaluer_encodeur(seeds, n, device=d)
    enc_b = evaluer_encodeur_bruite(seeds, n, device=d)
    enc_r = evaluer_encodeur_reel(seeds, n_reel, device=d)
    dec = evaluer_decodeur(n, seed=seeds[0] if seeds else 0)
    act = evaluer_interpreteur_stratifie(seeds, device=d)
    pol = evaluer_politique(seeds, n_traces, device=d)
    temps_modele = _mesurer_temps_modele(d)
    _sync(d)
    controles = {
        "encodeur": enc["controles"],
        "encodeur_bruite": enc_b["controles"],
        "encodeur_reel": enc_r["controles"] if enc_r.get("disponible") else {},
        "decodeur": dec["controles"],
        "interpreteur_stratifie": act["controles"],
        "politique": pol["controles"],
    }
    refus_enc = [p["refus"] for p in enc["par_seed"]]
    refus_b = [p["refus"] for p in enc_b["par_seed"]]
    refus_act = [ps["refus"] for cible in (act["capacite"], act["action_semantique"])
                 for ps in cible["par_seed"]]
    refus_pol = [p["refus"] for p in pol["par_seed"]]
    controles_negatifs = {
        "fuite_train_test": enc["fuite"] + enc_b["fuite"] + enc_r["fuite"] + act["fuite"],
        "etiquettes_permutees": enc["etiquettes_permutees"],
        "chute_etiquettes_permutees": enc["chute_etiquettes_permutees"],
        "corpus_permute": enc["corpus_permute"],
        "chute_corpus_permute": enc["chute_corpus_permute"],
        "invariance_format": enc["invariance"],
        "invariance_format_reel": enc_r.get("invariance"),
        "modele_non_entraine_refuse": (
            all(p["non_entraine"] for p in refus_enc)
            and all(p["non_entraine"] for p in refus_b)
            and all(p["non_entraine"] for p in refus_act)
            and all(p["non_entraine"] for p in refus_pol)),
        "surface_corrompue_hors_domaine_refuse": (
            all(p["corrompue"] and p["hors_domaine"] for p in refus_enc)
            and all(p["hors_domaine"] for p in refus_b)
            and all(p["action_inconnue"] for p in refus_act)
            and all(p["hors_domaine"] for p in refus_pol)),
        "abstention_seuil_refuse": (
            all(p["seuil_abstention_ok"] for p in enc["par_seed"])
            and all(p.get("seuil_abstention", False) for p in refus_act)
            and all(p.get("seuil_abstention", False) for p in refus_pol)),
        "aucun_acces_labels_features": (
            all(p["labels_absents_features"] for p in refus_enc)
            and all(p["labels_absents_features"] for p in enc_b["par_seed"])
            and act["controles"]["labels_absents_features"]
            and pol["controles"]["labels_absents_features"]),
        "determinisme_encodeur": enc["par_seed"][0]["determinisme"],
        "determinisme_encodeur_bruite": enc_b["par_seed"][0]["determinisme"],
        "determinisme_encodeur_reel": (
            enc_r["par_seed"][0]["determinisme"] if enc_r.get("disponible") else True),
        "bruite_gold_conserve": enc_b["gold_conserve"],
        "stratifie_fuite_zero": act["fuite"] == 0,
        "politique_temporel_disjoint": pol["controles"]["temporel_disjoint"],
        "rejeu_identique": pol["rejeu_identique"],
        "rejeu_altere_different": pol["rejeu_altere_different"],
    }
    return {
        "schema": "drave.mesure.interlingua_torch",
        "version": 1,
        "seeds": list(seeds),
        "dispositif": {
            "device": decrire_device(d),
            "corpus": "C3 corpus_semantique (60×6, 5 folds), C3c corpus_semantique_bruite "
                      "(60×6), C3d corpus_reel (90×6, 3 folds, sources locales), "
                      "exemples_actions_stratifies (84, 28/28/28, 12 actions), "
                      "traces_interaction (60, 5 familles/6 actes)",
            "features": "sac de mots neutre (formats.lire -> features_texte/aplatir, "
                        "filtres A1) ; jamais de méta-format ni de label",
            "modele": "PyTorch MLP 1 couche cachée ReLU (hidden=16) ou linéaire, Adam "
                      "pleine batch, L2=1e-4, early stopping dev ; graines Python/torch/CUDA",
            "decodeur": "baseline symbolique formats.rendre (aucune prétention neuronale)",
            "torch_externe_pyproject": True,
            "parametres": {
                "encodeur_n_params_max": enc["n_params_max"],
                "encodeur_bruite_n_params_max": enc_b["n_params_max"],
                "encodeur_reel_n_params_max": enc_r.get("n_params_max"),
                "interpreteur_n_params_max": act["n_params_max"],
                "politique_n_params_max": pol["n_params_max"],
                "hidden": HIDDEN_DEFAUT, "epochs": EPOCHS_DEFAUT,
            },
        },
        "encodeur": enc,
        "encodeur_bruite": enc_b,
        "encodeur_reel": enc_r,
        "decodeur": dec,
        "interpreteur_stratifie": act,
        "politique": pol,
        "controles_negatifs": controles_negatifs,
        "controles": {k: all(v.values()) for k, v in controles.items()},
        "temps": {
            "total_s": round(time.perf_counter() - t0, 4),
            "blocs_s": {
                "encodeur": enc["temps_s"],
                "encodeur_bruite": enc_b["temps_s"],
                "encodeur_reel": enc_r["temps_s"],
                "interpreteur_stratifie": act["temps_s"],
                "politique": pol["temps_s"],
            },
            "mesure_modele": temps_modele,
        },
        "limites": [
            "torch 2.x est externe et absent de pyproject.toml (dependencies=[]) : "
            "l'installation n'est pas verrouillée par le dépôt",
            "corpus synthétiques C3/C3c jouets à vocabulaire fermé : plafond 1,0 non "
            "preuve en langue libre ; C3d réel limité à 90 extraits locaux, 3 classes",
            "MLP/linéaire sur sac de mots seulement : pas de transformer, pas de "
            "tokenisation apprise, pas de tête DRVM/B13/T15",
            "GPU/CUDA : dépend de la machine ; fallback CPU automatique si CUDA absent ; "
            "temps mesurés sur un seul device, pas de multi-GPU ni de comparaison CR",
            "décodeur symbolique baseline formats.rendre, pas de décodeur appris",
            "l'abstention/refus dépend du seuil 0,55 et de la couverture vocabulaire",
        ],
        "ce_qui_pourrait_etre_faux": [
            "sur C3/C3c le plafond 1,0 masque les différences : seul C3d réel discrimine "
            "vraiment torch/numpy/NB",
            "l'avantage ou le retard torch versus numpy peut changer avec les "
            "hyperparamètres (hidden, epochs, lr, weight decay, patience dev)",
            "les contrôles permutés sur petit corpus (28 exemples test) ont une variance "
            "d'échantillonnage élevée",
            "le déterminisme CUDA n'est vérifié que sur ce device/driver et ce petit "
            "modèle, pas sur des noyaux non déterministes complexes",
            "les temps GPU incluent la synchronisation et dépendent de la charge de la "
            "machine (deux RTX 5000 16 Go)",
        ],
    }


def _json_strict(valeur: Any) -> str:
    return json.dumps(valeur, ensure_ascii=False, indent=1, allow_nan=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", nargs="?", const="reports/interlingua-torch.json",
                    default=None, metavar="JSON")
    ap.add_argument("--device", default=None)
    a = ap.parse_args(argv)
    if a.mesure:
        m = mesurer(device=a.device)
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(_json_strict(m), encoding="utf-8")
        e, eb, er = m["encodeur"], m["encodeur_bruite"], m["encodeur_reel"]
        d, st, po = m["decodeur"], m["interpreteur_stratifie"], m["politique"]
        print(f"  device : {m['dispositif']['device']['device']}"
              f" (torch {m['dispositif']['device']['torch']}, cuda "
              f"{m['dispositif']['device']['cuda_disponible']})")
        print(f"  encodeur : torch {e['torch_test']} vs numpy {e['numpy_test']}"
              f" vs NB {e['classique_test']} · invariance {e['invariance']}"
              f" · fuite {e['fuite']}")
        print(f"  encodeur bruité : torch {eb['torch_bruite_test']}"
              f" vs numpy {eb['numpy_bruite_test']} vs NB {eb['nb_bruite_test']}")
        if er.get("disponible"):
            print(f"  encodeur réel : torch {er['torch_propre_test']}"
                  f" vs numpy {er['numpy_propre_test']} vs NB {er['nb_propre_test']}")
        print(f"  décodeur : {d['fideles']}/{d['n_projections']} fidèles ({d['fidelite']})")
        print(f"  interpréteur : capacité torch {st['capacite']['torch_test']}"
              f" / numpy {st['capacite']['numpy_test']} / classique"
              f" {st['capacite']['classique_test']} · action_sem torch"
              f" {st['action_semantique']['torch_test']} / numpy"
              f" {st['action_semantique']['numpy_test']} / classique"
              f" {st['action_semantique']['classique_test']} · action_12 torch"
              f" {st['action_12']['torch_test']} / numpy {st['action_12']['numpy_test']}")
        print(f"  politique : famille torch {po['torch_test']} vs numpy"
              f" {po['numpy_test']} vs NB {po['classique_test']} vs maj"
              f" {po['majoritaire_test']} · acte_final torch"
              f" {po['acte_final']['torch_test']} vs numpy"
              f" {po['acte_final']['numpy_test']} vs NB"
              f" {po['acte_final']['classique_test']} vs maj"
              f" {po['acte_final']['majoritaire_test']}")
        print(f"  contrôles : {m['controles']} · temps total"
              f" {m['temps']['total_s']}s · fit moyen"
              f" {m['temps']['mesure_modele']['fit_moyen_ms']} ms")
        return 0 if all(m["controles"].values()) else 1
    print("usage : --mesure [JSON]")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
