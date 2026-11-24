#!/bin/bash
# suivi_campagne.sh — l'état d'une campagne de nuit, lu dans son journal, sans le lire à la main.
#
# POURQUOI. Une campagne de 45 courses tourne 1 h 10 sans personne : ce qui compte pendant ce
# temps n'est pas le résultat (il vient à la fin) mais **est-ce que ça avance**. Ce script rend
# trois choses, en une ligne chacune : les courses terminées sur le total, la course en cours et
# son pas, et une **estimation de fin** à partir de la durée moyenne observée. Il sort en **1**
# s'il trouve une erreur (OOM, traceback, processus mort) — c'est ce qui doit réveiller.
#
# Usage :
#   tools/suivi_campagne.sh work/listes/nuit-listes-w2048.log 45
#   while tools/suivi_campagne.sh … ; do sleep 600; done   # un suivi périodique
set -u
cd "$(dirname "$0")/.."
LOG=${1:?usage: suivi_campagne.sh <journal> [total_courses]}
TOTAL=${2:-0}
[ -r "$LOG" ] || { echo "  ❌ journal illisible : $LOG"; exit 1; }

terminees=$(grep -cE "^    bpb [0-9]" "$LOG" || true)
courante=$(grep -E "^  [a-z_]+ d=[0-9.]+ graine=[0-9]+" "$LOG" | tail -1 | sed 's/^ *//')
pas=$(grep -E "^    pas +[0-9]+ · bpb" "$LOG" | tail -1 | sed -E 's/^ +pas +([0-9]+) · bpb ([0-9.]+).*/\1 pas (bpb \2)/')
# La durée moyenne se lit sur le PROCESSUS (etemps) et le nombre de courses finies : la
# dernière ligne « · N s » appartient à la course en cours et vaudrait 0 au premier pas.
pid=$(pgrep -f "bench_listes.py" | head -1)
etemps=$(ps -o etimes= -p "${pid:-0}" 2>/dev/null | tr -d ' ')
duree=""
if [ -n "$etemps" ] && [ "$terminees" -gt 0 ]; then duree=$(( etemps / terminees )); fi
fin=$(grep -c "=== fini ===" "$LOG" || true)
erreur=$(grep -cE "OutOfMemoryError|Traceback|❌" "$LOG" || true)
vivant=$(pgrep -fc "bench_listes.py" || true)

printf 'courses : %s/%s · en cours : %s · %s\n' "$terminees" "${TOTAL:-?}" "${courante:-—}" "${pas:-—}"
if [ -n "${duree:-}" ] && [ "${TOTAL:-0}" -gt 0 ]; then
    restant=$(( (TOTAL - terminees) * duree ))
    printf 'durée moyenne : %s s · reste ≈ %s min\n' "$duree" "$(( restant / 60 ))"
fi
[ "$vivant" -gt 0 ] && echo "processus : vivant ($vivant)" || echo "processus : AUCUN"
if [ "$erreur" -gt 0 ]; then
    echo "  ❌ erreur(s) dans le journal :"; grep -nE "OutOfMemoryError|Traceback|❌" "$LOG" | tail -3
    exit 1
fi
# « terminée » se lit sur le COMPTEUR (courses faites = total), pas sur un marqueur que le
# script de campagne n'écrit pas toujours : c'est ce qui a donné un faux « processus mort ».
if [ "${TOTAL:-0}" -gt 0 ] && [ "$terminees" -ge "$TOTAL" ]; then
    echo "  ✅ campagne terminée ($terminees/$TOTAL)"; exit 0
fi
[ "${fin:-0}" -gt 0 ] && { echo "  ✅ campagne terminée"; exit 0; }
[ "$vivant" -eq 0 ] && { echo "  ❌ processus mort alors que la campagne n'est pas finie ($terminees/$TOTAL)"; exit 1; }
exit 0
