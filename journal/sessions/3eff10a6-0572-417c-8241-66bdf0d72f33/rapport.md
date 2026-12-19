# Session 3eff10a6 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3eff10a6-0572-417c-8241-66bdf0d72f33` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 23:35 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 27 |
| Appels d'outils | 34 |
| Fichiers touchés | 3 |
| Commandes | 11 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).  OBJECTIF (suite R21 table d'entités : `reports/rapport-r21-table-entites.md` — table oracle 30/30, 226,7 j  … [2628 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2908 caractères tronqués]

*34 appels d'outils.* Actions notables :

- bash — List R21 files and git status
- bash — Inspect r21_entites.py definitions
- read
- bash — Inspect r21_gist.py definitions
- bash — Read previous pre-registration style
- bash — Inspect generated document table and facts
- bash — Read remaining entity test style
- bash — Read CONSIGNE and QUESTION constants
- bash — Check date and existing R21 artefacts
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- … et 13 autres

**Synthèse produite :**

⏵ Rédaction du pré-enregistrement avant tout run GPU

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py` | 1 | 7 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites-bruitees/preregistrement.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List R21 files and git status
- **T1** Inspect r21_entites.py definitions
- **T1** Inspect r21_gist.py definitions
- **T1** Read previous pre-registration style
- **T1** Inspect generated document table and facts
- **T1** Read remaining entity test style
- **T1** Read CONSIGNE and QUESTION constants
- **T1** Check date and existing R21 artefacts
- **T1** Run CPU dry-run and inspect output
- **T1** Run new CPU unit tests
- **T1** Re-run tests and check timestamp

## 4. Mesures et résultats marquants

- **T1** `- **Contrôle négatif** : `closed_book` (question seule) et `wrong_table` (table d'un AUTRE document, donc sans le code cible) ; vérifié en `--unite` sur les 30 documents : le code cible est ABSENT des`
- **T1** `- **Critère de lecture** : résultat jugé actionable si `table` ≥ `gist` en réponses exactes ET ratio d'entrée `table/full2` très inférieur à 1, avec contrôles négatifs à ~0 % ; sinon, la table n'est p`

