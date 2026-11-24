#!/usr/bin/env python3
"""bench_listes.py — le petit modèle natif qui teste l'ADRESSAGE des listes.

LA QUESTION. A5 a mesuré que le support d'une matrice entraînée est quasi i.i.d.
(écarts au plancher à 0,3 %, ordre à 0–2,5 %) : chercher une structure alignée
après coup est clos. La théorie ([`deux-entropies.md`](../docs/theorie/deux-entropies.md))
en tire la prescription : **imposer la structure dès l'init**. Ce banc la teste au
niveau des listes, avec le seul modèle qui permette de la mesurer proprement :
un **tout petit `drave-n0`** (octets, 4 blocs, FFN creux), dont les trois matrices
FFN (`gate`, `up`, `down`) sont vues comme des **listes d'adresses de largeur W**.

Les cinq variantes (toutes à même densité, mêmes fenêtres, même graine) :

  libre       aucun masque — la référence de qualité (non compressée)
  taille      dense, puis top-k à mi-parcours, puis réentraînement à masque fixe
              (le régime « découvrir puis imposer »)
  uniforme    masque tiré uniformément à l'init (le contrôle : même densité, pas de skew)
  hubs        h canaux PARTAGÉS par toutes les listes + queue uniforme (le préfixe)
  hubs_zipf   h canaux partagés + queue Zipf (le skew « riche », celui que Huffman aime)

Ce que l'on mesure, dans la monnaie du codec (`tools/codec_listes.py`) :
  - **bpb** (bits par octet) sur le `val.txt` épinglé — la qualité ;
  - le **coût exact du support** de chaque variante sous tous les codes
    (bitmap, écarts entropiques, Huffman absolu, blocs, préfixe + queue) ;
  - les **planchers** (binomial, marginal, avec hubs) pour situer chaque code.

La thèse falsifiable : *le préfixe imposé divise le coût du support, Huffman
absolu n'en voit rien, et le coût qualité du masque reste petit.* Si `hubs` perd
plus de bpb que le gain de bits ne le justifie, la thèse tombe — et le banc le
dit (`conclusion`).

Usage (rodage) :
  python3 tools/bench_listes.py --variantes libre uniforme hubs --densites 0.10 \
      --pas 300 --seq 128 --lot 8 --device cpu --sortie /tmp/bench.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import sys
import time

import numpy as np
import torch
import torch.nn.functional as F

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.codec_listes import resume_multi  # noqa: E402
from tools.native_model import NativeConfig, NativeModel, exporter_drvm  # noqa: E402
from tools.vdc import departs_vdc  # noqa: E402

CORPUS = "data/wiki_mix/propre/train.txt"
VAL = "data/wiki_mix/propre/val.txt"
EPINGLE = "reports/corpus-epingle.json"


# --------------------------------------------------------------------------- #
# 1. Données
# --------------------------------------------------------------------------- #


def charger(chemin: str, octets_max: int | None = None) -> torch.Tensor:
    with pathlib.Path(chemin).open("rb") as f:
        b = f.read() if octets_max is None else f.read(octets_max)
    if len(b) < 100_000:
        raise SystemExit(f"{chemin} : corpus trop court")
    return torch.frombuffer(bytearray(b), dtype=torch.uint8)


def empreinte(chemin: str, octets: int) -> str:
    with pathlib.Path(chemin).open("rb") as f:
        return hashlib.sha256(f.read(octets)).hexdigest()


def lot(data: torch.Tensor, n: int, seq: int, device: str, compteur: int):
    i = torch.tensor(departs_vdc(compteur, n, len(data) - seq - 1, seq), dtype=torch.long)
    x = torch.stack([data[j:j + seq] for j in i]).long().to(device)
    y = torch.stack([data[j + 1:j + seq + 1] for j in i]).long().to(device)
    return x, y


# --------------------------------------------------------------------------- #
# 2. Les masques — le cœur du banc
# --------------------------------------------------------------------------- #


def _choix_queue(reste: np.ndarray, k: int, mode: str, rng: np.random.Generator) -> np.ndarray:
    if k <= 0:
        return np.empty(0, dtype=np.int64)
    if mode == "uniforme":
        return rng.choice(reste, size=k, replace=False)
    if mode == "zipf":
        rangs = np.arange(1, reste.size + 1)
        p = 1.0 / rangs.astype(np.float64) ** 1.0
        p /= p.sum()
        return rng.choice(reste, size=k, replace=False, p=p)
    raise ValueError(mode)


def construire_masques(modele: NativeModel, variante: str, densite: float,
                       hub_frac: float, graine: int) -> dict[str, torch.Tensor]:
    """Rend les masques (W, d_model) par bloc, appliqués aux trois matrices FFN.

    Une liste = les canaux (axe large W = n_experts × expert_hidden) lus par une
    entrée (`gate`/`up`, listes efférentes) ou par une sortie (`down`, listes
    afférentes). Les hubs sont les MÊMES canaux dans les trois matrices d'un bloc :
    c'est un tronc partagé, pas un hasard de tirage.
    """
    cfg = modele.cfg
    W = cfg.n_experts * cfg.expert_hidden
    k = max(1, int(round(densite * W)))
    h = max(0, int(round(hub_frac * k))) if variante in ("hubs", "hubs_zipf") else 0
    # LOCALISATION : le masque porte-t-il sur l'ENTRÉE du FFN (gate/up) ou sur sa SORTIE
    # (down) ? Deux variantes, même densité, pour localiser l'effet du petit régime.
    cibles = {"uniforme_entree": {"gate", "up"}, "uniforme_sortie": {"down"}}.get(
        variante, {"gate", "up", "down"})
    rng = np.random.default_rng(graine * 1000 + 17)
    masques: dict[str, torch.Tensor] = {}
    for i in range(cfg.n_blocks):
        if variante == "uniforme":
            masque = np.zeros((W, cfg.d_model), dtype=np.float32)
            for j in range(cfg.d_model):
                masque[rng.choice(W, size=k, replace=False), j] = 1.0
        else:
            # Le préfixe H est PARTAGÉ (même canaux pour toutes les listes du bloc) ;
            # la queue est tirée PAR LISTE — sinon le support est identique partout
            # et il n'y a plus de queue à coder (le « hub » devient toute la liste).
            H = rng.choice(W, size=h, replace=False) if h else np.empty(0, dtype=np.int64)
            reste = np.setdiff1d(np.arange(W), H)
            mode = "zipf" if variante == "hubs_zipf" else "uniforme"
            masque = np.zeros((W, cfg.d_model), dtype=np.float32)
            for j in range(cfg.d_model):
                queue = _choix_queue(reste, k - H.size, mode, rng)
                masque[np.concatenate([H, queue]).astype(np.int64), j] = 1.0
        # ⚠️ le masque reste BINAIRE : le facteur d'échelle √(W/k) est appliqué
        # UNE fois à l'init (`echelle_init`), jamais à chaque pas — sinon il se
        # compose (×3,16 par pas, mesuré, et le modèle diverge en 15 pas).
        m = torch.from_numpy(masque)
        uns = torch.ones_like(m)
        masques[f"b{i}.gate"] = m if "gate" in cibles else uns
        masques[f"b{i}.up"] = m if "up" in cibles else uns
        masques[f"b{i}.down"] = m.T.contiguous() if "down" in cibles else uns.T.contiguous()
    return masques


def echelle_init(modele: NativeModel, densite: float, cibles=("gate", "up", "down")) -> None:
    """Remonte les poids conservés de √(W/k) UNE fois : même variance de sortie
    qu'un layer dense à l'init (le masque a supprimé une fraction d des entrées)."""
    W = modele.cfg.n_experts * modele.cfg.expert_hidden
    k = max(1, int(round(densite * W)))
    f = math.sqrt(W / k)
    with torch.no_grad():
        for bloc in modele.blocks:
            if "gate" in cibles:
                bloc.ffn.gate.weight.mul_(f)
            if "up" in cibles:
                bloc.ffn.up.weight.mul_(f)
            if "down" in cibles:
                bloc.ffn.down.weight.mul_(f)


def appliquer(modele: NativeModel, masques: dict[str, torch.Tensor]) -> None:
    with torch.no_grad():
        for i, bloc in enumerate(modele.blocks):
            bloc.ffn.gate.weight.mul_(masques[f"b{i}.gate"])
            bloc.ffn.up.weight.mul_(masques[f"b{i}.up"])
            bloc.ffn.down.weight.mul_(masques[f"b{i}.down"])


def top_k_par_liste(poids: torch.Tensor, k: int, axe: str) -> torch.Tensor:
    """Masque top-k par liste — le régime « découvrir » (post-hoc)."""
    w = poids.detach().abs()
    m = torch.zeros_like(w)
    if axe == "efferent":       # gate/up : (W, d) → une liste par colonne
        idx = torch.topk(w, k, dim=0).indices
        m.scatter_(0, idx, 1.0)
    else:                        # down : (d, W) → une liste par ligne
        idx = torch.topk(w, k, dim=1).indices
        m.scatter_(1, idx, 1.0)
    return m


# --------------------------------------------------------------------------- #
# 3. Entraînement et mesure
# --------------------------------------------------------------------------- #


def bpb(modele: NativeModel, data: torch.Tensor, seq: int, lot_n: int, device: str,
        n_lots: int = 6, compteur: int = 900_000) -> float:
    modele.eval()
    total, n = 0.0, 0
    with torch.no_grad():
        for j in range(n_lots):
            x, y = lot(data, lot_n, seq, device, compteur + j * lot_n)
            logits = modele(x)["logits"]
            total += float(F.cross_entropy(logits.reshape(-1, 256), y.reshape(-1),
                                           reduction="sum"))
            n += y.numel()
    return total / max(1, n) / math.log(2.0)


def entrainer(modele: NativeModel, train: torch.Tensor, val: torch.Tensor, a,
              masques: dict[str, torch.Tensor] | None, densite: float,
              pas_prune: int | None = None,
              ) -> tuple[float, list[dict]]:
    opt = torch.optim.AdamW(modele.parameters(), lr=a.lr, weight_decay=0.01)
    hist = []
    t0 = time.time()
    for pas in range(1, a.pas + 1):
        if pas_prune is not None and pas == pas_prune:
            # « taille » : on découvre les listes sur le modèle dense, puis on gèle.
            masques = {}
            W = modele.cfg.n_experts * modele.cfg.expert_hidden
            k = max(1, int(round(densite * W)))
            for i, bloc in enumerate(modele.blocks):
                # CHAQUE matrice a SA liste : prendre l'union des top-k de gate et
                # de up doublerait la densite (mesure : plancher 624 au lieu de 474)
                # et la variante ne serait plus a densite egale.
                masques[f"b{i}.gate"] = top_k_par_liste(bloc.ffn.gate.weight, k, "efferent")
                masques[f"b{i}.up"] = top_k_par_liste(bloc.ffn.up.weight, k, "efferent")
                masques[f"b{i}.down"] = top_k_par_liste(bloc.ffn.down.weight, k, "afferent")
            echelle_init(modele, densite)         # même échelle que les variantes imposées
            hist.append({"pas": pas, "evenement": "prune",
                         "bpb": bpb(modele, val, a.seq, a.lot, a.device, 2)})
        modele.train()
        x, y = lot(train, a.lot, a.seq, a.device, pas * a.lot)
        perte = F.cross_entropy(modele(x)["logits"].reshape(-1, 256), y.reshape(-1))
        opt.zero_grad()
        perte.backward()
        torch.nn.utils.clip_grad_norm_(modele.parameters(), 1.0)
        opt.step()
        if masques is not None:
            appliquer(modele, masques)
        if pas % max(1, a.pas // 4) == 0 or pas == 1:
            p = bpb(modele, val, a.seq, a.lot, a.device, 2)
            hist.append({"pas": pas, "bpb": p, "s": round(time.time() - t0, 1)})
            print(f"    pas {pas:5d} · bpb {p:.4f} · {time.time()-t0:.0f} s", flush=True)
    return bpb(modele, val, a.seq, a.lot, a.device, a.n_lots_eval), hist


# --------------------------------------------------------------------------- #
# 4. Extraction des listes et coût des codes
# --------------------------------------------------------------------------- #


def listes_du_modele(modele: NativeModel, variante: str, densite: float,
                     ) -> dict[str, list[list[np.ndarray]]]:
    """Les listes du FFN, GROUPÉES PAR BLOC — un hub est partagé à l'échelle d'un
    tenseur, pas du modèle : mesurer sur l'union des blocs dilue sa présence à 1/3
    et le fait disparaître (piège vérifié : « hubs détectés = 0 » sur une structure
    imposée à 100 %)."""
    cfg = modele.cfg
    W = cfg.n_experts * cfg.expert_hidden
    k = max(1, int(round(densite * W)))
    familles: dict[str, list[list[np.ndarray]]] = {"efferent": [], "afferent": []}
    with torch.no_grad():
        for bloc in modele.blocks:
            eff, aff = [], []
            for nom, axe in (("gate", "efferent"), ("up", "efferent"), ("down", "afferent")):
                w = getattr(bloc.ffn, nom).weight
                if variante in ("libre", "libre_echelle"):
                    m = (top_k_par_liste(w, k, axe) > 0).cpu().numpy()
                else:
                    m = (w.abs() > 0).cpu().numpy()
                if axe == "efferent":       # (W, d) : une liste par colonne
                    for j in range(m.shape[1]):
                        eff.append(np.flatnonzero(m[:, j]))
                else:                        # (d, W) : une liste par ligne
                    for j in range(m.shape[0]):
                        aff.append(np.flatnonzero(m[j]))
            familles["efferent"].append(eff)
            familles["afferent"].append(aff)
    return familles


def mesurer_codecs(modele: NativeModel, variante: str, densite: float) -> dict:
    fam = listes_du_modele(modele, variante, densite)
    W = modele.cfg.n_experts * modele.cfg.expert_hidden
    g_eff = sum(len(g) for g in fam["efferent"])
    g_aff = sum(len(g) for g in fam["afferent"])
    out = {
        "efferent": resume_multi(fam["efferent"], W, g_eff),
        "afferent": resume_multi(fam["afferent"], W, g_aff),
        "ffn_total": resume_multi(fam["efferent"] + fam["afferent"], W, g_eff + g_aff),
    }
    # Le détail par bloc (un codebook PAR TENSeUR : la borne stricte).
    out["par_bloc"] = []
    for i in range(len(fam["efferent"])):
        g = fam["efferent"][i] + fam["afferent"][i]
        r = resume_multi([g], W, len(g))
        out["par_bloc"].append({"bloc": i, "hubs_detectes": r["hubs_detectes"],
                                "bits_par_liste": {k: round(v, 2)
                                                   for k, v in r["bits_par_liste"].items()}})
    return {k: (v if k == "par_bloc" else {
        "n_listes": v["n_listes"], "largeur": v["largeur"], "nnz": v["nnz"],
        "densite": round(v["densite"], 4), "hubs_detectes": v["hubs_detectes"],
        "bits_par_liste": {k: round(x, 2) for k, x in v["bits_par_liste"].items()},
        "bits_total": {k: round(x, 1) for k, x in v["bits_total"].items()},
    }) for k, v in out.items()}


# --------------------------------------------------------------------------- #
# 5. Le programme
# --------------------------------------------------------------------------- #


def une_course(variante: str, densite: float, graine: int, train: torch.Tensor,
               val: torch.Tensor, a) -> dict:
    torch.manual_seed(graine)
    cfg = NativeConfig(d_model=a.dim, n_blocks=a.blocs, n_experts=a.experts,
                       expert_hidden=a.expert_hidden, top_k=min(2, a.experts), max_pos=a.seq + 1,
                       thought_steps=1, early_blocks=(0,))
    modele = NativeModel(cfg).to(a.device)
    masques = None
    pas_prune = None
    if variante in ("uniforme", "hubs", "hubs_zipf", "uniforme_entree", "uniforme_sortie"):
        masques = construire_masques(modele, variante, densite, a.hub_frac, graine)
        masques = {k: v.to(a.device) for k, v in masques.items()}
        appliquer(modele, masques)
        cibles = {"uniforme_entree": ("gate", "up"), "uniforme_sortie": ("down",)}.get(
            variante, ("gate", "up", "down"))
        echelle_init(modele, densite, cibles)
    elif variante == "libre_echelle":
        # LE CONTRÔLE MANQUANT : dense (aucun masque), mais à la MÊME échelle par poids que
        # les variantes masquées (×√(W/k)). Il sépare « l'effet du masque » de « l'effet de
        # l'initialisation » — sans lui, la campagne W=2 048 ne peut pas conclure sur la qualité.
        echelle_init(modele, densite)
    elif variante == "taille":
        pas_prune = max(2, a.pas // 2)
    t0 = time.time()
    p, hist = entrainer(modele, train, val, a, masques, densite, pas_prune)
    codecs = mesurer_codecs(modele, variante, densite)
    res = {
        "variante": variante, "densite": densite, "graine": graine, "pas": a.pas,
        "parametres": modele.nb_parametres(), "bpb": round(p, 5),
        "duree_s": round(time.time() - t0, 1), "hist": hist, "codecs": codecs,
    }
    if a.drvm and variante == a.drvm_variante:
        res["drvm"] = exporter_drvm(modele, a.drvm)
    if a.sauver:
        chemin = f"{a.sauver}/{variante}-d{densite}-g{graine}.pt"
        pathlib.Path(a.sauver).mkdir(parents=True, exist_ok=True)
        torch.save({"config": cfg.__dict__, "state": modele.state_dict()}, chemin)
        res["checkpoint"] = chemin
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--variantes", nargs="+",
                    default=["libre", "taille", "uniforme", "hubs", "hubs_zipf"])
    ap.add_argument("--densites", nargs="+", type=float, default=[0.10])
    ap.add_argument("--graines", nargs="+", type=int, default=[1])
    ap.add_argument("--pas", type=int, default=1500)
    ap.add_argument("--seq", type=int, default=192)
    ap.add_argument("--lot", type=int, default=16)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--dim", type=int, default=64)
    ap.add_argument("--blocs", type=int, default=4)
    ap.add_argument("--experts", type=int, default=4)
    ap.add_argument("--expert-hidden", type=int, default=512,
                    help="W = experts × expert_hidden : la largeur des listes")
    ap.add_argument("--hub-frac", type=float, default=0.5,
                    help="part du support portée par des canaux partagés (hubs)")
    ap.add_argument("--n-lots-eval", type=int, default=8)
    ap.add_argument("--octets-train", type=int, default=24_000_000)
    ap.add_argument("--octets-val", type=int, default=2_000_000)
    ap.add_argument("--corpus", default=CORPUS)
    ap.add_argument("--val", default=VAL)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--sortie", default="reports/listes-huffman.json")
    ap.add_argument("--drvm", default=None)
    ap.add_argument("--drvm-variante", default="hubs")
    ap.add_argument("--sauver", default=None,
                    help="dossier des points de contrôle (rejouer la mesure des codes "
                         "sans réentraîner)")
    a = ap.parse_args()

    train = charger(a.corpus, a.octets_train)
    val = charger(a.val, a.octets_val)
    pin = None
    if pathlib.Path(EPINGLE).exists():
        pin = json.loads(pathlib.Path(EPINGLE).read_text()).get("manifeste_sha256")
    print(f"  train {len(train)} o · val {len(val)} o · pin {pin} · {a.device}", flush=True)

    runs = []
    for variante in a.variantes:
        for densite in a.densites:
            for graine in a.graines:
                print(f"  {variante} d={densite} graine={graine}", flush=True)
                r = une_course(variante, densite, graine, train, val, a)
                runs.append(r)
                print(f"    bpb {r['bpb']:.4f} · hubs {r['codecs']['ffn_total']['hubs_detectes']}"
                      f" · hub_bitmap {r['codecs']['ffn_total']['bits_par_liste']['hub_bitmap']:.1f}"
                      f" · huffman {r['codecs']['ffn_total']['bits_par_liste']['huffman_abs']:.1f}"
                      f" bits/liste", flush=True)

    # Le verdict : la comparaison appariée, à densité égale.
    par_variante: dict[str, list[float]] = {}
    for r in runs:
        par_variante.setdefault(f"{r['variante']}@{r['densite']}", []).append(r["bpb"])
    conclusion = {}
    for cle, v in par_variante.items():
        conclusion[cle] = {"bpb_moyen": round(float(np.mean(v)), 5),
                           "bpb_ecart_type": round(float(np.std(v)), 5), "n": len(v)}
    ref = conclusion.get(f"libre@{a.densites[0]}", {}).get("bpb_moyen")

    res = {
        "schema": "drave.bench-listes", "version": 1,
        "date": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "corpus": {"train": a.corpus, "octets_train": len(train),
                   "sha256_train_tranche": empreinte(a.corpus, a.octets_train),
                   "val": a.val, "octets_val": len(val),
                   "sha256_val_tranche": empreinte(a.val, a.octets_val),
                   "epingle": pin},
        "config": {"dim": a.dim, "blocs": a.blocs, "experts": a.experts,
                   "expert_hidden": a.expert_hidden,
                   "largeur_listes": a.experts * a.expert_hidden,
                   "seq": a.seq, "lot": a.lot, "lr": a.lr, "pas": a.pas,
                   "hub_frac": a.hub_frac, "device": a.device},
        "runs": runs,
        "conclusion": {"bpb_par_variante": conclusion,
                       "reference_libre": ref,
                       "gain_bpb_libre": {k: round(v["bpb_moyen"] - ref, 5)
                                          for k, v in conclusion.items()} if ref else {}},
    }
    pathlib.Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.sortie).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(res["conclusion"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
