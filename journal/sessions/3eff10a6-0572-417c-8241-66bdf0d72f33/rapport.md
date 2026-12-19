# Session 3eff10a6 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3eff10a6-0572-417c-8241-66bdf0d72f33` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 23:35 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 31 |
| Appels d'outils | 38 |
| Fichiers touchés | 4 |
| Commandes | 13 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).  OBJECTIF (suite R21 table d'entités : `reports/rapport-r21-table-entites.md` — table oracle 30/30, 226,7 j  … [2628 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2908 caractères tronqués]

*38 appels d'outils.* Actions notables :

- bash — List R21 files and git status
- bash — Inspect r21_entites.py definitions
- read
- bash — Inspect r21_gist.py definitions
- bash — Read previous pre-registration style
- bash — Inspect generated document table and facts
- bash — Read remaining entity test style
- bash — Read CONSIGNE and QUESTION constants
- bash — Check date and existing R21 artefacts
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py`
- … et 17 autres

**Synthèse produite :**

⏵ Outil et tests CPU livrés, pré-enregistrement et fiche prêts, aucun GPU touché
1. fait — outil `--unite` validé (30 documents, 12 sections, 7 bras, contrôles verts) et 8 tests CPU verts ; aucun run GPU ni chiffre modèle.
2. fichiers — `tools/r21_entites_bruitees.py`, `tools/tests/test_r21_entites_bruitees.py`, `work/r21-entites-bruitees/preregistrement.md`, `reports/rapport-r21-entites-bruitees.md` ; aucun fichier existant modifié.
3. mesure — non exécutée (CPU uniquement) ; commande prête : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites_bruitees.py --mesure --documents 30 --sections 12 --json reports/r21-entites-bruitees.json` ; `--unite` 30 docs/12 sections/7 bras tous verts.
4. contrôle négatif — code cible absent 30/30 de `closed_book`, `wrong_table`, `table_sans_fait` et `table_code_voisin` ; `wrong_table` ≠ `table_exacte` 30/30 ; un test injecte une fuite dans `closed_book` et fait passer `--unite` au rouge.
5. ce qui pourrait le rendre faux — une seule dégradation à la fois, table oracle synthétique, voisin déterministe, décalage global des sections, n = 30, un modèle/graine/question, convention de citation attendue 0 pour les bras sans fait.
6. limites — non testé : run GPU réel, taux/tokens réels, autres modèles/graines/corpus, autres bruits de table, significativité statistique.
7. prochaine action — lancer la commande GPU1 ci-dessus, relire `reports/r21-entites-bruitees.json`, compléter la fiche sans modifier le pré-enregistrement.
8. diff d'état — R2.1 : outil de robustesse de la table d'entités prêt (7 bras : exacte, sans fait, code voisin, section fausse, sans citation, closed_book, wrong_table) ; pré-enregistrement et fiche rédigés ; tests CPU verts ; mesure GPU1 à lancer (commande prête), aucun chiffre modèle, aucun commit.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py` | 1 | 7 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites-bruitees/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List R21 files and git status
- **T1** Inspect r21_entites.py definitions
- **T1** Inspect r21_gist.py definitions
- **T1** Read previous pre-registration style
- **T1** Inspect generated document table and facts
- **T1** Read remaining entity test style
- **T1** Read CONSIGNE and QUESTION constants
- **T1** Check date and existing R21 artefacts
- **T1** Run CPU dry-run and inspect output
- **T1** Run new CPU unit tests
- **T1** Re-run tests and check timestamp
- **T1** Check line counts and git state
- **T1** Run all CPU tests and strict JSON check

## 4. Mesures et résultats marquants

- **T1** `- **Contrôle négatif** : `closed_book` (question seule) et `wrong_table` (table d'un AUTRE document, donc sans le code cible) ; vérifié en `--unite` sur les 30 documents : le code cible est ABSENT des`
- **T1** `- **Critère de lecture** : résultat jugé actionable si `table` ≥ `gist` en réponses exactes ET ratio d'entrée `table/full2` très inférieur à 1, avec contrôles négatifs à ~0 % ; sinon, la table n'est p`

