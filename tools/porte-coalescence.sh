#!/bin/bash
# Porte de la COALESCENCE : les invariants de l'addition avant sortie.
#
# Pourquoi elle existe : la fiche `rapports/rapport-coalescence-flux.md` tranche
# deux choses qui se ressemblent et que le code pourrait confondre un jour —
#   · l'IDENTITÉ (w = 1) est exacte : ni valeur, ni échelle, ni octet ne bougent ;
#   · une SOMME NULLE disparaît (elle est mass-neutral) et l'addition ne perd pas
#     la masse au-delà de la quantification ;
#   · `max` place la queue sur le plus fort, `hasard` est déterministe à graine ;
#   · le JOINT de deux listes pleines coûte moins d'octets que les deux listes et
#     porte la même somme.
#
# Elle n'a besoin d'AUCUN modèle : elle tourne sur des listes synthétiques, en
# moins d'une seconde. C'est ce qui la rend utilisable dans la passe complète.
#
#   tools/porte-coalescence.sh
set -u
cd "$(dirname "$0")/.."
echec=0
python3 tools/coalescence_flux.py --autotest || echec=1
python3 tools/coalescence_join.py --autotest || echec=1
python3 tools/consolidation_efferente.py --autotest || echec=1
if [ "$echec" = 0 ]; then
    echo "✅ porte coalescence verte : identité, somme, annulation, joint exact, consolidation"
else
    echo "❌ porte coalescence rouge"
fi
exit "$echec"
