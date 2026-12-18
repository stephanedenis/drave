# Session 28a700c4 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `28a700c4-7d6d-447d-8127-67fa45404823` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:19 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 28 |
| Appels d'outils | 37 |
| Fichiers touchés | 3 |
| Commandes | 25 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome très bornée, échéance 45 min, contexte léger (ne lis PAS de gros rapports en entier : 60 premières lignes maximum par fichier).  OBJECTIF : sur N1 neural, tester si restreindre le décodage aux **rôles connus** (vocabulaire neutre des rôles de N1 surface, ex. sujet/objet/agent/… — découvre-le dans `tools/modele_natif_3n … [2600 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome très bornée, échéance 45 min, contexte l … [2880 caractères tronqués]

*37 appels d'outils.* Actions notables :

- bash — List checkpoints and test data files
- read
- bash — Inspect real test set and checkpoints
- bash — Find role vocabulary and check GPU status
- bash — Extract role vocabulary from real test set
- bash — Hash checkpoints and list tests
- bash — Inspect role vocabulary and parser
- bash — Read existing decode tests and data paths
- bash — Inspect checkpoint metadata and GPU usage
- bash — Compute full normalized role vocabulary
- bash — Check roles in training corpus of decode checkpoint
- bash — Inspect old corpus directory
- bash — Inspect baseline eval and decode report JSON
- bash — Locate real test files and usage
- … et 20 autres

**Synthèse produite :**

⏵ 1. fait — négatif nommé : greedy standard 9/61 exact, F1 0,4308 ; rôles connus 8/61, F1 0,3730 ; rôles+octets entrée 8/61, F1 0,3730 ; masque modifie 39/61 sorties sans gagner.
⏵ 2. fichiers — `tools/n1_decodage_roles.py`, `tools/tests/test_n1_decodage_roles.py`, `reports/rapport-n1-decodage-roles.md`, `reports/n1-decodage-roles.json`, `work/n1-roles/`.
⏵ 3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_roles.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --modes standard,roles,roles_octets --limite 61 --json reports/n1-decodage-roles.json --sorties-dir work/n1-roles` → standard 9/61, F1 0,4308 (39,3 s) ; roles 8/61, F1 0,3730 (34,2 s) ; roles_octets 8/61, F1 0,3730 (34,3 s) ; sha256 modèle `6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252`.
⏵ 4. contrôle négatif — rôles `sujet`, `objet`, `role_inconnu`, `agentx` refusés ; 12 chaînes malformées refusées ; JSON strict refuse `NaN`/`Infinity`/`-Infinity` ; test `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/tests/test_n1_decodage_roles.py` OK.
⏵ 5. ce qui pourrait le rendre faux — vocabulaire large de 25 rôles (variantes accentuées et normalisées) ; le greedy standard parse déjà 61/61, donc le masque ne répare rien et dévie le choix ; vocabulaire normalisé 22 ou autre checkpoint non testé.
⏵ 6. limites — un seul checkpoint, 61 phrases réelles brutes (`work/n1-naturel-10x/test_reel_64_norm.jsonl` non rejoué), pas de beam/reranking/réentraînement, contrainte forme/cible limitée à l'alphabet d'octets, pas de sous-chaînes exactes.
⏵ 7. prochaine action — ne pas imposer le masque de rôles par défaut ; tester reclassement par score/perte structurée ou contrainte de sous-chaînes exactes sur checkpoint normalisé.
⏵ 8. diff d'état — ligne pour en-cours (≤ 60 mots) : « N1 décodage par rôles : négatif nommé — masque de rôles connus 8/61 exact F1 0,3730 vs greedy standard 9/61 F1 0,4308 (61 réelles, q28_nat_grand_continue_mix_16000.pt, sans réentraînement) ; contrainte d'octets entrée sans effet ; ne pas imposer le masque. »
⏵ 9. commit — aucun.
⏵ 10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-roles.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List checkpoints and test data files
- **T1** Inspect real test set and checkpoints
- **T1** Find role vocabulary and check GPU status
- **T1** Extract role vocabulary from real test set
- **T1** Hash checkpoints and list tests
- **T1** Inspect role vocabulary and parser
- **T1** Read existing decode tests and data paths
- **T1** Inspect checkpoint metadata and GPU usage
- **T1** Compute full normalized role vocabulary
- **T1** Check roles in training corpus of decode checkpoint
- **T1** Inspect old corpus directory
- **T1** Inspect baseline eval and decode report JSON
- **T1** Locate real test files and usage
- **T1** Check data path existence and report details
- **T1** Find unnormalized real test file variants
- **T1** Inspect n1_neural_rsn role normalization
- **T1** Compare raw and normalized real test roles
- **T1** List exact role vocabulary from training data
- **T1** Compute union role vocabulary
- **T1** Run fast unit tests for role automaton
- **T1** Run fast unit tests for role automaton
- **T1** Run full decoding comparison on 61 real sentences
- **T1** Check working tree status
- **T1** Compare mode outputs and strict JSON
- **T1** Final validation of tests, JSON strict, and file scope

## 4. Mesures et résultats marquants

- **T1** `0, 1057 MiB, 16384 MiB, 5 %`
- **T1** `1, 2 MiB, 16384 MiB, 0 %`
- **T1** `NÉGATIF : le décodage contraint garde parse 100 % mais perd 1 exact (8/61 vs 9/61) et baisse le F1 (0,373 vs 0,431) ; le beam largeur 2 reste à 8/61 (F1 0,378) et coûte ~2× plus longtemps. La grammair`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr]   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py", line 27     b"RSN1|qualité=qui dort sur le toit>réveille\n",     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

