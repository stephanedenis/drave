# Session f1939b93 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f1939b93-5b65-442c-b542-afcc119486a7` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 08:49 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 26 |
| Appels d'outils | 31 |
| Fichiers touchés | 1 |
| Commandes | 19 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **15 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-entites-seed2.json` par script python ciblé (pas en entier). CPU uniquement.  OBJECTIF : écrire la fiche de résultat **R21 table d'entités, graine 20261204 (2e graine)** depuis `reports/r21-entites-seed2.json`  … [1867 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **15 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2147 caractères tronqués]

*31 appels d'outils.* Actions notables :

- bash — List source files and line counts
- read
- bash — Inspect JSON top-level metadata
- bash — Print JSON resume block
- bash — Inspect JSON details structure
- bash — Recompute all arm metrics from details
- bash — List failures in table, table_plus_derniere, gist
- bash — Inspect full2, closed_book, wrong_table details
- bash — Compare seed1 and seed2 JSONs
- bash — Check dispositif and key doc outputs across seeds
- bash — Verify table outputs, full2 cap, wrong_table pattern
- grep
- bash — List work directories for run artifacts
- bash — Find R21 seed2 launcher script
- … et 12 autres

**Synthèse produite :**

⏵ Fiche seed2 rédigée et vérifiée ; rapport final

1. **Fait** — `table` 30/30 (100 % citation, 0 inventé, 0 refus, **227,0 j** — et non 226,7 j, valeur graine 1) ; `table_plus_derniere` 90 % ; `gist` 93,3 % (citation 86,7 %, refus 3,3 %) ; `full2` 6,7 % (93,3 % inventé) ; `closed_book` 0 % (100 % refus) ; `wrong_table` 0 % (100 % inventé) ; `table` 30/30 stable entre graines.
2. **Fichiers** — créé `reports/rapport-r21-table-entites-seed2.md` (79 lignes) ; référencés sans modification `work/nuit-1218/prereg-r21-table-seed2.md`, `reports/rapport-r21-table-entites.md`, `reports/r21-entites-seed2.json`.
3. **Mesure** — vérification CPU : `python3 -c` ciblé sur `details` du JSON → `table 30 30 0 0 227.0`, `table_plus_derniere 27 30 0 0 601.7`, `gist 28 26 0 1 587.1`, `full2 2 2 28 0 4823.6`, `closed_book 0 0 0 30 100.0`, `wrong_table 0 0 30 0 227.0` ; identique au `resume` et au log.
4. **Contrôle négatif** — `closed_book` échoue 30/30 (100 % refus « (inconnu) (section 4) ») ; `wrong_table` échoue 30/30 (100 % codes de la table fournie, aucun code cible).
5. **Ce qui pourrait le rendre faux** — documents synthétiques, table oracle extractive, n = 30, un modèle 3B, une question, deux graines, codes saillants, troncature `full2` (3/30 à 6 144), fragilité casse/format (`doc19` « sc-188 »), jetons de sortie absents, écart 227,0 vs 226,7.
6. **Limites** — non testé : autre modèle/température, corpus réel, table bruitée/incomplète/automatique, autre position du fait, significativité, jetons de sortie et temps.
7. **Prochaine action** — porter en `en-cours`/récit à la clôture par l'agent principal, puis tester la table hors oracle ou un autre modèle/troisième graine.
8. **Diff d'état** — `R2.1 table d'entités, 2e graine (20261204) : table 30/30 stable (100 % citation, 227,0 j), gist 93,3 %, full2 6,7 % (93,3 % inventé), closed_book 0 % (100 % refus), wrong_table 0 % (100 % inventé) ; 227,0 j et non 226,7 j ; fiche reports/rapport-r21-table-entites-seed2.md, sans commit.`
9. **Commit** — aucun (aucun `git add`, aucun fichier existant modifié).
10. **Blocage** — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md` | 1 | 3 |

### Commandes exécutées (échantillon)

- **T1** List source files and line counts
- **T1** Inspect JSON top-level metadata
- **T1** Print JSON resume block
- **T1** Inspect JSON details structure
- **T1** Recompute all arm metrics from details
- **T1** List failures in table, table_plus_derniere, gist
- **T1** Inspect full2, closed_book, wrong_table details
- **T1** Compare seed1 and seed2 JSONs
- **T1** Check dispositif and key doc outputs across seeds
- **T1** Verify table outputs, full2 cap, wrong_table pattern
- **T1** List work directories for run artifacts
- **T1** Find R21 seed2 launcher script
- **T1** Final compact JSON verification
- **T1** Inspect seed2 log header and r21 dir
- **T1** Run reproducible verification command and compute ratios
- **T1** Compare truncation and gist failure ids across seeds
- **T1** Verify new report length, header, and git status
- **T1** Show numbered lines for compaction
- **T1** Verify final report under 80 lines and status

## 4. Mesures et résultats marquants

- **T1** `-rwx--x--x. 1 stephane stephane  242 19 déc 00:23 lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]`
- **T1** `Loading weights:   6%|▋         | 28/434 [00:00<00:01, 253.13it/s]`
- **T1** `Loading weights:  15%|█▍        | 64/434 [00:00<00:01, 292.27it/s]`
- **T1** `Loading weights:  23%|██▎       | 100/434 [00:00<00:01, 317.31it/s]`
- **T1** `Loading weights:  31%|███▏      | 136/434 [00:00<00:00, 324.24it/s]`
- **T1** `Loading weights:  39%|███▉      | 171/434 [00:00<00:00, 320.65it/s]`
- **T1** `Loading weights:  47%|████▋     | 206/434 [00:00<00:00, 319.50it/s]`
- **T1** `Loading weights:  56%|█████▌    | 243/434 [00:00<00:00, 322.24it/s]`
- **T1** `Loading weights:  64%|██████▍   | 279/434 [00:00<00:00, 332.89it/s]`
- **T1** `Loading weights:  72%|███████▏  | 313/434 [00:00<00:00, 321.80it/s]`
- **T1** `Loading weights:  80%|████████  | 349/434 [00:01<00:00, 315.22it/s]`
- **T1** `Loading weights:  89%|████████▉ | 386/434 [00:01<00:00, 325.13it/s]`
- **T1** `Loading weights:  97%|█████████▋| 419/434 [00:01<00:00, 324.42it/s]`
- **T1** `Loading weights: 100%|██████████| 434/434 [00:01<00:00, 321.81it/s]`
- **T1** `- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **227,0 jetons d'entrée en moyenne** (exact 227,03 ; plage 226–230) ; contr`
- **T1** `- **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_entites.py --mesure --documents 30 --sections 12 --graine 20261204 --json reports/r21-entites-seed2.json` (défauts `--jetons 64 --`
- **T1** `- **Contrôle négatif** : `closed_book` 0/30 correct, **100 % refus** (30/30 « (inconnu) (section 4) »), 0 % code inventé ; `wrong_table` 0/30 correct, **100 % codes inventés** (30/30 reprennent un cod`
- **T1** `- **Critère de lecture pré-enregistré** : descriptif ; tableau par bras graine1/graine2, contrôles `closed_book` 100 % refus et `wrong_table` 0 % correct / 100 % inventé attendus ; nommer tout écart →`
- **T1** `39	- **`table_plus_derniere`** : même taux 27/30 et 100 % citation juste, mais un échec échange : `doc10` échoue en graine 1 (« section 2 (section N) ») et réussit en graine 2 (« PB-154 (section 2) »)`
- **T1** `41	- **`full2`** : 4/30 → 2/30 correct (6,7 %), inventé 26/30 → 28/30 (93,3 %) ; documents corrects disjoints (graine 1 `doc09`, `doc14`, `doc19`, `doc28` ; graine 2 `doc06`, `doc16`) ; 3/30 au plafon`
- **T1** `42	- **Ratios graine 2** : `table/full2` = 0,047 (4,7 %), `gist/full2` = 0,122, `table/gist` = 0,387 (2,59× moins de jetons), `table_plus_derniere/gist` = 1,025.`

