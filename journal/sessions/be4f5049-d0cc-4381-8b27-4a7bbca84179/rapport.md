# Session be4f5049 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `be4f5049-d0cc-4381-8b27-4a7bbca84179` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 01:36 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 17 |
| Appels d'outils | 16 |
| Fichiers touchés | 1 |
| Commandes | 8 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r31-sft-court.json` par script python ciblé (il est gros). CPU uniquement.  OBJECTIF : écrire la fiche de résultat du **SFT R31 court** (jeux `work/r31-jeux-courts/`, maxlen 1 024) à partir de `reports … [2107 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2387 caractères tronqués]

*16 appels d'outils.* Actions notables :

- bash — List source files and line counts
- read
- bash — Inspect top-level structure of court JSON
- bash — Extract losses, failures and verdict fields
- bash — Check failures, checkpoint, hash and durations
- bash — Confirm base controls codes and report absence
- bash — Check run exit code and log tail
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md`
- bash — Verify JSON assertions, report header, and git state
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md`
- bash — Final check of report header and git state
- send_message

**Synthèse produite :**

⏵ Fiche SFT R31 court rédigée et vérifiée
1. fait — SFT R31 court : test 8/24 (> baseline 6/24, seuil ≥7/24 atteint) mais contrôles 62/72 `inconnu` (≠72/72) et 3 codes cibles émis ; verdict **NÉGATIF partiel** ; 1 822,768 s, 800 pas maxlen 1 024, perte finale 0,000128, base non entraînée 0/24 test et 0/72 `inconnu`.
2. fichiers — créé : `reports/rapport-r31-sft-court.md` ; lus : `reports/r31-sft-court.json`, `work/nuit-1218/prereg-r31-sft-court.md`, `reports/rapport-r31-jeux-courts.md`, `reports/rapport-r31-sft.md`.
3. mesure — vérification Python ciblée du JSON : toutes assertions True (durée 1822.768, perte 0.000128, test 8/24, contrôles 62/72, cible 3, `sft_batte_baseline=true`, `controles_ok=false`) ; run original rc=0.
4. contrôle négatif — 10/72 contrôles échouent (9 `wrong_gist`, 1 `closed_book`), dont 3 `wrong_gist` émettent le code cible (doc010, doc012, doc014) ; format 71/72, `doc006-neg-wrong-gist` tronqué à 96 octets.
5. ce qui pourrait le rendre faux — perte ~0,0001 avec format test 14/24 et `resumer` 0/6 ; 8 succès portés par `refuser` 6/6 et `extraire` 2/6 ; `inconnu` possiblement réflexe de mode ; 3 fuites de code cible en `wrong_gist`.
6. limites — un seed/modèle/checkpoint (seed 1, q28, pas 800), 15 lignes tronquées, greedy (`\n`, 96 octets), 6 documents test, pas d'éval train ni multi-seeds.
7. prochaine action — diagnostiquer les 10 échecs de contrôles (surtout les 3 codes cibles) et les sorties `repondre`/`resumer` avant toute relance ; ne pas modifier les critères a posteriori.
8. diff d'état — SFT R31 court (q28, seed 1, maxlen 1 024, 800 pas, 1 822,8 s, perte ~0,0001) : verdict **NÉGATIF partiel** — test 8/24 (> baseline 6/24, seuil ≥7/24 atteint) mais contrôles 62/72 `inconnu` (3 codes cibles émis), `controles_ok=false`. Fiche `reports/rapport-r31-sft-court.md`, JSON `reports/r31-sft-court.json`. Prochaine action : diagnostic des échecs de contrôles.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** List source files and line counts
- **T1** Inspect top-level structure of court JSON
- **T1** Extract losses, failures and verdict fields
- **T1** Check failures, checkpoint, hash and durations
- **T1** Confirm base controls codes and report absence
- **T1** Check run exit code and log tail
- **T1** Verify JSON assertions, report header, and git state
- **T1** Final check of report header and git state

## 4. Mesures et résultats marquants

- **T1** `porte_r31: "porte R31 >= 80 % tenue a l'ecart, non utilisee pour ce dispositif"`
- **T1** `-rwx--x--x. 1 stephane stephane  242 19 déc 00:23 lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `drwxr-xr-x. 1 stephane stephane   24 19 déc 01:12 n2-3mo`
- **T1** `3 - **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, contre baseline classique **6/24 (25 %)** ; seuil pré-enregistré **≥ 7/24 atteint** (`sft_b`
- **T1** `- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, contre baseline classique **6/24 (25 %)** ; seuil p`

