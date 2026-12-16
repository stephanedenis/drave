#!/bin/bash
# porte-corpus-interactions.sh — I07 : corpus multi-formats/actions, sondes et contrôles.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I07 — CORPUS ET SONDES MULTI-FORMATS / ACTIONS ==="
python3 -m unittest tools.tests.interactions.test_corpus_interactions >/tmp/porte-corpus-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-corpus-tests.log)"
  tail -20 /tmp/porte-corpus-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-corpus-tests.log | head -1)"
python3 -m tools.interactions.corpus_interactions --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte corpus interactions verte" || echo "❌ porte corpus interactions ROUGE (code $CODE)"
exit "$CODE"
