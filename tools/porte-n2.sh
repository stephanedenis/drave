#!/bin/bash
# porte-n2.sh — LA PORTE PROPRE DE N2 : la perplexité RoPE à 1 024 octets sur le corpus propre.
#
# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,6835 de PPL sur `data/corpus_propre` à 1 024 octets,
# contre un seuil de 2,5 » (reports/n2-porte-propre-142m.json, reports/rapport-n2-porte-propre-142m.md).
# Ce chiffre n'était rejoué par **aucune** porte : le mètre vit dans `work/` (gitignoré), et l'outil
# suivi `tools/eval_n2_propre.py` mesure l'**ancienne** architecture (positions absolues) : sur
# l'ancien checkpoint de la porte il rend **8,02** là où le mètre RoPE rend **2,7856** — 5 points de
# PPL d'écart pour un mètre qui ne mesure pas la même chose (`load_state_dict(strict=False)` charge
# les 127 tenseurs sans rien signaler, et applique une table de positions jamais apprise).
# Une porte qui utiliserait `eval_n2_propre.py` conclurait à une catastrophe au lieu d'un manque
# de 0,18. Cette porte appelle donc **`work/n2ac/eval_longueurs.py --rope`**, pas l'outil suivi.
# Re-pin du 2026-12-16 : le point 2,6835 (142 M q28, 8 000 pas sur corpus_propre) devient la
# référence active ; le point 2,7856 (34 M, 03/11) est conservé comme archive (`--archive`).
#
# CE QU'ELLE MESURE (une exécution = 4 appels au mètre ; ~57 s pour le 142 M référence,
# ~27 s pour le 34 M archive, ~39 s pour le 73 M du palier 1) :
#   1. identité du checkpoint : sha256 épinglé + sidecar (paramètres, window, positions, corpus) ;
#   2. identité du corpus : sha256 de `val.txt`/`test.txt` comparés aux constantes du manifeste
#      `reports/corpus-propre.json` (un corpus régénéré est une sortie 2, pas un chiffre) ;
#   3. PPL val à 1 024 octets, **deux fois** (déterminisme : les deux chiffres doivent être égaux) ;
#   4. PPL test à 1 024 octets (split `test.txt` → `val.txt`/`val.canal` dans un dossier temporaire) ;
#   5. contrôle négatif : les mêmes octets de validation **permutés** (graine 0, même canal) doivent
#      donner une PPL > 100 ; sinon le mètre ne mesure plus l'ordre et la porte est rouge ;
#   6. cohérence avec le chiffre publié : 2,6835 pour la référence active, 2,7856 pour l'archive
#      (tolérance 0,01 : le mètre ou le checkpoint a bougé).
#
# LES DEUX SEUILS, ET POURQUOI DEUX.
#   · **non-régression : PPL_val ≤ 2,80** (défaut, vert). Le mètre est déterministe ; une valeur
#     au-delà est une régression du checkpoint ou de l'instrument, pas un progrès de N2.
#   · **seuil scientifique : PPL_val < 2,5** (la porte de la roadmap). Aujourd'hui **non atteint**
#     (2,6835, manque 0,1835 ; test 2,7368, manque 0,2368). Il est **imprimé à chaque exécution**
#     mais **appliqué** seulement en `--mode chantier` : une rouge par conception dans
#     `toutes-les-portes.sh` ne distinguerait plus « N2 avance » de « la passe casse ». Le statut
#     absolu est donc toujours dit, jamais confondu avec le vert de non-régression.
#
# USAGE.
#   tools/porte-n2.sh [POINT] [--archive] [--mode non-regression|chantier|mesure] [--json FICHIER]
#                     [--longueur 1024] [--seuil 2.5] [--non-regression 2.80] [--sans-controle]
#   POINT par défaut : work/n2-clean-nuit/142m_rope_8k.pt (référence active re-pinnée, 2,6835 ;
#                      manque 0,1835 au seuil 2,5, statut absolu toujours imprimé).
#   --archive : rejoue la référence archivée work/n2ac/propre512-8k.pt (34 M, 2,7856) ; sans
#               POINT, sélectionne ce checkpoint et ses constantes (2,7856 / 2,8566).
#   --mode mesure : aucun seuil appliqué ni imprimé ; pour un checkpoint **hors référence**
#                   (palier 1, autre corpus) dont on veut le chiffre sans verdict. Les contrôles
#                   (déterminisme, permutation) restent bloquants.
#   --json FICHIER : écrit le JSON complet (verdict, mesures, contrôles, limites).
#   --sans-controle : saute test, permutation et seconde mesure (diagnostic rapide, ~15 s pour la
#                   référence active, ~7 s pour l'archive) ; le verdict ne porte alors que sur les
#                   seuils et l'identité.
#   N2_PYTHON : interpréteur (défaut ~/gpu-env/bin/python, torch 2.11.0+cu130).
#   N2_PERMUTATION=identite : auto-test du contrôle négatif (permutation identité → la porte doit
#                   rougir « le mètre ne mesure plus l'ordre ») ; jamais à laisser en passe.
#
# CODES DE SORTIE. 0 = porte tenue ; 1 = un contrôle ou un seuil est rouge ; 2 = la mesure n'a pas
# pu être établie (fichier absent, mètre en échec, corpus modifié) — jamais 0 dans ce cas.
#
# DÉPENDANCES — TOUTES NON SUIVIES (`work/` et `data/` sont gitignorés, la porte est **locale** à
# Hauru et ne se rejoue pas sur un clone neuf) :
#   work/n2ac/eval_longueurs.py, work/n2ac/rope_model.py, work/n2j/evalue_canal.py,
#   work/n2-clean-nuit/142m_rope_8k.pt (+ .pt.json) [référence active],
#   work/n2ac/propre512-8k.pt (+ .pt.json) [archive, --archive],
#   data/corpus_propre/{val,test}.{txt,canal}, et — suivis — tools/eval_n2_propre.py, tools/vdc.py,
#   reports/corpus-propre.json.
#   Le mètre est **CUDA-only** (`evalue_canal.fenetres` fait `.cuda()`) : sans GPU, code 2.
#
# CE QU'ELLE NE FAIT PAS. Réentraîner (8 000 pas = 26 min / 91 min pour le 142 M), mesurer le grand
# corpus à la place du corpus propre, utiliser `eval_n2_propre.py` sans `--rope`, ni comparer un
# checkpoint entraîné sur un autre corpus au seuil 2,5 sans le dire (voir reports/rapport-porte-n2.md § 4).
set -u
cd "$(dirname "$0")/.."
export PYTHONPATH=.

usage() {
    sed -n '/^# USAGE\./,/^# CODES DE SORTIE\./p' "$0" | sed 's/^# \{0,1\}//' | head -n -1
}

case "${1:-}" in
    -h|--help) usage; exit 0 ;;
esac

PY=${N2_PYTHON:-$HOME/gpu-env/bin/python}
[ -x "$PY" ] || { echo "  ❌ interpréteur absent : $PY (variable N2_PYTHON)"; exit 2; }

# Le mètre et ses imports : sans eux, aucune mesure n'est possible.
for f in work/n2ac/eval_longueurs.py work/n2ac/rope_model.py work/n2j/evalue_canal.py \
         tools/eval_n2_propre.py tools/vdc.py reports/corpus-propre.json; do
    [ -s "$f" ] || { echo "  ❌ artefact absent : $f — work/ et data/ ne sont pas suivis (clone neuf : porte non rejouable)"; exit 2; }
done
for f in data/corpus_propre/val.txt data/corpus_propre/val.canal \
         data/corpus_propre/test.txt data/corpus_propre/test.canal; do
    [ -s "$f" ] || { echo "  ❌ artefact absent : $f — le corpus propre n'est pas versionné"; exit 2; }
done

exec "$PY" tools/porte_n2.py "$@"
