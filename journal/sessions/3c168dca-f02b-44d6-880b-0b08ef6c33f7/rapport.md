# Session 3c168dca — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3c168dca-f02b-44d6-880b-0b08ef6c33f7` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 14:32 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 17 |
| Appels d'outils | 15 |
| Fichiers touchés | 1 |
| Commandes | 9 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A183 : créer UNIQUEMENT `tools/tests/interactions/test_concurrence_promotion_processus.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/console.py`/`commande … [2445 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A183 : créer UNIQUEMENT `tools/tests/inter … [2725 caractères tronqués]

*15 appels d'outils.* Actions notables :

- bash — Check branch, status, and test directory
- read
- bash — Locate sidecar and promotion code
- bash — Run concurrent promotion experiment in temp dirs
- bash — Run 30 concurrent trials with consistency checks
- bash — Test negative fait cases and routeur prep timing
- bash — Verify sequential promotion witness behavior
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence_promotion_processus.py`
- bash — Run the new concurrency unittest verbosely
- bash — Repeat test 15 times and check git status
- bash — Clean temp scripts and confirm file status
- send_message

**Synthèse produite :**

⏵ Résumé final de la mission A183

Fichier créé uniquement : `tools/tests/interactions/test_concurrence_promotion_processus.py` (aucun autre fichier modifié, aucun commit).

**Test vérifié**
`python3 -m unittest tools.tests.interactions.test_concurrence_promotion_processus -v`

**Sortie exacte**
```
test_deux_processus_promotion_concurrente (...test_deux_processus_promotion_concurrente) ... ok
test_negatif_fait_vide_concurrent_refus_sans_modification (...test_negatif_fait_vide_concurrent_refus_sans_modification) ... ok
test_sequentiel_deux_processus_deux_succes (...test_sequentiel_deux_processus_deux_succes) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.741s

OK
```
Temps : **0,741 s** (unittest), **0,93 s** réel via `/usr/bin/time` ; 15/15 répétitions vertes.

**Comportement observé**
- **Concurrence** : jamais 0 ok. Sur 30 essais complémentaires : 16 avec 2 `ok` mais seul `plimbluk` survit, 9 avec 2 `ok` mais seul `zorgon` survit (soit **25/30 pertes silencieuses**), 4 avec 2 `ok` et les deux tokens persistés, 1 avec 1 `ok` + 1 refus nommé `REENCODAGE_NON_VERIFIE`.
- **Cohérence** : dans tous les cas, sidecar valide, JSONL lisible (9 objets), versions sidecar/active/objets identiques, tous les objets décodables sous le dictionnaire actif final avec textes fidèles. Aucun `ERREUR_INTERNE`, aucune exception, aucune erreur de verrou, aucune corruption.
- **Témoin séquentiel** : 2/2 `ok`, sidecar valide avec `zorgon` et `plimbluk` (pas `vrakthar`).
- **Contrôle négatif concurrent** (`--fait '{}'`) : les deux processus retournent code 3, `refus`, `FAIT_INSUFFISANT` ; sidecar non créé, JSONL inchangé (octets + mtime), version inchangée.

**Risques/limites** : `_VERROU_SOCLE` est un verrou intra-processus (`threading.Lock`) ; la séquence promotion → réécriture JSONL → écriture sidecar n’est pas sérialisée entre processus. Les écritures atomiques évitent la corruption mais autorisent la **perte silencieuse** (2 `ok`, un seul token conservé) ou le refus `REENCODAGE_NON_VERIFIE`. **Aucun bug réel de corruption observé** ; le test échoue si sidecar/JSONL/version/décodage/textes deviennent incohérents.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence_promotion_processus.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check branch, status, and test directory
- **T1** Locate sidecar and promotion code
- **T1** Run concurrent promotion experiment in temp dirs
- **T1** Run 30 concurrent trials with consistency checks
- **T1** Test negative fait cases and routeur prep timing
- **T1** Verify sequential promotion witness behavior
- **T1** Run the new concurrency unittest verbosely
- **T1** Repeat test 15 times and check git status
- **T1** Clean temp scripts and confirm file status

