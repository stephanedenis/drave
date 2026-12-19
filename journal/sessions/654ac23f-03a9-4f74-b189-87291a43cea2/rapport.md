# Session 654ac23f — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `654ac23f-03a9-4f74-b189-87291a43cea2` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 19:29 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 37 |
| Appels d'outils | 43 |
| Fichiers touchés | 3 |
| Commandes | 25 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU uniquement (GPU occupés).  OBJECTIF (suite R31 étape 1b : `reports/rapport-r31-jeux-bornes.md`, `work/r31-jeux-bornes/`, `tools/r31_jeux_bornes.py`) : établir une * … [2300 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2580 caractères tronqués]

*43 appels d'outils.* Actions notables :

- bash — Lister fichiers R31 et tailles
- bash — Aperçu des fichiers JSONL R31
- bash — Résumer schéma et tâches des JSONL
- bash — Repérer fonctions et sections du rapport
- bash — Afficher un exemple par tâche
- read
- bash — Analyser codes, sections et sorties de test
- bash — Lister les instructions uniques par tâche
- bash — Repérer conventions citation et tests
- bash — Analyser contrôles négatifs fermés et mélangés
- bash — Extraire gabarits de faits et de sorties
- bash — Voir la structure détaillée de l'entrée
- bash — Inspecter fins d'entrée et en-têtes
- bash — Voir conventions d'import et de test
- … et 29 autres

**Synthèse produite :**

⏵ 1. fait — Baseline classique sans modèle R31 bornée : test 24/24 exactitude/format/citation/contenu (repondre/resumer/extraire/refuser 6/6 chacun), contrôles fournis 72/72 « inconnu » (closed-book 36/36, wrong-gist 36/36, 0 code émis), ablations entrée fermée 6/24 et entrée mélangée 6/24 (−0,75).
2. fichiers — tools/r31_baseline.py, tools/tests/test_r31_baseline.py, reports/rapport-r31-baseline.md, reports/r31-baseline.json, work/r31-baseline/predictions_{test,controles_negatifs,ablations}.jsonl.
3. mesure — `python3 tools/r31_baseline.py --date 2026-12-18` → exit 0, criteres_ok=True, JSON strict relu ; `python3 -m unittest tools.tests.test_r31_baseline -v` → 4/4 OK (~0,9 s).
4. contrôle négatif — 72/72 « inconnu » et 0 code sur closed-book/wrong-gist ; entrée fermée et mélange cyclique des 6 contextes font chuter l'exactitude de 24/24 à 6/24 (0 cible dans le contexte échangé).
5. ce qui pourrait le rendre faux — gabarit synthétique unique (« Le sceau de la maison X porte le code XX-999. ») et maison nommée dans l'instruction/question : la surface suffit par construction ; échouerait sur paraphrases, pronoms, plusieurs faits par maison, autre format de code ou indices multi-sections ; gabarit de résumé fixe ; n=6 docs test.
6. limites — non testé sur train/val, formulations naturelles ou distracteurs proches ; aucun modèle/SFT évalué, pas de tokenizer réel, CPU seulement ; mélange cyclique déterministe, pas permutation aléatoire.
7. prochaine action — utiliser 24/24 et 72/72 comme plancher descriptif avant SFT sur train.jsonl, sélection val.jsonl, évaluation test.jsonl + controles_negatifs.jsonl avec mêmes métriques.
8. diff d'état — R31 baseline : ajout `tools/r31_baseline.py`, test 4/4 vert, fiche+JSON `reports/rapport-r31-baseline.md` et `reports/r31-baseline.json` ; test 24/24, contrôles 72/72 « inconnu », ablations 6/24 (−0,75).
9. commit — aucun (pas de git add).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py` | 1 | 7 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-baseline.md` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_baseline.py` | 1 | 3 |

### Commandes exécutées (échantillon)

- **T1** Lister fichiers R31 et tailles
- **T1** Aperçu des fichiers JSONL R31
- **T1** Résumer schéma et tâches des JSONL
- **T1** Repérer fonctions et sections du rapport
- **T1** Afficher un exemple par tâche
- **T1** Analyser codes, sections et sorties de test
- **T1** Lister les instructions uniques par tâche
- **T1** Repérer conventions citation et tests
- **T1** Analyser contrôles négatifs fermés et mélangés
- **T1** Extraire gabarits de faits et de sorties
- **T1** Voir la structure détaillée de l'entrée
- **T1** Inspecter fins d'entrée et en-têtes
- **T1** Voir conventions d'import et de test
- **T1** Voir date et en-tête du JSON R31 existant
- **T1** Vérifier absence des maisons cibles dans les contextes adverses
- **T1** Compiler le script et calculer le hash des critères
- **T1** Lancer la baseline et vérifier les sorties
- **T1** Lire les agrégats du JSON produit
- **T1** Afficher les compteurs détaillés des métriques
- **T1** Vérifier la fin du rapport et les tailles
- **T1** Lancer la suite de tests R31 baseline
- **T1** Lire le bloc CLI du test
- **T1** Relancer la suite de tests R31 baseline
- **T1** Valider JSON strict, fiche et état git autorisé
- **T1** Relancer les tests et afficher la fiche

## 4. Mesures et résultats marquants

- **T1** `- **Chiffre** : test **24/24** exactitude (100 %), format 24/24, citation 24/24, contenu 24/24 (repondre 6/6, resumer 6/6, extraire 6/6, refuser 6/6) ; contrôles négatifs fournis **72/72 « inconnu »**`

