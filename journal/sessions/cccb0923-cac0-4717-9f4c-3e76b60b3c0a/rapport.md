# Session cccb0923 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `cccb0923-cac0-4717-9f4c-3e76b60b3c0a` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 12:27 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 34 |
| Appels d'outils | 40 |
| Fichiers touchés | 3 |
| Commandes | 24 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 30 min. **CONTEXTE STRICT** : ne lis aucun fichier > 70 lignes d'un coup ; pas de gros JSON avec read. CPU uniquement, pas de GPU. Règle anti-débordement : écris par blocs ≤ 80 lignes.  OBJECTIF : compléter la robustesse A6.2 `int4 groupé G=32` (déjà : porte atteinte sur `data/corpus_en_val.txt` seed 20261218, PPL 32,4768 /  … [2319 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 30 min. **CONTEXTE STRICT** : ne lis aucun fic … [2599 caractères tronqués]

*40 appels d'outils.* Actions notables :

- bash — Check corpus files, CLI size, directories
- grep
- bash — Check wikitext2 encoding, slices, prior reports
- bash — Check reference report sizes and timestamps
- read
- bash — Read CLI thresholds, slicing and orchestrator size
- bash — Inspect orchestrator CLI and work directory
- bash — Read CLI verdict logic
- bash — Inspect JSON top-level structure safely
- bash — Read orchestrator header
- bash — Read orchestrator execution function
- bash — Inspect measurement JSON schema keys
- bash — Read orchestrator aggregation function
- bash — Create authorized work directory
- … et 24 autres

**Synthèse produite :**

⏵ Rapport final A6.2 robustesse int4 EN2
1. **Fait — chiffre** : NÉGATIF qualité sur les deux corpus anglais testés (0/2). `wikitext2_test.txt` : PPL int4 29,0286 vs réf f32 28,5767 (+1,58 %, > seuil 28,862467), flux 727 920 o/jeton (≤ 931 737,6, ÷12,8) → qualité NON, flux OUI, `PORTE_NON_ATTEINTE_QUALITE`. Repli `corpus_en.txt` : PPL 24,3462 vs réf 23,9284 (+1,75 %, > seuil 24,167684), flux 727 920 → `PORTE_NON_ATTEINTE_QUALITE`. Verdict global `ROBUSTESSE_NEGATIVE`.
2. **Fichiers** : `reports/rapport-a6.2-int4-robustesse-en2.md`, `reports/a6.2-int4-robustesse-en2.json`, `tools/a62_int4_robustesse_en2.py`, `work/a6.2-int4-robustesse-en2/` (`mesure_wikitext2.json`, `mesure_corpus_en.json`, logs, `test_leger.py`) ; aucun fichier existant modifié, CLI intact.
3. **Mesure** : prérequis corpus vérifiés (UTF-8, 359 041 o / 100 276 153 o, tranches présentes) ; pré-enregistrement écrit avant exécution ; `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse-en2/mesure_wikitext2.json --corpus data/wikitext2_test.txt` (15,089 s), puis même CLI sur `data/corpus_en.txt` (14,877 s) ; agrégation `~/gpu-env/bin/python tools/a62_int4_robustesse_en2.py --reutiliser` → JSON strict `ROBUSTESSE_NEGATIVE` ; `test_leger.py` → `TEST_LEGER_OK` ; booléens CLI cohérents avec le seuil relatif corrigé.
4. **Contrôle négatif** : `int2_g32` PPL 30,0141 > 28,862467 sur wikitext2 (+5,03 %) et 26,7908 > 24,167684 sur corpus_en (+11,96 %) → chute confirmée ; poids aléatoires 65,4139 / 59,9421 ; déterminisme vrai, original intact, 13 refus nommés, fuite 0.
5. **Ce qui pourrait le rendre faux** : marges de dépassement modestes (+0,58 % / +0,74 % au-delà du seuil 1,01×) ; IC95 du ΔNLL int4 inclut 0 dans les deux cas ([−0,00348 ; +0,03589] et [−0,00760 ; +0,03958]) ; 1 024 jetons de test ; graine de politique déterministe ; flux théorique en octets.
6. **Limites — non testé** : petit modèle 11,8 M (pas 30B), PTQ naïf sans calibration/QAT, un seul modèle/architecture, 1 024 jetons de test, corpus anglais seulement, un seul corpus historique positif contre deux nouveaux en échec, pas de latence ni mesure matérielle.
7. **Prochaine action** : qualifier la qualité int4 (calibration/QAT, marge au seuil 1 %, corpus plus variés), puis transposer à l'échelle 30B avant conclusion de robustesse.
8. **Diff d'état — en-cours (≤ 60 mots)** : A6.2 int4 G=32 robustesse EN2 : négatif qualité sur wikitext2_test (29,0286 > 28,862467) et repli corpus_en (24,3462 > 24,167684) ; fl
… [173 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-a6.2-int4-robustesse-en2.md` | 1 | 3 |
| `tools/a62_int4_robustesse_en2.py` | 1 | 5 |
| `work/a6.2-int4-robustesse-en2/test_leger.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check corpus files, CLI size, directories
- **T1** Check wikitext2 encoding, slices, prior reports
- **T1** Check reference report sizes and timestamps
- **T1** Read CLI thresholds, slicing and orchestrator size
- **T1** Inspect orchestrator CLI and work directory
- **T1** Read CLI verdict logic
- **T1** Inspect JSON top-level structure safely
- **T1** Read orchestrator header
- **T1** Read orchestrator execution function
- **T1** Inspect measurement JSON schema keys
- **T1** Read orchestrator aggregation function
- **T1** Create authorized work directory
- **T1** Run int4/int2 measurement on wikitext2 corpus
- **T1** Precheck corpus_en and inspect wikitext2 result details
- **T1** Run int4/int2 measurement on corpus_en fallback
- **T1** Check orchestrator line count
- **T1** Check orchestrator tail before appending main
- **T1** Aggregate measurements into strict JSON report
- **T1** Run light test, compile check, git status
- **T1** Extract delta NLL, controls, duration for report
- **T1** Check generated files, pycache, git status
- **T1** Validate JSON strict and report first ten lines
- **T1** Check for pycache files generated by our tool
- **T1** Remove generated pyc and confirm only authorized files

## 4. Mesures et résultats marquants

- **T1** `int2 {'perplexite_test': 30.0141, 'ecart_relatif_ppl_vs_controle_f32_appris_top1': 0.0503} {'perplexite_test': 30.0141, 'delta_nll_vs_controle_f32_appris_top1': {'delta_moyen': 0.04908, 'ic95_bas': -0`
- **T1** `W data/wikitext2_test.txt ref=28.5767 seuil=28.862467 int4=29.0286 (+1.58%) flux=727920 porte=False int2=30.0141 chute_int2=True`
- **T1** `E data/corpus_en.txt ref=23.9284 seuil=24.167684 int4=24.3462 (+1.75%) flux=727920 porte=False int2=26.7908 chute_int2=True`
- **T1** `2 - **Chiffre** : `wikitext2_test.txt` `int4_g32` PPL **29,0286** (réf f32 **28,5767**, +1,58 %, **> seuil 28,86`
- **T1** `5 - **Contrôle négatif** : `int2_g32` PPL **30,0141** (+5,03 % vs réf, > 28,862467) sur W et **26,7908** (+11,96`
- **T1** `6 - **Ce qui pourrait le rendre faux** : marges de dépassement modestes (PPL +0,58 % au-delà du seuil 1,01× en W`
- **T1** `8 - **Prochaine action** : qualifier la qualité int4 (calibration/QAT, marge au seuil 1 %, intervalles et corpus`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : reports/a6.2-int4-robustesse.json type dict keys ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'configuration', 'commandes_pre_enregistrees', 'resultats', 'verdict_global', 'limites'] 

