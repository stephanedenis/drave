#!/bin/bash
# lance-nuit-27-11.sh — programme la campagne de nuit (19 h 30) et la passe de portes (5 h).
set -u
cd "$(dirname "$0")/.."
now=$(date +%s)
t_nuit=$(date -d "today 19:30" +%s)
t_portes=$(date -d "tomorrow 05:00" +%s)
d_nuit=$(( t_nuit - now )); if [ "$d_nuit" -lt 0 ]; then d_nuit=0; fi
d_portes=$(( t_portes - now )); if [ "$d_portes" -lt 0 ]; then d_portes=60; fi
echo "nuit dans ${d_nuit} s ($(date -d "@$t_nuit" '+%d/%m %H:%M'))"
echo "portes dans ${d_portes} s ($(date -d "@$t_portes" '+%d/%m %H:%M'))"
mkdir -p work/nuit-27-11
setsid nohup bash -c "sleep ${d_nuit}; bash tools/nuit-27-11.sh > work/nuit-27-11/nuit.log 2>&1; echo FINI >> work/nuit-27-11/nuit.log" < /dev/null &
setsid nohup bash -c "sleep ${d_portes}; bash tools/toutes-les-portes.sh > work/nuit-27-11/portes-05h.log 2>&1; echo FINI >> work/nuit-27-11/portes-05h.log" < /dev/null &
sleep 2
pgrep -fa "nuit-27-11|toutes-les-portes" | grep -v pgrep | head -4
