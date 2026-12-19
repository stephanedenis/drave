# Session 4f912c89 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4f912c89-08ed-45b8-8b50-239184a03616` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 21:12 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 21 |
| Appels d'outils | 27 |
| Fichiers touchés | 1 |
| Commandes | 21 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-concurrents.json` par script python ciblé (pas en entier). CPU uniquement.  OBJECTIF : compléter `reports/rapport-r21-concurrents.md` (actuellement fiche pré-enregistrement/préparation ; créée par  … [2009 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2289 caractères tronqués]

*27 appels d'outils.* Actions notables :

- bash — Check sizes of target files and JSON
- read
- bash — Inspect JSON top-level structure
- bash — Print dispositif and resume from JSON
- bash — Inspect details structure per arm
- bash — Compute counts, factor, jetons, errors
- bash — Inspect doc27 and adjacent outputs
- bash — Locate notation function definitions
- bash — Compare correct doc IDs across arms
- bash — Check truncation and citation mismatches
- bash — Verify resume consistency with details
- bash — Citation distribution per arm
- bash — Locate doc construction field names
- bash — Read top of r21_concurrents.py
- … et 10 autres

**Synthèse produite :**

⏵ Fiche R2.1 concurrents complétée et transmise au parent
1. fait — réponse exacte : `adjacent` 16/30 (53,3 %), `separes_d3` 7/30 (23,3 %), `separes_d6` 3/30 (10,0 %), `separes_d10` 4/30 (13,3 %), `gist` 28/30 (93,3 %) ; ratios vs adjacent 0,438 / 0,188 / 0,250 (baisse, contrairement à l'attendu pré-enregistré ; pas de gradient d6→d10 : 3 vs 4/30) ; 0 refus dans les bras de contenu.
2. fichiers — modifié uniquement `reports/rapport-r21-concurrents.md` ; source `reports/r21-concurrents.json` (non modifié) ; pré-enregistrement référencé `work/r21-concurrents/preregistrement.md` (non modifié).
3. mesure — `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure --documents 30 --sections 12 --json reports/r21-concurrents.json` → JSON daté 2026-12-18, 7 bras × 30 docs ; `closed_book` 0/30 correct et 30/30 refus ; `wrong_gist` 0/30 correct, 0/30 citation juste, 29/30 code inventé, 1 refus ; `gist` 28/30 correct, 27/30 citation juste, 1 refus (doc27) ; jetons moyens contenu 4 823,4/4 823,4/4 823,4/4 823,3, gist/wrong_gist 587,0, closed_book 100,0 ; 3 docs à 6144 jetons (doc07, doc25, doc26).
4. contrôle négatif — échouent comme attendu : `closed_book` refuse 30/30 ; `wrong_gist` ne donne jamais le code cible (0/30) mais recopie le code d'un autre document 29/30 ; code cible absent des deux prompts 30/30 (`--unite`).
5. ce qui pourrait le rendre faux — longueur constante en sections/mots/caractères mais pas en structure locale (`adjacent` seul bras où fait et concurrents partagent le paragraphe §2) ; positions corrélées au rang/récence (§3, §7, §10/11 citées par le modèle) ; 3 docs tronqués à 6144 ; gist tronqué doc27 (29/30 seulement) ; un seul modèle/graine/question, n=30, sans IC ni test ; `code_invente` inclut voisin/ancien/lointain ; `citation juste` ≠ réponse juste (4 cas §2 avec mauvais code en adjacent).
6. limites — non testé : second modèle ou graine, répétitions/températures, croisement distance × gist/longueur, audit de la troncature à 6144, IC/test apparié, analyse attention ou jugement humain.
7. prochaine action — relire le JSON face au pré-enregistrement, puis isoler le confondu `adjacent` (co-localisation §2) et tester position/récence ; second modèle ou graine et effectif supérieur avec contrôle de troncature.
8. diff d'état — ligne pour en-cours (≤ 60 mots) : « R2.1 suite n° 3 (concurrents séparés, 12 sections, Qwen2.5-3B-Instruct) : réponse exacte adjacent 53,3 %, d3 23,3 %, d6 10,0 %, d10 13,3 %, gist 93,3 % ; contrôles closed_book 0/
… [219 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-r21-concurrents.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check sizes of target files and JSON
- **T1** Inspect JSON top-level structure
- **T1** Print dispositif and resume from JSON
- **T1** Inspect details structure per arm
- **T1** Compute counts, factor, jetons, errors
- **T1** Inspect doc27 and adjacent outputs
- **T1** Locate notation function definitions
- **T1** Compare correct doc IDs across arms
- **T1** Check truncation and citation mismatches
- **T1** Verify resume consistency with details
- **T1** Citation distribution per arm
- **T1** Locate doc construction field names
- **T1** Read top of r21_concurrents.py
- **T1** Read doc construction functions
- **T1** Reconstruct docs for code classification
- **T1** Classify outputs by code source category
- **T1** Primary code category per arm
- **T1** Check gist citation mismatches
- **T1** Check worktree status before editing
- **T1** Verify file and git status
- **T1** Check key figures in completed report

## 4. Mesures et résultats marquants

- **T1** `adjacent    30 16(53.3%) 17 12  0 4823.4`
- **T1** `separes_d3  30  7(23.3%)  6 21  0 4823.4`
- **T1** `separes_d6  30  3(10.0%)  3 27  0 4823.4`
- **T1** `separes_d10 30  4(13.3%)  4 25  0 4823.3`
- **T1** `gist        30 28(93.3%) 27  0  1 587.0`
- **T1** `closed_book 30  0( 0.0%)  0  0 30 100.0`
- **T1** `wrong_gist  30  0( 0.0%)  0 29  1 587.0`
- **T1** `> **Chiffre** : réponse exacte `adjacent` 16/30 (53,3 %), `separes_d3` 7/30 (23,3 %), `separes_d6` 3/30 (10,0 %), `separes_d10` 4/30 (13,3 %), `gist` 28/30 (93,3 %).`
- **T1** `16/30 (53,3 %) OK`
- **T1** `7/30 (23,3 %) OK`
- **T1** `3/30 (10,0 %) OK`
- **T1** `4/30 (13,3 %) OK`
- **T1** `28/30 (93,3 %) OK`
- **T1** `30/30 (100,0 %) OK`
- **T1** `29/30 (96,7 %) OK`

