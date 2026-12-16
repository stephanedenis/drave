#!/bin/bash
# porte-interaction.sh — I03 : le protocole d'interaction (état + événement → état/action/refus).
#
# Ce qu'elle vérifie : demande simple, clarification, confirmation (acceptée/refusée),
# annulation, interruption, budget, refus nommés et rejeu identique.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I03 — INTERACTION ==="
python3 -m unittest tools.tests.interactions.test_interaction >/tmp/porte-interaction-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-interaction-tests.log)"
  tail -20 /tmp/porte-interaction-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-interaction-tests.log | head -1)"
python3 -m tools.interactions.interaction --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte interaction verte" || echo "❌ porte interaction ROUGE (code $CODE)"
exit "$CODE"
