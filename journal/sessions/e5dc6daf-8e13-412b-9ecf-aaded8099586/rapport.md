# Session e5dc6daf — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `e5dc6daf-8e13-412b-9ecf-aaded8099586` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 21:25 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 24 |
| Appels d'outils | 25 |
| Fichiers touchés | 1 |
| Commandes | 16 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-gist-appris.json` par script python ciblé (pas en entier). CPU uniquement.  OBJECTIF : compléter `reports/rapport-r21-gist-appris.md` (actuellement fiche pré-enregistrement/préparation ; pré-enregi … [2010 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2290 caractères tronqués]

*25 appels d'outils.* Actions notables :

- bash — Check sizes of R21 artifacts
- read
- bash — Inspect top-level structure of R21 JSON
- bash — Print JSON aggregates without full read
- bash — Inspect detail structure and summary stats
- bash — Cross-tabulate fidelity and answers per document
- bash — Inspect faithful summaries and full2 answers
- bash — Locate metric definitions in R21 script
- bash — List functions and metric lines in R21 script
- bash — Locate noter and section_du_fait in r21_gist
- bash — Verify counts and negative-control details
- bash — Quantify relation loss and truncation effects
- bash — Check full2 token truncation and correctness
- bash — Count inputs reaching 6144-token cap
- … et 6 autres

**Synthèse produite :**

⏵ Fiche R2.1 complétée et transmise au parent
1. **Fait — chiffre** : `gist_appris` 2/30 exact (6,7 %) contre `gist_extractif` 28/30 (93,3 %) ; perte 86,66 pts d'exactitude et 63,33 pts de citation juste ; coût total 1 021,7 contre 587,0 jetons ; fidélité S2 au code 13/30 (43,3 %), relation « sceau de la maison » dans 2/30 résumés seulement ; 27/30 résumés tronqués à 64 jetons.
2. **Fichiers** : modifié `reports/rapport-r21-gist-appris.md` uniquement ; lu `reports/r21-gist-appris.json` préexistant non modifié ; pré-enregistrement référencé.
3. **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist_appris.py --mesure --documents 30 --sections 12 --json reports/r21-gist-appris.json` → JSON `drave.r21-gist-appris` v1 du 2026-12-18, 30 docs, 6 bras, tous agrégats vérifiés par script CPU (aucun nouveau run GPU).
4. **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus, 0 code inventé ; `wrong_gist` 0/30 exact, 28/30 refus, 2/30 codes inventés (codes cibles de l'autre document) ; contrôles valides, mais mode d'échec attendu (surtout codes inventés) non reproduit.
5. **Ce qui pourrait le rendre faux** : documents synthétiques à question unique, consigne « garde les codes exacts » guidant le résumé, auto-résumé par le même 3B, fidélité mesurée sans la relation, troncature à 64 jetons de 27/30 résumés S2 et 27/30 résumés dernière, gist extractif tronqué à 900 car. (doc27), `full2` à 4/30 exact, n = 30, un modèle, une graine, greedy, citation juste par motif comptant des refus.
6. **Limites — non testé** : aucun autre modèle/corpus/langue/question, pas de budget de résumé > 64 jetons, pas de fidélité relationnelle pré-enregistrée, pas de test de signification, cause du `full2` bas non isolée, ni préfill/R3 ni juge humain.
7. **Prochaine action** : relancer la passe résumé avec une limite > 64 jetons et mesurer la fidélité relationnelle (« sceau de la maison » + code), élucider `full2`, puis passer au gist d'entités si la perte persiste hors troncature.
8. **Diff d'état — ligne pour `en-cours`** : « R2.1 gist appris mesuré (30 docs, JSON) : exactitude 2/30 (6,7 %) contre 28/30 (93,3 %) pour le gist extractif, perte 86,66 pts ; fidélité S2 au code 43,3 % mais relation « sceau de la maison » dans 2/30 résumés seulement ; 27/30 résumés tronqués à 64 jetons ; contrôles négatifs 0/30 ; fiche complétée. »
9. **Commit** : aucun (pas de `git add`, aucun autre fichier touché).
10. **Blocage** : aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** Check sizes of R21 artifacts
- **T1** Inspect top-level structure of R21 JSON
- **T1** Print JSON aggregates without full read
- **T1** Inspect detail structure and summary stats
- **T1** Cross-tabulate fidelity and answers per document
- **T1** Inspect faithful summaries and full2 answers
- **T1** Locate metric definitions in R21 script
- **T1** List functions and metric lines in R21 script
- **T1** Locate noter and section_du_fait in r21_gist
- **T1** Verify counts and negative-control details
- **T1** Quantify relation loss and truncation effects
- **T1** Check full2 token truncation and correctness
- **T1** Count inputs reaching 6144-token cap
- **T1** Check citation juste overlaps with refusals
- **T1** Format comparative table values and deltas
- **T1** Verify report header, length and git status

## 4. Mesures et résultats marquants

- **T1** `| `gist_extractif` | 93.3 % (28/30) | 90.0 % (27/30) | 0.0 % (0/30) | 3.3 % (1/30) | 587.0 | 0.0 | 587.0 |`
- **T1** `| `gist_appris` | 6.7 % (2/30) | 26.7 % (8/30) | 0.0 % (0/30) | 93.3 % (28/30) | 545.6 | 476.1 | 1021.7 |`
- **T1** `| `gist_appris_plus_derniere` | 6.7 % (2/30) | 33.3 % (10/30) | 0.0 % (0/30) | 93.3 % (28/30) | 239.9 | 943.9 | 1183.8 |`
- **T1** `| `full2` | 13.3 % (4/30) | 10.0 % (3/30) | 86.7 % (26/30) | 0.0 % (0/30) | 4823.4 | 0.0 | 4823.4 |`
- **T1** `| `closed_book` | 0.0 % (0/30) | 0.0 % (0/30) | 0.0 % (0/30) | 100.0 % (30/30) | 100.0 | 0.0 | 100.0 |`
- **T1** `| `wrong_gist` | 0.0 % (0/30) | 0.0 % (0/30) | 6.7 % (2/30) | 93.3 % (28/30) | 545.6 | 476.1 | 1021.7 |`
- **T1** `> **Chiffre** : sur 30 documents, le gist appris par Qwen2.5-3B-Instruct (2 phrases, 64 jetons) donne **2/30 réponses exactes (6,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — **perte d'exa`
- **T1** `> **Mesure** : JSON strict `reports/r21-gist-appris.json` (schéma `drave.r21-gist-appris`, v1, 2026-12-18), 30 documents, 12 sections, 6 bras, produit par `--mesure` ; fidélité S2 au code 13/30 (43,3 `

