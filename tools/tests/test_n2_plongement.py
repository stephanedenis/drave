#!/usr/bin/env python3
"""test_n2_plongement.py — fonctions pures du plongement N2 (sans torch, CPU uniquement)."""
import itertools
import math
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

import numpy as np  # noqa: E402

from tools.n2_plongement import (charger_taches, controle_permute, cosinus,  # noqa: E402
                                 hasard_attendu, metriques, normaliser, normaliser_lignes,
                                 pooler_masque, serialiser_fait, serialiser_faits,
                                 serialiser_requete, tfidf_cosinus, tokeniser)


def test_serialisation():
    assert serialiser_fait("agent", "le chat", "dort") == "RSN1|agent=le chat>dort"
    assert serialiser_faits([["predicat", "dort", "chat"], ["agent", "le chat", "dort"]]) == (
        "RSN1|agent=le chat>dort;predicat=dort>chat")
    q = {"demande": "lieu", "filtres": {"predicat": "dort", "agent": "le chat"},
         "profondeur": 2}
    assert serialiser_requete(q) == "RSNQ|lieu|agent=le chat|predicat=dort|profondeur=2"
    # les filtres sont triés, la profondeur 1 implicite est omise
    assert serialiser_requete({"demande": "agent", "filtres": {"b": "2", "a": "1"}}) == (
        "RSNQ|agent|a=1|b=2")
    assert normaliser("  L'ÉCOLE  ") == "l'ecole"
    print("OK sérialisation : faits, faits triés, requête canonique, normalisation")


def test_pooler():
    etats = np.zeros((2, 3, 2), dtype=np.float32)
    etats[0, :2] = [[1.0, 2.0], [3.0, 4.0]]
    etats[0, 2] = [1e6, 1e6]  # padding à droite : doit être ignoré
    etats[1, :3] = [[2.0, 0.0], [0.0, 2.0], [2.0, 2.0]]
    longueurs = [2, 3]
    dernier = pooler_masque(etats, longueurs, "dernier")
    assert np.allclose(dernier, [[3.0, 4.0], [2.0, 2.0]]), dernier
    moyenne = pooler_masque(etats, longueurs, "moyenne")
    assert np.allclose(moyenne, [[2.0, 3.0], [4 / 3, 4 / 3]]), moyenne
    for appel in (lambda: pooler_masque(etats, longueurs, "max"),
                  lambda: pooler_masque(etats, [2, 4], "dernier"),
                  lambda: pooler_masque(etats, [2, 0], "moyenne")):
        try:
            appel()
        except ValueError:
            pass
        else:
            raise AssertionError("cas de pooling invalide accepté")
    norm = normaliser_lignes(np.array([[3.0, 4.0], [0.0, 0.0]], dtype=np.float32))
    assert np.allclose(norm[0], [0.6, 0.8]) and np.allclose(norm[1], [0.0, 0.0])
    print("OK pooling : dernier vs moyenne, padding ignoré, erreurs, normalisation L2")


def test_cosinus_metriques():
    # cosinus : diagonale parfaite, orthogonal
    q = np.array([[1.0, 0.0], [0.0, 2.0]], dtype=np.float32)
    d = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=np.float32)
    s = cosinus(q, d)
    assert np.allclose(s, [[1.0, 0.0], [0.0, 1.0]])
    # métriques : rang 2, multi-cibles, top-5 au-delà de 5
    scores = np.array([[3.0, 2.0, 1.0, 0.0, 0.0, 0.0]])
    m = metriques(scores, [[1]], k=5)
    assert m["n"] == 1 and m["m"] == 6
    assert math.isclose(m["top1"], 0.0) and math.isclose(m["top5"], 1.0)
    assert math.isclose(m["mrr"], 0.5)
    m2 = metriques(scores, [[5]])
    assert math.isclose(m2["top5"], 0.0) and math.isclose(m2["mrr"], 1 / 6)
    m3 = metriques(scores, [[1, 2]])
    assert math.isclose(m3["mrr"], 0.5)  # rang du premier pertinent = 2
    print("OK cosinus + métriques : top-1/top-5/MRR, multi-cibles, hors top-5")


def test_hasard_et_permute():
    # espérance analytique == moyenne exhaustive sur toutes les permutations (m=4)
    pertinents = [[0], [1, 2], [0, 2], [3]]
    m = 4
    attendu = hasard_attendu(pertinents, m, k=5)
    t1 = t5 = mr = 0.0
    perms = list(itertools.permutations(range(m)))
    for perm in perms:
        # perm[j] = document classé au rang j+1
        for rel in pertinents:
            r = next(i + 1 for i, doc in enumerate(perm) if doc in set(rel))
            t1 += r == 1
            t5 += r <= 5
            mr += 1.0 / r
    n = len(perms) * len(pertinents)
    assert math.isclose(attendu["top1"], t1 / n, rel_tol=0, abs_tol=1e-12)
    assert math.isclose(attendu["top5"], t5 / n, rel_tol=0, abs_tol=1e-12)
    assert math.isclose(attendu["mrr"], mr / n, rel_tol=0, abs_tol=1e-12)
    # une seule cible : top1=1/m, MRR=H_m/m
    h = hasard_attendu([[0]], 10)
    assert math.isclose(h["top1"], 0.1, abs_tol=1e-12)
    assert math.isclose(h["top5"], 0.5, abs_tol=1e-12)
    assert math.isclose(h["mrr"], sum(1 / k for k in range(1, 11)) / 10, abs_tol=1e-12)
    # contrôle permuté : une matrice diagonale parfaite s'effondre au hasard, de façon déterministe
    diag = np.eye(10, dtype=np.float32)
    pert = [[i] for i in range(10)]
    ev = metriques(diag, pert)
    assert ev["top1"] == 1.0 and ev["mrr"] == 1.0
    p1 = controle_permute(diag, pert, tirages=200, graine=3)
    p2 = controle_permute(diag, pert, tirages=200, graine=3)
    assert p1["mrr"] == p2["mrr"] and p1["top1"] == p2["top1"]
    assert abs(p1["top1"] - 0.1) < 0.06 and p1["mrr"] < 0.45, p1
    print("OK hasard analytique (exhaustif m=4) + contrôle permuté déterministe")


def test_tfidf():
    docs = ["Le chat dort sur le toit.", "Le chien mange la souris.",
            "La fille mange une pomme."]
    reqs = ["chat toit", "chien souris", "pomme", "xyzxyz inconnu"]
    s = tfidf_cosinus(docs, reqs)
    assert s.shape == (4, 3)
    assert [int(np.argmax(s[i])) for i in range(3)] == [0, 1, 2]
    assert np.allclose(s[3], 0.0)  # requête entièrement hors vocabulaire
    assert tokeniser("L'herbe, l'ÉCOLE !") == ["l", "herbe", "l", "école"]
    print("OK baseline TF-IDF : rangs corrects, OOV nul, tokenisation")


def test_taches():
    t1 = charger_taches()
    t2 = charger_taches()
    assert [t["nom"] for t in t1] == ["gold_requete_rsn_fait", "gold_question_fait",
                                      "reel61_texte_rsn", "naturel300_texte_rsn"]
    assert t1 == t2  # construction déterministe
    par_nom = {t["nom"]: t for t in t1}
    attendus = {"gold_requete_rsn_fait": (25, 34), "gold_question_fait": (21, 34),
                "reel61_texte_rsn": (61, 61), "naturel300_texte_rsn": (300, 300)}
    for nom, (nq, nd) in attendus.items():
        t = par_nom[nom]
        assert len(t["requetes"]) == nq and len(t["docs"]) == nd, (nom, len(t["requetes"]),
                                                                  len(t["docs"]))
        for q in t["requetes"]:
            assert q["pertinents"] and all(0 <= j < nd for j in q["pertinents"]), q
        for texte in [d["texte"] for d in t["docs"]] + [q["texte"] for q in t["requetes"]]:
            assert texte and len(texte.encode("utf-8")) <= 256, texte[:80]
    g = par_nom["gold_requete_rsn_fait"]
    assert all(d["texte"].startswith("RSN1|") for d in g["docs"])
    assert all(q["texte"].startswith("RSNQ|") for q in g["requetes"])
    assert sum(1 for q in g["requetes"] if len(q["pertinents"]) > 1) >= 2
    print("OK 4 tâches : 25/34, 21/34, 61/61, 300/300, cibles valides, <=256 octets")


def main():
    test_serialisation()
    test_pooler()
    test_cosinus_metriques()
    test_hasard_et_permute()
    test_tfidf()
    test_taches()
    print("N2 plongement : 6/6 tests (sans torch, CPU)")


if __name__ == "__main__":
    main()
