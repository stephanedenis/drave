#!/bin/bash
# lance-nuit-24-11.sh — programme la campagne de nuit et la passe de portes du matin.
#
# POURQUOI UN SCRIPT. Le premier lancement en une ligne a échoué : les affectations et les deux
# `setsid` étaient chaînés par `&&`, donc le `&` du premier a mis TOUTE la chaîne (affectations
# comprises) en arrière-plan — le second `setsid` a lu un `$d2` vide (« sleep: missing operand »).
# Ici chaque étape est sur sa ligne, les durées sont calculées et **affichées** avant le lancement.
set -u
cd "$(dirname "$0")/.."
D=${D:-./drave-core/target/release/drave}
now=$(date +%s)
t_nuit=$(date -d "today 19:30" +%s)
t_portes=$(date -d "tomorrow 05:00" +%s)
d_nuit=$(( t_nuit - now ))
d_portes=$(( t_portes - now ))
if [ "$d_nuit" -lt 0 ]; then d_nuit=0; fi
if [ "$d_portes" -lt 0 ]; then d_portes=60; fi
echo "nuit dans ${d_nuit} s ($(date -d "@$t_nuit" '+%d/%m %H:%M'))"
echo "portes dans ${d_portes} s ($(date -d "@$t_portes" '+%d/%m %H:%M'))"
setsid nohup bash -c "sleep ${d_nuit}; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log" < /dev/null &
setsid nohup bash -c "sleep ${d_portes}; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log" < /dev/null &
sleep 2
echo "lancements :"
pgrep -fa "nuit-24-11|toutes-les-portes" | grep -v pgrep | head -4
