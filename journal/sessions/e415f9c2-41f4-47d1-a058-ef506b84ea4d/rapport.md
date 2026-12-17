# Session e415f9c2 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `e415f9c2-41f4-47d1-a058-ef506b84ea4d` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 16:53 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 21 |
| Appels d'outils | 25 |
| Fichiers touchés | 3 |
| Commandes | 17 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3b — corpus/gold interlingua** : écris DIRECTEMENT et vite (≤15 min, pas de longue exploration), tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/corpus_interlingua.py`, `tools/tests/interactions/test_corpus_interlingua.py`, `reports/rapport-interlingua-corpus.md`, `reports/in … [2638 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3b — corpus/ … [2918 caractères tronqués]

*25 appels d'outils.* Actions notables :

- bash — Lister tailles et tests interactions
- read
- bash — Lister définitions actions/interaction/sondes
- bash — Voir tests et reports existants
- bash — Lire capacités, paramètres, actions mesure
- bash — Lire Session, evenement, rejouer
- bash — Lire test corpus existant
- bash — Lire règles demande/choix/confirmation et capacités
- bash — Voir sortie de sonde
- bash — Vérifier FORMATS_ACTION et en-tête actions
- bash — Vérifier retour interpreter et commun
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py`
- bash — Exécuter la mesure du module
- bash — Inspecter contrôles sémantiques par seed
- … et 9 autres

**Synthèse produite :**

⏵ Compte rendu C3b au parent

C3b livré sans commit ni modification existante. API : `corpus_semantique(n=60, seed=0)`, `corpus_actions()`, `traces_interaction(n=30)`, `mesurer(seeds=(0,1,2))`, CLI `--mesure`. Chiffres : 1080 surfaces (60 docs × 6 formats × 3 seeds), 5 folds disjoints, fuite=0, classe=1.0 ; chutes permutées 1.0, corpus 0.8074, unigramme 0.6667 ; actions 12×3=36 (split 8/2/2, négatifs 9/9) ; 30 traces rejouables (48 événements) ; 0.71 s. Tests : 7 OK en 0.75 s. Limites : corpus synthétique/jouet, T15/B13 absents, gold actions dérivé mécaniquement, seuil NEG_MAX=0.60. Fichiers : `tools/interactions/corpus_interlingua.py`, `tools/tests/interactions/test_corpus_interlingua.py`, `reports/rapport-interlingua-corpus.md`, `reports/interlingua-corpus.json`.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interlingua.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-corpus.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister tailles et tests interactions
- **T1** Lister définitions actions/interaction/sondes
- **T1** Voir tests et reports existants
- **T1** Lire capacités, paramètres, actions mesure
- **T1** Lire Session, evenement, rejouer
- **T1** Lire test corpus existant
- **T1** Lire règles demande/choix/confirmation et capacités
- **T1** Voir sortie de sonde
- **T1** Vérifier FORMATS_ACTION et en-tête actions
- **T1** Vérifier retour interpreter et commun
- **T1** Exécuter la mesure du module
- **T1** Inspecter contrôles sémantiques par seed
- **T1** Voir exactitudes corpus permuté par fold
- **T1** Relancer la mesure
- **T1** Extraire chiffres pour le rapport
- **T1** Lancer les tests du module
- **T1** Vérifier les fichiers livrés et l'état git

## 4. Mesures et résultats marquants

- **T1** `sémantique : 60 docs × 6 formats × 3 seeds = 1080 surfaces · fuite 0 · classe min 1.0`
- **T1** `actions : 12 × 3 = 36 exemples · splits [8, 2, 2] · négatifs 9/9`

