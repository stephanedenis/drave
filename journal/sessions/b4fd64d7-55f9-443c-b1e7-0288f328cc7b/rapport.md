# Session b4fd64d7 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `b4fd64d7-55f9-443c-b1e7-0288f328cc7b` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 18:32 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 28 |
| Appels d'outils | 31 |
| Fichiers touchés | 3 |
| Commandes | 24 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3d — corpus réel Interlingua** (≤15 min, écris directement). Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/corpus_reel_interlingua.py`, `tools/tests/interactions/test_corpus_reel_interlingua.py`, `reports/rapport-interlingua-corpus-reel.md`, `reports/interlingua-corpus-reel … [2903 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3d — corpus  … [3183 caractères tronqués]

*31 appels d'outils.* Actions notables :

- bash — Lister interactions, données et docs
- bash — Vérifier git, rapports et format udhr
- bash — Lire corpus_interlingua existant
- bash — Lister API formats, sondes, corpus
- bash — Voir rapport corpus existant
- bash — Lire structure document et sondes
- bash — Échantillonner les sources de corpus
- bash — Lire corpus jouet et fin module C3c
- bash — Échantillonner contenus réels
- bash — Estimer candidats par source bornée
- bash — Voir lignes 100-175 du corpus littéraire
- bash — Inspecter la porte et état git
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_reel_interlingua.py`
- bash — Tester construction et mesure du corpus réel
- … et 17 autres

**Synthèse produite :**

⏵ Bilan final C3d

C3d terminé : 4 nouveaux fichiers, aucun fichier existant modifié, aucun commit.
Sources bornées : `corpus_fr_litterature.txt` lignes 170–369 (39 candidats), `docs/theorie`+`docs/methode` (16 fichiers, 190 candidats), `docs/implantation` (8 fichiers, 109 candidats).
Chiffres : 90 docs (30/classe, 30/fold), 4 112 mots (20–79/doc), 540 surfaces + 540 bruitées (6 formats), vocabulaire unique surfaces 1 519 vs jouet C3c 133 (11,4×).
Contrôles : fuite=0 ; sonde classe 0,8512 (min 0,7333) ; permutées 0,0883 (chute 0,763) ; corpus permuté 0,0685 (chute 0,783) ; neutre 0,3333 ; bruit gold conservé et sonde maintenue ; jouet C3c mêmes contrôles verts.
Tests/porte : 7 tests OK en 3,65 s (<12 s) ; `bash tools/porte-interlingua.sh` verte (86 tests, 10,87 s).
Limites : extraits locaux courts/bornés, 3 classes, surfaces `formats.rendre`, pas B13/T15/humain, bruit synthétique.
Note : les rapports `interlingua-contrats/verification` étaient déjà modifiés dans l'arbre avant mes écritures ; mes commandes n'écrivent que les fichiers `corpus-reel` nouveaux.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_reel_interlingua.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_reel_interlingua.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-corpus-reel.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister interactions, données et docs
- **T1** Vérifier git, rapports et format udhr
- **T1** Lire corpus_interlingua existant
- **T1** Lister API formats, sondes, corpus
- **T1** Voir rapport corpus existant
- **T1** Lire structure document et sondes
- **T1** Échantillonner les sources de corpus
- **T1** Lire corpus jouet et fin module C3c
- **T1** Échantillonner contenus réels
- **T1** Estimer candidats par source bornée
- **T1** Voir lignes 100-175 du corpus littéraire
- **T1** Inspecter la porte et état git
- **T1** Tester construction et mesure du corpus réel
- **T1** Lancer mesure 3 seeds et résumer
- **T1** Inspecter folds du corpus jouet
- **T1** Lancer tests et mesure finale
- **T1** Voir folds jouet pour contrôle corpus permuté
- **T1** Inspecter prédictions du fold jouet
- **T1** Vérifier distribution des étiquettes permutées jouet
- **T1** Relancer tests et mesure finale
- **T1** Inspecter contrôle corpus permuté jouet
- **T1** Relancer tests et mesure finale après équilibrage
- **T1** Lancer test, porte et vérifier git
- **T1** Vérifier horodatage et diff des autres rapports

## 4. Mesures et résultats marquants

- **T1** `2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples`
- **T1** `4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `2. **Actions** — 12 actions canoniques (`actions._actions_mesure`) × 3 surfaces`
- **T1** `4. **Ambiguïté/bruit contrôlé** — `corpus_semantique_bruite()` : 60 documents × 6 formats ×`
- **T1** `| Documents sémantiques | 60 × 6 formats × 3 seeds = 1080 surfaces |`
- **T1** `| Actions stratifiées | 84 exemples (28/28/28), 12 actions dans chaque split, 3 formats × 28, variantes base 36 / surface 36 / params 12 |`
- **T1** `| Bruit sémantique | 1080 variantes, gold conservé 100 %, distinctes 100 %, exactitude 1.0 (min 1.0) |`
- **T1** `- Ambiguïté : gold conservé (100 % sémantique, 72/72 actions), variantes distinctes des bases,`
- **T1** `Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats`
- **T1** `(`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `"""12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] test_cli_mesure_json_strict (tools.tests.interactions.test_corpus_reel_interlingua.TestCorpusReelInterlingua.test_cli_mesure_json_strict) ... ok test_construction_equilibre_et_provenance (too
- **T1** : [stderr] test_cli_mesure_json_strict (tools.tests.interactions.test_corpus_reel_interlingua.TestCorpusReelInterlingua.test_cli_mesure_json_strict) ... ok test_construction_equilibre_et_provenance (too

