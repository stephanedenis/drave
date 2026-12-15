#!/usr/bin/env python3
"""test_n1_surface.py — le niveau N1 surface : encodeur, décodeur, miroir, contrôles.

Ce que le test verrouille :
  1. le **déterminisme** de l'encodeur (deux appels → même empreinte RSN) ;
  2. l'**encodeur** produit un State de tools/rsn.py avec faits et prédications ;
  3. le **refus du vide** : texte vide (ou sans lettre/chiffre) → 0 candidat, statut refus ;
  4. le **décodeur** ne lit que les corps de candidats (aucun Annotation.texte) et rend
     une surface canonique lisible ;
  5. le **miroir minimum** : RSN(surface) → surface canonique → RSN relue, même corps
     canonique et même empreinte sur les phrases témoins couvertes ;
  6. les **contrôles négatifs** : RSN corrompue (forme manquante, rôle inconnu, flottant)
     détectée par l'inspection et refusée par le décodeur ; rôles permutés → le miroir
     échoue ;
  7. la **non-fuite** : le corps brut contient `langue` et la surface exacte est
     reconstituable par les faits `graphème` ; `normaliser_rsn` retire `langue` sans
     modifier tools/rsn.py.
"""
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

import tools.n1_surface as n1  # noqa: E402
from tools.rsn import Candidate, State  # noqa: E402


def test_determinisme():
    for texte in ("Le chat dort sur le toit.",
                  "The cat sleeps on the roof.",
                  "Il a parlé à Marie de son projet."):
        e1 = n1.encoder(texte)
        e2 = n1.encoder(texte)
        assert e1.empreinte == e2.empreinte, f"empreinte instable sur {texte!r}"
        assert n1.empreinte_canonique(e1) == n1.empreinte_canonique(e2), texte
    print("OK déterminisme (2 runs = même empreinte RSN et canonique)")


def test_encodeur_rsn():
    etat = n1.encoder("Le chat dort sur le toit.")
    assert isinstance(etat, State), "encoder doit rendre un State"
    assert etat.candidats, "aucun candidat pour une phrase non vide"
    types = {c.corps.get("type") for c in etat.candidats}
    assert "fait" in types and "predication" in types, types
    canon = n1.corps_canonique(etat)
    assert canon["type"] == "n1.corps_canonique"
    assert any(p["role"] == "agent" for p in canon["predications"]), canon
    assert any(p["role"] == "predicat" for p in canon["predications"]), canon
    assert n1.inspecter_rsn(etat) == [], n1.inspecter_rsn(etat)
    print(f"OK encodeur : {len(etat.candidats)} candidats, "
          f"{len(canon['predications'])} prédications canoniques")


def test_refus_vide():
    for texte in ("", "   ", "...", "\n\t"):
        etat = n1.encoder(texte)
        assert etat.candidats == [], f"candidats inattendus pour {texte!r}"
        assert etat.statut == "refus", f"statut {etat.statut!r} pour {texte!r}"
        assert n1.decoder(etat) == "", "le décodeur doit rendre vide sur un refus"
    assert n1.encoder(None).statut == "refus"
    print("OK refus du vide (0 candidat, statut refus, décodeur vide)")


def test_decodeur_sans_annotation():
    # Une RSN construite à la main, sans Annotation ni champ texte : le décodeur ne
    # peut lire que les corps des candidats.
    etat = State("manuel", [
        Candidate({"type": "predication", "role": "agent", "forme": "Le chat",
                   "debut": 0, "fin": 7, "cible": {"forme": "dort"},
                   "niveau": 1, "langue": "fr"}),
        Candidate({"type": "predication", "role": "predicat", "forme": "dort",
                   "debut": 8, "fin": 12, "cible": {"forme": "chat"},
                   "niveau": 0, "langue": "fr"}),
    ])
    surface = n1.decoder(etat)
    assert surface == "Le chat dort.", repr(surface)
    assert not hasattr(etat, "texte"), "State ne porte pas de texte source"
    print("OK décodeur : surface canonique depuis les seuls corps de candidats")


def test_miroir_minimum():
    for texte in ("Le chat dort.", "Le chat dort sur le toit."):
        etat = n1.encoder(texte)
        surface = n1.decoder(etat)
        assert surface, f"décodeur vide sur {texte!r}"
        relu = n1.encoder(surface)
        assert n1.corps_canonique(etat) == n1.corps_canonique(relu), (
            f"corps canonique différent après miroir sur {texte!r}: {surface!r}")
        assert etat.empreinte == relu.empreinte, (
            f"empreinte brute différente après miroir sur {texte!r}: {surface!r}")
    print("OK miroir minimum : RSN → surface canonique → RSN relue")


def test_non_fuite_et_normalisation():
    texte = "Le chat dort."
    etat = n1.encoder(texte)
    assert all("langue" in c.corps for c in etat.candidats), "limite attendue non observée"
    normalise = n1.normaliser_rsn(etat)
    assert len(normalise.candidats) == len(etat.candidats)
    assert all("langue" not in c.corps for c in normalise.candidats)
    assert normalise.empreinte != etat.empreinte, "la langue entre donc dans l'empreinte brute"
    # La normalisation n'efface pas la fuite de surface : les faits graphème reconstituent
    # encore le texte exact.
    assert n1.reconstruire_par_faits(etat) == texte
    assert n1.reconstruire_par_faits(normalise) == texte
    assert "langue" not in n1.corps_canonique(etat)
    print("OK non-fuite : langue brute (100 %), normalisation langue=0, surface encore fuitée")


def test_controle_negatif():
    etat = n1.encoder("Le chat dort sur le toit.")
    index_pred = next(i for i, c in enumerate(etat.candidats)
                      if c.corps.get("type") == "predication")

    def corrompu(muter):
        candidats = []
        for i, c in enumerate(etat.candidats):
            corps = dict(c.corps)
            if i == index_pred:
                muter(corps)
            candidats.append(Candidate(corps, dict(c.annotation), c.statut,
                                       dict(c.provenance), dict(c.cout), c.score))
        return State(etat.id, candidats, parent=etat.parent,
                     profondeur=etat.profondeur, budget=dict(etat.budget),
                     statut=etat.statut)

    cas = {
        "forme_manquante": corrompu(lambda b: b.pop("forme", None)),
        "role_inconnu": corrompu(lambda b: b.__setitem__("role", "inventé")),
        "flottant_dans_corps": corrompu(lambda b: b.__setitem__("x", 0.5)),
    }
    for nom, altere in cas.items():
        assert n1.inspecter_rsn(altere), f"{nom} non détecté par l'inspection"
        try:
            n1.decoder(altere)
        except n1.RSNInvalide:
            pass
        else:
            raise AssertionError(f"{nom} : le décodeur aurait dû refuser")

    # Rôles permutés : la structure reste valide mais le miroir / l'invariance échouent.
    permute = n1.permuter_roles_rsn(etat)
    assert n1.inspecter_rsn(permute) == []
    assert n1.corps_canonique(permute) != n1.corps_canonique(etat)
    surface_permutee = n1.decoder(permute)
    relu = n1.encoder(surface_permutee)
    assert n1.corps_canonique(permute) != n1.corps_canonique(relu), (
        "le miroir devrait échouer sur des rôles permutés")
    print("OK contrôle négatif : RSN corrompue détectée, rôles permutés → miroir échoue")


if __name__ == "__main__":
    test_determinisme()
    test_encodeur_rsn()
    test_refus_vide()
    test_decodeur_sans_annotation()
    test_miroir_minimum()
    test_non_fuite_et_normalisation()
    test_controle_negatif()
    print("N1 surface : 7/7 tests")
