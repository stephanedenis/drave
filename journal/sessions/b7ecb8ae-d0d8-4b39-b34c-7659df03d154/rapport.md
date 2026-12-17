# Session b7ecb8ae — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `b7ecb8ae-d0d8-4b39-b34c-7659df03d154` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 17:35 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 31 |
| Appels d'outils | 56 |
| Fichiers touchés | 6 |
| Commandes | 27 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **A-10 — corriger les 3 anomalies de l'audit Interlingua** (≤15 min, écris directement, pas de longue exploration). Tu peux modifier UNIQUEMENT : `tools/interactions/modele_interlingua.py`, `tools/interactions/boucle_verification.py`, `tools/interactions/panini_hub.py`, `tools/tests/interaction … [2875 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **A-10 — corrig … [3155 caractères tronqués]

*56 appels d'outils.* Actions notables :

- bash — Check branch, status, and audit anomalies
- bash — Inspect target files size and test references
- read
- bash — Locate target functions in source files
- bash — Locate A2 target code in boucle_verification
- bash — Inspect sondes features_texte and aplatir
- bash — Check panini_hub tests for annotation usage
- bash — Check other tests for affected behaviors
- bash — Inspect modele tests and porte script
- bash — Inspect boucle verification tests
- bash — Inspect panini_hub helpers and refusal definitions
- bash — Inspect boucle tests and A2 property tests
- bash — Inspect corpus doc corps and trace event keys
- bash — Inspect BoucleVerification init and stored qualifications
- … et 32 autres

**Synthèse produite :**

⏵ Compte rendu final A-10

- **A1** : `features_evenement`/`features_neutres` filtrent récursivement `label`/`classe`/`type`/`gold` (exception `type="document"` du corpus conservée pour `test_modele_interlingua`).
- **A2** : qualification scellée par `qualification_empreinte` (confiance, capacité, permissions, seuil, domaine, trace…) ; toute altération est refusée `QUALIFICATION_INVALIDE`/`PROPOSITION_MODIFIEE`.
- **A3** : `_normalise_ajouts` refuse rôle/valeur blanc ou non UTF-8 par `ANNOTATION_INVALIDE`, sans mutation du socle.
- **Tests/porte/temps** : 46 tests OK (16 propriétés, 856 cas, 541 refus, ≈0,48 s) ; `porte-interlingua.sh` verte (65 tests, 4,26 s).
- **Limites** : clés arbitraires/gold en texte libre non couverts, pas de test de concurrence A2, pas de normalisation Unicode/casse des rôles.
- **Fichiers** : les 3 modules, test des propriétés, rapport `.md` et `interlingua-audit.json` uniquement ; aucun commit, aucun autre rapport modifié.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/panini_hub.py` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-audit.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json` | 0 | 3 |

### Commandes exécutées (échantillon)

- **T1** Check branch, status, and audit anomalies
- **T1** Inspect target files size and test references
- **T1** Locate target functions in source files
- **T1** Locate A2 target code in boucle_verification
- **T1** Inspect sondes features_texte and aplatir
- **T1** Check panini_hub tests for annotation usage
- **T1** Check other tests for affected behaviors
- **T1** Inspect modele tests and porte script
- **T1** Inspect boucle verification tests
- **T1** Inspect panini_hub helpers and refusal definitions
- **T1** Inspect boucle tests and A2 property tests
- **T1** Inspect corpus doc corps and trace event keys
- **T1** Inspect BoucleVerification init and stored qualifications
- **T1** Inspect corpus keys and trace events
- **T1** Find uses of qualification nested form and fields
- **T1** Read helvers and fingerprint helpers in boucle_verification
- **T1** Find manual qualification dict construction in tests
- **T1** Find qualification construction in relevant files
- **T1** Inspect interlingua validation and panini annoter
- **T1** Read annoter and patcher functions
- **T1** Search annotations with empty string value
- **T1** Check MESURES consumers
- **T1** Run required interaction test suite
- **T1** Measure audit property test counters and timing
- **T1** Verify test method name and git status
- **T1** List test method names
- **T1** Fix test reference, run porte, verify git status

## 4. Mesures et résultats marquants

- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 2, in <module>   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", line 101, in corpus

