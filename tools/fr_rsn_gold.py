#!/usr/bin/env python3
"""fr_rsn_gold.py — évalue le gold structure/style déclaré contre le détecteur gelé.

Le gold (`reports/fr-rsn-gold.json`) est un gold **d'agent déclaré**, pas humain :
88 blocs (15 aléatoires par document Gutenberg + les 43 blocs de format-rsn.md) et
16 extraits de style (4 vers, 4 dialogue, 4 technique, 4 prose dense). Les règles
floues de `tools/fr_rsn.py` étaient gelées avant l'annotation : aucune règle n'est
ajustée sur ce gold.

Sortie : `reports/fr-rsn-gold-mesure.json` (strict) et tableau lisible.
Contrôles : majorité, hasard stratifié, 1 000 permutations des étiquettes
(`p = (1 + #{nul >= observé}) / (1 + tirages)`).

Usage :
  python3 tools/fr_rsn_gold.py --json reports/fr-rsn-gold-mesure.json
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


class RefusGold(ValueError):
    def __init__(self, code: str, message: str = ""):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}" if message else code)


def charger_gold(chemin) -> dict:
    p = pathlib.Path(chemin)
    if not p.exists():
        raise RefusGold("GOLD_ABSENT", f"gold introuvable : {p}")
    try:
        g = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise RefusGold("GOLD_JSON", f"gold illisible : {e}") from e
    if not isinstance(g, dict) or g.get("schema") != "drave.fr-rsn.gold":
        raise RefusGold("GOLD_SCHEMA", "schéma drave.fr-rsn.gold attendu")
    if not isinstance(g.get("blocs"), list) or not g["blocs"]:
        raise RefusGold("GOLD_BLOCS", "blocs absents")
    for b in g["blocs"]:
        if not isinstance(b, dict) or not all(k in b for k in ("id", "doc", "bloc", "type_gold")):
            raise RefusGold("GOLD_BLOC", f"bloc gold invalide : {b!r}")
        if b["type_gold"] not in fr_rsn.TYPES_BLOCS:
            raise RefusGold("GOLD_TYPE", f"type gold inconnu : {b['type_gold']!r}")
    for s in g.get("style", []):
        if not isinstance(s, dict) or not all(k in s for k in ("id", "type_gold", "texte")):
            raise RefusGold("GOLD_STYLE", f"extrait de style invalide : {s!r}")
        if s["type_gold"] not in fr_rsn.DIMENSIONS_STYLE:
            raise RefusGold("GOLD_STYLE_TYPE", f"type de style inconnu : {s['type_gold']!r}")
    return g


def _stats_classes(oracle: list[str], pred: list[str], classes: list[str]) -> tuple[dict, dict]:
    support = collections.Counter(oracle)
    pred_c = collections.Counter(pred)
    tp = collections.Counter()
    for g, p in zip(oracle, pred):
        if g == p:
            tp[g] += 1
    par_classe = {}
    f1s = []
    for c in classes:
        if support[c] == 0 and pred_c[c] == 0:
            continue
        prec = tp[c] / pred_c[c] if pred_c[c] else 0.0
        rec = tp[c] / support[c] if support[c] else 0.0
        f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
        par_classe[c] = {
            "support": support[c], "predit": pred_c[c], "tp": tp[c],
            "precision": round(prec, 4), "rappel": round(rec, 4), "f1": round(f1, 4),
        }
        if support[c] > 0:
            f1s.append(f1)
    conf = collections.defaultdict(collections.Counter)
    for g, p in zip(oracle, pred):
        conf[g][p] += 1
    confiance = {g: {p: conf[g][p] for p in sorted(conf[g])} for g in sorted(conf)}
    return ({c: par_classe[c] for c in sorted(par_classe)},
            {"macro_f1": round(sum(f1s) / len(f1s), 4) if f1s else None,
             "matrice_confusion": confiance})


def _controle_permutations(oracle: list[str], pred: list[str], permutations: int,
                           graine: int) -> dict:
    obs = sum(1 for g, p in zip(oracle, pred) if g == p) / max(1, len(oracle))
    rng = random.Random(graine)
    nul = []
    labels = list(oracle)
    for _ in range(permutations):
        rng.shuffle(labels)
        nul.append(sum(1 for g, p in zip(labels, pred) if g == p) / max(1, len(labels)))
    moy = sum(nul) / len(nul) if nul else 0.0
    sd = (sum((x - moy) ** 2 for x in nul) / len(nul)) ** 0.5 if nul else 0.0
    p = (1 + sum(1 for x in nul if x >= obs)) / (1 + len(nul))
    return {
        "permutations": permutations, "graine": graine,
        "nul_moyen": round(moy, 4), "nul_sd": round(sd, 4),
        "nul_max": round(max(nul), 4) if nul else None, "p": round(p, 4),
    }


def evaluer(gold: dict, permutations: int = 1000, graine: int = 20261221) -> dict:
    blocs = gold["blocs"]
    docs = sorted({b["doc"] for b in blocs})
    preds = {}
    docs_gold = gold.get("documents") or {}
    for doc_id in docs:
        rel = docs_gold.get(doc_id)
        if rel is None:
            rel = next((r for i, r, _ in fr_rsn.DOCS_BANC if i == doc_id), None)
        if rel is None:
            raise RefusGold("GOLD_DOC", f"document inconnu : {doc_id}")
        chemin = pathlib.Path(rel)
        if not chemin.is_absolute():
            chemin = RACINE / chemin
        if not chemin.exists():
            raise RefusGold("GOLD_DOC", f"document introuvable : {chemin}")
        doc, ctx = fr_rsn.analyser_fr_detaille(chemin.read_text(encoding="utf-8"))
        for bidx, b in enumerate(ctx["blocs"]):
            preds[(doc_id, bidx)] = b["type"]
    oracle, pred = [], []
    par_doc = collections.defaultdict(lambda: [0, 0])
    for b in blocs:
        cle = (b["doc"], b["bloc"])
        if cle not in preds:
            raise RefusGold("GOLD_BLOC", f"bloc absent du document : {cle}")
        oracle.append(b["type_gold"])
        pred.append(preds[cle])
        par_doc[b["doc"]][1] += 1
        if b["type_gold"] == preds[cle]:
            par_doc[b["doc"]][0] += 1
    n = len(oracle)
    acc = sum(1 for g, p in zip(oracle, pred) if g == p) / n if n else 0.0
    support = collections.Counter(oracle)
    majoritaire = max(support.values()) / n if n else 0.0
    hasard = sum((support[c] / n) * (sum(1 for p in pred if p == c) / n)
                 for c in set(oracle) | set(pred)) if n else 0.0
    par_classe, extra = _stats_classes(oracle, pred, list(fr_rsn.TYPES_BLOCS))
    controle = _controle_permutations(oracle, pred, permutations, graine)
    structure = {
        "n": n, "justesse": round(acc, 4),
        "baseline_majorite": round(majoritaire, 4),
        "hasard_stratifie": round(hasard, 4),
        "macro_f1": extra["macro_f1"],
        "par_classe": par_classe,
        "matrice_confusion": extra["matrice_confusion"],
        "par_document": {d: {"justesse": round(v[0] / v[1], 4), "n": v[1]}
                         for d, v in sorted(par_doc.items())},
        "controle_permutations": controle,
    }

    style = {}
    if gold.get("style"):
        oracle_s, pred_s = [], []
        details = []
        for e in gold["style"]:
            deg, _ = fr_rsn._style_vecteur(e["texte"])
            row = dict(zip(fr_rsn.DIMENSIONS_STYLE, deg))
            top = max(fr_rsn.DIMENSIONS_STYLE, key=lambda k: (row[k], -fr_rsn.DIMENSIONS_STYLE.index(k)))
            oracle_s.append(e["type_gold"])
            pred_s.append(top)
            details.append({"id": e["id"], "attendu": e["type_gold"], "predit": top,
                            "ok": top == e["type_gold"],
                            "degres": {k: round(v, 4) for k, v in row.items()}})
        ns = len(oracle_s)
        acc_s = sum(1 for g, p in zip(oracle_s, pred_s) if g == p) / ns if ns else 0.0
        sup_s = collections.Counter(oracle_s)
        maj_s = max(sup_s.values()) / ns if ns else 0.0
        pc_s, ex_s = _stats_classes(oracle_s, pred_s, list(fr_rsn.DIMENSIONS_STYLE))
        ctrl_s = _controle_permutations(oracle_s, pred_s, permutations, graine)
        style = {
            "n": ns, "justesse": round(acc_s, 4),
            "baseline_majorite": round(maj_s, 4),
            "macro_f1": ex_s["macro_f1"], "par_classe": pc_s,
            "matrice_confusion": ex_s["matrice_confusion"],
            "controle_permutations": ctrl_s, "details": details,
        }
    return {
        "schema": "drave.fr-rsn.gold-mesure", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "gold": {"schema": gold.get("schema"), "version": gold.get("version"),
                 "blocs": len(blocs), "style": len(gold.get("style", []))},
        "structure": structure, "style": style,
        "limites": [
            "Gold d'agent déclaré, pas humain ; règles floues gelées avant l'annotation.",
            "Structure : blocs découpés par le modèle (on mesure le type, pas la frontière) ; 15 blocs aléatoires par document Gutenberg + tous les blocs de format-rsn.md.",
            "Style : 16 extraits réels, 4 par classe attendue (vers, dialogue, technique, prose dense) ; classe = argmax des 7 degrés de style ; les dimensions co-actives (exclamatif, narration) peuvent départager.",
            "Le contrôle par permutations mélange les étiquettes sur l'échantillon ; il ne remplace pas un gold humain.",
        ],
    }


def _main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Évalue le gold structure/style fr-RSN")
    ap.add_argument("--gold", default=str(RACINE / "reports/fr-rsn-gold.json"))
    ap.add_argument("--json", default=str(RACINE / "reports/fr-rsn-gold-mesure.json"))
    ap.add_argument("--permutations", type=int, default=1000)
    ap.add_argument("--graine", type=int, default=20261221)
    a = ap.parse_args(argv)
    try:
        gold = charger_gold(a.gold)
        res = evaluer(gold, a.permutations, a.graine)
    except RefusGold as e:
        print(f"REFUS gold : {e}", file=sys.stderr)
        return 3
    chemin = pathlib.Path(a.json)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                      encoding="utf-8")
    s = res["structure"]
    print(f"structure · n={s['n']} · justesse {s['justesse']:.4f} (majorité {s['baseline_majorite']:.4f}, "
          f"hasard stratifié {s['hasard_stratifie']:.4f}, macro F1 {s['macro_f1']:.4f}, "
          f"p={s['controle_permutations']['p']})")
    if res["style"]:
        st = res["style"]
        print(f"style · n={st['n']} · justesse {st['justesse']:.4f} (majorité {st['baseline_majorite']:.4f}, "
              f"macro F1 {st['macro_f1']:.4f}, p={st['controle_permutations']['p']})")
    print(f"JSON strict : {chemin}")
    return 0


if __name__ == "__main__":
    sys.exit(_main())
