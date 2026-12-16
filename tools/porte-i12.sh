#!/bin/bash
# porte-i12.sh — A1/I12 : jeton, quota, sessions isolées, persistance du socle.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I12 — RÉSEAU, SESSIONS, PERSISTANCE ==="
python3 -m tools.interactions.sessions --porte || exit 1
python3 -m unittest tools.tests.interactions.test_i12 >/tmp/porte-i12-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-i12-tests.log)"
  tail -30 /tmp/porte-i12-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-i12-tests.log | head -1)"
python3 -m tools.interfaces.mesure_i12 --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte I12 verte" || echo "❌ porte I12 ROUGE (code $CODE)"
exit "$CODE"
