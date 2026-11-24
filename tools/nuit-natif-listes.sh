#!/bin/bash
# nuit-natif-listes.sh — le natif avec la structure IMPOSÉE, à l'échelle du 11,8 M.
#
# POURQUOI. `reports/rapport-listes-modele-natif.md` a mesuré ce que coûte un FFN natif rangé
# en listes quand on DÉCOUVRE le support : 0,571 b/poids à 10 %, et zéro hub — donc le prix du
# régime « découvrir ». Le banc de 575 k a montré que le préfixe partagé imposé à l'init divise
# ce support par 1,62 à 1,83 sans coût de qualité. Ce script porte la question à l'échelle du
# vrai `drave-n0` : même modèle, mêmes fenêtres, même budget, trois supports.
#
# Les trois bras (mêmes données, mêmes pas, mêmes graines) :
#   libre    — dense : la référence de qualité, non compressée ;
#   uniforme — 10 % de support tiré à l'init, sans skew : le contrôle de densité ;
#   hubs     — 10 % dont 51 % en canaux partagés + queue de Zipf : la structure imposée.
#
# Ce qu'on lit : le bpb (val épinglée) ET le coût exact du support (le JSON du banc), donc la
# question « combien de bits pour quel bpb » — la seule qui décide d'un format.
#
# Règle 12 : GPU la nuit. `--preempte` arrête le serveur local de l'agent avant le run.
#
# Usage :
#   tools/nuit-natif-listes.sh                 # la campagne (6 courses)
#   PAS=300 GRAINES=1 tools/nuit-natif-listes.sh   # un rodage court
#   tools/nuit-natif-listes.sh --preempte
set -u
cd "$(dirname "$0")/.."
PY="$HOME/gpu-env/bin/python"
[ -x "$PY" ] || { echo "python GPU absent : $PY" >&2; exit 2; }

PAS=${PAS:-3000}
GRAINES=${GRAINES:-"1 2"}
DENSITE=${DENSITE:-0.10}
VARIANTES=${VARIANTES:-"libre uniforme hubs"}
SORTIE=${SORTIE:-reports/listes-natif-12m.json}
LOG=${LOG:-work/listes/natif-$(date +%m%d-%Hh%M).log}
# --sauver inclut le nombre de pas : deux campagnes de budgets différents ne doivent
# pas s'écraser (mesuré : la campagne 6 000 pas a écrasé les points de contrôle 3 000).
DEVICE=${DEVICE:-cuda}

if [ "${1:-}" = "--preempte" ]; then
  bash tools/agent-local/serve.sh stop || true
fi

mkdir -p work/listes
echo "natif en listes · pas $PAS · graines $GRAINES · densité $DENSITE · $VARIANTES · $DEVICE"
echo "log : $LOG · sortie : $SORTIE"
nohup "$PY" tools/bench_listes.py \
  --variantes $VARIANTES \
  --densites "$DENSITE" \
  --graines $GRAINES \
  --pas "$PAS" --seq 256 --lot 32 --lr 5e-4 \
  --dim 224 --blocs 6 --experts 8 --expert-hidden 288 \
  --hub-frac 0.5 --n-lots-eval 10 --device "$DEVICE" \
  --octets-train 64000000 --octets-val 2000000 \
  --sortie "$SORTIE" --sauver "work/listes/pt-natif-$PAS" \
  --drvm work/listes/drave-n12-hubs.drvm \
  > "$LOG" 2>&1 &
echo "lancé : pid $! · suivre avec  tail -f $LOG"
