#!/usr/bin/env bash
# check.sh — l'état des fichiers et du serveur de l'agent local.
#
# Usage : work/agent-local/check.sh [--sha]
#   --sha : calcule aussi les SHA-256 (long sur 63 Go).
set -euo pipefail
MODELS="$HOME/FastNVMe/models"
D="$HOME/Data13TB/stephane/GitHub/Qtrinet/work/agent-local"

attendu() { # fichier octets
  local f="$1" n="$2"
  if [ ! -f "$f" ]; then echo "  ❌ absent : $f"; return 1; fi
  local t; t=$(stat -c %s "$f")
  if [ "$t" = "$n" ]; then echo "  ✅ $(basename "$f") — $t octets"
  else echo "  ⏳ $(basename "$f") — $t / $n octets"; return 1; fi
}

echo "=== fichiers"
attendu "$MODELS/qwen3-30b-a3b-Q4_K_M.gguf" 18556686752 || true
attendu "$MODELS/Ternary-Bonsai-2-27B-Q2_0.gguf" 7626008928 || true
attendu "$MODELS/gpt-oss-120b-MXFP4.gguf" 63387346208 || true
attendu "$MODELS/eagle3-gpt-oss-120b-Q8_0.gguf" 849103296 || true

echo "=== serveur :8000"
if curl -s -m 3 http://127.0.0.1:8000/health | grep -q ok; then
  echo "  ✅ health ok"
  curl -s -m 3 http://127.0.0.1:8000/v1/models | head -c 300; echo
else
  echo "  ⚠ pas de serveur (lancer : work/agent-local/serve.sh qwen3)"
fi

if [ "${1:-}" = "--sha" ]; then
  echo "=== SHA-256"
  for f in "$MODELS/qwen3-30b-a3b-Q4_K_M.gguf" "$MODELS/Ternary-Bonsai-2-27B-Q2_0.gguf" \
           "$MODELS/gpt-oss-120b-MXFP4.gguf" "$MODELS/eagle3-gpt-oss-120b-Q8_0.gguf"; do
    [ -f "$f" ] && sha256sum "$f"
  done
fi
