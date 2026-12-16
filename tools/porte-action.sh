#!/bin/bash
# porte-action.sh — I02 : une action est une opération typée, pas un appel de fonction.
#
# Ce qu'elle vérifie : le contrat RSN-action et le registre de capacités (fermé), la parité
# des trois surfaces (commande console, requête HTTP, événement UI), l'idempotence de
# l'identifiant, et les refus nommés (verbe, cible, paramètre, format).
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I02 — RSN-ACTION ==="
python3 -m unittest tools.tests.interactions.test_actions >/tmp/porte-action-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-action-tests.log)"
  tail -20 /tmp/porte-action-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-action-tests.log | head -1)"
python3 -m tools.interactions.actions --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte action verte" || echo "❌ porte action ROUGE (code $CODE)"
exit "$CODE"
