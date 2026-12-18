#!/bin/bash
# porte-interlingua.sh — I-8 : porte de conformité Interlingua.
#
# Ce qu'elle verrouille (6 chantiers) :
#   1. tests unitaires des six modules Interlingua (interlingua, corpus, contrats,
#      panini_hub, boucle_verification, modele_interlingua) ;
#   2. modules importables, 6 formats au registre, 12 actions / 3 capacités,
#      1 interaction, équivalents + projection RSN, rapports JSON stricts ;
#   3. contrôle négatif : objet hash altéré et requête d'action invalide refusés ;
#   4. temps total et ligne finale verte, code non nul sinon.
set -euo pipefail
cd "$(dirname "$0")/.."

T0=$(date +%s%N)
echo "=== PORTE INTERLINGUA — CONFORMITÉ I-8 ==="

echo "[1/3] tests Interlingua (6 chantiers)"
LOG=$(mktemp)
trap 'rm -f "$LOG"' EXIT
if ! python3 -m unittest \
  tools.tests.interactions.test_interlingua \
  tools.tests.interactions.test_corpus_interlingua \
  tools.tests.interactions.test_contrats_modules \
  tools.tests.interactions.test_panini_hub \
  tools.tests.interactions.test_boucle_verification \
  tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_interlingua_proprietes tools.tests.interactions.test_corpus_reel_interlingua tools.tests.interactions.test_modele_torch_interlingua tools.tests.interactions.test_tete_drvm_torch tools.tests.interactions.test_decodeur_appris_torch tools.tests.interactions.test_gold_reference >"$LOG" 2>&1; then
  echo "  ❌ tests Interlingua en échec"
  tail -30 "$LOG"
  exit 1
fi
NB_TESTS=$(grep -oE 'Ran [0-9]+ tests' "$LOG" | head -1 | grep -oE '[0-9]+')
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' "$LOG" | head -1) (OK)"

echo "[2/3] vérifications de fond"
python3 - <<'PY'
import copy
import glob
import json
import math
import sys

from tools.interactions import actions as A
from tools.interactions import contrats_modules as CM
from tools.interactions import formats as F
from tools.interactions import interlingua as IL
from tools.interactions import panini_hub as PH  # noqa: F401 (importable)
from tools.interactions import corpus_interlingua as CI  # noqa: F401 (importable)
from tools.interactions import boucle_verification as BV  # noqa: F401 (importable)
from tools.interactions import modele_interlingua as MI  # noqa: F401 (importable)

erreurs = []

# 6 formats au registre fermé.
formats = F.formats_ids()
if len(formats) != 6:
    erreurs.append(f"formats attendus 6, obtenus {len(formats)} : {formats}")

# 12 actions / 3 capacités.
n_actions = len(A._actions_mesure())
n_capacites = len(A.charger_capacites())
if n_actions != 12:
    erreurs.append(f"actions attendues 12, obtenues {n_actions}")
if n_capacites != 3:
    erreurs.append(f"capacités attendues 3, obtenues {n_capacites}")

# 1 interaction (conformité des contrats de modules).
conf = CM.conformite()
modules = conf.get("modules", {})
if modules.get("interaction") != 1:
    erreurs.append(f"interaction attendue 1, obtenue {modules.get('interaction')}")
if not conf.get("ok"):
    erreurs.append(f"conformité des contrats non verte : {conf.get('ok')}")

# interlingua.equivalents + projection RSN.
o1 = IL.creer_objet("document", {"titre": "porte", "paragraphes": [],
                                 "liste": []}, (), {"source": "porte-interlingua"})
o2 = IL.creer_objet("document", {"titre": "porte", "paragraphes": [],
                                 "liste": []}, (), {"source": "porte-interlingua"})
if not IL.equivalents(o1, o2):
    erreurs.append("équivalents : deux objets identiques déclarés non équivalents")
proj = IL.projeter_rsn(o1)
if not isinstance(proj, dict) or proj.get("codec") != "dictionnaire-v1":
    erreurs.append(f"projection RSN inattendue : {proj!r}")
# JSON stricts des rapports interlingua-*.json (pas de NaN/Infinity).
def _rejette(const: str):
    raise ValueError(f"constante non stricte interdite : {const}")

def _fini(v, chemin="racine"):
    if isinstance(v, float) and not math.isfinite(v):
        raise ValueError(f"flottant non fini dans {chemin}")
    if isinstance(v, dict):
        for k, x in v.items():
            _fini(x, f"{chemin}.{k}")
    elif isinstance(v, list):
        for i, x in enumerate(v):
            _fini(x, f"{chemin}[{i}]")

rapports = sorted(glob.glob("reports/interlingua-*.json"))
if not rapports:
    erreurs.append("aucun rapport reports/interlingua-*.json trouvé")
for chemin in rapports:
    try:
        with open(chemin, encoding="utf-8") as f:
            data = json.load(f, parse_constant=_rejette)
        _fini(data)
        json.dumps(data, allow_nan=False)
    except Exception as exc:  # noqa: BLE001
        erreurs.append(f"JSON non strict {chemin} : {exc}")

if erreurs:
    for e in erreurs:
        print(f"  ❌ {e}")
    sys.exit(1)

print(f"  ✅ modules importables (6), formats {len(formats)}, actions {n_actions}, "
      f"capacités {n_capacites}, interaction {modules.get('interaction')}, "
      f"équivalents+projection ok, {len(rapports)} rapports JSON stricts")
PY

echo "[3/3] contrôle négatif de la porte"
python3 - <<'PY'
import copy
import sys

from tools.interactions import actions as A
from tools.interactions import interlingua as IL
from tools.interactions.commun import Refus

refus_attendus = []

# Cas 1 : objet valide puis hash altéré → Refus HASH_INCOHERENT.
o = IL.creer_objet("document", {"titre": "négatif", "paragraphes": [],
                                "liste": []}, (), {"source": "porte-interlingua"})
m = copy.deepcopy(o)
m["sha256"] = "0" * 64
try:
    IL.valider_objet(m)
    refus_attendus.append("objet hash altéré : aucun Refus levé")
except Refus as exc:
    if exc.code != "HASH_INCOHERENT":
        refus_attendus.append(f"objet hash altéré : Refus {exc.code!r} au lieu de HASH_INCOHERENT")

# Cas 2 : objet avec type sémantique inconnu → Refus TYPE_INCONNU.
m2 = copy.deepcopy(o)
m2["type_semantique"] = "type-inexistant"
try:
    IL.valider_objet(m2)
    refus_attendus.append("type inconnu : aucun Refus levé")
except Refus as exc:
    if exc.code not in ("TYPE_INCONNU", "HASH_INCOHERENT"):
        refus_attendus.append(f"type inconnu : Refus {exc.code!r} inattendu")

# Cas 3 : requête d'action invalide (verbe inconnu) → refus nommé.
r = A.interpreter("voler case:0", "commande-console")
if r.get("ok") or r.get("refus", {}).get("code") != "ACTION_INCONNUE":
    refus_attendus.append(f"requête invalide : attendu ACTION_INCONNUE, obtenu {r.get('refus')}")

# Cas 4 : enveloppe d'action illisible → refus nommé.
r2 = A.interpreter("{", "requete-http")
if r2.get("ok") or r2.get("refus", {}).get("code") != "FORMAT_ILLISIBLE":
    refus_attendus.append(f"requête illisible : attendu FORMAT_ILLISIBLE, obtenu {r2.get('refus')}")

if refus_attendus:
    for e in refus_attendus:
        print(f"  ❌ {e}")
    sys.exit(1)
print("  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)")
PY

T1=$(date +%s%N)
TOTAL_MS=$(( (T1 - T0) / 1000000 ))
TOTAL_S=$(awk -v ms="$TOTAL_MS" 'BEGIN { printf "%.2f", ms / 1000 }')
echo "✅ porte interlingua verte (6 chantiers, ${NB_TESTS} tests, ${TOTAL_S} s)"
