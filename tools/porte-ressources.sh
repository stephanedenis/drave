#!/bin/bash
# porte-ressources.sh — le registre des ressources tient : autotest et cohérence.
#
# POURQUOI CETTE PORTE EXISTE. Le registre `tools/ressources.py` est consultatif : il n'empêche
# pas un job de tourner, il rend le conflit visible. Une porte doit vérifier ce qui est
# vérifiable sans la machine : le code du registre (autotest des 9 cas : claim, conflit, file,
# admission, check) et la cohérence du registre courant (aucune ressource sur-réservée).
#
# CE QU'ELLE NE VÉRIFIE PAS : le réel (processus GPU non déclarés, charge CPU, espace disque) —
# c'est `--actual`, informatif, et le mapping processus→claim reste manuel. Les avertissements
# de stockage (RAID à 33 Gio) et de NUMA (un GPU avec des fils sur cpu1) restent VISIBLES mais
# ne font pas échouer la porte : ce sont des limites nommées, pas des régressions.
#
# Usage : tools/porte-ressources.sh
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE RESSOURCES — REGISTRE, CLAIMS, COHÉRENCE ==="
if ! python3 tools/ressources.py --autotest; then
    echo "  ❌ autotest du registre en échec"
    exit 1
fi
if ! python3 tools/ressources.py --check; then
    echo "  ❌ registre incohérent : une ressource est sur-réservée"
    exit 1
fi
echo "  ✅ registre cohérent ; les avertissements de stockage/NUMA sont affichés, pas fatals"
echo "  === GPU : l'agent local DÉSIGNÉ est toléré (règle 11), aucun autre serveur ==="
# La règle 11 a changé le 23/11 : un llama.cpp DÉSIGNÉ (allowlist) peut servir l'agent en
# priorité basse, un run lourd de Drave le préempte. Cette porte exigeait « aucun serveur »,
# ce qui contredisait la règle : elle vérifiait l'ancien monde. Désormais elle lit l'allowlist
# et ne refuse que ce qui n'y est pas.
ALLOW="tools/agent-local/gpu-guard.allow"
tolere=0
refuse=0
for pid in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader 2>/dev/null | tr -d ' '); do
    [ -r "/proc/$pid/cmdline" ] || continue
    cmd=$(tr '\0' ' ' < "/proc/$pid/cmdline")
    case "$cmd" in
      *llama-server*|*ollama*|*llama-cpp*)
        motif=""
        if [ -r "$ALLOW" ]; then
            motif=$(grep -v '^[[:space:]]*#' "$ALLOW" | grep -v '^[[:space:]]*$' | paste -sd'|' -)
        fi
        if [ -n "$motif" ] && printf '%s' "$cmd" | grep -Eq -- "$motif"; then
            tolere=$((tolere+1))
            echo "     ✅ serveur désigné de l'agent (allowlist) : ${cmd:0:100}"
        else
            refuse=$((refuse+1))
            echo "     ❌ serveur non autorisé sur GPU : ${cmd:0:120}"
        fi
        ;;
    esac
done
if [ "$refuse" != "0" ]; then
    echo "  ❌ $refuse serveur(s) non autorisé(s) — les GPU sont réservés à Drave hors allowlist"
    exit 1
fi
echo "     ✅ GPU : Drave + $tolere serveur(s) désigné(s), aucun intrus"
echo "✅ porte ressources verte : autotest 9 cas, registre cohérent, GPU réservés à Drave"
exit 0
