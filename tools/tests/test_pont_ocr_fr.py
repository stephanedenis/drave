#!/usr/bin/env python3
"""test_pont_ocr_fr.py — le pont OCR français : table 14 → 7, observables, contrôles (CPU)."""
import hashlib
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import FRANCAIS, LEXIQUE  # noqa: E402
from tools.dhatu_v14_fr import (  # noqa: E402
    ATOMES, DHATUS, GRAINE, MAPPING, est_contenu, mesurer, p_valeur, tokeniser, STOPWORDS,
)
from tools.mesurer_pont_ocr_fr import (  # noqa: E402
    observables_depuis_termes, observables_depuis_texte, termes_vers_jetons,
)


def test_table_14_7_et_fichier_gele():
    assert set(MAPPING) == set(ATOMES) and len(ATOMES) == 14
    assert sorted(set(MAPPING.values())) == sorted(DHATUS) and len(DHATUS) == 7
    tailles = {d: sum(1 for a in ATOMES if MAPPING[a] == d) for d in DHATUS}
    assert tailles == {"COMM": 2, "ITER": 1, "TRANS": 1, "DECIDE": 3,
                       "LOCATE": 2, "GROUP": 4, "SEQ": 1}, tailles
    gele = json.loads((RACINE / "reports/table-pont-dhatu-v14.json").read_text(encoding="utf-8"))
    assert gele == MAPPING, "la table gelée doit reproduire MAPPING"
    meta = json.loads((RACINE / "reports/table-pont-dhatu-v14.meta.json").read_text(encoding="utf-8"))
    sha = hashlib.sha256((RACINE / "reports/table-pont-dhatu-v14.json").read_bytes()).hexdigest()
    assert sha == meta["sha256"] == "737a72d66ecb6f9b7aeaeb25af58b56352d066b7117ca9a0e755b96ed8ed699c"
    # les listes françaises sont bien celles importées (7 dhātu non vides, recouvrement possible)
    assert all(FRANCAIS[d] for d in DHATUS)
    assert "action" in FRANCAIS["TRANS"] and "condition" in FRANCAIS["DECIDE"]
    assert "message" in FRANCAIS["COMM"] and "structure" in FRANCAIS["GROUP"]
    print("OK table 14 -> 7 : 14 atomes, 7 dhātu, fichier gelé identique (sha256 737a72d6…)")


def test_tokenisation_et_termes():
    # la tokenisation FR du pont coupe les élisions, garde les accents NFC, retire chiffres/ponctuation
    assert tokeniser("L’action, d'abord ÉTÉ 2026 !") == ["l", "action", "d", "abord", "ÉTÉ".lower()]
    c = termes_vers_jetons({"l'action": 2, "d'abord": 1, "mots": 1})
    assert c == {"l": 2, "action": 2, "d": 1, "abord": 1, "mots": 1}, c
    assert not est_contenu("l") and not est_contenu("d") and est_contenu("action")
    assert "dans" in STOPWORDS and not est_contenu("dans")

    lex = {
        "action": {"⊗": 1.0, "∃": 0.2},       # TRANS -> TRANS : succès
        "message": {"↗": 1.0},                  # COMM -> COMM : succès
        "structure": {"⊞": 1.0},                # GROUP -> GROUP : succès
        "condition": {"λ": 1.0},                # DECIDE -> DECIDE : succès
        "calcul": {"∃": 1.0},                   # hors listes : non observable
        "dans": {"⊕": 1.0},                     # stopword : écarté
        "là": {"⊕": 1.0},                       # LOCATE, longueur 2 : contenu
    }
    termes = {"l'action": 2, "message": 3, "structure": 1, "condition": 4,
              "calcul": 5, "dans": 6, "là": 1, "inconnu": 7}
    obs, meta = observables_depuis_termes(termes, lex)
    assert len(obs) == 2 + 3 + 1 + 4 + 1, obs
    assert meta["observables"] == 11 and meta["types_observables"] == 5, meta
    assert meta["mots_contenu_top600"] == 2 + 3 + 1 + 4 + 5 + 1 + 7, meta
    # les 11 observables sont toutes des succès (atomes choisis dans le bon dhātu)
    r = mesurer(obs, n_perm=200, graine=GRAINE)
    assert r["taux"] == 1.0 and r["succes"] == 11, r
    # mauvais atome : le mot reste observable mais échoue
    obs2, _ = observables_depuis_termes({"action": 1}, {"action": {"∃": 1.0}})
    r2 = mesurer(obs2, n_perm=50, graine=GRAINE)
    assert r2["observables"] == 1 and r2["succes"] == 0 and r2["taux"] == 0.0, r2
    print("OK termes : tokenisation FR, comptes, filtres stopword/listes, plancher top-600")


def test_texte_mini_et_signature():
    lex = {
        "action": {"⊗": 1.0}, "condition": {"λ": 1.0}, "possible": {"∆": 1.0},
        "calcul": {"∃": 1.0},
    }
    texte = "L'action, la condition possible ! 2026. L’ACTION calcul."
    obs, meta = observables_depuis_texte(texte, lex)
    # action x2, condition, possible -> 4 observables ; calcul non listé ; l/la/le stopwords
    assert meta["observables"] == 4 and meta["mots_contenu"] == 5, meta
    assert [w for w, _ in obs] == ["action", "condition", "possible", "action"], obs
    r = mesurer(obs, n_perm=200, graine=GRAINE)
    assert r["taux"] == 1.0, r
    # la constante est la marge du dhātu prédit
    from tools.dhatu_v14_fr import controle_constante
    cc = controle_constante({"mini": obs})
    assert cc["coherent"]["mini"], cc
    # signer_fr : la signature française passe par le lexique et le codec RSN la valide
    from tools.drave_quotidien import signer_fr
    from tools.rsn_codec import encoder, verifier
    c = signer_fr("L'action condition possible.", lex=lex, ybar=[0.0] * 14, langue="fra")
    assert c["annotation"]["langue"] == "fra" and c["jetons"] >= 3
    doc = encoder(c["body"], c["annotation"])
    assert verifier(doc) == [], verifier(doc)
    print("OK texte mini + signer_fr : 4 observables, RSN valide")


def test_controles_signal_bruit_et_p():
    assert abs(p_valeur(0.5, [0.1, 0.2, 0.3]) - 0.25) < 1e-12
    assert p_valeur(0.05, [0.1, 0.2, 0.3]) == 1.0
    assert p_valeur(0.9, [0.1, 0.2, 0.3]) == 0.25
    # signal : chaque mot de la liste reçoit un atome de son dhātu
    union = sorted(set().union(*FRANCAIS.values()))
    signal = []
    for mot in union:
        d = next(x for x in DHATUS if mot in FRANCAIS[x])
        a = next(x for x in ATOMES if MAPPING[x] == d)
        signal.append((mot, a))
    rs = mesurer(signal, n_perm=300, graine=GRAINE)
    assert rs["taux"] >= 0.999, rs["taux"]
    for c in ("table_permutee", "atomes_melanges", "listes_melangees", "listes_echangees"):
        assert rs["controles"][c]["p"] <= 0.02, (c, rs["controles"][c])
    # bruit déterministe : les contrôles ne doivent pas être significatifs
    import random
    rng = random.Random(7)
    bruit = [(mot, ATOMES[rng.randrange(len(ATOMES))]) for mot in union]
    rb = mesurer(bruit, n_perm=300, graine=GRAINE)
    for c in ("table_permutee", "atomes_melanges", "listes_melangees", "listes_echangees"):
        assert rb["controles"][c]["p"] > 0.05, (c, rb["controles"][c])
    # reproductibilité : même graine, même résultat
    assert mesurer(bruit, n_perm=100, graine=GRAINE) == mesurer(bruit, n_perm=100, graine=GRAINE)
    print("OK contrôles : signal p<=0,02, bruit p>0,05, reproductible")


def main():
    test_table_14_7_et_fichier_gele()
    test_tokenisation_et_termes()
    test_texte_mini_et_signature()
    test_controles_signal_bruit_et_p()
    print("Pont OCR FR : 4/4 tests (sans numpy lourd, sans OCR)")


if __name__ == "__main__":
    main()
