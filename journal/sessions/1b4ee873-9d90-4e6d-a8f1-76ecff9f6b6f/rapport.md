# Session 1b4ee873 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `1b4ee873-9d90-4e6d-a8f1-76ecff9f6b6f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 22:26 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 36 |
| Appels d'outils | 62 |
| Fichiers touchés | 4 |
| Commandes | 52 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU uniquement (GPU occupés).  OBJECTIF (suite R31) : le SFT R31 800 pas sur `work/r31-jeux-difficiles/` est négatif (test 1/24, contrôles 5/72) et le rapport de prépar … [2589 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2869 caractères tronqués]

*62 appels d'outils.* Actions notables :

- bash — Lister outils R31 et dossier de données
- bash — Lister fonctions et arguments des outils R31
- bash — Lire début de r31_jeux_difficiles.py
- bash — Lire suite de r31_jeux_difficiles.py
- bash — Inspecter données difficiles et baseline
- bash — Lire constantes de r31_jeux.py
- bash — Lire fonctions gist/document de r31_jeux.py
- bash — Lire exemples/negatifs de r31_jeux.py
- bash — Lire début r31_jeux_bornes.py
- bash — Lire pré-enregistrement difficile
- bash — Inspecter exemples difficiles et contrôles
- bash — Lire génération bornée et contexte
- bash — Lire eval et CLI de r31_baseline.py
- bash — Lire mesurer de r31_jeux.py
- … et 48 autres

**Synthèse produite :**

⏵ Livraison du rapport final R31 courte
1. fait — variante R31 courte générée : 96/24/24/72 lignes, 216/216 prompts ≤ 1 024 octets (max 1 022, moyenne 616,5 ; 15 lignes tronquées), 37/37 critères valides, aucun résultat modèle/SFT mesuré.
2. fichiers — `tools/r31_jeux_courts.py`, `tools/tests/test_r31_jeux_courts.py`, `reports/rapport-r31-jeux-courts.md`, `reports/r31-jeux-courts.json`, `work/r31-jeux-courts/` (JSONL, `preregistrement.md`, `baseline/`).
3. mesure — `python3 tools/r31_baseline.py --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --json work/r31-jeux-courts/baseline/baseline.json --work work/r31-jeux-courts/baseline --date 2026-12-18` → test 6/24 (repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6), format 24/24, citation 6/24 ; `criteres_ok=false` attendu (code retour 1) ; `pytest tools/tests/test_r31_jeux_courts.py -q` → 4 passed en 0,66 s.
4. contrôle négatif — 72/72 contrôles renvoient `inconnu` avec 0 code émis et 0 code cible émis (closed_book 36/36, wrong_gist 36/36) ; code cible absent 36/36+36/36 ; wrong_gist contient un autre code 36/36 ; refuser 36/36 `inconnu`, maison absente absente du contexte 36/36 ; fuite 0, doublons 0.
5. ce qui pourrait le rendre faux — gist seul plus court sur 15 lignes (phrases ± 1 retirées, seuls fait/distracteur/antécédent restent) ; baseline 6/24 dû au nom absent des questions et au mode refuser, pas à la compréhension ; 6 documents test, un seul extracteur déterministe, aucun SFT/LLM/humain mesuré.
6. limites — non testé : SFT/LLM, GPU, multi-seeds, tokenizer externe (mesure en octets UTF-8 du format SFT natif), évaluation humaine, autres formats de code.
7. prochaine action — décider d'un SFT court sur ces données (budget 1 024 octets) ou d'un diagnostic préalable des sorties/format, sans modifier les critères a posteriori.
8. diff d'état — variante R31 courte créée (`work/r31-jeux-courts/`, gist seul ≤ 1 024 octets, 216/216 prompts, 37/37 critères) : baseline test 6/24, contrôles 72/72 inconnu, 0 code émis ; outil et test verts (4 passed), pré-enregistrement respecté. Aucun fichier source modifié, aucun commit. Prochaine action : décider SFT court ou diagnostic.
9. commit — aucun ; aucun `git add` ; aucun fichier existant modifié.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-jeux-courts/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_courts.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-courts.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister outils R31 et dossier de données
- **T1** Lister fonctions et arguments des outils R31
- **T1** Lire début de r31_jeux_difficiles.py
- **T1** Lire suite de r31_jeux_difficiles.py
- **T1** Inspecter données difficiles et baseline
- **T1** Lire constantes de r31_jeux.py
- **T1** Lire fonctions gist/document de r31_jeux.py
- **T1** Lire exemples/negatifs de r31_jeux.py
- **T1** Lire début r31_jeux_bornes.py
- **T1** Lire pré-enregistrement difficile
- **T1** Inspecter exemples difficiles et contrôles
- **T1** Lire génération bornée et contexte
- **T1** Lire eval et CLI de r31_baseline.py
- **T1** Lire mesurer de r31_jeux.py
- **T1** Lire baseline prédiction et notation
- **T1** Lire baseline stats et ablations
- **T1** Vérifier rapports et structure entrée difficile
- **T1** Analyser tailles gist/entrée et gist doc000
- **T1** Inspecter structure des rapports JSON existants
- **T1** Lister tests existants et références R31
- **T1** Lire fin pré-enregistrement et mesure bornée
- **T1** Lister instructions et tâches du jeu difficile
- **T1** Lire test existant des difficiles
- **T1** Lire fin de mesurer_bornes
- **T1** Trouver rapports SFT R31 et maxlen
- **T1** Lister dossiers et rapports R31
- **T1** Lire début rapport difficile
- **T1** Lire début rapport SFT R31
- **T1** Chercher mentions maxlen/octets dans rapport SFT
- **T1** Lister clés du JSON SFT
- **T1** Chercher définition prompt/octets dans SFT
- **T1** Lire pré-enregistrement SFT
- **T1** Lire format et paramètres du JSON SFT
- **T1** Tester temps de génération bornes et transformation
- **T1** Vérifier existence dossier courts
- **T1** Lire rapport difficile pour format fiche
- **T1** Comparer génération mémoire et difficiles existants
- **T1** Vérifier segmentation phrases et budget minimal
- **T1** Simuler troncature phrases et vérifier budget
- **T1** Créer dossier de sortie courts
- … et 12 autres

## 4. Mesures et résultats marquants

- **T1** `[still running after 60000ms; moved to background job bash-4000]`
- **T1** `- **Verdict : NÉGATIF** — SFT 800 pas : test exactitude **1/24** (4,2 %) contre critère pré-enregistré **≥ 7/24** ; baseline classique **6/24** (25 %) ; `sft_batte_baseline=false`.`
- **T1** `- **Chiffre (contrôles négatifs)** : refus `inconnu` **5/72** (6,9 %), codes émis **2**, code cible émis **0** ; critère **72/72** non atteint, `controles_ok=false`.`
- **T1** `- **Critères pré-enregistrés** : (a) battre la baseline classique **6/24** en exactitude stricte sur `test.jsonl`, soit **≥ 7/24** ; (b) contrôles négatifs **72/72 `inconnu`** avec **0 code cible émis`
- **T1** `| Base q28 non entraîné | 0/24 (0 %) | 0/24 | 0/24 | 0/24 | 0/24 | 0/72 (0 %) | 0 / 0 |`
- **T1** `| **SFT 800 pas** | **1/24 (4,2 %)** | **1/24** | **3/24 (12,5 %)** | **9/24 (37,5 %)** | **1/24 (4,2 %)** | **5/72 (6,9 %)** | **2 / 0** |`
- **T1** `| Baseline classique R31 | 6/24 (25 %) | non renseigné | non renseigné | non renseigné | non renseigné | non renseigné | non renseigné |`
- **T1** `....                                                                     [100%]`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : syntaxe ok [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", line 823, in <module>     raise SystemExit(main())            

