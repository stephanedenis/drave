# Session 4baedfe1 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4baedfe1-da99-4ced-9b6c-f60b505f580c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 23:15 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 28 |
| Appels d'outils | 33 |
| Fichiers touchés | 1 |
| Commandes | 23 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON d'éval par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat de la **réplication N1 nat10 40k seed 2** à partir des évaluations déjà écrites dans `work/nuit-1218/n1/` (`q28_n … [2156 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2436 caractères tronqués]

*33 appels d'outils.* Actions notables :

- bash — List n1 result files and reports
- read
- bash — Inspect structure of seed2 evaluation JSONs
- bash — Locate 32k evaluations and mix file
- bash — Extract seed1 eval summary and seed2 training metadata
- bash — Extract 32k results and seed1 training metadata
- bash — Inspect mix and real test JSONL schemas
- bash — Check leakage of 61 real phrases into train_mix10
- bash — Inspect seed2 launch script and eval determinism
- bash — Inspect the two substring matches
- bash — Read example result report for format
- bash — Inspect eval function and CPU torch availability
- bash — Re-evaluate seed2 on real64 on CPU
- bash — Compare training metadata and seed results
- … et 13 autres

**Synthèse produite :**

⏵ Fiche N1 40k seed 2 livrée — verdict positif
1. fait — réplication N1 nat10 40k seed 2 : réel 13/61 exact (21,31 %, F1 0,4834), littérature 44/300 (F1 0,4157), externe 36/500 (7,20 %, F1 0,3738, meilleur des trois), gabarits 199/200 et 194/200, parse 61/61 ; verdict pré-enregistré positif.
2. fichiers — `reports/rapport-n1-40k-seed2.md` (72 lignes) et `reports/n1-40k-seed2.json` ; seuls créés, aucun existant modifié par moi.
3. mesure — `PYTHONPATH=. python3 tools/n1_neural_rsn.py eval ... --device cpu` sur les 61 réels : identique au JSON seed2 (13/61, F1 0,4834, parse 61/61) ; JSON strict validé sans NaN/Infinity.
4. contrôle négatif — échoue : gain de F1 réel (0,4834 < 0,5046 du 32k et < 0,4909 de seed 1) et exact réel inférieur d'un item à seed 1 (13 vs 14/61) ; fuite 0/61 phrase entière dans `train_mix10.jsonl`.
5. ce qui pourrait le rendre faux — effectifs faibles (1/61, 1–4/200–500), deux graines, exact réel à l'égalité du seuil, F1 réel et F1 littérature en recul vs seed 1, externe bas en absolu (7,20 %).
6. limites — non testé : déterminisme de l'entraînement, autres graines, balayage lr/mélange, gold humain, réévaluation 32k et contrôles négatifs de référence.
7. prochaine action — reporter la variabilité inter-seed (écarts 1–4 items) et nommer le gain externe de seed 2 (36/500) sans conclure à un gain F1 réel.
8. diff d'état — `en-cours` : « N1 nat10 40k seed 2 : réplication positive (13/61 exact réel, 44/300 littérature, 36/500 externe ; gabarits 99,5/97,0 %, parse 61/61 ; F1 réel 0,4834 sous 32k et seed 1) ; rapport reports/rapport-n1-40k-seed2.md et JSON strict écrits. »
9. commit — aucun (pas de git add ; `reports/INDEX.md` déjà modifié hors de mon périmètre, non touché).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-n1-40k-seed2.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List n1 result files and reports
- **T1** Inspect structure of seed2 evaluation JSONs
- **T1** Locate 32k evaluations and mix file
- **T1** Extract seed1 eval summary and seed2 training metadata
- **T1** Extract 32k results and seed1 training metadata
- **T1** Inspect mix and real test JSONL schemas
- **T1** Check leakage of 61 real phrases into train_mix10
- **T1** Inspect seed2 launch script and eval determinism
- **T1** Inspect the two substring matches
- **T1** Read example result report for format
- **T1** Inspect eval function and CPU torch availability
- **T1** Re-evaluate seed2 on real64 on CPU
- **T1** Compare training metadata and seed results
- **T1** Inspect reference report JSON schema
- **T1** Inspect detailed structure of reference JSON
- **T1** Compute exact leakage metric as reference method
- **T1** Compute exact deltas and check target files absent
- **T1** Check CPU eval process status
- **T1** Generate strict report JSON for seed2 replication
- **T1** Check elapsed time of CPU evaluation
- **T1** Validate strict JSON and report header
- **T1** Record determinism result in both deliverables
- **T1** Final check of deliverables and git status

## 4. Mesures et résultats marquants

- **T1** `**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — 40k atteint l'exact réel (14/61 = 22,95 %) et la littérature (42/300 > 32/300) ; 48k atteint la littérature (45/300) mais perd l'exact réel (`
- **T1** `- **Chiffre** : 40k — réel 14/61 exact (22,95 %, F1 0,4909, parse 61/61), littérature 42/300 (14,00 %, F1 0,4267, parse 300/300), externe 32/500 (6,40 %, F1 0,3620, parse 499/500), gabarits 200/200 (1`
- **T1** `- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux du rapport 10× (10 JSON complets `work/nuit-1218/n1/q28_nat10_{40k,48k}_*.json`, n = 61/3`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 100,0/96,0 % (40k) et 99,5/97,5 % (48k), aucun oubli ; parse réel 61/61 pour les deux ; base 32k réutilisée (11/61, F1 0,5046) ; 0/61 phrase r`
- **T1** `| 61 réelles | 32k (réf.) | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,5046 |`
- **T1** `| 61 réelles | 40k | 61 | **14** | **22,95 %** | 61 | 100,0 % | 0,4909 |`
- **T1** `| 61 réelles | 48k | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,4724 |`
- **T1** `| littérature | 32k (réf.) | 300 | 32 | 10,67 % | 300 | 100,0 % | 0,3796 |`
- **T1** `| littérature | 40k | 300 | 42 | 14,00 % | 300 | 100,0 % | 0,4267 |`
- **T1** `| littérature | 48k | 300 | **45** | **15,00 %** | 299 | 99,67 % | **0,4336** |`
- **T1** `| externe | 32k (réf.) | 500 | 33 | 6,60 % | 498 | 99,6 % | 0,3544 |`
- **T1** `| externe | 40k | 500 | 32 | 6,40 % | 499 | 99,8 % | 0,3620 |`
- **T1** `| externe | 48k | 500 | 27 | 5,40 % | 498 | 99,6 % | 0,3632 |`
- **T1** `| gabarits random | 32k (réf.) | 200 | 198 | 99,0 % | 200 | 100,0 % | 0,9973 |`
- **T1** `| gabarits random | 40k | 200 | 200 | 100,0 % | 200 | 100,0 % | 1,0000 |`
- **T1** `| gabarits random | 48k | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9991 |`
- **T1** `| gabarits lexical | 32k (réf.) | 200 | 193 | 96,5 % | 200 | 100,0 % | 0,9790 |`
- **T1** `| gabarits lexical | 40k | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |`
- **T1** `| gabarits lexical | 48k | 200 | 195 | 97,5 % | 200 | 100,0 % | 0,9843 |`
- **T1** `- **Gabarits ≥ 90 %** : 40k random 200/200 (100,0 %), lexical 192/200 (96,0 %) ; 48k random 199/200 (99,5 %), lexical 195/200 (97,5 %) — tous ≥ 90 %, **aucun oubli** ; référence 32k 198/200 (99,0 %) /`
- **T1** `- **Parse** : réel 61/61 (100 %) pour 40k et 48k ; littérature 300/300 (40k) et 299/300 (48k, 99,67 %) ; externe 499/500 (40k, 99,8 %) et 498/500 (48k, 99,6 %) ; gabarits 200/200 partout.`
- **T1** `- **Base 32k** : réutilisée sans réévaluation (`work/n1-neural/evals/q28_nat10_32k_*.json`), conforme au pré-enregistrement (11/61, F1 0,5046, parse 61/61 ; 32/300 ; 33/500 ; 99,0 % / 96,5 %).`
- **T1** `- **Contrôles négatifs de référence** (non rejoués ici) : q28 sans SFT 0/61 réel et 0/100 naturel ; sans mélange synthétique, gabarits oubliés à 10–13,5 %.`
- **T1** `- **Externe non amélioré en exact** (32/500 à 40k, 27/500 à 48k, pour 33/500 à 32k) et littérature basse en absolu (14–15 % exact, F1 0,43).`
- **T1** `- **Critère global 50 % exact / F1 0,5 non visé ici et toujours non atteint** ; le N1 classique reste le défaut.`
- **T1** `controle gabarits_seuil_90_pct : {"exige": "random et lexical >= 90 % pour chaque modèle", "40k": {"random_exact": 200, "random_n": 200, "random_taux": 1.0, "lexical_exact": 192, "lexical_n": 200, "le`
- **T1** `controle controle_negatif_reference : {"q28_sans_sft": "0/61 réel et 0/100 naturel (référence 10×, non rejoué ici)", "sans_melange_synthetique": "gabarits oubliés à 10–13,5 % (nuit 16/12, référence, n`
- **T1** `verdict positif {'exact_reel_ge_13_61': {'atteint': True, 'valeur': '13/61 (égalité au seuil)'}, 'litterature_gt_32_300': {'atteint': True, 'valeur': '44/300'}, 'gabarits_ge_90_pct': {'atteint': True,`
- **T1** `**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 13/61 ≥ 13/61 et littérature 44/300 > 32/300, avec gabarits 99,5 % / 97,0 % ≥ 90 % et parse 61/6`
- **T1** `- **Chiffre** : 40k graine 2 — réel 13/61 exact (21,31 %, F1 0,4834, parse 61/61), littérature 44/300 (14,67 %, F1 0,4157, parse 300/300), externe 36/500 (7,20 %, F1 0,3738, parse`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,5 % (random) et 97,0 % (lexical), parse réel 61/61, parse 100 % sur les 5 jeux ; fuite 0/61 phrase réelle dans `train_m`
- **T1** `- **Chiffre** : 40k graine 2 — réel 13/61 exact (21,31 %, F1 0,4834, parse 61/61), littéra`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,5 % (random) et 97,0 % (lexic`

