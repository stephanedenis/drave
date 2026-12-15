#!/usr/bin/env python3
"""test_rsn_noyau.py — les trois niveaux de la RSN : noyau formel, faits flous, contexte.

Vérifie : tri-état (prouve/refute/inconnu), égalité réflexive/symétrique/transitive, ordre
transitif/antisymétrique, modus ponens, preuves invalides refusées, degré None dans le noyau,
composition floue min/max jamais promue, falsificateur, contexte structuré validé, id neutre
(corps seulement), refus des flottants dans le corps, déterminisme et conformité des cinq
adaptateurs.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))

from tools.rsn_interface import (RSNBase, RSNFlou, RSNFormel, RSNNatif,  # noqa: E402
                                 RSNProvenance, conformite)


def test_conformite():
    n = 0
    for nom, impl in (("RSNBase", RSNBase()), ("RSNFlou", RSNFlou()),
                      ("RSNProvenance", RSNProvenance()), ("RSNFormel", RSNFormel()),
                      ("RSNNatif", RSNNatif())):
        r = conformite(impl)
        assert r["conforme"], (nom, r)
        n += 1
    print(f"OK conformité : {n}/5 adaptateurs")


def test_noyau_preuves():
    f = RSNFormel()
    ab = f.assert_({"corps": {"type": "egalite", "a": "a", "b": "b"}})
    bc = f.assert_({"corps": {"type": "egalite", "a": "b", "b": "c"}})
    ba = f.assert_({"corps": {"type": "egalite", "a": "b", "b": "a"}})
    ac = f.assert_({"corps": {"type": "egalite", "a": "a", "b": "c"}})
    f.ajouter_axiome({"type": "egalite", "a": "a", "b": "b"})
    f.ajouter_axiome({"type": "egalite", "a": "b", "b": "c"})
    f.ajouter_axiome({"type": "difference", "a": "chat", "b": "chien"})
    assert f.promote(ab, {"regle": "axiome"}) == "prouve"
    assert f.promote(bc, {"regle": "axiome"}) == "prouve"
    assert f.promote(ba, {"regle": "egalite_symetrique", "premisse": ab}) == "prouve"
    assert f.promote(ac, {"regle": "egalite_transitive", "premisses": [ab, bc]}) == "prouve"
    assert f.query({"type": "egalite", "a": "chat", "b": "chien"})["statut"] == "refute"
    assert f.query({"type": "egalite", "a": "z", "b": "z"})["statut"] == "prouve"
    assert f.query({"type": "egalite", "a": "a", "b": "x"})["statut"] == "inconnu"
    # ordre
    oab = f.assert_({"corps": {"type": "ordre", "a": "x", "b": "y"}})
    obc = f.assert_({"corps": {"type": "ordre", "a": "y", "b": "z"}})
    oac = f.assert_({"corps": {"type": "ordre", "a": "x", "b": "z"}})
    f.ajouter_axiome({"type": "ordre", "a": "x", "b": "y"})
    f.ajouter_axiome({"type": "ordre", "a": "y", "b": "z"})
    f.promote(oab, {"regle": "axiome"})
    f.promote(obc, {"regle": "axiome"})
    assert f.promote(oac, {"regle": "ordre_transitif", "premisses": [oab, obc]}) == "prouve"
    assert f.query({"type": "ordre", "a": "z", "b": "x"})["statut"] == "refute"
    assert f.query({"type": "ordre", "a": "x", "b": "x"})["statut"] == "refute"
    # modus ponens
    impl = {"type": "implication", "si": {"type": "fait", "p": "x"},
            "alors": {"type": "fait", "p": "y"}}
    f.ajouter_axiome(impl)
    f.ajouter_axiome({"type": "fait", "p": "x"})
    ii = f.assert_({"corps": impl})
    ix = f.assert_({"corps": {"type": "fait", "p": "x"}})
    iy = f.assert_({"corps": {"type": "fait", "p": "y"}})
    f.promote(ii, {"regle": "axiome"})
    f.promote(ix, {"regle": "axiome"})
    assert f.promote(iy, {"regle": "modus_ponens", "premisses": [ii, ix]}) == "prouve"
    assert f.query({"type": "fait", "p": "y"})["statut"] == "prouve"
    # degré jamais dans le noyau
    for b in ({"type": "egalite", "a": "a", "b": "b"},
              {"type": "egalite", "a": "chat", "b": "chien"},
              {"type": "egalite", "a": "a", "b": "x"}):
        assert f.query(b)["degre"] is None, b
    print("OK noyau formel : tri-état, égalité, ordre, modus ponens, degré None")


def test_noyau_refus():
    f = RSNFormel()
    ax = f.assert_({"corps": {"type": "egalite", "a": "a", "b": "x"}})
    assert f.promote(ax) == "refuse"
    assert f.promote(ax, {"regle": "magie"}) == "refuse"
    assert f.promote(ax, {"regle": "egalite_symetrique", "premisse": ax}) == "refuse"
    # prémisse non prouvée
    p1 = f.assert_({"corps": {"type": "egalite", "a": "p", "b": "q"}})
    p2 = f.assert_({"corps": {"type": "egalite", "a": "q", "b": "r"}})
    p3 = f.assert_({"corps": {"type": "egalite", "a": "p", "b": "r"}})
    assert f.promote(p3, {"regle": "egalite_transitive", "premisses": [p1, p2]}) == "refuse"
    # flottant dans le corps refusé
    try:
        f.assert_({"corps": {"type": "egalite", "a": 1.5, "b": "x"}})
    except ValueError:
        pass
    else:
        raise AssertionError("un flottant dans le corps devrait être refusé")
    print("OK noyau refus : 4 preuves invalides + flottant")


def test_flou_contexte_falsificateur():
    r = RSNNatif()
    ctx = {"texte": "Le chat dort.", "span": [0, 7], "langue": "fr",
           "version": "t", "source_id": "s0"}
    b1 = {"type": "predication", "role": "agent", "forme": "chat", "cible": "dort"}
    b2 = {"type": "predication", "role": "lieu", "forme": "sur le toit", "cible": "dort"}
    i1 = r.assert_({"corps": b1, "contexte": ctx, "degre": 0.55,
                    "ce_qui_le_refuterait": "une phrase niant que le chat dort",
                    "provenance": {"operateur": "test"}})
    r.assert_({"corps": b2, "contexte": ctx, "degre": 0.40})
    et = r.compose([{"nom": "et", "si": [b1, b2], "mode": "et",
                     "alors": {"type": "conclusion", "forme": "c_et"}}])
    ou = r.compose([{"nom": "ou", "si": [b1, b2], "mode": "ou",
                     "alors": {"type": "conclusion", "forme": "c_ou"}}])
    assert et[0]["degre"] == 0.4 and ou[0]["degre"] == 0.55, (et, ou)
    q = r.query({"type": "conclusion", "forme": "c_et"})
    assert q["statut"] != "prouve" and q["degre"] == 0.4, q
    assert r.promote(q and et[0]["id"]) == "refuse"
    ex = r.explain(i1)
    assert ex["falsificateur"] == "une phrase niant que le chat dort", ex
    assert ex["contexte"]["source_id"] == "s0", ex
    # id neutre : même corps, autre contexte et autre degré -> même id
    i2 = r.assert_({"corps": b1, "contexte": {"texte": "Un chat dort.", "span": [0, 7],
                                              "langue": "fr", "version": "t2",
                                              "source_id": "s1"}, "degre": 0.2})
    assert i2 == i1
    # contexte hors bornes refusé
    try:
        r.assert_({"corps": {"type": "x"}, "degre": 0.5,
                   "contexte": {"texte": "abc", "span": [0, 99], "langue": "fr", "version": "t"}})
    except ValueError:
        pass
    else:
        raise AssertionError("un span hors bornes devrait être refusé")
    # degré hors [0,1] refusé
    try:
        r.assert_({"corps": {"type": "y"}, "degre": 1.5, "contexte": ctx})
    except ValueError:
        pass
    else:
        raise AssertionError("un degré hors [0,1] devrait être refusé")
    print("OK faits flous : min/max 0,4/0,55, jamais promus, falsificateur, contexte, id neutre")


def test_determinisme_rejeu():
    def executer():
        r = RSNNatif()
        ctx = {"texte": "Le chat dort.", "span": [0, 7], "langue": "fr", "version": "t"}
        b = {"type": "predication", "role": "agent", "forme": "chat", "cible": "dort"}
        i = r.assert_({"corps": b, "contexte": ctx, "degre": 0.55})
        return i, r.query(b), r.explain(i)
    a, b = executer(), executer()
    assert a == b
    print("OK déterminisme et rejeu (2 exécutions identiques)")


if __name__ == "__main__":
    test_conformite()
    test_noyau_preuves()
    test_noyau_refus()
    test_flou_contexte_falsificateur()
    test_determinisme_rejeu()
    print("RSN 3 niveaux : 5/5 tests")
