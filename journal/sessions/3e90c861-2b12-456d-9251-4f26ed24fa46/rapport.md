# Session 3e90c861 — Modèle fr-RSN en logique floue CPU

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3e90c861-2b12-456d-9251-4f26ed24fa46` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 10:18 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 19 |
| Appels d'outils | 58 |
| Fichiers touchés | 0 |
| Commandes | 31 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — travaille sur un modèle linguistique fr-rsn en logique floue pour cpu

## 2. Déroulé, étape par étape

### Tour 1 — travaille sur un modèle linguistique fr-rsn en logique floue pour cpu

*58 appels d'outils.* Actions notables :

- bash — Inspect repository status and files
- read
- grep
- bash — List theory, backlog, work and recent commits
- bash — Check date, branches, staged and unstaged changes
- bash — List models, data, and tools
- bash — List V14, lexicon, and fuzzy artifacts
- bash — List French, RSN, fuzzy and language tools
- bash — List most recent sessions and journals
- bash — Inspect French corpora and parallel data available
- bash — Inspect model directory and key RSN/French tools
- bash — Check French corpus sizes and lexicon metadata
- bash — Inspect RSN fuzzy block and V14 mapping interfaces
- bash — Read native and intelligence roadmaps
- … et 19 autres

**Synthèse produite :**

⏵ Vérification des sessions concurrentes et de l'état de l'index avant d'écrire.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Inspect repository status and files
- **T1** List theory, backlog, work and recent commits
- **T1** Check date, branches, staged and unstaged changes
- **T1** List models, data, and tools
- **T1** List V14, lexicon, and fuzzy artifacts
- **T1** List French, RSN, fuzzy and language tools
- **T1** List most recent sessions and journals
- **T1** Inspect French corpora and parallel data available
- **T1** Inspect model directory and key RSN/French tools
- **T1** Check French corpus sizes and lexicon metadata
- **T1** Inspect RSN fuzzy block and V14 mapping interfaces
- **T1** Read native and intelligence roadmaps
- **T1** Inspect linguistic block and RSN codec APIs
- **T1** Measure V14 lexicon coverage on French corpora
- **T1** Inspect V14 degree projection conventions
- **T1** Test lexicon projection to fuzzy degrees
- **T1** Read calibration-v14 results
- **T1** Read RSN codec and block composition implementation
- **T1** Read calibration V14 core functions
- **T1** Inspect recent tests for style and conventions
- **T1** Test French heuristic linguistic annotation
- **T1** Check lexicon word coverage and corpus samples
- **T1** Inspect continuity protocol and session plans
- **T1** Read RSN and lexicon gates for integration patterns
- **T1** Inspect current session journal files
- **T1** Check CPU, memory, dependencies, and verification tools
- **T1** Read en-cours verification scripts
- **T1** Check staged en-cours diff and repo state
- **T1** Inspect concurrent session and manifest
- **T1** Check ignore rules and T roadmap
- **T1** Check backlog for fr-RSN entry or related work

## 4. Mesures et résultats marquants

- **T1** `41c741d9c BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, 0 code cible, resumer 0/6) ;`
- **T1** `0113cfb9f PASSE 115 + FIX INTERLINGUA/N3-COURT — 115 portes : 111 vertes, 2 tolérées (indice 876 s, melange 108 s), 2 transitoires corrigées et rejouées vertes : interlingua (filtre blocs de code mark`
- **T1** `d45925fea R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer contenu 0/6 →`
- **T1** `2bb3199a9 N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k rétabli) ; crit`
- **T1** `41f217729 N1 24K — plateau/négatif sur l'exact réel : reel 16/61 F1 0,5366 (vs 19/61 seed1 16k, moyenne 18,5), nature 48/300 F1 0,4673, externe 55/500 F1 0,4124 (parse 498/500), gabarits 196/192 sur 2`
- **T1** `e219fed83 P0 MODÈLE COMPLET — Native::open/Native::ffn intègrent un bloc fonctionnel b0 (FFN dense ffn_up/ffn_down, tenseurs bf.b0.*) ; variante DRVM 51,4 Mo, 256 logits vs référence Python dense écar`
- **T1** `drwxr-xr-x. 1 stephane stephane        40 19 déc 00:01 corpus_propre_large_3mo`
- **T1** `POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait`
- **T1** `REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).`
- **T1** `| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 | classique = défaut (3 niveaux 22/22, miroir 28/64) ; neural 40k 3 graines 14,33 ± 1,53 ; **20× 8k 2 graines : 16`
- **T1** `| **N2** | distillation : corpus, professeur, curriculum | 🔬 | meilleur contexte 129 o **2,6998** (archive) ; **porte sous 2,5 non atteinte** ; 5 graines 2,6864 ± 0,0039, 0/5 < 2,5 (manque 0,1835) ; l`
- **T1** `| **B11** | base d'universaux typés : schéma, parseur, codec, contexte | ✅ | B11.10 close ; codec 100 % |`
- **T1** `| **C3.2** | modules par famille de langues | ✅ | aucune (7/9 > 30 %, contrôle ≤ 0,5 %) |`
- **T1** `4. Le temps compte. Des délais de conduction de 1 à 100 ms font partie du calcul`
- **T1** `**Un pas de plus de 30 min sans résultat est suspect** (hors job de fond) : fragment répété (`**the` : **90 %**`
- **T1** `puis **98 %**), **délai inter-token** qui monte (11 ms → 81 s).`
- **T1** `- **T1** `d45925fea R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer con`
- **T1** `- **T1** `2bb3199a9 N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k rétab`
- **T1** `- **T1** `e219fed83 P0 MODÈLE COMPLET — Native::open/Native::ffn intègrent un bloc fonctionnel b0 (FFN dense ffn_up/ffn_down, tenseurs bf.b0.*) ; variante DRVM 51,4 Mo, 256 logits vs référence Python `
- **T1** `- **T1** `drwxr-xr-x. 1 stephane stephane        40 19 déc 00:01 corpus_propre_large_3mo``
- **T1** `C��;��Kaot����8%�Zױ+�~3`
- **T1** `- **A5.4 — reporté (décision humaine 19/12)** : horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2 ; P2-lite MLP int8 413 M20K (21 %), 3,25 µs, erreur 1,26–1,33 % ; tuile M2/M3 bit-exact, 1 115/1 1`
- **T1** `| dernière passe complète | **21/12 04 h 10 → 06 h 16** : 115 portes, 112 vertes, 2 tolérées (`indice`, `melange`), 1 transitoire (`n3-court`, CV 25 %) corrigée/rejouée verte → 113/2 effectif | `work/`
- **T1** `| **N — le natif** | DRVM, N3, N6.6f, N6.7 clos, N4 règles couvertes ; N1 20× **8k 2 graines (16/61, 14/61) + 16k 2 graines (19/61 F1 0,5358 ; 18/61 F1 0,560 ; nature 48/45 ; externe 51/53 ; gabarits `
- **T1** `| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R21/R22/R31 prototypes ; R4.1–R4.3 ; R31 ablation neg seule 2 graines : 8/24, 72/72, 0 code ; 112 o format 6/6 contenu 0/6 ; **+57 docs : 9/24+9/24, 0 code`
- **T1** `| `session-` | 2026-11-16 02:13 | 0.7 Mo | 169 Ko | 1 | 151 | 177 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-13 21:52 | 0.4 Mo | 82 Ko | 1 | 61 | 82 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 21:50 | 0.8 Mo | 198 Ko | 1 | 162 | 189 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-07 12:18 | 0.6 Mo | 149 Ko | 1 | 112 | 138 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-23 15:08 | 0.0 Mo | 12 Ko | 1 | 5 | 0 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-16 02:29 | 0.8 Mo | 187 Ko | 1 | 194 | 219 | 3 | 0 |`
- **T1** `| `session-` | 2026-11-14 06:53 | 0.6 Mo | 153 Ko | 1 | 123 | 134 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-07 14:46 | 0.6 Mo | 128 Ko | 1 | 74 | 106 | 3 | 0 |`
- **T1** `| `session-` | 2026-11-16 00:31 | 0.7 Mo | 184 Ko | 1 | 153 | 169 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-14 04:16 | 0.6 Mo | 155 Ko | 1 | 141 | 157 | 3 | 0 |`
- **T1** `| `session-` | 2026-11-16 03:01 | 0.7 Mo | 162 Ko | 1 | 128 | 173 | 6 | 0 |`
- **T1** `| `session-` | 2026-11-07 10:46 | 0.0 Mo | 12 Ko | 1 | 4 | 0 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-16 01:31 | 1.0 Mo | 229 Ko | 1 | 189 | 214 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-16 05:21 | 0.7 Mo | 145 Ko | 1 | 149 | 162 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-16 03:27 | 0.9 Mo | 201 Ko | 1 | 190 | 244 | 5 | 0 |`
- **T1** `| `session-` | 2026-11-15 09:44 | 0.7 Mo | 140 Ko | 1 | 141 | 156 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-14 00:41 | 0.6 Mo | 138 Ko | 1 | 99 | 126 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 11:05 | 1.1 Mo | 226 Ko | 1 | 186 | 230 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-14 05:43 | 0.7 Mo | 147 Ko | 1 | 121 | 138 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 12:40 | 0.7 Mo | 113 Ko | 1 | 97 | 102 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 22:35 | 1.0 Mo | 179 Ko | 1 | 148 | 177 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 23:43 | 1.0 Mo | 248 Ko | 1 | 257 | 287 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-23 11:34 | 0.0 Mo | 13 Ko | 1 | 6 | 1 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-14 03:46 | 0.7 Mo | 134 Ko | 1 | 81 | 114 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-14 03:18 | 0.7 Mo | 162 Ko | 1 | 131 | 155 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-15 02:15 | 0.7 Mo | 160 Ko | 1 | 92 | 156 | 3 | 0 |`
- **T1** `| `session-` | 2026-11-07 12:41 | 1.0 Mo | 250 Ko | 1 | 214 | 245 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 12:27 | 0.7 Mo | 132 Ko | 1 | 111 | 120 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-16 04:11 | 0.2 Mo | 53 Ko | 1 | 35 | 44 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 04:35 | 0.7 Mo | 138 Ko | 1 | 136 | 155 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 07:43 | 0.3 Mo | 70 Ko | 1 | 44 | 57 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-13 22:59 | 0.7 Mo | 116 Ko | 1 | 98 | 115 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-14 00:58 | 0.7 Mo | 191 Ko | 1 | 153 | 192 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 14:13 | 0.6 Mo | 117 Ko | 1 | 111 | 123 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-14 01:48 | 0.7 Mo | 148 Ko | 1 | 128 | 154 | 3 | 0 |`
- **T1** `| `session-` | 2026-11-07 10:48 | 0.0 Mo | 12 Ko | 1 | 5 | 0 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 12:05 | 0.7 Mo | 153 Ko | 1 | 115 | 136 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 23:16 | 0.5 Mo | 129 Ko | 1 | 103 | 121 | 0 | 0 |`
- **T1** `Total : 575.9 Mo de traces brutes.`

