#!/bin/bash
# hors-ligne-demo.sh — démonstration reproductible du chemin Drave hors-ligne.
#  1. porte hors-ligne (sockets interdites, namespace réseau, CLI/drave/harnais + modèle local)
#  2. banc 10 tâches : oracle (plomberie) et vide (sans outil)
#  3. si un modèle local est présent : banc 0,6 B (rapide) ; sinon étape sautée, jamais d'Internet.
set -u
cd "$(dirname "$0")/.."
D=${DRAVE_HORS_LIGNE_LOG:-work/hors-ligne-8h/logs}
mkdir -p "$D"
echo "=== 1. porte hors-ligne"
python3 tools/porte_hors_ligne.py --porte --json "$D/porte-demo.json" || exit 1
echo "=== 2. banc oracle / vide"
python3 tools/banc_harnais_local.py --backend oracle --json "$D/banc-oracle.json" || exit 1
python3 tools/banc_harnais_local.py --backend vide --json "$D/banc-vide.json" || exit 1
MODELE=${DRAVE_MODELE_HORS_LIGNE:-/home/stephane/FastNVMe/models/qwen3-0.6b/Qwen3-0.6B-Q8_0.gguf}
if [ -f "$MODELE" ]; then
  echo "=== 3. banc modèle local $(basename "$MODELE")"
  python3 tools/banc_harnais_local.py --backend llama --llama-modele "$MODELE" \
    --modele "$(basename "$MODELE" .gguf)" --max-etapes 5 --timeout-s 60 \
    --json "$D/banc-demo-modele.json" || exit 1
else
  echo "=== 3. modèle local absent ($MODELE) — étape sautée"
fi
echo "=== démo hors-ligne terminée"
