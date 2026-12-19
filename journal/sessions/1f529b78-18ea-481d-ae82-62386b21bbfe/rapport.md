# Session 1f529b78 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `1f529b78-18ea-481d-ae82-62386b21bbfe` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 20:23 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 33 |
| Appels d'outils | 50 |
| Fichiers touchés | 4 |
| Commandes | 41 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne lance pas d'entraînement long GPU ; un smoke test CPU de 2–5 pas suffit).  OBJECTIF (suite R31 étape 1/1b/difficile : `reports/rapp … [3340 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [3620 caractères tronqués]

*50 appels d'outils.* Actions notables :

- bash — Check target files and sizes
- bash — Grep function definitions in tools
- bash — Read sft_natif.py entirely
- bash — Read NativeModel config and model
- bash — Read n1_neural_rsn SFT and eval helpers
- bash — Inspect R31 JSONL samples
- bash — Summarize JSONL schemas and tasks
- bash — Read existing R31 preregistration
- bash — Read R31 report
- bash — Read forward and find q28 metadata refs
- bash — Check prompt and target lengths
- bash — Inspect baseline for task conventions
- bash — Analyze sequence length vs 2048
- bash — Find model config usage
- … et 36 autres

**Synthèse produite :**

⏵ Rapport final R31 SFT
1. **fait** — Outil `tools/r31_sft.py` créé (format, SFT perte réponse seule, évaluation greedy contrôles/JSON strict) + dry-run CPU q28 2 pas / 2 exemples validé.
2. **fichiers** — `tools/r31_sft.py`, `tools/tests/test_r31_sft.py`, `reports/rapport-r31-sft.md`, `work/r31-sft/preregistrement.md`, `work/r31-sft/dry-run-q28.json` (+ `dry-run-q28.pt`).
3. **mesure** — `python3 tools/r31_sft.py --device cpu --limite 2 --pas 2 --lot 2 --max-octets 8 --lot-eval 2 --json work/r31-sft/dry-run-q28.json --sortie work/r31-sft/dry-run-q28.pt` → exit 0, pertes 3,3165→3,1190, 124,8 s ; pytest `tools/tests/test_r31_sft.py` → 8 passed (3,98 s).
4. **contrôle négatif** — Base q28 non entraînée : test 0/2 exactitude, contrôles `inconnu` 0/2 ; après 2 pas : test 0/2, contrôles `inconnu` 0/2 ; les contrôles échouent dès qu’ils ne renvoient pas exactement `inconnu` ou émettent `code_cible`.
5. **ce qui pourrait le rendre faux** — Troncature tête/queue à 2048 coupe la section du fait sur 46/96 train et 12/24 test ; mémorisation possible sur 96 exemples ; contrôles satisfaits par un `inconnu` réflexe.
6. **limites** — Aucun run GPU ni mesure 800 pas / 24 test / 72 contrôles ; pas de sélection multi-checkpoints ; dry-run limité à 2 pas et 2 exemples.
7. **prochaine action** — Lancer la commande GPU prête : `CUDA_VISIBLE_DEVICES=... ~/gpu-env/bin/python tools/r31_sft.py --train work/r31-jeux-difficiles/train.jsonl --val work/r31-jeux-difficiles/val.jsonl --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --init work/nuit-26-11/q28.pt --pas 800 --json reports/r31-sft.json --sortie work/r31-sft/q28-r31.pt`.
8. **diff d'état** — Outil SFT/évaluation R31 créé (tools/r31_sft.py), pré-enregistrement work/r31-sft/preregistrement.md, tests CPU 8/8 verts, dry-run CPU q28 2 pas (base 0/2 test, 0/2 inconnu) ; aucun run GPU. Prochaine action : lancer la commande GPU 800 pas et comparer au 6/24.
9. **commit** — aucun.
10. **blocage** — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-sft/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_sft.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check target files and sizes
- **T1** Grep function definitions in tools
- **T1** Read sft_natif.py entirely
- **T1** Read NativeModel config and model
- **T1** Read n1_neural_rsn SFT and eval helpers
- **T1** Inspect R31 JSONL samples
- **T1** Summarize JSONL schemas and tasks
- **T1** Read existing R31 preregistration
- **T1** Read R31 report
- **T1** Read forward and find q28 metadata refs
- **T1** Check prompt and target lengths
- **T1** Inspect baseline for task conventions
- **T1** Analyze sequence length vs 2048
- **T1** Find model config usage
- **T1** Check existing R31 tests and target dir
- **T1** Inspect q28 checkpoint config without loading weights
- **T1** Check R31 files and git status
- **T1** Check torch in system and gpu env
- **T1** Read existing R31 test style
- **T1** Load q28 config from checkpoint
- **T1** Benchmark q28 CPU forward speed
- **T1** Locate baseline metric functions
- **T1** Read baseline prediction and metrics
- **T1** Check code fields across splits
- **T1** Check disk, directory, CPU, memory
- **T1** Compile and check key lines
- **T1** Hash R31 JSONL datasets for prereg
- **T1** Run R31 SFT tests
- **T1** Benchmark q28 CPU greedy 4 bytes
- **T1** Debug max_pos and prompt lengths
- **T1** Reproduce q28 forward on prompts
- **T1** Debug greedy forward input
- **T1** Re-run R31 SFT tests
- **T1** Benchmark fixed q28 greedy CPU
- **T1** Run q28 CPU dry-run training/eval
- **T1** Inspect dry-run JSON metrics
- **T1** Verify dry-run checkpoint reload
- **T1** Check gitignore and our files status
- **T1** Run pytest and unittest suites
- **T1** Verify deliverables and CLI help
- … et 1 autres

## 4. Mesures et résultats marquants

- **T1** `....                                                                     [100%]`
- **T1** `/dev/mapper/system-root   11T  9,2T  1,7T  85% /home/stephane/Data13TB`
- **T1** `........                                                                 [100%]`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : -rw-------. 1 stephane stephane  5218 18 déc 20:17 reports/rapport-r31-jeux-difficiles.md -rw-r--r--. 1 stephane stephane 47209 16 déc 11:55 tools/n1_neural_rsn.py -rw-r--r--. 1 stephane stephane 1141
- **T1** : [2048, 2048] [stderr] Traceback (most recent call last):   File "<stdin>", line 7, in <module>   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py", line 214, in generer_greedy_lo

