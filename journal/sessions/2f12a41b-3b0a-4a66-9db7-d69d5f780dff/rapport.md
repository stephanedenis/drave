# Session 2f12a41b — Continue the task

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `2f12a41b-3b0a-4a66-9db7-d69d5f780dff` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 09:44 |
| Durée | 1.0 h |
| Tours | 2 |
| Messages | 172 |
| Appels d'outils | 233 |
| Fichiers touchés | 7 |
| Commandes | 207 |
| Sous-agents | 0 |
| Commits | 3 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — continue

**Tour 2** — continue

## 2. Déroulé, étape par étape

### Tour 1 — continue

*170 appels d'outils.* Actions notables :

- get_goal
- bash — Inspect repo status and recent commits
- read
- bash — Check time and recent work files
- bash — List parallel-books corpus and data directories
- bash — Find chrF and Gutenberg related tools/reports
- bash — List corpus files and metadata JSON
- bash — Check chrF implementation availability
- job_kill
- bash — Summarize corpus metadata per work/language
- bash — Find existing corpus tooling and tests
- bash — Inspect works metadata and newer reports
- bash — List recent reports and Panini verified corpus
- bash — Inspect livres-traductions metadata JSON
- … et 144 autres

**Synthèse produite :**

⏵ T0 livré, validé et commité — banc Gutenberg au paragraphe figé

**Commit** : `dbed8db06` — `T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 exploratoire, Dracula FR bloquée) ; 1 248 fiches / 1 725 JSON`.

**Ce qui est acquis**
- **Inventaire** : 17 œuvres / 39 fichiers / 4 langues (`en, fr, de, es`) ; **16 paires** (12 en→fr, 1 en→es, 3 en→de) + **1 paire bloquée** (Dracula en→fr, `dracula_fr.txt` est un autre texte anglais) ; versions manquantes/partielles nommées (Monte-Cristo FR tome I 31/117, Crime ES 40 vs EN 41, préface Roméo, appareil Bovary, Vingt mille lieues EN abrégé, bel-ami partiel écarté).
- **Alignement** : Gale-Church au paragraphe + n-grammes de caractères rares (3–4, df ≤ 30, λ = 20, sans modèle ni réseau) ; **26 321 paires 1:1** ; validation sur n-grammes tenus à l'écart + nombres + mélange ; échantillon 32 paires : **31/32 exactes**.
- **Splits** : par chapitre/bloc, graine 20261221 : **17 886 train / 2 711 val / 5 724 test** ; **10 doublons exacts + 1 quasi-doublon retirés du train**, **fuite exacte résiduelle 0**.
- **Plancher chrF copie source** (test) : **macro banc V1 23,01** (15 paires ; 19,49–28,00), micro 23,61, inverse 23,66, **référence décalée 14,69**, sortie vide 0. `pride_prejudice_en-de` est **exploratoire** (traduction allemande libre de 1830, alignement instable), hors macro.
- **Rejeu** : deux exécutions complètes → même sha256 canonique `df656ad1…` ; **17 tests** passent.
- **Portes** : `etat`, `sessions`, `tableaux`, `bloc-tableaux` vertes ; revue de documentation, journal, en-cours, schémas, budgets : verts.

**Fichiers livrés** : `tools/traduction_rsn_commun.py`, `tools/traduction_rsn_t0.py`, `tools/tests/test_traduction_rsn_t0.py`, `reports/rapport-traduction-rsn-t0.md`, `reports/traduction-rsn-t0.json` ; mises à jour roadmap T, roadmap maître, R53, `en-cours`, journal et plan de session.

**Prochaine action** : **T1** — pré-enregistrer puis mesurer la baseline RSN/interlingua sur le banc T0 (en→fr puis fr→en), avec contrôles surface source, langue cible permutée, paragraphes mélangés et sortie vide.

### Tour 2 — continue

*63 appels d'outils.* Actions notables :

- bash — Check state and list RSN/interlingua tools
- bash — Read RSN format and semantic protocol docs
- bash — Read R52 and list interlingua/RSN reports
- bash — List interlingua/RSN tools and functions
- bash — Read RSN atomes analysis tool
- bash — Read interlingua decoder and synthesis reports
- bash — Read RSN analyzer and restitution module
- bash — Read decomposition and V14 French modules
- bash — Inspect interlingua and formats APIs
- bash — Search translation/realization functions in tools
- bash — Read word decoder and RSN comparable reports
- bash — Read interlingua projection and actions
- bash — Read real interlingua corpus construction
- bash — Read interlingua formats rendering
- … et 47 autres

**Synthèse produite :**

⏵ T1 livré, mesuré, validé et commité — baseline RSN/interlingua négative

**Commit** : `ee25e87eb` — `T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en langue cible (langue permutée 0/30), allemand 1,61 préd./par et 31,45 % de sorties RSN vides ; 1 249 fiches / 1 726 JSON`.

**Ce qui est acquis**
- **Pré-enregistrement** : `T1-RSN-PREREG-V1` (`work/traduction-rsn/t1/prereg-t1.md`, SHA-256 `ca2bd25e…`, écrit à 10 h 30, 5 min avant les sorties) ; banc T0 figé, **split test seul**, 16 paires × 2 sens (15 `banc_v1` + 1 exploratoire), **11 448 exécutions**, aucun entraînement ni réseau.
- **Pipeline existant** : surface → RSN (`n1_surface.encoder`/`corps_canonique`/`decoder`) → pivot interlingua (`creer_objet`/`projeter_rsn`/`deprojet_rsn`) → surface (`formats.rendre console-texte`).
- **Résultat négatif** : macro V1 **plancher 23,33 · RSN 15,42 · RSN+interlingua 15,87** (**delta −7,46**), **0/30 directions positives** ; micro 23,80 / 16,38 / 16,84 ; Pride exploratoire 20,82 → 8,00.
- **Contrôles** : surface source = plancher ; sortie vide = 0 ; référence décalée = **11,27** (28/30 directions inférieures ; les 2 exceptions `de→en` sont au bruit) ; **langue cible permutée = 0/30 changement** (aucune réalisation en langue cible) ; **interlingua fidèle 11 180/11 180**, format OK 11 180/11 180, 0 refus RSN.
- **Diagnostic langues source** (prédications/paragraphe, sorties RSN vides) : en 8,97 / 3,79 % · fr 14,80 / 1,12 % · es 4,04 / 20,40 % · de **1,61 / 31,45 %**.
- **Validation** : 25 tests verts (T0 + T1) ; `porte-interlingua` (128 tests, 48 s) et `porte-rsn` (12 cas, 17 s) vertes ; `porte-etat`, `porte-sessions`, `porte-tableaux`, `porte-bloc-tableaux` vertes ; revue de documentation, journal, en-cours et budgets verts au moment du commit.

**Fichiers livrés** : `tools/traduction_rsn_t1.py`, `tools/tests/test_traduction_rsn_t1.py`, `reports/rapport-traduction-rsn-t1.md`, `reports/traduction-rsn-t1.json` ; mises à jour roadmap T, roadmap maître, R53, `en-cours` (1 868 mots, session fr-RSN parallèle `3e90c861` ajoutée), journal et plan de session.

**Prochaine action** : **T2 — modules langue** (analyse + réalisation RSN→surface) pour en/fr puis de/es, spécification d'implantation dans `docs/implantation/`, couverture lexicale et parité Python/Rust, en priorité sur l'allemand et l'espagnol.

*Note : la session parallèle `3e90c86
… [164 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_commun.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t0.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_traduction_rsn_t0.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-traduction-rsn-t0.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_traduction_rsn_t1.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-traduction-rsn-t1.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Inspect repo status and recent commits
- **T1** Check time and recent work files
- **T1** List parallel-books corpus and data directories
- **T1** Find chrF and Gutenberg related tools/reports
- **T1** List corpus files and metadata JSON
- **T1** Check chrF implementation availability
- **T1** Summarize corpus metadata per work/language
- **T1** Find existing corpus tooling and tests
- **T1** Inspect works metadata and newer reports
- **T1** List recent reports and Panini verified corpus
- **T1** Inspect livres-traductions metadata JSON
- **T1** List corpus file sizes and work directory
- **T1** Inspect alignment tools and translation index
- **T1** Sample text structure across corpus files
- **T1** Inspect Panini verified corpus files and metadata
- **T1** Detect chapter headings and blank-line paragraphs
- **T1** Inspect Panini verified files structure
- **T1** List short lines to find chapter headings
- **T1** Print first lines of French Wikisource files
- **T1** Inspect wikisource source and line whitespace patterns
- **T1** List wikisource text files
- **T1** Check whether French Wikisource lines end mid-sentence
- **T1** Check raw Wikisource germinal formatting
- **T1** Read wikisource extraction logic
- **T1** Compare raw wikisource and corpus French file
- **T1** Inspect raw wikisource newline structure
- **T1** Check line lengths stats in translations metadata
- **T1** Read wikisource collector script
- **T1** Search French/Spanish heading patterns
- **T1** Inspect suspected heading regions in FR/ES files
- **T1** Check local models and Python packages
- **T1** Check EN chapter heading availability
- **T1** Locate reference chrF implementation
- **T1** Inspect semantic protocol chrF code
- **T1** Read centralized chrF implementation
- **T1** Check existing translation/alignment reports
- **T1** Inspect existing Verne sentence alignment JSON
- **T1** Read aligneur_litteraire alignment code
- **T1** Check Project Gutenberg markers in all files
- **T1** Inspect cut metadata for corpus files
- … et 167 autres

## 4. Mesures et résultats marquants

- **T1** `41c741d9c BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, 0 code cible, resumer 0/6) ;`
- **T1** `0113cfb9f PASSE 115 + FIX INTERLINGUA/N3-COURT — 115 portes : 111 vertes, 2 tolérées (indice 876 s, melange 108 s), 2 transitoires corrigées et rejouées vertes : interlingua (filtre blocs de code mark`
- **T1** `d45925fea R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer contenu 0/6 →`
- **T1** `2bb3199a9 N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k rétabli) ; crit`
- **T1** `corpus_propre_large_3mo`
- **T1** `[still running after 60000ms; moved to background job bash-6]`
- **T1** `"""IC à 95 % de la moyenne, par rééchantillonnage des ARTICLES ✓ (n=6 : l'IC est large, il faut le voir ✓✓)."""`
- **T1** `- un chiffre sans dispositif (« 73 % ») ;`
- **T1** `[still running after 60000ms; moved to background job bash-94]`
- **T1** `[still running after 60000ms; moved to background job bash-99]`
- **T1** `[still running after 60000ms; moved to background job bash-106]`
- **T1** `.................                                                        [100%]`
- **T1** `| **A — le moteur** | bus, DRVM/DRVF, trace/rejeu, ordonnanceur opt-in, A1–A8 mesurés ; P0 DRVM/bloc fonctionnel + `Bloc`/garde + **profils `matriciel` et `natif` Rust** + **porte shell P1–P6** + **in`
- **T1** `| **N — le natif** | DRVM N0, `drave-n0` 11,47 M, N3 couvert, N1 classique défaut, **N1 neural 20× 16/61 F1 0,5225**, N6.6f preuve 42/42, N6.7 clos, N4 règles couvertes | **N1** second seed/16k ; **N2`
- **T1** `| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R1.2-1024 2,6256 ; R4.1–R4.3 ; R21/R22/R31 prototypes synthétiques ; R31 diagnostic fait | **R31** éval `max_octets` 112/variante gelée, ≥ 80 %/contrôles ;`
- **T1** `3. **A5.4 — reporté (décision humaine 19/12)** : acquis horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2, P2-lite/M2/M2b ; **ne pas attendre le lien 40G** (NIC/AOC/optique, intervention matériell`
- **T1** `4. **Qualité N/R** : N1 20× **8k 2 graines** (16/61 F1 0,5225 ; 14/61 F1 0,5165) ; **16k 2 graines : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61, F1 0,548), nature 48/45, externe 51/53, ga`
- **T1** `| 00:32 | `2bb3199a9` | N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k r`
- **T1** `| 00:56 | `d45925fea` | R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer`
- **T1** `| 04:06 | `0113cfb9f` | PASSE 115 + FIX INTERLINGUA/N3-COURT — 115 portes : 111 vertes, 2 tolérées (indice 876 s, melange 108 s), 2 transitoires corrigées et rejouées vertes : interlingua (filtre bloc`
- **T1** `| 06:19 | `41c741d9c` | BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, 0 code cible, `
- **T1** ``19 %` · `50 %` · `0,5394` · `0,4757``
- **T1** `echantillon {'fichier': 'work/traduction-rsn/echantillon.md', 'regle': '2 paires par paire à 30 % et 70 % du bench', 'sha256': 'e1df23fdb1b43b9a0282bf43d95a0cba9dfb837466ac9fe6a716f3899a3b28a5'}`
- **T1** `reports/README.md:116:- **19/12** [`DRVM`](rapport-bloc-fonctionnel-drvm.md), [`moteur`](rapport-bloc-fonctionnel-moteur.md), [`P1`](rapport-ring-p1-sim.md), [`A6.2`](rapport-a6.2-politique-quantifiee`
- **T1** `- **19/12** [`DRVM`](rapport-bloc-fonctionnel-drvm.md), [`moteur`](rapport-bloc-fonctionnel-moteur.md), [`P1`](rapport-ring-p1-sim.md), [`A6.2`](rapport-a6.2-politique-quantifiee.md), [`R31`](rapport-`
- **T1** `109:- **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) ; N1 [`rapport-n1-neura`
- **T1** `116:- **19/12** [`DRVM`](rapport-bloc-fonctionnel-drvm.md), [`moteur`](rapport-bloc-fonctionnel-moteur.md), [`P1`](rapport-ring-p1-sim.md), [`A6.2`](rapport-a6.2-politique-quantifiee.md), [`R31`](rapp`
- **T1** `> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,`
- **T1** `| [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** — **7 dhātu** dans `z` (R² +0,239, p 0,001, L30) ; table 14→7 bat 400 hasards dès L12 ; 14 atomes partiels |`
- **T1** `| [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — séparation des concurrents : adjacents **100 %**, absents **94,4 %**, séparés **4,4 %** ; filtre d'entités classique **88,3 %** à **118 jeto`
- **T1** `| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — format RSN v0 : 12/12 refus, 8/8 documents, encodeur 0,036 ms |`
- **T1** `| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — lexique élargi : 22 999 mots, couverture 90,4 % (vs 57,4 %), corr. 0,346 (vs 0,209), MRR 2,3× hasard, p 0,010 ; ridge MRR 0`
- **T1** `| [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md) | **N6.6** — banc trois colonnes : N 2,40 ; F τ 0,01/couv. 90,4 % ; M sac 8/8, preuve 42/42 |`
- **T1** `| [`rapport-a83e-lot.md`](rapport-a83e-lot.md) | **A8.3e** — lot aligné jeton : 61,9920 (Q8_0), 47,3769 (Q4_0), écart 0,00 % |`
- **T1** `| [`rapport-n1-surface.md`](rapport-n1-surface.md) | **N1** — surface réelle : 64 phrases, déterminisme 64/64, décodeur 61/64, **miroir 28/64** (négatif), invariance 5/11, rôles permutés 0/61 ; fuite `
- **T1** `| [`rapport-n1-neural.md`](rapport-n1-neural.md) | **N** — **N1 neural q28** : surface → `RSN1` 100 % aléatoire (1000/1000) / 99,28 % lexical (1382/1392) à lr 5e-5 16k ; 8k 99,2 / 96,4 % ; 5ᵉ gabarit `
- **T1** `| [`rapport-n1-neural-naturel.md`](rapport-n1-neural-naturel.md) | **N** — **N1 neural sur texte naturel** : F1 faits **0,295** (littérature 500) / **0,395** (61 réelles), exact 5,2–9,8 %, parse 95–99`
- **T1** `87-- **A5.4 — horloge 40G** : `clk_txmac`/`clk_rxmac` étaient à 125 MHz au lieu de ≥ 312,5 MHz ; PLL 312,5 MHz → 4/4 loopback PMA `0xA5A503E3`, 3 liens DAC carte↔carte `0xA5A503E3`, NIC 0/2 (`Disabled`
- **T1** `| dernière passe complète | **21/12 04 h 10 → 06 h 16** : 115 portes, 112 vertes, 2 tolérées (`indice`, `melange`), 1 transitoire (`n3-court`, CV 25 %) corrigée/rejouée verte → 113/2 effectif | `work/`
- **T1** `| **N — le natif** | DRVM, N3, N6.6f, N6.7 clos, N4 règles couvertes ; N1 20× **8k 2 graines (16/61, 14/61) + 16k 2 graines (19/61 F1 0,5358 ; 18/61 F1 0,560 ; nature 48/45 ; externe 51/53 ; gabarits `
- **T1** `| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R21/R22/R31 prototypes ; R4.1–R4.3 ; R31 ablation neg seule 2 graines : 8/24, 72/72, 0 code ; 112 o format 6/6 contenu 0/6 ; **+57 docs : 9/24+9/24, 0 code`
- **T1** `- **N1/N2** : N1 16k **répliqué 2 graines** : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61, F1 0,548), externe 51/53, nature 48/45, gabarits ≥95 % — **24k lr1e-5 plateau (16/61) ; 24k lr5e-`
- **T1** `| `2de6ff1a` | 2026-12-18 13:14 | 0.3 Mo | 68 Ko | 1 | 30 | 56 | 0 | 0 |`
- **T1** `| `2e9f70b3` | 2026-12-17 16:53 | 0.2 Mo | 34 Ko | 1 | 22 | 17 | 0 | 0 |`
- **T1** `| `2f085528` | 2026-12-18 11:52 | 0.2 Mo | 45 Ko | 1 | 29 | 32 | 0 | 0 |`
- **T1** `+| `2f12a41b` | 2026-12-21 09:44 | 1.2 Mo | 194 Ko | 1 | 94 | 136 | 0 | 0 |`
- **T1** `| `2f51f17f` | 2026-10-22 08:14 | 0.1 Mo | 26 Ko | 1 | 18 | 17 | 0 | 0 |`
- **T1** `| `2f5b6e04` | 2026-12-16 14:53 | 0.2 Mo | 37 Ko | 1 | 21 | 19 | 0 | 0 |`
- **T1** `| `2f94ef9f` | 2026-12-17 17:49 | 0.3 Mo | 49 Ko | 1 | 29 | 31 | 0 | 0 |`
- **T1** `| `3eff10a6` | 2026-12-18 23:35 | 0.3 Mo | 52 Ko | 1 | 31 | 38 | 0 | 0 |`
- **T1** `| `3f8f2bb8` | 2026-11-05 14:22 | 1.0 Mo | 142 Ko | 1 | 98 | 108 | 0 | 0 |`
- **T1** `| `3fb87dc7` | 2026-11-05 23:24 | 1.0 Mo | 131 Ko | 1 | 92 | 99 | 1 | 0 |`
- **T1** `-| `40e0ebff` | 2026-12-18 09:23 | 15.7 Mo | 3592 Ko | 27 | 2067 | 2778 | 35 | 12 |`
- **T1** `+| `40e0ebff` | 2026-12-18 09:23 | 15.7 Mo | 3597 Ko | 27 | 2068 | 2778 | 35 | 12 |`
- **T1** `| `412fbc00` | 2026-12-18 11:13 | 0.2 Mo | 26 Ko | 1 | 11 | 11 | 0 | 0 |`
- **T1** `| `42059fde` | 2026-09-30 12:20 | 1.0 Mo | 158 Ko | 1 | 112 | 157 | 1 | 0 |`
- **T1** `| `4236535e` | 2026-11-25 22:16 | 0.1 Mo | 47 Ko | 1 | 17 | 25 | 0 | 0 |`
- **T1** `| `a0fc05da` | 2026-12-18 11:52 | 0.2 Mo | 58 Ko | 1 | 33 | 39 | 0 | 0 |`
- **T1** `| `a117a3c1` | 2026-10-27 10:30 | 0.7 Mo | 106 Ko | 1 | 76 | 83 | 0 | 0 |`
- **T1** `| `a1627dff` | 2026-12-18 12:11 | 0.3 Mo | 60 Ko | 1 | 38 | 47 | 0 | 0 |`
- **T1** `-| `a1801d4d` | 2026-12-19 12:13 | 9.1 Mo | 1805 Ko | 4 | 1096 | 1379 | 11 | 6 |`
- **T1** `+| `a1801d4d` | 2026-12-19 12:13 | 9.4 Mo | 1881 Ko | 5 | 1146 | 1426 | 11 | 6 |`
- **T1** `| `a3de771a` | 2026-12-16 15:33 | 0.1 Mo | 23 Ko | 1 | 13 | 9 | 0 | 0 |`
- **T1** `| `a4277668` | 2026-10-08 09:18 | 0.2 Mo | 68 Ko | 1 | 24 | 54 | 0 | 0 |`
- **T1** `| `a4eaa4c8` | 2026-10-08 09:18 | 0.3 Mo | 60 Ko | 1 | 28 | 38 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 12:05 | 0.7 Mo | 153 Ko | 1 | 115 | 136 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 23:16 | 0.5 Mo | 129 Ko | 1 | 103 | 121 | 0 | 0 |`
- **T1** `-Total : 574.0 Mo de traces brutes.`
- **T1** `+Total : 575.7 Mo de traces brutes.`
- **T1** `> `indice` (875 s) et `melange` (107 s) tolérées ; `n3-court` transitoire (CV 16 % de gigue de`
- **T1** `> lancement) corrigée par seuil CV 25 % et rejouée verte 2× (0,69×) → **113 vertes / 2 tolérées`
- **T1** ``indice` (875 s) et `melange` (107 s) tolérées ; `n3-court` (CV 16 % → seuil 25 %, rejouée`
- **T1** `markdown + test torch encodeur_reel n=90) et `n3-court` (CV 4–5 % au rejeu) corrigées`
- **T1** `# 1 951 octets à 97,7 % d'activité, 1 096 à 50 % — mesuré). Un contrôle au démarrage ne`
- **T1** `[still running after 60000ms; moved to background job bash-147]`
- **T2** `- Le coût des blocs est négligeable (0,1–0,2 ms par bloc sur 12–77 jetons) ; le coût du moteur`
- **T2** `pour octet à `identite,flou` seul et au codec ; coût moyen **4,38 ms** par bloc`
- **T2** `**5,24 ms** contre **87,33 ms** côté Python ([fiche](../../reports/rapport-rsn-preuve-rust.md)).`
- **T2** `écart relatif réel (4,40 %) mais **transitoire** : à 1 000 pas, le contrôle repasse, et à 30 langues l'effet se`
- **T2** `- **batch 16, seq 384** : le GPU est à ~95 %, la mémoire à ~15 Go par carte ; le CPU ne fait qu'un fil par`
- **T2** `one-hot déterministe, codec classique pour la surface. Le codec lit **100 %** des coups B5/B7 ; le parseur`
- **T2** `natif typé **surapprend** (48,3 % train / 0 % validation). Fond : [`semantique-universaux.md`](semantique-universaux.md) ;`
- **T2** `L'ancien rapport T-3 donnait exact 0/180, char 11,15 % (même ordre ; écart léger GPU/seed).`
- **T2** `**recopier** le contenu via pointeur ; le symbolique reste 100 % fidèle et ~27× plus rapide`
- **T2** `référence fidèle 100 %.`
- **T2** `| **C3 corpus/gold** | [`corpus_interlingua.py`](../tools/interactions/corpus_interlingua.py) | 60 docs × 6 formats × 3 seeds = **1 080 surfaces**, 5 folds disjoints, fuite=0 ; chutes négatives 1,0 / `
- **T2** `| **C5 Panini hub** | [`panini_hub.py`](../tools/interactions/panini_hub.py) | index 3 303 o reconstruit/vérifié, 6 requêtes [4,2,1,1,2,0], 24 projections 100 % fidèles, export 4 046→4 233 o (**non co`
- **T2** `- **C5c Panini hub** : **FUSE réel** (montage 102,1 ms, 4/4 objets, 18 fichiers/4 142 o, fidélité`
- **T2** `100 %, démontage rc=0 sans résidu, refus nommé `FUSE_INDISPONIBLE`) ; **persistance verrouillée**`
- **T2** `processus × 3 annotations → 6/6 sans perte) ; tests 9 (0,58 s).`
- **T2** `fit moyen 115 ms, mesure 3 seeds 33,7 s ; contrôles négatifs tous vrais.`
- **T2** `(46 Mo, 11,8 M params, 6 blocs, d_model 224, bytes) chargé en torch CUDA ; **parité torch/numpy`
- **T2** `(6 formats), CUDA, 15 époques, 56 s ; **exact test 0/180 = 0,0** (char accuracy 11,15 %,`
- **T2** `similarité 19,46 %) contre **symbolique `formats.rendre` 180/180 = 1,0 en 8,6 ms** → négatif`
- **T2** `surfaces permutées char 3,21 %, cible aléatoire 0,51 %, refus nommés.`
- **T2** ``work/n2h/base-propre.drvm` (47,3 Mo, 6 blocs, 8 experts, top-2) + `data/corpus_en_val.txt``
- **T2** `"""MRR vectorisé par blocs : la version O(n²) avec 2 000 tests × 100 permutations`
- **T2** `| **la couverture** (phrases avec ≥ 1 prédication) | **19/20 = 95,0 %** | une phrase sans syntagme n'en a pas |`
- **T2** `- **20 phrases** n'est pas un banc : la couverture 95 % est un **démarrage**, pas une preuve. Le`
- **T2** `2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples`
- **T2** `4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),`
- **T2** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T2** `le rapport de normes va de ×6 à ×100 selon la couche ; avec, il tombe entre`
- **T2** `| **M5** contexte | `source`, ordre 1, split 80/20 par partie, 160 parties test | **18,70 %** (majoritaire 6,49 %) ; surprise **2,423** vs **3,539** |`
- **T2** `| **M5** sans contexte | même split | **12,60 %** ; surprise **3,112** |`
- **T2** `| **M6** | conjonction 88 essais | **94,32 %** (base 75 %) |`
- **T2** `| **M6** | tâche sens/langue 792 essais | **94,95 %** (base 50 %), commutation 0 |`
- **T2** `| **M8** | prototypes sur les 528 épisodes (non tenus à l'écart) | champs **96,14 %**, exact **57,95 %**, 7 prototypes |`
- **T2** `| **M9** | M1 sans contexte | **70,83 %** |`
- **T2** `- **M8** est mesuré **sur les épisodes stockés** : 57,95 % d'exact ne dit rien de la généralisation ;`
- **T2** `> verdict au `sha256` du document. **18/18 contrôles**. Coût moyen du bloc : **4,38 ms**.`
- **T2** `séparé `tools/bloc_preuve.py` (42/42, 36/36, 4,27 ms). Il fallait **brancher le bloc `preuve``
- **T2** `| coût moyen du bloc `preuve` dans le moteur (42 entrées) | **4,384 ms** (juge seul : 3,902 ms ; `eq(2,2)` : 0,09 ms) |`
- **T2** `| coût CLI `rsn_blocs.py --preuve` / `drvm_infere.py --rsn-preuve` | 83 ms / 159 ms (chargement noyau inclus) |`
- **T2** `| 1 | 30 | `4cfe5c1924e9406d` | oui | oui | `accepte`/`OK` | oui | 0,150 ms |`
- **T2** `| 2 | 77 | `47651c6ee79ca626` | oui | oui | `accepte`/`OK` | oui | 0,181 ms |`
- **T2** `| 3 | 12 | `c3b414545fb15a22` | oui | oui | `accepte`/`OK` | oui | 0,129 ms |`
- **T2** `Le coût CLI de la composition (1 160 ms) reste le **chargement du décomposeur** ; les trois`
- **T2** `blocs coûtent 0,18–0,24 ms. **18/18 contrôles** dans `reports/rsn-preuve.json`.`
- **T2** `41f217729 N1 24K — plateau/négatif sur l'exact réel : reel 16/61 F1 0,5366 (vs 19/61 seed1 16k, moyenne 18,5), nature 48/300 F1 0,4673, externe 55/500 F1 0,4124 (parse 498/500), gabarits 196/192 sur 2`
- … (tronqué)

## 5. Erreurs rencontrées

5 sorties en erreur ou divergentes. Les premières :

- **T1** : ===== vingt-mille-lieues_en-fr A 2197 B 3358 Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/traduction-rsn/exp_ancres.py", line 127, in <module>     t=
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 48, in <module>   File "/usr/lib64/python3.13/site-packages/scipy/sparse/_base.py", line 1010, in __matmul__     return self._matmul_
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 47, in <module>   File "<stdin>", line 35, in tfidf   File "/usr/lib64/python3.13/site-packages/scipy/sparse/_base.py", line 836, in 
- **T1** : #!/bin/bash # toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait. # # POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS # (`--attn-window` en r
- **T2** : Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py", line 512, in <module>     raise SystemExit(main())                      ~~~~^^  

## 6. Commits

- T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 explorato
- cat .git/hooks/pre-commit; ps -ef --forest | grep -A5 -B2 "git commit" | head -30
- T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 1

