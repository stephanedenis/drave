# Session 49e6f4de — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `49e6f4de-1550-499a-80b3-87b764f4979c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 09:09 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 15 |
| Appels d'outils | 18 |
| Fichiers touchés | 1 |
| Commandes | 10 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **10 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r31-sft-court-seed2.json` par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat **R31 SFT court graine 2** depuis `reports/r31-sft-court-seed2.json` (même dispositif que graine 1 : 800 pa … [1850 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **10 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2130 caractères tronqués]

*18 appels d'outils.* Actions notables :

- read
- bash — Inspecter clés racine du JSON seed2
- bash — Extraire paramètres, critères et comparaison du JSON
- bash — Comparer structure seed1/seed2 et entraînement
- bash — Afficher métriques, tâches, échecs et sous-contrôles seed2
- bash — Comparer métriques seed1/seed2 et pertes
- bash — Calculer empreinte, vérifier produits et logs seed2
- bash — Détailler échecs des contrôles et tâches test seed2
- bash — Vérifier échecs graine 1 et absence de fiche
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md`
- bash — Vérifier fiche, coquilles et état git
- bash — Assertion des chiffres clés et de la fiche
- … et 1 autres

**Synthèse produite :**

⏵ Fiche graine 2 rédigée et vérifiée

1. **Fait** — Verdict NÉGATIF partiel : test exact **8/24** (33,3 %, stable graine 1, > baseline 6/24, seuil ≥7/24 atteint), contrôles `inconnu` **70/72** (97,2 %, ≠72/72), **1 code cible émis** (0 exigé), `controles_ok=false`.
2. **Fichiers** — Créé uniquement `reports/rapport-r31-sft-court-seed2.md` (95 lignes) ; sources `reports/r31-sft-court-seed2.json`, `work/nuit-1218/prereg-r31-sft-court-seed2.md`, `reports/rapport-r31-sft-court.md`, `reports/rapport-r31-jeux-courts.md`.
3. **Mesure** — Assertions Python sur JSON et fiche → `OK verification seed2: test 8/24, controles 70/72 (closed_book 36/36, wrong_gist 34/36), codes 2/1, format 72/72, sha256 ok, fiche 95 lignes, 10 premieres lignes pleines`.
4. **Contrôle négatif** — 2 échecs `wrong_gist` : `doc012-neg-wrong-gist` émet le code cible TG-967 (récurrent graine 1), `doc030-neg-wrong-gist` émet LE-633 non cible ; 0 échec `closed_book`, format 72/72.
5. **Ce qui pourrait le rendre faux** — Perte 0,000118 vs format test 12/24 (`resumer`/`extraire` 0/6), succès portés par `refuser` (6) + `repondre` (2), `inconnu` possible réflexe de mode, 2 seeds seulement.
6. **Limites** — Non testé : autres seeds/modèles/checkpoints, early stopping, éval train, échantillonnage, autres longueurs, porte R31, généralisation hors synthetique ; 15 lignes tronquées, greedy, 6 documents test.
7. **Prochaine action** — Diagnostiquer les 2 échecs restants (surtout doc012) et le format `resumer`/`extraire` avant relance ; ne pas modifier critères ni données.
8. **Diff d'état** — « SFT R31 court graine 2 (q28, seed 2, maxlen 1 024, 800 pas, 1 633,7 s, perte ~0,0001) : verdict NÉGATIF partiel — test 8/24 (= graine 1, > baseline 6/24, seuil ≥7/24 atteint), contrôles 70/72 inconnu (1 code cible émis), `controles_ok=false`. Fiche `reports/rapport-r31-sft-court-seed2.md`, JSON `reports/r31-sft-court-seed2.json`. Prochaine action : diagnostic des 2 échecs restants. »
9. **Commit** — Aucun ; aucun `git add`, aucun fichier existant modifié.
10. **Blocage** — Aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md` | 1 | 2 |

### Commandes exécutées (échantillon)

- **T1** Inspecter clés racine du JSON seed2
- **T1** Extraire paramètres, critères et comparaison du JSON
- **T1** Comparer structure seed1/seed2 et entraînement
- **T1** Afficher métriques, tâches, échecs et sous-contrôles seed2
- **T1** Comparer métriques seed1/seed2 et pertes
- **T1** Calculer empreinte, vérifier produits et logs seed2
- **T1** Détailler échecs des contrôles et tâches test seed2
- **T1** Vérifier échecs graine 1 et absence de fiche
- **T1** Vérifier fiche, coquilles et état git
- **T1** Assertion des chiffres clés et de la fiche

## 4. Mesures et résultats marquants

- **T1** `"porte_r31": "porte R31 >= 80 % tenue a l'ecart, non utilisee pour ce dispositif"`
- **T1** `- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, stable vs graine 1 (8/24) et > baseline classique **6/24 (25 %)** ; seuil pré-enregistré **≥ 7/24 atteint** (`sft_batte_baseline=tr`
- **T1** `2:- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, stable vs graine 1 (8/24) et > baseline classique **6/24 (25 %)** ; seuil pré-enregistré **≥ 7/24 atteint** (`sft_batte_baseline=`
- **T1** `26:- **Critères pré-enregistrés** (JSON `criteres_pre_enregistres`) : exactitude stricte test > 6/24 (≥ 7/24) ; contrôles 72/72 `inconnu` et 0 code cible émis ; base non entraînée attendue proche de 0`
- **T1** `35:| **SFT R31 court graine 2 (seed 2)** | **8/24 (33,3 %)** | **9/24 (37,5 %)** | **9/24 (37,5 %)** | **12/24 (50 %)** | **6/24 (25 %)** | **70/72 (97,2 %)** | **2 / 1** |`
- **T1** `36:| SFT R31 court graine 1 (réf. `rapport-r31-sft-court.md`) | 8/24 (33,3 %) | 9/24 (37,5 %) | 10/24 (41,7 %) | 14/24 (58,3 %) | 6/24 (25 %) | 62/72 (86,1 %) | 10 / 3 |`
- **T1** `37:| Baseline classique R31 court (réf. `rapport-r31-jeux-courts.md`) | 6/24 (25 %) | non renseigné | 6/24 | 24/24 | non renseigné | 72/72 (100 %) | 0 / 0 |`
- **T1** `63:| **Total** | **72** | **70/72 (97,2 %)** | **1** | **70/72** | **72/72** | **72/72** |`

