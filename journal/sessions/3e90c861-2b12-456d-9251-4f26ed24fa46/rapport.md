# Session 3e90c861 — Clôture de l'objectif fr-RSN

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3e90c861-2b12-456d-9251-4f26ed24fa46` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 10:18 |
| Durée | 48.4 h |
| Tours | 4 |
| Messages | 388 |
| Appels d'outils | 474 |
| Fichiers touchés | 12 |
| Commandes | 421 |
| Sous-agents | 0 |
| Commits | 27 |
| Compactages de contexte | 1 |

## Objectifs déclarés

- **create** — Concevoir, implémenter et mesurer sur CPU un modèle linguistique fr-RSN en logique floue pour documents complets : analyse fr→RSN (structure documentaire et style universels + couche linguistique française floue), réalisation RSN→fr, métrique d'aller-retour complète avec contrôles négatifs et ablati
… [80 caractères tronqués]
- **complete** — Concevoir, implémenter et mesurer sur CPU un modèle linguistique fr-RSN en logique floue pour documents complets : analyse fr→RSN (structure documentaire et style universels + couche linguistique française floue), réalisation RSN→fr, métrique d'aller-retour complète avec contrôles négatifs et ablati
… [80 caractères tronqués]
- **create** — Poursuivre le modèle fr-RSN en autonomie jusqu'à 18h : F1 (gold structure/style déclaré, réalisation sémantique améliorée, réduction du JSON), F2 (pack anglais sur le même moteur universel), F3 (porte porte-fr-rsn et intégration), avec pour chaque cycle mesures, contrôles négatifs, tests, fiche, JSO
… [43 caractères tronqués]
- **complete** — Poursuivre le modèle fr-RSN en autonomie jusqu'à 18h : F1 (gold structure/style déclaré, réalisation sémantique améliorée, réduction du JSON), F2 (pack anglais sur le même moteur universel), F3 (porte porte-fr-rsn et intégration), avec pour chaque cycle mesures, contrôles négatifs, tests, fiche, JSO
… [43 caractères tronqués]

## 1. Ce qui a été demandé

**Tour 1** — travaille sur un modèle linguistique fr-rsn en logique floue pour cpu

**Tour 2** — continue en autonomie jusqu'à 18h

**Tour 3** — <goal_round> Objective: "Poursuivre le modèle fr-RSN en autonomie jusqu'à 18h : F1 (gold structure/style déclaré, réalisation sémantique améliorée, réduction du JSON), F2 (pack anglais sur le même moteur universel), F3 (porte porte-fr-rsn et intégration), avec pour chaque cycle mesures, contrôles négatifs, tests, fiche, JSON, mise à jour de l'état/roadmap et commit." Round: 1/1000  Continue workin … [513 caractères tronqués]

**Tour 4** — si on a terminé ici, archive cettr session et on passe à la prochaine qui mérite notre attention

## 2. Déroulé, étape par étape

### Tour 1 — travaille sur un modèle linguistique fr-rsn en logique floue pour cpu

*169 appels d'outils.* Actions notables :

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
- … et 128 autres

**Synthèse produite :**

⏵ F0 fr-RSN livré et committé — résumé final.

Le premier cycle du modèle **fr-RSN** est mesuré, écrit, testé et committé (`94c952a7a`).

\## Ce qui est livré

- **`tools/fr_rsn.py`** — modèle fr→RSN→fr en logique floue, CPU seulement, sans n-gramme :
  - **structure universelle** : 8 types de blocs flous (titre, paragraphe, vers, dialogue, liste, tableau, code, citation) ;
  - **style universel** : 7 degrés flous + traits typographiques réversibles (apostrophe, guillemets, tiret, indentation) ;
  - **pack français** : POS, atomes V14, couverture, `inconnu`, confiance, statut Ł3 (τ 0,01) ;
  - RSN v0 **valide** (`rsn_codec`) ; structure/style/linguistique dans l'annotation, donc hors hash et produit ;
  - réalisation en 4 modes : `complet`, `sans_style`, `sans_structure`, `semantique` (table `atome|POS` apprise hors banc sur `germinal/fr.txt`).
- **Banc de 4 documents complets** : UDHR, Alice, Roméo et Juliette, `format-rsn.md` — 97 429 jetons, 4 genres.
- **14 tests verts** (`tools/tests/test_fr_rsn.py`), portes `rsn`, `lexique`, `bloc-linguistique`, `sessions` vertes, revue documentaire/tableaux/journal/budgets OK.
- **Fiche** : `reports/rapport-modele-fr-rsn.md` · **JSON** : `reports/fr-rsn.json` · **Spécification** : `docs/implantation/fr-rsn.md` · **Roadmap F** : `docs/pilotage/roadmap-fr-rsn.md`.

\## Chiffres clés

| mesure | résultat |
|---|---:|
| RSN valide / déterminisme | **4/4** / **4/4** |
| aller-retour complet | **4/4 exacts, chrF 100,00** |
| `sans_style` | chrF macro **99,37** ; hash du corps conservé 4/4 ; indentation perdue sur 3 docs |
| `sans_structure` | chrF **85,93** ; signature de structure **0/4**, hash **0/4** |
| `semantique` sans formes lexicales | chrF **18,63** ; atomes **1,000**, POS 99,2–100 %, lignes **4/4** |
| sonde de style universelle | **81,25 %** LOO vs nul 26,16 % ± 16,97 % (**p = 0,005**) |
| portabilité structure/style | Alice EN et Roméo EN, sans lexique français |
| contrôle « blocs mélangés » | chrF 99,56–99,85 mais lignes exactes 2,7–6,7 %, structure 0/4, hash différent 4/4 → **chrF seul est aveugle à l'ordre** |
| coût CPU | analyse **1,42 s**, réalisation **0,13 s** pour les 4 documents |

\## Limites et suite

4 documents seulement, pas de gold humain structure/style, mode complet réversible par construction, mode sémantique = squelette `atome|POS`, JSON 14–24× la source.  
**Prochaine action F1** : gold structure/style + réalisation sémantique contextuelle, puis **F2** pack `en`.

*Note : une autre session a
… [81 caractères tronqués]

### Tour 2 — continue en autonomie jusqu'à 18h

*244 appels d'outils.* Actions notables :

- bash — Check time, repository status, and state freshness
- bash — Read session plan and fr-RSN roadmap
- bash — Inspect concurrent worktree changes and today's journal
- bash — Inspect new concurrent session and current state
- bash — Check time and current fr-RSN results
- bash — Inspect fr_rsn API for next improvements
- create_goal
- bash — Check Panini English decomposer assets availability
- bash — Test English decomposer availability and output
- bash — Read current analysis and realization code for patching
- bash — Add punctuation and morphosyntax layers to analyzer
- bash — Patch realization table and semantic decoder
- bash — Read benchmark section to add semantique_nu
- bash — Add semantique_nu metrics to benchmark
- … et 228 autres

**Synthèse produite :**

⏵ Bilan honnête de l'usage CPU, caches et parallélisme dans fr-RSN.

Non, pas encore pleinement — et c'est mesurable.

**Ce que la machine offre**
- **40 threads** : 2 sockets × 10 cœurs × 2 (Xeon E5-2687W v3), **2 nœuds NUMA**, **125 GiB de RAM**.
- Pour fr-RSN, on utilise en pratique **1 processus et 1 thread** : les temps des bancs sont `real ≈ user` (T2 : **92 s** pour 10 460 paragraphes ; F7-bis : **132,7 s** pour les deux modes F1b + T2 FR). Aucun `multiprocessing`, `ThreadPoolExecutor`, `concurrent.futures` ni `joblib` dans `fr_rsn.py`, `fr_rsn_lex_en.py`, `fr_rsn_lex_fr.py` ou `traduction_rsn_t2_fr_rsn.py`.
- **NumPy/BLAS** n'intervient que dans le ridge de caractères F4 (petite partie du temps) ; le reste est du Python séquentiel.
- **Aucun GPU ni FPGA** pour fr-RSN : c'est un choix de portabilité CPU du modèle ; le port **Rust** de fr-RSN n'existe pas encore (la parité Python/Rust de T2 est d'ailleurs un critère ouvert).

**Ce qui est déjà caché**
- Lexique V14 français (`_INSTRUMENT`), lexique Panini anglais (`_INSTRUMENT_EN`) et modèle ridge (`_MODELE_CACHE`) sont chargés une seule fois en mémoire.
- Les tables de réalisation sont construites une fois par banc (12–15 s de construction dans T2), et les paragraphes T0 sont dédupliqués par texte.
- **Ce qui n'est pas caché** : les analyses par paragraphe, les ré-analyses du miroir, les POS/atomes par mot, les résultats de morphologie EN/FR, les tables d'un banc à l'autre, et aucune mémoïsation par empreinte de texte + options. Les portes Drave sont aussi exécutées séquentiellement (116 portes, ~2 h pour la passe complète).

**Où sont les vrais gains**
1. **Parallélisme par paragraphe/document** (`ProcessPoolExecutor`) : le test T0 est embarrass embarrassant-parallèle (10 460 paragraphes indépendants, RAM largement suffisante). Avec 8–16 processus, on peut viser un facteur ~8–12 sur les 92 s de T2, en gardant une fusion ordonnée déterministe et des tests de non-régression.
2. **Caches fins** : mémoïser `(sha256(texte), options) → RSN` pour les paragraphes répétés, cacher par type de mot le POS/atome/vecteur morphologique, et éviter les ré-analyses redondantes de banc (le miroir réanalyse déjà les sorties ; il faut un cache qui ne masque pas les contrôles de déterminisme).
3. **Vectorisation/natif** : remplacer les boucles Python de tokenisation/lookup/réalisation par des tables vectorisées ou un port Rust (utile aussi pour la parité T2) ; le codec compact LZMA peut être parallélisé par document.
4.
… [682 caractères tronqués]

### Tour 3 — <goal_round> Objective: "Poursuivre le modèle fr-RSN en autonomie jusqu'à 18h : F1 (gold structure/style déclaré, réalis … [793 caractères tronqués]

*37 appels d'outils.* Actions notables :

- bash — Read T2 evaluation loop to refactor parallel version
- bash — Implement parallel T2 benchmark module and test on 256 paragraphs
- bash — Run full parallel T2 benchmark with 1, 8, 16, 32 processes
- bash — Read F9 JSON metrics for report
- bash — Write F9 report and update state/docs
- bash — Trim en-cours and recheck budgets
- bash — Trim en-cours, test, and commit F9 parallel benchmark
- bash — Inspect table serialization helpers for cache F9-bis
- bash — Read table_serialisable format
- bash — Inspect table normalization for cache reload
- bash — Check how realization normalizes tables
- bash — Implement table disk cache and test on 32 paragraphs
- bash — Run F9-bis cached table benchmark with jobs 1 and 32
- bash — Read F9-bis cache metrics
- … et 22 autres

**Synthèse produite :**

⏵ Clôture de l'objectif fr-RSN : bilan final et résultats vérifiés.

L'objectif est atteint et marqué **terminé** : le modèle **fr-RSN** (logique floue, CPU, documents complets `fr→RSN→fr`) a été construit, mesuré, documenté et committé sur `s/v7` en **21 commits** (de `94c952a7a` F0 à `cb4e27694` F9-ter).

**Ce qui a été livré**
- **F1 — golds et sémantique** : 6 golds de structure à **100 %** (280/280 blocs, gold6 aveugle 34/34, p 0,001), gold de style élargi 28 extraits / 7 dimensions (**strict 78,57 %, acceptable et top-2 100 %**, p 0,001). F1b : sémantique FR passée de 18,63 à **41,31** après exclusion des mots fermés (F8) ; codec compact `FRRSNC1` **647 100 o** (1,446× source, ÷16,85), décodage exact 4/4.
- **F2 — pack anglais sur le même moteur** : 3 documents anglais complets, RSN valide 3/3, complet exact 3/3 (chrF 100), structure/miroir/codec 3/3 ; sémantique **49,82** (morphologie + dérivation POS-gatée, couverture **47,99 %**, hash 3/3) ; le ridge de caractères a été mesuré et **rejeté** (signal faible : top1 30,64 % vs 26,92 %, cos 0,7807 vs 0,7654).
- **F3 — porte et intégration** : `tools/porte-fr-rsn.sh` verte, 8 cas / 17 tests ; modules T2 `fr`/`en` sur **10 460 paragraphes test T0** : RSN valides 100 %, complet exact 100 %, sémantique **FR 44,14 / EN 49,14** contre nu 17,53 / 21,67, miroir hash 100 %, fuite 0, `de`/`es` refusés ; morphologie FR activée **dans T2 FR uniquement** (F7-ter, couverture FR **69,48 %**), F1b restant à 41,31.
- **F9 → F9-ter — rendement matériel** : sur la machine 40 threads / 125 Go, l'évaluation T2 est passée de séquentielle à parallèle `fork` (**×11,58–15,63**), avec cache disque des tables (3,3–4,3 Ko, invalidation automatique par SHA-256 du code, écriture atomique) : **4,11 s à chaud** pour 10 460 paragraphes, soit **×22,3** vs 91,6 s séquentiel froid, avec **égalité stricte** des métriques T2 conservée.
- **Contrôles** : 32 tests verts (modèle 17, golds 5, lex_en 4, lex_fr 2, T2 2, parallèle/cache 2) et **10 portes ciblées vertes** (`fr-rsn`, `rsn`, `lexique`, `bloc-linguistique`, `bloc-tableaux`, `budget`, `document`, `état`, `format`, `tableaux`). `verifie_en_cours.py`, `taille_documents.py`, `revue_documentation.py` et `verifie_journal.py` passent ; état final : **1 270 fiches / 1 760 JSON / 171 docs / 116 portes**.

**À relire en premier**
- Pilotage : [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md), [`docs/pilotage/roadmap-fr-rsn.md`](docs/pilotage/roadmap-fr-rsn.md), [`docs/implantation/fr-rs
… [2200 caractères tronqués]

### Tour 4 — si on a terminé ici, archive cettr session et on passe à la prochaine qui mérite notre attention

*24 appels d'outils.* Actions notables :

- bash — Inspect session archive conventions and current plan
- bash — Read session archive conventions and tool help
- bash — Inspect session statuses and next priority
- bash — Read archive tool and archive format examples
- bash — Inspect archive/transfer conventions and next session plan
- bash — Inspect journal/transfer rules and current archive state
- bash — Inspect pending journal changes and DSH trace location
- bash — Inspect pre-commit hook and untracked session dirs
- bash — Read plan formats and next session plan
- bash — Check journal README generation and session check status
- bash — Read en-cours session blocks for archival edit
- bash — Check session report links, en-cours F row, and T roadmap state
- bash — Write archive files, update en-cours and handoff T, verify
- bash — Inspect plan header and session state parser
- … et 10 autres

**Synthèse produite :**

⏵ Ajout de la ligne d'état (passation T2b) et commit de clôture de la correction.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/plan.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/fr_rsn.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-modele-fr-rsn.md` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/fr-rsn.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-fr-rsn.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-modele-fr-rsn-v1.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-compact.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-modele-fr-rsn-en.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-fr-rsn-gold.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-fr-rsn-gold-bis.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-fr-rsn-lex-en.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-traduction-rsn-t2-fr-rsn.md` | 1 | 0 |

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
- **T1** Prototype fuzzy RSN language model on French corpus
- **T1** Rerun fixed prototype on French corpus
- **T1** Search document structure and style in RSN docs
- **T1** List parallel French book files for full-document tests
- **T1** Inspect candidate corpus documents and sizes
- **T1** Find chrF implementation in tools
- **T1** Inspect structure of candidate French documents
- **T1** Inspect dialogue, verse, and legal structures
- **T1** Inspect structured Markdown documents and corpus docs
- … et 381 autres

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
- **T1** `tools/analyse_litteraire.py:127:              f"· expansions {r['expansions_ratio_gt_2']:.1%} · chrF avec nom {r['chrf_avec_nom']} "`
- **T1** `segments, testé sur l'autre moitié ✓✓ — hasard 50 % ✓ ;`
- **T1** `· **le contrôle négatif** ✓✓ : étiquettes mélangées (le style doit retomber à 50 %) et segments mélangés (le`
- **T1** `print(f"  style du traducteur : {acc:5.1f} % (hasard 50.0 %) → "`
- **T1** `chars 10000 ms 101.4 etiquettes 9027 refus`
- **T1** `chars 50000 ms 594.6 etiquettes 47234 refus`
- **T1** `reports/inventaire-donnees-entrainement.md:34:| `data/corpus_propre/`, `corpus_litt_propre/`, `corpus_repo_propre/` | 3,8 + 17 + 5,6 Mo | prose dédupliquée, splits train/val/test, **contamination 0/2 `
- **T1** `reports/rapport-corpus-propre-large.md:8:> **Ce qui pourrait le rendre faux** : contrôle exact seulement (paraphrase, fragment < 128 o hors ligne retirée) ; wiki échantillonné en 5 blocs de 2 Mio sur `
- **T1** `reports/rapport-donnees-inventaire.md:105:| `data/corpus_fr_litterature.txt` | 17 031 747 | 350 641 | fr ≈ 98 % | à vérifier (DP probable) | littérature (Alice, Verne…) |`
- **T1** `reports/rapport-n2-diversite.md:23:- littérature : `data/corpus_litt_propre/train.txt` — 15,33 Mo de textes du domaine public`
- **T1** `reports/rapport-n2-hierarchie.md:21:| corpus | `data/corpus_fr.txt`, 4 633 889 octets ; validation = 5 % de queue |`
- **T1** `reports/rapport-native-corpus-multi.md:14:| `corpus_fr.txt` | 4,63 Mo, 72 403 fenêtres possibles |`
- **T1** `reports/rapport-native-n0.md:10:- **Corpus** : `data/corpus_fr.txt`, **4 633 889 octets** ; validation = **derniers 5 %**`
- **T1** `reports/rapport-native-pensee.md:10:- **Corpus** : `data/corpus_fr.txt`, 4,63 Mo ; validation = derniers 5 %.`
- **T1** `reports/rapport-native-pont.md:10:- **Corpus** : `data/corpus_fr.txt`, 4,63 Mo ; validation = derniers 5 %.`
- **T1** `reports/rapport-native-tetes.md:11:- **Corpus** : `data/corpus_fr.txt`, **4,63 Mo** ; validation = derniers **5 %**.`
- **T1** `Panini ; Roméo EN est contenu à 99,88 % dans *The Complete Works* (pg100). Ne pas les compter`
- **T1** `| **Moteur et bus (A)** | DRVM (manifeste, graphe, poids, exécution, refus), DRVF v1–v3 (trace, transport, rejeu), diff par couche, ordonnanceur opt-in A8, grappe intra-couche A7 ; flux A6.2 : 16,6 Mo`
- **T1** `| **Blocs fonctionnels (P0)** | champ optionnel `bloc_fonctionnel` DRVM validé Rust/Python, `Bloc.bloc_fonctionnel`, garde `Native::open`/`en_gguf` ; **profils exécutables `matriciel` dense + `natif` `
- **T1** `| **Ring bus simulé (P1)** | banc hôte 4 workers + hôte, codecs DRVF/`liste-h` : 517 513 o → 180 711 o (×2,86), 5 hops bit-exact, CRC 5/5, SHA rejeu identique, 12/12 contrôles négatifs | [rapport](../`
- **T1** `| **FPGA poids fixe (P2-lite)** | MLP 224→2304→224 int8 : 413 M20K (21 %), 3,25 µs théoriques, erreur 1,26–1,33 %, ternaire PTQ 83,5 % ; tuile M2/M3 bit-exact up/down, Quartus 1 115/1 119 ALM, 40 DSP,`
- **T1** `| **Natif (N)** | DRVM N0 ; `drave-n0` 11,47 M (6 blocs, octets, attention locale, FFN creux) ; N3 opérations natives (22 portes) ; N1 **classique = défaut** (3 niveaux 22/22, porte 99, miroir réel 28`
- **T1** `| **Lecteur (R)** | R0.1 graphe de document 51 pages, fidélité 1,000 ; R0.2 contrôleur 1,000 à 30 % ; R0.3 banc 249 questions ; R0.6 pipeline 12/20, 9/10 refus ; R0.7 couche linguistique ; R1.2-1024 *`
- **T1** `- **Non acquis** : seuils N1/N2/N4, R31 ≥ 80 %, R22 réel, R0.4/R0.5, B10.3, B13 T132/T133, **traduction RSN/Gutenberg (T/R53)**… → [`manques.md`](manques.md).`
- **T1** `| **B — l'intelligence** | le sens, la logique, les jeux, les maîtres : que sait faire le système ? | ✅ B1–B12 ; B10.3 bloqué (encodeur) ; **B13** state store v0 + DRVF + **bloc linguistique** (POS **`
- **T1** `| **R — le lecteur** | un document, une question, un budget : réponse sourcée ou refus motivé ? | ✅ R0.1–R0.3 ; R0.4/R0.5 négatifs ; R4.1–R4.4 mesurés (R4.4 : 4/5 familles ≥ 90 %) | **R1.1/R1.2** (con`
- **T1** `| **L — le bloc langue** (nouveau) | le CPU peut-il étiqueter la surface et le réseau ne traiter que le résidu ? | ✅ **contrat + bloc v0** : 9 niveaux, **398 langues à 0,9687**, **gold 432 réels + 160`
- **T1** `| **D — les données** (nouveau) | avec quoi entraîne-t-on, et à quel prix ? | ✅ inventaire local ; **10 corpus texte intégral** (20,53 M art., 67,73 G car., 81,2 Go, **8 Ko 0**), **PDF** (322 Mo), **d`
- **T1** `| **B13 — le moteur de pensée** | penser est-il une recherche tracée sur des états pluriels ? | ✅ state store v0 + AC-3/alpha-bêta + **DRVF `thought`** + **banc anytime** + **opérateurs hétérogènes** `
- **T1** `ils fournissent aussi les documents du banc. Sans D, N2 reste sur 5,36 Mo de prose et L n'a`
- **T1** `| `12a9cd5a` | Combien font 17 × 23 | 2026-11-23 11:35 | 0.0 h | 1 | 0 | 0 | 0 | [rapport](sessions/12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6/rapport.md) |`
- **T1** `| 00:32 | `2bb3199a9` | N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k r`
- **T1** `| 00:56 | `d45925fea` | R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer`
- **T1** `| 04:06 | `0113cfb9f` | PASSE 115 + FIX INTERLINGUA/N3-COURT — 115 portes : 111 vertes, 2 tolérées (indice 876 s, melange 108 s), 2 transitoires corrigées et rejouées vertes : interlingua (filtre bloc`
- **T1** `| 06:19 | `41c741d9c` | BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, 0 code cible, `
- **T1** `| `00221850` | 2026-10-27 11:34 | 2.6 Mo | 558 Ko | 6 | 469 | 529 | 7 | 0 |`
- **T1** `| `0057eac2` | 2026-12-01 15:03 | 0.8 Mo | 100 Ko | 1 | 71 | 73 | 0 | 0 |`
- **T1** `| `00d455f6` | 2026-12-16 14:14 | 0.1 Mo | 53 Ko | 1 | 13 | 35 | 0 | 0 |`
- **T1** `| `0124af69` | 2026-12-16 14:45 | 0.3 Mo | 55 Ko | 1 | 20 | 31 | 0 | 0 |`
- **T1** `| `04ed1834` | 2026-10-08 09:18 | 0.3 Mo | 67 Ko | 1 | 27 | 42 | 0 | 0 |`
- **T1** `| `057be24c` | 2026-12-17 08:45 | 0.4 Mo | 62 Ko | 1 | 28 | 37 | 0 | 0 |`
- **T1** `| `065a2f2b` | 2026-12-17 21:04 | 0.2 Mo | 50 Ko | 1 | 24 | 25 | 0 | 0 |`
- **T1** `| `0733c5bb` | 2026-11-02 16:14 | 3.2 Mo | 567 Ko | 10 | 861 | 794 | 2 | 0 |`
- **T1** `| `082fe8ca` | 2026-11-06 11:17 | 1.0 Mo | 154 Ko | 1 | 118 | 144 | 1 | 0 |`
- **T1** `| `099fab7a` | 2026-12-16 15:25 | 0.1 Mo | 29 Ko | 1 | 11 | 11 | 0 | 0 |`
- **T1** `| `0a0f7091` | 2026-12-19 23:09 | 0.2 Mo | 48 Ko | 1 | 22 | 28 | 0 | 0 |`
- **T1** `| `0ae8bd82` | 2026-12-19 11:50 | 0.3 Mo | 63 Ko | 1 | 29 | 41 | 0 | 0 |`
- **T1** `| `0b0a6a0d` | 2026-10-31 17:17 | 6.4 Mo | 1148 Ko | 20 | 1709 | 1565 | 5 | 4 |`
- **T1** `| `0b2c86eb` | 2026-10-27 10:29 | 0.9 Mo | 148 Ko | 1 | 123 | 128 | 0 | 0 |`
- **T1** `| `0b69f616` | 2026-10-30 21:46 | 0.8 Mo | 197 Ko | 1 | 180 | 200 | 0 | 0 |`
- **T1** `| `0bc13247` | 2026-12-19 02:32 | 0.2 Mo | 49 Ko | 1 | 20 | 29 | 1 | 0 |`
- **T1** `| `0c631fa9` | 2026-10-27 14:55 | 0.2 Mo | 33 Ko | 1 | 16 | 15 | 0 | 0 |`
- **T1** `| `0dcf0c84` | 2026-12-17 15:25 | 0.2 Mo | 35 Ko | 1 | 18 | 22 | 0 | 0 |`
- **T1** `| `0eeb6148` | 2026-12-18 11:12 | 0.3 Mo | 23 Ko | 1 | 9 | 7 | 0 | 0 |`
- **T1** `| `0f1e48d4` | 2026-12-16 16:01 | 0.1 Mo | 24 Ko | 1 | 12 | 8 | 0 | 0 |`
- **T1** `| `0f3b6070` | 2026-10-31 18:02 | 0.0 Mo | 12 Ko | 1 | 4 | 0 | 0 | 0 |`
- … (tronqué)

## 5. Erreurs rencontrées

18 sorties en erreur ou divergentes. Les premières :

- **T1** : paras 67958 53968 6742 6743 tokens content 1350110 169296 168799 lexique coverage content tokens train 0.5192613935160839 R diag [0.426 0.027 0.054 0.004 0.139 0.061 0.032 0.021 0.074 0.09  0.028 0.04
- **T1** : paras 67958 53968 6742 6743 tokens content 1350110 169296 168799 lexique coverage content tokens train 0.5192613935160839 R diag [0.426 0.027 0.054 0.004 0.139 0.061 0.032 0.021 0.074 0.09  0.028 0.04
- **T1** : [stderr] Traceback (most recent call last):   File "/tmp/proto_fr_rsn3.py", line 316, in <module>     t0=time.perf_counter(); doc,ctx=analyser(t); dta=time.perf_counter()-t0                           
- **T1** : Younger than she are happy mothers made.  CAPULET. And too soon marr’d are those so early made. The earth hath swallowed all my hopes but she, She is the hopeful lady of my earth: But woo her, gentle 
- **T1** : [stderr] /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py:73: ResourceWarning: unclosed file <_io.TextIOWrapper name='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/lexiqu
- **T1** : en-cours · 2080 mots · 7 sections · 4 session(s) · 9 puces · 5 questions   ❌ 1 anomalie(s) :      · 2080 mots > budget 2 000 [exit code: 1]
- **T1** : # Références de non-régression  > **Résumé.** Les **rouges tolérées**, les **repères stables** et où lire les chiffres. Dernière > passe complète : **21/12 (04 h 10 → 06 h 16) — 115 portes, 112 vertes
- **T2** : M docs/implantation/fr-rsn.md  M docs/pilotage/capacites.md  M docs/pilotage/en-cours.md  M docs/pilotage/roadmap-fr-rsn.md  M docs/pilotage/roadmap.md  M journal/2026-12-21/README.md  M journal/READM
- **T2** : [stderr] Traceback (most recent call last):   File "<stdin>", line 19, in <module>   File "<stdin>", line 9, in extrait ValueError: substring not found [exit code: 1]
- **T2** : words 7542 build sec 0.21 test random 1500 grouped 1568 [stderr] Traceback (most recent call last):   File "<stdin>", line 57, in <module>   File "<stdin>", line 52, in eval_model NameError: name 'tr'
- **T2** : -rw-r--r--. 1 stephane stephane  96M  8 oct 09:42 data/corpus_en.txt -rw-r--r--. 1 stephane stephane 974K  1 déc 16:05 data/livres_paralleles/germinal/en.txt -rw-r--r--. 1 stephane stephane 2,6M  1 dé
- **T2** : random k 1 n 1500 sec 8.45 cos 0.6656 top1 0.2653 group k 1 n 1568 sec 9.0 cos 0.6437 top1 0.227 [stderr] Traceback (most recent call last):   File "<stdin>", line 43, in <module>   File "<stdin>", li
- **T2** : ---------------------------------------------------------------------- Ran 3 tests in 1.090s  FAILED (errors=1) [stderr] Traceback (most recent call last):   File "<stdin>", line 6, in <module>   File
- **T2** : JSON strict : reports/fr-rsn-v1.json fr-RSN pack en · {'documents': 3, 'rsn_valides': 3, 'decode_compact_identique': 3, 'complet_exact': 3, 'chrf_complet_macro': 100.0, 'chrf_sans_style_macro': 96.952
- **T2** : [stderr] Traceback (most recent call last):   File "<stdin>", line 24, in <module>   File "<stdin>", line 20, in between ValueError: substring not found [exit code: 1]

## 6. Commits

- MODÈLE FR-RSN — LOGIQUE FLOUE CPU, DOCUMENTS COMPLETS fr→RSN→fr : RSN valide 4/4, COMPLET EXACT 4/4 (chrF 100), SANS STRUCTURE 85,93 (signature 0/4), SÉMANTIQUE
- FR-RSN/1 F1b — PONCTUATION + MORPHOSYNTAXE FERMÉE : SÉMANTIQUE 40,82 vs 18,63 (ABLATION NU), 4/4 COMPLETS EXACTS, 4/4 RSN VALIDES, 4/4 LIGNES, ATOMES 1,000, HAS
- FR-RSN F1c — CODEC COMPACT FRRSNC1 : JSON 10,90 Mo → 651,6 ko (1,46× SOURCE, ÷16,73), DÉCODAGE EXACT 4/4, DÉTERMINISTE 4/4, REFUS NOMMÉS ; 15 TESTS ; 1 252 FICH
- FR-RSN F2 — PACK EN SUR LE MÊME MOTEUR UNIVERSEL : 3 DOCUMENTS ANGLAIS COMPLETS, RSN VALIDE 3/3, COMPLET EXACT 3/3 (chrF 100), STRUCTURE/MIROIR/CODEC 3/3, SÉMAN
- FR-RSN F3 — PORTE porte-fr-rsn VERTE : 8 CAS, 17 TESTS, 7,3 s CPU SEUL, FR+PACK EN, RÉALISATION EXACTE, SÉMANTIQUE, CODEC COMPACT, REFUS NOMMÉS ; 116 PORTES ; 1
- FR-RSN F1a — GOLD STRUCTURE/STYLE DÉCLARÉ, DÉTECTEUR GELÉ : STRUCTURE 87,50 % (MAJORITÉ 52,27 %, MACRO F1 90,54 %, p 0,001), STYLE 93,75 % (MACRO F1 96,43 %, p 
- FR-RSN F1a-bis — GOLD TENU À L'ÉCART + CORRECTIF --/LISTES : GOLD2 93,33 % (64,44 → 93,33 ; MACRO F1 95,93 %, p 0,001), GOLD1 89,77 % (MACRO F1 95,24 %), STYLE 
- FR-RSN F1a-ter — STRUCTURE : GOLDS 98,86 / 100 / 97,78 / 97,22 %, GOLD5 AVEUGLE 96,88 % (MACRO F1 0,9761, p 0,001), 6 TYPES HORS TITRE/PARAGRAPHE À 100 %, STYLE
- FR-RSN F4 — EXTENSION LEXICALE ANGLAISE OPT-IN : MORPHOLOGIE COUVERTURE 38,76 → 46,84 %, chrF SÉMANTIQUE 48,75 → 49,73 (+0,98), HASH 3/3 ; RIDGE CARACTÈRES FAIB
- FR-RSN F4-bis — MORPHOLOGIE ANGLAISE PAR DÉFAUT : F2 SÉMANTIQUE 48,75 → 49,73 (+0,98), NU 25,03 → 26,11, COUVERTURE 38,76 → 46,84 %, HASH 3/3, TABLE 174 ENTRÉES
- FR-RSN F3/T2 — MODULES LANGUE T2 fr/en SUR LE TEST T0 : 10 460 PARAGRAPHES, RSN VALIDES 100 %, COMPLET EXACT 100 %, SÉMANTIQUE FR 44,09 / EN 49,11 vs NU 18,02 /
- FR-RSN F1a-quater — TITRES/COUVERTURES/NUMÉRAUX : 6 GOLDS À 100 % (280/280 BLOCS), GOLD6 AVEUGLE 34/34, MACRO F1 1,000, p 0,001 ; STYLE 93,75 % ; BANCS SÉMANTIQ
- FR-RSN F6 — DÉRIVATION MORPHOLOGIQUE ANGLAISE POS-GATÉE : F2 COUVERTURE 46,84 → 47,99 %, SÉMANTIQUE 49,73 → 49,82, NU 26,24, HASH 3/3 ; T2 EN COUVERTURE 43,14 →
- FR-RSN F5 — GOLD DE STYLE ÉLARGI MULTI-LABELS : 28 EXTRAITS, 7 DIMENSIONS, STRICT 78,57 %, ACCEPTABLE 100 %, TOP-2 100 %, p 0,001 ; 6 ERREURS STRICTES = CO-ACTI
- FR-RSN F7 — MORPHOLOGIE FRANÇAISE OPT-IN : T2 FR COUVERTURE 57,28 → 58,68 %, SÉMANTIQUE 44,09 → 44,14 ; F1b SÉMANTIQUE 40,82 → 40,67 ET HASH UDHR PERDU (1/4 → 0
- FR-RSN F8 — MOTS FERMÉS EXCLUS DU CONTENU FRANÇAIS : F1b SÉMANTIQUE 40,82 → 41,31, COUVERTURE UDHR 71,85 → 75,13 %, T2 FR COUVERTURE 57,28 → 67,74 %, NU 17,52, 
- FR-RSN F7-bis — MORPHOLOGIE FRANÇAISE RE-MESURÉE APRÈS F8 : T2 FR COUVERTURE 67,74 → 69,48 %, SÉMANTIQUE 44,09 → 44,14, TABLE 120 ; F1b 41,31 → 41,21 ET HASH UD
- FR-RSN F9 — RENDEMENT T2 PARALLÈLE : ÉVALUATION ×11,64–15,40 FR / ×12,06–15,45 EN SUR 40 THREADS (16–32 JOBS), ÉGALITÉ STRICTE DES MÉTRIQUES T2, TABLES 28,03 s 
- FR-RSN F9-bis — CACHE DISQUE DES TABLES : 3,1–4,2 Ko, LECTURE < 1 ms, TABLES ÉQUIVALENTES ; TOTAL À CHAUD 4,12 s POUR 10 460 PARAGRAPHES (×22,5 vs 92,8 s SÉQUEN
- python3 - <<'PY' import pathlib p=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text() t=t.replace('**F1a-quater/F4-bis/F3-T2/F6/F5/F7/F8/F7-bis/F9/F9-bis
- python3 - <<'PY' import pathlib p=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text() t=t.replace('- **Modèle fr-RSN (F8) — fait 21/12** : mots fermés ex
- FR-RSN F7-ter — MORPHOLOGIE FRANÇAISE ACTIVÉE DANS T2 FR SEULEMENT : T2 FR COUVERTURE 67,74 → 69,48 %, SÉMANTIQUE 44,09 → 44,14, TABLE 120 ; F1b 41,31 ET T2 EN 
- FR-RSN F9-ter — CACHE TABLES V2 FIABLE : INVALIDATION AUTOMATIQUE PAR SHA-256 DU CODE, ÉCRITURE ATOMIQUE, TOTAL À CHAUD 4,11 s POUR 10 460 PARAGRAPHES (×22,3 vs
- ARCHIVAGE SESSION FR-RSN 3e90c861 — F0→F9-TER/F7-TER LIVRÉS (32 TESTS, 10 PORTES CIBLÉES VERTES) ; ÉTAT TRANSFÉRÉ ET CLÔTURE ; PASSATION PRIORITÉ T2B (SESSION 8
- ARCHIVAGE — CORRECTION DU TABLEAU ROADMAP (LIGNE F 3 CELLULES) ET PASSATION T2 VISIBLE" -m "Ligne F du tableau des décisions humaines ramenée à 3 cellules ; lig
- ARCHIVAGE — CORRECTION DU TABLEAU ROADMAP (LIGNE F 3 CELLULES) ET PASSATION T2 VISIBLE" -m "Ligne F du tableau des décisions humaines ramenée à 3 cellules ; lig
- ARCHIVAGE — CORRECTION DU TABLEAU ROADMAP (LIGNE F 3 CELLULES) ET PASSATION T2 VISIBLE" -m "Ligne F du tableau des décisions humaines ramenée à 3 cellules ; lig

