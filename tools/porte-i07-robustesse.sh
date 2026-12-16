#!/bin/bash
# porte-i07-robustesse.sh — A3/I07 : 60 docs, 3 classes, 5 folds, seuils pré-enregistrés.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I07 ROBUSTESSE — CORPUS ÉLARGI ET FOLDS ==="
python3 -m unittest tools.tests.interactions.test_i07_robustesse >/tmp/porte-i07-rob-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-i07-rob-tests.log)"
  tail -20 /tmp/porte-i07-rob-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-i07-rob-tests.log | head -1)"
python3 -m tools.interactions.corpus_interactions --porte-robustesse
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte robustesse I07 verte" || echo "❌ porte robustesse I07 ROUGE (code $CODE)"
exit "$CODE"
