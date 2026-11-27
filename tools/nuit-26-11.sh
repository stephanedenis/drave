#!/bin/bash
# nuit-26-11.sh — la nuit du 26 au 27/11 : le palier 1 CONTINUÉ, deux graines, 8 tranches de 10 000 pas.
#
# POURQUOI CETTE NUIT. Le palier 1 (142 M, corpus épinglé 3,69 Go) s'est arrêté à 110 000 pas
# le 21/11 sur un plateau : wikitext2 ~7,03 pour les deux graines, alors que le val du corpus
# continuait de baisser — le signe du « rejeu des fenêtres » (le modèle se spécialise, il ne
# généralise plus). La question de la nuit : le plateau est-il RÉEL (la capacité) ou une
# spécialisation qui s'aggrave ? On poursuit les deux graines de 110 000 à 210 000 pas, avec
# la MÊME recette, et on mesure à chaque tranche de 10 000 pas : wikitext2 (hors domaine), et
# la porte propre (val/test du corpus dédupliqué, littérature, anglais, permute).
#
# DISPOSITIF. Une chaîne par GPU (CUDA_VISIBLE_DEVICES) ; chaque tranche repart du point de la
# précédente (`--init` + `--compteur-suite`, le compteur continue) ; les JSON sont écrits par
# run ; un échec est journalisé et la chaîne CONTINUE (une nuit ne s'arrête pas sur un run).
# Contrôle négatif : `permute` (mêmes octets de validation, ordre détruit) doit rester ~500.
#
# Usage : nohup bash tools/nuit-26-11.sh <gpu> <init.pt> <prefixe> [tranches]
#   nohup bash tools/nuit-26-11.sh 0 work/n4/p111.pt q1 8 &
#   nohup bash tools/nuit-26-11.sh 1 work/n4/p211.pt q2 8 &
set -u
cd "$(dirname "$0")/.."
GPU=$1; INIT0=$2; PREFIX=$3; N=${4:-10}
PY=$HOME/gpu-env/bin/python
CORPUS=data/corpus_wiki_fr_palier1/train.txt
VAL=data/wiki_mix/propre/val.txt
DOSSIER=work/nuit-26-11
LOG="$DOSSIER/$PREFIX.chaine.log"
horodate() { echo "[$(date '+%d/%m %H:%M:%S')] $*" >> "$LOG"; }

CK="$INIT0"
horodate "DEBUT chaine $PREFIX depuis $CK (GPU $GPU, $N tranches)"
for i in $(seq 1 "$N"); do
  INIT=""
  [ -n "$CK" ] && INIT="--init $CK"
  horodate "tranche $i/$N : entrainement 10 000 pas depuis ${CK:-zero}"
  PYTHONPATH=. $PY -m tools.entrainer_native --corpus "$CORPUS" \
     --val "$VAL" --pas 10000 --seq 1024 --lot 8 --lr 1e-4 \
     --dim 896 --expert-hidden 896 --no-tetes --amp --device "cuda:$GPU" --graine 1 \
     --compteur-suite $INIT \
     --sortie "$DOSSIER/${PREFIX}${i}.pt" --drvm "$DOSSIER/${PREFIX}${i}.drvm" \
     >> "$LOG" 2>&1 || { horodate "ECHEC entrainement tranche $i (arret de la chaine)"; break; }
  CK="$DOSSIER/${PREFIX}${i}.pt"

  horodate "tranche $i/$N : banc de generation"
  PYTHONPATH=. $PY tools/banc_generation.py --modele "$CK" --n 128 --device "cuda:$GPU" \
     --sortie "reports/banc-generation-${PREFIX}${i}.json" >> "$LOG" 2>&1 || true

  horodate "tranche $i/$N : grammaticalite"
  PYTHONPATH=. $PY tools/banc_grammaticalite.py --entree "reports/banc-generation-${PREFIX}${i}.json" \
     --controle reports/banc-generation-aleatoire.json \
     --sortie "reports/banc-grammaticalite-${PREFIX}${i}.json" >> "$LOG" 2>&1 || true

  horodate "tranche $i/$N : PPL wikitext2"
  PYTHONPATH=. $PY tools/ppl_ckpt.py --modele "$CK" --val data/wikitext2_test.txt \
     --device "cuda:$GPU" --sortie "reports/ppl-wikitext2-${PREFIX}${i}.json" >> "$LOG" 2>&1 || true

  # La porte propre : val/test du corpus dedupliqué, littérature, anglais, permute (contrôle).
  horodate "tranche $i/$N : porte propre"
  PYTHONPATH=. $PY tools/eval_n2_propre.py "$CK" --device "cuda:$GPU" \
     --sortie "$DOSSIER/eval-${PREFIX}${i}.json" >> "$LOG" 2>&1 || true

  horodate "tranche $i/$N FINIE"
done
horodate "FIN chaine $PREFIX"
