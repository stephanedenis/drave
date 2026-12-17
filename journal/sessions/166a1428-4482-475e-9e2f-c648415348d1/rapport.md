# Session 166a1428 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `166a1428-4482-475e-9e2f-c648415348d1` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:11 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 47 |
| Appels d'outils | 59 |
| Fichiers touchés | 2 |
| Commandes | 48 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~35 min : faire passer les budgets de contexte suivants sous leur plafond SANS perte d'information utile ni casse des liens.  CONTRAINTES ABSOLUES : ne touche jamais AGENTS.md, docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, journal/, backlog/ ; aucun git add/commit/push. … [2783 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [3063 caractères tronqués]

*59 appels d'outils.* Actions notables :

- bash — Measure document word counts
- read
- bash — Inspect tools and reports index
- bash — Check neural fiches and validation scripts
- bash — Run baseline validations
- bash — Check git status and rest of revue script
- bash — Read word count tool and raw counts
- bash — Find existing related docs for content move
- bash — Count words of all methode docs
- bash — Inspect context/method docs for content routing
- bash — Read linked docs for resource details coverage
- bash — Find agent-local documentation coverage
- bash — Locate existing coverage of measured resource details
- bash — Read mission and relations docs for philosophy coverage
- … et 38 autres

**Synthèse produite :**

⏵ Bilan final des réductions et validations

\## Mots avant → après

| fichier | avant | après | budget / cible |
|---|---:|---:|---|
| `reports/README.md` | 4758 | **2693** | ≤ 2800 (idéal 2500–2700) ✅ |
| `docs/README.md` | 1087 | **956** | ≤ 1000 (idéal ≤960) ✅ |
| `docs/theorie/carte.md` | 1117 | **1060** | ≤ 1100 (idéal ≤1060) ✅ |
| `docs/methode/ressources.md` | 1196 | **946** | ≤ 1000 (idéal 900–950) ✅ |
| `docs/methode/continuite.md` | 1158 | **947** | cible ≤ 950 ✅ |
| `docs/methode/contexte.md` | 1010 | **934** | cible ≤ 950 ✅ |

**T0 résiduel (en-cours inchangé)** : AGENTS 1178 + en-cours 1997 + max `docs/methode/*.md` 947 (`continuite.md`) = **4122 mots** > 4000.
Somme AGENTS + en-cours + `ressources.md` = **4121 mots**.
Seuil pour que le main fasse passer T0 ≤ 4000 : **en-cours ≤ 1875 mots** (le plancher du max `methode` est 886, `chantier-autonome.md`, non autorisé).

\## Condensations et regroupements

- **`reports/README.md`** : en-tête, navigation, hub `07-mesures-couche-commune.md` (168 mesures/10 parties) et `INDEX.md` conservés. Le tableau des fiches passe de **245 à 88 lignes** condensées, incluant toutes les fiches récentes et les quatre entrées N/N1 neural (`rapport-modele-natif-3-niveaux.md`, `rapport-n1-surface.md`, `rapport-n1-neural.md`, `rapport-n1-neural-naturel.md`). Les autres fiches sont regroupées en **8 familles** (bilans, produit B13, pensée/L, audits/cache/outillage, coordination/états, N2 PPL, Panini/atomes/CIC, OCR/corpus/DRVM) renvoyant vers `INDEX.md`. La section « données brutes » et ses liens JSON sont conservés.
- **`docs/README.md` / `docs/theorie/carte.md`** : libellés et verdicts resserrés, tous les liens et chiffres clés conservés.
- **`docs/methode/ressources.md`** : règles et commandes critiques conservées ; détails déjà couverts par `plan-travail.md` § 10, `llm-externe.md`, `plans-tarif.md`, `rapport-deepseek.md`, `mission.md`, `roadmap.md`, avec lien ajouté vers `rapport-semantique.md` pour les mesures du protocole.
- **`continuite.md` / `contexte.md`** : condensations internes ; contrat de prompt (7 points), rapport 10 lignes, discipline `en-cours` (11 règles) et protocole de chargement (7 étapes) intégralement conservés.

\## Validations

- `python3 tools/verifier_liens.py` : ✅ 6497 liens relatifs résolvent.
- `bash tools/porte-tableaux.sh` : ✅ 2394 fichiers, tableaux et liens valides, page vivante datée du dernier commit.
- `bash tools/porte-document.sh` : ✅ porte document verte.
- `python3 tools/revue_doc
… [517 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/ressources.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Measure document word counts
- **T1** Inspect tools and reports index
- **T1** Check neural fiches and validation scripts
- **T1** Run baseline validations
- **T1** Check git status and rest of revue script
- **T1** Read word count tool and raw counts
- **T1** Find existing related docs for content move
- **T1** Count words of all methode docs
- **T1** Inspect context/method docs for content routing
- **T1** Read linked docs for resource details coverage
- **T1** Find agent-local documentation coverage
- **T1** Locate existing coverage of measured resource details
- **T1** Read mission and relations docs for philosophy coverage
- **T1** Count words per section of smaller docs
- **T1** Count words in trimmed docs/README
- **T1** Condense carte.md and count words
- **T1** Further trim carte.md
- **T1** Check NVLink report coverage
- **T1** Check coverage of semantic protocol rank details
- **T1** Count words in ressources.md
- **T1** Trim ressources.md toward 950 words
- **T1** Final word trim on ressources.md
- **T1** Analyze reports README row word counts
- **T1** View recent section rows in reports README
- **T1** View remaining rows sections
- **T1** Check tools referencing reports README or neural fiches
- **T1** Write condensed reports README and count words
- **T1** Check links and tables after edits
- **T1** Measure document budgets after edits
- **T1** Run links and tables validation
- **T1** Run revue and porte document
- **T1** Trim reports README under ideal 2700
- **T1** Measure sections of continuite and contexte
- **T1** Condense contexte.md under 950 words
- **T1** Condense continuite.md under 950 words
- **T1** Re-check continuite section sizes
- **T1** Further condense continuite.md
- **T1** Recount continuite sections
- **T1** View current continuite.md
- **T1** Trim continuite.md to target under 950
- … et 8 autres

## 4. Mesures et résultats marquants

- **T1** `| [rapport-0x2840-global.md](rapport-0x2840-global.md) | `0x2840` est global : 6 lectures identiques (2 canaux × 3 offsets) |`
- **T1** `| [rapport-a2.6-bande-experts.md](rapport-a2.6-bande-experts.md) | A2.6 — la bande des experts : 7,0 Go/s à 8 fils, saturation à 8, PPL 37,2013 invariante |`
- **T1** `| [rapport-a2.6-branchement.md](rapport-a2.6-branchement.md) | A2.6 — la règle des experts est branchée (trace sous opt-in) : 1,10 Go/jeton, 6,99 Go/s, 156,9 ms → VRAM |`
- **T1** `| [rapport-a80-porte-delais.md](rapport-a80-porte-delais.md) | A8.0 — `porte-delais` épingle la PPL : 59,0790 à 0 et 50 ms |`
- **T1** `| [rapport-a80-porte-pont.md](rapport-a80-porte-pont.md) | A8.0 — `porte-pont` épingle sa PPL et sa falaise : 113,0068 / 111,9225, +2,81 % / +25,35 % |`
- **T1** `| [rapport-a83-defaut.md](rapport-a83-defaut.md) | A8.3 — le défaut place+perte n'est pas neutre : les portes épinglées bougent de −5,9 % à +19,5 % |`
- **T1** `| [rapport-a83a-coupe.md](rapport-a83a-coupe.md) | A8.3a — `porte-coupe` : le régime 1 % écrase la variance du point de coupe |`
- **T1** `| [rapport-a83a-flux.md](rapport-a83a-flux.md) | A8.3a — `porte-flux` : le régime 1 % a ses propres références |`
- **T1** `| [rapport-a83a-pont.md](rapport-a83a-pont.md) | A8.3a — `porte-pont` : le régime 1 % change la falaise |`
- **T1** `| [rapport-a83d-lot-threads.md](rapport-a83d-lot-threads.md) | A8.3d — le lot n'est pas les threads : l'écart de 1,90 % survit à 1 thread |`
- **T1** `| [rapport-a83e-lot.md](rapport-a83e-lot.md) | A8.3e — le lot est aligné sur le jeton : l'écart de 1,90 % venait de deux différences de chemin |`
- **T1** `fragment répété (`**the` : **90 %** puis **98 %** des mots), un **délai inter-token** qui monte`
- **T1** `(11 ms → 81 s).`
- **T1** `| `nvme_raid` | 1 IO lourde, **33 Gio libres** | — | `/home/stephane/IA` (RAID0 4×238 G) — presque plein |`
- **T1** `| **remisée** | **11:30 → 19:30** | 00:30 → 08:30 | **−50 %** (chat) / **−75 %** (raisonneur) | **tout le travail API** : l'agent DSH, le tagger, la distillation, les sorties |`
- **T1** `| natif, 31,63 M / 610 | **4,40 %** (3/3) — le meilleur écart |`
- **T1** `| natif, 610/20 | 3,71 % à 500 pas, **1,29 %** à 750, **−0,49 %** à 1 000 |`
- **T1** `| natif, 910/30 | contrôle **+0,23 %** (1/3) : l'effet se dilue |`
- **T1** `| masque calibré | 0,02 % à 4,04 M, 0,15 % à 10,70 M : pas de gain établi |`
- **T1** `données** (31,63 M / 310 : 0,27 % ; 31,63 M / 610 : 4,40 %).`
- **T1** `docs/implantation/convertisseur.md:52:| MXFP4 (gpt-oss-120b, 4 tenseurs) | **12,0 – 17,9 %** |`
- **T1** `docs/implantation/contexte-long.md:20:| gpt-oss-120b | 131 072 | 4 096 | ×32 | ×8 au-delà du déclaré → extrapolation |`
- **T1** `docs/implantation/contexte-long.md:35:gpt-oss-120b (8 têtes KV × 64 dim × 2) :`
- **T1** `# NUMA : +47 % de décodage quand les experts sont en RAM (mesuré).`
- **T1** `docs/archive/biologie-pour-drave.md:442:| **E4** | **balance excitation/inhibition** : contrainte de signe (80/20) | la séparation E/I est-elle un levier de stabilité ? | **FAIT, et RÉFUTÉ** (côté ent`
- **T1** `docs/archive/roadmap-detail-2026-10-29.md:433:    **33/33** paires invariantes, perft échecs/dames, mats, dames 20/20, politique 79,7 %).`
- **T1** `docs/archive/roadmap-detail-2026-10-29.md:451:  (perft échecs/dames, morpion exact, **3/3** mats, dames **20/20**, politique **79,7 %**, invariance **5/5**), B7`
- **T1** `docs/methode/ressources.md:31:- **CPU** : 2 sockets × 10 cœurs × 2 SMT = **40 threads logiques** ; les frères SMT sont`
- **T1** `docs/pilotage/roadmap.md:53:| **N — le natif** | DRVM, `drave-n0`, distillation, usage, échelle, **les trois mondes (N6)** | 🔬 **N6.1** : le corps à deux identités (sac **8/8**, ordre **8/8**, `inconn`
- **T1** `docs/pilotage/roadmap.md:177:| **B6** | la logique dans la pensée : règles, recherche, cartes, invariance | ✅ | aucune — perft, **3/3** mats, dames **20/20**, cartes **79,7 %** |`
- **T1** `docs/archive/programme-recherche.md:62:| Carte FPGA | PE vérifié sur 309 020 événements réels, synthétisé (176 ALMs, 0 DSP), lecteur DDR3 vérifié de bout en bout |`
- **T1** `docs/archive/roadmap-detail-2026-10-29.md:296:| B9.3 | **La distillation** : `route` sur GPU, contrôle par permutation | ✅ **mesuré — transition 9,23–9,96 M** | 4,04 M négatif ; 9,23 M transitoire ; *`
- **T1** `docs/archive/roadmap-detail-2026-10-29.md:312:à 9,96 M, 10,70 M, 16,02 M et 22,54 M** (1,76 %, 1,65 %, 1,92 %, 1,74 %). Le **masque calibré** à`
- **T1** `16:nvidia-smi nvlink -s : 25,781 Go/s par lien et par sens`
- **T1** `nvidia-smi nvlink -s : 25,781 Go/s par lien et par sens`
- **T1** `Turing, 16 Go de VRAM chacun : **32 Go au total**, et 25,78 Go/s entre les deux`
- **T1** `> « **les poids restent sur le GPU**. Mesuré : PCIe x8 6,5 Go/s contre 380 Go/s en`
- **T1** `> lecture locale et 20 Go/s sur CPU. Déplacer les poids à chaque jeton coûterait`
- **T1** `**+6 % seulement** sur gpt-oss-120b MXFP4, avec la mention « à ne pas activer par`
- **T1** `du moteur l'annonce lui-même (« `[tête 4 bits] … 0 Mo` »). Les GPU sont au repos`
- **T1** `| VRAM locale (poids résidents) | 380 Go/s | 7 ms/jeton | 10 ms/jeton |`
- **T1** `| lecture CPU (RAM) | 20 Go/s | 133 ms/jeton | 195 ms/jeton |`
- **T1** `| **bus PCIe (x8 mesuré)** | 6,5 Go/s | **411 ms/jeton** | **599 ms/jeton** |`
- **T1** `| disque dur 12 To (ROTA, non caché) | ~200 Mo/s | **13,3 s/jeton** | 19,5 s/jeton |`
- **T1** `au-dessus du plancher PCIe** — il n'est pas limité par la mémoire (133 ms/jeton à`
- **T1** `20 Go/s), mais par le **calcul de déquantification + produit scalaire**.`
- **T1** `reports/rapport-semantique.md:127:- **Étage A** : 31,97 M, seq 256, lot 8/rang, GPU 65–78 %, ~80 s pour 300 pas.`
- **T1** `reports/rapport-semantique.md:128:- **Étage B** : 64,39 M (deux bases), GPU ~61 %, ~160 s pour 200 pas.`
- **T1** `docs/methode/ressources.md:41:  deux bases), 65–78 % de GPU, seq 256, lot 8/rang, un fil CPU par rang.`
- **T1** `docs/implantation/strategies-fpga.md:231:**3,61 Mo** est la variante 11,3 M à 6 000 pas, seq 256 ; le point de contrôle 11,8 M à fenêtre`
- **T1** `| [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — la **séparation des concurrents** décide : adjacents **100 %**, absents **94,4 %**, séparés **4,4 %** ; un **filtre d'entités** classique fa`
- **T1** `| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — le format RSN v0 : **12/12** refus, 8/8 documents, corps **2,5×** le texte, encodeur **0,036 ms** ; le sidecar, pas encore la porte |`
- **T1** `| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — le lexique élargi : **22 999** mots, couverture **90,4 %** (contre 57,4 %), corr. **0,346** (contre 0,209), MRR **2,3×** le`
- **T1** `| [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md) | **N6.6** — le banc à trois colonnes : N (PPL 2,40, `mots` 0,0190), F (τ 0,01, couverture 90,4 %), M (sac 8/8, ordre 8/8, preuve 42/42`
- **T1** `| [`rapport-a83e-lot.md`](rapport-a83e-lot.md) | **A8.3e** — le lot est **aligné sur le jeton** : lots 1/2/4/8 = **61,9920** (Q8_0), **47,3769** (Q4_0), écart **0,00 %** (deux causes de chemin) ; réfé`
- **T1** `| [`rapport-n1-surface.md`](rapport-n1-surface.md) | **N1** — la surface réelle : 64 phrases, déterminisme 64/64, décodeur 61/64, **miroir 28/64** (négatif), invariance 5/11, rôles permutés 0/61 ; fui`
- **T1** `| [`rapport-n1-neural.md`](rapport-n1-neural.md) | **N** — **N1 neural q28** : surface → `RSN1` 100 % aléatoire (1000/1000) / 99,28 % lexical (1382/1392) à lr 5e-5 16k ; 8k 99,2 / 96,4 % ; 5ᵉ gabarit `
- **T1** `| [`rapport-n1-neural-naturel.md`](rapport-n1-neural-naturel.md) | **N** — **N1 neural sur texte naturel** : F1 faits **0,295** (littérature 500) / **0,395** (61 réelles), exact 5,2–9,8 %, parse 95–99`
- **T1** `| [`rapport-lexique-consolide.md`](rapport-lexique-consolide.md) | **N6.3a** — le lexique **consolidé** : artefact **0,86 Mo** refusable (float16, sha256, Ȳ), jeu 30 k caché, **5 folds** (corr 0,342 ;`
- **T1** `| [`rapport-bloc-preuve.md`](rapport-bloc-preuve.md) | **N6.4** — le bloc `preuve` : **42/42**, **36/36** altérées, rejeu **42/42**, refus nommés, **4,27 ms** par preuve |`
- **T1** `| [`rapport-ocr-campagne.md`](rapport-ocr-campagne.md) | **R4.4** — l'OCR de masse du dossier vivant : **1 232/1 232** traités, **285 succès** (23,1 %), **947 erreurs** nommées (646 pages < 50 car., 2`
- **T1** `| [`rapport-banc-rag.md`](rapport-banc-rag.md) | **R / Phase D** — le banc RAG à gold : **50** questions « qui a écrit X ? », 3 répétitions à 0 °C, 3 B — **retrieval@3 70 %**, **réponse@1 60 %**, **ci`
- **T1** `| [`rapport-modele-local.md`](rapport-modele-local.md) | **B / Phase C** — le modèle local 3–7 B : **Qwen2.5-3B-Instruct 23/24 (95,8 %) et 10/10 au banc dur à 126 tok/s**, 7B 23/24 et 10/10 à 71 tok/s`
- **T1** `| [`rapport-recherche-quotidien.md`](rapport-recherche-quotidien.md) | **R/D — Phase A** : la bibliothèque interrogeable — **7 335** textes distincts derrière **16 563** fichiers (9 228 copies, hash),`
- **T1** `| [`rapport-base-reelle.md`](rapport-base-reelle.md) | **B13** — la base honnête : `--reel`, 452 phrases, POS 88,91 %, F1 79,06 % |`
- **T1** `| [`rapport-atomes-niveaux.md`](rapport-atomes-niveaux.md) | **Panini** — la table 14 atomes × 8 |`
- **T1** `| [`rapport-pos-ponctuation.md`](rapport-pos-ponctuation.md) | **B13** — PONCT : POS **85,75 %**, miroir |`
- **T1** `| [`rapport-pensee-ultra-rare.md`](rapport-pensee-ultra-rare.md) | **B13** — l'information ultra-rare : utile 0,1 % |`
- **T1** `| [`rapport-pensee-rare.md`](rapport-pensee-rare.md) | **B13** — l'information rare : utile 10 % |`
- **T1** `| [`rapport-pensee-rupture.md`](rapport-pensee-rupture.md) | **B13** — la rupture : 90 % d'erreur |`
- **T1** `| [`rapport-pensee-stochastique.md`](rapport-pensee-stochastique.md) | **B13** — la porte stochastique : 80 % |`
- **T1** `(`**the` : **90 %** puis **98 %** des mots), **délai inter-token** qui monte (11 ms → 81 s).`
- **T1** `80	**Un pas de plus de 30 min sans résultat est suspect** (hors job de fond) : fragment répété (`**the` : **90 %**`
- **T1** `81	puis **98 %**), **délai inter-token** qui monte (11 ms → 81 s).`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : budget de contexte · documents chargeables     mots lignes  cat budget  document     7852    431   T1   9000  docs/pilotage/roadmap.md     5999    597 DATÉ      0  docs/implantation/contexte-long.md  
- **T1** : [stderr] bash: -c: line 1: unexpected EOF while looking for matching ``' [exit code: 2]

