# Session 2de6ff1a — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `2de6ff1a-c145-4ed4-9ea5-58cb7b4ec26f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 13:14 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 30 |
| Appels d'outils | 56 |
| Fichiers touchés | 3 |
| Commandes | 18 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min maximum**. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).  OBJECTIF (suite N1 rôles/sous-chaînes, tous négatifs) : le décodeur greedy standard donne * … [2437 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min maximum**. **RÈGLE ANTI-DÉBORDEMENT** … [2717 caractères tronqués]

*56 appels d'outils.* Actions notables :

- bash — List sizes of target files
- bash — List functions in decoding tools
- bash — Check dirs, tests, and test data sample
- read
- bash — Find baseline eval references
- bash — List related reports and eval outputs
- bash — Inspect prior role/substring JSON summaries and tests
- bash — Locate test and model function definitions
- bash — Check GPU status and torch availability
- bash — Check timestamp and workspace status
- bash — Create work/n1-beam directory
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py`
- … et 25 autres

**Synthèse produite :**

⏵ 1. fait — NÉGATIF : beam RSN1 largeur 4 = 8/61 exact, F1 0,3733, parse 61/61 vs baseline 9/61, F1 0,4308.
2. fichiers — tools/n1_decodage_beam.py ; tools/tests/test_n1_decodage_beam.py ; reports/rapport-n1-decodage-beam.md ; reports/n1-decodage-beam.json ; work/n1-beam/.
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --limite 61 --largeur 4 → baseline 9/61 F1 0,4308 (39,3 s), beam 8/61 F1 0,3733 parse 61/61 (837,9 s, ×21,3), JSON strict.
4. contrôle négatif — 10 malformées + octets pièges refusés par le masque, déterminisme 3/3 identique, 61/61 valides/parsables, JSON strict OK ; aucun contrôle cassé.
5. ce qui pourrait le rendre faux — score cumulé brut sans normalisation de longueur (sorties plus courtes), largeur 4 seule, déterminisme sur 3 phrases, 1 checkpoint/61 phrases, contrôles syntaxiques non sémantiques.
6. limites — largeur 8, normalisation/reclassement, autres checkpoints/corpus et beam avec rôles/sous-chaînes non testés.
7. prochaine action — arrêter ce bras tel quel ; si relance, tester largeur 8 avec normalisation de longueur ou reclassement N meilleurs, puis élargir.
8. diff d'état — N1 neural : beam RSN1 largeur 4 négatif (8/61, F1 0,3733, parse 61/61 vs 9/61, F1 0,4308 ; 837,9 s) ; outils/JSON/rapport créés ; prochaine : largeur 8/normalisation ou abandon du bras beam.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py` | 1 | 11 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_beam.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md` | 1 | 3 |

### Commandes exécutées (échantillon)

- **T1** List sizes of target files
- **T1** List functions in decoding tools
- **T1** Check dirs, tests, and test data sample
- **T1** Find baseline eval references
- **T1** List related reports and eval outputs
- **T1** Inspect prior role/substring JSON summaries and tests
- **T1** Locate test and model function definitions
- **T1** Check GPU status and torch availability
- **T1** Check timestamp and workspace status
- **T1** Create work/n1-beam directory
- **T1** Compile tool and check leftover markers
- **T1** Run pure control checks
- **T1** Run new beam test and existing decode tests
- **T1** Run baseline and beam width 4 on GPU 1
- **T1** Check GPU usage and running beam job
- **T1** Inspect final JSON and outputs
- **T1** Compare exact matches between standard and beam
- **T1** Final validation of tests, JSON, report and files

## 4. Mesures et résultats marquants

- **T1** `reports/n1-neural-naturel.json:2728:  "resume": "N1 neural q28 sur texte naturel : meilleur exact 14,75 % (9/61) et F1 0,4375 sur les 61 réelles (init gabarits + mélange 16k : 9/61, F1 0,4308, gabarit`
- **T1** `reports/rapport-n1-neural-naturel.md:6:réelles et **14,75 % exact (9/61)** avec le meilleur compromis (init gabarits + mélange : F1 0,4308,`
- **T1** `reports/rapport-n1-neural-naturel.md:42:| **q28 nat_grand_continue_mix** (gab · 16 000 mix · 16k) | 22/500 · 4,4 % · 99,2 % · 0,247 | **9/61 · 14,75 %** · 100 % · **0,431** | **97,5 % / 97,5 %** |`
- **T1** `reports/rapport-n1-neural-naturel.md:52:- **Meilleur compromis final** : `q28_nat_grand_continue_mix_16000` (init gabarits + mélange) : exact réel61 **14,75 %** (9/61), F1 **0,431**, gabarits **97,5 /`
- **T1** `reports/rapport-n1-neural-naturel.md:61:`q28_nat_grand_continue_mix_16000` (gabarits 97,5/97,5 %, naturel F1 0,247, 61 réelles exact`
- **T1** `reports/n1-neural-decode.json:108: "verdict": "NÉGATIF : le décodage contraint garde parse 100 % mais perd 1 exact (8/61 vs 9/61) et baisse le F1 (0,373 vs 0,431) ; le beam largeur 2 reste à 8/61 (F1 `
- **T1** `0, 1044 MiB, 16384 MiB, 3 %`
- **T1** `1, 2 MiB, 16384 MiB, 0 %`
- **T1** `[still running after 600000ms; moved to background job bash-3185]`
- **T1** `0, 1045 MiB, 5 %`
- **T1** `1, 2743 MiB, 98 %`
- **T1** `4: - **Chiffre** : beam RSN1 largeur 4 : exact **8/61** (13,11 %), F1 faits **0,3733**, parse **61/61**`

