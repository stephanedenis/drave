#!/bin/bash
# nuit-24-11.sh — la nuit du 24 au 25/11 : le PAS d'apprentissage (l'artefact) et les listes longues.
#
# POURQUOI CETTE CAMPAGNE. Le plan 2×2 du 24/11 a montré que le signe de l'écart dense/masqué
# suit le `lr`, pas la taille — mais sur **1 graine** à 11,3 M et 34,3 M. Cette nuit le refait à
# **3 graines** aux deux tailles et aux deux pas (1e-3, celui du banc ; 5e-4, celui du natif),
# puis allonge le chantier listes (6 000 et 10 000 pas) pour donner des barres d'erreur.
#
# DISPOSITIF. Deux chaînes, une par GPU (`CUDA_VISIBLE_DEVICES`) ; chaque run écrit SON JSON ;
# un échec est journalisé et la chaîne CONTINUE (une nuit ne s'arrête pas sur un run). Les
# horodatages sont dans le journal pour que la reprise sache où elle en est.
#
# Usage : nohup bash -c 'sleep $(( (19*60+30) - ($(date +%H)*60 + $(date +%M)) )); bash tools/nuit-24-11.sh' &
set -u
cd "$(dirname "$0")/.."
PY=$HOME/gpu-env/bin/python
horodate() { echo "[$(date '+%d/%m %H:%M:%S')] $*"; }

bench() {  # bench <gpu> <sortie> <variante> <lr> <graines> <pas> <seq> <lot> <dim> <blocs> <experts> <eh>
    local gpu=$1 sortie=$2 v=$3 lr=$4 gr=$5 pas=$6 seq=$7 lot=$8 dim=$9 blocs=${10} experts=${11} eh=${12}
    horodate "DEBUT $sortie ($v lr=$lr $dim×$blocs×$experts×$eh pas=$pas gr=$gr) GPU $gpu"
    CUDA_VISIBLE_DEVICES=$gpu $PY tools/bench_listes.py --variantes "$v" --densites 0.10 \
        --graines $gr --pas "$pas" --seq "$seq" --lot "$lot" --lr "$lr" \
        --dim "$dim" --blocs "$blocs" --experts "$experts" --expert-hidden "$eh" \
        --hub-frac 0.5 --n-lots-eval 10 --device cuda \
        --octets-train 64000000 --octets-val 2000000 \
        --sauver "work/listes/pt-nuit/$sortie" \
        --sortie "reports/$sortie.json" && horodate "FIN   $sortie" \
        || horodate "ECHEC $sortie (la chaîne continue)"
}

chaine() {
    local gpu=$1 v=$2
    # A. 11,3 M, les deux pas, 3 graines — le cœur de la nuit (l'artefact, avec barres d'erreur).
    bench "$gpu" "listes-nuit-11m-$v-1e3"  "$v" 1e-3  "1 2 3" 2500 192 16 224 6 8 288
    bench "$gpu" "listes-nuit-11m-$v-5e4"  "$v" 5e-4  "1 2 3" 2500 192 16 224 6 8 288
    # B. 34,3 M, les deux pas, 3 graines — la taille qui tranche.
    bench "$gpu" "listes-nuit-34m-$v-5e4"  "$v" 5e-4  "1 2 3" 2500 256 32 384 6 8 512
    bench "$gpu" "listes-nuit-34m-$v-1e3"  "$v" 1e-3  "1 2 3" 2500 256 32 384 6 8 512
    # C. 6 000 pas : la chaîne 0 en dense, la 1 en hubs — les barres d'erreur de la « courbe ».
    if [ "$gpu" = "0" ]; then
        bench "$gpu" "listes-nuit-6k-libre" "libre" 5e-4 "1 2 3" 6000 256 32 224 6 8 288
        # D. la longueur (10 000 pas) sur le dense : la qualité suit-elle encore ?
        bench "$gpu" "listes-nuit-10k-libre" "libre" 5e-4 "1" 10000 256 32 224 6 8 288
        # E. 34,3 M à 10 000 pas : le second point de la longueur, la ou le pas tranche.
        bench "$gpu" "listes-nuit-10k-34m-libre" "libre" 5e-4 "1" 10000 256 32 384 6 8 512
    else
        bench "$gpu" "listes-nuit-6k-hubs" "hubs" 5e-4 "1 2 3" 6000 256 32 224 6 8 288
        bench "$gpu" "listes-nuit-10k-hubs" "hubs" 5e-4 "1" 10000 256 32 224 6 8 288
        bench "$gpu" "listes-nuit-10k-34m-hubs" "hubs" 5e-4 "1" 10000 256 32 384 6 8 512
    fi
}

horodate "=== NUIT 24 → 25/11 ==="
chaine 0 libre &
P0=$!
chaine 1 uniforme &
P1=$!
wait $P0; horodate "chaîne GPU 0 finie ($?)"
wait $P1; horodate "chaîne GPU 1 finie ($?)"
horodate "=== CAMPAGNE FINIE ==="
