#!/bin/bash
# porte-format.sh — I01 : un format est une surface ; le format ne fuit pas dans le corps.
#
# Ce qu'elle vérifie : le contrat BlocFormat et le registre (fermé), le miroir et l'invariance
# des trois formats pilotes (console-texte, html, json-rsn), les refus nommés, et les sondes
# (format = hasard, classe = réussite).
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I01 — BLOC FORMAT ==="
python3 -m unittest tools.tests.interactions.test_formats >/tmp/porte-format-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-format-tests.log)"
  tail -20 /tmp/porte-format-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-format-tests.log | head -1)"
python3 -m tools.interactions.formats --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte format verte" || echo "❌ porte format ROUGE (code $CODE)"
exit "$CODE"
