# Session 0ae8bd82 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `0ae8bd82-4596-49b8-97a6-0acbfe4959d4` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 11:50 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 29 |
| Appels d'outils | 41 |
| Fichiers touchés | 3 |
| Commandes | 30 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON en contexte. **CPU uniquement**, pas de GPU.  OBJECTIF : implémenter et appliquer un protocole **« porte-perturbation »** inspiré du *Perturbation Paradigm* de Sophontic … [4868 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [5148 caractères tronqués]

*41 appels d'outils.* Actions notables :

- bash — Lister fichiers clés et tailles
- bash — Repérer fonctions principales des outils
- bash — Inspecter premiers exemples R31
- bash — Lire début r21_gist.py
- bash — Lister tests, préreg R31, reports
- bash — Lire bras, noter et main de r21_gist
- bash — Lire baseline R31 prédiction et notation
- bash — Inspecter refuser/extraire R31
- bash — Détails refuser et contrôles négatifs
- bash — Voir baseline R31, tests et portes
- bash — Générer docs R21 et inspecter doc0
- bash — Analyser occurrences de codes R31
- bash — Évaluer baseline R31 sur test
- bash — Lire constantes et regex r31_baseline
- … et 27 autres

**Synthèse produite :**

⏵ Rapport final porte-perturbation R31 × R21

1. Fait — 102 paires (R31 18 flip + 24 hold ; R21 30 flip + 30 hold), invariants 102/102, 0 collision, 0 fuite, déterminisme identique ; `baseline_classique` R31 strict_flip 0/18, hold 6/24 ; `raccourci_surface` R31 18/18 flip et 24/24 hold, R21 30/30 flip et 30/30 hold.
2. Fichiers — `tools/porte_perturbation.py`, `tools/tests/test_porte_perturbation.py`, `reports/porte-perturbation.json`, `reports/rapport-porte-perturbation.md`, `work/porte-perturbation/preregistrement.md`, `work/porte-perturbation/paires_r31.jsonl`, `work/porte-perturbation/paires_r21.jsonl`.
3. Mesure — `python3 tools/porte_perturbation.py --porte` → code 0 (tous contrôles vrais) ; `python3 -m pytest tools/tests/test_porte_perturbation.py -q` → 8 passed.
4. Contrôle négatif — `toujours_original` strict_flip 0 ; `toujours_inconnu`/`closed_book` 0 bonne réponse factuelle et 0 code émis (R31 : 6 refus coïncident avec `inconnu`, non comptés factuels ; R21 : 0/120) ; paires corrompues R31 et R21 détectées ; deux générations donnent le même SHA-256.
5. Ce qui pourrait le rendre faux — jeux synthétiques, paires construites par règle, oracle extractif code/citation/span, baselines non neuronales, et le raccourci de surface réussit donc les jeux restent solubles en surface.
6. Limites — non testé : aucun modèle Qwen, aucun GPU, pas d'inférence neuronale ; autres jeux et distracteurs hold non couverts.
7. Prochaine action — appliquer la même porte à un modèle (Qwen) ou à d'autres jeux (R31 difficiles, contrôles négatifs, distracteurs hold variés).
8. Diff d'état — `Porte-perturbation R31×R21 : 102 paires (dont 48 flip), invariants 102/102, 0 fuite, contrôles négatifs OK, --porte code 0 ; baseline_classique R31 6/24, raccourci_surface réussit 18/18 et 30/30 → jeux solubles en surface. Fiche reports/rapport-porte-perturbation.md.`
9. Commit — aucun (`git add`/commit non effectués ; aucun fichier existant modifié).
10. Blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/porte-perturbation/preregistrement.md` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_perturbation.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_porte_perturbation.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister fichiers clés et tailles
- **T1** Repérer fonctions principales des outils
- **T1** Inspecter premiers exemples R31
- **T1** Lire début r21_gist.py
- **T1** Lister tests, préreg R31, reports
- **T1** Lire bras, noter et main de r21_gist
- **T1** Lire baseline R31 prédiction et notation
- **T1** Inspecter refuser/extraire R31
- **T1** Détails refuser et contrôles négatifs
- **T1** Voir baseline R31, tests et portes
- **T1** Générer docs R21 et inspecter doc0
- **T1** Analyser occurrences de codes R31
- **T1** Évaluer baseline R31 sur test
- **T1** Lire constantes et regex r31_baseline
- **T1** Afficher entrées repondre et refuser R31
- **T1** Inspecter jeux difficiles et contrôles négatifs
- **T1** État git, portes, style de tests
- **T1** Vérifier invariants des 30 docs R21
- **T1** Voir conventions et tests R21
- **T1** Créer le dossier de travail
- **T1** Générer paires, JSON et rapport
- **T1** Régénérer et résumer résultats
- **T1** Régénérer, tester --porte, résumer
- **T1** Lancer pytest sur le nouveau test
- **T1** Relire en-tête et fin du rapport
- **T1** Vérifier JSON strict et fichiers git
- **T1** Vérifier non-régression R31 et mtimes
- **T1** Régénérer et relancer porte + tests
- **T1** Vérifier livrables et absence de diff
- **T1** Valider le JSON strict final

## 4. Mesures et résultats marquants

- **T1** ``Q: <instruction>\n<entree>\nR:` (octets UTF-8) doit tenir sous **≤ 1 024 octets** (100 % des`
- **T1** `- un chiffre sans dispositif (« 73 % ») ;`
- **T1** `........                                                                 [100%]`
- **T1** `Dispositif : R31 work/r31-jeux-courts/test.jsonl ; R21 tools/r21_gist.py importé sans modification (graine 20261203, 30 docs × 12 sections, fait section 2) ; CPU déterministe, aucun modèle neuronal.`
- **T1** `Contrôle négatif : toujours_original strict_flip=0 ; toujours_inconnu/closed_book 0 bonne réponse factuelle ; paire corrompue détectée (R31=True, déterminisme=True) ; invariants 100 %=True.`
- **T1** `....                                                                     [100%]`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : EXIT=1 -rw-r--r--. 1 stephane stephane 25227 19 déc 12:07 reports/porte-perturbation.json  work/porte-perturbation: total 4224 -rw-r--r--. 1 stephane stephane 4158702 19 déc 12:07 paires_r21.jsonl -rw

