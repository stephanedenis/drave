# Session 8f80e04b — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `8f80e04b-ea43-4d2b-9577-975d498fa930` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 17:08 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 16 |
| Appels d'outils | 18 |
| Fichiers touchés | 1 |
| Commandes | 15 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C2 — contrats de modules surface/action/interaction**, **écris les fichiers d'abord, vite (≤15 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/contrats_modules.py`, `tools/tests/interactions/test_contrats_modules.py`, `reports/rapport-interli … [3221 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C2 — contrats … [3501 caractères tronqués]

*18 appels d'outils.* Actions notables :

- bash — List signatures of existing interaction modules
- bash — List directories and current branch
- bash — Read formats registre and API
- bash — Read actions API
- bash — Read interlingua/corpus/Session APIs
- bash — Read interlingua object creation and corpus APIs
- bash — Read rejouer, commun, capacites
- bash — List tests and recent commits
- bash — Test roundtrips and interlingua object
- bash — Test 15-doc corpus roundtrips and interlingua
- bash — Read interaction constants
- bash — Read formats document schema and registry file
- bash — Check negative refusal codes for parameters
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py`
- … et 4 autres

**Synthèse produite :**

⏵ Recherche d'une surface altérée refusée

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py` | 1 | 2 |

### Commandes exécutées (échantillon)

- **T1** List signatures of existing interaction modules
- **T1** List directories and current branch
- **T1** Read formats registre and API
- **T1** Read actions API
- **T1** Read interlingua/corpus/Session APIs
- **T1** Read interlingua object creation and corpus APIs
- **T1** Read rejouer, commun, capacites
- **T1** List tests and recent commits
- **T1** Test roundtrips and interlingua object
- **T1** Test 15-doc corpus roundtrips and interlingua
- **T1** Read interaction constants
- **T1** Read formats document schema and registry file
- **T1** Check negative refusal codes for parameters
- **T1** Run conformite and print results
- **T1** Find an altered surface refusal example

## 4. Mesures et résultats marquants

- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `"""12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""`
- **T1** `0f1901379 Interlingua C3 — corpus/gold : 60 docs × 6 formats × 3 seeds (1080 surfaces), 5 folds disjoints fuite=0, chutes négatives 1,0/0,807/0,667 ; 12 actions×3 surfaces, 30 traces rejouables ; 7 te`
- **T1** `f1cafd08e A6.2 — flux HC V4.1 compté (1 638 400 val/jeton, 838,86 Mo/passe 128, borne haute 3,36 Go ; 7 tests, dérivé sans trace moteur) ; docs/roadmap/fiche ; 577 tests + finitions I12`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : def _construire(type_semantique: Any, corps: Any, annotations: Any,                 provenance: Any, dictionnaire: Any, version: Any) -> dict:     dico = _valide_dictionnaire(         dictionnaire if 

