#!/bin/bash
# nuit-27-11.sh — N6.3a/b : le lexique V14 français élargi, puis le chef `v14`.
#
# POURQUOI. Le lexique de 1 000 paires plafonne à 57 % de couverture et un MRR de 0,044
# (p = 0,013). La nuit élargit le corpus (TMX filtré) et pose la question de N6.3b : l'état
# du natif (`z`) apprend-il la signature V14 de la phrase anglaise appariée, et bat-il le
# lexique sur les mêmes paires ?
set -u
cd "$(dirname "$0")/.."
LOG=work/nuit-27-11
mkdir -p "$LOG"
echo "=== NUIT 27-11 — début $(date '+%F %T') ===" >> "$LOG/nuit.log"

# 1. le corpus parallèle filtré (30 000 paires ; le filtre garde ~44 %)
python3 tools/extraire_tmx.py --paires 30000 --sortie "$LOG/paires-30k.json" >> "$LOG/nuit.log" 2>&1
echo "extraction : $(date '+%T') · $(python3 -c "import json;print(len(json.load(open('$LOG/paires-30k.json'))))" 2>/dev/null || echo '?') paires" >> "$LOG/nuit.log"

# 2. le lexique élargi (30 000 paires, 2 000 de test, 100 permutations)
python3 tools/v14_francais.py --source "$LOG/paires-30k.json" --paires 30000 --test 2000 \
        --permutations 100 --json "$LOG/v14-francais-30k.json" --lexique "$LOG/v14-lexique-fr-30k.json" \
        >> "$LOG/nuit.log" 2>&1
echo "lexique 30k : $(date '+%T')" >> "$LOG/nuit.log"

# 3. le chef `v14` sur 2 000 paires (1 600 / 400) — le coût est la passe avant du natif
python3 tools/chef_v14.py --source "$LOG/paires-30k.json" --paires 2000 --test 400 \
        --permutations 100 --json "$LOG/chef-v14-2k.json" >> "$LOG/nuit.log" 2>&1
echo "chef 2k : $(date '+%T')" >> "$LOG/nuit.log"

# 4. le lexique de référence (1 000 paires du JSON d'origine) pour la comparaison
python3 tools/v14_francais.py --paires 1000 --test 200 --permutations 300 \
        --json "$LOG/v14-francais-1k.json" --lexique "$LOG/v14-lexique-fr-1k.json" >> "$LOG/nuit.log" 2>&1
echo "lexique 1k : $(date '+%T')" >> "$LOG/nuit.log"

echo "=== NUIT 27-11 — FINI $(date '+%F %T') ===" >> "$LOG/nuit.log"
