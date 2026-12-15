#!/usr/bin/env python3
"""test_modele_natif_3_niveaux.py — banc du modèle natif à 3 niveaux (N1/N2/N3)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))

from tools.modele_natif_3niveaux import banc  # noqa: E402


def main():
    r = banc()
    assert r["verdict"], [k for k, v in r["criteres"].items() if not v]
    assert len(r["criteres"]) == 21
    assert r["n1"]["predications_exactes"]["n"] == 10
    assert r["n1"]["corps_neutres"]["n"] == 30
    assert r["n1"]["variantes_surface"]["n"] == 21
    assert r["n1"]["miroir_naturel"]["n"] == 10
    assert r["n1"]["miroir_synthetique"]["n"] == 20
    assert r["n1"]["refus"]["vide"] == 4 and r["n1"]["refus"]["canonique_malforme"] == 3
    assert r["n1"]["questions_parsees"]["n"] == 24
    assert r["n1"]["questions_variantes"]["n"] == r["n1"]["questions_variantes"]["total"] == 72
    assert r["n1"]["reel_neutre"]["encodees"] == 61 and r["n1"]["reel_neutre"]["refus"] == 3
    assert r["n1"]["reel_neutre"]["miroir_canonique"] == 61
    assert r["n1"]["questions_refus"]["n"] == 6
    assert r["n2"]["conformite"]["n"] == 5
    assert r["n2"]["noyau"]["n"] == r["n2"]["noyau"]["total"]
    assert r["n2"]["falsificateurs"] == r["n2"]["occurrences"]
    assert r["n2"]["compose_et"] == 0.4 and r["n2"]["compose_ou"] == 0.55
    assert r["n3"]["gold"]["n"] == 24 and r["n3"]["gold"]["statuts_ok"] == 24
    assert r["n3"]["questions_naturelles"]["n"] == 24
    assert r["n3"]["vue_sans_surface"]["n"] == r["n3"]["vue_sans_surface"]["total"] > 0
    assert r["n3"]["contexte_masque"]["n"] == 24
    assert r["n3"]["deterministe"]
    assert r["n3"]["table_vide_inconnu"]["n"] == 24
    assert r["n3"]["permutation_roles"]["n"] <= 4
    assert r["n3"]["sans_predicats"]["n"] <= 14
    assert all(r["n3"]["circularite"]["terminaisons"])
    print("Modèle natif 3 niveaux : 21/21 critères, N1 10/10 + questions 24/24 + variantes 72/72 + refus 6/6 + réel neutre 61/64, N2 18/18+5/5, N3 24/24, contrôles OK")


if __name__ == "__main__":
    main()
