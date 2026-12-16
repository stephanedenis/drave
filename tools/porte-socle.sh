#!/bin/bash
# porte-socle.sh — I06 : fidélité, déterminisme, traçabilité des patchs et refus du socle.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I06 — SOCLE SÉMANTIQUE NEUTRE ==="
python3 -m unittest tools.tests.interactions.test_socle >/tmp/porte-socle-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-socle-tests.log)"
  tail -20 /tmp/porte-socle-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-socle-tests.log | head -1)"
python3 -m tools.interactions.socle --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte socle verte" || echo "❌ porte socle ROUGE (code $CODE)"
exit "$CODE"
