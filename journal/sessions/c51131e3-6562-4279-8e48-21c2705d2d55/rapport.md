# Session c51131e3 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c51131e3-6562-4279-8e48-21c2705d2d55` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 19:17 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 37 |
| Appels d'outils | 46 |
| Fichiers touchés | 0 |
| Commandes | 38 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. GPU 1 (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`) ; partagé avec un job N1 de fond (Si OOM, réessaie `CUDA_VISIBLE_DEVICES=0`).  OBJECTIF (suite N4.16) : N4.16 a … [2376 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2656 caractères tronqués]

*46 appels d'outils.* Actions notables :

- bash — List N4 diacritics files and inspect script structure
- bash — Check working dirs, file sizes, base checkpoint
- read
- bash — Find reports and N4.16 synthesis
- bash — Read N4.16 report and find variant mention
- bash — Find 3-form variant generation in diacritics scripts
- bash — Inspect rule definitions in N4.13 script
- bash — Search variant description across repo
- bash — Inspect coverage rules definitions
- bash — Read rules and forms generation in coverage tool
- bash — Check N4.17 report for N4.18 variant details
- bash — Inspect JSON variant field and existing test file
- bash — Read variant prose in N4.16 JSON
- bash — Read report generation and main CLI of N4.16
- … et 27 autres

**Synthèse produite :**

1. fait — N4.18 variante 1354 paires exécutée : 72/80 exact/préfixe E80 (90,00 %), 152/160 E160 (95,00 %), verdict NEGATIF_N4_18_BAISSE (−4 vs N4.16 76/80, −6 vs N4.13 78/80).
2. fichiers — tools/n4_diacritiques3.py ; tools/tests/test_n4_diacritiques3.py ; reports/rapport-n4-18-variante-1354.md ; reports/resultats-n4-18-variante-1354.json ; work/n4-diacritiques3/ (prereg sha256 66e8e7d5…, corpus sha256 a3c0cb44…).
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques3/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques3/q28-diacritiques-1354.pt` puis `eval_split.py` E80/E160 → 72/80 et 152/160 ; 5 tests pytest verts ; JSON strict validé.
4. contrôle négatif — base q28 non entraînée 0/80 exact (0/80 préfixe) ; fuite 0 (tenus train/base = 0 ; mots sélectionnés base/E80/E160 = 0/0/0) ; 1354 = 784 + 480 + 90 (+3 par mot gelés : `Mot` sous repète/maj/min) ; échecs E80 (8) sur `île` (`Île`, `ÊLE`) et `tour tour`.
5. ce qui pourrait le rendre faux — un seul seed/run, E80 = 80 paires (±1,25 pt), interprétation gelée unique des « 3 formes », 72/80 dans la variance N4.17 (60–77/80, moyenne 72,20), volume +90 non isolé de l'effet casse.
6. limites — non testé : autres seeds, autres définitions de « 3 formes », autres hyperparamètres/corpus, généralisation zéro-shot ; E160 indicatif.
7. prochaine action — ne pas requalifier ; si poursuite, multi-seed même corpus ou pré-enregistrer une définition alternative des 3 formes.
8. diff d'état — N4.18 variante 1354 exécutée : 72/80 E80, 152/160 E160, NEGATIF_N4_18_BAISSE (−4 vs N4.16, −6 vs N4.13) ; base 0/80, fuite 0 ; fiche reports/rapport-n4-18-variante-1354.md ; prochaine action : multi-seed même corpus ou autre définition gelée.
9. commit — aucun (aucun git add, aucun fichier existant modifié).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List N4 diacritics files and inspect script structure
- **T1** Check working dirs, file sizes, base checkpoint
- **T1** Find reports and N4.16 synthesis
- **T1** Read N4.16 report and find variant mention
- **T1** Find 3-form variant generation in diacritics scripts
- **T1** Inspect rule definitions in N4.13 script
- **T1** Search variant description across repo
- **T1** Inspect coverage rules definitions
- **T1** Read rules and forms generation in coverage tool
- **T1** Check N4.17 report for N4.18 variant details
- **T1** Inspect JSON variant field and existing test file
- **T1** Read variant prose in N4.16 JSON
- **T1** Read report generation and main CLI of N4.16
- **T1** Search docs for variant spec and check train metadata
- **T1** Read remaining N4.16 tests for patterns
- **T1** Search earlier N4 reports for variant wording
- **T1** Check multiseed script conventions
- **T1** Check N4 analogy rules for extra rule definitions
- **T1** Check selected 30 words and GPU status
- **T1** Write first part of N4.18 script
- **T1** Append corpus generation and controls
- **T1** Append pre-registration text writer
- **T1** Append preparer stage
- **T1** Append training and eval launcher
- **T1** Append verdict and evaluation stage
- **T1** Append strict JSON report generator
- **T1** Finish script and run pre-registration prep
- **T1** Verify prereg hash and train variant on GPU1
- **T1** Inspect frozen preregistration
- **T1** Write first half of tests
- **T1** Append verdict/report tests and run pytest
- **T1** Locate failing assertion in corpus test
- **T1** Fix per-rule counts in test and rerun
- **T1** Evaluate base and trained model on E80 and E160
- **T1** Extract results, failures, controls from synthesis
- **T1** Generate strict JSON report and rerun tests
- **T1** Collect hashes and timings for the fiche
- **T1** Write verdict fiche and final test check

## 4. Mesures et résultats marquants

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
- **T1** `- Variante « + 3 formes par mot = + 90 paires → 1354 paires » documentée mais non exécutée (volume 1264 conservé pour comparabilité stricte avec N4.13 ; N4.13 = 8 règles × 30 × 2 casses, pas ×3).`
- **T1** `1:# N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13`
- **T1** `4:> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors `
- **T1** `70:- Variante « + 3 formes par mot = + 90 paires → 1354 paires » documentée mais non exécutée (volume 1264 conservé pour comparabilité stricte avec N4.13 ; N4.13 = 8 règles × 30 × 2 casses, pas ×3).`
- **T1** `Corpus augmenté = 784 paires N4.11 conservées + 8 règles × 30 mots × 2 casses`
- **T1** `work/n4-diacritiques2/preregistrement.md:24:- Note de volume : N4.13 = 784 + 8 règles × 30 × 2 casses = 1264 paires. La variante « + 3 formes par mot = + 90 paires → 1354 paires » est documentée mais `
- **T1** `"""8 règles × 49 mots vus × 2 casses = 784 paires, mélangées avec Random(graine)."""`
- **T1** `"""Évaluation sur les mots tenus (10 mots × 8 règles = 80, ou 160 si deux casses)."""`
- **T1** `- **Chiffre** : exact(E80) moyenne **72.20/80** (90.25 %), écart-type (échantillon) 6.98, min 60/80, max 77/80 ; exact(E160) moyenne 148.00/160, écart-type 11.94, min 127/160, max 156/160 ; verdict `N`
- **T1** `- Critère gelé : descriptif (moyenne, écart-type échantillon, min/max E80 et E160), aucun seuil sur la moyenne ; négatif nommé `NEGATIF_N4_17_SEED_SOUS_64` si un seed < 64/80 (porte N4 ≥ 80 %) ; posit`
- **T1** `Verdict `NEGATIF_N4_17_SEED_SOUS_64` — NEGATIF_N4_17_SEED_SOUS_64 : seed(s) [2] sous 64/80 (moyenne E80 72.20/80, ecart-type 6.98). Moyenne E80 = 72.20/80 (90.25 %), écart-type échantillon = 6.98, min`
- **T1** `reports/rapport-n1-neural-naturel-10x.md:20:  apostrophes ASCII ; **20 398 rôles (12,37 %)**, 4 633 formes, 32 cibles, **24 437 faits`
- **T1** `reports/rapport-n4-16-diacritiques-ile.md:4:> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception doc`
- **T1** `reports/rapport-n4-16-diacritiques-ile.md:70:- Variante « + 3 formes par mot = + 90 paires → 1354 paires » documentée mais non exécutée (volume 1264 conservé pour comparabilité stricte avec N4.13 ; N4`
- **T1** `reports/rapport-n4-13-diacritiques.md:4:> **Dispositif** : corpus N4.11 784 paires + 8 règles × 30 mots accentués × 2 casses = 480 paires (1264 paires, graine 0, ajout mélangé par `random.Random(0)` p`
- **T1** `reports/rapport-n4-16-diacritiques-ile.md:58:| Ajout 8 règles × 30 × 2 casses | 480 paires | 480 paires (`par_regle` = 158 chacun) |`
- **T1** `reports/rapport-n4-9-regles-analogues.md:44:| corpus N4.10 A | 1 176 paires : `Répète`, `Écris deux fois`, `Écris en capitales`→MAJ, `Écris en bas de casse`→min (49 mots × 2 casses × 3) |`
- **T1** `reports/resultats-n4-regles-analogues.json:637:   "variante_A": "work/n4-analogie/consignes_train_n410_analogieA.jsonl — 1176 paires : Répète, Écris deux fois, Écris en capitales, Écris en bas de cass`
- **T1** `work/n4-diacritiques2/preregistrement.md:7:(8 règles × 30 × 2 casses = 480 paires ; volume total identique à N4.13 = 1264 paires)`
- **T1** `work/n4-diacritiques2/preregistrement.md:22:- Ajout : 480 paires (8 règles × 30 mots × 2 casses), mélangées avec `random.Random(0)`, puis concaténées à la base.`
- **T1** `work/n4-diacritiques/preregistrement.md:6:L'ajout au corpus N4.11 de 30 mots accentués supplémentaires (8 règles × 30 × 2 casses`
- **T1** `SEUIL_EXACT_N = 64  # porte N4 existante (>= 64/80, 80 %), pas un nouveau seuil`
- **T1** `0, 7774 MiB, 16384 MiB, 100 %`
- **T1** `1, 4309 MiB, 16384 MiB, 99 %`
- **T1** `La variante 1354 paires de N4.16 (mêmes 30 mots accentués dont `î`, mêmes 8 règles × 30 × 2 casses = 480 paires, plus 3 paires supplémentaires par mot = 90 paires) atteint-elle exact(E80) >= 78/80 (>=`
- **T1** `- Les 480 paires des 8 règles × 30 mots × 2 casses (minuscule, MAJUSCULE) sont inchangées ; l'ensemble 480 + 90 = 570 paires est mélangé avec `random.Random(0)` puis concaténé à la base N4.11 (784 pai`
- **T1** `- Ajout : 570 paires  (480 paires 8 règles × 30 × 2 casses + 90 paires +3 formes par mot), mélangées avec `random.Random(0)`, puis concaténées à la base.`
- **T1** `- **Positif** `POSITIF_N4_18` si et seulement si `exact(E80) >= 78/80` (>= N4.13 78/80, donc porte >= 80 % atteinte) et contrôles valides.`
- **T1** `.....                                                                    [100%]`
- **T1** `{"e80_exact": "72/80", "e160_exact": "152/160", "verdict": "NEGATIF_N4_18_BAISSE : exact(E80) = 72/80 (90.00 %) < N4.13 78/80 (N4.16 76/80)"}`
- **T1** `{"rapport": "reports/resultats-n4-18-variante-1354.json", "verdict": "NEGATIF_N4_18_BAISSE : exact(E80) = 72/80 (90.00 %) < N4.13 78/80 (N4.16 76/80)"}`

