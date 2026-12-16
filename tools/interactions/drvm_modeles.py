#!/usr/bin/env python3
"""drvm_modeles.py — A18 : comparaison de plusieurs modèles DRVM réels en features top-5.

Réutilise `PortDRVM` (binaire Rust `--drvm-forward`, top-5 logits) et le banc A/B de I09 ; pour
chaque modèle DRVM présent dans `work/`, mesure N1 format, N2 classe, N3 politique contre les
classiques (détecteur de format, Naïve Bayes, minimax exact) sur de petits corpus déterministes.
Négatif attendu : aucune tête n'est entraînée dans le DRVM ; le classique reste. Ajoute des
contrôles négatifs (modèle absent → blocage nommé ; égalité → classique ; φ invariant).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import natif_multisurface as N  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions.corpus_interactions import documents_formats  # noqa: E402
from tools.interactions.sondes import features_texte, aplatir  # noqa: E402

MODELES = ["work/n2h/base-propre.drvm", "work/n2k/base-multi.drvm", "work/n2j/base-nonambigu.drvm"]


def mesurer_modeles(modeles: list[str] | None = None) -> dict:
    modeles = modeles or MODELES
    docs = documents_formats(12)
    corps_tr = [({k: v for k, v in docs[i].items() if not k.startswith("_")}, docs[i]["_classe"])
                for i in (0, 6)]
    corps_te = [({k: v for k, v in docs[i].items() if not k.startswith("_")}, docs[i]["_classe"])
                for i in (1, 7)]
    pos = N._positions_morpion(5, seed=7)
    p_tr, p_te = pos[:3], (pos[3:5] or pos[:1])
    def _prompt(c):
        return json.dumps(c, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    res = []
    for modele in modeles:
        p = RACINE / modele
        entree = {"modele": modele, "disponible": p.is_file()}
        if not p.is_file():
            entree["blocage"] = "MODELE_DRVM_ABSENT"
            res.append(entree)
            continue
        port = N.PortDRVM(modele=p)
        entree["inspect"] = port.inspecter()
        ab = []
        try:
            # N1 : 1 doc train × 4 formats, 1 doc test × 4 formats
            c_tr = {k: v for k, v in docs[0].items() if not k.startswith("_")}
            c_te = {k: v for k, v in docs[1].items() if not k.startswith("_")}
            ids = F.formats_ids()
            Xtr = [{k: float(v) for k, v in port.caracteristiques(F.rendre(c_tr, fid)["surface"]).items()}
                   for fid in ids]
            Xte = [{k: float(v) for k, v in port.caracteristiques(F.rendre(c_te, fid)["surface"]).items()}
                   for fid in ids]
            m1 = N.SoftmaxNumpy(len(ids), seed=17).fit(Xtr, list(range(len(ids))))
            pred = m1.predict(Xte)
            ne1 = sum(1 for i, fid in enumerate(ids) if ids[pred[i]] == fid)
            cl1 = sum(1 for fid in ids if F.detecte(F.rendre(c_te, fid)["surface"]).get("format") == fid)
            ab.append(N._ab("N1 format", cl1 / len(ids), ne1 / len(ids), len(ids)))
            # N2 : 2 docs train, 2 docs test
            f_tr = [{k: float(v) for k, v in port.caracteristiques(_prompt(c)).items()}
                    for c, _ in corps_tr]
            f_te = [{k: float(v) for k, v in port.caracteristiques(_prompt(c)).items()}
                    for c, _ in corps_te]
            classes = ["classe-a", "classe-b"]
            m2 = N.SoftmaxNumpy(2, seed=19).fit(f_tr, [classes.index(y) for _, y in corps_tr])
            p2 = m2.predict(f_te)
            ne2 = sum(1 for i, (_, y) in enumerate(corps_te) if classes[p2[i]] == y)
            from tools.interactions.sondes import sonde
            cl2 = sonde(corps_tr, corps_te, lambda c: features_texte(aplatir(c)))["exactitude"]
            ab.append(N._ab("N2 classe", cl2, ne2 / max(1, len(corps_te)), len(corps_te)))
            # N3 : 3 états train, 2 test
            g_tr = [{k: float(v) for k, v in port.caracteristiques(_prompt(e)).items()} for e, _ in p_tr]
            g_te = [{k: float(v) for k, v in port.caracteristiques(_prompt(e)).items()} for e, _ in p_te]
            lab = sorted({c for _, c in p_tr})
            m3 = N.SoftmaxNumpy(len(lab), seed=23).fit(g_tr, [lab.index(c) for _, c in p_tr])
            p3 = m3.predict(g_te)
            ne3 = sum(1 for i, (_, c) in enumerate(p_te) if lab[p3[i]] == c)
            cl3 = sum(1 for e, c in p_te
                      if N.MO.decision(e, "exact").get("decision", {}).get("coup", {}).get("case") == c)
            ab.append(N._ab("N3 politique", cl3 / max(1, len(p_te)),
                            ne3 / max(1, len(p_te)), len(p_te)))
            entree["ab"] = ab
            entree["appels"] = port.appels
            entree["phi_invariant"] = all(
                len({tuple(sorted(port.caracteristiques(_prompt(
                    {k: v for k, v in docs[i].items() if not k.startswith("_")})).items()))
                     for _ in range(2)}) == 1 for i in (0, 1))
        except N.Refus as exc:
            entree["blocage"] = exc.code
            entree["message"] = exc.message
        res.append(entree)
    return {"schema": "drave.mesure.drvm_modeles", "version": 1, "modeles": res,
            "controles": {
                "aucun_ne_bat_classique": all(
                    all(x["gagnant"] == "classique" for x in e.get("ab", []))
                    for e in res if e.get("ab")),
                "blocages_nommes": all(("blocage" in e) or bool(e.get("ab")) for e in res),
            }}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", default=None)
    a = ap.parse_args(argv)
    m = mesurer_modeles()
    if a.mesure:
        p = pathlib.Path(a.mesure); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        for e in m["modeles"]:
            if "ab" in e:
                print(e["modele"], " · ".join(f"{x['tache']} {x['classique']} vs {x['neuronal']}→{x['gagnant']}" for x in e["ab"]), f"appels={e.get('appels')}")
            else:
                print(e["modele"], "blocage", e.get("blocage"))
        print("contrôles", m["controles"])
    return 0 if all(m["controles"].values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
