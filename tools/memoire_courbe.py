#!/usr/bin/env python3
"""memoire_courbe.py — agrège les JSON de `memoire_travail.py` en courbe (k, graines).

POURQUOI. Une exécution de `memoire_travail.py` est un point (k, graine). Le résultat de la nuit
est une COURBE : le R² et le r de chaque bras par k, avec l'écart-type des graines, et le z du nul
du banc. Ce script fait l'agrégation — il ne mesure rien, il lit les JSON et rend un tableau.

USAGE.
  python3 tools/memoire_courbe.py work/memoire/k*.json work/memoire/rep-*.json
  python3 tools/memoire_courbe.py --motif 'work/memoire/horizon-*.json' --json reports/memoire-courbe.json
"""
from __future__ import annotations

import argparse
import glob
import json
import pathlib
import statistics as st


def moyen(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    return round(st.mean(xs), 4)


def ecart(xs):
    xs = [x for x in xs if x is not None]
    if len(xs) < 2:
        return None
    return round(st.stdev(xs), 4)


def z_r(d, bras):
    """Le z du r : (r observé − r du nul) / écart-type du nul. Le z du R² est dominé par
    l'échelle de la prédiction ; c'est le z du r qui dit si le signal est lu."""
    nul = d.get(f"{bras}_nul_memoire") or {}
    r = d.get(f"{bras}_memoire_r")
    if r is None or nul.get("r_ecart", 0) <= 0:
        return None
    return round((r - nul["r_moyen"]) / nul["r_ecart"], 2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("fichiers", nargs="*", default=[])
    ap.add_argument("--motif", default=None)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    fichiers = list(a.fichiers)
    if a.motif:
        fichiers += sorted(glob.glob(a.motif))
    if not fichiers:
        print("aucun JSON : passe des chemins ou --motif")
        return 1

    groupes = {}
    for f in sorted(set(fichiers)):
        try:
            d = json.load(open(f))
        except json.JSONDecodeError:
            continue
        cle = (d.get("retard"), bool(d.get("tampon")), d.get("couches_debut", 0),
               d.get("couches_lora", 24), d.get("epoques", 6), bool(d.get("apparie", False)))
        groupes.setdefault(cle, []).append((f, d))

    lignes = []
    for cle, items in sorted(groupes.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2], kv[0][4])):
        k, tampon, debut, couches, epoques, apparie = cle
        ds = [d for _, d in items]
        ligne = {
            "retard": k, "tampon": tampon, "couches_debut": debut, "couches_lora": couches,
            "epoques": epoques, "apparie": apparie, "graines": sorted(d.get("graine") for d in ds),
            "n": len(ds),
            "gele_memoire": moyen([d.get("gele_memoire") for d in ds]),
            "gele_memoire_ecart": ecart([d.get("gele_memoire") for d in ds]),
            "gele_memoire_r": moyen([d.get("gele_memoire_r") for d in ds]),
            "gele_present": moyen([d.get("gele_present") for d in ds]),
            "z_gele_memoire": moyen([d.get("z_gele_memoire") for d in ds]),
            "z_r_gele": moyen([z_r(d, "gele") for d in ds]),
            "entraine_memoire": moyen([d.get("entraine_memoire") for d in ds]),
            "entraine_memoire_ecart": ecart([d.get("entraine_memoire") for d in ds]),
            "entraine_memoire_r": moyen([d.get("entraine_memoire_r") for d in ds]),
            "entraine_present": moyen([d.get("entraine_present") for d in ds]),
            "z_entraine_memoire": moyen([d.get("z_entraine_memoire") for d in ds]),
            "z_r_entraine": moyen([z_r(d, "entraine") for d in ds]),
            "melange": moyen([d.get("melange") for d in ds]),
            "nul_gele_moyen": moyen([(d.get("gele_nul_memoire") or {}).get("moyen") for d in ds]),
            "nul_gele_ecart": moyen([(d.get("gele_nul_memoire") or {}).get("ecart") for d in ds]),
            "nul_entraine_moyen": moyen([(d.get("entraine_nul_memoire") or {}).get("moyen")
                                         for d in ds]),
            "fichiers": [f for f, _ in items],
        }
        lignes.append(ligne)

    print("| k | tampon | couches | ép. | n | gelé R² (r) | z_r gelé | entraîné R² (r) | z_r entr. | nul banc |")
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for l in lignes:
        tampon = "oui" if l["tampon"] else "non"
        c = f'{l["couches_debut"]}..{l["couches_debut"] + l["couches_lora"]}'
        gm = "—" if l["gele_memoire"] is None else f'{l["gele_memoire"]:+.3f}'
        gr = "—" if l["gele_memoire_r"] is None else f'{l["gele_memoire_r"]:+.3f}'
        em = "—" if l["entraine_memoire"] is None else f'{l["entraine_memoire"]:+.3f}'
        er = "—" if l["entraine_memoire_r"] is None else f'{l["entraine_memoire_r"]:+.3f}'
        zg = "—" if l["z_r_gele"] is None else f'{l["z_r_gele"]:+.1f}'
        ze = "—" if l["z_r_entraine"] is None else f'{l["z_r_entraine"]:+.1f}'
        nm = "—" if l["nul_gele_moyen"] is None else f'{l["nul_gele_moyen"]:+.3f}'
        print(f'| {l["retard"]} | {tampon} | {c} | {l["epoques"]} | {l["n"]} | {gm} ({gr}) | {zg} '
              f'| {em} ({er}) | {ze} | {nm} |')

    if a.json:
        p = pathlib.Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"schema": "drave.memoire-courbe", "version": 1,
                                 "date": "2026-12-03", "lignes": lignes},
                                ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nJSON : {a.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
