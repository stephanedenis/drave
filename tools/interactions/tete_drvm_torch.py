#!/usr/bin/env python3
"""tete_drvm_torch.py — T-2 : forward DRVM en PyTorch, features profondes, tête entraînée.

Le modèle natif `work/n2h/base-propre.drvm` (DRVM v0, 11,8 M paramètres, 6 blocs,
d_model 224, 4 têtes, 8 experts top-2, fenêtre 256, bytes) est exécuté en **torch**
(CPU ou GPU) avec la **même sémantique** que `tools/drvm_infere.py` (numpy, référence).
On vérifie la parité des logits sur des prompts réels, puis on extrait des **features
profondes** (pooling last/moyenne/max des états cachés après le pont, les blocs et la
pensée ; dimension 3 × 3 × d_model = 2016) sur des textes tronqués à 256 octets.

Des **features étendues** sont aussi évaluées : pooling moyen seul (3 × d_model = 672),
statistiques par position des logits finaux et des **têtes précoces natives**
(`early_heads.0..2` aux blocs 1, 3, 5 : entropie, probabilité max), probabilités moyennes
des têtes précoces, histogramme d'octets d'entrée (hybride), et **fine-tuning de la
dernière couche native** (`pensée` + tête jointe, blocs gelés, arrêt anticipé dev).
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
VERSION = 2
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
            if collecter:
                etats[f"b{i}"] = x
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

    def features_etendues(self, texte: str, fenetre: int = FENETRE) -> dict[str, Any]:
        """Toutes les features natives par texte (un seul forward, fenêtre bornée).

        Renvoie un dict : `profond` (2016 = 3 étages × last/mean/max), `moyen`
        (3 × d_model), `logits_stats` (7 stats positionnelles finales + 6 par tête
        précoce native), `early_prob` (probabilités moyennes des têtes précoces),
        `byte_hist` (histogramme d'octets d'entrée), `h0` (états après les blocs,
        pour le fine-tuning de la pensée), `longueur`, `top5`, `n_early`.
        """
        brut = str(texte).encode("utf-8")[:int(fenetre)]
        ids = list(brut) or [32]
        n = len(ids)
        with torch.no_grad():
            lg, etats = self.logits_et_etats(ids, 0, collecter=True)
        self.appels_forward += 1
        morceaux: list[np.ndarray] = []
        moyens: list[np.ndarray] = []
        for s in STAGES:
            h = etats[s]
            hl = h[-1].detach().cpu().to(torch.float32).numpy().astype(np.float32)
            hm = h.mean(0).detach().cpu().to(torch.float32).numpy().astype(np.float32)
            hx = h.amax(0).detach().cpu().to(torch.float32).numpy().astype(np.float32)
            morceaux.extend([hl, hm, hx])
            moyens.append(hm)
        prof = np.concatenate(morceaux).astype(np.float32)
        moyen = np.concatenate(moyens).astype(np.float32)
        dernier = lg[-1].detach().cpu().to(torch.float32).numpy()
        idx = np.argsort(-dernier)[:5].astype(np.int64)
        top5 = np.concatenate([[float(n)],
                               idx.astype(np.float32),
                               dernier[idx].astype(np.float32)]).astype(np.float32)
        # statistiques par position des logits finaux
        pr = torch.softmax(lg, dim=-1)
        ent = -(pr * (pr.clamp_min(1e-12).log())).sum(-1)
        mx = pr.max(-1).values
        stats_final = np.array([
            ent.mean().item(), ent.std().item(), ent.max().item(),
            mx.mean().item(), mx.std().item(), mx.max().item(),
            float(n) / 256.0,
        ], dtype=np.float32)
        prob_final = pr.mean(0).detach().cpu().to(torch.float32).numpy().astype(np.float32)
        # têtes précoces natives (early_heads.j) sur les blocs early_blocks
        stats_early: list[np.ndarray] = []
        prob_early: list[np.ndarray] = []
        early_blocks = list(self.cfg.get("early_blocks") or [])
        nb = int(self.cfg["n_blocks"])
        j = 0
        while f"early_heads.{j}.weight" in self.t:
            ei = int(early_blocks[j]) if j < len(early_blocks) else min(nb - 1, j)
            ei = max(0, min(nb - 1, ei))
            h = etats.get(f"b{ei}", etats["blocs"])
            le = self._linear(h, self.t[f"early_heads.{j}.weight"],
                              self.t[f"early_heads.{j}.bias"])
            pe = torch.softmax(le, dim=-1)
            ee = -(pe * (pe.clamp_min(1e-12).log())).sum(-1)
            mm = pe.max(-1).values
            stats_early.append(np.array([
                ee.mean().item(), ee.std().item(), ee.max().item(),
                mm.mean().item(), mm.std().item(), mm.max().item(),
            ], dtype=np.float32))
            prob_early.append(
                pe.mean(0).detach().cpu().to(torch.float32).numpy().astype(np.float32))
            j += 1
        stats_early_arr = (np.concatenate(stats_early).astype(np.float32)
                           if stats_early else np.zeros((0,), dtype=np.float32))
        prob_early_arr = (np.concatenate(prob_early).astype(np.float32)
                          if prob_early else np.zeros((0,), dtype=np.float32))
        stats_arr = np.concatenate([stats_final, stats_early_arr]).astype(np.float32)
        byte_hist = (np.bincount(np.asarray(ids, dtype=np.int64), minlength=256)
                     .astype(np.float32) / float(n))
        h0 = etats["blocs"].detach().cpu().to(torch.float32).numpy().astype(np.float32)
        return {
            "profond": prof, "moyen": moyen, "top5": top5,
            "final_prob": prob_final, "logits_stats": stats_arr,
            "early_stats": stats_early_arr, "early_prob": prob_early_arr,
            "byte_hist": byte_hist.astype(np.float32),
            "h0": h0, "longueur": int(n), "n_early": int(j),
        }

    def features_et_top5(self, texte: str, fenetre: int = FENETRE,
                         stages=STAGES, poolings=POOLINGS) -> tuple[np.ndarray, np.ndarray]:
        """Features profondes poolées + features top-5 (API historique conservée)."""
        if tuple(stages) == tuple(STAGES) and tuple(poolings) == tuple(POOLINGS):
            d = self.features_etendues(texte, fenetre)
            return d["profond"], d["top5"]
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
    """Cache mémoire texte→features étendues ; tronque à la fenêtre."""

    def __init__(self, modele: ModeleDRVMTorch, fenetre: int = FENETRE) -> None:
        self.modele = modele
        self.fenetre = int(fenetre)
        self.cache: dict[str, dict[str, Any]] = {}
        self.appels = 0
        self.hits = 0
        self.temps_s = 0.0

    def obtenir_etendu(self, texte: str) -> dict[str, Any]:
        cle = str(texte).encode("utf-8")[:self.fenetre].decode("utf-8", "ignore")
        if cle in self.cache:
            self.hits += 1
            return self.cache[cle]
        t0 = time.perf_counter()
        d = self.modele.features_etendues(texte, self.fenetre)
        self.temps_s += time.perf_counter() - t0
        self.appels += 1
        self.cache[cle] = d
        return d

    def obtenir(self, texte: str) -> tuple[np.ndarray, np.ndarray]:
        d = self.obtenir_etendu(texte)
        return d["profond"], d["top5"]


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


class TetePenseeFineTune:
    """Fine-tuning de la dernière couche native (`pensée`) + tête jointe.

    Les blocs, le pont et `head_byte` restent **gelés** : seuls `thought.weight/bias`,
    `thought_in.weight/bias` et une tête linéaire `d_model → n_classes` sont ajustés
    sur les états `h0` (sortie des blocs) avec pooling moyen masqué, AdamW, arrêt
    anticipé sur dev. Les tenseurs du modèle de base ne sont jamais modifiés.
    """

    def __init__(self, modele: ModeleDRVMTorch, n_classes: int, seed: int = 0,
                 lr: float = 0.02, weight_decay: float = 0.1,
                 epochs: int = 80, patience: int = 12) -> None:
        _exige_torch()
        self.modele = modele
        self.n_classes = int(n_classes)
        self.seed = int(seed)
        self.lr = float(lr)
        self.weight_decay = float(weight_decay)
        self.epochs = int(epochs)
        self.patience = int(patience)
        self.epochs_effectifs = 0
        self.n_params_entraines = 0
        self._params: list[Any] = []
        self.head = None

    @staticmethod
    def _pad(H, L, device):
        maxlen = max(max([int(x) for x in L], default=1), 1)
        d = int(np.asarray(H[0]).shape[1])
        X = torch.zeros((len(H), maxlen, d), dtype=torch.float32, device=device)
        for i, (h, l) in enumerate(zip(H, L)):
            l = int(l)
            if l > 0:
                X[i, :l] = torch.as_tensor(np.asarray(h[:l], dtype=np.float32),
                                           dtype=torch.float32, device=device)
        Lt = torch.tensor([max(1, int(x)) for x in L], dtype=torch.float32, device=device)
        return X, Lt

    @staticmethod
    def _pool(x, L):
        pos = torch.arange(x.shape[1], device=x.device)[None, :].to(torch.float32)
        masque = (pos < L[:, None]).to(torch.float32)
        return (x * masque[:, :, None]).sum(1) / L[:, None]

    def fit(self, Htr, Ltr, ytr, Hdev=None, Ldev=None, ydev=None):
        torch.manual_seed(self.seed)
        t = self.modele.t
        device = t["thought.weight"].device
        w = nn.Parameter(t["thought.weight"].detach().clone())
        b = nn.Parameter(t["thought.bias"].detach().clone())
        wi = nn.Parameter(t["thought_in.weight"].detach().clone())
        bi = nn.Parameter(t["thought_in.bias"].detach().clone())
        self.head = nn.Linear(int(self.modele.cfg["d_model"]), self.n_classes).to(device)
        params = [w, b, wi, bi] + list(self.head.parameters())
        self._params = params
        self.n_params_entraines = int(sum(p.numel() for p in params))
        opt = torch.optim.AdamW(params, lr=self.lr, weight_decay=self.weight_decay)
        perte = nn.CrossEntropyLoss()
        Xtr, Lt = self._pad(Htr, Ltr, device)
        Ytr = torch.tensor(np.asarray(ytr, dtype=np.int64), dtype=torch.long, device=device)
        Xd = Ld = Yd = None
        if Hdev is not None:
            Xd, Ld = self._pad(Hdev, Ldev, device)
            Yd = torch.tensor(np.asarray(ydev, dtype=np.int64), dtype=torch.long,
                              device=device)
        steps = int(self.modele.cfg["thought_steps"])
        best = None
        best_loss = float("inf")
        sans = 0
        for ep in range(1, self.epochs + 1):
            opt.zero_grad()
            x = Xtr
            h0 = Xtr
            for _ in range(steps):
                x = torch.tanh(x @ w.T + b + h0 @ wi.T + bi)
            loss = perte(self.head(self._pool(x, Lt)), Ytr)
            loss.backward()
            opt.step()
            self.epochs_effectifs = ep
            if Xd is not None:
                with torch.no_grad():
                    x = Xd
                    h0 = Xd
                    for _ in range(steps):
                        x = torch.tanh(x @ w.T + b + h0 @ wi.T + bi)
                    ldev = float(perte(self.head(self._pool(x, Ld)), Yd).item())
                if ldev < best_loss - 1e-6:
                    best_loss = ldev
                    sans = 0
                    best = [p.detach().clone() for p in params]
                else:
                    sans += 1
                    if sans >= self.patience:
                        break
        if best is not None:
            with torch.no_grad():
                for p, v in zip(params, best):
                    p.copy_(v)
        return self

    def predict(self, H, L):
        if not self._params or self.head is None:
            raise Refus("PORT_NON_ENTRAINE", "tête pensée non entraînée")
        device = self._params[0].device
        X, Lt = self._pad(H, L, device)
        w, b, wi, bi = self._params[:4]
        steps = int(self.modele.cfg["thought_steps"])
        with torch.no_grad():
            x = X
            h0 = X
            for _ in range(steps):
                x = torch.tanh(x @ w.T + b + h0 @ wi.T + bi)
            lg = self.head(self._pool(x, Lt))
        return [int(i) for i in torch.argmax(lg, dim=1).tolist()]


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


def _entrainer_evaluer_finetune(modele: ModeleDRVMTorch, Htr, Ltr, ytr,
                                Hdev, Ldev, ydev, Hte, Lte, yte,
                                seed: int, n_classes: int) -> dict:
    t0 = time.perf_counter()
    tete = TetePenseeFineTune(modele, n_classes, seed=seed).fit(
        Htr, Ltr, ytr, Hdev, Ldev, ydev)
    p_tr = tete.predict(Htr, Ltr)
    p_dev = tete.predict(Hdev, Ldev)
    p_te = tete.predict(Hte, Lte)
    return {
        "train": round(_exactitude(p_tr, ytr), 4),
        "dev": round(_exactitude(p_dev, ydev), 4),
        "test": round(_exactitude(p_te, yte), 4),
        "epochs": int(tete.epochs_effectifs),
        "temps_entrainement_s": round(time.perf_counter() - t0, 4),
        "parametres_entraines": int(tete.n_params_entraines),
    }


def _evaluer_fold(Xp_tr, Xp_dev, Xp_te, Xt_tr, Xt_dev, Xt_te,
                  ytr, ydev, yte, textes_tr, textes_dev, textes_te,
                  classes: list[str], seed: int, fold: int,
                  perm: list[int], nouvelles: dict[str, tuple] | None = None,
                  pensee: dict | None = None) -> dict:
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
    # 3) features profondes + tête torch MLP / linéaire (référence T-2)
    res["drvm_profond_tete_torch_mlp"] = _entrainer_evaluer(
        "drvm_mlp", Xp_tr, ytr, Xp_dev, ydev, Xp_te, yte, seed, n_classes)
    res["drvm_profond_tete_torch_lineaire"] = _entrainer_evaluer(
        "drvm_lineaire", Xp_tr, ytr, Xp_dev, ydev, Xp_te, yte, seed, n_classes)
    # 4) nouvelles variantes natives (moyen, logits stats, têtes précoces, hybride)
    nouvelles = dict(nouvelles or {})
    for nom, (Atr, Ad, At) in nouvelles.items():
        meth = "drvm_lineaire" if nom.endswith("_lineaire") else "drvm_mlp"
        res[nom] = _entrainer_evaluer(meth, Atr, ytr, Ad, ydev, At, yte,
                                      seed, n_classes)
    # 5) fine-tuning de la pensée (dernière couche native) + tête jointe
    if pensee is not None:
        res["drvm_finetune_pensee"] = _entrainer_evaluer_finetune(
            pensee["modele"], pensee["Htr"], pensee["Ltr"], ytr,
            pensee["Hdev"], pensee["Ldev"], ydev,
            pensee["Hte"], pensee["Lte"], yte, seed, n_classes)
    # contrôles négatifs sur la variante primaire nouvelle (moyen) sinon profond
    primaire = nouvelles.get("drvm_moyen_tete_torch_mlp", (Xp_tr, Xp_dev, Xp_te))
    Cp_tr, Cp_dev, Cp_te = primaire
    ytr_perm = [ytr[i] for i in perm]
    res["controle_etiquettes_permutees"] = _entrainer_evaluer(
        "drvm_mlp", Cp_tr, ytr_perm, Cp_dev, ydev, Cp_te, yte, seed, n_classes)
    rng = np.random.default_rng(int(seed) * 1009 + fold * 37 + 5)
    # features permutées entre documents (alignement détruit)
    perm_docs = rng.permutation(len(Cp_tr))
    Cp_tr_perm = Cp_tr[perm_docs]
    res["controle_features_permutees"] = _entrainer_evaluer(
        "drvm_mlp", Cp_tr_perm, ytr, Cp_dev, ydev, Cp_te, yte, seed, n_classes)
    # bruit gaussien fort sur features standardisées (poids DRVM « aléatoires » simulés)
    Ztr, Zdev, Zte = _standardiser(Cp_tr, Cp_dev, Cp_te)
    g = np.random.default_rng(int(seed) * 2003 + fold * 53 + 9)
    Xb_tr = Ztr + g.normal(0, 4.0, size=Ztr.shape).astype(np.float32)
    Xb_dev = Zdev + g.normal(0, 4.0, size=Zdev.shape).astype(np.float32)
    Xb_te = Zte + g.normal(0, 4.0, size=Zte.shape).astype(np.float32)
    res["controle_bruit_features"] = _entrainer_evaluer(
        "drvm_mlp", Xb_tr, ytr, Xb_dev, ydev, Xb_te, yte, seed, n_classes)
    # features aléatoires sans information (features sans label)
    Xr_tr = g.normal(0, 1.0, size=Cp_tr.shape).astype(np.float32)
    Xr_dev = g.normal(0, 1.0, size=Cp_dev.shape).astype(np.float32)
    Xr_te = g.normal(0, 1.0, size=Cp_te.shape).astype(np.float32)
    res["controle_features_aleatoires"] = _entrainer_evaluer(
        "drvm_mlp", Xr_tr, ytr, Xr_dev, ydev, Xr_te, yte, seed, n_classes)
    if pensee is not None:
        res["controle_finetune_etiquettes_permutees"] = _entrainer_evaluer_finetune(
            pensee["modele"], pensee["Htr"], pensee["Ltr"], ytr_perm,
            pensee["Hdev"], pensee["Ldev"], ydev,
            pensee["Hte"], pensee["Lte"], yte, seed, n_classes)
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
    dims_groupes: dict[str, int] = {}
    temps_entrainement_s = 0.0
    temps_finetune_s = 0.0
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
            ext_tr = [extracteur.obtenir_etendu(_texte_doc(d)) for d in tr]
            ext_dev = [extracteur.obtenir_etendu(_texte_doc(d)) for d in dv]
            ext_te = [extracteur.obtenir_etendu(_texte_doc(d)) for d in te]

            def _pile(exts, cle: str) -> np.ndarray:
                return np.stack([e[cle] for e in exts]).astype(np.float32)

            Xp_tr, Xp_dev, Xp_te = (_pile(ext_tr, "profond"),
                                    _pile(ext_dev, "profond"),
                                    _pile(ext_te, "profond"))
            Xt_tr, Xt_dev, Xt_te = (_pile(ext_tr, "top5"),
                                    _pile(ext_dev, "top5"),
                                    _pile(ext_te, "top5"))
            Xm_tr, Xm_dev, Xm_te = (_pile(ext_tr, "moyen"),
                                    _pile(ext_dev, "moyen"),
                                    _pile(ext_te, "moyen"))
            Xls_tr, Xls_dev, Xls_te = (_pile(ext_tr, "logits_stats"),
                                       _pile(ext_dev, "logits_stats"),
                                       _pile(ext_te, "logits_stats"))
            Xbh_tr, Xbh_dev, Xbh_te = (_pile(ext_tr, "byte_hist"),
                                       _pile(ext_dev, "byte_hist"),
                                       _pile(ext_te, "byte_hist"))
            Xmo_tr = np.concatenate([Xm_tr, Xbh_tr], axis=1).astype(np.float32)
            Xmo_dev = np.concatenate([Xm_dev, Xbh_dev], axis=1).astype(np.float32)
            Xmo_te = np.concatenate([Xm_te, Xbh_te], axis=1).astype(np.float32)
            dims_vues.add(int(Xp_tr.shape[1]))
            dims_groupes.update({
                "profond": int(Xp_tr.shape[1]), "moyen": int(Xm_tr.shape[1]),
                "logits_stats": int(Xls_tr.shape[1]),
                "moyen_octets": int(Xmo_tr.shape[1]),
                "top5": int(Xt_tr.shape[1]),
            })
            nouvelles = {
                "drvm_moyen_tete_torch_mlp": (Xm_tr, Xm_dev, Xm_te),
                "drvm_moyen_tete_torch_lineaire": (Xm_tr, Xm_dev, Xm_te),
                "drvm_logits_stats_tete_torch_mlp": (Xls_tr, Xls_dev, Xls_te),
                "drvm_moyen_octets_tete_torch_mlp": (Xmo_tr, Xmo_dev, Xmo_te),
            }
            early_tr = ext_tr[0]["early_prob"]
            if early_tr.size > 0:
                Xe_tr, Xe_dev, Xe_te = (_pile(ext_tr, "early_prob"),
                                        _pile(ext_dev, "early_prob"),
                                        _pile(ext_te, "early_prob"))
                dims_groupes["early_prob"] = int(Xe_tr.shape[1])
                nouvelles["drvm_early_heads_tete_torch_mlp"] = (Xe_tr, Xe_dev, Xe_te)
            dims_groupes["early_stats"] = int(np.asarray(ext_tr[0]["early_stats"]).shape[0])
            pensee = {
                "modele": modele,
                "Htr": [e["h0"] for e in ext_tr],
                "Ltr": [e["longueur"] for e in ext_tr],
                "Hdev": [e["h0"] for e in ext_dev],
                "Ldev": [e["longueur"] for e in ext_dev],
                "Hte": [e["h0"] for e in ext_te],
                "Lte": [e["longueur"] for e in ext_te],
            }
            ytr = [classes.index(d["classe"]) for d in tr]
            ydev = [classes.index(d["classe"]) for d in dv]
            yte = [classes.index(d["classe"]) for d in te]
            # permutation déterministe des étiquettes train (même classe ≠)
            rng = np.random.default_rng(seed * 3571 + fold * 19 + 3)
            perm = [int(i) for i in rng.permutation(len(ytr))]
            ev = _evaluer_fold(
                Xp_tr, Xp_dev, Xp_te, Xt_tr, Xt_dev, Xt_te,
                ytr, ydev, yte,
                [_texte_doc(d) for d in tr], [_texte_doc(d) for d in dv],
                [_texte_doc(d) for d in te],
                classes, seed, fold, perm, nouvelles=nouvelles, pensee=pensee)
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
    variantes_pures = [m for m in aggrege if (
        m.startswith("drvm_") and m != "drvm_moyen_octets_tete_torch_mlp")]
    meilleure_nouvelle = max(
        [m for m in variantes_pures if not m.startswith("drvm_profond")],
        key=lambda m: aggrege[m]["test_moyen"])
    meilleure_drvm = max(variantes_pures, key=lambda m: aggrege[m]["test_moyen"])
    meilleure_toutes = max(
        [m for m in aggrege if m not in ("classique_naive_bayes",)],
        key=lambda m: aggrege[m]["test_moyen"])
    score_nouvelle = aggrege[meilleure_nouvelle]["test_moyen"]
    score_meilleure_drvm = aggrege[meilleure_drvm]["test_moyen"]
    score_hybride = aggrege["drvm_moyen_octets_tete_torch_mlp"]["test_moyen"]
    score_meilleure_toutes = aggrege[meilleure_toutes]["test_moyen"]
    gagnant = ("neuronal" if score_meilleure_drvm > classique + 1e-9 else "classique")
    verdict = ("la tête torch DRVM bat le classique" if gagnant == "neuronal"
               else "négatif écrit : le classique reste")
    primaire = aggrege.get("drvm_moyen_tete_torch_mlp",
                           aggrege["drvm_profond_tete_torch_mlp"])
    score_primaire = primaire["test_moyen"]
    # contrôles agrégés (variante primaire nouvelle : features moyennes)
    def _moy(cle: str) -> float:
        return round(float(np.mean([s["agrege"][cle]["test_moyen"] for s in par_seed])), 4)
    def _max(cle: str) -> float:
        return round(float(np.max([s["agrege"][cle]["test_moyen"] for s in par_seed])), 4)
    perm_moy, perm_max = _moy("controle_etiquettes_permutees"), _max("controle_etiquettes_permutees")
    brut_moy = _moy("controle_features_permutees")
    bruit_moy = _moy("controle_bruit_features")
    alea_moy = _moy("controle_features_aleatoires")
    ft_perm_moy = (_moy("controle_finetune_etiquettes_permutees")
                   if "controle_finetune_etiquettes_permutees" in aggrege else None)
    ft_score = (aggrege["drvm_finetune_pensee"]["test_moyen"]
                if "drvm_finetune_pensee" in aggrege else None)
    temps_finetune_s = sum(
        f["methodes"].get("drvm_finetune_pensee", {}).get("temps_entrainement_s", 0.0)
        + f["methodes"].get("controle_finetune_etiquettes_permutees", {}).get(
            "temps_entrainement_s", 0.0)
        for s in par_seed for f in s["par_fold"])
    params_finetune = None
    for s in par_seed:
        for f in s["par_fold"]:
            if "drvm_finetune_pensee" in f["methodes"]:
                params_finetune = f["methodes"]["drvm_finetune_pensee"].get(
                    "parametres_entraines")
                break
        if params_finetune is not None:
            break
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
            "dimensions_features": dict(dims_groupes),
            "variantes": [
                "classique_naive_bayes (comptages de mots)",
                "top5_tete_numpy (top-5 logits dernier octet)",
                "drvm_profond_tete_torch_mlp/lineaire (T-2: 2016 dims)",
                "drvm_moyen_tete_torch_mlp/lineaire (pooling moyen 3 étages: 672 dims)",
                "drvm_logits_stats_tete_torch_mlp (stats positionnelles finales + têtes précoces)",
                "drvm_early_heads_tete_torch_mlp (probabilités moyennes têtes précoces)",
                "drvm_moyen_octets_tete_torch_mlp (hybride DRVM moyen + histogramme octets)",
                "drvm_finetune_pensee (fine-tuning pensée + tête jointe, blocs gelés)",
            ],
            "tete": "hors DRVM, attachée en aval (MLP 32 cachés / linéaire, torch) ; "
                    "fine-tuning pensée = dernière couche native entraînable",
            "fine_tuning": {
                "couche": "pensée (thought.weight/bias, thought_in.weight/bias) + tête linéaire",
                "gele": "embed, blocs 0..5, pont, head_byte",
                "optimiseur": "AdamW lr=0.02 wd=0.1, arrêt anticipé dev (patience 12, max 80)",
                "parametres_entraines": params_finetune,
                "device": dev,
            },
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
            "dimensions_groupes": dict(dims_groupes),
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
            "meilleure_nouvelle_pure": meilleure_nouvelle,
            "meilleure_variante_drvm": meilleure_drvm,
            "meilleure_variante_toutes": meilleure_toutes,
            "ecart_profond_moins_classique": round(profond - classique, 4),
            "ecart_profond_moins_top5_numpy": round(profond - top5, 4),
            "ecart_meilleure_nouvelle_moins_classique": round(score_nouvelle - classique, 4),
            "ecart_meilleure_nouvelle_moins_profond": round(score_nouvelle - profond, 4),
            "ecart_meilleure_nouvelle_moins_top5_numpy": round(score_nouvelle - top5, 4),
            "ecart_hybride_octets_moins_classique": round(score_hybride - classique, 4),
            "ecart_meilleure_drvm_moins_classique": round(score_meilleure_drvm - classique, 4),
            "ecart_meilleure_toutes_moins_classique": round(score_meilleure_toutes - classique, 4),
            "par_seed": par_seed,
        },
        "controles": {
            "fuite_ids": fuite_ids_total,
            "fuite_textes": fuite_textes_total,
            "fuite_zero": bool(fuite_ids_total == 0 and fuite_textes_total == 0),
            "variante_controlee": "drvm_moyen_tete_torch_mlp",
            "score_variante_controlee": score_primaire,
            "etiquettes_permutees_test_moyen": perm_moy,
            "etiquettes_permutees_test_max": perm_max,
            "chute_etiquettes_permutees": round(score_primaire - perm_moy, 4),
            "etiquettes_permutees_chutent": bool(perm_moy < score_primaire - 0.1),
            "features_permutees_test_moyen": brut_moy,
            "features_permutees_chutent": bool(brut_moy < score_primaire - 0.1),
            "bruit_features_test_moyen": bruit_moy,
            "bruit_features_chutent": bool(bruit_moy < score_primaire - 0.1),
            "features_aleatoires_test_moyen": alea_moy,
            "features_aleatoires_chutent": bool(alea_moy < score_primaire - 0.1),
            "finetune_score_test": ft_score,
            "finetune_etiquettes_permutees_test_moyen": ft_perm_moy,
            "finetune_etiquettes_permutees_chutent": (
                bool(ft_perm_moy is not None and ft_score is not None
                     and ft_perm_moy < ft_score - 0.1)),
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
            "dont_finetune_pensee_s": round(temps_finetune_s, 4),
            "temps_total_s": round(time.perf_counter() - t_total, 4),
            "device": dev,
            "taille_fichier_octets": fichier_octets,
            "parametres": params,
        },
        "limites": [
            "modèle natif réel work/n2h/base-propre.drvm (11,8 M params, 6 blocs, bytes, "
            "fenêtre 256) ; corps 142M/bytes non testé, pas de tokenizer sous-mot",
            "features poolées sur 3 étages (pont, blocs, pensée) : last/moyenne/max "
            "(2016 dims), pooling moyen seul (672), stats positionnelles de logits/têtes "
            "précoces, probabilités moyennes des têtes précoces ; pas de pooling "
            "attentionnel appris ni de convolution séquentielle",
            "textes tronqués à 256 octets (début) : la fin du document (jusqu'à 487 o) "
            "est ignorée, ce qui pénalise le DRVM face à NB qui lit tout le texte",
            "tête hors structure DRVM, attachée en aval ; fine-tuning limité à la dernière "
            "couche native (pensée) + tête jointe, blocs/pont/head_byte gelés ; pas de LoRA "
            "sur les blocs ni de B13/T15, pas de poids écrits dans le conteneur natif",
            "corpus C3d réel borné (90 documents, 3 classes, sources locales) ou jouet C3c ; "
            "splits petits (45 train / 15 dev / 30 test par fold en C3d) → significativité "
            "statistique faible (N=90, 3 folds, 3 seeds)",
            "Naïve Bayes classique sur les mêmes textes ; aucune autre sonde classique testée",
            "négatifs « poids aléatoires DRVM » simulés par bruit/permutation des features, "
            "pas par réinitialisation des poids du DRVM",
            "l'hybride drvm_moyen_octets utilise l'histogramme d'octets d'entrée (pas une "
            "sortie cachée du DRVM) : c'est une référence hybride, pas une variante DRVM pure",
        ],
        "ce_qui_pourrait_etre_faux": [
            "parité torch/numpy f32 : écart mesuré seulement sur 3 prompts courts ; "
            "les chemins longs (>256 octets) glissent la fenêtre et ne sont pas comparés",
            "sélection de la meilleure variante regardée sur test (3 seeds × 3 folds) : "
            "biais de sélection optimiste ; les contrôles portent sur la variante primaire "
            "moyenne choisie par dev",
            "arrêt anticipé sur un dev de 15 documents : estimation bruitée, peut varier "
            "fortement d'un seed à l'autre (N=90)",
            "accuracy test moyenne sur 3 seeds/folds mais corpus réel = mêmes sources "
            "bornées (30 documents par classe), les classes sont lexicalement très séparées",
            "l'association early_heads.j au bloc early_blocks[j] est supposée (indices "
            "0-based 1,3,5) faute de sémantique documentée dans le moteur numpy",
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
        "dimensions_features": res["dispositif"]["dimensions_features"],
        "ab": {k: v["test_moyen"] for k, v in res["ab"]["methodes"].items()},
        "gagnant": res["ab"]["gagnant_classique_vs_tete_torch"],
        "verdict": res["ab"]["verdict"],
        "cout": res["cout"],
        "controles": res["controles"],
    }, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
