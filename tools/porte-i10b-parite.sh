#!/bin/bash
# porte-i10b-parite.sh — A4 : parité étendue console/API (27 commandes) et refus/dépendances.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I10b — PARITÉ ÉTENDUE CONSOLE/API ==="
python3 -m unittest tools.tests.interactions.test_i10b >/tmp/porte-i10b-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-i10b-tests.log)"
  tail -30 /tmp/porte-i10b-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests?' /tmp/porte-i10b-tests.log | head -1)"
python3 -m tools.interfaces.mesure_i10b --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte I10b verte" || echo "❌ porte I10b ROUGE (code $CODE)"
exit "$CODE"
