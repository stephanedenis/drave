# Session 2f12a41b — Continue the task

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `2f12a41b-3b0a-4a66-9db7-d69d5f780dff` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 09:44 |
| Durée | 0.6 h |
| Tours | 1 |
| Messages | 119 |
| Appels d'outils | 166 |
| Fichiers touchés | 4 |
| Commandes | 147 |
| Sous-agents | 0 |
| Commits | 1 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — continue

## 2. Déroulé, étape par étape

### Tour 1 — continue

*166 appels d'outils.* Actions notables :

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
- … et 141 autres

**Synthèse produite :**

Next I will commit the staged T0 deliverables, then read back the commit summary and working-tree status.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_commun.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t0.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_traduction_rsn_t0.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-traduction-rsn-t0.md` | 1 | 0 |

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
- … et 107 autres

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

## 5. Erreurs rencontrées

4 sorties en erreur ou divergentes. Les premières :

- **T1** : ===== vingt-mille-lieues_en-fr A 2197 B 3358 Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/traduction-rsn/exp_ancres.py", line 127, in <module>     t=
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 48, in <module>   File "/usr/lib64/python3.13/site-packages/scipy/sparse/_base.py", line 1010, in __matmul__     return self._matmul_
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 47, in <module>   File "<stdin>", line 35, in tfidf   File "/usr/lib64/python3.13/site-packages/scipy/sparse/_base.py", line 836, in 
- **T1** : #!/bin/bash # toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait. # # POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS # (`--attn-window` en r

## 6. Commits

- T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 explorato

