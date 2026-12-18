# Session a1627dff — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a1627dff-05ac-4792-9bb8-06ede2e6c098` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 12:11 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 38 |
| Appels d'outils | 47 |
| Fichiers touchés | 2 |
| Commandes | 22 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 50 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).  OBJECTIF (suite N4.14) : mesurer la stabilité multi-seed de N4.13/N4.14. Réutilise le corpus `work/n4-d … [2465 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 50 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2745 caractères tronqués]

*47 appels d'outils.* Actions notables :

- bash — Inspect seed2 script and required files
- bash — Read seed2 script lines 1-80
- bash — Read seed2 script lines 81-160
- bash — Read seed2 script lines 161-240
- bash — Read seed2 script lines 241-330
- bash — Read seed2 script lines 331-420
- bash — Read seed2 script lines 421-530
- bash — Check existing results, eval_split args, GPU, tests
- bash — Inspect existing eval JSON structures and scores
- bash — Check SFT loop seeds, disk, rest of tests
- bash — Check N4.13 setup, manifest, eval_split code
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py`
- … et 30 autres

**Synthèse produite :**

⏵ 1. fait — 5 seeds E80 exact 78,73,72,77,75/80 → moyenne 75,00/80 (93,75 %), écart-type 2,55, min 72, max 78 ; E160 153,146,144,148,142/160 → moyenne 146,60/160 (91,62 %), écart-type 4,22, min 142, max 153 ; par règle E80 8,60/10 (min) à 9,80/10 (repete, parentheses) ; verdict POSITIF_N4_15_MULTISEED_5SEEDS, aucun seed < 64/80.
2. fichiers — tools/n4_multiseed.py, tools/tests/test_n4_multiseed.py, reports/rapport-n4-15-multiseed.md, reports/resultats-n4-15-multiseed.json, work/n4-multiseed/ (prereg, checkpoints/logs/evals seeds 3-5, determinisme/rejeu.json).
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout` ; seeds 3-5 entraînés/évalués, rejeu seed 3 identique ; tests `python3 -m pytest -q -p no:cacheprovider tools/tests/test_n4_multiseed.py` → 9 passed.
4. contrôle négatif — base q28 0/80 (0/160), fuite 0 occurrence / 1264 paires, déterminisme seed 3 poids+sha256+sorties identiques, JSON strict ok ; échouent : aucun contrôle (tous valides, aucun seuil caché).
5. ce qui pourrait le rendre faux — 5 seeds seulement, seeds 1 (torch 1/random 0) et 2 (2/2) réutilisés d'évaluations antérieures, variance résiduelle d'optimisation, E80 80 paires (±1 exemple = ±1,25 pt), un seul corpus/hyperparamètres.
6. limites — non testé : autres seeds, autres couples pas/lot/lr, autres corpus, E80/E160 élargis, généralisation zéro-shot, oubli catastrophique, calibration, latence.
7. prochaine action — étendre la mesure à d'autres couples d'hyperparamètres et corpus élargi, consigner la variance inter-seed comme borne empirique (5 seeds, un corpus, E80 80 paires), sans nouveau seuil.
8. diff d'état — N4.15 multi-seed (5 seeds) : POSITIF_N4_15_MULTISEED_5SEEDS — E80 moyenne 75.00/80 (ecart-type 2.55, min 72, max 78), E160 moyenne 146.60/160 (ecart-type 4.22) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires.
9. commit — aucun (pas de git add).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py` | 1 | 15 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py` | 1 | 3 |

### Commandes exécutées (échantillon)

- **T1** Inspect seed2 script and required files
- **T1** Read seed2 script lines 1-80
- **T1** Read seed2 script lines 81-160
- **T1** Read seed2 script lines 161-240
- **T1** Read seed2 script lines 241-330
- **T1** Read seed2 script lines 331-420
- **T1** Read seed2 script lines 421-530
- **T1** Check existing results, eval_split args, GPU, tests
- **T1** Inspect existing eval JSON structures and scores
- **T1** Check SFT loop seeds, disk, rest of tests
- **T1** Check N4.13 setup, manifest, eval_split code
- **T1** Run offline sanity checks and write preregistration
- **T1** Rerun sanity checks and inspect preregistration
- **T1** Run full N4.15 multi-seed pipeline on GPU 1
- **T1** Run lightweight tests and check work directory
- **T1** Run tests with system Python pytest
- **T1** Rerun lightweight tests
- **T1** Rerun lightweight tests after fix
- **T1** Run tests, inspect report header and git status
- **T1** Verify strict JSON report statistics and controls
- **T1** Regenerate report, rerun tests, inspect outputs
- **T1** Inspect report tables and E160 per-rule aggregation

## 4. Mesures et résultats marquants

- **T1** `>= 64/80 (porte N4 >= 80 %), avec base q28 0/80 et fuite 0 ; sinon NÉGATIF`
- **T1** `"tient-il le seuil de la porte N4 (>= 80 % exact sur E80) ?\n\n"`
- **T1** `"(porte N4 >= 80,00 %), avec base q28 = 0/80 et fuite mots tenus = 0.\n"`
- **T1** `f"({e80['exact_pct']:.2f} %) >= {SEUIL_EXACT_N}/{N_E80} (80,00 %)")`
- **T1** `f"({e80['exact_pct']:.2f} %) < {SEUIL_EXACT_N}/{N_E80} (80,00 %) "`
- **T1** `"critere": (f"exact(E80) seed=2 >= {SEUIL_EXACT_N}/{N_E80} (80,00 %), "`
- **T1** `- Comparaison seed=1 : 78/80 (97,50 %), positif N4.13 ; seed=2 ci-dessus.`
- **T1** `0, 1058 MiB, 16384 MiB, 2 %`
- **T1** `1, 2 MiB, 16384 MiB, 0 %`
- **T1** `/dev/mapper/system-root   11T  9,2T  1,7T  85% /home/stephane/Data13TB`
- **T1** `verdict: {"code": "POSITIF_N4_13", "positif": true, "negatif_nomme": null, "libelle": "POSITIF_N4_13 : exact(E80) = 78/80 (97.50 %) > 73/80 (91.25 %)", "critere": "exact(E80) > 73/80 strictement, avec`
- **T1** `- **Négatif nommé** `NEGATIF_N4_15_SEED_SOUS_64` si au moins un seed a exact(E80) < 64/80 (porte N4 existante >= 80,00 %), sans requalification.`
- **T1** `.......ss                                                                [100%]`
- **T1** `- **Chiffre** : exact(E80) = **75.00/80** (93.75 %), écart-type (échantillon) 2.55, min 72/80, max 78/80 ; exact(E160) = 146.60/160 (91.62 %), écart-type 4.22, min 142/160, max 153/160 ; verdict `POSI`
- **T1** `.........                                                                [100%]`
- **T1** `- **Chiffre** : exact(E80) moyenne = **75.00/80** (93.75 %), écart-type (échantillon) 2.55, min 72/80, max 78/80 ; exact(E160) moyenne = 146.60/160 (91.62 %), écart-type 4.22, min 142/160, max 153/160`
- **T1** `| 1 | 1/0 | 78/80 (97.50 %) | 153/160 (95.62 %) | N4.13 (tools/sft_natif.py, évaluation existante) |`
- **T1** `| 2 | 2/2 | 73/80 (91.25 %) | 146/160 (91.25 %) | N4.14 (tools/n4_seed2.py, évaluation existante) |`
- **T1** `| 3 | 3/3 | 72/80 (90.00 %) | 144/160 (90.00 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |`
- **T1** `| 4 | 4/4 | 77/80 (96.25 %) | 148/160 (92.50 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |`
- **T1** `| 5 | 5/5 | 75/80 (93.75 %) | 142/160 (88.75 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |`
- **T1** `| E80 | 80 | 75.00/80 | 2.55 (2.28) | 93.75 % | 72/80 – 78/80 |`
- **T1** `| E160 | 160 | 146.60/160 | 4.22 (3.77) | 91.62 % | 142/160 – 153/160 |`

