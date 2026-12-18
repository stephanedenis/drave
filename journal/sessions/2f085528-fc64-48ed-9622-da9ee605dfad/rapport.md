# Session 2f085528 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `2f085528-fc64-48ed-9622-da9ee605dfad` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:52 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 29 |
| Appels d'outils | 32 |
| Fichiers touchés | 2 |
| Commandes | 17 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`sed`/`grep`, `grep -n 'def '`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).  OBJECTIF (suite N4.13) : la recette N4.13 (`tools/n4_diacritiques.py` — inspecte seulement `grep -n … [2185 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2465 caractères tronqués]

*32 appels d'outils.* Actions notables :

- todo_write
- bash — Inspecter les tools et fichiers N4
- bash — Lire tools/sft_natif.py
- bash — Lire work/n4-sft-142m/eval_split.py
- bash — Lire entrainer/lancer_eval/decider dans n4_diacritiques.py
- bash — Lire constantes de n4_diacritiques.py
- bash — Inspecter évaluations N4.13 existantes
- bash — Vérifier format fuite, E80, manifeste, état git
- bash — Lire pré-enregistrement N4.13 et état GPU
- bash — Vérifier signature de verifier_fuite et manifeste
- bash — Lire clés sélection manifeste
- bash — Voir style des tests légers existants
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_seed2.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_seed2.py`
- … et 18 autres

**Synthèse produite :**

⏵ 1. fait — seed=2 tient 73/80 exact sur E80 (91,25 %, POSITIF_N4_14_SEED2 ≥ 64/80) ; E160 146/160 ; seed=1 78/80 (delta -5).
2. fichiers — tools/n4_seed2.py, tools/tests/test_n4_seed2.py, work/n4-seed2/, reports/rapport-n4-14-seed2.md, reports/resultats-n4-14-seed2.json.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_seed2.py --etape tout` → 73/80 E80, 146/160 E160, 6 tests passent.
4. contrôle négatif — base q28 0/80 (E160 0/160) et fuite 0 occurrence sur 1264 paires ; 7 échecs E80 seed=2 (mot tenu « île »).
5. ce qui pourrait le rendre faux — non-déterminisme d'optimisation/CUDA, variance entre seeds non bornée par un seul second seed, petits jeux (±1 exemple = ±1,25 point).
6. limites — non testé : plus de deux seeds, autres couples lot/lr ou pas, autres corpus/jeux, généralisation zéro-shot, oubli catastrophique ; comparaison seed=1 réutilise l'éval N4.13.
7. prochaine action — répéter le protocole pré-enregistré sur 3–5 seeds supplémentaires et reporter moyenne/écart-type de l'exact E80.
8. diff d'état — N4.14 seed=2 : POSITIF_N4_14_SEED2 — E80 73/80 (91,25 %), base 0/80, fuite 0, seed=1 78/80 ; deux seeds seulement, pas preuve multi-seed complète.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_seed2.py` | 1 | 11 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_seed2.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Inspecter les tools et fichiers N4
- **T1** Lire tools/sft_natif.py
- **T1** Lire work/n4-sft-142m/eval_split.py
- **T1** Lire entrainer/lancer_eval/decider dans n4_diacritiques.py
- **T1** Lire constantes de n4_diacritiques.py
- **T1** Inspecter évaluations N4.13 existantes
- **T1** Vérifier format fuite, E80, manifeste, état git
- **T1** Lire pré-enregistrement N4.13 et état GPU
- **T1** Vérifier signature de verifier_fuite et manifeste
- **T1** Lire clés sélection manifeste
- **T1** Voir style des tests légers existants
- **T1** Compiler n4_seed2.py et vérifier pytest
- **T1** Lancer les tests légers N4.14
- **T1** Tester, entraîner seed=2 et évaluer sur GPU 1
- **T1** Inspecter clés des résultats d'évaluation
- **T1** Générer le rapport N4.14 et relancer les tests
- **T1** Contrôler artefacts N4.14 et rapport

## 4. Mesures et résultats marquants

- **T1** `Corpus augmenté = 784 paires N4.11 conservées + 8 règles × 30 mots × 2 casses`
- **T1** `L'ajout au corpus N4.11 de 30 mots accentués supplémentaires (8 règles × 30 × 2 casses`
- **T1** `- **Positif** si et seulement si `exact(E80) > 73/80` strictement (référence N4.11 = 73/80 = 91,25 %), avec contrôle base q28 = 0/80 et fuite = 0.`
- **T1** `..F..s                                                                   [100%]`
- **T1** `.....s                                                                   [100%]`
- **T1** `{"verdict": {"code": "POSITIF_N4_14_SEED2", "positif": true, "negatif_nomme": null, "libelle": "POSITIF_N4_14_SEED2 : exact(E80) seed=2 = 73/80 (91.25 %) >= 64/80 (80,00 %)", "critere": "exact(E80) se`
- **T1** `......                                                                   [100%]`
- **T1** `**Verdict** : `POSITIF_N4_14_SEED2` — E80 seed=2 = **73/80 (91.25 %)**, E160 =`
- **T1** `146/160 (91.25 %), seuil pré-enregistré 64/80.`
- **T1** `- E80 : seed=2 73/80 (91.25 %) vs seed=1 78/80`
- **T1** `(97.50 %) ; delta -5.`
- **T1** `- E160 (indicatif) : seed=2 146/160 (91.25 %) vs seed=1`
- **T1** `- Préfixe E80 seed=2 : 73/80 (91.25 %).`
- **T1** `| repete | 9/10 | 90.00 % |`
- **T1** `| maj | 9/10 | 90.00 % |`
- **T1** `| min | 9/10 | 90.00 % |`
- **T1** `| deux | 9/10 | 90.00 % |`
- **T1** `| parentheses | 10/10 | 100.00 % |`
- **T1** `| guillemets | 9/10 | 90.00 % |`
- **T1** `| crochets | 9/10 | 90.00 % |`
- **T1** `| trois_fois | 9/10 | 90.00 % |`
- **T1** `- Comparaison seed=1 : 78/80 (97,50 %), positif N4.13 ; seed=2 ci-dessus.`
- **T1** `N4.14 seed=2 : POSITIF_N4_14_SEED2 — E80 73/80 (91.25 %), base 0/80, fuite 0, seed=1 78/80 ; deux seeds seulement, pas preuve multi-seed complète.`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : ..F..s                                                                   [100%] =================================== FAILURES =================================== ________________ test_preregistre_une_f
- **T1** : .....s                                                                   [100%] 5 passed, 1 skipped in 1.73s {"chemin": "work/n4-seed2/preregistrement.md", "sha256": "d0097b649f6381a7a90b13c599318783f

