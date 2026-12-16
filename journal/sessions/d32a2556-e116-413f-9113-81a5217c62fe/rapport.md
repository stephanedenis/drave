# Session d32a2556 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `d32a2556-e116-413f-9113-81a5217c62fe` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 13:18 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 30 |
| Appels d'outils | 44 |
| Fichiers touchés | 3 |
| Commandes | 16 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A29 : créer UNIQUEMENT `tools/interfaces/mesure_concurrence.py`, `tools/tests/interactions/test_concurrence.py`, `reports/rapport-i10d-concurrence.md`, `reports/i10d-concurrence.json` (unittest stdlib, français, déterministe, <20 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/ … [2431 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A29 : créer UNIQUEMENT `tools/inter … [2711 caractères tronqués]

*44 appels d'outils.* Actions notables :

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
- … et 18 autres

**Synthèse produite :**

⏵ Mission A29 terminée, résultat transmis à l'agent parent.

Mission A29 terminée : seuls les 4 fichiers demandés ont été créés, aucun autre fichier modifié, aucun commit.

\## Fichiers créés

- [`tools/interfaces/mesure_concurrence.py`](tools/interfaces/mesure_concurrence.py) — banc de concurrence HTTP et CLI `--porte` / `--mesure`
- [`tools/tests/interactions/test_concurrence.py`](tools/tests/interactions/test_concurrence.py) — 11 tests unittest robustes (~2,5 s)
- [`reports/rapport-i10d-concurrence.md`](reports/rapport-i10d-concurrence.md) — rapport complet
- [`reports/i10d-concurrence.json`](reports/i10d-concurrence.json) — mesure brute (chiffres identiques au rapport)

\## Chiffres (JSON final)

| Lot (8 threads, serveur éphémère `127.0.0.1:0`) | Résultat | Durée | Débit | p50 / p95 / max |
|---|---|---:|---:|---:|
| Charge : 20 × `POST /api/v1/commande` `maths.calculer` (x=4) → 160 | **160/160** `ok`, HTTP `[200]`, 0 exception | 1,178789 s | **135,733 req/s** | 7,971 / 14,231 / 1044,435 ms |
| Sessions : 5 × `session.creer` → 40 (`max_sessions=128`, JSON temporaire) | **40/40** HTTP 200, **40 ids uniques**, persistance + reprise HTTP **40/40** | 1,086603 s | **36,812 créations/s** | 20,055 / 26,507 / 1066,003 ms |
| Contrôle négatif : 5 × `commande.inconnue` → 40 | **40/40** HTTP 400 `COMMANDE_INCONNUE`, enveloppes 40/40, **succès 0/40** (pas 160/160) | 1,074412 s | 37,23 req/s | 6,875 / 10,5 / 1063,758 ms |

- Min/moyenne charge : 1,617 / 20,505 ms ; min/moyenne sessions : 3,843 / 44,449 ms ; min/moyenne contrôle négatif : 1,552 / 32,98 ms.
- Bilan : **HTTP 200 200/200** (160 charge + 40 sessions), 40 ids uniques, 40/40 refus, **2 serveurs arrêtés proprement** (thread arrêté, socket fermé).
- Le **pic max ~1 s** est cohérent avec la file d'écoute par défaut du `ThreadingHTTPServer` (`request_queue_size=5`) quand 8 threads ouvrent simultanément des connexions neuves (retransmission TCP ~1 s) ; il affecte durée/débit/max, pas p50/p95. Expliqué dans le rapport.

\## Sorties exactes

**1) `python3 -m tools.interfaces.mesure_concurrence --porte`**
```text
  mesure concurrence : charge 160/160 (141.01 req/s, p50 5.787 · p95 9.055 · max 1064.335 ms (min 2.312, moy 18.883, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (312.396 créations/s, p50 26.817 · p95 32.981 · max 34.943 ms (min 4.409, moy 23.401, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 5.891 · p95 8.176 · max
… [2086 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py` | 1 | 8 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10d-concurrence.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister les fichiers pertinents et l'état git
- **T1** Repérer rapports et références A29/i10d
- **T1** Vérifier le fonctionnement du banc perf existant
- **T1** Chercher références I10d et intégration portes
- **T1** Exécuter la porte du banc de concurrence
- **T1** Vérifier la forme de la réponse maths.calculer
- **T1** Exécuter trois fois la porte pour observer la stabilité
- **T1** Tester l'effet de la barrière et du backlog sur les latences
- **T1** Exécuter les tests unittest de concurrence
- **T1** Exécuter la porte de concurrence
- **T1** Exécuter la porte de concurrence finale
- **T1** Exécuter les tests unittest de concurrence finaux
- **T1** Générer la mesure JSON finale de concurrence
- **T1** Relever date, état git et taille du JSON
- **T1** Vérifier la correspondance chiffres rapport/JSON
- **T1** Confirmer que tous les chiffres du JSON figurent au rapport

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
- **T1** `mesure concurrence : charge 160/160 (135.169 req/s, p50 8.425 · p95 11.552 · max 1045.11 ms (min 1.462, moy 20.537, n=160))`
- **T1** `sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (275.866 créations/s, p50 26.284 · p95 34.966 · max 36.618 ms (min 9.676, moy 25.751, n=40))`
- **T1** `contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 10.503 · p95 15.064 · max 1055.672 ms (min 1.538, moy 35.724, n=40)`
- **T1** `mesure concurrence : charge 160/160 (141.01 req/s, p50 5.787 · p95 9.055 · max 1064.335 ms (min 2.312, moy 18.883, n=160))`
- **T1** `sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (312.396 créations/s, p50 26.817 · p95 32.981 · max 34.943 ms (min 4.409, moy 23.401, n=40))`
- **T1** `contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 5.891 · p95 8.176 · max 1011.124 ms (min 1.594, moy 30.872, n=40)`
- **T1** `mesure concurrence : charge 160/160 (135.733 req/s, p50 7.971 · p95 14.231 · max 1044.435 ms (min 1.617, moy 20.505, n=160))`
- **T1** `sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (36.812 créations/s, p50 20.055 · p95 26.507 · max 1066.003 ms (min 3.843, moy 44.449, n=40))`
- **T1** `contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 6.875 · p95 10.5 · max 1063.758 ms (min 1.552, moy 32.98, n=40)`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : mesure concurrence : charge 160/160 (136.005 req/s, p50 8.11 · p95 11.497 · max 1037.53 ms (min 1.537, moy 20.519, n=160))   sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (414.67 créat

