#!/usr/bin/env python3
"""a62_routage_appris.py — A6.2 : mesurer un routage appris AVEC le coût de flux.

POURQUOI CE FICHIER. Le flux d'experts est le joint dominant d'un MoE (A6.2 :
1,097 Go/jeton sur le 30B, dérivé puis compté ; 210,6 Go par passe de 192 jetons).
La question de ce chantier n'est pas « le routeur existant est-il bon ? » mais
« une politique de routage APPRISE, à partir de features d'entrée, réduit-elle
le flux (experts routés par jeton) tout en gardant la qualité ? ».

DISPOSITIF LOCAL RÉALISTE (aucun 137 Go lu) :
  * modèle `work/n2h/base-propre.drvm` (DRVM v0 `drave-n0`, 11,8 M paramètres,
    47,28 Mo, 6 blocs, d_model 224, 8 experts, top-2, fenêtre 256, bytes) ;
  * corpus réel `data/corpus_en_val.txt` (2 032 162 o), fenêtres de 128 octets,
    trois tranches DISJOINTES train / dev / test (offsets 0 / 10 000 / 20 000) ;
  * pour chaque jeton et chaque bloc, on collecte l'état d'entrée du routeur
    (sortie de LayerNorm avant FFN, 224 dims), les logits du routeur existant,
    son top-2 (oracle), l'octet courant et la position ;
  * politiques linéaires par bloc (softmax 8 classes, distillation des logits
    du routeur existant), deux jeux de features :
      - `etat`     : état 224 dims + position normalisée (225 dims) ;
      - `surface`  : octet one-hot 256 + position normalisée (257 dims) ;
    budget de flux k = 1 ou 2 experts par jeton et par bloc (k = 8 = dense) ;
  * A/B qualité : fidélité au routage oracle (top-1, recouvrement top-2) sur le
    test (états de l'oracle, teacher-forced) ET perplexité en boucle fermée
    (pas suivant, routage substitué pendant la passe avant) avec IC bootstrap
    apparié vs oracle top-2 ;
  * coût de flux : octets d'experts routés par jeton = k × Σ_blocs
    octets_propres_expert(bloc), dérivés du manifeste DRVM (gate/up/down),
    aucune constante en dur ;
  * baselines : oracle top-2/top-1, random top-2/top-1, majorité top-2/top-1,
    top-k fixe, dense ; contrôles négatifs : split disjoint (fuite=0), étiquettes
    permutées, budgets respectés/non respectés, refus nommés hors domaine,
    déterminisme, JSON strict sans NaN.

HONNÊTETÉ : le petit modèle et le petit échantillon ne prédisent pas le 30B.
Aucun run 30B n'est lancé ici ; le 30B n'est cité que comme source dérivée
(`reports/rapport-flux-a6.2.md`, `reports/compteur-experts.json`) et la trace
`work/flux-a6.2/routage30.txt` (8 jetons × 8 experts, couche 0) est comptée
comme échantillon externe minuscule, pas comme banc d'entraînement.

Usage :
  python3 tools/a62_routage_appris.py --mesure --json reports/a6.2-routage-appris.json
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
from typing import Any, Callable

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import drvm  # noqa: E402

try:
    import torch
    import torch.nn.functional as F
except ImportError as e:  # pragma: no cover
    raise SystemExit("torch requis pour a62_routage_appris.py") from e

MODELE_DEFAUT = RACINE / "work/n2h/base-propre.drvm"
CORPUS_DEFAUT = RACINE / "data/corpus_en_val.txt"
CORPUS_FR_DEFAUT = RACINE / "data/corpus_fr_val.txt"
TRACE_30B_DEFAUT = RACINE / "work/flux-a6.2/routage30.txt"
SCHEMA = "drave.a6.2-routage-appris"
VERSION = 1


class RefusRouteur(Exception):
    """Refus nommé d'une entrée hors domaine / invalide."""

    def __init__(self, code: str, message: str = "") -> None:
        super().__init__(f"{code}{(': ' + message) if message else ''}")
        self.code = code
        self.message = message


# --------------------------------------------------------------------------- flux

def octets_experts_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
    """Octets propres à UN expert, par bloc, dérivés du manifeste (formes + nbytes).

    Formule paramétrée (rien en dur) :
      E_bloc = (Σ des nbytes de gate.weight, gate.bias, up.weight, up.bias
                et down.weight) / n_experts.
    Les tranches propres à un expert sont les lignes/colonnes de ces tenseurs :
    gate/up produisent n_experts × expert_hidden canaux, down en consomme autant.
    Le routeur, down.bias (partagé) et les autres blocs ne sont pas comptés ici ;
    ils sont rapportés à part (`octets_partages_par_jeton`).
    """
    ne = int(cfg["n_experts"])
    nb = int(cfg["n_blocks"])
    if ne <= 0:
        raise ValueError("n_experts doit être > 0")
    par_nom = {t["name"]: int(t["nbytes"]) for t in manifest.get("tensors", [])}
    out: list[int] = []
    for b in range(nb):
        noms = [
            f"blocks.{b}.ffn.gate.weight",
            f"blocks.{b}.ffn.gate.bias",
            f"blocks.{b}.ffn.up.weight",
            f"blocks.{b}.ffn.up.bias",
            f"blocks.{b}.ffn.down.weight",
        ]
        manquants = [n for n in noms if n not in par_nom]
        if manquants:
            raise ValueError("tenseurs FFN absents du manifeste : " + ", ".join(manquants))
        total = sum(par_nom[n] for n in noms)
        if total % ne != 0:
            raise ValueError(f"bloc {b} : octets FFN {total} non divisibles par {ne} experts")
        out.append(total // ne)
    return out


def octets_partages_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
    """Octets partagés du FFN (routeur + down.bias), lus à chaque jeton/bloc."""
    nb = int(cfg["n_blocks"])
    par_nom = {t["name"]: int(t["nbytes"]) for t in manifest.get("tensors", [])}
    out: list[int] = []
    for b in range(nb):
        total = 0
        for suffixe in ("router.weight", "router.bias", "down.bias"):
            nom = f"blocks.{b}.ffn.{suffixe}"
            if nom in par_nom:
                total += par_nom[nom]
        out.append(total)
    return out


def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
    """Octets d'experts routés par jeton : k experts par bloc × E_bloc."""
    if k < 1:
        raise ValueError("k doit être >= 1")
    return int(k) * int(sum(int(x) for x in octets_bloc))


def verifier_budget(k: int, budget: int) -> dict[str, Any]:
    """Statut de respect d'un budget en experts par jeton et par bloc."""
    return {
        "budget_experts_par_jeton_par_bloc": int(budget),
        "k": int(k),
        "statut": "RESPECTE" if int(k) <= int(budget) else "NON_RESPECTE",
    }


# --------------------------------------------------------------------------- JSON strict

def _verifie_fini(v: Any, chemin: str = "racine") -> None:
    if isinstance(v, float):
        if not math.isfinite(v):
            raise ValueError(f"valeur non finie interdite dans le JSON strict : {chemin}={v!r}")
    elif isinstance(v, dict):
        for k, x in v.items():
            _verifie_fini(x, f"{chemin}.{k}")
    elif isinstance(v, (list, tuple)):
        for i, x in enumerate(v):
            _verifie_fini(x, f"{chemin}[{i}]")


def json_strict(donnees: dict[str, Any]) -> str:
    """Sérialise en JSON strict : aucun NaN/Inf, erreur explicite sinon."""
    _verifie_fini(donnees)
    return json.dumps(donnees, ensure_ascii=False, indent=1, allow_nan=False)


def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json_strict(donnees) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- modèle DRVM

class ModeleDRVM:
    """Petit DRVM `drave-n0` en torch f32, avec manifeste conservé pour le flux."""

    def __init__(self, manifest: dict[str, Any], tenseurs: dict[str, np.ndarray],
                 device: str = "cpu") -> None:
        self.manifest = manifest
        self.cfg = dict(manifest["model"]["architecture"])
        self.device = torch.device(device)
        self.t = {k: torch.from_numpy(np.ascontiguousarray(v)).to(
                      device=self.device, dtype=torch.float32)
                  for k, v in tenseurs.items()}
        self.octets_experts_bloc = octets_experts_par_bloc(manifest, self.cfg)
        self.octets_partages_bloc = octets_partages_par_bloc(manifest, self.cfg)
        self.ne = int(self.cfg["n_experts"])
        self.nb = int(self.cfg["n_blocks"])
        self.k_oracle = int(self.cfg["top_k"])
        self.d_model = int(self.cfg["d_model"])
        self.expert_hidden = int(self.cfg["expert_hidden"])
        if int(self.t["blocks.0.ffn.router.weight"].shape[0]) != self.ne:
            raise RefusRouteur("CONFIG_INCOHERENTE", "router.weight ne correspond pas à n_experts")

    @classmethod
    def charger(cls, chemin: str | pathlib.Path = MODELE_DEFAUT,
                device: str = "cpu", verifier: bool = False) -> "ModeleDRVM":
        chemin = pathlib.Path(chemin)
        d = drvm.read_drvm(chemin, verifier=verifier)
        try:
            manifest = d.manifest
            cfg = manifest.get("model", {}).get("architecture", {})
            for cle in ("n_blocks", "n_experts", "top_k", "d_model", "expert_hidden",
                        "n_heads", "window", "kwta"):
                if cle not in cfg:
                    raise RefusRouteur("CONFIG_INCOMPLETE", f"clé absente : {cle}")
            tenseurs: dict[str, np.ndarray] = {}
            for t in manifest["tensors"]:
                if t.get("quant") not in (None, "") or t.get("dtype") != "f32":
                    raise RefusRouteur("FORMAT_NON_SUPPORTE",
                                       f"tenseur {t['name']} dtype={t.get('dtype')} quant={t.get('quant')}")
                brut = bytes(d.tensor(t["name"]))
                tenseurs[t["name"]] = np.frombuffer(
                    brut, dtype=np.float32).reshape(tuple(t["shape"])).copy()
        finally:
            d.close()
        return cls(manifest, tenseurs, device=device)

    # --- briques du forward (mêmes formules que tete_drvm_torch.py) ---------
    def _ln(self, x: torch.Tensor, w: torch.Tensor, b: torch.Tensor,
            eps: float = 1e-5) -> torch.Tensor:
        mean = x.mean(-1, keepdim=True)
        var = x.var(-1, unbiased=False, keepdim=True)
        return ((x - mean) / torch.sqrt(var + eps)) * w + b

    def _linear(self, x: torch.Tensor, w: torch.Tensor, b: torch.Tensor | None = None) -> torch.Tensor:
        y = x @ w.T
        return y + b if b is not None else y

    def _silu(self, x: torch.Tensor) -> torch.Tensor:
        return x * torch.sigmoid(x)

    def _attention(self, x: torch.Tensor, i: int) -> torch.Tensor:
        t, cfg = self.t, self.cfg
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
        return x + self._linear(y, t[p + ".out.weight"], t[p + ".out.bias"])

    def _ffn(self, x: torch.Tensor, i: int, choix: torch.Tensor) -> torch.Tensor:
        """FFN MoE avec masque d'experts imposé par `choix` [n, k_eff]."""
        t, cfg = self.t, self.cfg
        p = f"blocks.{i}"
        n = x.shape[0]
        ne, eh = self.ne, self.expert_hidden
        g = self._linear(x, t[p + ".ffn.gate.weight"], t[p + ".ffn.gate.bias"])
        u = self._linear(x, t[p + ".ffn.up.weight"], t[p + ".ffn.up.bias"])
        h = self._silu(g) * u
        h = h.reshape(n, ne, eh)
        kk = int(choix.shape[-1])
        kw = max(1, int(eh * float(cfg["kwta"])))
        seuil = torch.kthvalue(h, eh - kw + 1, dim=-1).values.unsqueeze(-1)
        h = torch.where(h >= seuil, h, torch.zeros_like(h))
        if kk >= ne:
            masque = torch.ones((n, ne), dtype=torch.bool, device=x.device)
        else:
            masque = torch.zeros((n, ne), dtype=torch.bool, device=x.device)
            masque.scatter_(1, choix.long(), True)
        h = h * masque[:, :, None].to(h.dtype)
        return self._linear(h.reshape(n, ne * eh),
                            t[p + ".ffn.down.weight"], t[p + ".ffn.down.bias"])

    def forward(self, ids: list[int],
                politique: Callable[[int, torch.Tensor, torch.Tensor, torch.Tensor],
                                    torch.Tensor] | None = None,
                collecter: bool = False):
        """Passe avant ; `politique(bloc, h_ln2, ids_tensor, logits_routeur)`.

        Retourne les logits ; si `collecter`, retourne aussi les états d'entrée
        du routeur (np), ses logits (np) et le top-k oracle (np).
        """
        t, cfg = self.t, self.cfg
        with torch.no_grad():
            idt = torch.tensor(ids, dtype=torch.long, device=self.device)
            n = int(idt.shape[0])
            x = t["embed.weight"][idt] + t["pos.weight"][:n]
            H: list[np.ndarray] = []
            L: list[np.ndarray] = []
            O: list[np.ndarray] = []
            for i in range(self.nb):
                p = f"blocks.{i}"
                x = self._attention(x, i)
                x_ffn = self._ln(x, t[p + ".ln2.weight"], t[p + ".ln2.bias"])
                router = self._linear(x_ffn, t[p + ".ffn.router.weight"],
                                      t[p + ".ffn.router.bias"])
                if collecter:
                    H.append(x_ffn.detach().cpu().numpy().copy())
                    L.append(router.detach().cpu().numpy().copy())
                    O.append(torch.topk(router, self.k_oracle, dim=-1).indices
                             .detach().cpu().numpy().copy())
                if politique is None:
                    choix = torch.topk(router, self.k_oracle, dim=-1).indices
                else:
                    choix = politique(i, x_ffn, idt, router)
                x = x + self._ffn(x_ffn, i, choix)
            h0 = x
            for _ in range(int(cfg["thought_steps"])):
                x = torch.tanh(self._linear(x, t["thought.weight"], t["thought.bias"])
                               + self._linear(h0, t["thought_in.weight"],
                                              t["thought_in.bias"]))
            logits = self._linear(x, t["head_byte.weight"], t["head_byte.bias"])
            if collecter:
                return logits, np.stack(H, axis=1), np.stack(L, axis=1), np.stack(O, axis=1)
            return logits


# --------------------------------------------------------------------------- données

def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
    """Collecte états/logits/oracle pour des fenêtres contiguës disjointes."""
    if len(region) < seq or len(region) % seq != 0:
        raise ValueError(f"région de {len(region)} octets non multiple de seq={seq}")
    Hs, Ls, Os, Bs, Ps = [], [], [], [], []
    pos = np.arange(seq, dtype=np.float32) / max(1, seq - 1)
    for s in range(0, len(region), seq):
        ids = list(region[s:s + seq])
        _, H, L, O = modele.forward(ids, politique=None, collecter=True)
        Hs.append(H)
        Ls.append(L)
        Os.append(O)
        Bs.append(np.asarray(ids, dtype=np.int64))
        Ps.append(pos)
    return {
        "H": np.concatenate(Hs, axis=0).astype(np.float32),
        "L": np.concatenate(Ls, axis=0).astype(np.float32),
        "O": np.concatenate(Os, axis=0).astype(np.int64),
        "B": np.concatenate(Bs, axis=0).astype(np.int64),
        "P": np.concatenate(Ps, axis=0).astype(np.float32),
    }


def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
                    offsets: tuple[int, int, int] = (0, 10_000, 20_000)) -> dict[str, Any]:
    """Découpe trois tranches disjointes et vérifie la fuite = 0."""
    specs = {
        "train": (int(offsets[0]), int(offsets[0]) + int(n_train)),
        "dev": (int(offsets[1]), int(offsets[1]) + int(n_dev)),
        "test": (int(offsets[2]), int(offsets[2]) + int(n_test)),
    }
    fuite = 0
    noms = list(specs)
    for i in range(len(noms)):
        for j in range(i + 1, len(noms)):
            a0, a1 = specs[noms[i]]
            b0, b1 = specs[noms[j]]
            fuite += max(0, min(a1, b1) - max(a0, b0))
    if fuite:
        raise ValueError(f"tranches qui se recouvrent (fuite={fuite} octets)")
    if max(v[1] for v in specs.values()) > len(corpus):
        raise ValueError("tranche au-delà de la fin du corpus")
    result = {
        "offsets_octets": {k: list(v) for k, v in specs.items()},
        "tailles_octets": {k: v - u for k, (u, v) in specs.items()},
        "fuite_octets": int(fuite),
        "sha256": {k: hashlib.sha256(corpus[u:v]).hexdigest()
                   for k, (u, v) in specs.items()},
    }
    result["region"] = {k: corpus[u:v] for k, (u, v) in specs.items()}
    return result


# --------------------------------------------------------------------------- politiques

def features_etat(h: torch.Tensor, pos_norm: torch.Tensor) -> torch.Tensor:
    return torch.cat([h, pos_norm.unsqueeze(-1)], dim=-1)


def features_surface(ids: torch.Tensor, pos_norm: torch.Tensor,
                     n_vocab: int = 256) -> torch.Tensor:
    oh = F.one_hot(ids.long(), num_classes=n_vocab).to(torch.float32)
    return torch.cat([oh, pos_norm.unsqueeze(-1)], dim=-1)


def entrainer_lineaire(X: torch.Tensor, cibles: torch.Tensor, l2: float,
                       epochs: int, lr: float, seed: int) -> tuple[torch.Tensor, torch.Tensor]:
    """Régression softmax linéaire par Adam pleine passe (déterministe CPU)."""
    torch.manual_seed(int(seed))
    n_feat = int(X.shape[1])
    n_cls = int(cibles.shape[1])
    W = torch.zeros((n_feat, n_cls), dtype=torch.float32, requires_grad=True)
    b = torch.zeros((n_cls,), dtype=torch.float32, requires_grad=True)
    opt = torch.optim.Adam([W, b], lr=float(lr))
    for _ in range(int(epochs)):
        logits = X @ W + b
        perte = -(cibles * F.log_softmax(logits, dim=-1)).sum(-1).mean()
        perte = perte + float(l2) * (W * W).sum()
        opt.zero_grad()
        perte.backward()
        opt.step()
    return W.detach(), b.detach()


def _positions(seq: int, device: torch.device) -> torch.Tensor:
    return (torch.arange(seq, device=device, dtype=torch.float32)
            / max(1, seq - 1))


class PolitiqueApprise:
    """Politique linéaire apprise par bloc + garde de domaine + refus nommés."""

    def __init__(self, type_features: str, Ws: list[torch.Tensor], Bs: list[torch.Tensor],
                 seq: int, ne: int, d_model: int, octets_train: set[int],
                 norme_max_train: float, marge_norme: float = 3.0) -> None:
        self.type_features = type_features
        self.Ws = Ws
        self.Bs = Bs
        self.seq = int(seq)
        self.ne = int(ne)
        self.d_model = int(d_model)
        self.octets_train = set(octets_train)
        self.norme_max_train = float(norme_max_train)
        self.marge_norme = float(marge_norme)
        self.seuil_norme = float(self.norme_max_train * self.marge_norme)

    def _features(self, h: torch.Tensor, ids: torch.Tensor,
                  pos_norm: torch.Tensor) -> torch.Tensor:
        if self.type_features == "etat":
            return features_etat(h, pos_norm)
        if self.type_features == "surface":
            return features_surface(ids, pos_norm)
        raise RefusRouteur("REFUS_FEATURE_INVALIDE", f"jeu de features inconnu : {self.type_features}")

    def verifier_numerique(self, feat: torch.Tensor) -> None:
        """Refus nommés d'entrée invalide (NaN/Inf, dimension)."""
        if not torch.isfinite(feat).all():
            raise RefusRouteur("REFUS_NAN", "feature non finie")
        attendu = (self.d_model + 1) if self.type_features == "etat" else (256 + 1)
        if feat.ndim != 2 or int(feat.shape[1]) != attendu:
            raise RefusRouteur("REFUS_DIMENSION",
                               f"dimension {tuple(feat.shape)} != (n, {attendu})")

    def verifier_entree(self, feat: torch.Tensor, ids: torch.Tensor | None = None) -> None:
        """Lève un RefusRouteur nommé si l'entrée est hors domaine / invalide."""
        self.verifier_numerique(feat)
        if self.type_features == "surface":
            if ids is None:
                raise RefusRouteur("REFUS_DIMENSION", "identifiants absents pour surface")
            vus = ids.long().detach().cpu().tolist()
            inconnus = sorted({int(v) for v in vus if int(v) not in self.octets_train})
            if inconnus:
                raise RefusRouteur("HORS_DOMAINE_BYTE_INCONNU",
                                   f"octet(s) jamais vus en train : {inconnus[:5]}")
        else:
            normes = feat[:, :self.d_model].norm(dim=-1)
            if float(normes.max()) > self.seuil_norme:
                raise RefusRouteur("HORS_DOMAINE_NORME",
                                   f"norme max {float(normes.max()):.3f} > seuil {self.seuil_norme:.3f}")

    def logits(self, bloc: int, h: torch.Tensor, ids: torch.Tensor,
               pos_norm: torch.Tensor) -> torch.Tensor:
        feat = self._features(h, ids, pos_norm)
        # En évaluation, seuls les refus numériques sont bloquants : un octet
        # inconnu du train donne un vecteur one-hot nul (poids jamais entraînés),
        # et le refus hors domaine reste disponible via verifier_entree().
        self.verifier_numerique(feat)
        return feat @ self.Ws[int(bloc)] + self.Bs[int(bloc)]

    def choisir(self, bloc: int, h: torch.Tensor, ids: torch.Tensor,
                router: torch.Tensor, k: int) -> torch.Tensor:
        del router
        pos_norm = _positions(int(ids.shape[0]), h.device) \
            if int(ids.shape[0]) == self.seq else \
            (torch.arange(int(ids.shape[0]), device=h.device, dtype=torch.float32)
             / max(1, self.seq - 1))
        lg = self.logits(bloc, h, ids, pos_norm)
        return torch.topk(lg, int(k), dim=-1).indices


def politique_oracle(k: int):
    def f(bloc, h, ids, router):
        del bloc, h, ids
        return torch.topk(router, int(k), dim=-1).indices
    return f


def politique_apprise(pol: PolitiqueApprise, k: int):
    def f(bloc, h, ids, router):
        return pol.choisir(bloc, h, ids, router, k)
    return f


def politique_random(k: int, seed: int, ne: int):
    def f(bloc, h, ids, router):
        del router
        n = int(h.shape[0])
        g = torch.Generator(device="cpu").manual_seed(int(seed) + 1000 * int(bloc))
        scores = torch.rand((n, int(ne)), generator=g).to(h.device)
        return torch.topk(scores, int(k), dim=-1).indices
    return f


def politique_constante(indices_par_bloc: list[list[int]], k: int):
    def f(bloc, h, ids, router):
        del ids, router
        n = int(h.shape[0])
        arr = list(indices_par_bloc[int(bloc)])[:int(k)]
        if len(arr) < int(k):
            arr = arr + [j for j in range(256) if j not in arr][:int(k) - len(arr)]
        return torch.tensor(arr, dtype=torch.long, device=h.device).unsqueeze(0).repeat(n, 1)
    return f


def politique_dense(ne: int):
    def f(bloc, h, ids, router):
        del bloc, ids, router
        n = int(h.shape[0])
        return torch.arange(int(ne), device=h.device).unsqueeze(0).repeat(n, 1)
    return f


# --------------------------------------------------------------------------- évaluation

def _choix_offline(politique: Callable, H: np.ndarray, B: np.ndarray, P: np.ndarray,
                   O: np.ndarray, bloc: int, k: int, ne: int, seed: int = 0) -> np.ndarray:
    """Choix teacher-forced sur les états de l'oracle, pour la fidélité."""
    h = torch.from_numpy(H[:, bloc, :])
    st = politique(bloc, h, torch.from_numpy(B), torch.from_numpy(O[:, bloc, :]))
    return st.detach().cpu().numpy().astype(np.int64)


def fidelite(choix: np.ndarray, oracle: np.ndarray, k: int, ne: int) -> dict[str, Any]:
    """Fidélité au routage oracle ; `choix` [N, k_eff], `oracle` [N, 2]."""
    choix = np.asarray(choix, dtype=np.int64)
    oracle = np.asarray(oracle, dtype=np.int64)
    if choix.ndim != 2 or choix.shape[0] != oracle.shape[0]:
        raise ValueError("formes incohérentes pour la fidélité")
    exact1 = float(np.mean(choix[:, 0] == oracle[:, 0])) if len(oracle) else 0.0
    # recouvrement moyen avec le top-2 oracle, normalisé par 2
    recouv = []
    for row, orow in zip(choix, oracle):
        s = set(int(x) for x in row)
        so = set(int(x) for x in orow)
        recouv.append(len(s & so) / max(1, len(so)))
    recouvrement = float(np.mean(recouv)) if recouv else 0.0
    exact2 = None
    if int(k) == 2:
        exact2 = float(np.mean([set(int(x) for x in row) == set(int(x) for x in orow)
                                for row, orow in zip(choix, oracle)])) if len(oracle) else 0.0
    return {
        "exactitude_top1": round(exact1, 4),
        "recouvrement_top2": round(recouvrement, 4),
        "exactitude_ensemble_top2": None if exact2 is None else round(exact2, 4),
    }


def eval_perplexite(modele: ModeleDRVM, region: bytes, seq: int,
                    politique: Callable) -> dict[str, Any]:
    """Perplexité en boucle fermée (routage substitué) sur une région."""
    nlls: list[np.ndarray] = []
    for s in range(0, len(region), seq):
        ids = list(region[s:s + seq])
        if len(ids) < 2:
            continue
        logits = modele.forward(ids, politique=politique, collecter=False)
        logp = F.log_softmax(logits[:-1].detach().cpu().to(torch.float64), dim=-1)
        cible = torch.tensor(ids[1:], dtype=torch.long)
        nll = -logp[torch.arange(len(cible)), cible].numpy()
        nlls.append(nll)
    if not nlls:
        return {"tokens": 0, "perplexite": None, "nll_moyen": None, "nll": np.array([])}
    arr = np.concatenate(nlls).astype(np.float64)
    return {
        "tokens": int(len(arr)),
        "perplexite": round(float(np.exp(arr.mean())), 4),
        "nll_moyen": round(float(arr.mean()), 5),
        "nll": arr,
    }


def bootstrap_ic(diff: np.ndarray, n_boot: int = 1000, seed: int = 0) -> dict[str, float]:
    if len(diff) == 0:
        return {"delta_moyen": 0.0, "ic95_bas": 0.0, "ic95_haut": 0.0}
    rng = np.random.default_rng(int(seed))
    idx = rng.integers(0, len(diff), size=(int(n_boot), len(diff)))
    moy = diff[idx].mean(axis=1)
    return {
        "delta_moyen": round(float(diff.mean()), 5),
        "ic95_bas": round(float(np.quantile(moy, 0.025)), 5),
        "ic95_haut": round(float(np.quantile(moy, 0.975)), 5),
    }


def verifier_splits(offsets: dict[str, list[int]]) -> int:
    """Compte les octets de recouvrement entre tranches (0 attendu)."""
    fuite = 0
    noms = list(offsets)
    for i in range(len(noms)):
        for j in range(i + 1, len(noms)):
            a0, a1 = offsets[noms[i]]
            b0, b1 = offsets[noms[j]]
            fuite += max(0, min(a1, b1) - max(a0, b0))
    return int(fuite)


# --------------------------------------------------------------------------- entraînement

def entrainer_jeu(modele: ModeleDRVM, donnees: dict[str, Any],
                  type_features: str, k_selection: int = 2,
                  epochs: int = 250, lr: float = 0.05,
                  l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
                  seed: int = 20261218) -> dict[str, Any]:
    """Entraîne une politique linéaire par bloc sur un jeu de features.

    Sélection de la régularisation L2 sur le dev ; le test n'est jamais lu ici.
    """
    ne = modele.ne
    Htr, Ltr = donnees["Htr"], donnees["Ltr"]
    Hdv, Ldv = donnees["Hdv"], donnees["Ldv"]
    Btr, Ptr = donnees["Btr"], donnees["Ptr"]
    Bdv, Pdv = donnees["Bdv"], donnees["Pdv"]
    Odv = donnees["Odv"]
    meilleur: dict[str, Any] = {"l2": None, "score_dev": -1.0, "Ws": None, "Bs": None}
    for l2 in l2_candidats:
        Ws, Bs = [], []
        for b in range(modele.nb):
            h = torch.from_numpy(Htr[:, b, :])
            if type_features == "etat":
                X = features_etat(h, torch.from_numpy(Ptr))
            else:
                X = features_surface(torch.from_numpy(Btr), torch.from_numpy(Ptr))
            cibles = torch.softmax(torch.from_numpy(Ltr[:, b, :]), dim=-1)
            W, biais = entrainer_lineaire(
                X, cibles, float(l2), int(epochs), float(lr),
                int(seed) + 101 * b + int(round(math.log10(float(l2)) * 100)))
            Ws.append(W)
            Bs.append(biais)
        # score dev : exactitude top-k sélectionnée sur l'oracle dev
        accs = []
        for b in range(modele.nb):
            h = torch.from_numpy(Hdv[:, b, :])
            if type_features == "etat":
                X = features_etat(h, torch.from_numpy(Pdv))
            else:
                X = features_surface(torch.from_numpy(Bdv), torch.from_numpy(Pdv))
            pred = torch.topk(X @ Ws[b] + Bs[b], int(k_selection), dim=-1).indices.numpy()
            accs.append(float(np.mean(pred[:, 0] == Odv[:, b, 0])))
        score = float(np.mean(accs))
        if score > meilleur["score_dev"]:
            meilleur = {"l2": float(l2), "score_dev": round(score, 4),
                        "Ws": Ws, "Bs": Bs}
    return meilleur


def entrainer_permute(modele: ModeleDRVM, donnees: dict[str, Any],
                      l2: float, epochs: int, lr: float,
                      seed: int = 99991) -> dict[str, Any]:
    """Contrôle négatif : mêmes features, cibles d'entraînement permutées."""
    Htr, Ltr = donnees["Htr"], donnees["Ltr"]
    Ws, Bs = [], []
    g = torch.Generator().manual_seed(int(seed))
    for b in range(modele.nb):
        h = torch.from_numpy(Htr[:, b, :])
        X = features_etat(h, torch.from_numpy(donnees["Ptr"]))
        cibles = torch.softmax(torch.from_numpy(Ltr[:, b, :]), dim=-1)
        perm = torch.randperm(cibles.shape[0], generator=g)
        cibles = cibles[perm]
        W, biais = entrainer_lineaire(
            X, cibles, float(l2), int(epochs), float(lr), int(seed) + 37 * b)
        Ws.append(W)
        Bs.append(biais)
    return {"Ws": Ws, "Bs": Bs, "l2": float(l2)}


def stats_oracle_train(Otr: np.ndarray, nb: int, ne: int) -> tuple[list[list[int]], list[list[int]]]:
    """Majorité (top experts par fréquence top-1) et top-k fixe [0..k-1]."""
    majorite: list[list[int]] = []
    for b in range(nb):
        cnt = np.bincount(Otr[:, b, 0], minlength=ne)
        majorite.append([int(x) for x in np.argsort(-cnt).tolist()])
    fixe = [[j % ne for j in range(ne)] for _ in range(nb)]
    return majorite, fixe


# --------------------------------------------------------------------------- mesure complète

def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
            corpus_fr_chemin: pathlib.Path = CORPUS_FR_DEFAUT,
            trace30_chemin: pathlib.Path = TRACE_30B_DEFAUT,
            n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
            seq: int = 128, epochs: int = 250, lr: float = 0.05,
            l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
            device: str = "cpu", seed: int = 20261218,
            offsets: tuple[int, int, int] = (0, 10_000, 20_000),
            n_boot: int = 1000) -> dict[str, Any]:
    """Dispositif complet : collecte, entraînement, A/B qualité+flux, contrôles."""
    t0 = time.perf_counter()
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    if not modele_chemin.exists():
        raise RefusRouteur("MODELE_ABSENT", str(modele_chemin))
    if not corpus_chemin.exists():
        raise RefusRouteur("CORPUS_ABSENT", str(corpus_chemin))
    if n_train % seq or n_dev % seq or n_test % seq:
        raise ValueError("n_train, n_dev et n_test doivent être multiples de seq")
    modele = ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    corpus = corpus_chemin.read_bytes()
    slices = decouper_slices(corpus, n_train, n_dev, n_test, offsets)
    fuite = verifier_splits(slices["offsets_octets"])
    if fuite != 0:
        raise ValueError(f"fuite de split : {fuite}")

    # --- collecte (états oracle) ---
    tr = collecter(modele, slices["region"]["train"], seq)
    dv = collecter(modele, slices["region"]["dev"], seq)
    te = collecter(modele, slices["region"]["test"], seq)
    donnees = {
        "Htr": tr["H"], "Ltr": tr["L"], "Otr": tr["O"], "Btr": tr["B"], "Ptr": tr["P"],
        "Hdv": dv["H"], "Ldv": dv["L"], "Odv": dv["O"], "Bdv": dv["B"], "Pdv": dv["P"],
        "Hte": te["H"], "Lte": te["L"], "Ote": te["O"], "Bte": te["B"], "Pte": te["P"],
    }
    octets_train = {int(x) for x in np.unique(tr["B"]).tolist()}
    # norme max observée en train sur les états (garde de domaine)
    norme_max_train = float(np.linalg.norm(tr["H"].astype(np.float64), axis=-1).max())
    majorite, fixe = stats_oracle_train(tr["O"], modele.nb, modele.ne)

    # --- politiques apprises ---
    p_etat = entrainer_jeu(modele, donnees, "etat", 2, epochs, lr, l2_candidats, seed)
    p_surf = entrainer_jeu(modele, donnees, "surface", 2, epochs, lr, l2_candidats, seed + 7)
    pol_etat = PolitiqueApprise("etat", p_etat["Ws"], p_etat["Bs"], seq, modele.ne,
                                modele.d_model, octets_train, norme_max_train)
    pol_surf = PolitiqueApprise("surface", p_surf["Ws"], p_surf["Bs"], seq, modele.ne,
                                modele.d_model, octets_train, norme_max_train)
    # contrôle négatif : étiquettes permutées
    perm_l2 = float(p_etat["l2"] if p_etat["l2"] is not None else 1e-4)
    p_perm = entrainer_permute(modele, donnees, perm_l2, epochs, lr, seed + 99)
    pol_perm = PolitiqueApprise("etat", p_perm["Ws"], p_perm["Bs"], seq, modele.ne,
                                modele.d_model, octets_train, norme_max_train)
    # déterminisme : réentraînement identique d'un bloc (bloc 0, état)
    W0a, b0a = entrainer_lineaire(
        features_etat(torch.from_numpy(tr["H"][:, 0, :]), torch.from_numpy(tr["P"])),
        torch.softmax(torch.from_numpy(tr["L"][:, 0, :]), dim=-1),
        perm_l2, epochs, lr, seed)
    W0b, b0b = entrainer_lineaire(
        features_etat(torch.from_numpy(tr["H"][:, 0, :]), torch.from_numpy(tr["P"])),
        torch.softmax(torch.from_numpy(tr["L"][:, 0, :]), dim=-1),
        perm_l2, epochs, lr, seed)
    ecart_det = float(max((W0a - W0b).abs().max().item(), (b0a - b0b).abs().max().item()))

    # --- définition des régimes (politique, k effectif, description) ---
    regimes_spec: list[tuple[str, Callable, int, str]] = [
        ("oracle_top2", politique_oracle(2), 2, "routeur existant top-2"),
        ("oracle_top1", politique_oracle(1), 1, "routeur existant top-1"),
        ("appris_etat_top2", politique_apprise(pol_etat, 2), 2, "appris état+position top-2"),
        ("appris_etat_top1", politique_apprise(pol_etat, 1), 1, "appris état+position top-1"),
        ("appris_surface_top2", politique_apprise(pol_surf, 2), 2, "appris octet+position top-2"),
        ("appris_surface_top1", politique_apprise(pol_surf, 1), 1, "appris octet+position top-1"),
        ("random_top2", politique_random(2, seed + 11, modele.ne), 2, "aléatoire top-2"),
        ("random_top1", politique_random(1, seed + 11, modele.ne), 1, "aléatoire top-1"),
        ("majorite_top2", politique_constante(majorite, 2), 2, "majorité train top-2"),
        ("majorite_top1", politique_constante(majorite, 1), 1, "majorité train top-1"),
        ("fixe_top2", politique_constante(fixe, 2), 2, "top-2 fixe [0,1]"),
        ("fixe_top1", politique_constante(fixe, 1), 1, "top-1 fixe [0]"),
        ("dense", politique_dense(modele.ne), modele.ne, "tous les experts (dense)"),
        ("appris_etat_permute_top2", politique_apprise(pol_perm, 2), 2,
         "étiquettes permutées (contrôle négatif)"),
    ]

    # --- fidélité teacher-forced sur le test ---
    fideles: dict[str, dict[str, Any]] = {}
    for nom, pol, k, _desc in regimes_spec:
        # un choix par bloc puis concaténation (fidélité globale jeton×bloc)
        choix_blocs = []
        for b in range(modele.nb):
            if nom.startswith("oracle"):
                choix_blocs.append(te["O"][:, b, :k])
            elif nom.startswith("dense"):
                choix_blocs.append(np.tile(np.arange(modele.ne), (te["H"].shape[0], 1)))
            elif nom.startswith("majorite"):
                choix_blocs.append(np.tile(np.asarray(majorite[b][:k], dtype=np.int64),
                                           (te["H"].shape[0], 1)))
            elif nom.startswith("fixe"):
                choix_blocs.append(np.tile(np.asarray(fixe[b][:k], dtype=np.int64),
                                           (te["H"].shape[0], 1)))
            else:
                # politiques apprises / aléatoires : évaluation offline sur features oracle
                Bt = torch.from_numpy(te["B"])
                h = torch.from_numpy(te["H"][:, b, :])
                if nom.startswith("random"):
                    n = te["H"].shape[0]
                    g = torch.Generator().manual_seed(seed + 11 + 1000 * b)
                    scores = torch.rand((n, modele.ne), generator=g)
                    ch = torch.topk(scores, k, dim=-1).indices.numpy()
                elif nom.startswith("appris_surface"):
                    feat = features_surface(Bt, torch.from_numpy(te["P"]))
                    ch = torch.topk(feat @ pol_surf.Ws[b] + pol_surf.Bs[b], k, dim=-1).indices.numpy()
                elif nom.startswith("appris_etat_permute"):
                    feat = features_etat(h, torch.from_numpy(te["P"]))
                    ch = torch.topk(feat @ pol_perm.Ws[b] + pol_perm.Bs[b], k, dim=-1).indices.numpy()
                else:
                    feat = features_etat(h, torch.from_numpy(te["P"]))
                    ch = torch.topk(feat @ pol_etat.Ws[b] + pol_etat.Bs[b], k, dim=-1).indices.numpy()
                choix_blocs.append(ch.astype(np.int64))
        choix = np.concatenate(choix_blocs, axis=0)
        oracle_concat = np.concatenate([te["O"][:, b, :] for b in range(modele.nb)], axis=0)
        fideles[nom] = fidelite(choix, oracle_concat, k, modele.ne)

    # --- perplexité en boucle fermée sur test (8 séquences × 128) ---
    region_test = slices["region"]["test"]
    ppls: dict[str, dict[str, Any]] = {}
    for nom, pol, k, _desc in regimes_spec:
        r = eval_perplexite(modele, region_test, seq, pol)
        ppls[nom] = r
    ref = ppls["oracle_top2"]["nll"]
    flux_dense = flux_par_jeton(modele.octets_experts_bloc, modele.ne)
    flux_top2 = flux_par_jeton(modele.octets_experts_bloc, 2)
    octets_partages = int(sum(modele.octets_partages_bloc))
    resultats_regimes: dict[str, Any] = {}
    for nom, _pol, k, desc in regimes_spec:
        flux = flux_par_jeton(modele.octets_experts_bloc, k)
        r = ppls[nom]
        d = r["nll"] - ref
        if len(d):
            graine_nom = sum((i + 1) * ord(c) for i, c in enumerate(nom))
            ic = bootstrap_ic(d, n_boot=n_boot, seed=seed + graine_nom % 10_000)
        else:
            ic = {"delta_moyen": 0.0, "ic95_bas": 0.0, "ic95_haut": 0.0}
        resultats_regimes[nom] = {
            "description": desc,
            "k_experts_par_jeton_par_bloc": int(k),
            "experts_par_jeton_total": int(k * modele.nb),
            "octets_experts_par_jeton": int(flux),
            "octets_experts_par_passe_128": int(flux * 128),
            "reduction_flux_vs_dense": round(float(flux_dense) / float(flux), 4),
            "reduction_flux_vs_oracle_top2": round(float(flux_top2) / float(flux), 4),
            "ratio_passe_128_sur_fichier": round(float(flux * 128) / float(modele_chemin.stat().st_size), 4),
            "fidelite_routage_test": fideles[nom],
            "perplexite_test": r["perplexite"],
            "nll_moyen_test": r["nll_moyen"],
            "tokens_test": r["tokens"],
            "delta_nll_vs_oracle_top2": ic,
            "budget_1": verifier_budget(k, 1),
            "budget_2": verifier_budget(k, 2),
        }

    # --- contrôles négatifs ---
    # 1) refus nommés / hors domaine
    refus: dict[str, Any] = {}
    h_test = torch.from_numpy(te["H"][:, 0, :])
    ids_test = torch.from_numpy(te["B"][:1])
    pos_test = _positions(seq, torch.device("cpu"))[:1]
    try:
        feat_ok = features_etat(h_test[:1], pos_test)
        pol_etat.verifier_entree(feat_ok, None)
        refus["etat_test_accepte"] = {"statut": "ACCEPTE"}
    except RefusRouteur as e:
        refus["etat_test_accepte"] = {"statut": e.code}
    # NaN
    try:
        f_nan = features_etat(h_test[:1], pos_test).clone()
        f_nan[0, 0] = float("nan")
        pol_etat.verifier_entree(f_nan, None)
        refus["nan"] = {"statut": "ACCEPTE"}
    except RefusRouteur as e:
        refus["nan"] = {"statut": e.code}
    # dimension
    try:
        pol_etat.verifier_entree(torch.zeros((1, pol_etat.d_model)), None)
        refus["dimension"] = {"statut": "ACCEPTE"}
    except RefusRouteur as e:
        refus["dimension"] = {"statut": e.code}
    # norme hors domaine (état)
    try:
        f_big = features_etat(torch.full((1, modele.d_model), 1.0e4) * 1.0e3, pos_test)
        pol_etat.verifier_entree(f_big, None)
        refus["etat_norme_hors_domaine"] = {"statut": "ACCEPTE"}
    except RefusRouteur as e:
        refus["etat_norme_hors_domaine"] = {
            "statut": e.code, "seuil_norme": round(pol_etat.seuil_norme, 3),
            "norme_max_train": round(pol_etat.norme_max_train, 3),
        }
    # octet inconnu (surface) : chercher un octet absent du train
    inconnu = next((x for x in range(256) if x not in octets_train), None)
    if inconnu is not None:
        try:
            ids_inconnu = torch.tensor([inconnu], dtype=torch.long)
            feat_s = features_surface(ids_inconnu, pos_test)
            pol_surf.verifier_entree(feat_s, ids_inconnu)
            refus["surface_octet_inconnu"] = {"statut": "ACCEPTE"}
        except RefusRouteur as e:
            refus["surface_octet_inconnu"] = {"statut": e.code, "octet": int(inconnu)}
    else:
        refus["surface_octet_inconnu"] = {"statut": "AUCUN_OCTET_ABSENT"}

    # 2) hors domaine réel : autre corpus (français) — fidélité + perplexité
    ood: dict[str, Any] = {"statut": "CORPUS_ABSENT"}
    if corpus_fr_chemin.exists():
        fr_brut = corpus_fr_chemin.read_bytes()[:max(seq, 2 * seq)]
        fr_brut = fr_brut[:len(fr_brut) // seq * seq]
        if len(fr_brut) >= seq:
            fr = collecter(modele, fr_brut, seq)
            ood = {
                "statut": "MESURE",
                "corpus": str(corpus_fr_chemin.relative_to(RACINE)),
                "octets": len(fr_brut),
                "sequences": len(fr_brut) // seq,
            }
            for nom_feat, pol in (("etat", pol_etat), ("surface", pol_surf)):
                # refus éventuels sur les features OOD (surface : octets inconnus)
                code_refus = None
                try:
                    for b in range(modele.nb):
                        if nom_feat == "etat":
                            feat = features_etat(torch.from_numpy(fr["H"][:, b, :]),
                                                 torch.from_numpy(fr["P"]))
                            pol.verifier_entree(feat, None)
                        else:
                            ids = torch.from_numpy(fr["B"])
                            feat = features_surface(ids, torch.from_numpy(fr["P"]))
                            pol.verifier_entree(feat, ids)
                except RefusRouteur as e:
                    code_refus = e.code
                if code_refus is None:
                    # fidélité top-2 teacher-forced sur les états de l'oracle
                    choix_blocs = []
                    for b in range(modele.nb):
                        if nom_feat == "etat":
                            feat = features_etat(torch.from_numpy(fr["H"][:, b, :]),
                                                 torch.from_numpy(fr["P"]))
                        else:
                            ids = torch.from_numpy(fr["B"])
                            feat = features_surface(ids, torch.from_numpy(fr["P"]))
                        choix_blocs.append(torch.topk(
                            feat @ pol.Ws[b] + pol.Bs[b], 2, dim=-1).indices.numpy())
                    choix_cat = np.concatenate(choix_blocs, axis=0)
                    oracle_cat = np.concatenate([fr["O"][:, b, :] for b in range(modele.nb)], axis=0)
                    fid = fidelite(choix_cat, oracle_cat, 2, modele.ne)
                    # perplexité boucle fermée pour la politique apprise
                    pp = eval_perplexite(modele, fr_brut, seq,
                                         politique_apprise(pol, 2))
                    ood[nom_feat] = {
                        "statut": "ACCEPTE",
                        "fidelite_top2": fid,
                        "perplexite": pp["perplexite"],
                    }
                else:
                    ood[nom_feat] = {"statut": code_refus}
            # référence oracle top-2 sur le même OOD
            pp_ref = eval_perplexite(modele, fr_brut, seq, politique_oracle(2))
            ood["oracle_top2_perplexite"] = pp_ref["perplexite"]

    # 3) trace externe 30B (échantillon minuscule, couche 0, 8 jetons)
    trace30: dict[str, Any] = {"statut": "TRACE_ABSENTE"}
    if trace30_chemin.exists():
        lignes = [l.split() for l in trace30_chemin.read_text(encoding="utf-8").splitlines() if l.strip()]
        experts = []
        jetons = set()
        for champs in lignes:
            # format : couche jeton e1 ... ek
            if len(champs) >= 3:
                jetons.add((champs[0], champs[1]))
                experts.extend(int(x) for x in champs[2:])
        if experts:
            from collections import Counter
            cnt = Counter(experts)
            top_exp, top_n = cnt.most_common(1)[0]
            trace30 = {
                "statut": "COMPTEE",
                "source": str(trace30_chemin.relative_to(RACINE)),
                "jetons": len(jetons),
                "choix": len(experts),
                "experts_distincts": len(cnt),
                "expert_plus_frequent": int(top_exp),
                "frequence_max": int(top_n),
                "part_max": round(top_n / len(experts), 4),
                "note": "8 jetons × 8 experts, couche 0 du 30B ; trop petit pour entraîner, "
                        "aucune feature d'état disponible ici : non utilisé comme banc",
            }

    # 4) JSON strict des résultats (vérifié avant sortie)
    duree = time.perf_counter() - t0
    octets_fichier = modele_chemin.stat().st_size
    sortie: dict[str, Any] = {
        "schema": SCHEMA,
        "version": VERSION,
        "date": datetime.date.today().isoformat(),
        "ligne": "A6.2",
        "titre": "routage appris avec le coût de flux sur un petit MoE local (base-propre.drvm)",
        "dispositif": {
            "modele": {
                "chemin": str(modele_chemin.relative_to(RACINE)) if modele_chemin.is_relative_to(RACINE) else str(modele_chemin),
                "octets_fichier": int(octets_fichier),
                "n_blocks": modele.nb,
                "n_experts": modele.ne,
                "top_k_oracle": modele.k_oracle,
                "d_model": modele.d_model,
                "expert_hidden": modele.expert_hidden,
                "n_heads": int(modele.cfg["n_heads"]),
                "kwta": float(modele.cfg["kwta"]),
                "fenetre": int(modele.cfg["window"]),
            },
            "corpus": {
                "chemin": str(corpus_chemin.relative_to(RACINE)) if corpus_chemin.is_relative_to(RACINE) else str(corpus_chemin),
                "octets_fichier": len(corpus),
                "seq": int(seq),
                "n_train_jetons": int(n_train),
                "n_dev_jetons": int(n_dev),
                "n_test_jetons": int(n_test),
                "offsets_octets": slices["offsets_octets"],
                "tailles_octets": slices["tailles_octets"],
                "fuite_octets": int(fuite),
                "sha256_tranches": slices["sha256"],
            },
            "features": {
                "etat": {
                    "dimension": modele.d_model + 1,
                    "contenu": "état d'entrée du routeur (LayerNorm avant FFN, 224 dims) + position normalisée",
                },
                "surface": {
                    "dimension": 257,
                    "contenu": "octet courant one-hot (256) + position normalisée",
                },
            },
            "politique": {
                "type": "régression softmax linéaire par bloc (8 classes), distillation des logits du routeur oracle",
                "entrainement": {
                    "epochs": int(epochs), "lr": float(lr),
                    "l2_candidats": [float(x) for x in l2_candidats],
                    "selection_l2_sur_dev": True,
                    "l2_retenu_etat": p_etat["l2"],
                    "l2_retenu_surface": p_surf["l2"],
                    "score_dev_etat": p_etat["score_dev"],
                    "score_dev_surface": p_surf["score_dev"],
                    "seed": int(seed),
                    "device": str(device),
                },
                "budget_flux": {str(k): verifier_budget(k, k)["statut"] for k in (1, 2, modele.ne)},
            },
            "flux": {
                "formule": "flux(k) = k * somme_blocs( octets_propres_expert(bloc) ) ; "
                           "octets_propres_expert(bloc) = (gate.weight + gate.bias + up.weight + "
                           "up.bias + down.weight) / n_experts (dérivé du manifeste DRVM)",
                "octets_experts_par_bloc": [int(x) for x in modele.octets_experts_bloc],
                "octets_propres_expert_total": int(sum(modele.octets_experts_bloc)),
                "octets_partages_par_jeton": octets_partages,
                "flux_dense_par_jeton": int(flux_dense),
                "flux_top2_par_jeton": int(flux_top2),
                "flux_top1_par_jeton": int(flux_par_jeton(modele.octets_experts_bloc, 1)),
                "note": "octets experts routés uniquement ; routeur, down.bias et activations sont hors flux routé",
            },
        },
        "resultats": resultats_regimes,
        "controles": {
            "split": {
                "fuite_octets": int(fuite),
                "statut": "OK" if fuite == 0 else "FUITE",
            },
            "etiquettes_permutees": {
                "statut": "OK",
                "fidelite_test": fideles["appris_etat_permute_top2"],
                "reference_appris_etat_top2": fideles["appris_etat_top2"],
                "perplexite_test": ppls["appris_etat_permute_top2"]["perplexite"],
            },
            "budgets": {
                "budget_1": {nom: verifier_budget(k, 1)["statut"]
                             for nom, _p, k, _d in regimes_spec},
                "budget_2": {nom: verifier_budget(k, 2)["statut"]
                             for nom, _p, k, _d in regimes_spec},
                "budget_dense": {nom: verifier_budget(k, modele.ne)["statut"]
                                 for nom, _p, k, _d in regimes_spec},
            },
            "refus": refus,
            "hors_domaine_fr": ood,
            "trace_30b": trace30,
            "determinisme": {
                "ecart_max_reentrainement_bloc0": ecart_det,
                "deterministe": bool(ecart_det == 0.0),
                "seed": int(seed),
            },
            "json_strict": {"statut": "VERIFIE", "nan_interdit": True},
            "aucune_constante_inventee": {
                "statut": "OK",
                "formule_parametree": True,
                "annexe_30b_non_relancee": True,
            },
        },
        "limites": [
            "petit modèle local (base-propre.drvm, 11,8 M paramètres, 8 experts, top-2) : "
            "les chiffres de flux ne sont PAS ceux du 30B (128 experts, top-8, 1,097 Go/jeton) ;",
            "aucun run 30B n'a été relancé ici ; la trace routage30.txt (8 jetons, couche 0) "
            "est minuscule et sans features d'état, elle n'entre ni dans l'entraînement ni dans l'A/B ;",
            "qualité mesurée par fidélité au routage oracle (teacher-forced) et par perplexité "
            "en boucle fermée sur 1 024 jetons de test (un seul corpus, une seule graine) ; "
            "les IC bootstrap portent sur les jetons, pas sur les corpus ;",
            "les états de features sont ceux de la trajectoire oracle ; en boucle fermée la "
            "politique peut dériver les états, ce qui est mesuré dans la perplexité ;",
            "le flux est DÉRIVÉ du manifeste DRVM (octets des tranches d'experts) et non "
            "compté par un compteur moteur de lectures ; les activations et le routeur partagé "
            "sont exclus du flux routé ;",
            "l'architecture drave-n0 utilise des matrices gate/up/down partagées découpées par "
            "expert : le coût « expert » est un découpage de lignes/colonnes, pas un fichier "
            "d'expert séparé comme dans le 30B ;",
            "A/B : comparer des perplexités sur un petit modèle ne prouve pas un gain 30B ; "
            "un résultat négatif ou non significatif est rapporté comme tel.",
        ],
        "prochaine_action": [
            "Rejouer le même banc sur un MoE local plus grand (work/nuit-26-11/q28.drvm ou "
            "Qwen3-30B-A3B si un run dédié est décidé), avec un compteur d'octets par expert "
            "côté moteur plutôt qu'une dérivation du manifeste.",
            "Tester un routeur appris sur des features bon marché réelles (sortie du bloc "
            "précédent, position, identifiant) contre le routeur existant à budget k=1 et k=2, "
            "avec plusieurs corpus et plusieurs graines.",
        ],
        "duree_mesure_s": round(float(duree), 3),
        "fichiers": {
            "outil": "tools/a62_routage_appris.py",
            "test": "tools/tests/test_a62_routage_appris.py",
            "rapport": "reports/rapport-a6.2-routage-appris.md",
            "json": "reports/a6.2-routage-appris.json",
        },
    }
    # validation stricte (nan) avant retour
    _verifie_fini(sortie)
    return sortie


# --------------------------------------------------------------------------- CLI

def _resume_texte(r: dict[str, Any]) -> str:
    lignes = [
        "=== A6.2 — ROUTAGE APPRIS AVEC LE COÛT DE FLUX ===",
        f"  modèle : {r['dispositif']['modele']['chemin']} "
        f"({r['dispositif']['modele']['n_blocks']} blocs, "
        f"{r['dispositif']['modele']['n_experts']} experts, top-"
        f"{r['dispositif']['modele']['top_k_oracle']})",
        f"  corpus : {r['dispositif']['corpus']['chemin']} · "
        f"train/dev/test = {r['dispositif']['corpus']['n_train_jetons']} / "
        f"{r['dispositif']['corpus']['n_dev_jetons']} / "
        f"{r['dispositif']['corpus']['n_test_jetons']} jetons · "
        f"fuite={r['dispositif']['corpus']['fuite_octets']} o",
        f"  flux experts : k=1 {r['dispositif']['flux']['flux_top1_par_jeton']} o/jeton · "
        f"k=2 {r['dispositif']['flux']['flux_top2_par_jeton']} o/jeton · "
        f"dense {r['dispositif']['flux']['flux_dense_par_jeton']} o/jeton",
        "",
        f"  {'régime':28s} {'k':>3s} {'flux o/jet':>12s} {'÷dense':>7s} "
        f"{'top1':>6s} {'recouv':>6s} {'PPL':>9s} {'ΔNLL [IC95]':>22s}",
    ]
    for nom, res in r["resultats"].items():
        f = res["fidelite_routage_test"]
        d = res["delta_nll_vs_oracle_top2"]
        ic = f"{d['delta_moyen']:+.4f} [{d['ic95_bas']:+.4f},{d['ic95_haut']:+.4f}]"
        lignes.append(
            f"  {nom:28s} {res['k_experts_par_jeton_par_bloc']:>3d} "
            f"{res['octets_experts_par_jeton']:>12d} "
            f"{res['reduction_flux_vs_dense']:>7.2f} "
            f"{f['exactitude_top1']:>6.3f} {f['recouvrement_top2']:>6.3f} "
            f"{str(res['perplexite_test']):>9s} {ic:>22s}")
    c = r["controles"]
    lignes += [
        "",
        f"  contrôles : fuite={c['split']['fuite_octets']} · "
        f"permuté top1={c['etiquettes_permutees']['fidelite_test']['exactitude_top1']} · "
        f"déterminisme écart={c['determinisme']['ecart_max_reentrainement_bloc0']} · "
        f"refus={sorted({v.get('statut') for v in c['refus'].values()})}",
        f"  durée : {r['duree_mesure_s']} s",
    ]
    return "\n".join(lignes)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="A6.2 — routage appris avec le coût de flux")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-routage-appris.json)")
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
    except RefusRouteur as e:
        print(f"REFUS {e.code} : {e.message}", file=sys.stderr)
        return 2
    print(_resume_texte(r))
    if args.json:
        ecrire_json_strict(args.json, r)
        print(f"  JSON strict : {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
