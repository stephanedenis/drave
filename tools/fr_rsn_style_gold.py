#!/usr/bin/env python3
"""fr_rsn_style_gold.py — évalue le gold de style multi-labels fr-RSN (F5).

Le gold (`reports/fr-rsn-gold-style.json`) est un gold d'agent déclaré : 28 extraits
réels, 7 dimensions de style, chaque extrait portant sa classe attendue (`type_gold`,
dominante dominante lue) et l'ensemble des `labels_acceptables` (dimensions réellement
présentes, co-activations incluses). On mesure :
  - justesse **stricte** : argmax des 7 degrés == type_gold ;
  - justesse **acceptable** : argmax ∈ labels_acceptables ;
  - couverture **top-2** : type_gold présent dans les deux plus hauts degrés ;
  - contrôles : majorité (classes uniformes ici, 1/7), 1 000 permutations des étiquettes
    (stricte et acceptable), matrice de confusion, par classe.

Aucune règle de style n'est modifiée : c'est une mesure du modèle gelé.

Usage :
  python3 tools/fr_rsn_style_gold.py --json reports/fr-rsn-style-mesure.json
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import random
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import fr_rsn  # noqa: E402


class RefusStyle(ValueError):
    def __init__(self, code: str, message: str = ""):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}" if message else code)


def charger(chemin) -> dict:
    p = pathlib.Path(chemin)
    if not p.exists():
        raise RefusStyle("STYLE_GOLD_ABSENT", str(p))
    try:
        g = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise RefusStyle("STYLE_GOLD_JSON", str(e)) from e
    if g.get("schema") != "drave.fr-rsn.gold-style" or not isinstance(g.get("extraits"), list):
        raise RefusStyle("STYLE_GOLD_SCHEMA", "drave.fr-rsn.gold-style attendu")
    for e in g["extraits"]:
        if not all(k in e for k in ("id", "type_gold", "labels_acceptables", "texte")):
            raise RefusStyle("STYLE_GOLD_EXTRAIT", str(e.get("id")))
        if e["type_gold"] not in fr_rsn.DIMENSIONS_STYLE:
            raise RefusStyle("STYLE_GOLD_TYPE", e["type_gold"])
        for l in e["labels_acceptables"]:
            if l not in fr_rsn.DIMENSIONS_STYLE:
                raise RefusStyle("STYLE_GOLD_LABEL", l)
    return g


def evaluer(gold: dict, permutations: int = 1000, graine: int = 20261221) -> dict:
    dims = list(fr_rsn.DIMENSIONS_STYLE)
    details = []
    for e in gold["extraits"]:
        vec, uni = fr_rsn._style_vecteur(e["texte"])
        row = dict(zip(dims, vec))
        ordre = sorted(dims, key=lambda k: (-row[k], dims.index(k)))
        top = ordre[0]
        top2 = ordre[:2]
        details.append({
            "id": e["id"], "type_gold": e["type_gold"],
            "labels_acceptables": e["labels_acceptables"], "predit": top,
            "strict_ok": top == e["type_gold"],
            "acceptable_ok": top in e["labels_acceptables"],
            "top2_ok": e["type_gold"] in top2,
            "top2": top2,
            "degres": {k: round(row[k], 4) for k in dims},
        })
    n = len(details)
    strict_ok = sum(1 for d in details if d["strict_ok"])
    acc_ok = sum(1 for d in details if d["acceptable_ok"])
    top2_ok = sum(1 for d in details if d["top2_ok"])
    support = collections.Counter(d["type_gold"] for d in details)
    par_classe = {}
    for c in dims:
        n_c = support.get(c, 0)
        par_classe[c] = {
            "support": n_c,
            "strict": sum(1 for d in details if d["type_gold"] == c and d["strict_ok"]),
            "acceptable": sum(1 for d in details if d["type_gold"] == c and d["acceptable_ok"]),
            "top2": sum(1 for d in details if d["type_gold"] == c and d["top2_ok"]),
        }
    conf = collections.defaultdict(collections.Counter)
    for d in details:
        conf[d["type_gold"]][d["predit"]] += 1
    # contrôles par permutations : mélange des étiquettes attendues et des ensembles
    rng = random.Random(graine)
    null_strict, null_acc = [], []
    types = [d["type_gold"] for d in details]
    accs = [list(d["labels_acceptables"]) for d in details]
    for _ in range(permutations):
        pi = list(range(n)); rng.shuffle(pi)
        pj = list(range(n)); rng.shuffle(pj)
        null_strict.append(sum(1 for i in range(n)
                               if details[i]["predit"] == types[pi[i]]) / n)
        null_acc.append(sum(1 for i in range(n)
                            if details[i]["predit"] in accs[pj[i]]) / n)
    def stats(obs, nul):
        moy = sum(nul) / len(nul)
        sd = (sum((x - moy) ** 2 for x in nul) / len(nul)) ** 0.5
        p = (1 + sum(1 for x in nul if x >= obs)) / (1 + len(nul))
        return {"permutations": permutations, "nul_moyen": round(moy, 4),
                "nul_sd": round(sd, 4), "nul_max": round(max(nul), 4), "p": round(p, 4)}
    return {
        "schema": "drave.fr-rsn.style-mesure", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "modele": fr_rsn.VERSION_MODELE,
        "gold": {"schema": gold.get("schema"), "extraits": n, "dimensions": dims},
        "justesse_stricte": round(strict_ok / n, 4),
        "justesse_acceptable": round(acc_ok / n, 4),
        "top2_attendue": round(top2_ok / n, 4),
        "baseline_majorite": round(max(support.values()) / n, 4),
        "par_classe": par_classe,
        "matrice_confusion": {c: dict(sorted(conf[c].items())) for c in sorted(conf)},
        "controle_permutations": {"stricte": stats(strict_ok / n, null_strict),
                                  "acceptable": stats(acc_ok / n, null_acc)},
        "details": details,
        "limites": [
            "Gold d'agent déclaré, pas humain ; 28 extraits choisis par contenu (16 F1a + 12 F5), pas un échantillon aléatoire.",
            "Labels acceptables = dimensions présentes (co-activations incluses), posés après lecture de l'agent ; la frontière strict/acceptable est déclarée.",
            "Le style est multi-dimensionnel : la justesse stricte (argmax unique) pénalise les co-activations (vers/exclamatif, dialogue/interrogatif, prose/exclamatif).",
            "Aucune règle de style modifiée (mesure du modèle gelé) ; 1 000 permutations, p résolution 0,001.",
            "Pas de mesure de frontière de style ni d'accord humain ; 7 classes uniformes (4 extraits chacune) → majorité 1/7.",
        ],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Évalue le gold de style multi-labels fr-RSN")
    ap.add_argument("--gold", default=str(RACINE / "reports/fr-rsn-gold-style.json"))
    ap.add_argument("--json", default=str(RACINE / "reports/fr-rsn-style-mesure.json"))
    ap.add_argument("--permutations", type=int, default=1000)
    a = ap.parse_args(argv)
    try:
        g = charger(a.gold)
        res = evaluer(g, a.permutations)
    except RefusStyle as e:
        print(f"REFUS style : {e}", file=sys.stderr)
        return 3
    chemin = pathlib.Path(a.json)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                      encoding="utf-8")
    print(f"style {res['gold']['extraits']} extraits · strict {res['justesse_stricte']:.4f} · "
          f"acceptable {res['justesse_acceptable']:.4f} · top2 {res['top2_attendue']:.4f} · "
          f"p strict {res['controle_permutations']['stricte']['p']}")
    print(f"JSON strict : {chemin}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
