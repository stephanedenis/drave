#!/usr/bin/env python3
"""fr_rsn_lex_fr.py — extension morphologique française **opt-in** (F7, CPU).

Repli déterministe pour les mots de contenu français absents du lexique V14 consolidé
(22 999 mots) : pluriel/féminin des noms et adjectifs (`droits→droit`, `grande→grand`,
`libertés→liberté`), adverbes en `-ment` (`froidement→froid`, `tristement→triste`),
conjugaisons régulières (`donnait→donner`, `dormait→dormir`, `partit→partir`,
`mangeant→manger`, `fixés→fixer`, `étonné→étonner`) ; le vecteur V14 exact de la base
est repris. Les règles sont **filtrées par le POS heuristique** du mot observé, les mots
grammaticaux fermés sont exclus, et une base se terminant par `qu` (élision `quelqu'`) est
refusée.

Le pack français par défaut reste `aucune` : l'extension est opt-in
(`--extension-lex-fr morphologie` ou `extension_lexicale_fr="morphologie"`), pour ne pas
changer F1b/F1c/T2 tant que la décision par défaut n'est pas prise (F7-bis).

Usage :
  python3 tools/fr_rsn_lex_fr.py --evaluer --json reports/fr-rsn-lex-fr.json
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import fr_rsn  # noqa: E402

EXTENSIONS = ("aucune", "morphologie")


def normaliser(mot: str) -> str:
    return mot.lower().replace("’", "'")


def candidats_morphologiques_fr(mot: str, pos: str | None = None) -> list[str]:
    """Candidats de base français, ordonnés, longueur ≥ 3, filtrés par le POS."""
    w = normaliser(mot)
    out: list[str] = []

    def add(x: str):
        if len(x) >= 3 and x != w and x not in out and not x.endswith("qu"):
            out.append(x)

    if pos in ("NOUN", "ADJ"):
        if w.endswith(("s", "x")):
            add(w[:-1])
        if w.endswith("es"):
            add(w[:-2])
        if w.endswith("e"):
            add(w[:-1])
    if pos == "ADV" and w.endswith("ment") and len(w) > 6:
        b = w[:-4]
        if b.endswith("e"):
            add(b[:-1])
        add(b)
        if w.endswith("ement"):
            add(w[:-5])
            add(w[:-5] + "e")
    if pos in ("VERB", "ADJ"):
        if w.endswith("ées") and len(w) > 5:
            add(w[:-3] + "er"); add(w[:-2] + "er"); add(w[:-3]); add(w[:-2])
        if w.endswith("ée") and len(w) > 4:
            add(w[:-2] + "er"); add(w[:-1] + "er"); add(w[:-2]); add(w[:-1])
        if w.endswith("é") and len(w) > 3:
            add(w[:-1] + "er"); add(w[:-1]); add(w[:-2] + "er")
        if w.endswith("ant") and len(w) > 4:
            s = w[:-3]
            for inf in ("er", "ir", "re", "e"):
                add(s + inf)
    if pos == "VERB":
        for suf in ("aient", "ais", "ait", "ions", "iez", "ons", "ez", "ent", "es", "e",
                    "it", "is", "îmes", "îtes", "irent", "us", "ue", "ues", "i", "ie",
                    "ies", "u"):
            if w.endswith(suf) and len(w) > len(suf) + 2:
                s = w[:-len(suf)]
                for inf in ("er", "ir", "re"):
                    add(s + inf)
                add(s)
    return out


def resoudre_morphologie_fr(mot: str, degres: dict,
                            pos: str | None = None) -> tuple[tuple[float, ...], str] | None:
    """Rend `(vecteur, base)` si la base est au lexique, sinon `None`."""
    w = normaliser(mot)
    if w in fr_rsn._vocabulaire_ferme("fr") or w in fr_rsn.STOPWORDS_FR:
        return None
    if w in degres:
        return tuple(degres[w]), w
    for c in candidats_morphologiques_fr(w, pos):
        if c in degres and c not in fr_rsn._vocabulaire_ferme("fr"):
            return tuple(degres[c]), c
    return None


def evaluer_f1b(work: pathlib.Path | None = None) -> dict:
    """Compare le banc F1b (4 documents FR) sans extension et avec morphologie."""
    base = fr_rsn.mesurer(work=None, extension_lexicale_fr="aucune")
    ext = fr_rsn.mesurer(work=work, extension_lexicale_fr="morphologie")

    def compact(res):
        docs = {}
        for d in res["documents"]:
            docs[d["id"]] = {
                "couverture": d["rsn"]["couverture"], "inconnu": d["rsn"]["inconnu"],
                "confiance": d["rsn"]["confiance"],
                "extension": d["rsn"].get("extension_lexicale_fr"),
                "semantique_chrf": d["rejeu"]["ablations"]["semantique"]["chrf"],
                "semantique_nu_chrf": d["rejeu"]["ablations"]["semantique_nu"]["chrf"],
                "miroir_hash_semantique": d["rejeu"]["ablations"]["semantique"]["hash_identique"],
                "complet_exact": d["rejeu"]["complet"]["texte_exact"],
            }
        return {"agregat": res["agregat"], "documents": docs}
    return {"avant": compact(base), "apres": compact(ext)}


def evaluer_t2_fr(work: pathlib.Path | None = None) -> dict:
    """Compare le test T0 FR (4 739 paragraphes) sans extension et avec morphologie."""
    from tools import traduction_rsn_t2_fr_rsn as t2
    work = work if work is not None else (RACINE / "work/traduction-rsn")
    data = t2.charger_t0(work)
    train = "\n\n".join(data["train"]["fr"]) + "\n"
    tests = data["test"]["fr"]

    def run(mode):
        t0 = time.perf_counter()
        table = fr_rsn.construire_table_realisation(train, extension_lexicale_fr=mode)
        d_table = time.perf_counter() - t0
        n = len(tests)
        cov = inn = conf = 0.0
        sem, nu = [], []
        exact = valid = lines = hashes = 0
        acc = []
        t0 = time.perf_counter()
        for texte in tests:
            doc = fr_rsn.analyser_fr(texte, extension_lexicale_fr=mode)
            if not fr_rsn.rsn_codec.verifier(doc):
                valid += 1
            ann = doc["annotation"]
            cov += ann["couverture"]; inn += ann["inconnu"]
            conf += ann["confiance"] if ann["confiance"] is not None else 0.0
            out_c = fr_rsn.realiser_fr(doc, "complet")
            exact += int(out_c == texte)
            out_s = fr_rsn.realiser_fr(doc, "semantique", table=table)
            sem.append(fr_rsn.chrf(out_s, texte))
            doc_s = fr_rsn.analyser_fr(out_s, extension_lexicale_fr=mode)
            if doc_s["annotation"]["structure"]["lignes"] == ann["structure"]["lignes"]:
                lines += 1
            if doc_s.get("sha256") == doc.get("sha256"):
                hashes += 1
            acc.append(fr_rsn.mesurer_rejeu(texte, out_s, doc, doc_s)["accord_atomes"])
            out_nu = fr_rsn.realiser_fr(doc, "semantique_nu", table=table)
            nu.append(fr_rsn.chrf(out_nu, texte))
        d_eval = time.perf_counter() - t0
        return {
            "n": n, "table_entrees": len(table), "table_duree_s": round(d_table, 3),
            "rsn_valides": valid, "couverture_moyenne": round(cov / n, 4),
            "inconnu_moyen": round(inn / n, 4), "confiance_moyenne": round(conf / n, 4),
            "complet_exact": exact,
            "semantique_chrf_moyen": round(sum(sem) / n, 4),
            "semantique_nu_chrf_moyen": round(sum(nu) / n, 4),
            "delta_semantique_moins_nu": round((sum(sem) - sum(nu)) / n, 4),
            "lignes_identiques": lines, "miroir_hash_identique": hashes,
            "accord_atomes_moyen": round(sum(acc) / len(acc), 4),
            "duree_eval_s": round(d_eval, 3),
        }
    return {"avant": run("aucune"), "apres": run("morphologie")}


def mesurer(work: pathlib.Path | None = None) -> dict:
    """Banc F7 : extension morphologique française optionnelle (F1b + T2 FR + contrôle)."""
    t0 = time.perf_counter()
    f1b = evaluer_f1b()
    t1 = time.perf_counter()
    t2 = evaluer_t2_fr(work=pathlib.Path(work) if work else None)
    # contrôle : exemples de faux positifs rejetés / acceptés
    degres = fr_rsn._instrument()["degres"]
    exemples = {}
    for mot, pos in (("libertés", "NOUN"), ("sociale", "NOUN"), ("froidement", "ADV"),
                     ("dormait", "VERB"), ("partit", "VERB"), ("étonné", "ADJ"),
                     ("mangeant", "VERB"), ("quelque", "NOUN"), ("sans", "PREP")):
        r = resoudre_morphologie_fr(mot, degres, pos=pos)
        exemples[mot] = {"pos": pos, "base": r[1] if r else None,
                         "connu_lexique": mot in degres}
    return {
        "schema": "drave.fr-rsn-lex-fr", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "modele": fr_rsn.VERSION_MODELE, "langue": "fra",
        "decision": "extension morphologique française opt-in ; défaut = aucune (F1b/F1c/T2 inchangés)",
        "f1b": f1b, "t2_fr": t2,
        "controles": {
            "exemples": exemples,
            "filtre_pos": "règles seulement pour POS NOUN/ADJ/VERB/ADV ; fermés exclus ; base ne finit pas par qu",
            "ferme_exclu": "quelque et sans exclus (vocabulaire fermé français)",
            "defaut_inchange": "extension_lexicale_fr='aucune' par défaut",
        },
        "duree_totale_s": round(time.perf_counter() - t0, 3),
        "limites": [
            "Extension opt-in : le pack français par défaut reste le lexique V14 seul (F1b/F1c/T2 inchangés).",
            "Règles morphologiques régulières seulement : pas d'irréguliers (chevaux→cheval), pas de noms propres, pas de dérivation sémantique fine.",
            "POS heuristique français ; faux positifs possibles (berline→berlin, sire→sir, subite→subit) ; aucune validation humaine.",
            "Le vecteur V14 de la base est copié comme approximation du sens fléchi.",
            "F1b : 4 documents FR ; T2 FR : 4 739 paragraphes uniques du test T0, tables train T0 hors test (fuite déjà contrôlée à 0 dans T2).",
            "Le mode sémantique reste une reconstruction de la même langue, pas une traduction.",
        ],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Extension morphologique française opt-in (F7)")
    ap.add_argument("--evaluer", action="store_true")
    ap.add_argument("--json", default=str(RACINE / "reports/fr-rsn-lex-fr.json"))
    ap.add_argument("--work", default=None)
    a = ap.parse_args(argv)
    if not a.evaluer:
        ap.print_help()
        return 0
    res = mesurer(pathlib.Path(a.work) if a.work else None)
    chemin = pathlib.Path(a.json)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                      encoding="utf-8")
    print("F1b", res["f1b"]["avant"]["agregat"]["chrf_semantique_macro"], "->",
          res["f1b"]["apres"]["agregat"]["chrf_semantique_macro"])
    print("T2 FR cov", res["t2_fr"]["avant"]["couverture_moyenne"], "->",
          res["t2_fr"]["apres"]["couverture_moyenne"], "sém", res["t2_fr"]["avant"]["semantique_chrf_moyen"],
          "->", res["t2_fr"]["apres"]["semantique_chrf_moyen"])
    print(f"JSON strict : {chemin}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
