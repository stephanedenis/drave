# Session c0004aeb — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c0004aeb-eda4-4faf-aa41-3cebddb49b4f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 01:15 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 18 |
| Appels d'outils | 28 |
| Fichiers touchés | 1 |
| Commandes | 20 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-entites-bruitees.json` par script python ciblé. CPU uniquement.  OBJECTIF : compléter `reports/rapport-r21-entites-bruitees.md` (actuellement fiche de préparation/pré-enregistrement ; `work/r21-ent … [2042 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2322 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — Vérifier tailles et clés du JSON R21
- read
- bash — Inspecter schéma, dispositif et résumé du JSON
- bash — Inspecter la structure des détails du JSON
- bash — Recalculer les taux depuis details et comparer au résumé
- bash — Lister échecs, citations, jetons et exemples par bras
- bash — Vérifier référence R21 et pré-enregistrement
- bash — Inspecter les bras sans citation et contrôles négatifs
- bash — Comparer table_exacte au bras table de R21
- bash — Vérifier provenance des codes vus par bras
- bash — Inspecter cas doc07 et échecs sans citation
- bash — Repérer définitions et dégradations dans l'outil
- bash — Lister imports et fonctions clés de l'outil
- bash — Repérer construction des documents
- … et 10 autres

**Synthèse produite :**

⏵ Fiche R21 bruitée complétée et vérifiée

1. Fait — fiche `reports/rapport-r21-entites-bruitees.md` complétée avec la mesure GPU : 7 bras × 30 documents ; `table_exacte` 30/30, 30/30 citation, 0 inventé, 0 refus, 226,7 j (identique R21) ; `table_sans_fait` 0/30, 30/30 inventé, 0 refus, 207,6 j ; `table_code_voisin` 0/30, 30/30 citation, 30/30 inventé (code voisin), 226,7 j ; `table_section_fausse` 30/30, 0/30 citation, 226,7 j ; `table_sans_citation` 26/30 (86,7 %), 0/30 citation, 2/30 inventé, 2/30 malformés, 200,7 j ; `closed_book` 0/30, 100 % refus, 100,0 j ; `wrong_table` 0/30, 100 % inventé, 226,7 j.
2. Fichiers — modifié uniquement `reports/rapport-r21-entites-bruitees.md` ; référencé sans modification `work/r21-entites-bruitees/preregistrement.md` (SHA-256 inchangé) ; JSON lu `reports/r21-entites-bruitees.json` ; comparaison `reports/rapport-r21-table-entites.md`.
3. Mesure — `python3 tools/r21_entites_bruitees.py --unite` → 30 documents · 12 sections · 7 bras · contrôles tous verts ; `python3 -m unittest tools.tests.test_r21_entites_bruitees -v` → 8 tests CPU verts ; relecture JSON : `resume` conforme au recalcul `details`, 30/30 sorties `table_exacte` identiques à `reports/r21-entites.json` (226,7 j).
4. Contrôle négatif — `closed_book` 0/30 correct, 100 % refus ; `wrong_table` 0/30 correct, 100 % codes inventés (30/30 codes du document voisin), 0 refus ; code cible absent 30/30 des prompts.
5. Ce qui pourrait le rendre faux — table oracle synthétique, une seule dégradation, ligne cible toujours 2e/6, voisin déterministe, décalage +1 global, n = 30, un seul modèle/graine/question, codes courts saillants, convention de citation (0/2), 2/30 sorties malformées non classées, jetons réels ≠ estimations CPU.
6. Limites — aucun autre modèle/taille/quantification/température/graine, aucun bruit combiné, table sans oracle ou corpus réel, autre position du fait, analyse statistique ou mesure des jetons/temps de sortie.
7. Prochaine action — reporter le résultat dans l'état et le récit lors de la clôture par l'agent principal (hors périmètre), puis tester bruits combinés, table sans oracle et autre position du fait.
8. Diff d'état — ligne pour `en-cours` (≤ 60 mots) : « R21 bruitée mesurée : table exacte 30/30, 226,7 j (identique R21) ; sans fait 0/30 ; code voisin 0/30 ; section fausse 30/30 mais 0 % citation ; sans citation 26/30, 0 % citation ; contrôles 0/30. Le 30/30 mesure la fidélité à la ligne, pas la résistance au bruit. Fiche reports/rapport-r21-e
… [156 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** Vérifier tailles et clés du JSON R21
- **T1** Inspecter schéma, dispositif et résumé du JSON
- **T1** Inspecter la structure des détails du JSON
- **T1** Recalculer les taux depuis details et comparer au résumé
- **T1** Lister échecs, citations, jetons et exemples par bras
- **T1** Vérifier référence R21 et pré-enregistrement
- **T1** Inspecter les bras sans citation et contrôles négatifs
- **T1** Comparer table_exacte au bras table de R21
- **T1** Vérifier provenance des codes vus par bras
- **T1** Inspecter cas doc07 et échecs sans citation
- **T1** Repérer définitions et dégradations dans l'outil
- **T1** Lister imports et fonctions clés de l'outil
- **T1** Repérer construction des documents
- **T1** Confirmer codes distracteurs et voisin doc07
- **T1** Relancer validation CPU --unite et tests
- **T1** Repérer ligne d'état R2.1 et état git
- **T1** Vérifier distracteurs, position cible et échecs détaillés
- **T1** Contrôler en-tête, empreinte et périmètre modifié
- **T1** Recouper chiffres clés et structure des 10 premières lignes
- **T1** Vérifier en-tête final et diff du seul fichier

## 4. Mesures et résultats marquants

- **T1** `docs/pilotage/en-cours.md:49:- **R / D / décisions (17–19/12).** J4 41/46, Panini 26/21, R4.4 30 p./10 prêtes ([dossier](../../reports/dossier-decisions-2026-12-17.md)) ; **R31** jeux/difficile 6/24, `
- **T1** `- **Chiffre** : `table_exacte` **100 % correct (30/30)**, **100 % citation juste**, 0 % code inventé, 0 % refus, **226,7 jetons d'entrée** ; `table_sans_fait` 0 % correct / 0 % cit`
- **T1** `- **Contrôle négatif** : `closed_book` (question seule) 0/30 correct, **100 % refus** (30/30 « (inconnu) (section 4) »), 0 code inventé ; `wrong_table` (table d'un autre document)`
- **T1** `3 - **Chiffre** : `table_exacte` **100 % correct (30/30)**, **`
- **T1** `- **Chiffre** : `table_exacte` **100 % correct (30/30)**, **100 % citation juste**, 0 % code inventé, 0 % refus, **226,7 jetons d'entrée** ;`
- **T1** `- **Contrôle négatif** : `closed_book` (question seule) 0/30 correct, **100 % refus** (30/30 « (inconnu) (section 4) »), 0 code inventé ; `w`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : == table_exacte == tokens 226-229; citations {2: 30}; codes_vus top [(('MA-279',), 1), (('VE-675',), 1), (('PE-382',), 1), (('PH-725',), 1)] == table_sans_fait == tokens 207-210; citations {5: 16, 7: 
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 5, in <module>   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", line 150, in construire_docs  

