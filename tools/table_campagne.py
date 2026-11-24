#!/usr/bin/env python3
"""table_campagne.py — la table d'une campagne `bench_listes`, en markdown, prête pour la fiche.

POURQUOI. Une campagne de 45 courses produit un JSON de 45 entrées ; la fiche a besoin d'une
table par (variante, densité) avec le bpb moyen, l'écart-type, et **le coût des adresses** sous
chaque code — c'est ce couple qui décide, pas le bpb seul. Le script ne mesure rien : il lit
`reports/*.json` et rend la table, pour que la fiche ne soit pas recopiée à la main.

Usage :
  python3 tools/table_campagne.py reports/listes-huffman.json
  python3 tools/table_campagne.py reports/listes-natif-densites.json --variances
"""
from __future__ import annotations

import argparse
import json
import pathlib
import statistics
import sys


def table(d: dict, montrer_ecart: bool) -> str:
    runs = d.get("runs", [])
    if not runs:
        raise SystemExit("aucune course dans le JSON")
    groupes: dict[tuple[str, float], list[dict]] = {}
    for r in runs:
        groupes.setdefault((r["variante"], r["densite"]), []).append(r)
    lignes = []
    entete = ("| variante | densité | bpb (n) | Δ vs dense | adresses (bits/liste) | "
              "hub+queue | Huffman | hubs |")
    lignes += [entete, "|---|---:|---:|---:|---:|---:|---:|---:|"]
    ref = {}
    for (v, dens), rs in sorted(groupes.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        bpbs = [r["bpb"] for r in rs]
        moy = statistics.mean(bpbs)
        ecart = statistics.stdev(bpbs) if len(bpbs) > 1 else 0.0
        f = rs[0]["codecs"]["ffn_total"]
        b = f["bits_par_liste"]
        if v == "libre":
            ref[dens] = moy
        d_ref = ref.get(dens)
        delta = "—" if (v == "libre" or d_ref is None) else f"{moy - d_ref:+.4f}"
        bpb_cell = f"{moy:.4f}" + (f" ± {ecart:.4f}" if montrer_ecart and len(bpbs) > 1 else "") + f" ({len(rs)})"
        lignes.append(f"| `{v}` | {dens:.0%} | {bpb_cell} | {delta} | "
                      f"{b['ecarts_entropie']:.1f} | {b['hub_entropie']:.1f} | "
                      f"{b['huffman_abs']:.1f} | {f['hubs_detectes']} |")
    # la ligne qui compte : le gain du préfixe, par densité
    lignes.append("")
    lignes.append("**Gain du préfixe** (hub+queue contre écarts, même densité) :")
    for dens in sorted({k[1] for k in groupes}):
        h = [r for (v, dd), rs in groupes.items() if dd == dens and v == "hubs" for r in rs]
        u = [r for (v, dd), rs in groupes.items() if dd == dens and v == "uniforme" for r in rs]
        if not h or not u:
            continue
        gh = statistics.mean(r["codecs"]["ffn_total"]["bits_par_liste"]["hub_entropie"] for r in h)
        gu = statistics.mean(r["codecs"]["ffn_total"]["bits_par_liste"]["ecarts_entropie"] for r in u)
        lignes.append(f"- {dens:.0%} : `hubs` **{gh:.1f}** contre `uniforme` **{gu:.1f}** "
                      f"bits/liste → **{100 * (gh / gu - 1):+.1f} %**")
    return "\n".join(lignes)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--variances", action="store_true", help="affiche l'écart-type des graines")
    a = ap.parse_args()
    d = json.loads(pathlib.Path(a.json).read_text())
    print(f"### {a.json} · {len(d['runs'])} courses · config {d.get('config')}")
    print()
    print(table(d, a.variances))


if __name__ == "__main__":
    main()
