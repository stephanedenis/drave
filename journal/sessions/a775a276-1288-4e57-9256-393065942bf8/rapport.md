# Session a775a276 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a775a276-1288-4e57-9256-393065942bf8` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 02:36 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 22 |
| Appels d'outils | 30 |
| Fichiers touchés | 1 |
| Commandes | 22 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat de la **réplication N1 nat10 48k graine 2** depuis `work/nuit-1218/n1/q28_nat10_48k_seed2_{reel64,naturel,externe,templa … [2231 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2511 caractères tronqués]

*30 appels d'outils.* Actions notables :

- bash — List source files and check line counts
- bash — Inspect JSON structure with Python
- read
- bash — Locate related 48k seed reports and files
- bash — Inspect existing report JSON structures
- bash — Inspect remaining sections of 40k seed2 JSON report
- bash — Inspect 48k seed2 checkpoint metadata and launch scripts
- bash — Inspect per-template details and failures for 48k seed2
- bash — Inspect launch script, logs, and training metadata
- bash — Verify real-sentence leak into training set
- bash — Rerun real-set eval on CPU for determinism
- job_output
- bash — Summarize seed2 48k metrics and check temp eval output
- bash — Run short CPU evaluation on three items
- … et 13 autres

**Synthèse produite :**

⏵ Fiche et JSON 48k graine 2 livrés et validés

1. fait — fiche N1 nat10 48k graine 2 : 12/61 exact réel (19,67 %, F1 0,4939), 47/300 littérature (15,67 %, F1 0,4262), 29/500 externe (5,80 %, F1 0,3590), gabarits 198/200 (99,0 %) et 197/200 (98,5 %), verdict pré-enregistré positif.
2. fichiers — `reports/rapport-n1-48k-seed2.md` et `reports/n1-48k-seed2.json` (créés uniquement).
3. mesure — validation Python ciblée : JSON strict rechargé (`allow_nan=False`, valeurs finies) et 45 métriques recoupées avec les 5 JSON source `work/nuit-1218/n1/q28_nat10_48k_seed2_*.json` ; fuite vérifiée par script : 0/61 (0 égalité, 0 sous-chaîne >25 car.) ; reproductibilité mini CPU 3 items : `a == b` vraie.
4. contrôle négatif — échouent : exact réel < 40k graine 2 (12 vs 13/61), externe < 40k graine 2 (29 vs 36/500) et < 32k (29 vs 33), F1 réel < 32k (0,4939 vs 0,5046), gabarit random < 40k graine 2 (198 vs 199), parse littérature 297 vs 300.
5. ce qui pourrait le rendre faux — effectifs faibles (1/61, 1–7/200–500), deux graines par palier, même chaîne/mélange/lr, cibles N1 classique sans gold humain, seuil exact dépassé d'un item, réexécution complète CPU des 61 items non conclue dans le délai.
6. limites — non testé : déterminisme de l'entraînement, réexécution d'évaluation complète 61 items, réévaluation 32k, contrôles négatifs de référence non rejoués.
7. prochaine action — intégrer la variabilité inter-graines 48k (11–12 exact, 45–47 littérature, 27–29 externe) et l'arbitrage 48k vs 40k seed2 dans la mise à jour d'`en-cours`.
8. diff d'état — ligne pour en-cours (≤ 60 mots) : « N1 48k graine 2 : verdict pré-enregistré positif (12/61 exact, 47/300 littérature, gabarits 99,0/98,5 %, parse 61/61) mais moins bon que 40k graine 2 en exact (12 vs 13) et meilleur en littérature (47 vs 44/300) ; variabilité inter-graines 1–2 items ; fiche `reports/rapport-n1-48k-seed2.md`. »
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-n1-48k-seed2.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List source files and check line counts
- **T1** Inspect JSON structure with Python
- **T1** Locate related 48k seed reports and files
- **T1** Inspect existing report JSON structures
- **T1** Inspect remaining sections of 40k seed2 JSON report
- **T1** Inspect 48k seed2 checkpoint metadata and launch scripts
- **T1** Inspect per-template details and failures for 48k seed2
- **T1** Inspect launch script, logs, and training metadata
- **T1** Verify real-sentence leak into training set
- **T1** Rerun real-set eval on CPU for determinism
- **T1** Summarize seed2 48k metrics and check temp eval output
- **T1** Run short CPU evaluation on three items
- **T1** Second mini CPU evaluation and field-by-field comparison
- **T1** Run full 61-item CPU eval in background
- **T1** Collect all five-model evaluation statistics
- **T1** Check full CPU eval progress
- **T1** Check full CPU determinism evaluation status
- **T1** Compute exact deltas between models and seeds
- **T1** Write strict JSON report for 48k seed2
- **T1** Validate JSON strictness, metrics, report header, and Git status
- **T1** Check completion of full CPU rerun
- **T1** Finalize determinism wording and revalidate deliverables

## 4. Mesures et résultats marquants

- **T1** `"gabarits": "random et lexical >= 90 %",`
- **T1** `"regle": "positif si (exact réel >= 13/61 ou littérature > 32/300) avec gabarits >= 90 % et parse 61/61 ; sinon négatif nommé (bruit de graine)",`
- **T1** `"valeur": "random 199/200 = 99,5 % ; lexical 194/200 = 97,0 %"`
- **T1** `"gabarits >= 90 % (99,5 % / 97,0 %)",`
- **T1** `"lecture": "Réplication positive au sens du pré-enregistrement : les deux seuils de qualité (exact réel >= 13/61 et littérature > 32/300) sont atteints, avec gabarits >= 90 % et parse 61/61 ; le négat`
- **T1** `"exige": "random et lexical >= 90 %",`
- **T1** `"detail": "seed2 : réel 61/61, littérature 300/300, externe 500/500, gabarits 200/200 et 200/200 (100 % partout) ; seed1 : réel 61/61, littérature 300/300, externe 499/500, gabarits 200/200"`
- **T1** `"sans_melange_synthetique": "gabarits oubliés à 10–13,5 % (nuit 16/12, référence, non rejoué ici)"`
- **T1** `"L'externe est le meilleur pour la graine 2 (36/500 = 7,20 %, F1 0,3738, contre 32/500 et F1 0,3620 pour la graine 1, 33/500 et F1 0,3544 pour 32k) mais reste bas en absolu et peut relever du bruit (é`
- **T1** `lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `[still running after 600000ms; moved to background job bash-4399]`
- **T1** `**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 12/61 ≥ 11/61 et littérature 47/300 > 32/300, avec gabarits 99,0 % / 98,5 %`
- **T1** `- **Chiffre** : 48k graine 2 — réel 12/61 exact (19,67 %, F1 0,4939, parse 61/61), littérature 47/300 (15,67 %, F1 0,4262, parse 297/300), externe 29/500 (5,80`
- **T1** `- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,0 % (random) et 98,5 % (lexical), parse réel 61/61, parse 200/200 sur les gabarits ; fuite 0/61 phr`
- **T1** `?? reports/n2-3mo.json`
- **T1** `?? reports/rapport-n2-3mo.md`

