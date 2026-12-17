#!/usr/bin/env python3
"""test_n1_surface_neutre.py — projection neutre N1, non-fuite, contrôles.

Verrouille :
  1. la projection neutre est déterministe et idempotente (corps, annotations,
     empreinte, annotation_source) ;
  2. aucun corps neutre ne porte langue/span/graphème/mot/pos/métadonnée de surface ;
     la source est déplacée dans l'annotation séparée (hors corps, hors empreinte) ;
  3. les prédications neutres conservent exactement les prédications normalisées
     (rôle du vocabulaire fermé, forme/cible canonisées) ;
  4. les contrôles négatifs : textes vides refusés, RSN corrompue refusée, rôles
     permutés changent les corps, corps de surface nettoyé ;
  5. la compatibilité avec N2RSN (corps {type, role, forme, cible} admis, contexte
     source séparé et masqué par VueSansSurface) et le décodeur neutre (notation
     canonique, sans annotation) ;
  6. deux exécutions du banc donnent le même digest.
"""
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

import tools.n1_surface as n1  # noqa: E402
import tools.n1_surface_neutre as v2  # noqa: E402
import tools.rsn as rsn  # noqa: E402
from tools.rsn import Candidate, State  # noqa: E402

_CACHE = {}


def _corpus_projete():
    """(item, etat_brut, etat_neutre) pour les 64 phrases, calculé une fois."""
    if "corpus" not in _CACHE:
        items, _sources = n1._charger_corpus()
        rows = []
        for item in items:
            brut = n1.encoder(item["texte"])
            neutre = v2.projeter_neutre(brut, source_id=item["id"])
            rows.append((item, brut, neutre))
        _CACHE["corpus"] = rows
    return _CACHE["corpus"]


def test_projection_idempotente_et_deterministe():
    for texte in ("Le chat dort sur le toit.",
                  "J'ai vu l'homme avec le télescope.",
                  "The cat sleeps on the roof.",
                  "Il a parlé à Marie de son projet."):
        e1 = n1.encoder(texte)
        e2 = n1.encoder(texte)
        p1 = v2.projeter_neutre(e1, source_id="t")
        p2 = v2.projeter_neutre(e2, source_id="t")
        p3 = v2.projeter_neutre(p1)
        assert isinstance(p1, rsn.State) and isinstance(p1, v2.EtatNeutre)
        assert p1.empreinte == p2.empreinte
        assert v2._json_etat_complet(p1) == v2._json_etat_complet(p2), texte
        assert p1.empreinte == p3.empreinte
        assert v2._json_etat_complet(p1) == v2._json_etat_complet(p3), texte
        assert p1.annotation_source == p3.annotation_source, texte
        assert v2.inspecter_neutre(p1) == [], v2.inspecter_neutre(p1)
    print("OK projection neutre : déterministe, idempotente, contrat respecté")


def test_zero_fuite_dans_corps_neutre():
    rows = _corpus_projete()
    interdits = {"langue", "debut", "fin", "span", "spans", "offset", "offsets",
                 "niveau", "classe", "graphème", "grapheme", "mot", "pos",
                 "phrase", "document"}
    total_corps = 0
    for item, brut, neutre in rows:
        assert v2.inspecter_neutre(neutre) == [], (item["id"], v2.inspecter_neutre(neutre))
        for c in neutre.candidats:
            total_corps += 1
            assert set(c.corps) == set(v2.NEUTRAL_KEYS), (item["id"], c.corps)
            assert not (set(c.corps) & interdits), (item["id"], c.corps)
            assert c.corps["type"] == "predication"
            assert isinstance(c.corps["cible"], str)
        assert v2._reconstruire_faits(neutre) is None
        assert item["texte"] not in json.dumps(
            [c.corps for c in neutre.candidats], ensure_ascii=False), item["id"]
        assert v2.annotation_source(neutre).get("texte") == item["texte"]
    assert total_corps == 171, total_corps
    print("OK non-fuite : 0 langue/span/graphème/faits dans les 171 corps neutres")


def test_conservation_predications():
    rows = _corpus_projete()
    total = 0
    for item, brut, neutre in rows:
        canon = n1.corps_canonique(brut)["predications"]
        neutres = [{"role": p["role"], "forme": p["forme"], "cible": p["cible"]}
                   for p in v2.predications_neutres(neutre)]
        assert neutres == canon, (item["id"], neutres, canon)
        total += len(canon)
        # la source est dans l'annotation, jamais dans le corps
        for c in neutre.candidats:
            src = c.annotation.get("source")
            assert isinstance(src, dict), item["id"]
            assert src.get("version") == v2.VERSION_ANNOTATION
            assert src.get("texte") == item["texte"]
            assert "texte" not in c.corps and "langue" not in c.corps
    assert total == 171, total
    # l'annotation n'entre pas dans l'empreinte : deux annotations différentes,
    # mêmes corps → même empreinte
    e = n1.encoder("Le chat dort.")
    p = v2.projeter_neutre(e, source_id="a")
    q = v2.projeter_neutre(e, source_id="b")
    assert p.empreinte == q.empreinte
    assert p.annotation_source != q.annotation_source
    print("OK prédications : 171/171 conservées, source dans l'annotation seule")


def test_nettoyage_corps_surface():
    sale = State("sale", [
        Candidate({"type": "fait", "niveau": "graphème", "classe": "lettres",
                   "forme": "Le", "debut": 0, "fin": 2, "langue": "fr"}),
        Candidate({"type": "fait", "niveau": "pos", "classe": "DET", "forme": "Le",
                   "debut": 0, "fin": 2, "langue": "fr", "span": [0, 2],
                   "offset": 0}),
        Candidate({"type": "predication", "role": "agent", "forme": "Le chat",
                   "debut": 0, "fin": 7, "cible": {"forme": "dort"},
                   "niveau": 1, "langue": "fr", "span": [0, 7]}),
        Candidate({"type": "predication", "role": "predicat", "forme": "dort",
                   "debut": 8, "fin": 12, "cible": {"forme": "chat"},
                   "niveau": 0, "langue": "fr", "offset": 8}),
    ], statut="ouvert")
    p = v2.projeter_neutre(sale, texte="Le chat dort.", source_id="sale")
    assert len(p.candidats) == 2
    assert v2.inspecter_neutre(p) == []
    for c in p.candidats:
        assert set(c.corps) == set(v2.NEUTRAL_KEYS)
        assert c.corps["type"] == "predication"
    assert p.annotation_source["texte"] == "Le chat dort."
    assert p.annotation_source["langue"] == "fr"
    print("OK nettoyage : faits/langue/span retirés des corps, source en annotation")


def test_controles_negatifs():
    # textes vides / None
    for texte in ("", "   ", "...", "\n\t"):
        brut = n1.encoder(texte)
        p = v2.projeter_neutre(brut)
        assert p.candidats == [] and p.statut == "refus", (texte, p.statut)
        assert v2.decoder_neutre(p) == ""
        assert v2.inspecter_neutre(p) == []
    p_none = v2.projeter_neutre(n1.encoder(None))
    assert p_none.candidats == [] and p_none.statut == "refus"

    # RSN corrompue (les 7 cas du banc N1) refusée
    temoin = n1.encoder("Le chat dort sur le toit.")
    corruptions = n1._altérations(temoin)
    assert len(corruptions) == 7
    for nom, altere in corruptions:
        try:
            v2.projeter_neutre(altere)
        except n1.RSNInvalide:
            pass
        else:
            raise AssertionError(f"RSN corrompue acceptée : {nom}")
    # non-State refusé
    try:
        v2.projeter_neutre({"pas": "un état"})
    except n1.RSNInvalide:
        pass
    else:
        raise AssertionError("non-State accepté")

    # rôles permutés : les corps neutres changent pour toute phrase à prédication
    eligibles = 0
    for item, brut, neutre in _corpus_projete():
        if not neutre.candidats:
            continue
        eligibles += 1
        perm = n1.permuter_roles_rsn(brut)
        p_perm = v2.projeter_neutre(perm, source_id=item["id"])
        assert v2.inspecter_neutre(p_perm) == []
        assert v2._liste_preds(p_perm) != v2._liste_preds(neutre), item["id"]
    assert eligibles == 61, eligibles
    print("OK contrôles négatifs : vide 4/4+None, RSN corrompue 7/7, rôles permutés 61/61")


def test_compatibilite_n2rsn_et_decodeur():
    from tools.modele_natif_3niveaux import N2RSN  # N2 réel, non modifié
    import tools.rsn_interface as ri

    for texte in ("Le chat dort sur le toit.",
                  "J'ai vu l'homme avec le télescope.",
                  "The cat sleeps on the roof."):
        brut = n1.encoder(texte)
        p = v2.projeter_neutre(brut, source_id="t")
        assert v2.inspecter_neutre(p) == []
        n2 = N2RSN()
        preds = []
        for c in p.candidats:
            ri._valide_corps(c.corps)
            ri._valide_contexte({})  # vide accepté
            ann_src = c.annotation["source"]
            ctx = {"texte": p.annotation_source["texte"],
                   "span": [ann_src["debut"], ann_src["fin"]],
                   "langue": p.annotation_source["langue"] or "fr",
                   "version": v2.VERSION_ANNOTATION,
                   "source_id": "t"}
            preds.append({"corps": c.corps, "contexte": ctx,
                          "degre": c.annotation["confiance"]})
        ids = n2.asserer_predications(preds)
        assert len(ids) == len(preds) == len(p.candidats)
        vue = n2.vue_sans_surface()
        for id_ in ids:
            ctx_vu = vue.context(id_)
            assert "texte" not in ctx_vu and "langue" not in ctx_vu, ctx_vu
        # décodeur neutre : les corps seuls, sans annotation, font l'aller-retour
        notation = v2.decoder_neutre(p)
        assert v2.HEADER_CANONIQUE in notation
        assert notation.strip() != texte
        lus = v2.lire_notation_canonique(notation)
        attendus = sorted(v2.corps_neutres(p),
                          key=lambda b: (b["role"], b["forme"], b["cible"]))
        assert lus == attendus
        # le décodeur assisté lit la source dans l'annotation N1
        assert v2.decoder_surface_annote(p) == texte
        assert all("langue" not in c.corps for c in p.candidats)
        # notation canonique malformée refusée
        for mauvais in ("", "pas un en-tête\nagent\tchat\tdort\n",
                        v2.HEADER_CANONIQUE + "\nagent\tchat\n",
                        v2.HEADER_CANONIQUE + "\n"):
            try:
                v2.lire_notation_canonique(mauvais)
            except n1.RSNInvalide:
                pass
            else:
                raise AssertionError(f"notation malformée acceptée : {mauvais!r}")
    print("OK compatibilité N2RSN (corps neutres admis, VueSansSurface) et décodeur neutre")


def test_deux_executions_du_banc_identiques():
    r1 = v2.mesurer_bench()
    r2 = v2.mesurer_bench()
    assert r1["determinisme"]["digest_run1"] == r1["determinisme"]["digest_run2"]
    assert r1["determinisme"]["projection_deux_executions_identiques"] == 64
    assert r1["determinisme"]["idempotence"] == 64
    assert r2["determinisme"]["digest_run1"] == r1["determinisme"]["digest_run1"]
    assert r1["verdict"] == r2["verdict"]
    assert r1["avant_apres"]["neutre"]["candidats_avec_langue"] == 0
    assert r1["avant_apres"]["neutre"]["candidats_avec_span"] == 0
    assert r1["avant_apres"]["neutre"]["candidats_faits_surface"] == 0
    assert r1["miroir_decodeur"]["miroir_semantique_naturel"][
        "egalite_corps_canonique"] == 28
    assert r1["miroir_decodeur"]["decodeur_naturel"]["phrases_rendues"] == 61
    assert r1["miroir_decodeur"]["amelioration_annotation_surface"][
        "miroir_etat_neutre_apres_restitution"] == 64
    print("OK banc : deux exécutions identiques (digest stable), chiffres clés")


if __name__ == "__main__":
    test_projection_idempotente_et_deterministe()
    test_zero_fuite_dans_corps_neutre()
    test_conservation_predications()
    test_nettoyage_corps_surface()
    test_controles_negatifs()
    test_compatibilite_n2rsn_et_decodeur()
    test_deux_executions_du_banc_identiques()
    print("N1 surface neutre : 7/7 tests")
