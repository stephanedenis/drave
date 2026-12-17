# Session 4928f2bf — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4928f2bf-6f51-41ee-b8c1-ba56b9ca5453` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 17:49 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 32 |
| Appels d'outils | 42 |
| Fichiers touchés | 3 |
| Commandes | 27 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3c — enrichir corpus/gold Interlingua**, ≤15 min, écris directement. Tu peux modifier UNIQUEMENT : `tools/interactions/corpus_interlingua.py`, `tools/tests/interactions/test_corpus_interlingua.py`, `reports/rapport-interlingua-corpus.md`, `reports/interlingua-corpus.json`. Ne touche AUCUN au … [2665 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3c — enrichi … [2945 caractères tronqués]

*42 appels d'outils.* Actions notables :

- bash — Check repo status, branch and target files
- bash — List line counts and function signatures
- bash — Read the interlingua gate script
- read
- bash — Find references and inspect actions/interaction APIs
- bash — Read beginning of actions module
- bash — Run existing corpus tests for baseline
- bash — Find external usages of corpus functions
- bash — Read actions surfaces/interpreter and interaction session events
- bash — Dump all 12 actions and surfaces
- bash — Inspect action codecs and interaction handlers
- bash — Inspect family usage and demande handler
- bash — Inspect model tests usage of corpus
- bash — Inspect features_evenement and model traces scoring
- … et 25 autres

**Synthèse produite :**

⏵ Finalisation C3c et compte rendu

- Ajouts : `exemples_actions_stratifies()` (84 exemples 28/28/28, 12 actions dans chaque split, variantes base/surface/params, fuite=0, négatifs 11/11), bruit sémantique/actions (`corpus_semantique_bruite`, `corpus_actions_bruitees`, gold conservé), `traces_interaction(n=60)` (12/famille, 6 actes couverts, rejeu 60/60), `mesurer` enrichi (sections stratifiées/ambiguïté/traces, JSON strict, limites).
- Chiffres : sonde stratifiée 1.0 vs permutées 0.0 ; bruit sémantique 1080 variantes à 1.0, permutées 0.0 ; actions bruitées 72/72 gold conservé ; mesure ≈1.16 s.
- Tests : `test_corpus_interlingua` 11/11 OK (1.58 s) ; `porte-interlingua.sh` verte 75 tests (5.80 s).
- Limites : corpus synthétique, T15/B13 absents, gold mécanique/circulaire, variantes issues du registre fermé, acte « demande » omniprésent dans les traces.
- Fichiers : `corpus_interlingua.py`, `test_corpus_interlingua.py`, `rapport-interlingua-corpus.md`, `interlingua-corpus.json` ; note : `git status` montre aussi des modifications concurrentes hors périmètre non touchées par moi ; pas de commit.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py` | 0 | 7 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interlingua.py` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-corpus.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check repo status, branch and target files
- **T1** List line counts and function signatures
- **T1** Read the interlingua gate script
- **T1** Find references and inspect actions/interaction APIs
- **T1** Read beginning of actions module
- **T1** Run existing corpus tests for baseline
- **T1** Find external usages of corpus functions
- **T1** Read actions surfaces/interpreter and interaction session events
- **T1** Dump all 12 actions and surfaces
- **T1** Inspect action codecs and interaction handlers
- **T1** Inspect family usage and demande handler
- **T1** Inspect model tests usage of corpus
- **T1** Inspect features_evenement and model traces scoring
- **T1** Inspect current traces structure
- **T1** Search all tests for FAMILLES and traces usage
- **T1** Inspect parcours and contrats usage of traces
- **T1** Read capabilities registry
- **T1** Test interpreter tolerance to surface variants
- **T1** Read parameter validation implementation
- **T1** Inspect semantic corpus vocabulary and classes
- **T1** Read start of corpus_interactions
- **T1** Read probe feature extraction
- **T1** Inspect rendered semantic surfaces in 6 formats
- **T1** Run mesurer and inspect new figures/controls
- **T1** Run corpus tests and regenerate JSON report
- **T1** Run Interlingua gate
- **T1** Check modified files only allowed

## 4. Mesures et résultats marquants

- **T1** `tools/interactions/modele_interlingua.py:730:            "corpus": "C3 corpus_interlingua (corpus_semantique n=60 × 6 formats, "`
- **T1** `tools/interactions/modele_interlingua.py:731:                      "corpus_actions 12×3, traces_interaction n=30)",`
- **T1** `86-        raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `137-    # invariance et collisions sur les 60 docs × 3 formats`
- **T1** `Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats`
- **T1** `(`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `sémantique : 60 docs × 6 formats × 3 seeds = 1080 surfaces · fuite 0 · classe min 1.0`
- **T1** `actions : 12 × 3 = 36 exemples · splits [8, 2, 2] · négatifs 9/9`

