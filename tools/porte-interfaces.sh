#!/bin/bash
# porte-interfaces.sh — I10 : un seul routeur, trois adaptateurs (console, API HTTP, UI).
#
# Ce qu'elle vérifie : parité console/API sur les commandes, refus 3↔422 et 5↔400, sécurité
# HTTP (Host/Origin, 413, 404, no-store, nosniff, CSP), UI sans ressource externe et sans
# logique métier, shell, et le routeur de commandes lui-même.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I10 — INTERFACES (CONSOLE, API, UI) ==="
python3 -m unittest tools.tests.interactions.test_interfaces tools.tests.interactions.test_cas_usage >/tmp/porte-interfaces-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-interfaces-tests.log)"
  tail -30 /tmp/porte-interfaces-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-interfaces-tests.log | head -1)"
python3 -m tools.interfaces.commandes --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte interfaces verte" || echo "❌ porte interfaces ROUGE (code $CODE)"
exit "$CODE"
