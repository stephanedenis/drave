# Session 71aa6ae0 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `71aa6ae0-afc6-463b-9861-b2c5d8c73521` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 12:41 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 37 |
| Appels d'outils | 107 |
| Fichiers touchés | 8 |
| Commandes | 69 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min, contexte léger. **RÈGLE ANTI-DÉBORDEMENT** : ne lis aucun fichier > 100 lignes d'un coup ; utilise `grep`, `sed`, python.  OBJECTIF : audit final de cohérence et d'efficacité de la documentation vivante après la mise à jour du 18/12. Périmètre de lecture : `docs/` (hors `docs/archive/`), `reports/README.md`, `reports … [2875 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min, contexte léger. **RÈGLE ANTI-DÉBORDEME … [3155 caractères tronqués]

*107 appels d'outils.* Actions notables :

- bash — Inspect repo status and structure
- bash — Run documentation review tool
- bash — Check document size budgets
- bash — Run table gate script
- bash — Verify SVG schemas
- bash — Verify reports index consistency
- bash — Run all five tools with true exit codes
- bash — Count real files on disk
- bash — Check git history and reports directory
- bash — Inspect counting logic of review tool
- bash — Read index_reports tool first part
- bash — Check counter definitions and top-level disk counts
- bash — Count docs markdown and inspect reports README/INDEX
- bash — List living docs excluding glossary cards
- … et 82 autres

**Synthèse produite :**

⏵ 1. fait — 15 édits ciblés sur 8 fichiers + INDEX régénéré (9 fichiers) ; ~19 écarts relevés, corrigés ici ou listés ligne 6 ; toutes les commandes demandées RC=0 au dernier contrôle.
2. fichiers — AGENTS.md, reports/README.md, reports/INDEX.md (via index_reports.py), docs/pilotage/backlog/{A6.2-moe-local,N4-usage-sft,R21-memoire-travail-gist,R44-encodeur-visuel,dependances,index}.md ; aucun autre fichier édité par moi (en-cours, manques, roadmap-a, roadmap et A6.2 l.26 modifiés en parallèle par une autre session).
3. mesure — revue_documentation.py RC=0 (1163 fiche(s)/1641 JSON/162 doc(s)/113 porte(s)/8 chapitre(s) ; « ✅ tout passe ») ; taille_documents.py RC=0 (« ✅ tous les documents chargeables sont dans leur budget », reports/README 2 799/2 800 mots, T0 3 907/4 000) ; porte-tableaux.sh RC=0 (2 461 fichiers, 6 756 liens, page du 2026-12-18) ; verifier_schemas.py RC=0 (503 docs, 70 SVG, 2 sources) ; index_reports.py --verifier RC=0 (aucune sortie).
4. contrôle négatif — script maison : 506 fichiers, 5 730 liens, 70 ancres, 0 cassé ; verifie_backlog.py 50 fiches/68 arêtes/frontière 3, verifie_en_cours.py 1 771 mots, verifie_journal.py 76 j/466 sessions, tous RC=0 ; aucun fichier hors périmètre édité par moi, aucun nouveau document, aucun git add/commit ; INDEX régénéré par l'outil après ajout concurrent ; compteurs disque réels : 1 163 reports/*.md, 1 641 reports/*.json, 162 docs vivants (503 md hors archive − README − 336 cartes glossaire), 113 portes.
5. ce qui pourrait le rendre faux — arbre partagé modifié pendant l'audit (en-cours, manques, roadmap-a, roadmap, A6.2 l.26, reports/README l.113 + 4 fichiers non suivis a6.2-graine) : compteurs/diff peuvent encore bouger ; INDEX inclut la fiche non suivie rapport-a6.2-int4-graine-reelle.md ; « 162 docs » dépend de l'exclusion des 336 cartes ; int4 ÷10 seulement sur corpus de référence (robustesse FR/EN2 négative) ; 43,8 s vs 44,12 s ; cascade B13 issue de 2 fiches ; pas de passe complète des portes.
6. limites — écarts non corrigés (hors périmètre/datés) : en-cours.md l.19 « 1 868 mots »→1 771, l.47 « N4.11–N4.14 »→N4.11–15, l.48 « v14 pièces 1–3 »→1–4, l.62 43,8 s→44,12 s, l.78 A6.2 « ÷10 reste ouvert » périmé (int4 réf. atteint), l.59 « 162 (hors archive et README) » omet les cartes ; references-non-regression l.67 43,8 s ; roadmap-a l.5 résumé « ÷10 non atteinte » ; roadmap-b l.30 cascade 0,6130/0,7574 vs 0,9415/0,7539 ; roadmap-n résumé N4.9/N4.10 omet N4.11–15 et N6.3b3 confond MLP/token (b4) ; road
… [1169 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/README.md` | 0 | 6 |
| `AGENTS.md` | 0 | 4 |
| `docs/pilotage/backlog/A6.2-moe-local.md` | 0 | 6 |
| `docs/pilotage/backlog/N4-usage-sft.md` | 0 | 2 |
| `docs/pilotage/backlog/R21-memoire-travail-gist.md` | 0 | 1 |
| `docs/pilotage/backlog/R44-encodeur-visuel.md` | 0 | 1 |
| `docs/pilotage/backlog/dependances.md` | 0 | 3 |
| `docs/pilotage/backlog/index.md` | 0 | 2 |

### Commandes exécutées (échantillon)

- **T1** Inspect repo status and structure
- **T1** Run documentation review tool
- **T1** Check document size budgets
- **T1** Run table gate script
- **T1** Verify SVG schemas
- **T1** Verify reports index consistency
- **T1** Run all five tools with true exit codes
- **T1** Count real files on disk
- **T1** Check git history and reports directory
- **T1** Inspect counting logic of review tool
- **T1** Read index_reports tool first part
- **T1** Check counter definitions and top-level disk counts
- **T1** Count docs markdown and inspect reports README/INDEX
- **T1** List living docs excluding glossary cards
- **T1** Search key counters across living docs
- **T1** Check file lengths and run validators
- **T1** Read reports README first 100 lines
- **T1** Read reports README remainder and word count
- **T1** Read docs README
- **T1** Verify glossary count and 07 hub structure
- **T1** Check N6.7 numbers in reports
- **T1** Check A6.2 numbers in reports
- **T1** Check N4, v14, I13 numbers in reports
- **T1** Check v14 checkpoint and interlingua timing
- **T1** Read en-cours in full (99 lines)
- **T1** Read manques and backlog index
- **T1** Read roadmap in two chunks
- **T1** Run custom link and anchor checker on scope
- **T1** Search stale counters across living docs
- **T1** Search all fiche/JSON count variants
- **T1** Search interlingua counts and timings
- **T1** Check lengths and read roadmap A
- **T1** Read roadmap B and R
- **T1** Read roadmap N and dependencies
- **T1** Read backlog index tail and key fiches
- **T1** Verify hasard count and cascade numbers
- **T1** Check Rust proof report and interlingua durations
- **T1** Check en-cours bold, natif criteria, N4 fiche
- **T1** Search remaining living docs for key results
- **T1** Search backlog for stale result headers and references
- … et 29 autres

## 4. Mesures et résultats marquants

- **T1** `> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,`
- **T1** `docs/pilotage/backlog/A6.2-moe-local.md:14:**A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de base), pas les experts ([fiche](../../../reports/rapport-`
- **T1** `docs/pilotage/backlog/N4-usage-sft.md:20:**N4.11 (18/12)** : split **par donnée** (8 règles couvertes au train, 10 mots tenus exclus) : **73/80 exact (91,25 %)** sur E80, E160 138/160 (86,25 %), témoi`
- **T1** `docs/pilotage/backlog/N4-usage-sft.md:33:**N4.11 (18/12)** : la couverture des 8 règles + split par données (mots tenus) passe la porte **73/80 exact (91,25 %)** ; les contrôles négatifs échouent comm`
- **T1** `docs/pilotage/backlog/A8.0-portes-ppl.md:24:| [`porte-pont`](../../../tools/porte-pont.sh) | **113,0068 / 111,9225** ; falaise **+2,81 % / +25,35 %** |`
- **T1** `docs/pilotage/backlog/I10-interfaces.md:4:> **Ligne de roadmap** : I0.5 · **Résultat** : [`rapport-i10-interfaces.md`](../../../reports/rapport-i10-interfaces.md) — parité console/API 12/12, refus 4/4`
- **T1** `docs/pilotage/backlog/I12-adaptateurs-lourds.md:50:**Finitions 17/12** : bail d'expiration worker 300 s (`liberer_expires`, 8 tests), PBKDF2 50 000 itérations (×5, 27,2 ms, mise à niveau rotation/auth`
- **T1** `docs/pilotage/chantiers.md:93:| **B13 — le moteur de pensée** | penser est-il une recherche tracée sur des états pluriels ? | ✅ state store v0 + AC-3/alpha-bêta + **DRVF `thought`** + **banc anytime**`
- **T1** `docs/pilotage/plans-tarif.md:31:| **remisée** | **11:30 → 19:30** | 00:30 → 08:30 | **−50 %** (chat) / **−75 %** (raisonneur) | **tout le travail API** : l'agent DSH, le tagger, la distillation, les s`
- **T1** `docs/pilotage/roadmap-n-natif.md:18:| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 **Classique = défaut** : 3 niveaux 22/22, porte 99, miroir réel **28/64**, sur`
- **T1** `docs/pilotage/roadmap-n-natif.md:23:| **N6** | **les trois mondes** : corps RSN à deux identités, ports `v14`/`niveaux`/`langue`, bloc `preuve`, banc à trois colonnes | 🔬 **N6.1** sac exact/invariant `
- **T1** `docs/pilotage/roadmap-r-lecteur.md:57:| **R1.3** | **tokenisation** : octets ou BPE ; la décision est **mesurée**, pas doctrinale | ✅ **décidée : octets** (R13 close) | à octets égaux, français 2 grai`
- **T1** `docs/pilotage/roadmap.md:55:| **[N — le natif](roadmap-n-natif.md)** | DRVM, `drave-n0`, distillation, usage, échelle, **les trois mondes (N6)** | N6.1/N6.2/N6.3/N6.6f mesurés (preuve Python+Rust **42`
- **T1** `docs/pilotage/manques.md:21:  1,097 Go/jeton en RAM, HC 838,86 Mo/passe de 128) ; routage appris ÷2 vs top-2 ; int8 ÷8 vs`
- **T1** `docs/pilotage/manques.md:38:  littérature 10,67 %, externe 6,6 %) ; critère 50 % / F1 0,5 non atteint ; **N1 classique reste`
- **T1** `docs/pilotage/manques.md:50:  intégration ; **N6.7 clos** : OCR FR 0,477, pont sur 75 textes bruts 0,4753 vs 0,1520, campagne brute 75/76 stockée ; refus `OCR_VIDE` `4167db004ad76d13` diagnostiqué PDF`
- **T1** `docs/pilotage/en-cours.md:43:- **N1 neural — naturel 10× (17/12).** 45 000 paires, 1 000 val/test, 500 externes ; **24k : 13/61 (21,31 %), F1 0,474** ; 32k : 11/61, **F1 0,505**, littérature 10,67 %, `
- **T1** `docs/pilotage/en-cours.md:79:**N** : N1 neural corpus/contrastif (seuil 50 %/F1 0,5 non atteint) ; N2 porte propre 2,6835 et palier 1 v4 (34 M RoPE évalué, refusé R2) ; **N4.11 73/80**, **N4.12 robust`
- **T1** `docs/pilotage/natif-plan.md:19:| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **critère v3** (§ 6 ter) : 5 prompts × 3 graines, top-40/T=0,5, 200 o, UTF-8 `
- **T1** `docs/pilotage/natif-plan.md:170:(4 faits) : 99,4 %** ; bout en bout **N1 neural → N2 → N3 : 400/400 (100 %)** ; sans SFT : 0/50.`
- **T1** `docs/pilotage/natif-plan.md:178:**Critère pré-enregistré NON atteint** (exact ≥ 50 %, F1 ≥ 0,5) : corpus littéraire propre`
- **T1** `docs/pilotage/natif-plan.md:198:  32/300 (10,67 %), F1 0,380, externe 33/500 (6,6 %), F1 0,354, gabarits 99/96,5 %. **Critère 50 % exact / F1 0,5 non atteint** (F1 seul franchi à 32k) ; N1 classique r`
- **T1** `docs/theorie/glossaire/03-formats-quantification-encodage.md:17:quantifiés après coup ; elle tourne autour de 50-70 % de poids non nuls. Sert de`
- **T1** `docs/theorie/glossaire/05-flux-protocole-et-transport.md:74:16,1 ms (`docs/pilotage/roadmap.md:113`, `docs/colab-reparti.md:30`).`
- **T1** `docs/theorie/synthese/05-la-pensee-sans-verbaliser.md:45:| **apprendre un pont** | l'état mappé bat le mot (68,6 % contre 122,9 %) | la sortie prélinguistique **dit mieux** que le **jeton de sortie** `
- **T1** `docs/theorie/synthese/06-comment-savoir.md:57:| **le point de mesure** | la « décroissance » du 3 B — la couche 18, puis la profondeur 50 % — **deux fois le même jour** | comparer les modèles **à leur`
- **T1** `| [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** — **7 dhātu** dans `z` (R² +0,239, p 0,001, L30) ; table 14→7 bat 500 hasards dès L12 ; 14 atomes partiels |`
- **T1** `| [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — séparation des concurrents : adjacents **100 %**, absents **94,4 %**, séparés **4,4 %** ; filtre d'entités classique **88,3 %** à **118 jeto`
- **T1** `| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — format RSN v0 : 12/12 refus, 8/8 documents, encodeur 0,036 ms |`
- **T1** `| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — lexique élargi : 22 999 mots, couverture 90,4 % (vs 57,4 %), corr. 0,346 (vs 0,209), MRR 2,3× hasard, p 0,010 ; ridge MRR 0`
- **T1** `| [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md) | **N6.6** — banc trois colonnes : N 2,40 ; F τ 0,01/couv. 90,4 % ; M sac 8/8, preuve 42/42 |`
- **T1** `| [`rapport-a83e-lot.md`](rapport-a83e-lot.md) | **A8.3e** — lot aligné jeton : 61,9920 (Q8_0), 47,3769 (Q4_0), écart 0,00 % |`
- **T1** `| [`rapport-n1-surface.md`](rapport-n1-surface.md) | **N1** — surface réelle : 64 phrases, déterminisme 64/64, décodeur 61/64, **miroir 28/64** (négatif), invariance 5/11, rôles permutés 0/61 ; fuite `
- **T1** `| [`rapport-n1-neural.md`](rapport-n1-neural.md) | **N** — **N1 neural q28** : surface → `RSN1` 100 % aléatoire (1000/1000) / 99,28 % lexical (1382/1392) à lr 5e-5 16k ; 8k 99,2 / 96,4 % ; 5ᵉ gabarit `
- **T1** `| [`rapport-n1-neural-naturel.md`](rapport-n1-neural-naturel.md) | **N** — **N1 neural sur texte naturel** : F1 faits **0,295** (littérature 500) / **0,395** (61 réelles), exact 5,2–9,8 %, parse 95–99`
- **T1** `| [`rapport-lexique-consolide.md`](rapport-lexique-consolide.md) | **N6.3a** — lexique consolidé : artefact 0,86 Mo refusable (float16, sha256, Ȳ), jeu 30 k caché, 5 folds (corr 0,342 ; ridge λ=1 MRR `
- **T1** `| [`rapport-bloc-preuve.md`](rapport-bloc-preuve.md) | **N6.4** — bloc `preuve` : 42/42, 36/36 altérées, rejeu 42/42, refus nommés, 4,27 ms/preuve |`
- **T1** `| [`rapport-ocr-campagne.md`](rapport-ocr-campagne.md) | **R4.4** — OCR de masse : 1 232/1 232 traités, 285 succès (23,1 %), 947 erreurs nommées (646 pages < 50 car., 210 sans pages, 91 minuscules), 2`
- **T1** `| [`rapport-banc-rag.md`](rapport-banc-rag.md) | **R / Phase D** — banc RAG à gold : 50 questions « qui a écrit X ? », 3 répétitions 0 °C, 3 B — retrieval@3 70 %, réponse@1 60 %, citation@1 58 %, fidé`
- **T1** `| [`rapport-modele-local.md`](rapport-modele-local.md) | **B / Phase C** — modèle local 3–7 B : Qwen2.5-3B-Instruct 23/24 (95,8 %) et 10/10 au banc dur à 126 tok/s, 7B 23/24 et 10/10 à 71 tok/s, 0,5B `
- **T1** `| [`rapport-recherche-quotidien.md`](rapport-recherche-quotidien.md) | **R/D — Phase A** : bibliothèque interrogeable — 7 335 textes distincts / 16 563 fichiers (9 228 copies, hash), 299 329 termes, B`
- **T1** `| [`rapport-base-reelle.md`](rapport-base-reelle.md) | **B13** — base honnête : `--reel`, 452 phrases, POS 88,91 %, F1 79,06 % |`
- **T1** `- **18/12** — N4.11 [`rapport-n4-11-couverture-regles.md`](rapport-n4-11-couverture-regles.md) (**73/80 exact, 91,25 %** sur mots tenus, 8 règles couvertes) ; N4.12 [`rapport-n4-12-robustesse.md`](rap`
- **T1** `80:| **186 docs `fra`** | 186 | 3 798 | 330 488 | 219 947 | **11 690** | 3,54 % | 5,31 % | 5 576 | **0,4770** | 0,1529 | **0,0001** |`
- **T1** `81:| **76 contenus uniques** | 76 | 1 270 | 115 145 | 75 375 | **3 894** | 3,38 % | 5,17 % | 1 888 | **0,4848** | 0,1512 | **0,0001** |`
- **T1** `4:> **Chiffre** : **75/76 succès** (98,68 %), **1 refus** `OCR_VIDE`, **1 230 pages**, **2 650 025 caractères**, **2 753 315 octets**, **799,343 s** de temps mural ; somme des durées documents **3 949`
- **T1** `45:- Sortie : `work/n6-7-ocr-brut-campagne/<id>.txt` (75 fichiers) + `work/n6-7-ocr-brut-campagne/manifeste.json` (76 documents : 75 `ok` + 1 `refus`, workers, contrôle négatif, stabilité) ; 2,9 Mo.`
- **T1** `37:- Le chiffre brut de campagne **0,4753** est quasi identique au chiffre sur termes top-600 **0,4770** (−0,17 pt, −0,36 %), légèrement sous les 76 uniques **0,4848** (−0,95 pt), et **7,28 pts sous l`
- **T1** `52:Le refus `OCR_VIDE` de la campagne est **confirmé et diagnostiqué** : `4167db004ad76d13` n'est pas un scan de texte mais un PDF vectoriel de 3 689 pages carrées 27×27 pt contenant des icônes/glyphe`
- **T1** `2:- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**`
- **T1** `6:- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 %, chute confirmée) ; poids d'experts aléatoires → PPL **62,6681** (+94,05 %) ; déterminisme quantification écart 0 ; référence f32`
- **T1** `7:- **Ce qui pourrait le rendre faux** : marge qualité de int4_g32 faible (32,4768 vs 32,618152, soit 0,43 % ; IC95 ΔNLL inclut 0) ; un seul corpus, une seule graine, 1 024 jetons de test ; PPL en bou`
- **T1** `18:- **qualité** : PPL test ≤ **1,01 × 32,2952 = 32,618152** ;`
- **T1** `2:- **Chiffre** : A (`--seed 7`, anglais) `int4_g32` PPL **32,4768** (réf f32 **32,2952**, +0,56 %, ≤ seuil 32,618152), flux **727 920 o/jeton** (÷12,8 vs top-2 9 317 376, ÷51,2 vs dense) → **porte AT`
- **T1** `5:- **Contrôle négatif** : `int2_g32` PPL **35,4535** (+9,78 %) en A et **5,5495** (+41,37 %) en B, toutes deux > seuil du run → **chute confirmée** ; poids aléatoires PPL 62,6681 (A) / 26,0807 (B) ; `
- **T1** `6:- **Ce qui pourrait le rendre faux** : marge A faible (0,43 % avant seuil) ; échec B fragile (ΔNLL +0,01631, IC95 [−0,00007 ; +0,03414] inclut 0) ; `--seed` n'a pas modifié la politique (initialisat`
- **T1** `48:| A | `data/corpus_en_val.txt` | 7 | 32,2952 | 32,618152 | 32,4768 | +0,56 % | 727 920 | 12,8000 | 51,20 | oui | oui | **oui** | 35,4535 | oui |`
- **T1** `49:| B | `data/corpus_fr_val.txt` | 20261218 | 3,9254 | 3,964654 | 3,9899 | +1,64 % | 727 920 | 12,8000 | 51,20 | **non** | oui | **non** | 5,5495 | oui |`
- **T1** `57:- **B (autre corpus, français)** : qualité **3,9899 > 3,964654** (+1,64 %, ΔNLL +0,01631,`
- **T1** `2:- **Chiffre** : `wikitext2_test.txt` `int4_g32` PPL **29,0286** (réf f32 **28,5767**, +1,58 %, **> seuil 28,862467**), flux **727 920 o/jeton** (≤ 931 737,6, ÷12,8 vs top-2) → qualité NON, flux OUI `
- **T1** `5:- **Contrôle négatif** : `int2_g32` PPL **30,0141** (+5,03 % vs réf, > 28,862467) sur W et **26,7908** (+11,96 %, > 24,167684) sur E → **chute confirmée dans les deux cas** ; poids aléatoires PPL 65`
- **T1** `16:  ÷12,8 vs top-2 ; échec qualité sur `data/corpus_fr_val.txt` à +1,64 %) tient-elle`
- **T1** `48:  (PPL int4 29,0286 > seuil 28,862467, +1,58 %, flux OK 727 920 ≤ 931 737,6) ;`
- **T1** `64:| W | `data/wikitext2_test.txt` | 28,5767 | 28,862467 | 29,0286 | +1,58 % | 727 920 | 12,8000 | 51,20 | **non** | oui | **non** | 30,0141 | oui |`
- **T1** `65:| E | `data/corpus_en.txt` | 23,9284 | 24,167684 | 24,3462 | +1,75 % | 727 920 | 12,8000 | 51,20 | **non** | oui | **non** | 26,7908 | oui |`
- **T1** `68:  (+1,58 %, ΔNLL +0,01569, IC95 [−0,00348 ; +0,03589]) → **PORTE_NON_ATTEINTE_QUALITE** ;`
- **T1** `75:  **24,3462 > 24,167684** (+1,75 %, ΔNLL +0,01731, IC95 [−0,00760 ; +0,03958])`
- **T1** `21:apprise top-1 (**32,2952**), avec ΔNLL apparié et IC bootstrap 95 % (1 000 tirages). La`
- **T1** `65:| controle_f32_appris_top1 | f32 | 1 | 4 658 688 | 2,00 | 8,00 | **32,2952** | 0,00 % | oui | non | non |`
- **T1** `69:| int8_par_tenseur_appris_top1 | int8/tenseur | 1 | 1 164 792 | 7,9992 | 31,9967 | **32,0441** | −0,78 % | oui | non | **OUI** |`
- **T1** `70:| int8_par_expert_appris_top1 | int8/expert | 1 | 1 164 792 | 7,9992 | 31,9967 | 32,3426 | +0,15 % | oui | non | **OUI** |`
- **T1** `73:| int2_par_tenseur_appris_top1 | int2 | 1 | 291 288 | 31,9868 | 127,9473 | 57,8537 | +79,14 % | non | non | non |`
- **T1** `104:   de 0,993 et une perplexité 32,30 (oracle top-1 : 32,39 ; oracle top-2 : 35,99).`
- **T1** `1:# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus`
- **T1** `2:> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).`
- **T1** `7:> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregistrement.md`, sha256 `ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf`
- **T1** `117:| **Global E80** | **73/80 = 91,25 %** | **73/80 = 91,25 %** | 7 échecs, tous sur mots accentués (`forêt`, `désert`, `île`) |`
- **T1** `146:- **Porte atteinte** sur ce split par donnée : **73/80 = 91,25 % exact** (≥ 80 % pré-enregistré),`
- **T1** `2:> **Chiffre** : bras A (capacité 34 M, 800 pas) **66/80 exact (82,50 %)**, préfixe 66/80 ; bras B (stabilité 142 M, 1 200 pas) **70/80 exact (87,50 %)**, préfixe 70/80 ; sur E80 (80 paires) ; référe`
- **T1** `20:graine 1 : **73/80 exact (91,25 %)** sur E80 ; porte pré-enregistrée **≥ 80 % exact (≥ 64/80)**.`
- **T1** `85:| Bras A — capacité 34 M, 800 pas | 66/80 | 82,50 % | 66/80 | 82,50 % | ✅ atteinte |`
- **T1** `86:| Bras B — stabilité 142 M (q28), 1 200 pas | 70/80 | 87,50 % | 70/80 | 87,50 % | ✅ atteinte |`
- **T1** `87:| Référence N4.11 — q28 142 M, 800 pas | 73/80 | 91,25 % | 73/80 | 91,25 % | ✅ atteinte |`
- **T1** `123:- **Bras A (capacité 34 M, 800 pas)** : 66/80 exact (82,50 %), préfixe 66/80 — porte atteinte.`
- **T1** `124:- **Bras B (stabilité 142 M, 1 200 pas)** : 70/80 exact (87,50 %), préfixe 70/80 — porte atteinte.`
- **T1** `125:- **Comparaison à la référence N4.11** (73/80, 91,25 %) : bras A 66/80 (écart -7 item(s), marge +2 au-dessus du seuil 64/80) ; bras B 70/80 (écart -3 item(s), marge +6 au-dessus du seuil 64/80). B`
- **T1** `1:# N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80`
- **T1** `2:> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence N4.11 73/80 (91,25 %), gain +5 items ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (`
- **T1** `28:| N4.13, E80 (critère) | 80 | **78/80 (97,50 %)** | **78/80 (97,50 %)** |`
- **T1** `30:| Référence N4.11, E80 | 80 | 73/80 (91,25 %) | 73/80 (91,25 %) |`
- **T1** `9:**Verdict** : `POSITIF_N4_14_SEED2` — E80 seed=2 = **73/80 (91.25 %)**, E160 =`
- **T1** `10:146/160 (91.25 %), seuil pré-enregistré 64/80.`
- **T1** `23:- E80 : seed=2 73/80 (91.25 %) vs seed=1 78/80`
- **T1** `25:- E160 (indicatif) : seed=2 146/160 (91.25 %) vs seed=1`
- **T1** `27:- Préfixe E80 seed=2 : 73/80 (91.25 %).`
- **T1** `53:- Comparaison seed=1 : 78/80 (97,50 %), positif N4.13 ; seed=2 ci-dessus.`
- **T1** `70:N4.14 seed=2 : POSITIF_N4_14_SEED2 — E80 73/80 (91.25 %), base 0/80, fuite 0, seed=1 78/80 ; deux seeds seulement, pas preuve multi-seed complète.`
- **T1** `4:- **Chiffre** : exact(E80) moyenne = **75.00/80** (93.75 %), écart-type (échantillon) 2.55, min 72/80, max 78/80 ; exact(E160) moyenne = 146.60/160 (91.62 %), écart-type 4.22, min 142/160, max 153/1`
- **T1** `24:| 1 | 1/0 | 78/80 (97.50 %) | 153/160 (95.62 %) | N4.13 (tools/sft_natif.py, évaluation existante) |`
- **T1** `25:| 2 | 2/2 | 73/80 (91.25 %) | 146/160 (91.25 %) | N4.14 (tools/n4_seed2.py, évaluation existante) |`
- **T1** `32:| E80 | 80 | 75.00/80 | 2.55 (2.28) | 93.75 % | 72/80 – 78/80 |`
- **T1** `33:| E160 | 160 | 146.60/160 | 4.22 (3.77) | 91.62 % | 142/160 – 153/160 |`
- **T1** `4:> **Chiffre** : 3 articles DUDH français : **150** mots adaptateur pour **146** tokens décomposeur, **146 appariés, 0 manquant, 4 en trop** (désalignement symétrique **1,351 %**, couverture des lett`
- **T1** `5:> **Mesure** : art. 1 34/34 appariés (0 %) · art. 2 99 vs 95, 95 appariés, 4 en trop (2,062 %, lettres 96,85 %) · art. 3 17/17 (0 %) ; couverture caractères 81,18 % / 78,97 % / 76,00 % ; `SEPARATEUR`
- **T1** `38:| **total** | **150** | **146** | **146** | **0** | **4** | **1,351 %** | **79,19 %** | **97,77 %** |`
- **T1** `62:| **total** | **148** | **146** | **2** | **0,680 %** | **79,19 %** | **97,77 %** |`
- **T1** `4:> **Verdict (chiffre)** : ✅ **proxy mesuré sur 3 articles DUDH français (150 états × 5 folds moyennisés)** — calibration chef : couverture **0,8053**, inconnu **0,1947**, confiance **0,2340** (lexiq`
- **T1** `5:> **Mesure** : `python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14` → `reports/proxy-v14-chef.json` strict relu, `work/proxy-v14/predictions-chef-dudh.npz` (5×150×14`
- **T1** `6:> **Dispositif** : états natifs fins-de-mots `work/adaptateur-v14/etats-fins-mots-dudh.npz` (150×384, sha256 vérifié) → chef `reports/chef-v14-mlp-torch.npz` + `.meta.json` rechargé en numpy sans to`
- **T1** `17:1. **états natifs fins-de-mots** : `X` (150×384) déjà calculé par l'adaptateur (pièce 2), mots et drapeaux`
- **T1** `21:   normalisées, renormalisée (150×14, sommes 1,0, 10–13 atomes non nuls par mot) ;`
- **T1** `54:| poids permutés (atomes, graine 0) | 150×14 normalisées, 10–13 atomes non nuls, 1 argmax distinct, confiance 0,2857, écart max vs référence 0,5460, corr. profil vs lexique −0,0905, MRR 0,0911 → **`
- **T1** `55:| poids aléatoires (graine 1, σ=0,1) | 150×14 normalisées, 11–14 atomes non nuls, 13 argmax distincts, confiance 0,0777, écart max 0,5149, corr. profil +0,0325, MRR 0,1039 → **non trivial et diverg`
- **T1** `22:| **C5 Panini hub** | [`panini_hub.py`](../tools/interactions/panini_hub.py) | index 3 303 o reconstruit/vérifié, 6 requêtes [4,2,1,1,2,0], 24 projections 100 % fidèles, export 4 046→4 233 o (**non`
- **T1** `- Checkpoint : `reports/chef-v14-mlp-torch.npz` — 509505 octets, 127750 flottants de poids (25 550 par fold × 5) + 3840 de scalers ; sha256 `330c22d7baa9a59a1fb2f0074c1a6759d6e0f31f8047859997897e3655b`
- **T1** `reports/rapport-parcimonie-imposee.md:32:| 0,1 % | 343,8 M (−2,6 %) | 19,5750 | 1,02× |`
- **T1** `reports/rapport-gpu-scores.md:52:| **262 144** | 243,82 ms | **6,09 ms** | **40,0×** | 2,25e-7 |`
- **T1** `journal/sessions/4e786d3f-0b66-4b23-8dc4-b452bc383bea/rapport.md:138:- **T1** `@@ -244,12 +250,14 @@ chiffre maintenant aussi ce régime — 4,81 tok/s prévus contre 5,4 mesurés.``
- **T1** `journal/sessions/3d5618a0-4e3a-45bb-943d-a72c753fb7da/digest.md:1963:- `:50-52` — «| 4 096 | 3,88 ms | **0,12 ms** | **31,6×** | 1,60e-7 | [...] | **262 144** | 243,82 ms | **6,09 ms** | **40,0×** | 2`
- **T1** `journal/sessions/3d5618a0-4e3a-45bb-943d-a72c753fb7da/digest.md:2552:**parcimonie-imposee.md** — :5 « deux jeux de 1 024 tokens » · :10 « charge de 8 à 14 » · :17 « 0,00 % d'activations nulles » · :28`
- … (tronqué)

