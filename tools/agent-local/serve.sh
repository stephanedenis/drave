#!/usr/bin/env bash
# serve.sh — lance le serveur local de l'agent (llama.cpp build-cuda, SM 7.5).
#
# Usage : tools/agent-local/serve.sh [qwen3|bonsai|gpt-oss|stop] [port]
#
#   HOST=0.0.0.0           exposé sur le réseau local (défaut : 127.0.0.1)
#   HAURU_LOCAL_KEY=...    clé d'API exigée par le serveur (défaut : aucune)
#   qwen3    Qwen3-30B-A3B Q4_K_M   deux GPU, tensor (NVLink), 32 k
#   bonsai   Ternary-Bonsai 27B     un GPU, 16 k
#   gpt-oss  gpt-oss-120b MXFP4     experts en RAM, EAGLE3, 32 k
#
# Le port par défaut est 8000 : c'est celui du fournisseur `hauru-local`.
set -euo pipefail

MODELS="$HOME/FastNVMe/models"
LLAMA="$HOME/Data13TB/stephane/GitHub/llama.cpp/build-cuda/bin/llama-server"
CHOIX="${1:-qwen3}"
PORT="${2:-8000}"
HOST="${HOST:-127.0.0.1}"
KEY="${HAURU_LOCAL_KEY:-}"

[ -x "$LLAMA" ] || { echo "binaire absent : $LLAMA" >&2; exit 2; }

# Préemption manuelle : arrêter le serveur local avant un run lourd de Drave.
if [ "$CHOIX" = "stop" ]; then
  if pkill -f "llama-server.*--port $PORT"; then echo "serveur local arrêté (port $PORT)"
  else echo "aucun serveur local sur le port $PORT"; fi
  exit 0
fi

CMD=("$LLAMA")
case "$CHOIX" in
  qwen3)
    M="$MODELS/qwen3-30b-a3b-Q4_K_M.gguf"
    ALIAS=qwen3-30b-a3b
    ARGS=(-ngl 99 -sm tensor -t 20 -fa on -c 32768)
    ;;
  bonsai)
    M="$MODELS/Ternary-Bonsai-2-27B-Q2_0.gguf"
    ALIAS=bonsai-27b
    ARGS=(-ngl 99 -sm layer -t 20 -fa on -c 16384)
    ;;
  gpt-oss)
    M="$MODELS/gpt-oss-120b-MXFP4.gguf"
    ALIAS=gpt-oss-120b
    ARGS=(-ngl 99 -cmoe --no-mmap -sm layer -t 20 -fa on -c 32768)
    DRAFT="$MODELS/eagle3-gpt-oss-120b-Q8_0.gguf"
    if [ -f "$DRAFT" ]; then
      ARGS+=(--spec-type draft-eagle3 -md "$DRAFT" -ngld 99)
    fi
    # NUMA : +47 % de décodage quand les experts sont en RAM (mesuré).
    if command -v numactl >/dev/null; then
      CMD=(numactl --interleave=all "$LLAMA")
    fi
    ;;
  *)
    echo "choix inconnu : $CHOIX (qwen3|bonsai|gpt-oss)" >&2; exit 2
    ;;
esac

[ -f "$M" ] || { echo "modèle absent : $M" >&2; exit 2; }

echo "serveur : $(basename "$M") sur $HOST:$PORT (alias $ALIAS)"
AUTH=()
[ -n "$KEY" ] && AUTH=(--api-key "$KEY")
exec "${CMD[@]}" -m "$M" "${ARGS[@]}" \
  --alias "$ALIAS" --host "$HOST" --port "$PORT" "${AUTH[@]}" --jinja --no-webui
