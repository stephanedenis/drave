#!/bin/bash
# porte-promotion.sh — I08 : candidats, fait, extension conservatrice, versions.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I08 — PROMOTION PAR LE FAIT ==="
python3 -m unittest tools.tests.interactions.test_promotion >/tmp/porte-promotion-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-promotion-tests.log)"
  tail -20 /tmp/porte-promotion-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-promotion-tests.log | head -1)"
python3 -m tools.interactions.promotion --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte promotion verte" || echo "❌ porte promotion ROUGE (code $CODE)"
exit "$CODE"
