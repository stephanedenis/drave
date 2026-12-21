#!/bin/bash
# porte-bloc-fonctionnel.sh — P0 : contrat de bloc fonctionnel, profils matriciel/natif,
# trace/rejeu DRVF v4 de surface, refus couches internes/profil inconnu, P1–P6.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE P0 — BLOC FONCTIONNEL (P1–P6) ==="
if ! cargo build --release --manifest-path drave-core/Cargo.toml >/tmp/porte-bf-build.log 2>&1; then
    tail -20 /tmp/porte-bf-build.log
    echo "❌ porte bloc fonctionnel ROUGE (build)"
    exit 2
fi
python3 tools/porte_bloc_fonctionnel.py "$@"
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte bloc fonctionnel verte" || echo "❌ porte bloc fonctionnel ROUGE (code $CODE)"
exit "$CODE"
