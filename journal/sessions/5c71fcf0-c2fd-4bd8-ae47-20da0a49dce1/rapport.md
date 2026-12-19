# Session 5c71fcf0 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `5c71fcf0-c2fd-4bd8-ae47-20da0a49dce1` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 04:17 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 20 |
| Appels d'outils | 26 |
| Fichiers touchés | 0 |
| Commandes | 21 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat de **N1 nat10 48k graine 3** depuis `work/nuit-1218/n1/q28_nat10_48k_seed3_{reel64,naturel,externe,template_random,templ … [2306 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2586 caractères tronqués]

*26 appels d'outils.* Actions notables :

- bash — Lister fichiers pertinents et tailles
- bash — Inspecter clés des JSON seed3
- read
- bash — Extraire métriques JSON seed3
- bash — Extraire métriques 40k/48k toutes graines
- bash — Inspecter structure JSON rapports existants
- bash — Lire fin rapport seed2 et début 40k seed3
- bash — Lister artefacts et logs seed3 48k
- bash — Calculer moyennes écarts-types 3 graines et deltas
- bash — Vérifier fuite 0/61 phrases réelles dans le mélange
- bash — Lire statut et script de lancement seed3 48k
- bash — Lire métadonnées checkpoint et JSON de référence
- bash — Évaluer 2 items réels sur CPU pour déterminisme
- bash — Afficher schéma JSON seed2 pour référence
- … et 10 autres

**Synthèse produite :**

⏵ Fiche seed3 48k et JSON strict créés, validés et transmis au parent

1. **Fait** — 48k graine 3 : réel 15/61 (24,59 %, F1 0,5046, parse 61/61), littérature 43/300 (14,33 %, F1 0,4237, parse 299/300), externe 37/500 (7,40 %, F1 0,3592, parse 498/500), gabarits 198/200 et 193/200 ; verdict pré-enregistré positif ; 3 graines 48k : exact 12,67 ± 2,08, F1 0,4903 ± 0,0164, littérature 45,00 ± 2,00, externe 31,00 ± 5,29 ; 40k : exact 14,33 ± 1,53, littérature 43,67 ± 1,53, externe 35,67 ± 3,51 ; arbitrage : 40k meilleur en exact/externe, 48k meilleur en littérature moyenne, F1 réel s3 48k 0,5046 > moyenne 40k 0,4935 mais < 40k s3 0,5061 ; variabilité inter-graines 48k nommée (4 items réel/littérature, 10 externe).
2. **Fichiers** — `reports/rapport-n1-48k-seed3.md` (95 lignes) et `reports/n1-48k-seed3.json` (40 390 o, strict `allow_nan=False`) ; aucun fichier existant modifié.
3. **Mesure** — lecture JSON ciblée + calcul Python des moyennes/écarts-types ddof=1 ; fuite vérifiée sur `train_mix10.jsonl` : 0/61 égalité et sous-chaîne >25 car. ; déterminisme CPU sur 2 items réels : deux passages `~/gpu-env/bin/python tools/n1_neural_rsn.py eval ... --device cpu` donnent `a == b` vraie (0/2 exact, parse 2/2, F1 0,2857) ; JSON rechargeable sans NaN/Infinity ; liens du rapport tous résolus.
4. **Contrôle négatif** — échoue : 48k s3 < 40k s3 en exact réel (15 vs 16), littérature (43 vs 45), externe (37 vs 39), gabarit random (198 vs 199) ; < 48k s2 en littérature (43 vs 47) et lexical (193 vs 197) ; F1 réel 0,5046 < 40k s3 0,5061 ; moyenne 48k < 40k en exact et externe ; parse non parfait (299/300, 498/500).
5. **Ce qui pourrait le rendre faux** — faibles effectifs et variabilité inter-graines (10 items en externe, 4 sur réel/littérature), trois graines partageant init/mélange/lr, cibles N1 classique sans gold humain, direction littérature 48k vs 40k incohérente (+3/+3/−2), F1 réel sous 40k s3, externe bas en absolu (7,40 %).
6. **Limites / non testé** — déterminisme de l'entraînement non rejoué, réexécution complète des 61 items non faite (contrôle sur 2 items), base 32k et contrôles négatifs de référence non réévalués, critère global 50 % exact / F1 0,5 non atteint.
7. **Prochaine action** — intégrer la ligne d'état et l'arbitrage 3 graines dans `en-cours`/`roadmap` par l'agent parent, puis décider la suite N1 (le critère global 50 % reste non atteint).
8. **Diff d'état (proposé pour en-cours, ≤ 60 mots)** — « N1 48k graine 3 : verdict pré-enregistré positif (réel 15/
… [387 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Lister fichiers pertinents et tailles
- **T1** Inspecter clés des JSON seed3
- **T1** Extraire métriques JSON seed3
- **T1** Extraire métriques 40k/48k toutes graines
- **T1** Inspecter structure JSON rapports existants
- **T1** Lire fin rapport seed2 et début 40k seed3
- **T1** Lister artefacts et logs seed3 48k
- **T1** Calculer moyennes écarts-types 3 graines et deltas
- **T1** Vérifier fuite 0/61 phrases réelles dans le mélange
- **T1** Lire statut et script de lancement seed3 48k
- **T1** Lire métadonnées checkpoint et JSON de référence
- **T1** Évaluer 2 items réels sur CPU pour déterminisme
- **T1** Afficher schéma JSON seed2 pour référence
- **T1** Vérifier état git initial
- **T1** Calculer écarts comparatifs détaillés
- **T1** Second passage CPU identique pour déterminisme
- **T1** Lire résultat premier passage CPU
- **T1** Comparer les deux passages CPU champ par champ
- **T1** Générer JSON strict et rapport seed3
- **T1** Valider les deux livrables et liens
- **T1** Vérifier qu'aucun fichier existant n'est modifié

## 4. Mesures et résultats marquants

- **T1** `{"schema": "drave.n1-48k-seed2", "version": 1, "date": "2026-12-19", "ligne": "N — N1 neural nat10 48k graine 2 (réplication)", "prereg": {"chemin": "work/nuit-1218/prereg-n1-48k-seed2.md", "horodatag`
- **T1** `{"schema": "drave.n1-40k-seed3", "version": 1, "date": "2026-12-19", "ligne": "N — N1 neural nat10 40k graine 3 (réplication, 3 graines)", "prereg": {"chemin": "work/nuit-1218/prereg-n1-40k-seed3.md",`
- **T1** `**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — exact réel 16/61 ≥ 13/61 et littérature 45/300 > 32/300, avec gabarits 99,5 % / 96,0 % ≥ 90 % et parse 61/61 ; le négatif nommé n'est pas ret`
- **T1** `- **Chiffre** : 40k graine 3 — réel **16/61** exact (26,23 %, F1 **0,5061**, parse 61/61), littérature **45/300** (15,00 %, F1 0,4275, parse 299/300), externe **39/500** (7,80 %, F1 0,3600, parse 496/`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,5 % (random) et 96,0 % (lexical), parse réel 61/61, fuite 0/61 phrase réelle dans `train_mix10.jsonl` (égalité normalisée et sous-chaîne > `
- **T1** `- **Ce qui pourrait le rendre faux** : effectifs faibles (écarts de 1–3/61, 1–3/300, 1–7/500 dans le bruit), trois graines seulement et même init/mélange/lr, cibles N1 classique sans gold humain, exte`
- **T1** `| 61 réelles | 32k (réf.) | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,5046 |`
- **T1** `| 61 réelles | 40k seed 1 | 61 | 14 | 22,95 % | 61 | 100,0 % | 0,4909 |`
- **T1** `| 61 réelles | 40k seed 2 | 61 | 13 | 21,31 % | 61 | 100,0 % | 0,4834 |`
- **T1** `| 61 réelles | 40k seed 3 | 61 | **16** | **26,23 %** | 61 | 100,0 % | **0,5061** |`
- **T1** `| littérature | 32k (réf.) | 300 | 32 | 10,67 % | 300 | 100,0 % | 0,3796 |`
- **T1** `| littérature | 40k seed 1 | 300 | 42 | 14,00 % | 300 | 100,0 % | 0,4267 |`
- **T1** `| littérature | 40k seed 2 | 300 | 44 | 14,67 % | 300 | 100,0 % | 0,4157 |`
- **T1** `| littérature | 40k seed 3 | 300 | **45** | **15,00 %** | 299 | 99,67 % | **0,4275** |`
- **T1** `| externe | 32k (réf.) | 500 | 33 | 6,60 % | 498 | 99,6 % | 0,3544 |`
- **T1** `| externe | 40k seed 1 | 500 | 32 | 6,40 % | 499 | 99,8 % | 0,3620 |`
- **T1** `| externe | 40k seed 2 | 500 | 36 | 7,20 % | 500 | 100,0 % | **0,3738** |`
- **T1** `| externe | 40k seed 3 | 500 | **39** | **7,80 %** | 496 | 99,2 % | 0,3600 |`
- **T1** `| gabarits random | 32k (réf.) | 200 | 198 | 99,0 % | 200 | 100,0 % | 0,9973 |`
- **T1** `| gabarits random | 40k seed 1 | 200 | 200 | 100,0 % | 200 | 100,0 % | 1,0000 |`
- **T1** `| gabarits random | 40k seed 2 | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9982 |`
- **T1** `| gabarits random | 40k seed 3 | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9945 |`
- **T1** `| gabarits lexical | 32k (réf.) | 200 | 193 | 96,5 % | 200 | 100,0 % | 0,9790 |`
- **T1** `| gabarits lexical | 40k seed 1 | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |`
- **T1** `lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `controles {"gabarits_seuil_90_pct": {"exige": "random et lexical >= 90 % pour chaque modèle", "40k": {"random_exact": 200, "random_n": 200, "random_taux": 1.0, "lexical_exact": 192, "lexical_n": 200, `
- **T1** `gabarits: 'random et lexical >= 90 %'`
- **T1** `regle: 'positif de réplication si exact réel >= 11/61 et littérature > 32/300, avec gabarits >= 90 % et par`
- **T1** `valeur: '12/61 (19,67 %, +1 item au-dessus du seuil)'`
- **T1** `valeur: '47/300 (15,67 %)'`
- **T1** `valeur: 'random 198/200 = 99,0 % ; lexical 197/200 = 98,5 %'`
- **T1** `exige: 'random et lexical >= 90 %'`
- **T1** `naturel: '297/300 (99,0 %)'`
- **T1** `externe: '499/500 (99,8 %)'`
- **T1** `naturel: '299/300 (99,67 %)'`
- **T1** `externe: '498/500 (99,6 %)'`
- **T1** `sans_melange_synthetique: 'gabarits oubliés à 10–13,5 % (nuit 16/12, référence, non rejoué ici)'`
- **T1** `**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 15/61 ≥ 11/61 et littérature 43/300 > 32/300, avec gabarits 99,0 % / 96,5 % ≥ 90 % et parse 61/61 ; sur 3 graines 48`
- **T1** `- **Chiffre** : 48k graine 3 — réel **15/61** exact (24,59 %, F1 **0,5046**, parse 61/61), littérature **43/300** (14,33 %, F1 0,4237, parse 299/300), externe **37/500** (7,40 %, F1 0,3592, parse 498/`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,0 % (random) et 96,5 % (lexical), parse réel 61/61, parse 200/200 sur les gabarits ; fuite 0/61 phrase réelle dans `train_mix10.jsonl` (vér`
- **T1** `- **Ce qui pourrait le rendre faux** : effectifs faibles et variabilité inter-graines importante à 48k (4 items sur réel/littérature, 10/500 sur externe, 1–4 sur gabarits), trois graines seulement par`

