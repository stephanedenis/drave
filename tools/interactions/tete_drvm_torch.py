#!/usr/bin/env python3
"""tete_drvm_torch.py — T-2 : forward DRVM en PyTorch, features profondes, tête entraînée.

Le modèle natif `work/n2h/base-propre.drvm` (DRVM v0, 11,8 M paramètres, 6 blocs,
d_model 224, 4 têtes, 8 experts top-2, fenêtre 256, bytes) est exécuté en **torch**
(CPU ou GPU) avec la **même sémantique** que `tools/drvm_infere.py` (numpy, référence).
On vérifie la parité des logits sur des prompts réels, puis on extrait des **features
profondes** (pooling last/moyenne/max des états cachés après le pont, les blocs et la
pensée ; dimension 3 × 3 × d_model = 2016) sur des textes tronqués à 256 octets.

Une **tête torch** (MLP ou linéaire) est entraînée sur ces features pour les 3 classes
du corpus réel C3d (`corpus_reel_interlingua.corpus_reel`, repli C3c si sources absentes),
avec split disjoint train/dev/test par folds, 3 seeds, et comparée à :
- un **Naïve Bayes classique** (comptages de mots, `sondes.naive_bayes`) ;
- les **features top-5 logits** du même DRVM avec une **tête linéaire numpy**.

Contrôles négatifs : étiquettes permutées, fuite=0, features permutées/bruitées,
features aléatoires (sans information), refus `PORT_NON_ENTRAINE` / `HORS_DOMAINE`.
La tête est **hors DRVM** (attachée en aval, pas dans le conteneur natif) ; la mesure ne
prétend rien sur B13/T15. Usage :
  python3 -m tools.interactions.tete_drvm_torch --mesure reports/interlingua-drvm-torch.json
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import numpy as np  # noqa: E402

try:
    import torch  # noqa: E402
    import torch.nn as nn  # noqa: E402
    TORCH_DISPONIBLE = True
except ImportError:  # pragma: no cover
    torch = None  # type: ignore[assignment]
    nn = None  # type: ignore[assignment]
    TORCH_DISPONIBLE = False

from tools.drvm_infere import charger as charger_numpy  # noqa: E402
from tools.drvm_infere import logits as logits_numpy  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.sondes import features_texte, naive_bayes  # noqa: E402

SCHEMA = "drave.interlingua.tete_drvm_torch"
VERSION = 1
DRVM_DEFAUT = "work/n2h/base-propre.drvm"
FENETRE = 256
STAGES = ("pont", "blocs", "pensee")
POOLINGS = ("last", "mean", "max")
TOLERANCE_F32 = 1e-3


def _exige_torch() -> None:
    if not TORCH_DISPONIBLE:
        raise Refus("DEPENDANCE_ABSENTE", "torch requis pour tete_drvm_torch")


def _device(device: str | None = None) -> str:
    _exige_torch()
    if device in (None, "", "auto"):
        return "cuda" if torch.cuda.is_available() else "cpu"
    if device.startswith("cuda") and not torch.cuda.is_available():
        return "cpu"
    return device


# --------------------------------------------------------------------------- forward torch

class ModeleDRVMTorch:
    """Passe avant DRVM en torch, sémantique identique à `drvm_infere.logits` (f32)."""

    def __init__(self, tenseurs: dict[str, np.ndarray], cfg: dict, device: str = "cpu") -> None:
        _exige_torch()
        self.cfg = dict(cfg)
        self.device = torch.device(device)
        self.t = {k: torch.from_numpy(np.ascontiguousarray(v)).to(
                      device=self.device, dtype=torch.float32)
                  for k, v in tenseurs.items()}
        self.appels_forward = 0
        self.appels_parite = 0
        if self.device.type == "cuda":
            # parité f32 stricte : pas de TF32 dans les matmuls
            try:
                torch.backends.cuda.matmul.allow_tf32 = False
                torch.backends.cudnn.allow_tf32 = False
            except Exception:  # pragma: no cover
                pass

    @classmethod
    def charger(cls, chemin: str | pathlib.Path = DRVM_DEFAUT,
                device: str | None = None) -> "ModeleDRVMTorch":
        t0 = time.perf_counter()
        tenseurs, cfg, impls = charger_numpy(str(chemin))
        if any(i not in ("defaut", "bloque") for i in impls):
            raise NotImplementedError(
                f"impl non exécutée par le moteur torch : {sorted(set(impls))}")
        dev = _device(device)
        m = cls(tenseurs, cfg, dev)
        m.temps_chargement_s = round(time.perf_counter() - t0, 4)
        return m

    def _ln(self, x, w, b, eps: float = 1e-5):
        mean = x.mean(-1, keepdim=True)
        var = x.var(-1, unbiased=False, keepdim=True)
        return ((x - mean) / torch.sqrt(var + eps)) * w + b

    def _linear(self, x, w, b=None):
        y = x @ w.T
        return y + b if b is not None else y

    def _silu(self, x):
        return x * torch.sigmoid(x)

    def _ffn(self, x, p: str):
        t = self.t
        cfg = self.cfg
        router = self._linear(x, t[p + ".router.weight"], t[p + ".router.bias"])
        top = torch.topk(router, int(cfg["top_k"]), dim=-1)
        idx = top.indices
        poids = torch.softmax(top.values, dim=-1)
        g = self._linear(x, t[p + ".gate.weight"], t[p + ".gate.bias"])
        u = self._linear(x, t[p + ".up.weight"], t[p + ".up.bias"])
        h = self._silu(g) * u
        ne, eh = int(cfg["n_experts"]), int(cfg["expert_hidden"])
        h = h.reshape(h.shape[0], ne, eh)
        k = max(1, int(eh * float(cfg["kwta"])))
        # k-ième plus grande valeur (même seuil que -np.partition(-h, k-1))
        seuil = torch.kthvalue(h, eh - k + 1, dim=-1).values.unsqueeze(-1)
        h = torch.where(h >= seuil, h, torch.zeros_like(h))
        masque = torch.zeros((h.shape[0], ne), dtype=torch.bool, device=h.device)
        masque.scatter_(1, idx, True)
        h = h * masque[:, :, None].to(h.dtype)
        # les poids de routage (poids) ne scalent pas le mélange dans le moteur numpy
        return self._linear(h.reshape(h.shape[0], ne * eh),
                            t[p + ".down.weight"], t[p + ".down.bias"])

    def _bloc(self, x, i: int):
        t = self.t
        cfg = self.cfg
        p = f"blocks.{i}"
        h = self._ln(x, t[p + ".ln1.weight"], t[p + ".ln1.bias"])
        qkv = self._linear(h, t[p + ".qkv.weight"], t[p + ".qkv.bias"])
        q, k, v = torch.chunk(qkv, 3, dim=-1)
        n, d = x.shape
        nh = int(cfg["n_heads"])
        dh = d // nh
        q = q.reshape(n, nh, dh)
        k = k.reshape(n, nh, dh)
        v = v.reshape(n, nh, dh)
        scores = torch.einsum("ihd,jhd->hij", q, k) / math.sqrt(float(dh))
        fen = int(cfg["window"])
        pos = torch.arange(n, device=x.device)
        masque = (pos[:, None] >= pos[None, :]) & ((pos[:, None] - pos[None, :]) < fen)
        scores = scores.masked_fill(~masque[None, :, :], float("-inf"))
        probs = torch.softmax(scores, dim=-1)
        y = torch.einsum("hij,jhd->ihd", probs, v).reshape(n, d)
        x = x + self._linear(y, t[p + ".out.weight"], t[p + ".out.bias"])
        return x + self._ffn(self._ln(x, t[p + ".ln2.weight"], t[p + ".ln2.bias"]),
                             p + ".ffn")

    def logits_et_etats(self, ids: list[int], pos_debut: int = 0,
                        collecter: bool = False):
        t = self.t
        cfg = self.cfg
        if not ids:
            ids = [32]
        idt = torch.tensor(ids, dtype=torch.long, device=self.device)
        n = int(idt.shape[0])
        x = t["embed.weight"][idt] + t["pos.weight"][pos_debut:pos_debut + n]
        etats: dict[str, Any] = {}
        nb = int(cfg["n_blocks"])
        for i in range(nb):
            x = self._bloc(x, i)
            if i == nb // 2 - 1:
                x = x + self._linear(x, t["bridge.weight"], t["bridge.bias"])
                if collecter:
                    etats["pont"] = x
        h0 = x
        if collecter:
            etats["blocs"] = h0
        for _ in range(int(cfg["thought_steps"])):
            x = torch.tanh(self._linear(x, t["thought.weight"], t["thought.bias"])
                           + self._linear(h0, t["thought_in.weight"],
                                          t["thought_in.bias"]))
        if collecter:
            etats["pensee"] = x
        logits = self._linear(x, t["head_byte.weight"], t["head_byte.bias"])
        return logits, etats

    def logits(self, ids: list[int], pos_debut: int = 0) -> np.ndarray:
        with torch.no_grad():
            lg, _ = self.logits_et_etats(ids, pos_debut, collecter=False)
        self.appels_forward += 1
        return lg.detach().cpu().to(torch.float32).numpy()

    def features_et_top5(self, texte: str, fenetre: int = FENETRE,
                         stages=STAGES, poolings=POOLINGS) -> tuple[np.ndarray, np.ndarray]:
        """Features profondes poolées + features top-5 des logits du dernier octet."""
        brut = str(texte).encode("utf-8")[:int(fenetre)]
        ids = list(brut) or [32]
        with torch.no_grad():
            lg, etats = self.logits_et_etats(ids, 0, collecter=True)
        self.appels_forward += 1
        morceaux: list[np.ndarray] = []
        for s in stages:
            h = etats[s]
            if "last" in poolings:
                morceaux.append(h[-1].detach().cpu().numpy().astype(np.float32))
            if "mean" in poolings:
                morceaux.append(h.mean(0).detach().cpu().numpy().astype(np.float32))
            if "max" in poolings:
                morceaux.append(h.amax(0).detach().cpu().numpy().astype(np.float32))
        prof = np.concatenate(morceaux).astype(np.float32)
        dernier = lg[-1].detach().cpu().to(torch.float32).numpy()
        idx = np.argsort(-dernier)[:5].astype(np.int64)
        top5 = np.concatenate([[float(len(ids))],
                               idx.astype(np.float32),
                               dernier[idx].astype(np.float32)]).astype(np.float32)
        return prof, top5


def parite(modele: ModeleDRVMTorch, tenseurs_np: dict[str, np.ndarray], cfg: dict,
           prompts: list[str] | None = None) -> dict:
    """Compare les logits torch aux logits numpy de référence sur plusieurs prompts."""
    if prompts is None:
        prompts = [
            "La France est un pays",
            "Bonjour le monde, ceci est un petit texte de test pour la classe.",
            "l'interlingua projette un corps canonique sans flottant dans six formats de surface",
        ]
    detail = []
    ecart_max = 0.0
    for p in prompts:
        ids = list(p.encode("utf-8"))[:int(cfg.get("window", 256))] or [32]
        ref = logits_numpy(tenseurs_np, cfg, ids, 0)
        with torch.no_grad():
            got_t, _ = modele.logits_et_etats(ids, 0, collecter=False)
        modele.appels_parite += 1
        got = got_t.detach().cpu().to(torch.float32).numpy()
        ecart = float(np.max(np.abs(got - ref)))
        ecart_max = max(ecart_max, ecart)
        detail.append({
            "prompt": p, "n_octets": len(ids), "ecart_max": round(ecart, 9),
            "argmax_dernier_identique": bool(int(np.argmax(got[-1])) == int(np.argmax(ref[-1]))),
            "argmax_dernier_torch": int(np.argmax(got[-1])),
            "argmax_dernier_numpy": int(np.argmax(ref[-1])),
        })
    return {
        "prompts": prompts, "detail": detail,
        "ecart_max_logits": round(ecart_max, 9),
        "tolerance_f32": TOLERANCE_F32,
        "parite_ok": bool(ecart_max <= TOLERANCE_F32
                          and all(d["argmax_dernier_identique"] for d in detail)),
        "device": str(modele.device),
    }


# --------------------------------------------------------------------------- feature extractor

class ExtracteurCache:
    """Cache mémoire texte→(features profondes, top-5) ; tronque à la fenêtre."""

    def __init__(self, modele: ModeleDRVMTorch, fenetre: int = FENETRE) -> None:
        self.modele = modele
        self.fenetre = int(fenetre)
        self.cache: dict[str, tuple[np.ndarray, np.ndarray]] = {}
        self.appels = 0
        self.hits = 0
        self.temps_s = 0.0

    def obtenir(self, texte: str) -> tuple[np.ndarray, np.ndarray]:
        cle = str(texte).encode("utf-8")[:self.fenetre].decode("utf-8", "ignore")
        if cle in self.cache:
            self.hits += 1
            return self.cache[cle]
        t0 = time.perf_counter()
        prof, top5 = self.modele.features_et_top5(texte, self.fenetre)
        self.temps_s += time.perf_counter() - t0
        self.appels += 1
        self.cache[cle] = (prof, top5)
        return prof, top5


# --------------------------------------------------------------------------- têtes

def _standardiser(Xtr: np.ndarray, *autres: np.ndarray):
    mu = Xtr.mean(0, keepdims=True)
    sigma = Xtr.std(0, keepdims=True)
    sigma = np.where(sigma > 1e-8, sigma, 1.0)
    return tuple(((X - mu) / sigma).astype(np.float32) for X in (Xtr, *autres))


class TeteLineaireNumpy:
    """Tête linéaire softmax numpy déterministe (Adam plein lot, arrêt sur dev)."""

    def __init__(self, n_classes: int, seed: int = 0, epochs: int = 200,
                 lr: float = 0.05, l2: float = 1e-3, patience: int = 30) -> None:
        self.n_classes = int(n_classes)
        self.seed = int(seed)
        self.epochs = int(epochs)
        self.lr = float(lr)
        self.l2 = float(l2)
        self.patience = int(patience)
        self.W: np.ndarray | None = None
        self.b: np.ndarray | None = None
        self.epochs_effectifs = 0

    @staticmethod
    def _softmax(z):
        z = z - z.max(1, keepdims=True)
        e = np.exp(z)
        return e / e.sum(1, keepdims=True)

    def _logits(self, X):
        return X @ self.W + self.b

    def fit(self, Xtr, ytr, Xdev=None, ydev=None):
        Xtr = np.asarray(Xtr, dtype=np.float32)
        ytr = np.asarray(ytr, dtype=np.int64)
        if Xdev is not None:
            Xdev = np.asarray(Xdev, dtype=np.float32)
            ydev = np.asarray(ydev, dtype=np.int64)
        rng = np.random.default_rng(self.seed)
        d = Xtr.shape[1]
        self.W = rng.normal(0, 0.01, size=(d, self.n_classes)).astype(np.float32)
        self.b = np.zeros(self.n_classes, dtype=np.float32)
        params = [self.W, self.b]
        m = [np.zeros_like(p) for p in params]
        v = [np.zeros_like(p) for p in params]
        Y = np.eye(self.n_classes, dtype=np.float32)[ytr]
        n = max(1, len(ytr))
        best = None
        best_loss = float("inf")
        sans = 0
        for ep in range(1, self.epochs + 1):
            P = self._softmax(self._logits(Xtr))
            dlog = (P - Y) / n
            grads = [Xtr.T @ dlog + self.l2 * self.W, dlog.sum(0)]
            for j, (p, g) in enumerate(zip(params, grads)):
                m[j] = 0.9 * m[j] + 0.1 * g
                v[j] = 0.999 * v[j] + 0.001 * (g * g)
                mh = m[j] / (1 - 0.9 ** ep)
                vh = v[j] / (1 - 0.999 ** ep)
                p -= self.lr * mh / (np.sqrt(vh) + 1e-8)
            self.epochs_effectifs = ep
            if Xdev is not None and ydev is not None:
                Pdev = self._softmax(self._logits(Xdev))
                loss = float(-np.mean(np.log(np.maximum(
                    Pdev[np.arange(len(ydev)), ydev], 1e-12))))
                if loss < best_loss - 1e-6:
                    best_loss = loss
                    sans = 0
                    best = [p.copy() for p in params]
                else:
                    sans += 1
                    if sans >= self.patience:
                        break
        if best is not None:
            self.W, self.b = best
        return self

    def predict(self, X):
        return [int(i) for i in np.argmax(self._logits(np.asarray(X, dtype=np.float32)), 1)]


class TeteTorch:
    """Tête torch (MLP 1 couche cachée ou linéaire), Adam, arrêt anticipé sur dev."""

    def __init__(self, n_entree: int, n_classes: int, type_: str = "mlp",
                 hidden: int = 32, seed: int = 0, epochs: int = 200,
                 lr: float = 0.03, weight_decay: float = 1e-2,
                 patience: int = 30) -> None:
        _exige_torch()
        self.n_entree = int(n_entree)
        self.n_classes = int(n_classes)
        self.type_ = type_
        self.hidden = int(hidden)
        self.seed = int(seed)
        self.epochs = int(epochs)
        self.lr = float(lr)
        self.weight_decay = float(weight_decay)
        self.patience = int(patience)
        self.modele = None
        self.epochs_effectifs = 0

    def _construire(self):
        torch.manual_seed(self.seed)
        if self.type_ == "lineaire":
            return nn.Linear(self.n_entree, self.n_classes)
        return nn.Sequential(
            nn.Linear(self.n_entree, self.hidden),
            nn.ReLU(),
            nn.Linear(self.hidden, self.n_classes),
        )

    def fit(self, Xtr, ytr, Xdev=None, ydev=None):
        torch.manual_seed(self.seed)
        torch.set_num_threads(1)
        self.modele = self._construire()
        opt = torch.optim.AdamW(self.modele.parameters(), lr=self.lr,
                                weight_decay=self.weight_decay)
        perte = nn.CrossEntropyLoss()
        X = torch.tensor(np.asarray(Xtr, dtype=np.float32))
        y = torch.tensor(np.asarray(ytr, dtype=np.int64))
        Xd = torch.tensor(np.asarray(Xdev, dtype=np.float32)) if Xdev is not None else None
        yd = torch.tensor(np.asarray(ydev, dtype=np.int64)) if ydev is not None else None
        best_state = None
        best_loss = float("inf")
        sans = 0
        for ep in range(1, self.epochs + 1):
            self.modele.train()
            opt.zero_grad()
            loss = perte(self.modele(X), y)
            loss.backward()
            opt.step()
            self.epochs_effectifs = ep
            if Xd is not None and yd is not None:
                self.modele.eval()
                with torch.no_grad():
                    ldev = float(perte(self.modele(Xd), yd).item())
                if ldev < best_loss - 1e-6:
                    best_loss = ldev
                    sans = 0
                    best_state = {k: v.detach().clone()
                                  for k, v in self.modele.state_dict().items()}
                else:
                    sans += 1
                    if sans >= self.patience:
                        break
        if best_state is not None:
            self.modele.load_state_dict(best_state)
        self.modele.eval()
        return self

    def predict(self, X):
        with torch.no_grad():
            lg = self.modele(torch.tensor(np.asarray(X, dtype=np.float32)))
        return [int(i) for i in torch.argmax(lg, dim=1).tolist()]

    def proba(self, X):
        with torch.no_grad():
            lg = self.modele(torch.tensor(np.asarray(X, dtype=np.float32)))
            return torch.softmax(lg, dim=1).numpy()


# --------------------------------------------------------------------------- port typé + refus

class PortTeteDRVM:
    """Port typé de la tête aval : domaine de classes déclaré, refus nommés."""

    regime = "neuronal"

    def __init__(self, classes: list[str], extracteur: ExtracteurCache,
                 type_: str = "mlp", seed: int = 0) -> None:
        self.classes = list(classes)
        self.domaine = {"id": "interlingua.classes", "classes": list(classes)}
        self.extracteur = extracteur
        self.type_ = type_
        self.seed = int(seed)
        self.tete: TeteTorch | None = None
        self.mu: np.ndarray | None = None
        self.sigma: np.ndarray | None = None
        self.entraine = False

    def entrainer(self, exemples: list[tuple[str, str]],
                  dev: list[tuple[str, str]] | None = None) -> "PortTeteDRVM":
        Xtr = np.stack([self.extracteur.obtenir(t)[0] for t, _ in exemples])
        ytr = [self.classes.index(c) for _, c in exemples]
        if dev:
            Xdev = np.stack([self.extracteur.obtenir(t)[0] for t, _ in dev])
            ydev = [self.classes.index(c) for _, c in dev]
        else:
            Xdev = ydev = None
        self.mu = Xtr.mean(0, keepdims=True)
        sigma = Xtr.std(0, keepdims=True)
        self.sigma = np.where(sigma > 1e-8, sigma, 1.0)
        Ztr = (Xtr - self.mu) / self.sigma
        Zdev = (Xdev - self.mu) / self.sigma if Xdev is not None else None
        self.tete = TeteTorch(Xtr.shape[1], len(self.classes),
                              type_=self.type_, seed=self.seed)
        self.tete.fit(Ztr.astype(np.float32), ytr,
                      Zdev.astype(np.float32) if Zdev is not None else None, ydev)
        self.entraine = True
        return self

    def _entraine_ou_refus(self) -> None:
        if not self.entraine or self.tete is None:
            raise Refus("PORT_NON_ENTRAINE", "tête DRVM non entraînée")

    def _verifie_domaine(self, classes: list[str] | None) -> None:
        if classes is None:
            return
        refusees = [c for c in classes if c not in self.classes]
        if refusees:
            raise Refus("HORS_DOMAINE",
                        f"classe(s) hors du domaine {self.domaine['id']} : {refusees}")

    def predire(self, texte: str, classes: list[str] | None = None) -> str:
        self._entraine_ou_refus()
        self._verifie_domaine(classes)
        X = self.extracteur.obtenir(texte)[0]
        Z = ((X - self.mu) / self.sigma).astype(np.float32)
        return self.classes[self.tete.predict(Z)[0]]


# --------------------------------------------------------------------------- corpus et A/B

def _texte_doc(doc: dict) -> str:
    corps = doc.get("corps") or {}
    paras = corps.get("paragraphes") or []
    if paras:
        return " ".join(str(p) for p in paras)
    return str(doc.get("texte", ""))


def _corpus_pour_seed(seed: int, n: int) -> tuple[dict, str]:
    from tools.interactions import corpus_interlingua as CI
    from tools.interactions import corpus_reel_interlingua as CR
    try:
        if CR.sources_disponibles():
            return CR.corpus_reel(n=n, seed=seed), "C3d_reel"
    except Exception:  # sources trop pauvres → repli jouet
        pass
    return CI.corpus_semantique(n=min(60, n), seed=seed), "C3c_jouet"


def _split_train_dev_test(docs: list[dict], fold: int, fold_test: int,
                          seed: int) -> tuple[list[dict], list[dict], list[dict]]:
    """Test = fold `fold_test` ; train/dev disjoints, stratifiés sur le reste."""
    import random
    test = [d for d in docs if int(d["fold"]) == fold_test]
    reste = [d for d in docs if int(d["fold"]) != fold_test]
    rng = random.Random(int(seed) * 7919 + fold * 131 + 17)
    par_classe: dict[str, list[dict]] = {}
    for d in reste:
        par_classe.setdefault(d["classe"], []).append(d)
    train: list[dict] = []
    dev: list[dict] = []
    for c in sorted(par_classe):
        lot = sorted(par_classe[c], key=lambda d: d["id"])
        rng.shuffle(lot)
        n_dev = max(1, len(lot) // 4)
        dev.extend(lot[:n_dev])
        train.extend(lot[n_dev:])
    return train, dev, test


def _exactitude(prevs: list[Any], verites: list[Any]) -> float:
    if not verites:
        return 0.0
    return sum(int(a == b) for a, b in zip(prevs, verites)) / len(verites)


def _entrainer_evaluer(methode: str, Xtr, ytr, Xdev, ydev, Xte, yte,
                       seed: int, n_classes: int) -> dict:
    t0 = time.perf_counter()
    if methode.startswith("top5_numpy"):
        Ztr, Zdev, Zte = _standardiser(Xtr, Xdev, Xte)
        tete = TeteLineaireNumpy(n_classes, seed=seed).fit(Ztr, ytr, Zdev, ydev)
        p_tr, p_dev, p_te = (tete.predict(Ztr), tete.predict(Zdev), tete.predict(Zte))
        ep = tete.epochs_effectifs
    else:
        type_ = "lineaire" if methode.endswith("lineaire") else "mlp"
        Ztr, Zdev, Zte = _standardiser(Xtr, Xdev, Xte)
        tete = TeteTorch(Xtr.shape[1], n_classes, type_=type_, hidden=32,
                         seed=seed).fit(Ztr, ytr, Zdev, ydev)
        p_tr, p_dev, p_te = (tete.predict(Ztr), tete.predict(Zdev), tete.predict(Zte))
        ep = tete.epochs_effectifs
    return {
        "train": round(_exactitude(p_tr, ytr), 4),
        "dev": round(_exactitude(p_dev, ydev), 4),
        "test": round(_exactitude(p_te, yte), 4),
        "epochs": int(ep),
        "temps_entrainement_s": round(time.perf_counter() - t0, 4),
    }


def _evaluer_fold(Xp_tr, Xp_dev, Xp_te, Xt_tr, Xt_dev, Xt_te,
                  ytr, ydev, yte, textes_tr, textes_dev, textes_te,
                  classes: list[str], seed: int, fold: int,
                  perm: list[int]) -> dict:
    n_classes = len(classes)
    res: dict[str, Any] = {}
    # 1) classique Naïve Bayes sur comptages de mots
    Ftr = [features_texte(t) for t in textes_tr]
    Fdev = [features_texte(t) for t in textes_dev]
    Fte = [features_texte(t) for t in textes_te]
    _, acc_tr = naive_bayes(list(zip(Ftr, ytr)), list(zip(Ftr, ytr)))
    _, acc_dev = naive_bayes(list(zip(Ftr, ytr)), list(zip(Fdev, ydev)))
    _, acc_te = naive_bayes(list(zip(Ftr, ytr)), list(zip(Fte, yte)))
    res["classique_naive_bayes"] = {
        "train": round(acc_tr, 4), "dev": round(acc_dev, 4),
        "test": round(acc_te, 4), "epochs": 0, "temps_entrainement_s": 0.0,
    }
    # 2) top-5 logits + tête numpy linéaire (comme i09)
    res["top5_tete_numpy"] = _entrainer_evaluer(
        "top5_numpy", Xt_tr, ytr, Xt_dev, ydev, Xt_te, yte, seed, n_classes)
    # 3) features profondes + tête torch MLP / linéaire
    res["drvm_profond_tete_torch_mlp"] = _entrainer_evaluer(
        "drvm_mlp", Xp_tr, ytr, Xp_dev, ydev, Xp_te, yte, seed, n_classes)
    res["drvm_profond_tete_torch_lineaire"] = _entrainer_evaluer(
        "drvm_lineaire", Xp_tr, ytr, Xp_dev, ydev, Xp_te, yte, seed, n_classes)
    # contrôles négatifs sur la tête profonde MLP
    ytr_perm = [ytr[i] for i in perm]
    res["controle_etiquettes_permutees"] = _entrainer_evaluer(
        "drvm_mlp", Xp_tr, ytr_perm, Xp_dev, ydev, Xp_te, yte, seed, n_classes)
    rng = np.random.default_rng(int(seed) * 1009 + fold * 37 + 5)
    # features permutées entre documents (alignement détruit)
    perm_docs = rng.permutation(len(Xp_tr))
    Xp_tr_perm = Xp_tr[perm_docs]
    res["controle_features_permutees"] = _entrainer_evaluer(
        "drvm_mlp", Xp_tr_perm, ytr, Xp_dev, ydev, Xp_te, yte, seed, n_classes)
    # bruit gaussien fort sur features standardisées (poids DRVM « aléatoires » simulés)
    Ztr, Zdev, Zte = _standardiser(Xp_tr, Xp_dev, Xp_te)
    g = np.random.default_rng(int(seed) * 2003 + fold * 53 + 9)
    Xb_tr = Ztr + g.normal(0, 4.0, size=Ztr.shape).astype(np.float32)
    Xb_dev = Zdev + g.normal(0, 4.0, size=Zdev.shape).astype(np.float32)
    Xb_te = Zte + g.normal(0, 4.0, size=Zte.shape).astype(np.float32)
    res["controle_bruit_features"] = _entrainer_evaluer(
        "drvm_mlp", Xb_tr, ytr, Xb_dev, ydev, Xb_te, yte, seed, n_classes)
    # features aléatoires sans information (features sans label)
    Xr_tr = g.normal(0, 1.0, size=Xp_tr.shape).astype(np.float32)
    Xr_dev = g.normal(0, 1.0, size=Xp_dev.shape).astype(np.float32)
    Xr_te = g.normal(0, 1.0, size=Xp_te.shape).astype(np.float32)
    res["controle_features_aleatoires"] = _entrainer_evaluer(
        "drvm_mlp", Xr_tr, ytr, Xr_dev, ydev, Xr_te, yte, seed, n_classes)
    return res


def mesurer(drvm: str | pathlib.Path = DRVM_DEFAUT, device: str | None = "auto",
            seeds: tuple[int, ...] = (0, 1, 2), n: int = 90,
            fenetre: int = FENETRE) -> dict:
    """Mesure complète : parité, features, A/B 4 méthodes, contrôles, coût."""
    _exige_torch()
    t_total = time.perf_counter()
    chem = pathlib.Path(drvm)
    if not chem.is_absolute():
        chem = RACINE / chem
    if not chem.is_file():
        raise Refus("MODELE_ABSENT", f"DRVM introuvable : {chem}")
    dev = _device(device)
    modele = ModeleDRVMTorch.charger(chem, dev)
    tenseurs_np, cfg, _impls = charger_numpy(str(chem))
    # notes strictes : tenseurs numpy pour la parité
    par = parite(modele, tenseurs_np, cfg)
    extracteur = ExtracteurCache(modele, fenetre)

    par_seed: list[dict] = []
    corpus_types: set[str] = set()
    dims_vues: set[int] = set()
    temps_entrainement_s = 0.0
    fuite_ids_total = 0
    fuite_textes_total = 0
    n_train_total = n_dev_total = n_test_total = 0
    for seed in seeds:
        corpus, type_corpus = _corpus_pour_seed(seed, n)
        corpus_types.add(type_corpus)
        docs = corpus["documents"]
        folds = int(corpus.get("folds", 3 if type_corpus == "C3d_reel" else 5))
        classes = sorted({d["classe"] for d in docs})
        classes = [c for c in classes] if len(classes) > 0 else []
        # extraction unique par texte (cache mémoire), bornée fenêtre 256 octets
        for d in docs:
            extracteur.obtenir(_texte_doc(d))
        par_fold: list[dict] = []
        for fold in range(folds):
            tr, dv, te = _split_train_dev_test(docs, fold, fold, seed)
            ids = ({d["id"] for d in tr}, {d["id"] for d in dv}, {d["id"] for d in te})
            fuite_ids_total += (len(ids[0] & ids[1]) + len(ids[0] & ids[2])
                                + len(ids[1] & ids[2]))
            txt = ({_texte_doc(d) for d in tr}, {_texte_doc(d) for d in dv},
                   {_texte_doc(d) for d in te})
            fuite_textes_total += (len(txt[0] & txt[1]) + len(txt[0] & txt[2])
                                   + len(txt[1] & txt[2]))
            n_train_total += len(tr)
            n_dev_total += len(dv)
            n_test_total += len(te)
            Xp_tr, Xt_tr = zip(*[extracteur.obtenir(_texte_doc(d)) for d in tr])
            Xp_dev, Xt_dev = zip(*[extracteur.obtenir(_texte_doc(d)) for d in dv])
            Xp_te, Xt_te = zip(*[extracteur.obtenir(_texte_doc(d)) for d in te])
            Xp_tr = np.stack(Xp_tr)
            Xp_dev = np.stack(Xp_dev)
            Xp_te = np.stack(Xp_te)
            Xt_tr = np.stack(Xt_tr)
            Xt_dev = np.stack(Xt_dev)
            Xt_te = np.stack(Xt_te)
            dims_vues.add(int(Xp_tr.shape[1]))
            ytr = [classes.index(d["classe"]) for d in tr]
            ydev = [classes.index(d["classe"]) for d in dv]
            yte = [classes.index(d["classe"]) for d in te]
            # permutation déterministe des étiquettes train (même classe ≠)
            rng = np.random.default_rng(seed * 3571 + fold * 19 + 3)
            perm = [int(i) for i in rng.permutation(len(ytr))]
            ev = _evaluer_fold(
                Xp_tr.astype(np.float32), Xp_dev.astype(np.float32),
                Xp_te.astype(np.float32), Xt_tr.astype(np.float32),
                Xt_dev.astype(np.float32), Xt_te.astype(np.float32),
                ytr, ydev, yte,
                [_texte_doc(d) for d in tr], [_texte_doc(d) for d in dv],
                [_texte_doc(d) for d in te],
                classes, seed, fold, perm)
            par_fold.append({"fold": fold, "n_train": len(tr), "n_dev": len(dv),
                             "n_test": len(te), "methodes": ev})
            temps_entrainement_s += sum(
                m["temps_entrainement_s"] for m in ev.values())
        # agrégation par seed
        methodes = list(par_fold[0]["methodes"].keys())
        agg_seed = {}
        for m in methodes:
            agg_seed[m] = {
                "train_moyen": round(float(np.mean([f["methodes"][m]["train"]
                                                    for f in par_fold])), 4),
                "dev_moyen": round(float(np.mean([f["methodes"][m]["dev"]
                                                  for f in par_fold])), 4),
                "test_moyen": round(float(np.mean([f["methodes"][m]["test"]
                                                   for f in par_fold])), 4),
                "test_min": round(float(np.min([f["methodes"][m]["test"]
                                                for f in par_fold])), 4),
            }
        par_seed.append({
            "seed": seed, "type_corpus": type_corpus, "n_docs": len(docs),
            "folds": folds, "classes": classes,
            "par_fold": par_fold, "agrege": agg_seed,
        })
    # agrégation inter-seeds
    methodes = list(par_seed[0]["agrege"].keys())
    aggrege: dict[str, dict] = {}
    for m in methodes:
        vals_test = [s["agrege"][m]["test_moyen"] for s in par_seed]
        vals_train = [s["agrege"][m]["train_moyen"] for s in par_seed]
        vals_dev = [s["agrege"][m]["dev_moyen"] for s in par_seed]
        aggrege[m] = {
            "train_moyen": round(float(np.mean(vals_train)), 4),
            "dev_moyen": round(float(np.mean(vals_dev)), 4),
            "test_moyen": round(float(np.mean(vals_test)), 4),
            "test_min": round(float(np.min(vals_test)), 4),
            "test_max": round(float(np.max(vals_test)), 4),
        }
    classique = aggrege["classique_naive_bayes"]["test_moyen"]
    profond = aggrege["drvm_profond_tete_torch_mlp"]["test_moyen"]
    top5 = aggrege["top5_tete_numpy"]["test_moyen"]
    gagnant = ("neuronal" if profond > classique + 1e-9 else "classique")
    verdict = ("la tête torch DRVM bat le classique" if gagnant == "neuronal"
               else "négatif écrit : le classique reste")
    # contrôles agrégés (sur la tête profonde MLP)
    def _moy(cle: str) -> float:
        return round(float(np.mean([s["agrege"][cle]["test_moyen"] for s in par_seed])), 4)
    def _max(cle: str) -> float:
        return round(float(np.max([s["agrege"][cle]["test_moyen"] for s in par_seed])), 4)
    perm_moy, perm_max = _moy("controle_etiquettes_permutees"), _max("controle_etiquettes_permutees")
    brut_moy = _moy("controle_features_permutees")
    bruit_moy = _moy("controle_bruit_features")
    alea_moy = _moy("controle_features_aleatoires")
    # refus nommés
    port = PortTeteDRVM(["classe-a", "classe-b"], extracteur)
    refus_non_entraine = False
    try:
        port.predire("test")
    except Refus as exc:
        refus_non_entraine = exc.code == "PORT_NON_ENTRAINE"
    refus_hors_domaine = False
    try:
        port._entraine_ou_refus()
    except Refus:
        pass
    try:
        port._verifie_domaine(["classe-inconnue"])
    except Refus as exc:
        refus_hors_domaine = exc.code == "HORS_DOMAINE"
    # préparation d'un port réellement entraîné pour le refus hors domaine
    # (le refus HORS_DOMAINE est vérifié même si le port n'est pas entraîné via _verifie_domaine)
    try:
        from tools.drvm import inspecter
        insp = inspecter(chem)
        fichier_octets = int(chem.stat().st_size)
        params = insp["modele"].get("parametres")
        blocs, tenseurs_n, payload = (insp["blocs"], insp["tenseurs"],
                                      insp["octets_payload"])
    except Exception:
        fichier_octets, params, blocs, tenseurs_n, payload = (
            int(chem.stat().st_size), None, None, None, None)
    dim_profonde = max(dims_vues) if dims_vues else None
    sortie = {
        "schema": SCHEMA,
        "version": VERSION,
        "dispositif": {
            "modele": str(chem.relative_to(RACINE)) if chem.is_relative_to(RACINE) else str(chem),
            "fichier_octets": fichier_octets,
            "parametres": params,
            "blocs": blocs,
            "tenseurs": tenseurs_n,
            "payload_octets": payload,
            "architecture": cfg,
            "device": dev,
            "torch": torch.__version__,
            "cuda": bool(torch.cuda.is_available()),
            "gpu": (torch.cuda.get_device_name(0) if torch.cuda.is_available() else None),
            "tf32_desactive": True,
            "fenetre_octets": fenetre,
            "stages": list(STAGES),
            "poolings": list(POOLINGS),
            "dim_features_profond": dim_profonde,
            "tete": "hors DRVM, attachée en aval (MLP 32 cachés / linéaire, torch)",
            "corpus": sorted(corpus_types),
            "seeds": list(seeds),
            "n": n,
            "n_train_total": n_train_total,
            "n_dev_total": n_dev_total,
            "n_test_total": n_test_total,
            "refus_structures": "aucune route, aucun B13/T15",
        },
        "parite": par,
        "features": {
            "dimension": dim_profonde,
            "stages": list(STAGES),
            "poolings": list(POOLINGS),
            "fenetre_octets": fenetre,
            "appels_forward_features": extracteur.appels,
            "hits_cache": extracteur.hits,
            "temps_extraction_s": round(extracteur.temps_s, 4),
            "temps_chargement_s": getattr(modele, "temps_chargement_s", None),
        },
        "ab": {
            "seeds": list(seeds),
            "methodes": aggrege,
            "gagnant_classique_vs_tete_torch": gagnant,
            "verdict": verdict,
            "ecart_profond_moins_classique": round(profond - classique, 4),
            "ecart_profond_moins_top5_numpy": round(profond - top5, 4),
            "par_seed": par_seed,
        },
        "controles": {
            "fuite_ids": fuite_ids_total,
            "fuite_textes": fuite_textes_total,
            "fuite_zero": bool(fuite_ids_total == 0 and fuite_textes_total == 0),
            "etiquettes_permutees_test_moyen": perm_moy,
            "etiquettes_permutees_test_max": perm_max,
            "chute_etiquettes_permutees": round(profond - perm_moy, 4),
            "etiquettes_permutees_chutent": bool(perm_moy < profond - 0.1),
            "features_permutees_test_moyen": brut_moy,
            "features_permutees_chutent": bool(brut_moy < profond - 0.1),
            "bruit_features_test_moyen": bruit_moy,
            "bruit_features_chutent": bool(bruit_moy < profond - 0.1),
            "features_aleatoires_test_moyen": alea_moy,
            "features_aleatoires_chutent": bool(alea_moy < profond - 0.1),
            "refus": {
                "port_non_entraine": refus_non_entraine,
                "hors_domaine": refus_hors_domaine,
            },
        },
        "cout": {
            "appels_forward_total": modele.appels_forward,
            "appels_forward_features": extracteur.appels,
            "appels_forward_parite": modele.appels_parite,
            "hits_cache": extracteur.hits,
            "temps_chargement_s": getattr(modele, "temps_chargement_s", None),
            "temps_extraction_s": round(extracteur.temps_s, 4),
            "temps_entrainement_s": round(temps_entrainement_s, 4),
            "temps_total_s": round(time.perf_counter() - t_total, 4),
            "device": dev,
            "taille_fichier_octets": fichier_octets,
            "parametres": params,
        },
        "limites": [
            "modèle natif réel work/n2h/base-propre.drvm (11,8 M params, 6 blocs, bytes, "
            "fenêtre 256) ; corps 142M/bytes non testé, pas de tokenizer sous-mot",
            "features poolées sur 3 étages (pont, blocs, pensée) : last/moyenne/max, "
            "dimension 2016 ; toute l'information par position est résumée en 3 pools",
            "textes tronqués à 256 octets (début) : la fin du document est ignorée",
            "tête hors structure DRVM, attachée en aval ; pas de B13/T15, pas de tête "
            "écrite dans le conteneur natif",
            "corpus C3d réel borné (90 documents, 3 classes, sources locales) ou jouet C3c ; "
            "splits petits (45 train / 15 dev / 30 test par fold en C3d)",
            "Naïve Bayes classique sur les mêmes textes ; aucune autre sonde classique testée",
            "négatifs « poids aléatoires DRVM » simulés par bruit/permutation des features, "
            "pas par réinitialisation des poids du DRVM",
        ],
        "ce_qui_pourrait_etre_faux": [
            "parité torch/numpy f32 : écart mesuré seulement sur 3 prompts courts ; "
            "les chemins longs (>256 octets) glissent la fenêtre et ne sont pas comparés",
            "dimensions 2016 >> n_train : la tête MLP peut surapprendre ; arrêt anticipé "
            "sur un dev de 15 documents, estimation optimiste possible",
            "accuracy test moyenne sur 3 seeds/folds mais corpus réel = mêmes sources "
            "bornées (30 documents par classe), les classes sont lexicalement très séparées",
            "contrôle « bruit features » n'équivaut pas à des poids DRVM aléatoires : "
            "il mesure la sensibilité de la tête à la destruction des features, pas une "
            "récupération réelle avec un modèle non entraîné",
            "refus HORS_DOMAINE testé sur le domaine déclaré, pas sur un texte hors sujet",
            "si CUDA est indisponible, le nombre de séquences/config ne change pas mais "
            "le temps dépasse potentiellement 60 s (cache inter-seeds atténue)",
        ],
    }
    return sortie


def _ecrire_json_strict(chemin: pathlib.Path, donnees: dict) -> None:
    def _verifie(v, chemin_="racine"):
        if isinstance(v, float) and not math.isfinite(v):
            raise ValueError(f"flottant non fini dans {chemin_}")
        if isinstance(v, dict):
            for k, x in v.items():
                _verifie(x, f"{chemin_}.{k}")
        elif isinstance(v, (list, tuple)):
            for i, x in enumerate(v):
                _verifie(x, f"{chemin_}[{i}]")
    _verifie(donnees)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(donnees, ensure_ascii=False, indent=1,
                                 allow_nan=False) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T-2 : DRVM torch, features profondes, tête")
    ap.add_argument("--mesure", default=None, help="écrire le JSON de mesure")
    ap.add_argument("--drvm", default=DRVM_DEFAUT)
    ap.add_argument("--device", default="auto")
    ap.add_argument("--seeds", default="0,1,2")
    ap.add_argument("--n", type=int, default=90)
    ap.add_argument("--fenetre", type=int, default=FENETRE)
    ap.add_argument("--parite-seule", action="store_true")
    a = ap.parse_args(argv)
    if not TORCH_DISPONIBLE:
        print("torch absent", file=sys.stderr)
        return 2
    if a.parite_seule:
        chem = pathlib.Path(a.drvm)
        if not chem.is_absolute():
            chem = RACINE / chem
        modele = ModeleDRVMTorch.charger(chem, a.device)
        tenseurs, cfg, _ = charger_numpy(str(chem))
        print(json.dumps(parite(modele, tenseurs, cfg), ensure_ascii=False, indent=1))
        return 0
    seeds = tuple(int(x) for x in a.seeds.split(",") if x.strip())
    res = mesurer(a.drvm, a.device, seeds, a.n, a.fenetre)
    if a.mesure:
        _ecrire_json_strict(pathlib.Path(a.mesure), res)
    print(json.dumps({
        "schema": res["schema"],
        "parite_ok": res["parite"]["parite_ok"],
        "ecart_max_logits": res["parite"]["ecart_max_logits"],
        "device": res["dispositif"]["device"],
        "dim_features": res["dispositif"]["dim_features_profond"],
        "ab": {k: v["test_moyen"] for k, v in res["ab"]["methodes"].items()},
        "gagnant": res["ab"]["gagnant_classique_vs_tete_torch"],
        "verdict": res["ab"]["verdict"],
        "cout": res["cout"],
        "controles": res["controles"],
    }, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
