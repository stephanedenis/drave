#!/usr/bin/env python3
"""Consolidation EFFÉRENTE d'une couche : plusieurs listes de contributions
(source → destination) deviennent UNE liste par destination, par addition, sans
perte, puis l'adressage relatif variable est appliqué au frame consolidé.

Ce que c'est, et ce que ce n'est pas
------------------------------------
Chaque source active `s` a une liste efférente `[(d, a_s · q_sd)]` : la
contribution qu'elle envoie à chaque destination `d`. Le consommateur, lui,
additionne toutes les contributions de même `d`. Consolider AVANT la sortie,
c'est faire cette addition une fois, au producteur :

    v_d = Σ_s a_s · q_sd        (entier, exact)

et n'émettre que les `v_d` non nuls — une somme nulle est une annulation, elle
disparaît sans perte (la contribution totale à `d` est nulle). Les adresses
deviennent les destinations UNIQUES, au lieu de l'être une fois par source :
c'est là que le flux rétrécit. Le frame consolidé est trié par destination, donc
l'adressage relatif (écarts varint) s'applique à la fin, sur une seule liste.

CONDITION DE NON-PERTE, à ne pas escamoter : la quantité additionnée est la
CONTRIBUTION `a_s · q_sd`, pas le poids brut `q_sd`. Additionner les poids bruts
ne serait exact que si toutes les sources d'une destination partageaient la même
activation — ce qui n'est pas le cas d'une couche. Le tableau `poids` (poids
bruts) est mesuré à part pour montrer l'écart.

Baselines mesurées (par frame, par position)
---------------------------------------------
    poids        les listes efférentes brutes (i8) : le frame de poids
    contrib      les contributions NON consolidées (i32), doublons d'adresses
    consolide    la liste unique par destination (i32/i40), sans perte
    activation   la liste d'activation (i16) que le moteur envoie déjà —
                 l'alternative quand le destinataire possède les poids

Usage
-----
    consolidation_efferente.py --trace work/coalescence/base0.drvf \\
        --couches 0,12,23 --projections q,g --positions 0,16,32,48 \\
        --json reports/consolidation-efferente.json
"""
import argparse
import json
import sys

import numpy as np

sys.path.insert(0, "src")
sys.path.insert(0, "tools")
from gguf_min import GGUF                     # noqa: E402
import coalescence_flux as cf                 # noqa: E402

NOMS = {"q": "attn_q", "g": "ffn_gate"}
BASE = {"q": 0, "g": 1000}


def varint(x: int) -> int:
    """Nombre d'octets d'un varint non signé (LEB128)."""
    n = 1
    while x >= 0x80:
        x >>= 7
        n += 1
    return n


def octets_valeurs(valeurs) -> int:
    """Plus petit nombre d'octets signés qui porte toutes les valeurs."""
    m = max((abs(int(v)) for v in valeurs), default=0)
    for b, lim in ((1, 1 << 7), (2, 1 << 15), (3, 1 << 23),
                   (4, 1 << 31), (5, 1 << 39), (8, 1 << 63)):
        if m < lim:
            return b
    return 8


def taille_liste(destinations, valeurs, vb: int) -> int:
    """14 o d'en-tête + écarts varint + vb octets par valeur."""
    total, prev = 14, 0
    for d, v in zip(destinations, valeurs):
        total += varint(int(d) - prev) + vb
        prev = int(d)
    return total


def quantifier_lignes(w: np.ndarray) -> np.ndarray:
    """Comme `PushMat::build` : une échelle par ligne de sortie, 127 niveaux."""
    mx = np.abs(w).max(axis=1, keepdims=True)
    s = np.where(mx > 0, mx / 127.0, 1.0)
    q = np.rint(w / s).clip(-127, 127).astype(np.int64)
    return q


def activations(trace: str, couche: int, base: int, pos: int, hidden: int):
    _, _, listes = cf.lire(trace)
    for c, p, ech, actifs in listes:
        if c == couche + base and p == pos:
            a = np.zeros(hidden, dtype=np.int64)
            for i, v in actifs:
                a[i] = v
            return a, ech, actifs
    raise SystemExit(f"pas de liste pour couche {couche + base}, position {pos}")


def mesurer(q: np.ndarray, a: np.ndarray, actifs, ech: float):
    """Une frame : poids, contributions, consolidé, activation."""
    actives = np.nonzero(a)[0]
    S, D = a.size, q.shape[0]
    if len(actives) == 0:
        return None
    qa = q[:, actives]
    C = qa * a[actives][None, :]              # contributions entières
    somme = C.sum(axis=1)
    support = qa != 0
    paires = int(support.sum())
    union = np.nonzero(support.any(axis=1))[0]
    cons = np.nonzero(somme)[0]
    annul = int(((somme == 0) & support.any(axis=1)).sum())
    # Adresses : par source (listes efférentes), puis consolidées.
    def octets_ecarts(destinations):
        """Somme des varints des écarts, le premier étant absolu (comme DRVF)."""
        if len(destinations) == 0:
            return 0
        d = np.asarray(destinations, dtype=np.int64)
        delta = np.diff(d, prepend=0)
        return int((1 + (delta >= 0x80) + (delta >= 0x4000)
                    + (delta >= 0x200000) + (delta >= 0x10000000)).sum())
    octets_adr = 0
    for s in range(qa.shape[1]):
        octets_adr += octets_ecarts(np.nonzero(qa[:, s])[0])
    octets_adr_cons = octets_ecarts(cons)
    # Frame AFFÉRENT : D lignes (une par destination), écarts de SOURCE.
    octets_adr_aff = 0
    for d in range(q.shape[0]):
        octets_adr_aff += octets_ecarts(actives[np.nonzero(q[d, actives])[0]])
    vb_p = octets_valeurs(qa[qa != 0])        # poids bruts : 1 o
    vb_c = octets_valeurs(C[C != 0])          # contributions
    vb_s = octets_valeurs(somme[cons])        # sommes consolidées
    n_poids = 4 * (len(actives) + 1)          # table de lignes (u32)
    octets = {
        "poids": octets_adr + paires * vb_p + n_poids,
        "contrib": octets_adr + paires * vb_c + n_poids,
        "consolide": octets_adr_cons + len(cons) * vb_s + 4,
        "activation": taille_liste([i for i, _ in actifs],
                                   [v for _, v in actifs], 2) + 4,
        "afferent": octets_adr_aff + paires * vb_p + 4 * (D + 1),
    }
    return {
        "S": int(len(actives)), "D": int(D), "paires": paires,
        "uniques": int(len(union)), "consolidees": int(len(cons)),
        "annulations": annul,
        "adresses_avant": paires, "adresses_apres": int(len(cons)),
        "ratio_adresses": (paires / len(cons)) if len(cons) else 0.0,
        "octets": octets,
        "ratio_contrib": (octets["contrib"] / octets["consolide"])
                          if octets["consolide"] else 0.0,
        "ratio_poids": (octets["poids"] / octets["consolide"])
                        if octets["consolide"] else 0.0,
        "ratio_activation": (octets["activation"] / octets["consolide"])
                             if octets["consolide"] else 0.0,
        "vb_poids": int(vb_p), "vb_contrib": int(vb_c), "vb_somme": int(vb_s),
        "ws_a": int(len(actives) * 2), "ws_acc": int(D * 4),
        "ws_poids": int(paires * 2),
        "max_contrib": int(np.abs(C).max()), "max_somme": int(np.abs(somme).max()),
        "somme_totale": int(somme.sum()), "somme_contrib": int(C.sum()),
        "ech": float(ech),
        # Contrôle d'exactitude : la somme par destination est le produit
        # scalaire, et la somme des sommes est la somme des contributions.
        "exact": bool(somme.sum() == C.sum()
                      and np.array_equal(somme, (q @ a).astype(np.int64))),
    }


def autotest():
    """Vérifie la consolidation sur une matrice SYNTHÉTIQUE (aucun modèle).

    D=4, S=3 : les sommes par destination sont écrites à la main, l'annulation
    est provoquée, et l'exactitude est exigée. Si le group-by-sum change, la
    porte tombe.
    """
    q = np.array([[1, 0, -2],
                  [0, 3, 0],
                  [-1, 0, 4],
                  [2, -2, 0]], dtype=np.int64)
    a = np.array([10, 20, 30], dtype=np.int64)
    m = mesurer(q, a, [(0, 10), (1, 20), (2, 30)], 1.0)
    assert m["paires"] == 7 and m["uniques"] == 4 and m["consolidees"] == 4, m
    assert m["exact"], "la somme par destination doit être le produit scalaire"
    assert m["somme_totale"] == 100, m["somme_totale"]   # -50 + 60 + 110 - 20
    # Annulation : deux destinations que deux sources opposées ramènent à zéro.
    q2 = np.array([[1, 1], [-1, -1]], dtype=np.int64)
    a2 = np.array([5, -5], dtype=np.int64)
    m2 = mesurer(q2, a2, [(0, 5), (1, -5)], 1.0)
    assert m2["annulations"] == 2 and m2["consolidees"] == 0, m2
    assert m2["somme_totale"] == 0 and m2["exact"], m2
    print("✅ consolidation efférente : sommes, union, annulation, exactitude")
    return 0


def main():
    if "--autotest" in sys.argv:
        return autotest()
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modele", default="models/Qwen2.5-0.5B-Q8_0.gguf")
    ap.add_argument("--trace", default="work/coalescence/base0.drvf")
    ap.add_argument("--couches", default="0,12,23")
    ap.add_argument("--projections", default="q,g")
    ap.add_argument("--positions", default="0,16,32,48")
    ap.add_argument("--json")
    a = ap.parse_args()
    g = GGUF(a.modele)
    couches = [int(x) for x in a.couches.split(",") if x]
    projs = [x for x in a.projections.split(",") if x]
    pos_list = [int(x) for x in a.positions.split(",") if x]
    res = []
    print(f"{'couche':>6} {'proj':>4} {'S':>4} {'D':>5} {'paires':>9} {'adr→':>6} "
          f"{'annul':>5} {'adr/co':>7} {'o(poids)':>10} {'o(contrib)':>10} "
          f"{'o(cons)':>8} {'o(act)':>8} {'poids/c':>7} {'contrib/c':>9}")
    for L in couches:
        for p in projs:
            w = g.dequant(f"blk.{L}.{NOMS[p]}.weight").astype(np.float32)
            q = quantifier_lignes(w)
            for pos in pos_list:
                try:
                    av, ech, actifs = activations(a.trace, L, BASE[p], pos,
                                                  w.shape[1])
                except SystemExit as e:
                    print(f"  (couche {L} {p} pos {pos}) : {e}")
                    continue
                m = mesurer(q, av, actifs, ech)
                if m is None:
                    continue
                m.update({"couche": L, "projection": p, "position": pos})
                res.append(m)
                o = m["octets"]
                print(f"{L:>6} {p:>4} {m['S']:>4} {m['D']:>5} {m['paires']:>9} "
                      f"{m['adresses_apres']:>6} {m['annulations']:>5} "
                      f"{m['ratio_adresses']:>7.1f} {o['poids']:>10} "
                      f"{o['contrib']:>10} {o['consolide']:>8} {o['activation']:>8} "
                      f"{m['ratio_poids']:>7.1f} {m['ratio_contrib']:>9.1f}")
    if a.json:
        with open(a.json, "w") as f:
            json.dump({"modele": a.modele, "trace": a.trace,
                       "couches": couches, "projections": projs,
                       "positions": pos_list, "mesures": res}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
