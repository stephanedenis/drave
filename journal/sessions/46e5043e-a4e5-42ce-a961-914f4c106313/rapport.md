# Session 46e5043e — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `46e5043e-a4e5-42ce-a961-914f4c106313` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 21:29 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 23 |
| Appels d'outils | 21 |
| Fichiers touchés | 3 |
| Commandes | 16 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **T-5 — gold de référence T15/B13 minimal (non humain) et protocole de gold humain**, ≤15 min, écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/gold_reference.py`, `tools/tests/interactions/test_gold_reference.py`, `reports/rapport-interlingua-gold-reference.md … [3131 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **T-5 — gold de … [3411 caractères tronqués]

*21 appels d'outils.* Actions notables :

- bash — List interactions tools, tests, reports, git status
- glob
- bash — Read C3 and C3d corpus modules
- bash — Read gate script and B13/T15 context
- bash — Inspect corpus functions and output shapes
- bash — Read Refus class, test style, report example
- bash — Inspect stratified examples, traces, real corpus output
- bash — Check existing reports and I13 gold context
- bash — Inspect probe helper and trace families
- bash — Inspect CLI patterns and benchmark corpus builders
- bash — Prototype probe accuracies and permuted drops
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/gold_reference.py`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_gold_reference.py`
- bash — Run gold_reference unit tests
- … et 7 autres

**Synthèse produite :**

⏵ T-5 terminé et transmis à l'agent parent

- 4 nouveaux fichiers livrés : `tools/interactions/gold_reference.py`, `tools/tests/interactions/test_gold_reference.py`, `reports/rapport-interlingua-gold-reference.md`, `reports/interlingua-gold-reference.json` (aucun commit).
- API : `gold_reference()` (1 014 items non humains, 3 tâches, splits 444/285/285, provenance C3/C3d, `humain=false`), `echantillon_annotation_humaine(n=30)` (30 items JSON/JSONL), `valider_gold(g)`, `mesurer()` / CLI `--mesure`.
- Protocole T15/B13 complet (double codage, kappa/accord, adjudication, désaccords conservés, test gelé, provenance, embargo/version, remplacement) ; aucun gold humain revendiqué.
- Contrôles tous verts : refus nommés (`GOLD_HUMAIN_NON_FOURNI`, `GOLD_VIDE`, `GOLD_PROVENANCE_MANQUANTE`, `GOLD_FUITE`…), fuite=0, chutes labels permutés 0,7222/1,0/0,8, déterminisme, JSON/JSONL stricts.
- Tests : 9 OK en 3,01 s ; porte `porte-interlingua.sh` verte (124 tests, 42,23 s, 15 rapports stricts).
- Limites documentées : non humain, corpus synthétique/réel borné, circularité actions possible, dérive, pas de validation humaine.
- Aucun autre rapport suivi modifié ; seuls `docs/pilotage/en-cours.md` et `tools/porte-interlingua.sh` sont modifiés hors périmètre (par le parent).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/gold_reference.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_gold_reference.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-gold-reference.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List interactions tools, tests, reports, git status
- **T1** Read C3 and C3d corpus modules
- **T1** Read gate script and B13/T15 context
- **T1** Inspect corpus functions and output shapes
- **T1** Read Refus class, test style, report example
- **T1** Inspect stratified examples, traces, real corpus output
- **T1** Check existing reports and I13 gold context
- **T1** Inspect probe helper and trace families
- **T1** Inspect CLI patterns and benchmark corpus builders
- **T1** Prototype probe accuracies and permuted drops
- **T1** Run gold_reference unit tests
- **T1** Generate gold reference JSON report
- **T1** Extract key report numbers from JSON
- **T1** Run tests, gate, and verify changed files
- **T1** Inspect gate syntax error context
- **T1** Re-run Interlingua gate

## 4. Mesures et résultats marquants

- **T1** `2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples`
- **T1** `4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `docs/pilotage/backlog/I13-interlingua-semantique.md:33:- **C3 corpus/gold** : 60 docs × 6 formats × 3 seeds = 1 080 surfaces, 5 folds disjoints,`
- **T1** `"""12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""`
- **T1** `reports/rapport-interlingua-synthese.md:19:| **C3 corpus/gold** | [`corpus_interlingua.py`](../tools/interactions/corpus_interlingua.py) | 60 docs × 6 formats × 3 seeds = **1 080 surfaces**, 5 folds d`
- **T1** `| **C3 corpus/gold** | [`corpus_interlingua.py`](../tools/interactions/corpus_interlingua.py) | 60 docs × 6 formats × 3 seeds = **1 080 surfaces**, 5 folds disjoints, fuite=0 ; chutes négatives 1,0 / `
- **T1** `| **C5 Panini hub** | [`panini_hub.py`](../tools/interactions/panini_hub.py) | index 3 303 o reconstruit/vérifié, 6 requêtes [4,2,1,1,2,0], 24 projections 100 % fidèles, export 4 046→4 233 o (**non co`
- **T1** `- **C5c Panini hub** : **FUSE réel** (montage 102,1 ms, 4/4 objets, 18 fichiers/4 142 o, fidélité`
- **T1** `100 %, démontage rc=0 sans résidu, refus nommé `FUSE_INDISPONIBLE`) ; **persistance verrouillée**`
- **T1** `processus × 3 annotations → 6/6 sans perte) ; tests 9 (0,58 s).`
- **T1** `print(f"  sémantique : {s['n_docs']} docs × 6 formats × {len(s['seeds'])} seeds"`
- **T1** `print(f"  actions : {ac['n_actions']} × 3 = {ac['n_surfaces']} exemples"`

