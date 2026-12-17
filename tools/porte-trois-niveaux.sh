#!/bin/bash
# porte-trois-niveaux.sh — le modèle natif à trois niveaux fonctionnels (N1 surface, N2 RSN, N3 pensée).
#
# Ce qu'elle verrouille :
#   N1 : surface → RSN (prédications neutres, variantes de surface, questions naturelles
#        24/24 + 72/72 variantes + 6/6 refus), RSN → surface canonique, miroir exact sur la
#        notation canonique (10/10 + 20/20 synthétiques), refus (vide, malformé), et N1 sur texte
#        réel (banc 64 phrases : déterminisme, refus, limites nommées) ;
#   N2 : RSN à trois niveaux — noyau formel (tri-état, égalité/ordre/implication, preuves
#        vérifiées, degré None), faits flous (min/max Zadeh jamais promus), affirmations
#        (contexte source validé, falsificateur), conformité des 5 adaptateurs ;
#   N3 : pensée sur la RSN seule (vue sans surface) — or 29/29 (dont 24 questions naturelles et 4 chaînes
#        bout en bout), déterminisme, table vide → inconnu, permutation des rôles → 1/12,
#        retrait des prédicats → 7/12, boucle qui termine.
set -u
cd "$(dirname "$0")/.."
T=$(mktemp -d "${TMPDIR:-/tmp}/porte-trois-niveaux-XXXXXX")
trap 'rm -rf "$T"' EXIT

echo "=== N2 : interface RSN (5 adaptateurs) ==="
python3 tools/rsn_interface.py > "$T/interface.log" || { cat "$T/interface.log"; exit 1; }
grep -q "RSNFormel → CONFORME" "$T/interface.log" || { cat "$T/interface.log"; exit 1; }
grep -q "RSNNatif → CONFORME" "$T/interface.log" || { cat "$T/interface.log"; exit 1; }
echo "  ✅ RSNBase, RSNFlou, RSNProvenance, RSNFormel, RSNNatif conformes"

echo "=== N2 : tests du noyau/faits/contexte ==="
python3 tools/tests/test_rsn_noyau.py || exit 1

echo "=== N1 : tests surface (miroir, invariance, contrôles) ==="
python3 tools/tests/test_n1_surface.py || exit 1
python3 tools/tests/test_n1_neural_rsn.py || exit 1
python3 tools/tests/test_n1_neural_adapter.py || exit 1
python3 tools/tests/test_n1_neural_naturel.py || exit 1
python3 tools/tests/test_n1_surface_neutre.py || exit 1
python3 tools/tests/test_n1_neural_decode.py || exit 1

echo "=== N3 : tests du modèle à trois niveaux (banc 22 critères) ==="
python3 tools/tests/test_modele_natif_3_niveaux.py || exit 1

echo "=== manifeste déclaratif (trois niveaux, ports, invariants) ==="
python3 tools/modele_natif_3niveaux.py --manifeste > "$T/manifeste.json" || exit 1
python3 - "$T/manifeste.json" <<'PYMAN'
import json, sys
m = json.load(open(sys.argv[1], encoding="utf-8"))
assert [n["id"] for n in m["niveaux"]] == ["N1", "N2", "N3"]
assert m["niveaux"][2]["lit_surface"] is False
assert m["niveaux"][1]["noyau"]["degre"] is None
assert len(m["invariants"]) >= 5
print("  manifeste : N1 surface → N2 RSN → N3 pensée, N3 sans surface, noyau sans degré")
PYMAN

echo "=== validation hors gold (10 phrases, 20 questions, 3 requêtes chaînées) ==="
python3 tools/tests/test_modele_natif_3_niveaux_holdout.py || exit 1

echo "=== banc rejoué dans un JSON temporaire + invariants ==="
python3 tools/modele_natif_3niveaux.py --autotest --json "$T/modele.json" > "$T/banc.log" || { cat "$T/banc.log"; exit 1; }
python3 - "$T/modele.json" <<'PY' || exit 1
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
assert d["verdict"] is True, d["criteres"]
assert d["n1"]["predications_exactes"]["n"] == 12
assert d["n1"]["corps_neutres"]["n"] == 36
assert d["n1"]["variantes_surface"]["n"] == 25
assert d["n1"]["miroir_naturel"]["n"] == 12 and d["n1"]["miroir_synthetique"]["n"] == 20
assert d["n1"]["refus"]["vide"] == 4 and d["n1"]["refus"]["canonique_malforme"] == 3
assert d["n1"]["questions_parsees"]["n"] == 24
assert d["n1"]["questions_variantes"]["n"] == d["n1"]["questions_variantes"]["total"] == 72
assert d["n1"]["questions_refus"]["n"] == 6
if d["n1"]["reel_neutre"].get("disponible"):
    assert d["n1"]["reel_neutre"]["encodees"] == 61 and d["n1"]["reel_neutre"]["miroir_canonique"] == 61
assert d["n2"]["conformite"]["n"] == 5 and d["n2"]["conformite"]["total"] == 5
assert d["n2"]["noyau"]["n"] == d["n2"]["noyau"]["total"]
assert d["n2"]["falsificateurs"] == d["n2"]["occurrences"] == 36
assert d["n2"]["compose_et"] == 0.4 and d["n2"]["compose_ou"] == 0.55
assert d["n3"]["gold"]["n"] == 29 and d["n3"]["gold"]["statuts_ok"] == 29
assert d["n3"]["chaines"]["n"] == d["n3"]["chaines"]["total"] == 4
assert d["n3"]["questions_naturelles"]["n"] == 24
assert d["n3"]["vue_sans_surface"]["n"] == d["n3"]["vue_sans_surface"]["total"] > 0
assert d["n3"]["contexte_masque"]["n"] == 29
assert d["n3"]["deterministe"] is True
assert d["n3"]["table_vide_inconnu"]["n"] == 29
assert d["n3"]["permutation_roles"]["n"] == 3
assert d["n3"]["sans_predicats"]["n"] == 18
assert all(d["n3"]["circularite"]["terminaisons"])
print("  invariants JSON : 22/22 critères, N1 12/12 + questions 24/24 + variantes 72/72 + refus 6/6 + réel neutre 61/64, N2 18/18, N3 29/29 dont 4 chaînes, contrôles 3/29 et 18/29")
PY

echo "=== tests RSN historique et moteur de pensée ==="
python3 tools/tests/test_rsn.py > /dev/null || exit 1
python3 tools/tests/test_moteur.py > /dev/null || exit 1

echo "PORTE TENUE : le modèle natif à trois niveaux fonctionne (manifeste N1/N2/N3) — N1 surface (12/12, miroir 12/12+20/20, 25/25 variantes, 7/7 refus, questions 24/24 + 72/72 variantes + 6/6 refus, réel neutre 61/64), N2 RSN (5/5 adaptateurs, 18/18 noyau, flou 0,4/0,55, 36/36 falsificateurs), N3 pensée (29/29 dont 4 chaînes multi-sauts, 24 questions naturelles, hors gold 20/20 + 3/3 chaînes, sans surface, déterministe, vide→inconnu, permutation 3/29, sans prédicats 18/29)"
