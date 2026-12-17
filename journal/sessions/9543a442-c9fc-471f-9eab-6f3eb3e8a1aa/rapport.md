# Session 9543a442 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `9543a442-c9fc-471f-9eab-6f3eb3e8a1aa` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:47 |
| Durée | 0.5 h |
| Tours | 1 |
| Messages | 70 |
| Appels d'outils | 76 |
| Fichiers touchés | 3 |
| Commandes | 57 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~45 min : suite bornée du plongement N2 — entraîner une probe légère (ridge/MLP) sur les états poolés du natif q28 (et tester `head_rsn`/états) pour voir si le signal de retrieval RSN devient exploitable, avec évaluation identique et contrôles négatifs.  CONTRAINTES ABSOLUES : … [4451 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4731 caractères tronqués]

*76 appels d'outils.* Actions notables :

- read
- bash — Inspect data splits and gold structure
- bash — Check GPU status and existing files
- bash — Inspect corpus splits and gold/holdout details
- bash — Inspect previous report JSON and checkpoints
- bash — Print gold queries/questions/holdout
- bash — Check split sources to verify no document overlap
- bash — Find SFT data formats and any query pairs
- bash — Inspect natural train format and checkpoints
- bash — Inspect QA data construction and SFT formats
- bash — Inspect native model loader and prompt format
- bash — Inspect synthetic corpus and QA datasets
- bash — Check leakage overlap between splits and tests
- bash — Assess decontamination and question generation capacity
- … et 50 autres

**Synthèse produite :**

⏵ Mission terminée — livrables écrits et transmis au parent

**Fichiers créés**
- `tools/n2_plongement_probe.py`
- `tools/tests/test_n2_plongement_probe.py`
- `reports/rapport-n2-plongement-probe.md`
- `reports/n2-plongement-probe.json`
- `work/n2-plongement-probe/` (jeux, embeddings en cache, logs)

**Tableau comparatif** (meilleure config ; top-1 / top-5 / MRR ; contrôles top-1/MRR)

| tâche | TF-IDF | natif | **ridge** | **MLP** | permuté test | cibles permutées |
|---|---|---|---|---|---|---|
| `gold_requete_rsn_fait` | 0,080/0,600/0,346 | 0,440/0,680/0,574 | 0,400/0,760/0,571 | 0,400/0,880/0,607 | 0,034/0,126 | 0,040/0,113 |
| `gold_question_fait` | 0,000/0,857/0,309 | 0,143/0,286/0,231 | **0,571/0,952/0,724** | 0,381/0,905/0,607 | 0,041/0,137 | 0,019/0,097 |
| `holdout_question_fait` | 0,000/0,833/0,279 | 0,167/0,500/0,316 | **0,500/0,778/0,632** | 0,444/0,722/0,599 | 0,033/0,154 | 0,067/0,170 |
| `reel61_texte_rsn` | 0,984/1,000/0,992 | 0,377/0,607/0,494 | 0,738/0,934/0,825 | 0,508/0,803/0,634 | 0,016/0,075 | 0,026/0,087 |
| `naturel300_texte_rsn` | 1,000/1,000/1,000 | 0,180/0,380/0,274 | 0,590/0,730/0,659 | 0,493/0,663/0,577 | 0,004/0,021 | 0,006/0,022 |

**Verdict** : signal N2 linéairement accessible mais **non compétitif avec TF-IDF** sur texte→RSN ; **positif borné** sur question→fait en domaine synthétique ; pas de gain net top-1 sur requête RSN→fait vs natif dernier. `head_rsn` (120 d) est sous `thought` (896 d). Contrôles au bruit ; cosinus natif recalculé exact (24/24, écart 0,0).

**Tests** : `test_n2_plongement_probe.py` 5/5 (python3 et gpu-env torch), `test_n2_plongement.py` 6/6. Aucun fichier interdit modifié, aucun git add/commit/push.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-plongement-probe.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Inspect data splits and gold structure
- **T1** Check GPU status and existing files
- **T1** Inspect corpus splits and gold/holdout details
- **T1** Inspect previous report JSON and checkpoints
- **T1** Print gold queries/questions/holdout
- **T1** Check split sources to verify no document overlap
- **T1** Find SFT data formats and any query pairs
- **T1** Inspect natural train format and checkpoints
- **T1** Inspect QA data construction and SFT formats
- **T1** Inspect native model loader and prompt format
- **T1** Inspect synthetic corpus and QA datasets
- **T1** Check leakage overlap between splits and tests
- **T1** Assess decontamination and question generation capacity
- **T1** Check Python, torch, numpy environments
- **T1** Review previous eval log and verdict
- **T1** Locate N1Surface and holdout ingestion code
- **T1** Read holdout ingestion and N1Surface API
- **T1** Create probe work directory
- **T1** Test deriving holdout facts via N1Surface
- **T1** Inspect N1Surface encoder output format
- **T1** Derive holdout question→fact retrieval task
- **T1** Dry-run dataset construction and counts
- **T1** Extract pooled embeddings for all texts and checkpoints
- **T1** Run probe tests and existing N2 tests
- **T1** Re-run probe tests and existing N2 tests
- **T1** Re-run probe tests and existing N2 tests
- **T1** Check extraction progress
- **T1** Benchmark torch MLP training speed on CPU
- **T1** Check extraction progress
- **T1** Check time and extraction process status
- **T1** Wait briefly and check extraction progress
- **T1** Validate native cosine against previous report on q28_base
- **T1** Trim MLP epochs and permutation replicates
- **T1** Wait for extraction to finish next checkpoints
- **T1** Check extraction log and cached embeddings
- **T1** Run ridge probe evaluation preview
- **T1** Monitor ridge eval progress
- **T1** Wait and check ridge eval progress
- **T1** Print ridge evaluation results
- **T1** Inspect ridge controls and verification
- … et 17 autres

## 4. Mesures et résultats marquants

- **T1** `0, Quadro RTX 5000, 5387 MiB, 16384 MiB, 99 %`
- **T1** `1, Quadro RTX 5000, 5103 MiB, 16384 MiB, 100 %`
- **T1** `verdict: ⚠️ Signal neuronal faible mais réel, non exploitable en l'état : le plongement cosinus brut des états cachés q28 (sortie thought, pooling dernier/moyenne) dépasse le hasard et le contrôle per`
- **T1** `0, 13923 MiB, 100 %`
- **T1** `1, 5155 MiB, 100 %`
- **T1** `[still running after 60000ms; moved to background job bash-1589]`

## 5. Erreurs rencontrées

5 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 12, in <module> KeyError: 'role' [exit code: 1]
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", line 155, in <module>     main()     ~~~~^^   File "/home/
- **T1** : OK ridge fermé : exactitude, intercept, λ fort, grille, cible permutée OK scores/métriques : cosinus/euclidien, top-1/top-5/MRR, hasard, permuté OK contrôle permuté déterministe sur petite matrice [st
- **T1** : jeu 17 déc 2026 10:03:40 EST   q28_base: 9103 textes, 81.6 s   q28_gabarits_16k: 9103 textes, 79.1 s   q28_nat_mix_16k: 9103 textes, 79.1 s {  "textes": 9103,  "decontamination": {   "naturel_train": 
- **T1** : jeu 17 déc 2026 10:08:04 EST                         graine=a.graine, checkpoints=ckpts, taches_noms=a.tache)   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py", lin

