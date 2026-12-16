#!/bin/bash
# porte-natif-multisurface.sh — I09 (partiel) : ports typés N1/N2/N3, domaine D, banc A/B.
#
# Ce qu'elle vérifie : les ports refusent hors domaine ou non entraînés ; φ(RSN) est invariant
# au format ; l'A/B est mesuré sur trois tâches (N1 format, N2 classe, N3 politique) et un
# verdict est écrit pour chacune ; drave-n0 n'est pas déclaré entraîné sans mesure.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I09 — NATIF MULTI-SURFACES (A/B) ==="
python3 -m unittest tools.tests.interactions.test_natif_multisurface >/tmp/porte-natif-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-natif-tests.log)"
  tail -20 /tmp/porte-natif-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-natif-tests.log | head -1)"
python3 -m tools.interactions.natif_multisurface --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte natif multi-surfaces verte (partielle)" || echo "❌ porte natif multi-surfaces ROUGE (code $CODE)"
exit "$CODE"
