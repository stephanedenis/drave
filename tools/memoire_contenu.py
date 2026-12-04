#!/usr/bin/env python3
"""memoire_contenu.py — la mémoire d'un CONTENU, pas d'un scalaire : le modèle retient-il un jeton ?

POURQUOI. `memoire_travail.py` mesure la mémoire d'un **scalaire** injecté sur un canal : r 0,891 à
un pas, 0,593 à deux, 0,084 à huit, et le tampon lit k=8 à 0,945. La question qui reste est celle du
**contenu** : un jeton (16 classes) se lit-il aussi loin qu'un scalaire ? Un scalaire est
unidimensionnel et peut « fuiter » par n'importe quelle direction de l'état ; un contenu est
16-dimensionnel et demande un code plus précis. C'est le pas vers R2.1 : la mémoire de travail utile
retient des **entités**, pas des amplitudes.

LE DISPOSITIF. À chaque pas t, l'entrée est l'embarquement d'un **jeton tiré uniformément parmi 16**
(pas de jeton de base). On lit l'état caché h[t] et on ajuste un classifieur linéaire (moindres
carrés vers les 16 indicatrices) sur la **première moitié** de la séquence, mesuré sur la **seconde** :
exactitude top-1, hasard **1/16 = 6,25 %**. Trois bras :
  · **gelé** : la sonde seule, sans entraînement ;
  · **entraîné** : LoRA (rang 8) + classifieur appris ensemble ;
  · **tampon** : le jeton d'il y a k pas est **ajouté à l'entrée** du pas courant (contrôle positif).
Et un **nul du banc** : classifieur ajusté sur des étiquettes mélangées, mesuré sur des étiquettes
mélangées (le taux du hasard avec le même sur-ajustement).

CE QUE ÇA NE DIT PAS. Un seul modèle, 16 jetons arbitraires (pas des mots porteurs de sens), une
lecture linéaire : on mesure la **traçabilité** d'un identifiant, pas la mémoire sémantique.

USAGE.
  CUDA_VISIBLE_DEVICES=0 python3 tools/memoire_contenu.py --retard 2 --graine 0 --json f.json
"""
from __future__ import annotations

import argparse
import json
import math
import os
import pathlib

import numpy as np
import torch
import torch.nn as nn

SNAPSHOT_DEFAUT = ("/home/stephane/IA/cache/huggingface/hub/"
                   "models--Qwen--Qwen2.5-0.5B-Instruct/snapshots/"
                   "7ae557604adf67be50417f59c2c2f167def9a775")


class LoraLineaire(nn.Module):
    def __init__(self, base: nn.Linear, rang: int, alpha: float):
        super().__init__()
        self.base = base
        for p in self.base.parameters():
            p.requires_grad_(False)
        self.A = nn.Parameter(torch.empty(rang, base.in_features))
        self.B = nn.Parameter(torch.zeros(base.out_features, rang))
        nn.init.kaiming_uniform_(self.A, a=math.sqrt(5))
        self.echelle = alpha / rang

    def forward(self, x):
        return self.base(x) + (x @ self.A.T @ self.B.T) * self.echelle


def poser_lora(modele, couches, rang, alpha):
    params = []
    for i in range(couches):
        attn = modele.model.layers[i].self_attn
        for nom in ("q_proj", "k_proj", "v_proj", "o_proj"):
            base = getattr(attn, nom)
            lora = LoraLineaire(base, rang, alpha).to(base.weight.device, base.weight.dtype)
            setattr(attn, nom, lora)
            params += [lora.A, lora.B]
    return params


def exactitude(Xtr, ytr, Xte, yte, classes: int) -> float:
    """Classifieur linéaire par moindres carrés : argmax de la prédiction."""
    moy, ect = Xtr.mean(0), Xtr.std(0) + 1e-6
    A, B = (Xtr - moy) / ect, (Xte - moy) / ect
    Y = np.eye(classes)[ytr]
    W = np.linalg.solve(A.T @ A + np.eye(A.shape[1]), A.T @ (Y - Y.mean(0)))
    pred = B @ W
    return float((pred.argmax(1) == yte).mean())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modele", default=SNAPSHOT_DEFAUT)
    ap.add_argument("--dtype", default="float32", choices=["float32", "bfloat16", "float16"],
                    help="bfloat16 pour le 3B (12 Go de poids en fp32)")
    ap.add_argument("--classes", type=int, default=16)
    ap.add_argument("--mots", default=None,
                    help="16 mots réels séparés par des virgules (défaut : ids 1000..1015)")
    ap.add_argument("--retard", type=int, default=2)
    ap.add_argument("--pas", type=int, default=1024)
    ap.add_argument("--sequences", type=int, default=4)
    ap.add_argument("--epoques", type=int, default=6)
    ap.add_argument("--rang", type=int, default=8)
    ap.add_argument("--alpha", type=float, default=16.0)
    ap.add_argument("--couches-lora", type=int, default=24)
    ap.add_argument("--pas-lora", type=float, default=1e-3)
    ap.add_argument("--pas-sonde", type=float, default=1e-2)
    ap.add_argument("--tampon", action="store_true")
    ap.add_argument("--permutations-controle", type=int, default=10)
    ap.add_argument("--apparie", action="store_true")
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()

    os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    torch.use_deterministic_algorithms(True, warn_only=True)
    torch.manual_seed(a.graine); np.random.seed(a.graine)
    dev = "cuda"
    from transformers import AutoModelForCausalLM, AutoTokenizer
    m = AutoModelForCausalLM.from_pretrained(
        a.modele, dtype=getattr(torch, a.dtype)).to(dev).eval()
    for p in m.parameters():
        p.requires_grad_(False)
    loras = poser_lora(m, a.couches_lora, a.rang, a.alpha)
    h = m.config.hidden_size
    gen = np.random.default_rng(a.graine)
    k = a.retard
    # 16 jetons distincts : des ids arbitraires, ou des mots réels (--mots)
    if a.mots:
        tok = AutoTokenizer.from_pretrained(a.modele, local_files_only=True)
        liste = [m.strip() for m in a.mots.split(",") if m.strip()]
        assert len(liste) == a.classes, f"--mots : {len(liste)} mots pour {a.classes} classes"
        ids = torch.tensor([tok.encode(m, add_special_tokens=False)[0] for m in liste], device=dev)
        res_mots = liste
    else:
        ids = torch.arange(1000, 1000 + a.classes, device=dev)
        res_mots = None

    def sequence(L: int, grad: bool = True, w=None):
        """Un pas = le jeton w[t]. Rend (états [L, h], w [L])."""
        if w is None:
            w = gen.integers(0, a.classes, size=L).astype(np.int64)
        ids_sequence = ids[torch.tensor(w, device=dev)]
        emb = m.model.embed_tokens(ids_sequence.unsqueeze(0))
        if a.tampon:
            decale = np.concatenate([np.zeros(k, dtype=np.int64), w[:L - k]])
            emb = emb + m.model.embed_tokens(ids[torch.tensor(decale, device=dev)].unsqueeze(0))
        if grad:
            return m.model(inputs_embeds=emb, use_cache=False).last_hidden_state[0], w
        with torch.no_grad():
            return m.model(inputs_embeds=emb, use_cache=False).last_hidden_state[0], w

    def tranche(st, w, debut, fin):
        fin = min(fin, len(w))
        return (st[debut:fin],
                torch.tensor(w[debut - k:fin - k], device=dev),
                torch.tensor(w[debut:fin], device=dev))

    # ---- gelé
    st_te, w_te = sequence(a.pas, grad=False)
    dem = a.pas // 2
    Xa, ya, wa = tranche(st_te, w_te, k, dem)
    Xb, yb, wb = tranche(st_te, w_te, dem, a.pas)
    Xa_np, Xb_np = Xa.float().cpu().numpy(), Xb.float().cpu().numpy()
    ya_np, yb_np = ya.cpu().numpy(), yb.cpu().numpy()
    acc_gele = exactitude(Xa_np, ya_np, Xb_np, yb_np, a.classes)
    # nul du banc
    rng_nul = np.random.default_rng(a.graine + 5000)
    nul = []
    for _ in range(a.permutations_controle):
        nul.append(exactitude(Xa_np, rng_nul.permutation(ya_np), Xb_np,
                              rng_nul.permutation(yb_np), a.classes))
    nul = np.array(nul) if nul else np.array([np.nan])
    print(f"  gelé    : exactitude {acc_gele:.3f} (hasard {1/a.classes:.3f}) · "
          f"nul {np.nanmean(nul):.3f} ± {np.nanstd(nul):.3f}")

    # ---- entraîné
    sonde = nn.Linear(h, a.classes).to(dev)
    opt = torch.optim.Adam([{"params": sonde.parameters(), "lr": a.pas_sonde},
                            {"params": loras, "lr": a.pas_lora}])
    meilleur = (1e18, None, None)
    for e in range(a.epoques):
        total = 0.0
        for _ in range(a.sequences):
            st, w = sequence(a.pas)
            Xa_t, ya_t, _ = tranche(st, w, k, a.pas // 2)
            opt.zero_grad()
            perte = nn.functional.cross_entropy(sonde(Xa_t.float()), ya_t)
            perte.backward(); opt.step()
            total += float(perte.detach())
        st_va, w_va = sequence(a.pas, grad=False)
        Xa_va, ya_va, _ = tranche(st_va, w_va, k, a.pas // 2)
        with torch.no_grad():
            pv = nn.functional.cross_entropy(sonde(Xa_va.float()), ya_va).item()
        if pv < meilleur[0]:
            meilleur = (pv, {n: t.detach().clone() for n, t in sonde.state_dict().items()},
                        [q.detach().clone() for q in loras])
            marque = " ← meilleur"
        else:
            marque = ""
        print(f"    époque {e + 1}/{a.epoques} · train {total / a.sequences:.4f} · "
              f"val {pv:.4f}{marque}")
    sonde.load_state_dict(meilleur[1])
    for q, r in zip(loras, meilleur[2]):
        q.data.copy_(r)
    if a.apparie:
        st_te2, w_te2 = sequence(a.pas, grad=False, w=w_te)
    else:
        st_te2, w_te2 = sequence(a.pas, grad=False)
    Xa2, ya2, _ = tranche(st_te2, w_te2, k, dem)
    Xb2, yb2, _ = tranche(st_te2, w_te2, dem, a.pas)
    Xa2_np, Xb2_np = Xa2.float().cpu().numpy(), Xb2.float().cpu().numpy()
    ya2_np, yb2_np = ya2.cpu().numpy(), yb2.cpu().numpy()
    acc_ent = exactitude(Xa2_np, ya2_np, Xb2_np, yb2_np, a.classes)
    nul_ent = np.array([exactitude(Xa2_np, rng_nul.permutation(ya2_np), Xb2_np,
                                   rng_nul.permutation(yb2_np), a.classes)
                        for _ in range(a.permutations_controle)]) if a.permutations_controle else np.array([np.nan])
    print(f"  entraîné: exactitude {acc_ent:.3f} · nul {np.nanmean(nul_ent):.3f} ± "
          f"{np.nanstd(nul_ent):.3f}")

    res = {"modele": a.modele, "dtype": a.dtype, "classes": a.classes, "retard": k,
           "mots": res_mots,
           "tampon": a.tampon, "apparie": a.apparie, "graine": a.graine,
           "pas": a.pas, "epoques": a.epoques, "couches_lora": a.couches_lora,
           "gele_exactitude": acc_gele, "gele_nul_moyen": float(np.nanmean(nul)),
           "gele_nul_ecart": float(np.nanstd(nul)),
           "entraine_exactitude": acc_ent,
           "entraine_nul_moyen": float(np.nanmean(nul_ent)),
           "entraine_nul_ecart": float(np.nanstd(nul_ent))}
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1),
                                        encoding="utf-8")
    print(f"\nrésumé : k={k} tampon={a.tampon} · gelé {acc_gele:.3f} · entraîné {acc_ent:.3f} "
          f"(hasard {1/a.classes:.3f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
