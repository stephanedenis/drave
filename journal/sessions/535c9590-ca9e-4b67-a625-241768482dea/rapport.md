# Session 535c9590 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `535c9590-ca9e-4b67-a625-241768482dea` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 08:21 |
| Durée | 0.5 h |
| Tours | 1 |
| Messages | 35 |
| Appels d'outils | 32 |
| Fichiers touchés | 0 |
| Commandes | 27 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132, CUDA OK**. Mission **améliorer le décodeur sémantique appris** (≤25 min, écris directement, pas de longue exploration). Tu peux modifier UNIQUEMENT : `tools/interactions/decodeur_appris_torch.py`, `tools/tests/interactions/test_decodeur_appris_torch.py`, `reports/rapport-interlingua-decode … [3083 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132, CUDA OK**. … [3363 caractères tronqués]

*32 appels d'outils.* Actions notables :

- bash — Check repo status and decoder files
- read
- bash — Read porte script and existing report JSON
- bash — Inspect dataset structure and special characters
- bash — Inspect truncated target endings
- bash — Check escape-relevant chars per split
- bash — Check special chars per split
- bash — Add csv/html/io imports
- bash — Insert hybrid v2 decoder classes/functions
- bash — Replace mesurer with hybrid v2 measurement
- bash — Update CLI and compile module
- bash — Test hybrid training accuracy and speed
- bash — Test full hybrid training metrics
- bash — Inspect canon_json and quickly setup debugging
- … et 15 autres

**Synthèse produite :**

Approche : hybride neuro-symbolique — MLP sur 7 traits structurels du neutre apprend le gabarit (3/format : marqueurs + ops COPY) et le codec (console/html/xml/csv/json) choisi sur train ; contenu recopié par pointeur COPY depuis le neutre. `full_neural=false`.
Résultats test (30 docs/180 paires) : hybride exact **180/180 = 1,0**, char 1,0, sim 1,0 (30/30 chaque format) ; T-3 libre remesuré exact **0/180**, char 0,1094 ; symbolique exact **180/180**, 0,0094 s.
Contrôles : fuite=0, vocab littéraux hors train=0, cibles permutées exact 0/char 0,047, aléatoire exact 0/char 0,0082, ablation sans copie exact 0/char 0,108 ; refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`/`FORMAT_INCONNU` ; JSON strict.
Coût : 8 466 paramètres, 6,35 s d'entraînement, total mesure 32,04 s sur CUDA Quadro RTX 5000 (torch 2.16.0+cu132).
Tests : 7 tests OK en 7,6 s ; `porte-interlingua.sh` verte (128 tests, 43,7 s, 15 JSON stricts).
Limites : hybride non full neural, 3 structures seulement, structure inédite non inventable, copie = exact surtout sur gabarit/codec.
Fichiers modifiés uniquement : `tools/interactions/decodeur_appris_torch.py`, `tools/tests/interactions/test_decodeur_appris_torch.py`, `reports/interlingua-decodeur-appris.json`, `reports/rapport-interlingua-decodeur-appris.md`. Aucun commit.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Check repo status and decoder files
- **T1** Read porte script and existing report JSON
- **T1** Inspect dataset structure and special characters
- **T1** Inspect truncated target endings
- **T1** Check escape-relevant chars per split
- **T1** Check special chars per split
- **T1** Add csv/html/io imports
- **T1** Insert hybrid v2 decoder classes/functions
- **T1** Replace mesurer with hybrid v2 measurement
- **T1** Update CLI and compile module
- **T1** Test hybrid training accuracy and speed
- **T1** Test full hybrid training metrics
- **T1** Inspect canon_json and quickly setup debugging
- **T1** Add JSON codec and retest full hybrid
- **T1** Inspect mismatch on reel-056
- **T1** Add structural features to template model and retest
- **T1** Diagnose remaining mismatches
- **T1** Add dropout/weight decay and retest
- **T1** Use one-hot structural features and retest
- **T1** Use MLP template classifier and validate exact/ablation
- **T1** Check small-test training epochs needed
- **T1** Update tests for hybrid and run them
- **T1** Fix train vocab control and rerun tests
- **T1** Run full measurement and print key results
- **T1** Write updated report markdown and check status
- **T1** Run required unittest suite and porte-interlingua
- **T1** Confirm only allowed files changed by this task

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 5, in <module> TypeError: sequence item 0: expected str instance, list found [exit code: 1]
- **T1** : tests updated [stderr] test_controles_permutation_aleatoire_et_vocab_train (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_controles_permutation_aleatoire_et_vocab_tr

