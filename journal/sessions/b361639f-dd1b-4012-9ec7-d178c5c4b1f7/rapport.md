# Session b361639f — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `b361639f-dd1b-4012-9ec7-d178c5c4b1f7` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 21:04 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 27 |
| Appels d'outils | 32 |
| Fichiers touchés | 3 |
| Commandes | 27 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 installé**, CUDA OK. Mission compacte **T-3 — décodeur/générateur sémantique appris (baseline PyTorch honnête)**, ≤20 min, écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/decodeur_appris_torch.py`, `tools/tests/interactions/test_decodeur_appris_torch.py`,  … [3105 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 installé**, … [3385 caractères tronqués]

*32 appels d'outils.* Actions notables :

- bash — Explore repo structure and key files
- bash — Check git status and torch
- bash — List functions in key modules
- bash — Inspect porte and existing reports
- bash — Read corpus_semantique and formats.rendre
- bash — Read corpus_reel functions
- bash — Check corpus helper and torch usage
- bash — Inspect test style and formats registry
- bash — Compute corpus and surface length stats
- bash — Read documents_formats and sample real doc
- bash — Check uniqueness, lengths, GPU, validation
- bash — Inspect Refus and model module conventions
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/decodeur_appris_torch.py`
- bash — Smoke test tiny measurement on CPU
- … et 18 autres

**Synthèse produite :**

⏵ Terminé : T-3 livré et rapport envoyé au parent.

- **Fichiers créés** (aucun existant modifié, pas de commit) : `tools/interactions/decodeur_appris_torch.py`, `tools/tests/interactions/test_decodeur_appris_torch.py`, `reports/rapport-interlingua-decodeur-appris.md`, `reports/interlingua-decodeur-appris.json`.
- **API** : `serialiser_objet`, `construire_jeu`, `verifier_disjoint`, `DecoderAppris.{entrainer,decoder,generer_lot,evaluer}`, `comparer_symbolique`, `mesurer`, CLI `--mesure`.
- **Dispositif** : C3 60 + C3d 90 = 150 docs / 900 ex., split 90/30/30 docs, 6 formats, GRU char attention emb 48/cache 128/1 couche, 1 053 526 params (6 modèles), 15 époques, CUDA RTX 5000, 56,0 s total.
- **Chiffres** : appris exact 0/180 tous formats, char accuracy 11,15 %, similarité 19,46 % ; symbolique `formats.rendre` exact 180/180 en 0,0086 s.
- **Contrôles** : fuite 0, vocabulaire train seul, surfaces permutées exact 0 / char 3,21 %, cible aléatoire exact 0 / char 0,51 %, refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`/`FORMAT_INCONNU`, JSON strict.
- **Validation** : 6 tests OK en 7,7 s ; `porte-interlingua.sh` verte (95 tests, 13,94 s).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/decodeur_appris_torch.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_decodeur_appris_torch.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-decodeur-appris.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Explore repo structure and key files
- **T1** Check git status and torch
- **T1** List functions in key modules
- **T1** Inspect porte and existing reports
- **T1** Read corpus_semantique and formats.rendre
- **T1** Read corpus_reel functions
- **T1** Check corpus helper and torch usage
- **T1** Inspect test style and formats registry
- **T1** Compute corpus and surface length stats
- **T1** Read documents_formats and sample real doc
- **T1** Check uniqueness, lengths, GPU, validation
- **T1** Inspect Refus and model module conventions
- **T1** Smoke test tiny measurement on CPU
- **T1** Run full T-3 measurement on GPU
- **T1** Check test style for skip/setup
- **T1** Read measurement log and run tests
- **T1** Summarize full report JSON
- **T1** Inspect training histories
- **T1** Verify permutation alignment by id
- **T1** Patch permutation control and params history
- **T1** Fix test permutation alignment and leak injection
- **T1** Run T-3 unit tests
- **T1** Re-run full T-3 measurement on GPU
- **T1** Inspect existing report markdown style
- **T1** Read final measurement results
- **T1** Run porte-interlingua gate
- **T1** Verify git status and strict JSON

## 4. Mesures et résultats marquants

- **T1** `2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples`
- **T1** `4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats`
- **T1** `(`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `# invariance et collisions sur les 60 docs × 3 formats`
- **T1** `| Objets de l'échantillon (6 types × 9 rôles) | 6 |`
- **T1** `| Création moyenne | 0,074 ms |`
- **T1** `| Validation moyenne | 0,253 ms |`
- **T1** `| Projection RSN moyenne | 0,616 ms |`
- **T1** `| Aller-retour socle moyen | 1,659 ms |`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : T-3 écrit reports/interlingua-decodeur-appris.json | device=cuda params=1053526 appris exact=0.0 char=0.1115 symbolique exact=1.0 temps=54.3514s --- T-3 écrit /tmp/tmpxie8tnr0/rapport.json | device=cp

