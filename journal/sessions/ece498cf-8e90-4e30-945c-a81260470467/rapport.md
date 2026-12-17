# Session ece498cf — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `ece498cf-8e90-4e30-945c-a81260470467` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 08:46 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 47 |
| Appels d'outils | 76 |
| Fichiers touchés | 6 |
| Commandes | 47 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~60 min : auditer et mettre à jour la porte N2 / le palier 1, re-pin sur le meilleur chiffre validé (2,6835 du 142 M q28 si le checkpoint et le mètre le confirment), et écrire une proposition de critère du palier 1 v4.  CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en- … [3432 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [3712 caractères tronqués]

*76 appels d'outils.* Actions notables :

- bash — List workspace and key N2 files
- bash — Inventory work/n2ac and work/n2*
- read
- bash — Check git status and recent history
- bash — Inspect n2-clean-nuit, q28, palier1 reports and tools
- bash — Verify 142m checkpoint sidecar, sha256 and measurement
- bash — Locate N2 tests, meter and sidecars
- bash — Check GPU, python env and meter scripts
- bash — Find N2 test files and references
- bash — Read gate registry and three-level gate script
- bash — Check GPU processes and gate references
- bash — Search for N2-related tests and scripts
- bash — Read original porte-n2 report and list related reports
- bash — Verify checkpoints and run baseline default gate
- … et 53 autres

**Synthèse produite :**

⏵ Synthèse finale du re-pin N2 et de la proposition palier 1 v4

**Re-pin N2 effectué et validé ; proposition palier 1 v4 rédigée et vérifiée rétroactivement.**

\## 1. Checkpoint 2,6835 confirmé
- **Chemin** : `work/n2-clean-nuit/142m_rope_8k.pt`
- **sha256** : `c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f`
- **567 785 178 o**, **141 935 400 paramètres**, sidecar conforme (`drave-n0-rope`, `window` 512, `positions` rope, corpus `data/corpus_propre/train.txt`).
- Mesure `--mode mesure` : **val 2,6835 = 2,6835**, **test 2,7368**, **permuté 2 113,0265** (code 0).

\## 2. Porte avant / après
| | Avant (défaut 2,7856) | Après (défaut 142 M 2,6835) |
|---|---:|---:|
| val 1 024 | 2,7856 = 2,7856 | **2,6835 = 2,6835** |
| test 1 024 | 2,8566 | **2,7368** |
| permuté | 1 636,1104 | **2 113,0265** |
| non-régression ≤ 2,80 | tenue, marge 0,0144 | **tenue, marge 0,1165** |
| seuil 2,5 | manque 0,2856 | **manque 0,1835** |
| code | 0 | **0** |

- Archive `--archive` : `work/n2ac/propre512-8k.pt` rejouée à l’identique (2,7856 / 2,8566 / 1 636,1104), code 0.
- `--mode chantier` : **code 1**, « PPL 2,6835 ≥ 2,50 (manque 0,1835) ».
- Auto-test `N2_PERMUTATION=identite` : **code 1**, « la validation permutée donne 2,6835 (≤ 100) : le mètre ne mesure plus l'ordre ». Un OOM transitoire GPU 0 dû à des processus tiers a été contourné sur GPU 1, sans tuer aucun processus.

\## 3. Fichiers modifiés / créés
- **Modifiés** : `tools/porte_n2.py` (+129/-55 avec le shell : référence active 2,6835, constantes `ARCHIVE_*` 2,7856, option `--archive`, JSON v2), `tools/porte-n2.sh` (en-tête/usage/dépendances re-pinnés).
- **Créés** : `tools/tests/test_porte_n2.py`, `reports/porte-n2-repin.json`, `reports/rapport-porte-n2-repin.md`, `reports/palier1-critere-v4.json`, `reports/palier1-critere-v4.md`.
- **Non touchés** : `reports/porte-n2.json`, `reports/n2-porte-propre*.{json,md}`, `tools/n1_neural_*.py`, `docs/pilotage/*`, `AGENTS.md`, `journal/`, `backlog/`. Aucun `git add/commit/push`.

\## 4. Tests exécutés
- `python3 tools/tests/test_porte_n2.py` : code 0.
- `CUDA_VISIBLE_DEVICES=1 python3 tools/tests/test_porte_n2.py --integration` : code 0 (2,6835 / test 2,7368 / permuté > 100 / manque 0,1835).
- `bash tools/porte-trois-niveaux.sh` : **code 0** (PORTE TENUE, 22/22 critères, N2 RSN 18/18, N1 neural 6/6).
- `python3 tools/tests/test_rsn_noyau.py` : code 0 (5/5) ; `test_n1_neural_rsn.py` : code 0 (6/6).
- `PORTES="n2" DELAI=300 bash tools/toutes-les-portes.sh` : **1 ve
… [2031 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py` | 0 | 11 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_porte_n2.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v4.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v4.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-porte-n2-repin.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List workspace and key N2 files
- **T1** Inventory work/n2ac and work/n2*
- **T1** Check git status and recent history
- **T1** Inspect n2-clean-nuit, q28, palier1 reports and tools
- **T1** Verify 142m checkpoint sidecar, sha256 and measurement
- **T1** Locate N2 tests, meter and sidecars
- **T1** Check GPU, python env and meter scripts
- **T1** Find N2 test files and references
- **T1** Read gate registry and three-level gate script
- **T1** Check GPU processes and gate references
- **T1** Search for N2-related tests and scripts
- **T1** Read original porte-n2 report and list related reports
- **T1** Verify checkpoints and run baseline default gate
- **T1** Measure 142M q28 checkpoint with full gate
- **T1** Check references and test runners for N2 gate
- **T1** Check tracked status of gate and report files
- **T1** Inventory N2 work dirs, corpus and q28 sidecar
- **T1** Find all N2-named files and test mentions
- **T1** Review gate usage and candidate N2 tests
- **T1** Read v2 bench metric definitions
- **T1** Read seed control script and v2 results
- **T1** Check tracked N2 files and n2ac inventory
- **T1** Inspect checkpoint configs and rope model loader
- **T1** Check documentation references and existing v4 files
- **T1** Backup gate files before editing
- **T1** Locate remaining reference usages in gate body
- **T1** Verify edited gate body references and syntax
- **T1** Run fast N2 guard tests and check help
- **T1** Rerun fast N2 guard tests
- **T1** Fix helper name collision and rerun tests
- **T1** Run repinned gate nominal, archive, chantier, permutation autotest
- **T1** Compute v4 verification metrics from existing v3 data
- **T1** Compute statistical separation for loop rates
- **T1** Check GPU availability before retrying tests
- **T1** Run permutation autotest and integrated N2 guard on GPU 1
- **T1** Check current date and modified files status
- **T1** Run final clean default gate on GPU 1
- **T1** Validate v4 JSON and retroactive check snippet
- **T1** Hash v4 JSON and inspect clean gate JSON
- **T1** Build repin report JSON from measured runs
- … et 7 autres

## 4. Mesures et résultats marquants

- **T1** `50d359178 Journal — heartbeat session 5bfd42e1 à 16 h 30 ; N1 neural naturel : critère non atteint, meilleur compromis 9/61 exact (14,75 %), F1 0,431, gabarits 97,5/97,5 % ; N1 classique reste défaut`
- **T1** `7d439c892 Programme I — vague 25 : A285 HTTP brut 21 requêtes (codes 200/400/403/404/414/501/505, 0×500), A286 BrokenPipe/ConnectionReset propres dans _send et handle_error (4 tests)`
- **T1** `f3a2f6fae Programme I — vague 25 : A282/A283 fuzz formats.rendre 150 corps ×6 (900 appels) + 2 bugs corrigés (surrogates UTF-8, caractères interdits XML)`
- **T1** `3e40d5cd9 Programme I — vague 22 : A272 charge TLS multi-rôles 120 requêtes 0×500, A273 sessions concurrence 16 sessions/40 événements + redémarrage`
- **T1** `0d60ae242 Programme I — vague 20 : A252 limites corps HTTP (6 tests), A254 propriétés 6 formats 360 cas (6 tests), A259 charge mixte 200 requêtes 0×500 (5 tests)`
- **T1** `0, Quadro RTX 5000, 1152 MiB, 16384 MiB, 11 %`
- **T1** `1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %`
- **T1** `dans des chunks de 8192 octets, 8 lots × 16 fenêtres. On peut demander n'importe quelle`
- **T1** `| **`propre512-8k.pt`** | **34 301 224** | **rope** | `data/corpus_propre/train.txt` (3,24 Mo) | **2,7856** | **le checkpoint de la porte** |`
- **T1** `| recette | 8 000 pas × 8 × 512, lr 3e-4, graine 1, init `work/n2j/base-wiki-45m.pt` |`
- **T1** `| val, exécution 1 | **2,7856** | 8 lots × 16 fenêtres, canal fourni |`
- **T1** `| permuté, graine 0, **même canal** | **1 636,1104** | contrôle négatif : la PPL monte de ×587 |`
- **T1** `d'entraînement (wiki français de 3,7 Go contre 3,24 Mo de prose propre), l'**architecture**`
- **T1** `- **Le mètre échantillonne** : 128 fenêtres de 1 025 octets ≈ 131 ko des 180 ko de la validation`
- **T1** `(≈ 73 %), tirées par Van der Corput, jamais à cheval sur deux chunks. La porte mesure la`
- **T1** `déjà à PPL 34, il ne monte qu'à 195 (×5,7) — il passe, mais la marge dépend du modèle.`
- **T1** `mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)`
- **T1** `5:> pourquoi.** Sur 3 prompts × 200 octets en **top-40 / T = 0,5** (graine 1 234) : le **142 M q28**`
- **T1** `24:> (architecture q28, graine 1 234), unigramme d'octets (4 Mo du corpus palier 1).`
- **T1** `67:| **q28 142 M** | 3/3 | **0,681** | **NON** : 1/3 boucle (` au rang` ×2) ; trigr. 3 | 3/3 GV, ciment **0,595** | **refusé** (1 règle) |`
- **T1** `| `work/n2d/`, `work/n2i/` | 633 Mo, 316 Mo | les premières bases et le corpus élargi |`
- **T1** `| N2.ac, production 1 Go | `work/n2ac/mix-60k.pt` | 02/11 13:23 | 130,89 | 34,30 M | 60 k × 128 | 3,3556 |`
- **T1** `| 200 000 pas | `work/n2ac/mix-200k.pt` | 02/11 19:33 | 130,89 | 34,30 M | 200 k × 128 | 2,9801 |`
- **T1** `| fenêtre 512 (61,4 Mo) | `work/n2ac/mix512-15k.pt` | 02/11 20:54 | 130,89 | 34,30 M | 15 k × 512 | 2,7312 |`
- **T1** `| fenêtre 1 024 (61,4 Mo) | `work/n2ac/mix1024-7.5k.pt` | 02/11 21:50 | 130,89 | 34,30 M | 7,5 k × 1 024 | 2,6579 |`
- **T1** `| production 1 024, 30 k | `work/n2ac/mix1024-30k.pt` | 03/11 02:45 | 130,89 | 34,30 M | 30 k × 1 024 | 2,4828 |`
- **T1** `| production 1 024, 60 k | `work/n2ac/mix1024-60k.pt` | 03/11 17:22 | 130,89 | 34,30 M | 60 k × 1 024 | 2,4038 |`
- **T1** `| **porte propre — val** | **`work/n2ac/propre512-8k.pt`** | **03/11 02:01** | **130,89** | **34,30 M** | **8 k × 512, init wiki** | **3,3639** |`
- **T1** `| porte — bras court | `work/n2ac/propre128-32k.pt` | 03/11 02:33 | 130,89 | 34,30 M | 32 k × 128, init wiki | 3,4500 |`
- **T1** `| capacité 11,47 M | `work/n2ac/propre-1147m-512z.pt` | 03/11 13:49 | 45,12 | 11,82 M | 8 k × 512, aléatoire | 3,3650 |`
- **T1** `| capacité 21,65 M | `work/n2ac/propre-2165m-512z.pt` | 03/11 14:10 | 82,62 | 21,65 M | 8 k × 512, aléatoire | 3,4394 |`
- **T1** `| capacité 34,30 M | `work/n2ac/propre-3430m-512z.pt` | 03/11 14:35 | 130,89 | 34,30 M | 8 k × 512, aléatoire | 3,4682 |`
- **T1** `| **le plus récent** | **`work/n2ac/rope2048-20k.pt`** | **04/11 21:09** | **130,89** | **34,30 M** | **20 k × 2 048, init 10 k** | **2,4953** |`
- **T1** `8 000 pas × 8 × 512, lr 3e-4, graine 1, perte finale 0,8525, **26 min** de GPU. Le plus récent`
- **T1** `(`rope2048-20k.pt`) est un modèle du **grand corpus** (`data/wiki_fr/propre/train.txt`, 186 Mo),`
- **T1** `(831 Mo, pas vs texte, mélange, 200 k), `r11`, `fenetre`, `fenetre-r1`, `r12-2048`,`
- **T1** `0, 12385 MiB, 16384 MiB, 100 %`
- **T1** `1, 2 MiB, 16384 MiB, 0 %`
- **T1** `OK non-fuite : langue brute (100 %), normalisation langue=0, surface encore fuitée`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : #!/bin/bash # toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait. # # POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS # (`--attn-window` en r

