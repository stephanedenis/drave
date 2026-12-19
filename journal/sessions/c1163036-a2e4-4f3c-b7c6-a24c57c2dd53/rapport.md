# Session c1163036 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c1163036-a2e4-4f3c-b7c6-a24c57c2dd53` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 03:25 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 18 |
| Appels d'outils | 22 |
| Fichiers touchés | 1 |
| Commandes | 17 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **22 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat de **N1 nat10 40k graine 3** depuis `work/nuit-1218/n1/q28_nat10_40k_seed3_{reel64,naturel,externe,template_random,templ … [2262 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **22 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2542 caractères tronqués]

*22 appels d'outils.* Actions notables :

- bash — List relevant files in night directory and reports
- bash — Inspect seed3 JSON structure with Python
- read
- bash — Load all three seed metrics via Python
- bash — Read first 80 lines of seed2 report
- bash — Read first 60 lines of 48k/seed1 report
- bash — Compute seed stats and leak check
- bash — Inspect seed3 checkpoint, log, and launch scripts
- bash — Check leak on texte field and inspect ckpt metadata
- bash — Re-run seed3 evaluation on CPU for determinism
- bash — Identify overlapping phrase and check determinism progress
- bash — Inspect seed2 JSON schema
- job_output
- bash — Collect 32k references and metadata for JSON
- … et 7 autres

**Synthèse produite :**

⏵ Rapport final de 10 lignes.

1. **fait** — N1 nat10 40k graine 3 : réel 16/61 (26,23 %, F1 0,5061, parse 61/61), littérature 45/300 (15,00 %, F1 0,4275, parse 299/300), externe 39/500 (7,80 %, F1 0,3600, parse 496/500), gabarits 199/200 (99,5 %) et 192/200 (96,0 %) ; 3 graines : réel 14,33 ± 1,53 (13–16), F1 0,4935 ± 0,0116, littérature 43,67 ± 1,53, externe 35,67 ± 3,51 (32–39) ; verdict pré-enregistré positif, seed3 > F1 32k (0,5046) et > externe 32k (33/500), externe moyen 3 graines > 33/500.
2. **fichiers** — `reports/rapport-n1-40k-seed3.md`, `reports/n1-40k-seed3.json`.
3. **mesure** — `python3 /tmp/gen_seed3.py && python3 -c "import json; json.load(open('reports/n1-40k-seed3.json'))"` → JSON strict (`allow_nan=False`) valide, relecture OK ; réexécution CPU eval 61 items réels → identique champ pour champ (16/61, F1 0,5061, parse 61/61).
4. **contrôle négatif** — échouent : F1 externe le plus bas des 3 graines (0,3600 vs 0,3738), parse le moins bon (299/300, 496/500), lexical stagnant 192/200, taux absolus bas (26,23 %, 15,00 %, 7,80 %) ; fuite 0/61 (1 fragment court de 13 car. « le grand lit. »).
5. **ce qui pourrait le rendre faux** — effectifs faibles (1–7 items = bruit possible), 3 graines même init/mélange/lr, cibles N1 classique sans gold humain, parse dégradé, déterminisme de l'entraînement non rejoué.
6. **limites** — non testé : déterminisme d'entraînement, réévaluation 32k, contrôles négatifs de référence (sans SFT, sans mélange), balayage lr, autres graines.
7. **prochaine action** — intégrer la ligne en-cours et commiter fiche + JSON par l'agent parent (hors périmètre sous-agent).
8. **diff d'état** — ligne en-cours proposée : « N1 nat10 40k graine 3 : 16/61 exact réel (F1 0,5061), 45/300 littérature, 39/500 externe, gabarits 99,5/96,0 %, parse 61/61 → verdict pré-enregistré positif ; 3 graines : réel 14,33 ± 1,53, F1 0,4935 ± 0,0116, externe 35,67 ± 3,51 (32–39, moyen > 33/500 du 32k). »
9. **commit** — aucun (aucun `git add`, aucun fichier existant modifié).
10. **blocage** — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-n1-40k-seed3.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List relevant files in night directory and reports
- **T1** Inspect seed3 JSON structure with Python
- **T1** Load all three seed metrics via Python
- **T1** Read first 80 lines of seed2 report
- **T1** Read first 60 lines of 48k/seed1 report
- **T1** Compute seed stats and leak check
- **T1** Inspect seed3 checkpoint, log, and launch scripts
- **T1** Check leak on texte field and inspect ckpt metadata
- **T1** Re-run seed3 evaluation on CPU for determinism
- **T1** Identify overlapping phrase and check determinism progress
- **T1** Inspect seed2 JSON schema
- **T1** Collect 32k references and metadata for JSON
- **T1** Generate strict JSON report for seed3
- **T1** Fix metadata generator and validate JSON
- **T1** Check determinism job progress
- **T1** Validate JSON content and git status
- **T1** Compare determinism output and rebuild JSON

## 4. Mesures et résultats marquants

- **T1** `**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 13/61 ≥ 13/61 et littérature 44/300 > 32/300, avec gabarits 99,5 % / 97,0 % ≥ 90 % et parse 61/61 ; le négatif nommé`
- **T1** `- **Chiffre** : 40k graine 2 — réel 13/61 exact (21,31 %, F1 0,4834, parse 61/61), littérature 44/300 (14,67 %, F1 0,4157, parse 300/300), externe 36/500 (7,20 %, F1 0,3738, parse 500/500), gabarits 1`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,5 % (random) et 97,0 % (lexical), parse réel 61/61, parse 100 % sur les 5 jeux ; fuite 0/61 phrase réelle dans `train_mix10.jsonl` (égalité`
- **T1** `- **Ce qui pourrait le rendre faux** : effectifs faibles (1/61, 1–4/200–500 dans le bruit), deux graines seulement, même mélange/lr/initialisation, cibles N1 classique sans gold humain, exact réel à 1`
- **T1** `| 61 réelles | 32k (réf.) | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,5046 |`
- **T1** `| 61 réelles | 40k seed 1 | 61 | **14** | **22,95 %** | 61 | 100,0 % | **0,4909** |`
- **T1** `| 61 réelles | 40k seed 2 | 61 | 13 | 21,31 % | 61 | 100,0 % | 0,4834 |`
- **T1** `| littérature | 32k (réf.) | 300 | 32 | 10,67 % | 300 | 100,0 % | 0,3796 |`
- **T1** `| littérature | 40k seed 1 | 300 | 42 | 14,00 % | 300 | 100,0 % | 0,4267 |`
- **T1** `| littérature | 40k seed 2 | 300 | **44** | **14,67 %** | 300 | 100,0 % | 0,4157 |`
- **T1** `| externe | 32k (réf.) | 500 | 33 | 6,60 % | 498 | 99,6 % | 0,3544 |`
- **T1** `| externe | 40k seed 1 | 500 | 32 | 6,40 % | 499 | 99,8 % | 0,3620 |`
- **T1** `| externe | 40k seed 2 | 500 | **36** | **7,20 %** | **500** | **100,0 %** | **0,3738** |`
- **T1** `| gabarits random | 32k (réf.) | 200 | 198 | 99,0 % | 200 | 100,0 % | 0,9973 |`
- **T1** `| gabarits random | 40k seed 1 | 200 | 200 | 100,0 % | 200 | 100,0 % | 1,0000 |`
- **T1** `| gabarits random | 40k seed 2 | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9982 |`
- **T1** `| gabarits lexical | 32k (réf.) | 200 | 193 | 96,5 % | 200 | 100,0 % | 0,9790 |`
- **T1** `| gabarits lexical | 40k seed 1 | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |`
- **T1** `| gabarits lexical | 40k seed 2 | 200 | **194** | **97,0 %** | 200 | 100,0 % | **0,9808** |`
- **T1** `- **Graine 2 vs graine 1 (40k)** : réel −1/61 exact (14 → 13, −1,64 pt), F1 −0,0075 (0,4909 → 0,4834), parse inchangé 61/61 ; littérature +2/300 (42 → 44, +0,67 pt), F1 −0,0110 (0,4267 → 0,4157) ; ext`
- **T1** `- **Variabilité inter-seed (2 graines seulement)** : réel exact 12–14 sur l'ensemble 32k/seed1/seed2, soit 13–14 entre graines 40k (écart 1/61 = 1,64 pt, F1 0,4834–0,4909, écart 0,0075) ; littérature `
- **T1** `| exact réel ≥ 13/61 | 13/61 (21,31 %) | ✅ atteint (égalité au seuil) |`
- **T1** `| littérature > 32/300 | 44/300 (14,67 %) | ✅ atteint |`
- **T1** `| gabarits ≥ 90 % (random et lexical) | 99,5 % et 97,0 % | ✅ atteint |`
- **T1** `**Lecture** : la règle pré-enregistrée est `(exact réel ≥ 13/61 ou littérature > 32/300)` avec gabarits ≥ 90 % et parse 61/61 ; les deux branches du « ou » sont satisfaites et les deux contrôles sont `
- **T1** `- **Gabarits ≥ 90 %** : seed 2 random 199/200 (99,5 %), lexical 194/200 (97,0 %) — tous deux ≥ 90 %, aucun oubli ; références 32k 198/200 (99,0 %) / 193/200 (96,5 %) et seed 1 200/200 (100,0 %) / 192/`
- **T1** `- **Parse** : seed 2 100 % sur les 5 jeux (réel 61/61, littérature 300/300, externe 500/500, gabarits 200/200 et 200/200) ; seed 1 externe 499/500 (99,8 %), le reste 100 % ; 32k externe 498/500 (99,6 `
- **T1** `- **Contrôle négatif** : ce qui échoue — pas de gain de F1 réel (0,4834 vs 0,5046 à 32k et 0,4909 à la graine 1) et exact réel inférieur d'un item à la graine 1 (13 vs 14/61), bien que le seuil pré-en`
- **T1** `- **Externe meilleur pour la graine 2** (36/500 = 7,20 %, F1 0,3738) devant 32k (33/500, 6,60 %, F1 0,3544) et la graine 1 (32/500, 6,40 %, F1 0,3620) : à nommer comme le seul gain net de la réplicati`
- **T1** `**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — 40k atteint l'exact réel (14/61 = 22,95 %) et la littérature (42/300 > 32/300) ; 48k atteint la littérature (45/300) mais perd l'exact réel (`
- **T1** `- **Chiffre** : 40k — réel 14/61 exact (22,95 %, F1 0,4909, parse 61/61), littérature 42/300 (14,00 %, F1 0,4267, parse 300/300), externe 32/500 (6,40 %, F1 0,3620, parse 499/500), gabarits 200/200 (1`
- **T1** `- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux du rapport 10× (10 JSON complets `work/nuit-1218/n1/q28_nat10_{40k,48k}_*.json`, n = 61/3`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 100,0/96,0 % (40k) et 99,5/97,5 % (48k), aucun oubli ; parse réel 61/61 pour les deux ; base 32k réutilisée (11/61, F1 0,5046) ; 0/61 phrase r`
- **T1** `| 61 réelles | 40k | 61 | **14** | **22,95 %** | 61 | 100,0 % | 0,4909 |`
- **T1** `| 61 réelles | 48k | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,4724 |`
- **T1** `| littérature | 40k | 300 | 42 | 14,00 % | 300 | 100,0 % | 0,4267 |`
- **T1** `| littérature | 48k | 300 | **45** | **15,00 %** | 299 | 99,67 % | **0,4336** |`
- **T1** `| externe | 40k | 500 | 32 | 6,40 % | 499 | 99,8 % | 0,3620 |`
- **T1** `| externe | 48k | 500 | 27 | 5,40 % | 498 | 99,6 % | 0,3632 |`
- **T1** `| gabarits random | 40k | 200 | 200 | 100,0 % | 200 | 100,0 % | 1,0000 |`
- **T1** `| gabarits random | 48k | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9991 |`
- **T1** `| gabarits lexical | 40k | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |`
- **T1** `| gabarits lexical | 48k | 200 | 195 | 97,5 % | 200 | 100,0 % | 0,9843 |`
- **T1** `- **Gabarits ≥ 90 %** : 40k random 200/200 (100,0 %), lexical 192/200 (96,0 %) ; 48k random 199/200 (99,5 %), lexical 195/200 (97,5 %) — tous ≥ 90 %, **aucun oubli** ; référence 32k 198/200 (99,0 %) /`
- **T1** `- **Parse** : réel 61/61 (100 %) pour 40k et 48k ; littérature 300/300 (40k) et 299/300 (48k, 99,67 %) ; externe 499/500 (40k, 99,8 %) et 498/500 (48k, 99,6 %) ; gabarits 200/200 partout.`
- **T1** `- **Base 32k** : réutilisée sans réévaluation (`work/n1-neural/evals/q28_nat10_32k_*.json`), conforme au pré-enregistrement (11/61, F1 0,5046, parse 61/61 ; 32/300 ; 33/500 ; 99,0 % / 96,5 %).`
- **T1** `- **Contrôles négatifs de référence** (non rejoués ici) : q28 sans SFT 0/61 réel et 0/100 naturel ; sans mélange synthétique, gabarits oubliés à 10–13,5 %.`
- **T1** `work/nuit-1218/lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `prereg.critere.gabarits = 'random et lexical >= 90 %'`
- **T1** `prereg.critere.regle = 'positif si (exact réel >= 13/61 ou littérature > 32/300) avec gabarits >= 90 % et parse 61/61 ; sinon négatif nommé (br`
- **T1** `verdict.criteres.gabarits_ge_90_pct.valeur = 'random 199/200 = 99,5 % ; lexical 194/200 = 97,0 %'`
- **T1** `verdict.atteint [list] 4 ['exact réel >= 13/61 (13/61, égalité au seuil)', 'littérature > 32/300 (44/300)', 'gabarits >= 90 %`
- **T1** `controles.gabarits_seuil_90_pct.exige = 'random et lexical >= 90 %'`
- **T1** `controles.parse_reel_61_61.detail = 'seed2 : réel 61/61, littérature 300/300, externe 500/500, gabarits 200/200 et 200/200 (100 % partout) ; seed1 : réel 61`
- **T1** `controles.controle_negatif.references_non_rejouees.sans_melange_synthetique = 'gabarits oubliés à 10–13,5 % (nuit 16/12, référence, non rejoué ici)'`
- **T1** `verdict positif {'exact_reel_ge_13_61': {'atteint': True, 'valeur': '16/61 (26,23 %)'}, 'litterature_gt_32_300': {'atteint': True, 'valeur': '45/300 (15,00 %)'}, 'gabarits_ge_90_pct': {'atteint': True`
- **T1** `- **Chiffre** : 40k graine 3 — réel **16/61** exact (26,23 %, F1 **0,5061**, parse 61/61), littérature **45/300** (15,00`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,5 % (random) et 96,0 % (lexical), parse réel 61/61, fuite 0`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "/tmp/gen_seed3.py", line 26, in <module>     res['40k_seed1'] = {'role':'référence 40k graine 1', 'checkpoint':'work/nuit-1218/n1/q28_nat10_continue
- **T1** : 2989014       06:46 python3 tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt --data work/n1-neural/test_reel_64.jsonl --max-octets 320 --device cpu --json /

