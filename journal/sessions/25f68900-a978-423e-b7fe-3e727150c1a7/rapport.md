# Session 25f68900 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `25f68900-a978-423e-b7fe-3e727150c1a7` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 20:05 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 36 |
| Appels d'outils | 41 |
| Fichiers touchés | 4 |
| Commandes | 25 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : écris d'abord le script en ≤ 80 lignes par bloc, exécute tôt ; ne lis aucun fichier > 60 lignes d'un coup ; pas de gros JSON, pas de lecture de `tools/r31_jeux.py` en entier. CPU uniquement.  OBJECTIF (reprise strictement bornée d'une tâche échouée) : le baseline classique `tools/r31_baseli … [2776 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : écris d'abo … [3056 caractères tronqués]

*41 appels d'outils.* Actions notables :

- bash — Inspect baseline functions and JSONL counts
- bash — List relevant directories and git status
- read
- bash — Inspect first record schema per JSONL
- bash — Inspect sample records in detail
- bash — Summarize all JSONL splits and test records
- bash — Inspect negative control variants
- bash — Verify entry format and refuser examples
- bash — Inspect entree separators and gist embedding
- bash — Understand gist field vs bounded context sections
- bash — Check gist/section relation and control contexts
- bash — Check date, pytest, and test conventions
- bash — Check section ordering, gist equality, code collisions
- bash — Check distractor names and code prefixes for collisions
- … et 20 autres

**Synthèse produite :**

⏵ Rapport final de la variante difficile R31
1. Fait — baseline classique à 6/24 (0,25) sur le test difficile contre 24/24 sur le gabarit (repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6).
2. Fichiers — `tools/r31_jeux_difficiles.py`, `tools/tests/test_r31_jeux_difficiles.py`, `reports/rapport-r31-jeux-difficiles.md`, `reports/r31-jeux-difficiles.json`, `work/r31-jeux-difficiles/`.
3. Mesure — `python3 tools/r31_baseline.py --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --json reports/r31-jeux-difficiles.json --work work/r31-jeux-difficiles/baseline --date 2026-12-18` → exactitude 6/24, format 24/24 ; test `pytest` 3 passed (0,34 s).
4. Contrôle négatif — les 72 contrôles renvoient « inconnu » (0 code émis, 36/36 closed_book, 36/36 wrong_gist) ; échouent les 18 exemples non-refus (0/6 par tâche), le regex `maison X` ne trouvant plus la cible.
5. Ce qui pourrait le rendre faux — baisse due à l'extracteur de surface, antécédent « elle » inséré dans la section, phrase cible verbatim, `refuser` trivialement conservé à 6/6, distracteur peu ambigu, test limité à 6 documents.
6. Limites — aucun lecteur sémantique/LLM mesuré, pas de format de code varié sur la phrase cible, pas de contrôle humain, `criteres_ok=false` attendu (ablations à delta 0).
7. Prochaine action — mesurer un lecteur sémantique ou un baseline résolvant section/pronom dans le contexte, puis étendre les formats de code cibles.
8. Diff d'état — Variante difficile R31 créée (work/r31-jeux-difficiles/, pré-enregistrement, outil et test verts) : baseline classique 24/24 → 6/24 sur le test (0/18 hors refuser), contrôles 72/72 inconnu, 0 code émis. Aucun fichier source modifié, aucun commit. Prochaine action : mesurer un lecteur sémantique ou un baseline résolvant section/pronom.
9. Commit — aucun (aucun git add, aucun fichier existant modifié).
10. Blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-jeux-difficiles/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_difficiles.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_difficiles.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-difficiles.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Inspect baseline functions and JSONL counts
- **T1** List relevant directories and git status
- **T1** Inspect first record schema per JSONL
- **T1** Inspect sample records in detail
- **T1** Summarize all JSONL splits and test records
- **T1** Inspect negative control variants
- **T1** Verify entry format and refuser examples
- **T1** Inspect entree separators and gist embedding
- **T1** Understand gist field vs bounded context sections
- **T1** Check gist/section relation and control contexts
- **T1** Check date, pytest, and test conventions
- **T1** Check section ordering, gist equality, code collisions
- **T1** Check distractor names and code prefixes for collisions
- **T1** Inspect refuser records and their contexts
- **T1** Inspect raw context formatting around sections
- **T1** Create output directory
- **T1** Generate difficult datasets and inspect one record
- **T1** Run baseline on difficult datasets
- **T1** Audit invariants, duplicates, and partitions
- **T1** Re-run corrected invariant audit
- **T1** Inspect wrong_gist house occurrence
- **T1** Final invariant audit and samples
- **T1** Run lightweight test suite
- **T1** Verify deliverables and git cleanliness
- **T1** Remove only generated pyc files

## 4. Mesures et résultats marquants

- **T1** `...                                                                      [100%]`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : === test id doc000-repondre tache repondre split test doc doc000 controle None  question= 'Quel est le code du sceau de la maison Dorval ?'  instruction="Réponds à la question en une phrase courte, en
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 20, in <module> AssertionError: ('maison restante', 'doc000-neg-closed-book') [exit code: 1]
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 25, in <module> AssertionError: ('fuite wrong gist', 'doc000-neg-wrong-gist') [exit code: 1]

