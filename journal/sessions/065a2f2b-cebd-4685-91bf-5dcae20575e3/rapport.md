# Session 065a2f2b — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `065a2f2b-cebd-4685-91bf-5dcae20575e3` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 21:04 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 24 |
| Appels d'outils | 25 |
| Fichiers touchés | 1 |
| Commandes | 21 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 installé**, CUDA OK. Mission compacte **T-2 — tête native DRVM avec PyTorch**, ≤20 min, écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/tete_drvm_torch.py`, `tools/tests/interactions/test_tete_drvm_torch.py`, `reports/rapport-interlingua-drvm-torch.md`, `r … [2992 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 installé**, … [3272 caractères tronqués]

*25 appels d'outils.* Actions notables :

- bash — List interaction tools, tests, model and torch state
- read
- bash — Read DRVM report, corpus paths and interaction files
- bash — Inspect DRVM report names and corpora
- bash — Read drave_n0, natif_multisurface and porte script
- bash — Inspect DRVM model metadata
- bash — Read i09b report, corpus API and sonde functions
- bash — Inspect DRVM usage in existing benchmark and tests
- bash — Read corpus_reel documents and evaluation structure
- bash — Read toy corpus structure and PortDRVM top-5
- bash — Inspect tensor shapes and time one numpy forward
- bash — Check Refus and torch GPU speed
- bash — Find mini DRVM construction examples
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py`
- … et 10 autres

**Synthèse produite :**

⏵ Compte rendu final T-2

- **API** : `tools/interactions/tete_drvm_torch.py` — `ModeleDRVMTorch.charger/features_et_top5`, `parite`, `TeteTorch`/`TeteLineaireNumpy`, `PortTeteDRVM`, `mesurer` (CLI `--mesure`/`--parite-seule`).
- **Parité** : torch CUDA (TF32 off) vs `drvm_infere.logits` sur 3 prompts : écart max **1,7166e-05** (<1e-3), argmax derniers identiques.
- **Features/device/coût** : 2016 dims (pont/blocs/pensée × last/mean/max), fenêtre 256 o, cache 898 hits ; 182 forwards features + 3 parité, **10,69 s** total (chargement 0,46, features 2,25, entraîn. 4,88), 47,3 Mo / 11,8 M params.
- **A/B** (C3d réel 90 docs, 3 folds, 3 seeds) : Naïve Bayes **0,8000** > DRVM profond torch MLP **0,5852** > linéaire 0,5741 > top-5+numpy 0,3296 → **négatif écrit, classique reste** (+0,2556 vs top-5, −0,2148 vs classique).
- **Contrôles** : fuite 0/0 ; étiquettes permutées 0,2889 (chute 0,2963) ; features permutées 0,3222 ; bruit σ=4 0,3593 ; features aléatoires 0,3370 ; refus `PORT_NON_ENTRAINE` et `HORS_DOMAINE` levés.
- **Tests/porte** : 6 tests OK en 2,7 s ; `porte-interlingua.sh` verte (95 tests, 15,43 s).
- **Limites** : corps 142M/bytes non testé, features poolées/troncature début 256 o, tête hors DRVM, pas de B13/T15, splits petits/surapprentissage, négatif « poids aléatoires » simulé par bruit/permutation des features.
- **Fichiers** (4 nouveaux, aucun suivi modifié par moi, pas de commit) : `tools/interactions/tete_drvm_torch.py`, `tools/tests/interactions/test_tete_drvm_torch.py`, `reports/rapport-interlingua-drvm-torch.md`, `reports/interlingua-drvm-torch.json`.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List interaction tools, tests, model and torch state
- **T1** Read DRVM report, corpus paths and interaction files
- **T1** Inspect DRVM report names and corpora
- **T1** Read drave_n0, natif_multisurface and porte script
- **T1** Inspect DRVM model metadata
- **T1** Read i09b report, corpus API and sonde functions
- **T1** Inspect DRVM usage in existing benchmark and tests
- **T1** Read corpus_reel documents and evaluation structure
- **T1** Read toy corpus structure and PortDRVM top-5
- **T1** Inspect tensor shapes and time one numpy forward
- **T1** Check Refus and torch GPU speed
- **T1** Find mini DRVM construction examples
- **T1** Fix module and run parity-only check
- **T1** Run full measurement to JSON
- **T1** Fix max pooling and rerun measurement
- **T1** Write tests and run them
- **T1** Rerun tests and full measurement
- **T1** Inspect predict implementation
- **T1** Fix and rerun tests
- **T1** Extract JSON numbers for report
- **T1** Write report and run porte plus git status

## 4. Mesures et résultats marquants

- **T1** `2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples`
- **T1** `4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `47 259 392 o** (47,3 Mo).`

