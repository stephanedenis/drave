# Session 4c93b95f — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4c93b95f-1573-4c5d-9553-6e10d9970bd3` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 19:56 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 27 |
| Appels d'outils | 32 |
| Fichiers touchés | 4 |
| Commandes | 15 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).  OBJECTIF (suite R21, next action n° 1 de `reports/rapport-r21-gist.md` § 8 : « Le gist appris : remplacer l … [2645 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2925 caractères tronqués]

*32 appels d'outils.* Actions notables :

- bash — Inspect r21_gist.py structure
- bash — List tests, reports, work dirs and status
- read
- bash — Read R21 report sections and conclusion
- bash — Check existing R21 tests and work dirs
- bash — List R21 entity work files and tools
- bash — Inspect r21_entites structure and prereg format
- bash — Search for companion region conventions
- bash — Inspect r31 bounded context companion region
- bash — Search repo for gist appris references
- bash — Check date, corpus and target absence
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-gist-appris/preregistrement.md`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist_appris.py`
- bash — Run CPU --unite validation
- … et 8 autres

**Synthèse produite :**

⏵ Travail terminé, résultat transmis à l'agent parent

1. fait — outil `tools/r21_gist_appris.py` créé (import de `r21_gist.py` sans modification), modes `--unite` et `--mesure` ; `--unite` CPU vert (30 documents, 6 bras, prompts, contrôles négatifs) ; 8 tests CPU verts (0,93 s) ; aucun run GPU.
2. fichiers — `tools/r21_gist_appris.py`, `tools/tests/test_r21_gist_appris.py`, `reports/rapport-r21-gist-appris.md`, `work/r21-gist-appris/preregistrement.md`.
3. mesure — commande prête non lancée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist_appris.py --mesure --documents 30 --sections 12 --json reports/r21-gist-appris.json` ; résultat : aucun chiffre modèle (JSON absent).
4. contrôle négatif — code cible absent de `closed_book` et `wrong_gist` 30/30 ; CLI échoue sur bras inconnu, modes exclusifs manquants ou simultanés ; `gist_extractif`/`full2` identiques à `r21_gist.py`.
5. ce qui pourrait le rendre faux — documents synthétiques et consigne « garde les codes exacts » (compression guidée), auto-résumé par le même 3B, n=30, greedy, codes saillants, troncature pré-existante du gist extractif sur `doc27`.
6. limites — aucune mesure GPU/modèle (fidélité, exactitude, citation, coût non produits), un seul corpus/langue/question/modèle, pas de mesure de restitution ni de temps.
7. prochaine action — lancer la commande GPU exacte ci-dessus, vérifier le JSON strict, puis compléter la fiche avec les chiffres mesurés.
8. diff d'état — « R2.1 : outil `r21_gist_appris.py` et pré-enregistrement prêts (30 documents, 6 bras, contrôles CPU verts) ; run GPU `--mesure` à lancer pour mesurer fidélité du résumé, perte, citation et coût. »
9. commit — aucun (pas de `git add`).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-gist-appris/preregistrement.md` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist_appris.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_gist_appris.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Inspect r21_gist.py structure
- **T1** List tests, reports, work dirs and status
- **T1** Read R21 report sections and conclusion
- **T1** Check existing R21 tests and work dirs
- **T1** List R21 entity work files and tools
- **T1** Inspect r21_entites structure and prereg format
- **T1** Search for companion region conventions
- **T1** Inspect r31 bounded context companion region
- **T1** Search repo for gist appris references
- **T1** Check date, corpus and target absence
- **T1** Run CPU --unite validation
- **T1** Diagnose doc27 extractive gist truncation
- **T1** Patch informational truncation tracking and rerun unite
- **T1** Run CPU tests and compile check
- **T1** Final validation of tests, unite, git status and files

## 4. Mesures et résultats marquants

- **T1** `| `full2` | 4 | 7 | 6 | 13 | 0 | 0 | 50,0 % |`
- **T1** `| `full6` | 3 | 8 | **17** | 2 | 0 | 0 | **92,6 %** |`
- **T1** `| `full_last` | 23 | 4 | 2 | 1 | 0 | 0 | 85,7 % |`
- **T1** `92,6 % des échecs tombent sur un quasi-appariement, contre 50,0 % quand le fait est en § 2. Ce n'est`
- **T1** `| les trois mentions **adjacentes** | 168 | **98,3 %** |`
- **T1** `| le fait **seul**, sans concurrent | 486 | **94,4 %** |`
- **T1** `| le fait **loin** des concurrents, sans quasi-appariement | 860 | **83,4 %** |`
- **T1** `| le fait **proche** mais les concurrents **séparés** par des sections | 544 | **4,4 %** |`
- **T1** `| le document entier | 4 823 | **10,0 %** |`
- **T1** `Le modèle **sait** comparer les qualificatifs quand les concurrents sont sous ses yeux (98,3 %) ; il`
- **T1** `les perd quand du texte les sépare. Ce n'est ni la distance au fait seule (83,4 % à 860 jetons), ni`
- **T1** `la présence des concurrents seule (98,3 % à 168) : c'est leur **séparation**.`
- **T1** `ou après → une autre entité) retrouve **30/30** la bonne phrase et rend **93,3 %** à **118 jetons**,`
- **T1** `sans savoir où est le fait. Le gist oracle (93,3 %, citation 90 %) fait un peu mieux ; le filtre, lui,`
- **T1** `- **Closed-book** : **0 % de bonnes réponses, 100 % de refus** (« inconnu ») — sans le texte, le`
- **T1** `- **Wrong-gist** : **0 % de bonnes réponses et 96,7 % de codes inventés** — le modèle répond avec le`
- **T1** `- **Citation** : **90,0 %** dans le gist, **10,0 %** dans le document entier (fait en § 2), **66,7 %**`
- **T1** `- **Coût** : `gist` ≈ **12,2 %** des jetons de `full2` — la comparaison est à budget, pas seulement à`
- **T1** `- **Contrôle négatif** : `closed_book` (question seule) et `wrong_table` (table d'un AUTRE document, donc sans le code cible) ; vérifié en `--unite` sur les 30 documents : le code cible est ABSENT des`
- **T1** `- **Critère de lecture** : résultat jugé actionable si `table` ≥ `gist` en réponses exactes ET ratio d'entrée `table/full2` très inférieur à 1, avec contrôles négatifs à ~0 % ; sinon, la table n'est p`
- **T1** `./journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md:5083:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PYEOF'\nimport pathlib\np = pathlib.P`
- **T1** `./journal/sessions/27b4637b-ffe3-4a94-a61c-a99716558c9d/digest.md:5083:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PYEOF'\nimport pathlib\np = pathlib.P`
- **T1** `./docs/pilotage/roadmap-r-lecteur.md:69:| **R2.1** | **mémoire de travail / gist** : état de résumé par section, table d'entités et de faits, tampon en entrée | 🔬 **mesuré (04/12)** : le gist retrouve`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [unite] 30 documents · 12 sections · 6 bras Consigne résumé : Résume en 2 phrases. Garde les entités et codes exacts. Gabarits : Section 2. <résumé S2> ; Section N. <résumé dernière> (stubs CPU en --u

