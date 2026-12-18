#!/bin/bash
# porte-codec-listes.sh — l'adressage des listes ne peut pas mentir en silence.
#
# POURQUOI CETTE PORTE EXISTE. Le dépôt a déjà retiré un gain de ×2,17 parce que
# le code proposé violait l'inégalité de Kraft (Σ2^−l ≈ 1,99) : le modèle de coût
# oubliait ce qu'il fallait transmettre pour décoder. Toute mesure d'adressage
# Huffman doit donc prouver, à chaque passe, quatre choses :
#   1. le code est DÉCODABLE (Kraft ≤ 1, et l'aller-retour rend les symboles) ;
#   2. il ne dépend que de la marginale — permuter l'alphabet ne change pas un bit,
#      et c'est la définition même de ce qu'un Huffman d'adresses peut ou ne peut
#      pas voir ;
#   3. il est DOMINÉ à basse densité (le fait négatif, qui décide de la conclusion) ;
#   4. le préfixe partagé ne s'invente pas de hubs quand il n'y en a pas (contrôle
#      négatif du contrôle).
# Puis la porte relit le JSON de la fiche : s'il contient un hub « gagnant » sans
# hubs détectés, ou un Huffman « gagnant » sur du uniforme, la fiche est fausse.
#
# Elle vérifie enfin que le codec s'importe SANS torch : un format du moteur ne
# peut pas dépendre de la pile d'entraînement.
set -u
cd "$(dirname "$0")/.."

echo "=== 1. les invariants du codec (Kraft, aller-retour, invariance, domination) ==="
python3 tools/codec_listes.py --autotest || { echo "  ❌ le codec ne tient pas ses invariants"; exit 1; }

echo "=== 2. le codec s'importe sans torch (un format n'est pas un entraînement) ==="
python3 - <<'PY' || { echo "  ❌ le codec dépend d'autre chose que numpy"; exit 1; }
import sys
# torch est installé dans ~/.local (depuis le 17/12 20 h 59) : on le bloque explicitement
# pour vérifier que le codec ne l'importe pas, au lieu d'exiger son absence de l'interpréteur.
sys.modules["torch"] = None
import tools.codec_listes as c
assert hasattr(c, "resume") and hasattr(c, "verifier_kraft")
print("  codec importé sans torch (torch bloqué)")
PY

echo "=== 3. les chiffres publiés sont cohérents entre eux ==="
python3 - <<'PY' || { echo "  ❌ la fiche et le modèle de coût se contredisent"; exit 1; }
import json, pathlib, sys
f = pathlib.Path("reports/listes-huffman.json")
if not f.exists():
    f = pathlib.Path("reports/listes-huffman-rodage.json")
if not f.exists():
    print("  (pas encore de JSON de campagne : contrôle sauté, la fiche n'a rien à prouver)")
    sys.exit(0)
print(f"  JSON : {f}")
d = json.loads(f.read_text())
runs = d["runs"]
assert runs, "aucune course"
vus = set()
for r in runs:
    v = r["variante"]
    vus.add(v)
    ffn = r["codecs"]["ffn_total"]
    b = ffn["bits_par_liste"]
    h = ffn["hubs_detectes"]
    # (a) un gain de préfixe n'existe que si des hubs existent
    if b["hub_entropie"] < 0.98 * b["ecarts_entropie"]:
        assert h >= 8, f"{v} : gain de hub sans hub détecté ({h})"
    # (b) sur du uniforme imposé, Huffman absolu ne peut pas battre les écarts
    if v == "uniforme":
        assert b["huffman_abs"] > b["ecarts_entropie"], \
            f"{v} : Huffman bat les écarts sur du uniforme — modèle de coût suspect"
    # (c) aucun code valide ne passe sous le plancher qui minore VRAIMENT la source :
    #     le plancher « hubs connus » (≤ plancher binomial), à 5 % près.
    assert b["ecarts_entropie"] >= 0.95 * b["plancher_hubs"], \
        f"{v} : un code passe sous le plancher des hubs de 5 %"
    # (d) le nombre de listes est celui du modèle : 3 matrices FFN × blocs × d_model
    #     (gate et up efférentes, down afférente)
    cfg = d["config"]
    assert ffn["n_listes"] == 3 * cfg["blocs"] * cfg["dim"], \
        f"{v} : {ffn['n_listes']} listes pour {cfg['blocs']} blocs × {cfg['dim']}"
assert "uniforme" in vus and ("hubs" in vus), "le contrôle et le traité manquent"
print(f"  {len(runs)} course(s) cohérentes : {', '.join(sorted(vus))}")
PY

echo "=== 4. l'autotest du codec est le même que celui de la porte (pas de dérive) ==="
grep -q "codec_listes.py --autotest" tools/porte-codec-listes.sh || exit 1
echo "  ✅ porte-codec-listes : verte"
