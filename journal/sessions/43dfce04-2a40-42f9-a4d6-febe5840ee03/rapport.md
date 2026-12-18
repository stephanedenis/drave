# Session 43dfce04 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `43dfce04-2a40-42f9-a4d6-febe5840ee03` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 13:01 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 42 |
| Appels d'outils | 53 |
| Fichiers touchés | 3 |
| Commandes | 34 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).  OBJECTIF (suite N4.13/N4.15) : N4.13 a ajouté 30 mots accentués ×3 au corpus N4.11 et obtenu **78/80 ex … [2557 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2837 caractères tronqués]

*53 appels d'outils.* Actions notables :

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
- … et 39 autres

**Synthèse produite :**

⏵ 1. fait — N4.16 76/80 exact E80 (95,00 %), E160 154/160 (96,25 %), base 0/80, fuite 0 ; verdict pré-enregistré NEGATIF_N4_16_BAISSE (porte ≥80 % atteinte mais baisse de 2 items vs N4.13 78/80).
2. fichiers — tools/n4_diacritiques2.py, tools/tests/test_n4_diacritiques2.py, reports/rapport-n4-16-diacritiques-ile.md, reports/resultats-n4-16-diacritiques-ile.json, work/n4-diacritiques2/ (aucun existant modifié).
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques2/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques2/q28-diacritiques-ile.pt puis work/n4-sft-142m/eval_split.py --device cuda → E80 76/80, E160 154/160, 7 tests pytest verts, JSON strict OK.
4. contrôle négatif — base q28 non entraînée 0/80 exact ; fuite 0 : tenus absents train augmenté/base N4.11, 30 mots sélectionnés absents base/E80/E160.
5. ce qui pourrait le rendre faux — un seul seed (torch 1/random 0), un seul couple lot/lr, un seul run, E80 = 80 paires (1 item = 1,25 point), sélection orientée î et accents requis = risque de sur-ajustement ; 4 échecs E80 dont maj/min/crochets île et min FORÊT.
6. limites — non testé : multi-seed, autres hyperparamètres, variante +90 paires = 1354 documentée non exécutée, généralisation zéro-shot, autres jeux.
7. prochaine action — ne pas requalifier ; tester séparément la variante 1354 paires ou un multi-seed dédié pré-enregistré.
8. diff d'état — en-cours (suggéré, non édité) : « N4.16 diacritiques île : NEGATIF_N4_16_BAISSE, E80 76/80 (95 %) vs N4.13 78/80, E160 154/160, base 0/80, fuite 0 ; 3 mots î, 1264 paires, 1 seed ; prochaine : variante 1354 ou multi-seed dédiée. »
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py` | 1 | 11 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-16-diacritiques-ile.md` | 1 | 0 |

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
- **T1** Check selected words occurrence in base and eval sets
- **T1** Check preregistered criteria wording in reports
- **T1** Compile new script to check syntax
- **T1** Run N4.16 preparation and preregistration
- **T1** Rerun N4.16 preparation after fix
- **T1** Run N4.16 preparation after path fix
- **T1** Train N4.16 model on GPU 1
- **T1** Inspect N4.16 preregistration file
- **T1** Evaluate N4.16 model on E80 and E160
- **T1** Summarize N4.16 eval results and failures
- **T1** Run N4.16 unit tests before JSON report
- **T1** Save tests log and generate strict JSON report
- **T1** Extract final hashes, timestamps, and metrics
- **T1** Final validation of tests, strict JSON, report, git status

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
- **T1** `reports/rapport-n4-11-couverture-regles.md:1:# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus`
- **T1** `reports/rapport-n4-11-couverture-regles.md:2:> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).`
- **T1** `reports/rapport-n4-11-couverture-regles.md:7:> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregistrement.md`, sha256 `ac90f2991c22088`
- **T1** `reports/rapport-n4-11-couverture-regles.md:56:1. **Porte principale** : **exact ≥ 80 % sur `E80`** (soit ≥ 64/80), évaluation greedy 32 octets,`
- **T1** `reports/rapport-n4-11-couverture-regles.md:117:| **Global E80** | **73/80 = 91,25 %** | **73/80 = 91,25 %** | 7 échecs, tous sur mots accentués (`forêt`, `désert`, `île`) |`
- **T1** `reports/rapport-n4-11-couverture-regles.md:146:- **Porte atteinte** sur ce split par donnée : **73/80 = 91,25 % exact** (≥ 80 % pré-enregistré),`
- **T1** `reports/rapport-n4-13-diacritiques.md:2:> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence N4.11 73/80 (91,25 %), gain +5 items ; E160 indicatif 153/`
- **T1** `reports/rapport-n4-13-diacritiques.md:28:| N4.13, E80 (critère) | 80 | **78/80 (97,50 %)** | **78/80 (97,50 %)** |`
- **T1** `reports/rapport-n4-13-diacritiques.md:30:| Référence N4.11, E80 | 80 | 73/80 (91,25 %) | 73/80 (91,25 %) |`
- **T1** `reports/rapport-n4-15-multiseed.md:25:| 2 | 2/2 | 73/80 (91.25 %) | 146/160 (91.25 %) | N4.14 (tools/n4_seed2.py, évaluation existante) |`
- **T1** `(8 règles × 30 × 2 casses = 480 paires ; volume total identique à N4.13 = 1264 paires)`
- **T1** `- Ajout : 480 paires (8 règles × 30 mots × 2 casses), mélangées avec `random.Random(0)`, puis concaténées à la base.`
- **T1** `- Note de volume : N4.13 = 784 + 8 règles × 30 × 2 casses = 1264 paires. La variante « + 3 formes par mot = + 90 paires → 1354 paires » est documentée mais non exécutée, afin de conserver volume et pr`
- **T1** `- **Porte** : `exact(E80) >= 80 %` soit `>= 64/80` (même porte que N4.11), avec contrôle base q28 = 0/80 et fuite = 0.`
- **T1** `- **Positif** `POSITIF_N4_16` si et seulement si `exact(E80) >= 78/80` (donc porte ≥ 80 % atteinte et aucune baisse vs N4.13), base q28 0/80 et fuite 0.`
- **T1** `{"e80_exact": "76/80", "verdict": "NEGATIF_N4_16_BAISSE : exact(E80) = 76/80 (95.00 %) < N4.13 78/80 — baisse par rapport à N4.13 malgré porte ≥ 80 %"}`
- **T1** `.......                                                                  [100%]`
- **T1** `{"rapport": "reports/resultats-n4-16-diacritiques-ile.json", "verdict": "NEGATIF_N4_16_BAISSE : exact(E80) = 76/80 (95.00 %) < N4.13 78/80 — baisse par rapport à N4.13 malgré porte ≥ 80 %"}`
- **T1** `verdict {'code': 'NEGATIF_N4_16_BAISSE', 'positif': False, 'negatif_nomme': 'NEGATIF_N4_16_BAISSE', 'libelle': 'NEGATIF_N4_16_BAISSE : exact(E80) = 76/80 (95.00 %) < N4.13 78/80 — baisse par rapport à`
- **T1** `# N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13`
- **T1** `> **Chiffre** : 76/80 exact (95,00 %) et préfixe 76/80 sur E80 ; E160 154/160 exact (96,25 %) préfixe 154/160 ; porte ≥ 80 % atteinte mais **baisse de 2 items vs N4.13 (78/80)** ; N4.11 73/80.`
- **T1** `> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors 49`
- **T1** `> **Verdict** : `NEGATIF_N4_16_BAISSE` — critère pré-enregistré gelé avant entraînement : porte ≥ 80 % exact E80 (≥ 64/80) ET pas de baisse vs N4.13 (≥ 78/80) ; 76/80 passe la porte mais baisse de 2 i`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 736, in <module>     main()     ~~~~^^   File "/home/stephane/Data1
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 737, in <module>     main()     ~~~~^^   File "/home/stephane/Data1

