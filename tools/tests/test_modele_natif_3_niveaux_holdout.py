#!/usr/bin/env python3
"""test_modele_natif_3_niveaux_holdout.py — validation hors gold du modèle à trois niveaux.

10 phrases, 20 questions et une chaîne de 2 pas écrites APRÈS le banc, sans réglage : la
surface passe par N1 (`requete_texte`), les phrases par N1/N2, la réponse par N3 seule ; une
question sans réponse doit rendre `inconnu`.
"""
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import ModeleNatif3Niveaux  # noqa: E402


def main():
    hold = json.loads((RACINE / "tools/tests/trois_niveaux/holdout.json").read_text(encoding="utf-8"))
    gold = json.loads((RACINE / "tools/tests/trois_niveaux/gold.json").read_text(encoding="utf-8"))
    textes_gold = {s["texte"] for s in gold["statements"]}
    toutes = list(hold["phrases"]) + list(hold.get("chaines", {}).get("phrases", []))
    assert not (set(toutes) & textes_gold), "la validation hors gold recoupe le gold"
    m = ModeleNatif3Niveaux()
    for i, p in enumerate(hold["phrases"]):
        m.ingerer(p, f"h{i}")
    ok = 0
    for q in hold["questions"]:
        r = m.repondre(m.n1.requete_texte(q["texte"]))
        bon = r["reponse"] == q["attendu"]
        ok += bon
        if not bon:
            print(f"  ❌ {q['texte']} → {r['reponse']} (attendu {q['attendu']})")
    n = len(hold["questions"])
    assert ok == n, f"{ok}/{n}"
    # chaîne hors gold
    chaine = hold.get("chaines")
    if chaine:
        m2 = ModeleNatif3Niveaux()
        for i, p in enumerate(chaine["phrases"]):
            m2.ingerer(p, f"c{i}")
        okc = 0
        for q in chaine["requetes"]:
            r = m2.repondre(q["requete"])
            bon = r["reponse"] == q["attendu"]
            okc += bon
            if not bon:
                print(f"  ❌ chaîne {q['requete']} → {r['reponse']} (attendu {q['attendu']})")
        nc = len(chaine["requetes"])
        assert okc == nc, f"chaînes {okc}/{nc}"
        print(f"Modèle natif 3 niveaux — hors gold : {ok}/{n} ({len(hold['phrases'])} phrases, {n} questions, 0 recoupement) · chaînes {okc}/{nc}")
    else:
        print(f"Modèle natif 3 niveaux — hors gold : {ok}/{n} ({len(hold['phrases'])} phrases, {n} questions, 0 recoupement)")


if __name__ == "__main__":
    main()
