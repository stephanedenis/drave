# Session a619f656 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a619f656-2491-44a5-ac0a-d1fb07c00e6a` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:39 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 44 |
| Appels d'outils | 50 |
| Fichiers touchés | 3 |
| Commandes | 38 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris les fichiers par blocs ≤ 80 lignes (append/edits), exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`sed`/`grep`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).  OBJECTIF (suite N4.11/N4.12) : les 7 échecs de N4.11 sur E80 sont tous des mots accentués … [2874 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris les … [3154 caractères tronqués]

*50 appels d'outils.* Actions notables :

- bash — Lister les répertoires et vérifier GPU
- bash — Compter lignes des fichiers clés
- read
- bash — Lister les répertoires de travail N4
- bash — Lire début du générateur de consignes
- bash — Inspecter formats et logs N4.11/N4.12
- bash — Lire suite du générateur de consignes
- bash — Inspecter rapports N4.11/N4.12 et corpus
- bash — Lire test et JSON N4.11
- bash — Lire suite générateur N4.11
- bash — Lire fin du générateur N4.11
- bash — Extraire les échecs N4.11
- bash — Analyser mots vus et mots accentués du corpus
- bash — Lister les 7 échecs N4.11 par règle
- … et 33 autres

**Synthèse produite :**

⏵ 1. fait — N4.13 positif pré-enregistré : exact E80 = 78/80 (97,50 %), préfixe 78/80 ; référence N4.11 73/80 (91,25 %) ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %) ; base q28 0/80 ; fuite 0 ; échecs restants E80 : 2 sur « île » (maj ÎLE→ÊLE, min ÎLE→éle) ; 5/7 échecs N4.11 corrigés.
2. fichiers — tools/n4_diacritiques.py ; tools/tests/test_n4_diacritiques.py ; reports/rapport-n4-13-diacritiques.md ; reports/resultats-n4-13-diacritiques.json ; work/n4-diacritiques/ (corpus_train_augmente.jsonl 1264 paires, preregistrement.md, manifeste.json, q28-diacritiques.pt, eval_*.json, synthese.json).
3. mesure — python3 tools/n4_diacritiques.py --etape preparer puis CUDA_VISIBLE_DEVICES=1 python3 tools/n4_diacritiques.py --etape entrainer (sft_natif.py --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur) puis --etape evaluer (work/n4-sft-142m/eval_split.py, greedy 32 o) → base 0/80, E80 78/80 exact/préfixe, E160 153/160 exact (154/160 préfixe), par règle E80 : repete 10/10, maj 9/10, min 9/10, deux 10/10, parentheses 10/10, guillemets 10/10, crochets 10/10, trois_fois 10/10 ; tests 7 passed.
4. contrôle négatif — base q28 non entraînée 0/80 (0/80 préfixe) ; fuite des 10 mots tenus 0 occurrence (sous-chaîne insensible à la casse) sur les 1264 paires ; 30 mots sélectionnés uniques/accentués hors vus/tenus et sous-chaînes.
5. ce qui pourrait le rendre faux — un seul seed, un seul couple lot/lr, 800 pas, 30 mots ajoutés, E80 = 80 paires / 10 mots tenus fixés (1 item = 1,25 point), un seul run, évaluation greedy 32 octets ; sélection top-30 fréquence sans î/ç/ù ; score non testé multi-seed.
6. limites — non testé : généralisation zéro-shot des règles, stabilité multi-seed, autres corpus/tailles, transfert isolé par accent ; pré-enregistrement 16:45:21 UTC, entraînement 16:46:03–16:47:02 UTC, sha256 prereg 770caf7f5cef6a010df07fe7d21fad635aee2e2a7323afc8c5eb98e61826415c.
7. prochaine action — tester un second seed et/ou une sélection incluant î (pré-enregistrée séparément) pour cibler « île » ; ne pas requalifier ce run.
8. diff d'état — en-cours : N4.13 positif pré-enregistré, 78/80 exact E80 (97,50 %) vs 73/80 N4.11, E160 153/160, base 0/80, fuite 0 ; 2 échecs restants sur île ; rapport/JSON/tests livrés, aucun commit.
9. commit — aucun (pas de git add).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-13-diacritiques.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister les répertoires et vérifier GPU
- **T1** Compter lignes des fichiers clés
- **T1** Lister les répertoires de travail N4
- **T1** Lire début du générateur de consignes
- **T1** Inspecter formats et logs N4.11/N4.12
- **T1** Lire suite du générateur de consignes
- **T1** Inspecter rapports N4.11/N4.12 et corpus
- **T1** Lire test et JSON N4.11
- **T1** Lire suite générateur N4.11
- **T1** Lire fin du générateur N4.11
- **T1** Extraire les échecs N4.11
- **T1** Analyser mots vus et mots accentués du corpus
- **T1** Lister les 7 échecs N4.11 par règle
- **T1** Classer mots accentués candidats par fréquence
- **T1** Vérifier absence des livrables et dépendances
- **T1** Vérifier pytest système et tests existants
- **T1** Lire fin du test N4.11
- **T1** Ajouter utilitaires et sélection au script
- **T1** Ajouter génération corpus accentué
- **T1** Ajouter sélection et texte de pré-enregistrement
- **T1** Ajouter l'étape preparer
- **T1** Ajouter entraînement et lanceur eval_split
- **T1** Ajouter résumé par règle et décision de verdict
- **T1** Ajouter l'étape d'évaluation
- **T1** Ajouter génération du rapport JSON
- **T1** Ajouter CLI et compiler l'outil
- **T1** Ajouter tests corpus, verdict, résumé
- **T1** Ajouter test rapport strict et main
- **T1** Lancer les tests N4.13
- **T1** Exécuter l'étape preparer et lire le pré-enregistrement
- **T1** Entraîner q28-diacritiques sur GPU 1
- **T1** Lancer l'entraînement N4.13 sur GPU 1
- **T1** Évaluer base q28 et modèle entraîné
- **T1** Afficher résultats N4.13 par règle et échecs
- **T1** Générer et valider le JSON strict
- **T1** Extraire préfixes par règle E160
- **T1** Compléter la fiche et vérifier les 10 premières lignes
- **T1** Valider tests, JSON strict et fichiers créés

## 4. Mesures et résultats marquants

- **T1** `- `eval_tenus_deux_casses.jsonl` (8 règles × 10 mots × 2 casses = 160 paires) ;`
- **T1** `- `eval_vus_canonique.jsonl` (8 règles × 49 mots vus = 392 paires, témoin positif).`
- **T1** `"""8 règles × 49 mots vus × 2 casses = 784 paires, mélangées avec Random(graine)."""`
- **T1** `"""Évaluation sur les mots tenus (10 mots × 8 règles = 80, ou 160 si deux casses)."""`
- **T1** `"""Témoin positif : 8 règles × 49 mots vus en forme canonique = 392 paires."""`
- **T1** `# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus`
- **T1** `> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).`
- **T1** `> **Dispositif** : split par donnée — 49 mots vus × 8 règles × 2 casses = 784 paires (graine 0, 98/règle), 10 mots tenus exclus (fuite 0), générateur `tools/generer_consignes_couverture.py`, tests `to`
- **T1** `> **Contrôle négatif** : base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80, dont 10 `repete` recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 — contrôles pré-enregistrés ≤ `
- **T1** `> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregistrement.md`, sha256 `ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d`
- **T1** `> **Chiffre** : bras A (capacité 34 M, 800 pas) **66/80 exact (82,50 %)**, préfixe 66/80 ; bras B (stabilité 142 M, 1 200 pas) **70/80 exact (87,50 %)**, préfixe 70/80 ; sur E80 (80 paires) ; référenc`
- **T1** `> **Dispositif** : split par donnée N4.11 (49 mots vus × 8 règles × 2 casses = 784 ; 10 mots tenus × 8 règles = 80), graines `torch.manual_seed(1)` / `random.Random(0)`, pré-enregistrement horodaté av`
- **T1** `> **Porte (pré-enregistrée ≥ 80 % exact sur E80, ≥ 64/80)** : bras A ✅ atteinte ; bras B ✅ atteinte.`
- **T1** `> **Verdict honnête** : Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score sous 80 % sur ce dispo`
- **T1** `graine 1 : **73/80 exact (91,25 %)** sur E80 ; porte pré-enregistrée **≥ 80 % exact (≥ 64/80)**.`
- **T1** `"critere_porte": "exact >= 80 % sur E80 (8 règles × 10 mots tenus = 80 paires)",`
- **T1** `perplexité 940 ['é']`
- **T1** `........                                                                 [100%]`
- **T1** `.......                                                                  [100%]`
- **T1** `L'ajout au corpus N4.11 de 30 mots accentués supplémentaires (8 règles × 30 × 2 casses`
- **T1** `- **Positif** si et seulement si `exact(E80) > 73/80` strictement (référence N4.11 = 73/80 = 91,25 %), avec contrôle base q28 = 0/80 et fuite = 0.`
- **T1** `{"e80_exact": "78/80", "verdict": "POSITIF_N4_13 : exact(E80) = 78/80 (97.50 %) > 73/80 (91.25 %)"}`
- **T1** `== base_q28_e80: exact 0/80 (0.0%) prefixe 0/80 (0.0%)`
- **T1** `== e80: exact 78/80 (97.5%) prefixe 78/80 (97.5%)`
- **T1** `== e160: exact 153/160 (95.62%) prefixe 154/160 (96.25%)`
- **T1** `VERDICT {'code': 'POSITIF_N4_13', 'positif': True, 'negatif_nomme': None, 'libelle': 'POSITIF_N4_13 : exact(E80) = 78/80 (97.50 %) > 73/80 (91.25 %)', 'critere': 'exact(E80) > 73/80 strictement, avec `
- **T1** `{"rapport": "reports/resultats-n4-13-diacritiques.json", "verdict": "POSITIF_N4_13 : exact(E80) = 78/80 (97.50 %) > 73/80 (91.25 %)"}`
- **T1** `verdict: POSITIF_N4_13 : exact(E80) = 78/80 (97.50 %) > 73/80 (91.25 %)`
- **T1** `# N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80`
- **T1** `> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence N4.11 73/80 (91,25 %), gain +5 items ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96`
- **T1** `> **Dispositif** : corpus N4.11 784 paires + 8 règles × 30 mots accentués × 2 casses = 480 paires (1264 paires, graine 0, ajout mélangé par `random.Random(0)` puis concaténé), fuite 0 ; sélection déte`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : tenus_repete 10 9/10 9/10 tenus_maj 10 7/10 7/10 tenus_min 10 8/10 8/10 tenus_deux 10 10/10 10/10 tenus_parentheses 10 10/10 10/10 tenus_guillemets 10 10/10 10/10 tenus_crochets 10 9/10 9/10 tenus_tro

