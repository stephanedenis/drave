# Session 43dfce04 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `43dfce04-2a40-42f9-a4d6-febe5840ee03` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 13:01 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 15 |
| Appels d'outils | 20 |
| Fichiers touchés | 0 |
| Commandes | 20 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).  OBJECTIF (suite N4.13/N4.15) : N4.13 a ajouté 30 mots accentués ×3 au corpus N4.11 et obtenu **78/80 ex … [2557 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2837 caractères tronqués]

*20 appels d'outils.* Actions notables :

- bash — List repo, N4 scripts, reports, work dirs
- bash — Inspect n4_diacritiques.py functions and args
- bash — Read n4_diacritiques.py header lines 1-80
- bash — Read N4.13/N4.15 report excerpts and JSON keys
- bash — Read selection/generation functions lines 80-195
- bash — Read preparation/training/eval functions
- bash — Read selection/preregistration lines 195-275
- bash — Read evaluation/report/main lines 450-618
- bash — Inspect seed handling in multiseed and sft_natif
- bash — Inspect N4.13 tests and rule definitions
- bash — Explore accent candidates and leak counts
- bash — Check ù words in both corpora and len-2 accented
- bash — Simulate stratified 30-word selection
- bash — Simulate selection excluding N4.13 substring overlaps
- … et 6 autres

**Synthèse produite :**

⏵ Lecture de sft_natif.py pour confirmer les graines internes

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List repo, N4 scripts, reports, work dirs
- **T1** Inspect n4_diacritiques.py functions and args
- **T1** Read n4_diacritiques.py header lines 1-80
- **T1** Read N4.13/N4.15 report excerpts and JSON keys
- **T1** Read selection/generation functions lines 80-195
- **T1** Read preparation/training/eval functions
- **T1** Read selection/preregistration lines 195-275
- **T1** Read evaluation/report/main lines 450-618
- **T1** Inspect seed handling in multiseed and sft_natif
- **T1** Inspect N4.13 tests and rule definitions
- **T1** Explore accent candidates and leak counts
- **T1** Check ù words in both corpora and len-2 accented
- **T1** Simulate stratified 30-word selection
- **T1** Simulate selection excluding N4.13 substring overlaps
- **T1** Search for three-forms mention and N4 status
- **T1** Read rest of N4.13 tests and synthesis
- **T1** Read remaining N4.13 tests
- **T1** Check GPU status and required files
- **T1** Read training script seed and loop details
- **T1** Read evaluation script

## 4. Mesures et résultats marquants

- **T1** `Corpus augmenté = 784 paires N4.11 conservées + 8 règles × 30 mots × 2 casses`
- **T1** `# N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80`
- **T1** `> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence N4.11 73/80 (91,25 %), gain +5 items ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96`
- **T1** `> **Dispositif** : corpus N4.11 784 paires + 8 règles × 30 mots accentués × 2 casses = 480 paires (1264 paires, graine 0, ajout mélangé par `random.Random(0)` puis concaténé), fuite 0 ; sélection déte`
- **T1** `| Base q28 (non entraînée), E80 | 80 | 0/80 (0,00 %) | 0/80 (0,00 %) |`
- **T1** `| N4.13, E80 (critère) | 80 | **78/80 (97,50 %)** | **78/80 (97,50 %)** |`
- **T1** `| N4.13, E160 (indicatif) | 160 | 153/160 (95,62 %) | 154/160 (96,25 %) |`
- **T1** `| Référence N4.11, E80 | 80 | 73/80 (91,25 %) | 73/80 (91,25 %) |`
- **T1** `- **Chiffre** : exact(E80) moyenne = **75.00/80** (93.75 %), écart-type (échantillon) 2.55, min 72/80, max 78/80 ; exact(E160) moyenne = 146.60/160 (91.62 %), écart-type 4.22, min 142/160, max 153/160`
- **T1** `| 1 | 1/0 | 78/80 (97.50 %) | 153/160 (95.62 %) | N4.13 (tools/sft_natif.py, évaluation existante) |`
- **T1** `| 2 | 2/2 | 73/80 (91.25 %) | 146/160 (91.25 %) | N4.14 (tools/n4_seed2.py, évaluation existante) |`
- **T1** `| 3 | 3/3 | 72/80 (90.00 %) | 144/160 (90.00 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |`
- **T1** `| 4 | 4/4 | 77/80 (96.25 %) | 148/160 (92.50 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |`
- **T1** `| 5 | 5/5 | 75/80 (93.75 %) | 142/160 (88.75 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |`
- **T1** `| E80 | 80 | 75.00/80 | 2.55 (2.28) | 93.75 % | 72/80 – 78/80 |`
- **T1** `| E160 | 160 | 146.60/160 | 4.22 (3.77) | 91.62 % | 142/160 – 153/160 |`
- **T1** `"""8 règles × n mots × 2 casses, mélangées avec Random(graine)."""`
- **T1** `"L'ajout au corpus N4.11 de 30 mots accentués supplémentaires (8 règles × 30 × 2 casses",`
- **T1** `f"(référence N4.11 = 73/80 = 91,25 %), avec contrôle base q28 = 0/80 et fuite = 0.",`
- **T1** `- `eval_tenus_deux_casses.jsonl` (8 règles × 10 mots × 2 casses = 160 paires) ;`
- **T1** `- `eval_vus_canonique.jsonl` (8 règles × 49 mots vus = 392 paires, témoin positif).`
- **T1** `47:- **N4.11–N4.15 — consignes courtes (18/12).** 8 règles couvertes, mots tenus exclus : **N4.11 73/80 (91,25 %)** ; **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80) ; **N4.13 diacritiques 78/80 (97,`
- **T1** `79:**N** : N1 neural corpus/contrastif (seuil 50 %/F1 0,5 non atteint) ; N2 porte propre 2,6835 et palier 1 v4 (34 M RoPE évalué, refusé R2) ; **N4.11 73/80**, **N4.12 robuste** (34 M 66/80 ; 1 200 pa`
- **T1** `0, Quadro RTX 5000, 1115 MiB, 16384 MiB, 3 %`
- **T1** `1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %`

