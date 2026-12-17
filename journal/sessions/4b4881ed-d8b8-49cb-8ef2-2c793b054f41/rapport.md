# Session 4b4881ed — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4b4881ed-d8b8-49cb-8ef2-2c793b054f41` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 18:04 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 41 |
| Appels d'outils | 49 |
| Fichiers touchés | 3 |
| Commandes | 31 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C4c — enrichir la baseline modèle natif Interlingua** (≤15 min, écris directement). Tu peux modifier UNIQUEMENT : `tools/interactions/modele_interlingua.py`, `tools/tests/interactions/test_modele_interlingua.py`, `reports/rapport-interlingua-modele-natif.md`, `reports/interlingua-modele-natif … [2885 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C4c — enrichi … [3165 caractères tronqués]

*49 appels d'outils.* Actions notables :

- bash — Vérifier branche et fichiers cibles
- read
- bash — Repérer signatures corpus et porte
- bash — Lire rapport courant
- bash — Localiser usages des APIs C3c
- bash — Lire bruit sémantique et actions stratifiées
- bash — Lire actions bruitées et traces
- bash — Lire tests C3c pour formats attendus
- bash — Lire constantes et helpers corpus
- bash — Lire API actions et sondes
- bash — Inspecter données stratifiées et traces
- bash — Prototyper chiffres des trois blocs
- bash — Comprendre les 12 actions et labels
- bash — Tester cibles action 9/12 classes
- … et 32 autres

**Synthèse produite :**

⏵ Compte rendu C4c final
- Sans commit ; 4 fichiers modifiés : `tools/interactions/modele_interlingua.py`, `tools/tests/interactions/test_modele_interlingua.py`, `reports/rapport-interlingua-modele-natif.md`, `reports/interlingua-modele-natif.json`.
- API : existant conservé + `features_action_neutres`, `InterpreteurAction(cible="action")`, `predire_famille`, `evaluer_encodeur_bruite`, `evaluer_interpreteur_stratifie`, `acte_final`, `mesurer`/CLI `--mesure` enrichis (version 1).
- A/B : encodeur propre 1,0 → bruité 1,0 (chute 0,0, NB 1,0) ; stratifié capacité 1,0 vs classique 1,0, action sémantique 0,7857 vs 1,0, action 12 classes 0,6071 (ancien split 0,0) ; politique 60 traces famille 0,65 vs NB 0,7 vs majoritaire 0,2, acte final 0,7 vs 0,55/0,6 ; décodeur 360/360.
- Contrôles : fuite=0, gold bruité conservé, permutées chutent, labels absents des features (A1), `PORT_NON_ENTRAINE`/`HORS_DOMAINE`/abstention/action inconnue, JSON strict sans NaN.
- Tests/porte/temps : 12 tests (8 existants + 4 nouveaux) en 5,25 s ; porte verte 79 tests en 9,78 s ; mesure 3 seeds 5,7 s.
- Limites : `torch` absent (softmax linéaire), corpus synthétique, décodeur symbolique, 12 actions=9 labels sémantiques, 5 familles≠6 actes, pas de B13/T15/DRVM ni gold humain.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py` | 0 | 8 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md` | 2 | 1 |

### Commandes exécutées (échantillon)

- **T1** Vérifier branche et fichiers cibles
- **T1** Repérer signatures corpus et porte
- **T1** Lire rapport courant
- **T1** Localiser usages des APIs C3c
- **T1** Lire bruit sémantique et actions stratifiées
- **T1** Lire actions bruitées et traces
- **T1** Lire tests C3c pour formats attendus
- **T1** Lire constantes et helpers corpus
- **T1** Lire API actions et sondes
- **T1** Inspecter données stratifiées et traces
- **T1** Prototyper chiffres des trois blocs
- **T1** Comprendre les 12 actions et labels
- **T1** Tester cibles action 9/12 classes
- **T1** Voir surfaces et tokens d'actions
- **T1** Comparer features filtrées et valeurs
- **T1** Prototyper politique famille et acte final
- **T1** Afficher politique courante
- **T1** Voir début evaluer_politique
- **T1** Exécuter mesure enrichie et inspecter
- **T1** Identifier le contrôle labels absents en échec
- **T1** Relire features_evenement
- **T1** Revérifier mesure 3 seeds
- **T1** Exécuter les tests du modèle Interlingua
- **T1** Produire JSON et extraire chiffres rapport
- **T1** Lancer la porte Interlingua
- **T1** Contrôler features, JSON et statut git
- **T1** Vérifier tokens interdits et JSON final
- **T1** Trouver origine du token capacite
- **T1** Trouver chemin exact du token capacité
- **T1** Filtrer tokens métadonnées candidats et revérifier
- **T1** Régénérer JSON, tests, porte et statut

## 4. Mesures et résultats marquants

- **T1** `| Décodeur (60 docs × 6 formats) | fidélité | symbolique 360/360 = 1,0 | aucune prétention neuronale | — |`
- **T1** `| Interpréteur actions (12×3, train 24 / test 6, 2 seeds) | test | `actions.interpreter` 1,0 | 0,0 (6/6 refus HORS_DOMAINE) | −1,0 |`
- **T1** `tools/interactions/corpus_interlingua.py:18:4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T1** `2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples`
- **T1** `4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `"corpus": "C3 corpus_interlingua (corpus_semantique n=60 × 6 formats, "`
- **T1** `"corpus_actions 12×3, traces_interaction n=30)",`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : M journal/README.md  M journal/sessions/4b4881ed-d8b8-49cb-8ef2-2c793b054f41/digest.md  M journal/sessions/4b4881ed-d8b8-49cb-8ef2-2c793b054f41/rapport.md  M journal/sessions/MANIFEST.md  M journal/se

