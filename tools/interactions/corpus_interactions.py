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
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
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
