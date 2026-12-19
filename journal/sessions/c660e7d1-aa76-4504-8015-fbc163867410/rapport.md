# Session c660e7d1 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c660e7d1-aa76-4504-8015-fbc163867410` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 22:26 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 15 |
| Appels d'outils | 11 |
| Fichiers touchés | 1 |
| Commandes | 8 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r31-sft.json` par script python ciblé (pas en entier, il est gros). CPU uniquement.  OBJECTIF : compléter `reports/rapport-r31-sft.md` (actuellement fiche préparation/pré-enregistrement ; `work/r31-sft … [2231 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2511 caractères tronqués]

*11 appels d'outils.* Actions notables :

- bash — Inspect file sizes and timestamps
- read
- bash — Show top-level JSON keys and types
- bash — Print format, params, criteria, training summary
- bash — Print compact eval metrics for base, val, test, controls
- bash — Check preregistration criteria lines
- bash — Read preregistration verdict section
- write `reports/rapport-r31-sft.md`
- bash — Verify first lines, word count, git status
- bash — Validate report against JSON and table structure
- send_message

**Synthèse produite :**

⏵ Fiche R31 SFT complétée et vérifiée contre le JSON.

1. fait — Run SFT R31 800 pas terminé : verdict **NÉGATIF** ; test 1/24, contrôles `inconnu` 5/72, `sft_batte_baseline=false`, `controles_ok=false`.
2. fichiers — Modifié : `reports/rapport-r31-sft.md` ; références : `reports/r31-sft.json`, `work/r31-sft/preregistrement.md`, `work/r31-sft/q28-r31.pt`.
3. mesure — Commande Python ciblée sur `reports/r31-sft.json` : 12 vérifications OK, 3 tableaux cohérents, 10 premières lignes conformes ; `git status` : seul `reports/rapport-r31-sft.md` modifié.
4. contrôle négatif — 67/72 contrôles ne renvoient pas `inconnu` (closed_book 0/36, wrong_gist 5/36), test 1/24 < 7/24, baseline 6/24 non battue.
5. ce qui pourrait le rendre faux — Perte effondrée (~0,0008) avec sorties hors format/tronquées, `inconnu` réflexe, un seul seed, maxlen 2048, génération greedy.
6. limites — Pas d'éval sur train, un modèle/seed/checkpoint, éval/chargements ~44 min, décodage unique, jeu borné non validé.
7. prochaine action — Diagnostiquer les sorties hors format/répétitives et évaluer train + multi-seeds avant toute nouvelle tentative SFT, sans modifier les critères.
8. diff d'état — SFT R31 800 pas exécuté sur GPU (q28, seed 1, maxlen 2048, 1068,6 s ; total 3704,7 s) ; résultat **négatif** : test 1/24 vs baseline classique 6/24, contrôles 5/72 `inconnu` (2 codes émis, 0 cible), `sft_batte_baseline=false`, `controles_ok=false` ; fiche `reports/rapport-r31-sft.md`, JSON `reports/r31-sft.json`, checkpoint `work/r31-sft/q28-r31.pt`. Prochaine action : diagnostic sorties/format, train et multi-seeds.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-r31-sft.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Inspect file sizes and timestamps
- **T1** Show top-level JSON keys and types
- **T1** Print format, params, criteria, training summary
- **T1** Print compact eval metrics for base, val, test, controls
- **T1** Check preregistration criteria lines
- **T1** Read preregistration verdict section
- **T1** Verify first lines, word count, git status
- **T1** Validate report against JSON and table structure

## 4. Mesures et résultats marquants

- **T1** `"porte_r31": "porte R31 >= 80 % tenue a l'ecart, non utilisee pour ce dispositif"`
- **T1** `filtrer ni sélectionner le checkpoint. La **porte R31 ≥ 80 %** reste tenue à`
- **T1** `2	- **Verdict : NÉGATIF** — SFT 800 pas : test exactitude **1/24** (4,2 %) contre critère pré-enregistré **≥ 7/24** ; baseline classique **6/24** (25 %) ; `sft_batte_baseline=false`.`
- **T1** `3	- **Chiffre (contrôles négatifs)** : refus `inconnu` **5/72** (6,9 %), codes émis **2**, code cible émis **0** ; critère **72/72** non atteint, `controles_ok=false`.`

