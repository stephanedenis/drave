# Session 2468e2d5 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `2468e2d5-6f62-431c-996f-09b0e1e24108` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:02 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 34 |
| Appels d'outils | 42 |
| Fichiers touchés | 3 |
| Commandes | 33 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : formaliser et étendre le résultat N4.9 « règles analogues » (déjà observé : q28 SFT sur règles analogues = 9/20 exact sur règles inédites crochets/trois_fois contre 0/20 avant) et tester la même idée pour N4.10 (split par règle tenue majuscules/minuscules).  CONTRAIN … [4441 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4721 caractères tronqués]

*42 appels d'outils.* Actions notables :

- bash — List key directories and files
- bash — Preview train and eval JSONL files
- bash — Read evaluation scripts
- bash — Read training chain and SFT script
- bash — Profile corpora counts and rules
- bash — Check GPU, tests, git status, jeu_consignes
- bash — Analyze structure of existing analogie corpus
- bash — Read existing N4.10 report and eval logs
- bash — Analyze source train corpus words and forms
- bash — Search RNG seed reproducing analogie corpus order
- bash — Search for existing analogie generator traces
- bash — Inspect ordering patterns in analogie corpus
- job_output
- bash — Locate references to analogie corpus
- … et 25 autres

**Synthèse produite :**

⏵ Livraison finale

Terminé. Aucun fichier interdit modifié, aucun git add/commit/push, aucun processus tué.

**Fichiers créés**
- `tools/generer_consignes_analogie.py` (pur, déterministe, `--sortie`, 9 règles × 49 mots × 2 casses = 882, exclut `crochets`/`trois_fois`)
- `tools/tests/test_consignes_analogie.py` (5 tests OK)
- `reports/rapport-n4-9-regles-analogues.md` et `reports/resultats-n4-regles-analogues.json`
- `work/n4-analogie/` : corpus régénéré, train40, corpus N4.10 A/B, modèles, JSON/logs d'éval, scripts et contrôles

**Régénération** : multiset `(q, r, regle)` identique aux 882 paires historiques ; ordre des lignes différent (mélange graine 0 vs ordre historique non retrouvé), écart documenté.

**Table 0-shot (préfixe · exact)**
| modèle | val40 | train40 | inédites | vues/tenus | tenues/tenus | vues/vus | tenues/vus |
|---|---:|---:|---:|---:|---:|---:|---:|
| base q28 | 0/40 | 0/40 | 0/20 | 0/20 | 0/20 | 0/98 | 0/98 |
| sft-termin | 35/40 | 40/40 | 0/20 | 19/20 | 16/20 | 98/98 | 98/98 |
| sft-regles23 | 20/40 | 27/40 | 0/20 | 20/20 | 0/20 | 98/98 | 0/98 |
| analogie400 | 35/40 | 40/40·39 | 10/20·7 | 20/20 | 15/20 | 97/98·95 | 95/98·94 |
| analogie800 | 35/40 | 40/40 | 10/20·9 | 20/20 | 15/20 | 98/98·97 | 96/98·96 |
| analogie1200 | 35/40 | 39/40·37 | 3/20·3 | 18/20 | 17/20 | 92/98·89 | 97/98 |
| analogie1600 | 33/40 | 40/40 | 10/20·6 | 19/20 | 14/20 | 98/98 | 98/98 |
| 34 M analogie800 | 33/40·31 | 40/40·39 | 9/20·3 | 19/20 | 14/20·12 | — | — |

`analogie800` 9/20 exact = **0/10 crochets + 9/10 trois_fois** (10/10 préfixe) : gain porté par la famille « Écris N fois ». Croisement `eval_consignes.py` identique (35/40, 40/40, 10/20 préf · 9/20 exact). Contrôles : base 0 partout, faux attendu mot permuté 0/3164, faux attendu aléatoire 3/3164 (collisions de recopie).

**Test N4.10 (2 runs, 800 pas lr1e-4 terminateur, 1176 paires, sans « majuscules/minuscules »)**
- Variante A (« Écris en capitales » / « Écris en bas de casse ») : **0/20** tenues/mots tenus, **0/98** tenues/mots vus, vues/mots tenus 18/20, recopie entrée 17/20.
- Variante B (« Mets en capitales » / « Mets en bas de casse ») : **0/20**, **0/98**, 18/20, recopie 14/20.
- **Négatif net** : l'analogie de casse ne débloque pas les tournures exactes tenues (vs sft-regles23 0/20, sft-termin 16/20 règle vue).

**Limites** : 9/20 agrège deux règles très inégales ; petits jeux (20), une graine/lr, instabilité (analogie1200 à 3/20) ; ordre du corpus régénéré différent ; N4.10 seulement 2 var
… [87 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_analogie.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_analogie.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-9-regles-analogues.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List key directories and files
- **T1** Preview train and eval JSONL files
- **T1** Read evaluation scripts
- **T1** Read training chain and SFT script
- **T1** Profile corpora counts and rules
- **T1** Check GPU, tests, git status, jeu_consignes
- **T1** Analyze structure of existing analogie corpus
- **T1** Read existing N4.10 report and eval logs
- **T1** Analyze source train corpus words and forms
- **T1** Search RNG seed reproducing analogie corpus order
- **T1** Search for existing analogie generator traces
- **T1** Inspect ordering patterns in analogie corpus
- **T1** Locate references to analogie corpus
- **T1** Test more base order variants and seeds
- **T1** Check corpus word overlap and existing report schema
- **T1** Run generator tests and compare with reference corpus
- **T1** Evaluate all seven models on seven game sets
- **T1** Generate two N4.10 analogy training corpora
- **T1** Train and evaluate N4.10 analogy runs A and B
- **T1** Inspect 34M setup and N4.10 failure details
- **T1** Train and evaluate 34M control on analogie corpus
- **T1** Inspect N4.9 inedites details per model
- **T1** Inspect N4.10 tenues failures across models
- **T1** Compute permuted-expected controls and check 34M job
- **T1** Refine negative control to guaranteed-distinct wrong answers
- **T1** Debug high wrong-expected control counts
- **T1** Recompute controls with permuted-word expected answers
- **T1** Cross-check eval_consignes on analogie800 model
- **T1** Inspect 34M failures and N4.10 copy rates
- **T1** Extract final results table and controls summary
- **T1** Assemble structured results JSON
- **T1** Fix assembly bug and generate results JSON
- **T1** Run final tests and validate deliverables

## 4. Mesures et résultats marquants

- **T1** `0, Quadro RTX 5000, 6279 MiB, 16384 MiB, 99 %`
- **T1** `1, Quadro RTX 5000, 2 MiB, 16384 MiB, 23 %`
- **T1** `> le **142 M q28** est **exact 20/20** sur les règles vues × 10 mots tenus et **98/98** sur les`
- **T1** `> règles vues × 49 mots vus, mais **0/20** (mots tenus) et **0/98** (mots vus) sur les **2 règles`
- **T1** `> 50 mots × 10) ; `tools/sft_natif.py --terminateur` ; 4 jeux d'évaluation`
- **T1** `> **Contrôles négatifs** : base q28 avant SFT (0 partout) ; règles vues exactes à 100 % (le`
- **T1** `| train | `work/n4-sft-142m/consignes_train_regles23.jsonl` — 1 000 paires, 2 règles vues × 50 mots × 10 |`
- **T1** `| jeux d'évaluation | `tenues_mots_tenus` 20 (10 mots × 2 règles) · `vues_mots_tenus` 20 · `tenues_mots_vus` 98 (49 mots × 2) · `vues_mots_vus` 98 |`
- **T1** `Il a appris les **deux règles vues** (recopier, doubler) à 100 % sur mots vus et tenus, mais`
- **T1** `l'explication est maintenant contrôlée : les règles vues sont exactes à 100 %.`
- **T1** `[still running after 60000ms; moved to background job bash-1184]`
- **T1** `[still running after 60000ms; moved to background job bash-1192]`
- **T1** `"train": "work/n4-sft-142m/consignes_train_regles23.jsonl — 1000 paires, 2 règles vues (Répète, Écris deux fois) × 50 mots × 10",`
- **T1** `"tenues_mots_tenus": "20 paires = 10 mots tenus × 2 règles tenues",`
- **T1** `"vues_mots_tenus": "20 paires = 10 mots tenus × 2 règles vues",`
- **T1** `"tenues_mots_vus": "98 paires = 49 mots vus × 2 règles tenues",`
- **T1** `"vues_mots_vus": "98 paires = 49 mots vus × 2 règles vues"`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-analogie/assembler_resultats.py", line 41, in <module>     "base_q28_zero": all(v["exact_ree

