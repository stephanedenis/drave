# Session 4e819b1d — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4e819b1d-ba38-464c-88f1-eaf09242cee4` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 17:08 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 9 |
| Appels d'outils | 9 |
| Fichiers touchés | 0 |
| Commandes | 9 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C4 — baseline modèle natif sur l'interlingua**, **écris les fichiers d'abord, vite (≤15 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/modele_interlingua.py`, `tools/tests/interactions/test_modele_interlingua.py`, `reports/rapport-interlingu … [3667 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C4 — baseline … [3947 caractères tronqués]

*9 appels d'outils.* Actions notables :

- bash — Lister modules interactions et tailles
- bash — Extraire signatures principales des modules
- bash — Lire corpus_semantique et folds C3
- bash — Lire corpus_actions, traces et mesurer C3
- bash — Lire sondes, projection interlingua et MLP
- bash — Lire dictionnaire, Refus et API formats
- bash — Sonder données C3 et API interlingua
- bash — Sonder corpus n=60, actions, traces
- bash — Lire Refus et vérifier features invariantes

**Synthèse produite :**

⏵ Lecture rapide des signatures des modules C1/C3 et outils

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Lister modules interactions et tailles
- **T1** Extraire signatures principales des modules
- **T1** Lire corpus_semantique et folds C3
- **T1** Lire corpus_actions, traces et mesurer C3
- **T1** Lire sondes, projection interlingua et MLP
- **T1** Lire dictionnaire, Refus et API formats
- **T1** Sonder données C3 et API interlingua
- **T1** Sonder corpus n=60, actions, traces
- **T1** Lire Refus et vérifier features invariantes

## 4. Mesures et résultats marquants

- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `"""12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""`
- **T1** `print(f"  sémantique : {s['n_docs']} docs × 6 formats × {len(s['seeds'])} seeds"`
- **T1** `print(f"  actions : {ac['n_actions']} × 3 = {ac['n_surfaces']} exemples"`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 4, in <module>   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", line 101, in corpus

