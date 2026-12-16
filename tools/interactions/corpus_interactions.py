#!/usr/bin/env python3
"""corpus_interactions.py — I07 : corpus multi-formats/actions et sondes de neutralité.

Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats
(`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,
`requete-http`, `evenement-ui`), des paires équivalentes et des paires négatives. Les sondes
sont des Naïve Bayes déterministes (`sondes.py`) sur des features du **corps** ; le découpage
est **par document** (8 train / 4 test) pour ne pas mesurer la mémorisation.

- **sonde de format** (corps → format) : doit être au **hasard** ;
- **sonde de classe** (corps → classe lexicale) : doit **réussir** ;
- **contrôles négatifs** : étiquettes de classe inversées → la sonde de classe chute ;
  format injecté dans le corps → la sonde de format réussit (le contrôle attrape la fuite).
Fiche : [`I07-corpus-sondes.md`](../../docs/pilotage/backlog/I07-corpus-sondes.md).

Usage :
  python3 -m tools.interactions.corpus_interactions --porte
  python3 -m tools.interactions.corpus_interactions --mesure reports/i07-corpus-interactions.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions.commun import empreinte  # noqa: E402
from tools.interactions.sondes import aplatir, features_texte, sonde  # noqa: E402

VOCAB_A = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta"]
VOCAB_B = ["etoile", "lune", "soleil", "riviere", "montagne", "foret"]
VOCAB_C = ["mer", "vent", "nuage", "pluie", "neige", "orage"]
VOCABS_CLASSES = {"classe-a": VOCAB_A, "classe-b": VOCAB_B, "classe-c": VOCAB_C}
SEUILS_ROBUSTESSE = {"format_max": 0.45, "classe_min": 0.85, "melangee_max": 0.50,
                     "fuite_min": 0.90, "chute_min": 0.40}


def documents_formats(n: int = 12) -> list[dict]:
    """12 documents neutres déterministes, deux classes lexicales (6 + 6)."""
    docs = []
    for i in range(n):
        classe = "classe-a" if i < n // 2 else "classe-b"
        vocab = VOCAB_A if i < n // 2 else VOCAB_B
        docs.append({
            "type": "document",
            "titre": f"Document {i} {vocab[i % len(vocab)]}",
            "paragraphes": [" ".join(vocab[(i + j) % len(vocab)] for j in range(6)),
                            " ".join(vocab[(i * 3 + j) % len(vocab)] for j in range(5))],
            "liste": [vocab[(i + 2) % len(vocab)]] if i % 2 == 0 else [],
            "_classe": classe,
        })
    return docs


def corpus_formats(n: int = 12) -> dict:
    docs = documents_formats(n)
    surfaces = []
    for d in docs:
        corps = {k: v for k, v in d.items() if not k.startswith("_")}
        for fid in F.formats_ids():
            surfaces.append((corps, fid, F.rendre(corps, fid, langue="fr")))
    return {"documents": docs, "surfaces": surfaces}


def corpus_actions() -> dict:
    actions = A._actions_mesure()
    lignes = []
    for act in actions:
        surfaces = A._surfaces(act)
        for fid, surface in surfaces.items():
            lignes.append((act, fid, surface))
    return {"actions": actions, "surfaces": lignes}


def documents_formats_robustes(n: int = 60) -> list[dict]:
    """60 documents déterministes, 3 classes équilibrées (20 chacune), 5 folds stratifiés."""
    classes = list(VOCABS_CLASSES)
    if n % len(classes) != 0 or (n // len(classes)) % 5 != 0:
        raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")
    par_classe = n // len(classes)
    docs = []
    for i in range(n):
        classe = classes[i // par_classe]
        vocab = VOCABS_CLASSES[classe]
        idx = i % par_classe
        docs.append({
            "type": "document",
            "titre": f"Document {i} {vocab[idx % len(vocab)]}",
            "paragraphes": [" ".join(vocab[(idx + j) % len(vocab)] for j in range(6)),
                            " ".join(vocab[(idx * 3 + j) % len(vocab)] for j in range(5))],
            "liste": [vocab[(idx + 2) % len(vocab)]] if idx % 2 == 0 else [],
            "_classe": classe,
            "_fold": idx % 5,
        })
    return docs


def _corps(d: dict) -> dict:
    return {k: v for k, v in d.items() if not k.startswith("_")}


def mesurer_robustesse(n: int = 60, folds: int = 5) -> dict:
    """Mesure I07 robuste : 60 docs, 3 classes, 5 folds, seuils pré-enregistrés."""
    docs = documents_formats_robustes(n)
    par_fold = []
    for fold in range(folds):
        train = [d for d in docs if d["_fold"] != fold]
        test = [d for d in docs if d["_fold"] == fold]
        # N1 format : corps → format ; le même corps existe dans les 3 formats
        tr_f = [(_corps(d), fid) for d in train for fid in F.formats_ids()]
        te_f = [(_corps(d), fid) for d in test for fid in F.formats_ids()]
        sf = sonde(tr_f, te_f, lambda c: features_texte(aplatir(c)))
        tr_fuite = [(dict(_corps(d), _format_injecte=fid), fid)
                    for d in train for fid in F.formats_ids()]
        te_fuite = [(dict(_corps(d), _format_injecte=fid), fid)
                    for d in test for fid in F.formats_ids()]
        sfu = sonde(tr_fuite, te_fuite,
                    lambda c: features_texte(aplatir(c) + " " + str(c.get("_format_injecte", ""))))
        # N2 classe : corps → classe (3 classes), puis étiquettes tournées côté train
        classes = sorted(VOCABS_CLASSES)
        tr_c = [(_corps(d), d["_classe"]) for d in train]
        te_c = [(_corps(d), d["_classe"]) for d in test]
        sc = sonde(tr_c, te_c, lambda c: features_texte(aplatir(c)))
        tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
        tr_mel = [(_corps(d), tourne[d["_classe"]]) for d in train]
        sm = sonde(tr_mel, te_c, lambda c: features_texte(aplatir(c)))
        par_fold.append({"fold": fold, "n_test": len(test),
                         "format": sf["exactitude"], "format_fuite": sfu["exactitude"],
                         "classe": sc["exactitude"], "classe_melangee": sm["exactitude"]})
    # invariance et collisions sur les 60 docs × 3 formats
    emps, invariance = [], 0
    for d in docs:
        corps = _corps(d)
        emp = empreinte(corps)
        emps.append(emp)
        ok = 0
        for fid in F.formats_ids():
            r = F.lire(F.rendre(corps, fid, langue="fr")["surface"], fid)
            ok += int(bool(r["ok"] and r["empreinte"] == emp))
        if ok == len(F.formats_ids()):
            invariance += 1
    collisions = len(emps) - len(set(emps))
    moy = lambda cle: round(sum(f[cle] for f in par_fold) / len(par_fold), 4)  # noqa: E731
    res = {
        "format_moyen": moy("format"), "format_max": max(f["format"] for f in par_fold),
        "format_fuite_moyen": moy("format_fuite"),
        "format_fuite_min": min(f["format_fuite"] for f in par_fold),
        "classe_moyen": moy("classe"), "classe_min": min(f["classe"] for f in par_fold),
        "classe_melangee_moyen": moy("classe_melangee"),
        "classe_melangee_max": max(f["classe_melangee"] for f in par_fold),
    }
    seuils = dict(SEUILS_ROBUSTESSE)
    controles = {
        "format_au_hasard": res["format_max"] <= seuils["format_max"],
        "format_fuite_attrapee": res["format_fuite_min"] >= seuils["fuite_min"],
        "classe_reussit": res["classe_min"] >= seuils["classe_min"],
        "melangee_chute": (res["classe_melangee_max"] <= seuils["melangee_max"]
                           and res["classe_moyen"] - res["classe_melangee_moyen"]
                           >= seuils["chute_min"]),
        "invariance_complete": invariance == len(docs),
        "aucune_collision": collisions == 0,
    }
    # actions : mêmes 12 actions × 3 surfaces que I07
    ca = corpus_actions()
    interp = parite = 0
    for act in ca["actions"]:
        surfaces = A._surfaces(act)
        emps_a = []
        for fid, surface in surfaces.items():
            r = A.interpreter(surface, fid)
            if r["ok"]:
                interp += 1
                emps_a.append(r["empreinte"])
        if len(emps_a) == len(surfaces) and len(set(emps_a)) == 1:
            parite += 1
    return {
        "schema": "drave.mesure.corpus_interactions.robustesse",
        "version": 1,
        "n_docs": len(docs), "classes": sorted(VOCABS_CLASSES), "folds": folds,
        "seuils_pre_enregistres": seuils,
        "par_fold": par_fold,
        "agregats": res,
        "invariance": invariance, "invariance_total": len(docs), "collisions": collisions,
        "actions": {"n": len(ca["actions"]), "interpretations_ok": interp,
                    "surfaces": len(ca["surfaces"]), "parite": parite},
        "controles": controles,
    }


def porte_robustesse() -> int:
    m = mesurer_robustesse()
    erreurs = [f"contrôle {k} faux ({v})" for k, v in m["controles"].items() if not v]
    a = m["actions"]
    if a["interpretations_ok"] != a["surfaces"] or a["parite"] != a["n"]:
        erreurs.append(f"actions : {a}")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    r = m["agregats"]
    print(f"  ✅ porte robustesse I07 verte : {m['n_docs']} docs, {len(m['classes'])} classes, "
          f"{m['folds']} folds · format max {r['format_max']} · fuite min {r['format_fuite_min']} · "
          f"classe min {r['classe_min']} · mélangée max {r['classe_melangee_max']} · "
          f"invariance {m['invariance']}/{m['invariance_total']}")
    return 0


def _docs_par_classe(docs: list[dict], i: int) -> dict:
    return {k: v for k, v in docs[i].items() if not k.startswith("_")}


def mesurer() -> dict:
    cf = corpus_formats()
    docs = cf["documents"]
    # invariance / collisions sur les paires équivalentes et négatives
    empreintes_par_doc = []
    invariance_ok = 0
    total_formats = 0
    for d in docs:
        corps = {k: v for k, v in d.items() if not k.startswith("_")}
        emp = empreinte(corps)
        emps = []
        for fid in F.formats_ids():
            r = F.lire(F.rendre(corps, fid, langue="fr")["surface"], fid)
            total_formats += 1
            if r["ok"] and r["empreinte"] == emp:
                emps.append(r["empreinte"])
        if len(emps) == len(F.formats_ids()):
            invariance_ok += 1
        empreintes_par_doc.append(emp)
    collisions = len(empreintes_par_doc) - len(set(empreintes_par_doc))
    # sondes — découpage par document
    train_docs, test_docs = docs[:8], docs[8:]
    train_f, test_f = [], []
    for d in train_docs:
        corps = {k: v for k, v in d.items() if not k.startswith("_")}
        for fid in F.formats_ids():
            train_f.append((corps, fid))
    for d in test_docs:
        corps = {k: v for k, v in d.items() if not k.startswith("_")}
        for fid in F.formats_ids():
            test_f.append((corps, fid))
    sonde_format = sonde(train_f, test_f, lambda c: features_texte(aplatir(c)))
    # contrôle négatif du contrôle : format injecté dans le corps → la sonde doit réussir
    train_fuite = [(dict(c, _format_injecte=fid), fid) for c, fid in train_f]
    test_fuite = [(dict(c, _format_injecte=fid), fid) for c, fid in test_f]
    sonde_format_fuite = sonde(
        [(c, fid) for (c, fid) in train_fuite], test_fuite,
        lambda c: features_texte(aplatir(c) + " " + str(c.get("_format_injecte", ""))))
    # sonde de classe (train 8 docs, test 4 docs)
    sonde_classe = sonde(
        [(_docs_par_classe(docs, i), docs[i]["_classe"]) for i in range(8)],
        [(_docs_par_classe(docs, i), docs[i]["_classe"]) for i in range(8, 12)],
        lambda c: features_texte(aplatir(c)))
    # contrôle négatif : étiquettes de classe inversées côté train
    inverse = {"classe-a": "classe-b", "classe-b": "classe-a"}
    sonde_classe_melangee = sonde(
        [(_docs_par_classe(docs, i), inverse[docs[i]["_classe"]]) for i in range(8)],
        [(_docs_par_classe(docs, i), docs[i]["_classe"]) for i in range(8, 12)],
        lambda c: features_texte(aplatir(c)))
    # actions : interprétation, parité, collisions, refus
    ca = corpus_actions()
    interpretations_ok = 0
    emps_par_action = []
    parites = 0
    for act in ca["actions"]:
        surfaces = A._surfaces(act)
        emps = []
        for fid, surface in surfaces.items():
            r = A.interpreter(surface, fid)
            if r["ok"]:
                interpretations_ok += 1
                emps.append(r["empreinte"])
        if len(emps) == len(surfaces) and len(set(emps)) == 1:
            parites += 1
        if emps:
            emps_par_action.append(emps[0])
    refus_cas = {
        "verbe_inconnu": ("voler case:0", "commande-console", "ACTION_INCONNUE"),
        "cible_invalide": ("jouer case:9", "commande-console", "CIBLE_INVALIDE"),
        "parametre_manquant": ("traduire texte de=fr vers=en", "commande-console", "PARAMETRE_MANQUANT"),
        "mode_invalide": ("traduire texte de=fr vers=en texte=x mode=magique",
                          "commande-console", "PARAMETRE_INVALIDE"),
        "format_inconnu": ("jouer case:4", "inconnu", "FORMAT_ACTION_INCONNU"),
        "json_illisible": ("{", "requete-http", "FORMAT_ILLISIBLE"),
    }
    refus = {}
    for nom, (surface, fid, attendu) in refus_cas.items():
        r = A.interpreter(surface, fid)
        refus[nom] = bool(not r["ok"] and r.get("refus", {}).get("code") == attendu)
    return {
        "schema": "drave.mesure.corpus_interactions",
        "version": 1,
        "formats": {
            "documents": len(docs),
            "formats": F.formats_ids(),
            "surfaces": total_formats,
            "paires_equivalentes_ok": invariance_ok,
            "paires_negatives": len(docs) * (len(docs) - 1) // 2,
            "collisions": collisions,
        },
        "sondes": {
            "format": sonde_format,
            "format_fuite": sonde_format_fuite,
            "classe": sonde_classe,
            "classe_melangee": sonde_classe_melangee,
        },
        "actions": {
            "n": len(ca["actions"]),
            "surfaces": len(ca["surfaces"]),
            "interpretations_ok": interpretations_ok,
            "parite_actions": parites,
            "empreintes_uniques": len(set(emps_par_action)),
            "refus": refus,
        },
        "controles": {
            "sonde_format_au_hasard": sonde_format["exactitude"] <= max(0.5, sonde_format["hasard"] + 0.15),
            "sonde_format_fuite_attrapee": sonde_format_fuite["exactitude"] > 0.7,
            "sonde_classe_reussit": sonde_classe["exactitude"] >= 0.75,
            "sonde_classe_melangee_chute": (sonde_classe_melangee["exactitude"]
                                            <= sonde_classe["exactitude"] - 0.25),
        },
    }


def porte() -> int:
    m = mesurer()
    erreurs = []
    f, s, a, c = m["formats"], m["sondes"], m["actions"], m["controles"]
    if f["paires_equivalentes_ok"] != f["documents"]:
        erreurs.append(f"invariance : {f['paires_equivalentes_ok']}/{f['documents']}")
    if f["collisions"] != 0:
        erreurs.append(f"collisions : {f['collisions']}")
    for nom, ok in c.items():
        if not ok:
            erreurs.append(f"contrôle {nom} faux")
    if a["interpretations_ok"] != a["surfaces"] or a["parite_actions"] != a["n"]:
        erreurs.append(f"actions : {a}")
    if not all(a["refus"].values()):
        erreurs.append(f"refus actions : {a['refus']}")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print(f"  ✅ porte corpus verte : {f['documents']} docs × {len(f['formats'])} formats, "
          f"{a['n']} actions × 3 surfaces, sondes format={s['format']['exactitude']} / "
          f"classe={s['classe']['exactitude']} (fuite attrapée {s['format_fuite']['exactitude']})")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--porte-robustesse", action="store_true")
    ap.add_argument("--mesure", metavar="JSON", default=None)
    ap.add_argument("--mesure-robustesse", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    if a.porte_robustesse:
        return porte_robustesse()
    if a.mesure_robustesse:
        m = mesurer_robustesse()
        p = pathlib.Path(a.mesure_robustesse)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        r = m["agregats"]
        print(f"  robustesse I07 : {m['n_docs']} docs × {len(m['classes'])} classes × {m['folds']} folds")
        print(f"  format moyen {r['format_moyen']} (max {r['format_max']}) · fuite min {r['format_fuite_min']}"
              f" · classe min {r['classe_min']} · mélangée max {r['classe_melangee_max']}"
              f" · invariance {m['invariance']}/{m['invariance_total']} · collisions {m['collisions']}")
        print(f"  contrôles {sum(1 for v in m['controles'].values() if v)}/{len(m['controles'])}"
              f" · actions {m['actions']['interpretations_ok']}/{m['actions']['surfaces']}"
              f" · parité {m['actions']['parite']}/{m['actions']['n']}")
        print(f"  écrit : {p}")
        return 0 if all(m["controles"].values()) else 1
    if a.mesure:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        f, s, a2 = m["formats"], m["sondes"], m["actions"]
        print(f"  corpus : {f['documents']} docs × {len(f['formats'])} formats = {f['surfaces']} surfaces"
              f" · invariance {f['paires_equivalentes_ok']}/{f['documents']} · collisions {f['collisions']}")
        print(f"  sondes : format {s['format']['exactitude']} (hasard {s['format']['hasard']})"
              f" · fuite {s['format_fuite']['exactitude']}"
              f" · classe {s['classe']['exactitude']} · mélangée {s['classe_melangee']['exactitude']}")
        print(f"  actions : {a2['interpretations_ok']}/{a2['surfaces']} interprétations"
              f" · parité {a2['parite_actions']}/{a2['n']} · refus {sum(1 for v in a2['refus'].values() if v)}/6")
        print(f"  écrit : {p}")
        ok = (f["paires_equivalentes_ok"] == f["documents"] and f["collisions"] == 0
              and all(m["controles"].values())
              and a2["interpretations_ok"] == a2["surfaces"]
              and a2["parite_actions"] == a2["n"] and all(a2["refus"].values()))
        return 0 if ok else 1
    print("usage : --porte | --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
