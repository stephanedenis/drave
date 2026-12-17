# Session 7926e6ec — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `7926e6ec-3c31-4ab9-a1d5-21b51ecefd70` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:27 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 30 |
| Appels d'outils | 43 |
| Fichiers touchés | 3 |
| Commandes | 37 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : première mesure bornée d'un « plongement neuronal N2 » — représenter des faits/requêtes RSN dans l'espace du natif q28 et mesurer une tâche de retrieval, avec contrôles négatifs, pour ouvrir (ou réfuter) la piste N2 neuronale.  CONTRAINTES ABSOLUES : ne touche jamais … [3883 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4163 caractères tronqués]

*43 appels d'outils.* Actions notables :

- bash — List tools, checkpoints, corpus files
- bash — Read native_model.py part 1
- bash — Read n1_neural_rsn and generer_natif headers
- bash — Summarize gold and holdout corpora
- bash — Inspect jsonl test corpora
- bash — Check GPU status and checkpoint metadata
- bash — Search existing reports for N2 embedding references
- bash — Print gold statements and holdout phrases
- bash — Inspect rsn_interface and n1-neural report
- bash — Find how gold/holdout queries are used
- bash — Dump full gold.json structure
- bash — Dump full holdout.json structure
- bash — Read loading and eval code in n1_neural_rsn
- bash — Load config and parameter shapes of checkpoints
- … et 29 autres

**Synthèse produite :**

⏵ Résumé final de la mesure N2 et des livrables

Mission terminée en ~25 min, inférence seule sur `cuda:1` partagé, sans entraînement ni git. Aucun fichier interdit modifié.

**Verdict** : ⚠️ signal neuronal **faible mais réel, non exploitable en l'état** ; la piste N2 neuronale n'est ni validée ni réfutée. Le noyau symbolique reste à 100 % (gold 29/29, holdout 20/20, chaînes 3/3).

**Fichiers créés**
- `tools/n2_plongement.py` — sérialisation RSN, pooling dernier/moyenne de `forward()["thought"]` (B,S,896), TF-IDF baseline, top-1/top-5/MRR, hasard analytique, contrôle permuté, CLI `eval`.
- `tools/tests/test_n2_plongement.py` — **6/6 tests CPU sans torch** passent.
- `reports/rapport-n2-plongement.md` — fiche complète (dispositif, tableau 28 lignes, contrôles, limites, recommandation).
- `reports/n2-plongement.json` — résultats bruts + verdict/limites/recommandation, sha256.
- `work/n2-plongement/eval.log`.

**Chiffres clés** (`top-1 / MRR` ; q28 base → SFT gabarits/nat mix ; TF-IDF ; hasard ; permuté)

| tâche | n | meilleur neuronal | TF-IDF | hasard | permuté |
|---|---:|---|---|---|---|
| `gold_requete_rsn_fait` | 25 | **0,440 / 0,574** (gabarits, dernier) | 0,080 / 0,346 | 0,033 / 0,129 | ~0,028–0,046 / 0,127–0,141 |
| `gold_question_fait` | 21 | 0,095 / 0,206 (base, moyenne) | 0,000 / 0,309 | 0,031 / 0,124 | ~0,019–0,050 / 0,110–0,142 |
| `reel61_texte_rsn` | 61 | 0,377 / 0,494 (gabarits, moyenne) | **0,984 / 0,992** | 0,016 / 0,077 | ~0,009–0,020 / 0,073–0,081 |
| `naturel300_texte_rsn` | 300 | 0,180 / 0,274 (nat mix, moyenne) | **1,000 / 1,000** | 0,003 / 0,021 | ~0,002–0,004 / 0,020–0,022 |

- Le SFT améliore nettement le retrieval texte→RSN en pooling moyenne (`reel61` top-1 0,164→0,377 ; `naturel300` 0,080→0,180), mais reste très loin de la baseline lexicale.
- Seul `gold_requete_rsn_fait` dépasse TF-IDF, possiblement via un appariement lexical/positionnel de la sérialisation (`RSNQ|…` vs `RSN1|…`), pas nécessairement sémantique.
- Contrôles négatifs : hasard et 20 permutations restent dans le bruit (écarts ≤ 0,02).

**Limites principales** : petits effectifs (n=25/21/61), sérialisation non vue à l'entraînement, un seul pooling cosinus de `thought` (pas de probe ni `head_rsn`), checkpoints SFT chaînés, absence de détection du « pas de réponse ».

**Recommandation** : ne pas intégrer ; tester d'abord une probe ridge/MLP légère sur les états poolés (splits train existants, évaluation identique sur `reel61`/`naturel300`/gold/holdout), puis objecti
… [44 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-plongement.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List tools, checkpoints, corpus files
- **T1** Read native_model.py part 1
- **T1** Read n1_neural_rsn and generer_natif headers
- **T1** Summarize gold and holdout corpora
- **T1** Inspect jsonl test corpora
- **T1** Check GPU status and checkpoint metadata
- **T1** Search existing reports for N2 embedding references
- **T1** Print gold statements and holdout phrases
- **T1** Inspect rsn_interface and n1-neural report
- **T1** Find how gold/holdout queries are used
- **T1** Dump full gold.json structure
- **T1** Dump full holdout.json structure
- **T1** Read loading and eval code in n1_neural_rsn
- **T1** Load config and parameter shapes of checkpoints
- **T1** Inspect remaining queries and corpus stats
- **T1** Find N2 embedding references in docs
- **T1** Locate gold evaluation test scripts
- **T1** Find scripts reading gold.json
- **T1** Inspect modele_natif_3niveaux functions
- **T1** Read holdout test and N2/N3 classes
- **T1** Check duplicates, relevance, and GPU inference speed
- **T1** Check available Python packages
- **T1** Verify gold question/query relevance sets
- **T1** Read existing n1 neural tests
- **T1** Read results documentation format
- **T1** Inspect work dirs and n1 JSON format
- **T1** Check test entrypoint conventions
- **T1** Inspect natural corpus report and JSON
- **T1** Confirm three checkpoint files and metadata
- **T1** Create work output directory
- **T1** Run N2 embedding CPU tests
- **T1** Run tests then N2 retrieval evaluation on GPU
- **T1** Summarize full JSON results with controls
- **T1** Build markdown result table and check git status
- **T1** Add verdict, limits, recommendation to result JSON
- **T1** Validate tests, JSON, and deliverable files
- **T1** Set standard permissions on created files

## 4. Mesures et résultats marquants

- **T1** `0, Quadro RTX 5000, 5386 MiB, 16384 MiB, 99 %`
- **T1** `1, Quadro RTX 5000, 4309 MiB, 16384 MiB, 99 %`
- **T1** `synthétique de phrases simples : **100 % exact (1000/1000)** en aléatoire et **99,28 % exact`
- **T1** ``lr=1e-4`, 8 000 pas : **99,2 % (992/1000)** en aléatoire et **96,4 % (1342/1392)** en lexical. En`
- **T1** `bout en bout **N1 neural → N2 → N3**, **400/400 (100 %)** réponses exactes. En revanche, le`
- **T1** `**N3 neural direct** (question → réponse) plafonne à **~15 %**, contre **100 %** pour le N3 symbolique :`
- **T1** `| q28 | small | 4 000 | 1e-4 | 194/200 · 97,0 % | 191/200 · 95,5 % | 0,9946 / 0,9872 |`
- **T1** `| q28 | small | 8 000 | 1e-4 | 397/400 · 99,25 % (full) | 370/400 · 92,5 % (full) | 0,9964 / 0,9655 |`
- **T1** `| q28 | small | 4 000 | 2e-4 | 192/200 · 96,0 % | 175/200 · 87,5 % | 0,9817 / 0,9412 |`
- **T1** `| 34 M | small | 4 000 | 1e-4 | 393/400 · 98,25 % (full) | 383/400 · 95,75 % (full) | 0,9927 / 0,9822 |`
- **T1** `| q28 | grand | 8 000 | 1e-4 | **992/1000 · 99,2 %** (full) | **1342/1392 · 96,4 %** (full) | 0,9962 / 0,9845 |`
- **T1** `| q28 seed 2 | grand | 8 000 | 1e-4 | 400/400 · 100 % | 388/400 · 97,0 % | 1,0 / 0,9869 |`
- **T1** `| q28 | grand | 16 000 | 1e-4 | 399/400 · 99,75 % | 378/400 · 94,5 % | 0,9991 / 0,9686 |`
- **T1** `| q28 seed 2 | grand | 16 000 | 1e-4 | 399/400 · 99,75 % | 378/400 · 94,5 % | 0,9991 / 0,9686 |`
- **T1** `| q28 seed 3 | grand | 32 000 | 1e-4 | 994/1000 · 99,4 % | 884/1000 · 88,4 % (limite 1000) | 0,9978 / 0,9451 |`
- **T1** `| q28 | grand | 8 000 | 2e-4 | 389/400 · 97,25 % | 325/400 · 81,25 % | 0,9891 / 0,9082 |`
- **T1** `| **q28** | **grand** | **16 000** | **5e-5** | **1000/1000 · 100 %** (full) | **1382/1392 · 99,28 %** (full) | **1,0 / 0,9975** |`
- **T1** `| q28 seed 2 | grand | 16 000 | 5e-5 | 400/400 · 100 % | 397/400 · 99,25 % | 1,0 / 0,9974 |`
- **T1** `| 34 M | grand | 4 000 | 1e-4 | 987/1000 · 98,7 % (full) | 1291/1392 · 92,74 % (full) | 0,9953 / 0,9705 |`
- **T1** `| q28 | extra (5 gabarits) | 4 000 | 1e-4 | 496/500 · 99,2 % | 324/500 · 64,8 % | 0,9973 / 0,9013 |`
- **T1** `| q28 | extra (5 gabarits) | 8 000 | 1e-4 | 497/500 · 99,4 % | 351/500 · 70,2 % | 0,9973 / 0,8757 |`
- **T1** `| 34 M | extra (5 gabarits) | 4 000 | 1e-4 | 483/500 · 96,6 % | 396/500 · 79,2 % | 0,9880 / 0,9066 |`
- **T1** `- **Gabarit tenu** (`train_sans_est`, test `est_lieu` jamais vu, q28 4 000, small) : **167/200 · 83,5 %**`
- **T1** `exact, parse 100 %, F1 0,915 ; les erreurs sont des cibles classiques irrégulières (`La fée est au`
- **T1** `**bout en bout 250/250 (100 %)** ; le lexical du split extra (seed 11) reste bas (64,8–79,2 %) :`
- **T1** `dégradent le lexical (81,25 % et 88,4 %) ; le lexical complet (1392) est à 99,28 % (pas 100 %).`
- **T1** `| q28 small 4 000 | random 200 | 97,0 % | **100 %** | 100 % |`
- **T1** `| q28 small 8 000 | random 400 | 99,25 % | **99,25 %** | 100 % |`
- **T1** `| q28 small 8 000 | lexical 400 | 92,5 % | **95,75 %** | 100 % |`
- **T1** `| q28 grand 8 000 | random 400 | 100 % | **100 %** | 100 % |`
- **T1** `| **q28 grand lr 5e-5 16 000** | **random 400** | **100 %** | **100 %** | 100 % |`
- **T1** `bonne réponse même quand le N1 a une faute mineure (ex. 95,75 % de réponses pour 92,5 % de N1 exact).`
- **T1** `- un chiffre sans dispositif (« 73 % ») ;`
- **T1** `"corpus": "10 phrases gabarits × 4 (intr, intr_lieu, trans, est_lieu), RSN neutre du bloc de langue classique",`
- **T1** `"controles": "q28/34M sans SFT (parse 0/50), référence classique N3 (QA 100%)"`
- **T1** `(parse **95–99,6 %**) et progresse nettement avec les données, mais le **critère pré-enregistré`
- **T1** `réelles et **14,75 % exact (9/61)** avec le meilleur compromis (init gabarits + mélange : F1 0,4308,`
- **T1** `gabarits 97,5 / 97,5 %) ; **exact** littérature 5,2 %, réel61 9,84 % sur les golds réels seuls,`
- **T1** `contre un seuil de **50 % exact et F1 ≥ 0,5**. **Décision : le N1 classique reste le N1 par défaut ;`
- **T1** `- **Critère pré-enregistré** (message du matin) : exact réel **≥ 50 %**, parse **≥ 95 %**,`
- **T1** `| **contrôles** q28 sans SFT | 0/100 · 0 % · 0 % · 0 | 0/61 · 0 % · 0 % · 0 | — |`
- **T1** `| gabarits (avant) sur 61 réelles | — | 2/61 · 3,28 % · 85,25 % · 0,075 | 100 % / 99,3 % |`
- **T1** `| q28 nat_mix (base · 4 000 mix · 16k) | 4/300 · 1,33 % · 98,67 % · 0,160 | 3/61 · 4,92 % · 100 % · 0,261 | 96,5 % / 95,5 % |`
- **T1** `| q28 nat_continue (gab · 4 000 litt · 16k) | 4/300 · 1,33 % · 99,33 % · 0,172 | 1/61 · 1,64 % · 98,36 % · 0,228 | 12,5 % / 5,5 % |`
- **T1** `| q28 nat_grand_continue (gab · 16 000 litt · 24k) | 26/500 · 5,2 % · 99,6 % · **0,295** | 4/61 · 6,56 % · 100 % · **0,395** | 10,0 % / 6,0 % |`
- **T1** `| **q28 nat_grand_mix** (base · 16 000 mix · 16k) | 26/500 · 5,2 % · 99,6 % · 0,245 | 5/61 · 8,2 % · 100 % · **0,387** | **96,5 % / 98,5 %** |`
- **T1** `| q28 reel_only (base · 556 réels · 8k) | 0/300 · 0 % · 95,0 % · 0,053 | **6/61 · 9,84 %** · 96,72 % · 0,303 | 13,5 % / 10,0 % |`
- **T1** `| q28 reel_mix (base · 2 196 mix · 8k) | 1/300 · 0,33 % · 97,67 % · 0,115 | **6/61 · 9,84 %** · 98,36 % · 0,343 | 94,5 % / 92,0 % |`
- **T1** `| **q28 nat_grand_continue_mix** (gab · 16 000 mix · 16k) | 22/500 · 4,4 % · 99,2 % · 0,247 | **9/61 · 14,75 %** · 100 % · **0,431** | **97,5 % / 97,5 %** |`
- **T1** `| q28 nat_grand_mix_lr1e4 (base · 16 000 mix · 16k) | 26/500 · 5,2 % · 99,6 % · 0,252 | 6/61 · 9,84 % · 100 % · **0,4375** | 94,5 % / 94,5 % |`
- **T1** `**0,172 → 0,295**, F1 réel61 **0,228 → 0,395**, exact naturel 1,33 → 5,2 %, réel61 1,64 → 6,56 % :`
- **T1** `- **Oubli catastrophique** : sans mélange synthétique, les gabarits tombent à **10–13,5 %** ;`
- **T1** `avec mélange, ils restent à **96,5 % / 98,5 %** (mixte grand) ou 94,5 / 92 (réel mix).`
- **T1** `- **Domaine des golds réels** : l'exact sur les 61 réelles monte à **9,84 %** (6/61) mais la`

