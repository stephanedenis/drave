# Session 31dd16bb — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `31dd16bb-a03d-41e4-9502-9b9b619fd3db` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 19:32 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 24 |
| Appels d'outils | 29 |
| Fichiers touchés | 5 |
| Commandes | 19 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).  OBJECTIF (suite R21, next action n° 2 de `reports/rapport-r21-gist.md` § 8 : « La table d'entités : un gist … [2703 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2983 caractères tronqués]

*29 appels d'outils.* Actions notables :

- bash — Locate R21 files and line counts
- bash — List functions in r21_gist.py
- bash — Read head of r21_gist.py
- bash — Read middle of r21_gist.py
- bash — Read tail of r21_gist.py
- bash — Read tail of R21 report
- bash — Inspect test layout in tools
- bash — Check work dir and R21 wiring
- bash — Check existing test style
- bash — Check corpus, work dir, git state
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py`
- bash — Run CPU dry-run unite mode
- bash — Inspect code sentences for docs 0 and 2
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py`
- … et 14 autres

**Synthèse produite :**

⏵ Préparation R2.1 table d'entités terminée, tests CPU verts, GPU non lancé.

1. **Fait** — `tools/r21_entites.py` construit la table compacte (6 faits/doc), les 6 bras (`table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`) et les modes `--unite` (CPU, sans torch/transformers) et `--mesure` (Qwen2.5-3B, bf16, greedy 64 jetons, JSON strict).
2. **Fichiers** — `tools/r21_entites.py`, `tools/tests/test_r21_entites.py`, `reports/rapport-r21-table-entites.md`, `work/r21-entites/preregistrement.md`, `work/r21-entites/pre-registration.md` ; aucun fichier existant modifié.
3. **Mesure** — `python3 tools/r21_entites.py --unite` : 30/30 documents, 6 lignes/table, contrôles tous verts ; tailles estimées (car./4, sans tokenizer) table 96,0 vs full2 4149,1 (ratio ≈ 0,023) ; `python3 -m unittest tools.tests.test_r21_entites` : 7 tests verts (0,9 s) ; commande GPU prête : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (non lancée).
4. **Contrôle négatif** — code cible absent de `closed_book` et `wrong_table` sur 30/30 (vérifié) ; attendu quasi 0 % de bonnes réponses, `wrong_table` produisant surtout des codes inventés.
5. **Ce qui pourrait le rendre faux** — documents synthétiques/table extractive oracle, format de table inconnu du modèle, n = 30 un seul modèle/graine, quasi-appariements échouant sur l'entité plutôt que le format, jetons estimés ≠ jetons réels.
6. **Limites** — aucun run GPU ni chargement de modèle effectué ici ; un seul corpus, une seule question, modèle 3B prévu ; citation `wrong_table` notée attendue section 0 (toujours fausse, comme `wrong_gist`).
7. **Prochaine action** — lancer la commande GPU quand GPU1 est libre, lire `reports/r21-entites.json`, comparer table/gist/full2 et contrôles négatifs, puis suite n° 3.
8. **Diff d'état (pour en-cours, ≤ 60 mots)** — « R2.1 suite n° 2 : table d'entités pré-enregistrée (`work/r21-entites/preregistrement.md`), outil `tools/r21_entites.py` et 7 tests CPU verts (`--unite` 30/30, contrôles négatifs OK) ; mesure GPU Qwen2.5-3B non lancée, commande prête vers `reports/r21-entites.json`. »
9. **Commit** — aucun (ni `git add`).
10. **Blocage** — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py` | 1 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites/pre-registration.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Locate R21 files and line counts
- **T1** List functions in r21_gist.py
- **T1** Read head of r21_gist.py
- **T1** Read middle of r21_gist.py
- **T1** Read tail of r21_gist.py
- **T1** Read tail of R21 report
- **T1** Inspect test layout in tools
- **T1** Check work dir and R21 wiring
- **T1** Check existing test style
- **T1** Check corpus, work dir, git state
- **T1** Run CPU dry-run unite mode
- **T1** Inspect code sentences for docs 0 and 2
- **T1** Re-run CPU dry-run unite mode
- **T1** Debug missing entities in docs 27/28
- **T1** Re-run CPU dry-run unite mode
- **T1** Run CPU unit tests for r21_entites
- **T1** Create work/r21-entites directory
- **T1** Re-run tests, compile, check no final JSON
- **T1** Check created files and git status scope

## 4. Mesures et résultats marquants

- **T1** `ou après → une autre entité) retrouve **30/30** la bonne phrase et rend **93,3 %** à **118 jetons**,`
- **T1** `sans savoir où est le fait. Le gist oracle (93,3 %, citation 90 %) fait un peu mieux ; le filtre, lui,`
- **T1** `- **Closed-book** : **0 % de bonnes réponses, 100 % de refus** (« inconnu ») — sans le texte, le`
- **T1** `- **Wrong-gist** : **0 % de bonnes réponses et 96,7 % de codes inventés** — le modèle répond avec le`
- **T1** `- **Citation** : **90,0 %** dans le gist, **10,0 %** dans le document entier (fait en § 2), **66,7 %**`
- **T1** `- **Coût** : `gist` ≈ **12,2 %** des jetons de `full2` — la comparaison est à budget, pas seulement à`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : [unite] 30 documents · 6 bras · [6] lignes par table  Table exemple (doc00) : Entité | Attribut | Valeur | Section [l'auteur désire exprimer ici sa reconnaissance envers le traducteur de ce qu'il a re
- **T1** : [unite] 30 documents · 6 bras · [6] lignes par table  Table exemple (doc00) : Entité | Attribut | Valeur | Section ] le registre | code | PE-416 | section 1 sceau de la maison | code | MA-279 | sectio

