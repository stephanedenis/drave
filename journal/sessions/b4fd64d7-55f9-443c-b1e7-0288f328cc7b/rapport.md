# Session b4fd64d7 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `b4fd64d7-55f9-443c-b1e7-0288f328cc7b` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 18:32 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 10 |
| Appels d'outils | 12 |
| Fichiers touchés | 0 |
| Commandes | 12 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3d — corpus réel Interlingua** (≤15 min, écris directement). Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/corpus_reel_interlingua.py`, `tools/tests/interactions/test_corpus_reel_interlingua.py`, `reports/rapport-interlingua-corpus-reel.md`, `reports/interlingua-corpus-reel … [2903 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3d — corpus  … [3183 caractères tronqués]

*12 appels d'outils.* Actions notables :

- bash — Lister interactions, données et docs
- bash — Vérifier git, rapports et format udhr
- bash — Lire corpus_interlingua existant
- bash — Lister API formats, sondes, corpus
- bash — Voir rapport corpus existant
- bash — Lire structure document et sondes
- bash — Échantillonner les sources de corpus
- bash — Lire corpus jouet et fin module C3c
- bash — Échantillonner contenus réels
- bash — Estimer candidats par source bornée
- bash — Voir lignes 100-175 du corpus littéraire
- bash — Inspecter la porte et état git

**Synthèse produite :**

⏵ Repérage de la zone utile du corpus littéraire

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Lister interactions, données et docs
- **T1** Vérifier git, rapports et format udhr
- **T1** Lire corpus_interlingua existant
- **T1** Lister API formats, sondes, corpus
- **T1** Voir rapport corpus existant
- **T1** Lire structure document et sondes
- **T1** Échantillonner les sources de corpus
- **T1** Lire corpus jouet et fin module C3c
- **T1** Échantillonner contenus réels
- **T1** Estimer candidats par source bornée
- **T1** Voir lignes 100-175 du corpus littéraire
- **T1** Inspecter la porte et état git

## 4. Mesures et résultats marquants

- **T1** `2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples`
- **T1** `4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `2. **Actions** — 12 actions canoniques (`actions._actions_mesure`) × 3 surfaces`
- **T1** `4. **Ambiguïté/bruit contrôlé** — `corpus_semantique_bruite()` : 60 documents × 6 formats ×`
- **T1** `| Documents sémantiques | 60 × 6 formats × 3 seeds = 1080 surfaces |`
- **T1** `| Actions stratifiées | 84 exemples (28/28/28), 12 actions dans chaque split, 3 formats × 28, variantes base 36 / surface 36 / params 12 |`
- **T1** `| Bruit sémantique | 1080 variantes, gold conservé 100 %, distinctes 100 %, exactitude 1.0 (min 1.0) |`
- **T1** `- Ambiguïté : gold conservé (100 % sémantique, 72/72 actions), variantes distinctes des bases,`
- **T1** `Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats`
- **T1** `(`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `"""12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""`

