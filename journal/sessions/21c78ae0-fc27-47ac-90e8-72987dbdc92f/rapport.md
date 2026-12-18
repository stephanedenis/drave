# Session 21c78ae0 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `21c78ae0-fc27-47ac-90e8-72987dbdc92f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:12 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 30 |
| Appels d'outils | 46 |
| Fichiers touchés | 4 |
| Commandes | 17 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 90 min, arrêt sur résultat mesuré ou blocage nommé.  OBJECTIF : sur N4 (consigne courte), clore la question « couvrir chaque règle à l'entraînement vs séparer règle/donnée » : pré-enregistrer un split **par donnée** (mots tenus à l'écart) où **toutes les règles sont couvertes à l'entraînement**, entraîner le  … [3321 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 90 min, arrêt sur résultat mes … [3601 caractères tronqués]

*46 appels d'outils.* Actions notables :

- read
- glob
- bash — Check checkpoints, GPU state, existing test file
- bash — Count rules and words in datasets
- bash — Inspect evaluation script CLI options
- bash — Check git status and target paths
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_couverture.py`
- bash — Generate corpus and run unit tests
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py`
- bash — Regenerate corpus and rerun tests
- bash — Probe evaluation script format on base model
- bash — Record UTC time and corpus checksums
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md`
- … et 17 autres

**Synthèse produite :**

⏵ 1. fait — Porte N4.11 atteinte sur split par donnée : 73/80 exact = 91,25 % (préfixe identique) sur 8 règles × 10 mots tenus, toutes règles couvertes au train (98 paires/règle, 784, graine 0, fuite 0) ; E160 138/160 (86,25 %), témoin mots vus 389/392 (99,23 %).
2. fichiers — tools/generer_consignes_couverture.py ; tools/tests/test_consignes_couverture.py (8 tests OK) ; work/n4-couverture/ (corpus, jeux, q28-couverture.pt, logs, preregistrement.md) ; reports/rapport-n4-11-couverture-regles.md ; reports/resultats-n4-11-couverture.json (strict).
3. mesure — PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-couverture/q28-couverture.pt ; puis eval_split.py greedy 32 o : exact 73/80, par règle repete 9, maj 7, min 8, deux 10, parentheses 10, guillemets 10, crochets 9, trois_fois 10.
4. contrôle négatif — base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80 dont 10 repete recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 ; fuite mots tenus dans train 0 occurrence — tous seuils pré-enregistrés ≤10 % respectés.
5. ce qui pourrait le rendre faux — un seul run/seed (corpus 0, torch 1), lr 1e-4, 800 pas, lot 4 ; 80 paires seulement ; 10 mots tenus fixés ; 7/7 échecs E80 sur mots accentués (forêt, désert, île) ; corpus en deux casses dont cas identité maj/min.
6. limites — non testé : règle inédite zéro-shot (0/98 en N4.10), génération libre hors Q:/R:, stabilité multi-seed/lr/pas, factorisation interne règle/donnée ; pré-enregistrement gelé avant train (work/n4-couverture/preregistrement.md, sha256 ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822).
7. prochaine action — marquer N4.11 dans backlog/roadmap (couvrir chaque règle suffit pour les mots tenus ; zéro-shot règle reste nul) et traiter la fragilité aux diacritiques avant R31.
8. diff d'état — N4.11 mesuré : split par donnée à 8 règles couvertes 73/80 exact (91,25 %) sur mots tenus, contrôles négatifs 0/80, fuite 0 ; la couverture des règles suffit sur mots tenus, le zéro-shot de règle reste 0/98.
9. commit — aucun (aucun git add ; aucun fichier existant modifié, checkpoints existants intacts).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_couverture.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/resultats-n4-11-couverture.json` | 0 | 2 |

### Commandes exécutées (échantillon)

- **T1** Check checkpoints, GPU state, existing test file
- **T1** Count rules and words in datasets
- **T1** Inspect evaluation script CLI options
- **T1** Check git status and target paths
- **T1** Generate corpus and run unit tests
- **T1** Regenerate corpus and rerun tests
- **T1** Probe evaluation script format on base model
- **T1** Record UTC time and corpus checksums
- **T1** Backup preregistration and clean probe files
- **T1** Train q28 142M SFT with terminator on GPU 1
- **T1** Evaluate trained model on all held-out games and controls
- **T1** Evaluate base q28 on E80 negative control
- **T1** Compute per-rule and control statistics from eval outputs
- **T1** Write strict results JSON and validate it
- **T1** Locate wording to correct in results JSON
- **T1** Run final tests and validate outputs and file scope
- **T1** Remove generated pyc for new module

## 4. Mesures et résultats marquants

- **T1** `GLOBAL E80 73 80 91.25% prefixe 73`
- **T1** `1 # N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus`
- **T1** `2 > **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; tém`
- **T1** `4 > **Dispositif** : split par donnée — 49 mots vus × 8 règles × 2 casses = 784 paires (graine 0, 98/règle), 10 mots tenus`
- **T1** `7 > **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregist`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : M docs/pilotage/backlog/dependances.md  M docs/pilotage/en-cours.md  M docs/pilotage/manques.md  M docs/pilotage/roadmap-n-natif.md --- ls: cannot access 'work/n4-couverture': No such file or director
- **T1** : Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py", line 335, in <module>     main()     ~~~~^^   File "/home/stephane/Da

