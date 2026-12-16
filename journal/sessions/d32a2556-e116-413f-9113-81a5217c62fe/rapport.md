# Session d32a2556 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `d32a2556-e116-413f-9113-81a5217c62fe` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 13:18 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 15 |
| Appels d'outils | 25 |
| Fichiers touchés | 1 |
| Commandes | 8 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A29 : créer UNIQUEMENT `tools/interfaces/mesure_concurrence.py`, `tools/tests/interactions/test_concurrence.py`, `reports/rapport-i10d-concurrence.md`, `reports/i10d-concurrence.json` (unittest stdlib, français, déterministe, <20 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/ … [2431 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A29 : créer UNIQUEMENT `tools/inter … [2711 caractères tronqués]

*25 appels d'outils.* Actions notables :

- bash — Lister les fichiers pertinents et l'état git
- glob
- read
- bash — Repérer rapports et références A29/i10d
- bash — Vérifier le fonctionnement du banc perf existant
- bash — Chercher références I10d et intégration portes
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py`
- bash — Exécuter la porte du banc de concurrence
- bash — Vérifier la forme de la réponse maths.calculer
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py`
- bash — Exécuter trois fois la porte pour observer la stabilité
- bash — Tester l'effet de la barrière et du backlog sur les latences

**Synthèse produite :**

⏵ Diagnostic du pic ~1 s (file d'écoute HTTP vs barrière de départ).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py` | 1 | 3 |

### Commandes exécutées (échantillon)

- **T1** Lister les fichiers pertinents et l'état git
- **T1** Repérer rapports et références A29/i10d
- **T1** Vérifier le fonctionnement du banc perf existant
- **T1** Chercher références I10d et intégration portes
- **T1** Exécuter la porte du banc de concurrence
- **T1** Vérifier la forme de la réponse maths.calculer
- **T1** Exécuter trois fois la porte pour observer la stabilité
- **T1** Tester l'effet de la barrière et du backlog sur les latences

## 4. Mesures et résultats marquants

- **T1** `mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50`
- **T1** `sante              : min 0.005 · moy 0.006 · p50 0.005 · p95 0.007 · max 0.013 ms (n=50)`
- **T1** `format.lire        : min 0.08 · moy 0.083 · p50 0.081 · p95 0.095 · max 0.099 ms (n=50)`
- **T1** `action.interpreter : min 0.095 · moy 0.1 · p50 0.097 · p95 0.108 · max 0.153 ms (n=50)`
- **T1** `maths.calculer     : min 0.056 · moy 0.059 · p50 0.058 · p95 0.064 · max 0.072 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.385 · moy 0.394 · p50 0.391 · p95 0.411 · max 0.459 ms (n=50)`
- **T1** `promotion.detecter : min 0.494 · moy 0.511 · p50 0.505 · p95 0.562 · max 0.654 ms (n=50)`
- **T1** `session.creer      : min 0.018 · moy 0.029 · p50 0.022 · p95 0.034 · max 0.343 ms (n=50)`
- **T1** `http get_sante     : min 0.99 · moy 1.326 · p50 1.345 · p95 1.617 · max 1.729 ms (n=30) · débit 754.116 req/s`
- **T1** `http post_commande : min 0.936 · moy 1.273 · p50 1.243 · p95 1.648 · max 1.742 ms (n=20) · débit 785.345 req/s`
- **T1** `contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.004 ms (n=50)`
- **T1** `mesure concurrence : charge 160/160 (136.005 req/s, p50 8.11 · p95 11.497 · max 1037.53 ms (min 1.537, moy 20.519, n=160))`
- **T1** `sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (414.67 créations/s, p50 16.226 · p95 26.255 · max 26.989 ms (min 5.871, moy 17.198, n=40))`
- **T1** `contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 6.261 · p95 8.129 · max 1049.572 ms (min 1.476, moy 31.853, n=40)`
- **T1** `mesure concurrence : charge 160/160 (145.499 req/s, p50 6.413 · p95 11.107 · max 1029.01 ms (min 1.264, moy 18.816, n=160))`
- **T1** `sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (273.405 créations/s, p50 27.093 · p95 33.811 · max 34.907 ms (min 6.969, moy 26.068, n=40))`
- **T1** `contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 6.254 · p95 8.634 · max 1034.644 ms (min 1.677, moy 31.659, n=40)`
- **T1** `mesure concurrence : charge 160/160 (136.687 req/s, p50 7.872 · p95 11.416 · max 1035.553 ms (min 1.443, moy 20.158, n=160))`
- **T1** `sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (273.851 créations/s, p50 26.427 · p95 33.883 · max 35.091 ms (min 6.274, moy 26.169, n=40))`
- **T1** `contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 8.495 · p95 12.445 · max 1043.696 ms (min 1.72, moy 34.577, n=40)`
- **T1** `mesure concurrence : charge 160/160 (146.465 req/s, p50 8.172 · p95 12.242 · max 1032.208 ms (min 1.339, moy 20.25, n=160))`
- **T1** `sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (283.431 créations/s, p50 27.437 · p95 36.608 · max 40.023 ms (min 5.634, moy 25.353, n=40))`
- **T1** `contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 7.004 · p95 8.426 · max 1011.743 ms (min 1.723, moy 31.496, n=40)`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : mesure concurrence : charge 160/160 (136.005 req/s, p50 8.11 · p95 11.497 · max 1037.53 ms (min 1.537, moy 20.519, n=160))   sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (414.67 créat

