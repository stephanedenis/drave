#!/bin/bash
# porte-modules.sh — I05 : manifeste fermé, domaine D, routage, substitution.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I05 — MODULES ==="
python3 -m unittest tools.tests.interactions.test_modules >/tmp/porte-modules-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-modules-tests.log)"
  tail -20 /tmp/porte-modules-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-modules-tests.log | head -1)"
python3 -m tools.interactions.modules --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte modules verte" || echo "❌ porte modules ROUGE (code $CODE)"
exit "$CODE"
