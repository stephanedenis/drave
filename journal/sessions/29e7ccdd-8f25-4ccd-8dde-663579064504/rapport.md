# Session 29e7ccdd — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `29e7ccdd-8f25-4ccd-8dde-663579064504` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 18:57 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 40 |
| Appels d'outils | 41 |
| Fichiers touchés | 0 |
| Commandes | 37 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`) ; pas de gros JSON. GPU 1 (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`) ; le GPU1 tourne aussi un job N1 de fond : si OOM, réessaie sur `CUDA_VISIBLE_DEVICES=0` (N2 en fon … [2593 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par b … [2873 caractères tronqués]

*41 appels d'outils.* Actions notables :

- bash — Inspect N4 tools and required files
- bash — Check file sizes and existing reports
- bash — Read training loop and constants in n4_diacritiques2
- bash — Read multiseed helpers and training loop
- bash — Check seeding in sft_natif and N4.16 outputs
- bash — Read eval_split and N4.16 result JSON
- bash — Read prereg, stats, aggregation and verdict logic
- bash — Read report generation and existing multiseed tests
- bash — Read sft_natif training loop and base evals
- bash — Read remaining multiseed tests and N4.16 tests
- bash — Read determinism, synthesis and report helpers
- bash — Verify seed1 evals, leak check and base evals
- bash — Write script header and constants
- bash — Append helper functions and preregistration writer
- … et 25 autres

**Synthèse produite :**

⏵ Rapport final N4.17 multi-seed
1. fait — N4.17 multi-seed N4.16 : verdict pré-enregistré NEGATIF_N4_17_SEED_SOUS_64 ; E80 exact par seed 76, 60, 73, 75, 77 → moyenne 72,20/80 (écart-type échantillon 6,98), min 60, max 77 ; E160 154, 127, 150, 153, 156 → moyenne 148,00/160 (écart-type 11,94), min 127, max 156 ; seed 2 sous 64/80.
2. fichiers — tools/n4_16_multiseed.py ; tools/tests/test_n4_16_multiseed.py ; work/n4-16-multiseed/ (preregistrement.md sha256 466cdc48…, seeds 2-5, determinisme, tests.log) ; reports/rapport-n4-17-multiseed.md ; reports/resultats-n4-17-multiseed.json.
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout : 4 seeds entraînés (800 pas, lot 4, lr 1e-4, terminateur, q28.pt, corpus 1264 paires) et évalués E80/E160 via eval_split.py ; python3 -m pytest -q tools/tests/test_n4_16_multiseed.py → 9 passed.
4. contrôle négatif — base q28 0/80 E80 et 0/160 E160 ; fuite 0 occurrence sur 1264 paires ; rejeu déterministe seed 2 : poids et sorties d'évaluation identiques (sha256 identiques) ; échec nommé : seed 2 = 60/80 (< 64/80, porte N4 ≥80 %) avec échecs notamment sur pont/vent/île (répétition, casses, parenthèses, guillemets, crochets).
5. ce qui pourrait le rendre faux — 5 seeds seulement, seed 1 réutilisé (RNG torch 1/random 0) alors que 2-5 suivent (s/s), variance d'optimisation/CUDA résiduelle, E80 = 80 paires (±1 exemple = ±1,25 point), un seul corpus et un seul jeu d'hyperparamètres, seed 2 sensible aux frontières greedy.
6. limites — non testé : autres corpus, couples lot/lr/pas, autres jeux E80/E160, généralisation zéro-shot, oubli catastrophique, calibration, latence ; E160 indicatif ; seed 1 non ré-entraîné.
7. prochaine action — traiter le négatif nommé (seed 2 sous porte) en étendant la mesure à d'autres hyperparamètres/corpus ou consigner la variance inter-seed comme borne empirique de N4.16 sans nouveau seuil.
8. diff d'état — N4.17 multi-seed N4.16 (5 seeds) : NEGATIF_N4_17_SEED_SOUS_64 — E80 moyenne 72.20/80 (ecart-type 6.98, min 60, max 77), E160 moyenne 148.00/160 (ecart-type 11.94) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires.
9. commit — aucun (pas de git add, aucun fichier existant modifié).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Inspect N4 tools and required files
- **T1** Check file sizes and existing reports
- **T1** Read training loop and constants in n4_diacritiques2
- **T1** Read multiseed helpers and training loop
- **T1** Check seeding in sft_natif and N4.16 outputs
- **T1** Read eval_split and N4.16 result JSON
- **T1** Read prereg, stats, aggregation and verdict logic
- **T1** Read report generation and existing multiseed tests
- **T1** Read sft_natif training loop and base evals
- **T1** Read remaining multiseed tests and N4.16 tests
- **T1** Read determinism, synthesis and report helpers
- **T1** Verify seed1 evals, leak check and base evals
- **T1** Write script header and constants
- **T1** Append helper functions and preregistration writer
- **T1** Append statistics and training loop
- **T1** Append eval, leak check and summarizer
- **T1** Append collection and aggregation functions
- **T1** Append verdict decision logic
- **T1** Append model comparison and determinism replay
- **T1** Append synthesis and status line builders
- **T1** Append table formatting helpers
- **T1** Append report text generator
- **T1** Append report writing and CLI, compile check
- **T1** Write preregistration and verify leak and seed1
- **T1** Run all 4 seeds and determinism on GPU 1
- **T1** Write first half of test file
- **T1** Append second half of test file
- **T1** Finish test file and check job progress
- **T1** Run non-report tests and check git status
- **T1** Compute exact standard deviations for test
- **T1** Fix test expectations and rerun light tests
- **T1** Add preregistration timestamp to synthesis
- **T1** Check training progress
- **T1** Check eval and determinism progress
- **T1** Regenerate report and inspect verdict aggregates
- **T1** Run all tests and inspect report header
- **T1** Save test log and summarize seed 2 failures

## 4. Mesures et résultats marquants

- **T1** `mot à ù du corpus. Volume identique à N4.13 : 784 + 8 règles × 30 × 2 = 1264`
- **T1** `# N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13`
- **T1** `> **Chiffre** : 76/80 exact (95,00 %) et préfixe 76/80 sur E80 ; E160 154/160 exact (96,25 %) préfixe 154/160 ; porte ≥ 80 % atteinte mais **baisse de 2 items vs N4.13 (78/80)** ; N4.11 73/80.`
- **T1** `> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors 49`
- **T1** `> **Verdict** : `NEGATIF_N4_16_BAISSE` — critère pré-enregistré gelé avant entraînement : porte ≥ 80 % exact E80 (≥ 64/80) ET pas de baisse vs N4.13 (≥ 78/80) ; 76/80 passe la porte mais baisse de 2 i`
- **T1** `- Critère gelé : porte `exact(E80) >= 64/80` (80 %) et pas de baisse vs N4.13 (`>= 78/80`), avec base q28 0/80, fuite 0 et sélection conforme ; positif `POSITIF_N4_16` seulement si `>= 78/80` ; sinon `
- **T1** `| Base q28 (non entraînée), E80 | 80 | 0/80 (0,00 %) | 0/80 (0,00 %) |`
- **T1** `| N4.16, E80 (critère) | 80 | **76/80 (95,00 %)** | **76/80 (95,00 %)** |`
- **T1** `| N4.16, E160 (indicatif) | 160 | **154/160 (96,25 %)** | **154/160 (96,25 %)** |`
- **T1** `| Référence N4.13, E80 | 80 | 78/80 (97,50 %) | 78/80 (97,50 %) |`
- **T1** `| Référence N4.11, E80 | 80 | 73/80 (91,25 %) | 73/80 (91,25 %) |`
- **T1** `| Ajout 8 règles × 30 × 2 casses | 480 paires | 480 paires (`par_regle` = 158 chacun) |`
- **T1** `"critere": "porte >= 80 % exact E80 (>= 64/80) et pas de baisse vs N4.13 (exact(E80) >= 78/80), base q28 0/80, fuite 0 ; sinon negatif nomme",`
- **T1** `f"(porte N4 existante >= 80,00 %), sans requalification.\n"`
- **T1** `0, 7775 MiB, 100 %`
- **T1** `1, 7463 MiB, 100 %`
- **T1** `.......                                                                  [100%]`
- **T1** `.........                                                                [100%]`
- **T1** `- **Chiffre** : exact(E80) moyenne **72.20/80** (90.25 %), écart-type (échantillon) 6.98, min 60/80, max 77/80 ; exact(E160) moyenne 148.00/160, écart-type 11.94, min 127/160, max 156/160 ; verdict `N`

