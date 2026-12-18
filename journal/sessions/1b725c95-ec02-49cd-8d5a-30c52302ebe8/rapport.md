# Session 1b725c95 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `1b725c95-ec02-49cd-8d5a-30c52302ebe8` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 21:04 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 36 |
| Appels d'outils | 42 |
| Fichiers touchés | 3 |
| Commandes | 38 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 est installé**, CUDA OK (2× RTX 5000 16 Go). Mission compacte **T-1 — baseline PyTorch GPU pour C4 Interlingua**, ≤20 min, écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/modele_torch_interlingua.py`, `tools/tests/interactions/test_modele_torch_interlingua … [2649 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 est install … [2929 caractères tronqués]

*42 appels d'outils.* Actions notables :

- bash — Check git status and list relevant directories
- bash — Check torch and CUDA availability
- bash — Inspect file sizes and function signatures
- bash — Read porte-interlingua script
- bash — Read existing modele report and JSON
- bash — Read corpus_semantique implementation
- bash — Read bruite, actions stratifiees, traces
- bash — Read sondes and existing model tests
- bash — Read modele header and features/classes
- bash — Read evaluer_encodeur and decodeur
- bash — Read evaluer_interpreteur_stratifie, politique, mesurer, main
- bash — Read bruite and politique evaluations
- bash — Read existing report and extract classic/numpy numbers
- bash — Read remaining model test file
- … et 28 autres

**Synthèse produite :**

⏵ Résultat T-1 envoyé à l'agent parent.

T-1 terminé — 4 nouveaux fichiers uniquement, aucun commit : `tools/interactions/modele_torch_interlingua.py`, `tools/tests/interactions/test_modele_torch_interlingua.py`, `reports/rapport-interlingua-torch.md`, `reports/interlingua-torch.json`.
Device `cuda` (torch 2.16.0+cu132, Quadro RTX 5000, 2 GPUs) ; `mesurer` 3 seeds 33,68 s (fit 115,1 ms, inférence 1,66 ms) ; tests 8/8 OK 14,07 s ; porte verte 95 tests 14,42 s.
A/B : C3/C3c 1,0 partout ; C3d réel torch 0,8 vs numpy 0,7704 vs NB 0,863 ; interpréteur capacité 1,0 partout, action sém 0,7619 vs numpy 0,7857 vs classique 1,0, action_12 0,7024 vs 0,6071 ; politique famille 0,65 vs numpy/NB 0,7 (maj 0,2), acte final 0,7167 vs 0,7 vs NB 0,55, maj 0,6 ; décodeur symbolique 360/360.
Contrôles négatifs tous vrais (fuite 0, permutées, corpus permuté, invariance, refus, abstention, déterminisme, rejeu, JSON strict) ; tests en tmpdir uniquement.
Limites : torch externe absent de pyproject, corpus jouets/C3d 90 docs, MLP sac-de-mots sans DRVM/B13/T15, CR/CUDA, décodeur symbolique ; d'autres fichiers suivis modifiés par des agents concurrents, pas par T-1.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_torch_interlingua.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_torch_interlingua.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-torch.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check git status and list relevant directories
- **T1** Check torch and CUDA availability
- **T1** Inspect file sizes and function signatures
- **T1** Read porte-interlingua script
- **T1** Read existing modele report and JSON
- **T1** Read corpus_semantique implementation
- **T1** Read bruite, actions stratifiees, traces
- **T1** Read sondes and existing model tests
- **T1** Read modele header and features/classes
- **T1** Read evaluer_encodeur and decodeur
- **T1** Read evaluer_interpreteur_stratifie, politique, mesurer, main
- **T1** Read bruite and politique evaluations
- **T1** Read existing report and extract classic/numpy numbers
- **T1** Read remaining model test file
- **T1** Read C4 report and extract baseline numbers
- **T1** Check torch references and metadata keys
- **T1** Inspect corpus_reel_interlingua signatures
- **T1** Read corpus reel header
- **T1** Read corpus_reel structure and evaluation
- **T1** Read ModeleLineaire and abstention helper
- **T1** Check real corpus availability and timing
- **T1** Check FAMILLES and pyproject deps
- **T1** Fix minor issues and run quick torch measure
- **T1** Fix controls access and profile blocks
- **T1** Investigate numpy 0.0 on real corpus
- **T1** Patch real numpy classes and reduce epochs, re-profile
- **T1** Patch abstention control and test short mesurer
- **T1** Run new torch tests
- **T1** Identify failing assertion line
- **T1** Fix test assertions and rerun tests
- **T1** Run full 3-seed torch measurement and write JSON
- **T1** Locate numpy encoder instantiations
- **T1** Fix noisy numpy baseline classes
- **T1** Reduce epochs and rerun tests for speed
- **T1** Regenerate full measurement JSON with fixes
- **T1** Extract report figures from torch JSON
- **T1** Run Interlingua gate
- **T1** Verify only new files added and JSON strict

## 4. Mesures et résultats marquants

- **T1** `| Objets de l'échantillon (6 types × 9 rôles) | 6 |`
- **T1** `| Création moyenne | 0,074 ms |`
- **T1** `| Validation moyenne | 0,253 ms |`
- **T1** `| Projection RSN moyenne | 0,616 ms |`
- **T1** `| Aller-retour socle moyen | 1,659 ms |`
- **T1** `2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples`
- **T1** `4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `"corpus": "C3c corpus_interlingua (corpus_semantique n=60 × 6 formats, "`
- **T1** `"corpus_semantique_bruite n=60 × 6, exemples_actions_stratifies "`
- **T1** `"84 (28/28/28, 12 actions), corpus_actions 12×3, "`
- **T1** `| Encodeur propre (5 folds C3, 60×6) | test | NB 1,0 | 1,0 | 0,0 |`
- **T1** `| Décodeur symbolique (60×6) | fidélité | 360/360 = 1,0 | aucune prétention neuronale | — |`
- **T1** `contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 9.405s · fit moyen 104.265 ms`
- **T1** `contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 9.887s · fit moyen 144.182 ms`
- **T1** `contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 37.1941s · fit moyen 119.686 ms`
- **T1** `contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 6.9365s · fit moyen 115.204 ms`
- **T1** `contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 33.6838s · fit moyen 115.146 ms`
- **T1** `"corpus": "C3 corpus_semantique (60×6, 5 folds), C3c corpus_semantique_bruite (60×6), C3d corpus_reel (90×6, 3 folds, sources locales), exemples_actions_stratifies (84, 28/28/28, 12 actions), traces_i`

## 5. Erreurs rencontrées

4 sorties en erreur ou divergentes. Les premières :

- **T1** : # Rapport — C1b, modèle interlingua neutre typé  **Ligne de roadmap** : C1b. **Dispositif** : `tools/interactions/interlingua.py` (stdlib + `Refus` de `tools.interactions.commun`), tests `tools/tests/
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 4, in <module>   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_torch_interlingua.py", line 1301, in
- **T1** : enc 4.76 1.0 1.0 1.0 {'fuite_zero': True, 'invariance_6_formats': True, 'determinisme': True, 'torch_reussit': True, 'etiquettes_permutees_chutent': True, 'corpus_permute_chute': True, 'seuil_abstenti
- **T1** : device : cuda (torch 2.16.0+cu132, cuda True)   encodeur : torch 1.0 vs numpy 1.0 vs NB 1.0 · invariance 1.0 · fuite 0   encodeur bruité : torch 1.0 vs numpy 0.0 vs NB 1.0   encodeur réel : torch 0.77

