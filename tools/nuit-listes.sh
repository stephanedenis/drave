#!/bin/bash
# nuit-listes.sh — la campagne de nuit de l'adressage des listes.
#
# Le banc (`tools/bench_listes.py`) rodé le jour sur CPU (config réduite, 2 graines)
# passe ici à sa config de mesure : W = 2 048, 3 densités, 3 graines, 5 variantes.
# 45 courses, GPU, données épinglées (`fae5bb73…`) — c'est la fiche qui sort.
#
# Règle 12 : le GPU appartient à Drave la nuit. `--preempte` arrête le serveur
# local de l'agent avant le run (il ne le relance PAS : c'est une décision
# humaine, et le relancer sans le demander coûterait la priorité basse).
#
# Usage :
#   tools/nuit-listes.sh                # la campagne complète
#   tools/nuit-listes.sh --preempte     # en arrêtant d'abord l'agent local
#   PAS=200 tools/nuit-listes.sh        # un essai court (rodage de la nuit)
#
# Sortie : reports/listes-huffman.json + work/listes/nuit-<date>.log
set -u
cd "$(dirname "$0")/.."
PY="$HOME/gpu-env/bin/python"
[ -x "$PY" ] || { echo "python GPU absent : $PY" >&2; exit 2; }

PAS=${PAS:-2500}
GRAINES=${GRAINES:-"1 2 3"}
DENSITES=${DENSITES:-"0.05 0.10 0.25"}
VARIANTES=${VARIANTES:-"libre taille uniforme hubs hubs_zipf"}
SORTIE=${SORTIE:-reports/listes-huffman.json}
LOG=${LOG:-work/listes/nuit-$(date +%m%d-%Hh%M).log}

if [ "${1:-}" = "--preempte" ]; then
  bash tools/agent-local/serve.sh stop || true
fi

mkdir -p work/listes
echo "campagne : pas $PAS · graines $GRAINES · densités $DENSITES · $VARIANTES"
echo "log : $LOG · sortie : $SORTIE"
nohup "$PY" tools/bench_listes.py \
  --variantes $VARIANTES \
  --densites $DENSITES \
  --graines $GRAINES \
  --pas "$PAS" --seq 192 --lot 16 --lr 1e-3 \
  --dim 64 --blocs 4 --experts 4 --expert-hidden 512 \
  --hub-frac 0.5 --n-lots-eval 10 --device cuda \
  --octets-train 64000000 --octets-val 2000000 \
  --sortie "$SORTIE" --drvm work/listes/drave-nh-hubs.drvm \
  > "$LOG" 2>&1 &
echo "lancé : pid $! · suivre avec  tail -f $LOG"
