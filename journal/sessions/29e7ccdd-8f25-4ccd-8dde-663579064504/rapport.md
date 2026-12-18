# Session 29e7ccdd — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `29e7ccdd-8f25-4ccd-8dde-663579064504` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 18:57 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 10 |
| Appels d'outils | 12 |
| Fichiers touchés | 0 |
| Commandes | 12 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`) ; pas de gros JSON. GPU 1 (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`) ; le GPU1 tourne aussi un job N1 de fond : si OOM, réessaie sur `CUDA_VISIBLE_DEVICES=0` (N2 en fon … [2593 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par b … [2873 caractères tronqués]

*12 appels d'outils.* Actions notables :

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

**Synthèse produite :**

⏵ Lecture des fonctions déterminisme et synthèse de n4_multiseed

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

