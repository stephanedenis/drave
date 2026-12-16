#!/bin/bash
# porte-executeur.sh — I04 : permissions, confirmation, préconditions, effets vérifiés,
# idempotence, annulation et audit.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I04 — EXÉCUTEUR D'ACTIONS ==="
python3 -m unittest tools.tests.interactions.test_executeur >/tmp/porte-executeur-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-executeur-tests.log)"
  tail -20 /tmp/porte-executeur-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-executeur-tests.log | head -1)"
python3 -m tools.interactions.executeur --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte exécuteur verte" || echo "❌ porte exécuteur ROUGE (code $CODE)"
exit "$CODE"
