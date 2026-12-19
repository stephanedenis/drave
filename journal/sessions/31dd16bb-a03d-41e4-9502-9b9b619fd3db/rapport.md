# Session 31dd16bb — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `31dd16bb-a03d-41e4-9502-9b9b619fd3db` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 19:32 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 6 |
| Appels d'outils | 6 |
| Fichiers touchés | 0 |
| Commandes | 6 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).  OBJECTIF (suite R21, next action n° 2 de `reports/rapport-r21-gist.md` § 8 : « La table d'entités : un gist … [2703 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2983 caractères tronqués]

*6 appels d'outils.* Actions notables :

- bash — Locate R21 files and line counts
- bash — List functions in r21_gist.py
- bash — Read head of r21_gist.py
- bash — Read middle of r21_gist.py
- bash — Read tail of r21_gist.py
- bash — Read tail of R21 report

**Synthèse produite :**

⏵ Inspection de r21_gist.py et du rapport R21 pour cadrer l'outil.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Locate R21 files and line counts
- **T1** List functions in r21_gist.py
- **T1** Read head of r21_gist.py
- **T1** Read middle of r21_gist.py
- **T1** Read tail of r21_gist.py
- **T1** Read tail of R21 report

## 4. Mesures et résultats marquants

- **T1** `ou après → une autre entité) retrouve **30/30** la bonne phrase et rend **93,3 %** à **118 jetons**,`
- **T1** `sans savoir où est le fait. Le gist oracle (93,3 %, citation 90 %) fait un peu mieux ; le filtre, lui,`
- **T1** `- **Closed-book** : **0 % de bonnes réponses, 100 % de refus** (« inconnu ») — sans le texte, le`
- **T1** `- **Wrong-gist** : **0 % de bonnes réponses et 96,7 % de codes inventés** — le modèle répond avec le`
- **T1** `- **Citation** : **90,0 %** dans le gist, **10,0 %** dans le document entier (fait en § 2), **66,7 %**`
- **T1** `- **Coût** : `gist` ≈ **12,2 %** des jetons de `full2` — la comparaison est à budget, pas seulement à`

