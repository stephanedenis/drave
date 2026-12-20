#!/bin/bash
# porte-hors-ligne.sh — preuve hors-ligne : sockets interdites, namespace réseau,
# CLI produit + drave inspect + modèle local loopback si présent.
set -u
cd "$(dirname "$0")/.."
python3 tools/porte_hors_ligne.py --porte "$@"
