#!/usr/bin/env python3
"""table_nuit.py — la table de la nuit du 24 au 25/11, lue dans les JSON de `bench_listes`.

POURQUOI. La nuit produit un JSON par (taille, pas, variante), chacun avec 3 graines. La question
est simple — **le signe de l'écart dense/masqué suit-il le `lr` ?** — mais la réponse demande une
table par taille × pas × variante, avec l'écart-type des graines, et le contrôle qui compte :
le même pas doit donner le même signe aux deux tailles.

Usage :
  python3 tools/table_nuit.py                 # tous les reports/listes-nuit-*.json
  python3 tools/table_nuit.py --motif 11m     # un sous-ensemble
"""
from __future__ import annotations

import argparse
import glob
import json
import pathlib
import statistics


def charger(motif: str) -> dict[tuple[str, str, str], list[float]]:
    """(taille, pas, variante) -> [bpb des graines]."""
    table: dict[tuple[str, str, str], list[float]] = {}
    for f in sorted(glob.glob(f"reports/listes-nuit-*{motif}*.json")):
        d = json.loads(pathlib.Path(f).read_text())
        # le nom porte taille, variante et pas : listes-nuit-<taille>-<variante>-<pas>.json
        tige = pathlib.Path(f).stem.replace("listes-nuit-", "")
        morceaux = tige.split("-")
        if len(morceaux) < 3:
            continue
        taille, pas = morceaux[0], morceaux[-1]
        variante = "-".join(morceaux[1:-1])
        for r in d.get("runs", []):
            table.setdefault((taille, pas, r["variante"]), []).append(r["bpb"])
    return table


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--motif", default="")
    a = ap.parse_args()
    t = charger(a.motif)
    if not t:
        print("aucun JSON de nuit"); return
    tailles = sorted({k[0] for k in t})
    pas_ = sorted({k[1] for k in t})
    for taille in tailles:
        print(f"\n### {taille}")
        print("| pas | dense (n) | masqué (n) | écart masqué − dense |")
        print("|---|---:|---:|---:|")
        for p in pas_:
            libres = t.get((taille, p, "libre"), [])
            masq = t.get((taille, p, "uniforme"), [])
            if not libres and not masq:
                continue
            m_l = statistics.mean(libres) if libres else float("nan")
            m_m = statistics.mean(masq) if masq else float("nan")
            s_l = statistics.stdev(libres) if len(libres) > 1 else 0.0
            s_m = statistics.stdev(masq) if len(masq) > 1 else 0.0
            e = m_m - m_l if libres and masq else float("nan")
            print(f"| {p} | {m_l:.4f} ± {s_l:.4f} ({len(libres)}) | "
                  f"{m_m:.4f} ± {s_m:.4f} ({len(masq)}) | {e:+.4f} |")
    # le contrôle qui compte : le signe par taille et par pas
    print("\n**Le signe suit-il le pas ?**")
    for p in pas_:
        signes = []
        for taille in tailles:
            l = t.get((taille, p, "libre"))
            m_ = t.get((taille, p, "uniforme"))
            if l and m_:
                signes.append((taille, statistics.mean(m_) - statistics.mean(l)))
        if signes:
            txt = ", ".join(f"{tl} {e:+.3f}" for tl, e in signes)
            print(f"- `{p}` : {txt}")


if __name__ == "__main__":
    main()
