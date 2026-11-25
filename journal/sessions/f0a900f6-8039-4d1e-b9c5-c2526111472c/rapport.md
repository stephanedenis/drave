# Session f0a900f6 — Optimisation flux événements par coalescence

> **Journaux :** [le jour](../../2026-11-24/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f0a900f6-8039-4d1e-b9c5-c2526111472c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-24 20:10 |
| Durée | 1.9 h |
| Tours | 2 |
| Messages | 156 |
| Appels d'outils | 181 |
| Fichiers touchés | 11 |
| Commandes | 127 |
| Sous-agents | 0 |
| Commits | 4 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — étudie la faisabilité d'optimiser les flux d'événement en utilisant une approche une approche avec coalescence / addition avant sortie pour réduire la taille du flux

**Tour 2** — on ne doit jamais avoir de pertes de données dans cette opération. l'optimisation vient de la consolidation des listes de poids efferents en une seule liste par couche. on additionne les poids dont la destination est identique (ou supprime de la liste s'il y a annulation). On a forcément moins d'adresses et l'adressage relatif à longueur variable peut être appliqué à la fin de la consolidation du  … [47 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — étudie la faisabilité d'optimiser les flux d'événement en utilisant une approche une approche avec coalescence / additio … [45 caractères tronqués]

*153 appels d'outils.* Actions notables :

- bash — List repository root and git state
- read
- bash — Inspect source tree layout
- bash — Find event/bus related Python files
- bash — Count lines of key files
- bash — Search for event stream concept references
- bash — Inspect flux analysis tool and numpy transformer
- bash — Map output/emission functions in engine
- bash — Check prior work on coalescence
- bash — List flux/trace tools and gates
- bash — Locate models, data, and trace files
- bash — Read flux gate
- bash — Read headers of flux tools
- bash — Search architecture docs for coalescence/addition concepts
- … et 115 autres

**Synthèse produite :**

⏵ Synthèse du verdict de faisabilité et des livrables

**Verdict : la coalescence avant sortie n'est faisable que dans un cas précis — additionner des contributions qui visent le *même* canal. Dès qu'on rapproche des adresses *voisines*, le flux rétrécit mais la qualité s'effondre.**

\## Les deux mesures

**1. Adresses voisines (avec perte)** — trace DRVF réelle de Qwen2.5-0.5B Q8_0, 64 jetons, 16 bits, 2 750 739 événements / 8 295 241 o, PPL de rejeu 27,4964 :

| règle (w = 2, ÷2 d'octets) | L2 rel. | PPL | × PPL |
|---|---:|---:|---:|
| `base` (somme à `w·⌊i/w⌋`) | 0,867 | 10 949,37 | ×398 |
| `max` (somme à l'adresse du plus fort) | 0,403 | 157,5589 | **×5,73** |
| `sans-addition` (jette le reste) | 0,285 | 72,4847 | **×2,64** |
| `hasard` (groupes aléatoires) | 0,400 | — | — |

Le contrôle négatif est décisif : **additionner au mauvais canal est pire que jeter** (×5,73 contre ×2,64), et `hasard` vaut `max` — la localité ne compte pas. Mécanisme mesuré : les lignes de poids adjacentes sont quasi indépendantes (`ffn_gate` : cos 0,031 adjacent contre 0,031 au hasard), donc l'axe des adresses n'a pas de métrique. Aucune couche n'est épargnée (L2 par liste : 0,292 à 0,530).

**2. Mêmes adresses (exact)** — le résidu `h ← h + o + d`, `o` et `d` quantifiés 16 bits, 64 jetons :

| stratégie | événements | octets | PPL |
|---|---:|---:|---:|
| `q(o) + q(d)` — 2 listes | 2 752 046 | 8 299 146 | 27,5087 |
| `q(o + d)` — 1 liste | **1 376 069** | **4 149 711** | **27,5080** |
| `drop` — `q(o)` seul, même taille | 1 375 980 | 4 149 444 | 247 156 (×8 982) |
| `bucket` — adresses voisines, moitié des événements | 688 128 | 2 085 888 | 12 166 (×442) |

**÷2,00 en événements et en octets, PPL inchangée.** Le banc numpy reproduit le moteur à 0,05 % près (27,5087 contre 27,4964 ; 8 299 146 contre 8 295 241 o). Le gain tient quand le flux s'éclaircit : encore **45 % d'événements en moins** au seuil 0,10 (37 % de densité), parce que les supports de `o` et `d` se recouvrent.

\## Conditions de faisabilité

1. les listes visent le **même espace d'adresses** et le consommateur les **somme** (opérateur linéaire) ;
2. le producteur possède les termes, ou le combinateur les possède avant son émission suivante ;
3. la somme est **requantifiée une fois** (sinon saturation i16 et perte de masse) ;
4. le gain en événements est borné par le **recouvrement des supports** — ÷k au plus.

\## Livrables

- Fiche : [`reports/rapport-coalescence-flux.md`](reports/rapport-coalescence-flux.md)

… [1372 caractères tronqués]

### Tour 2 — on ne doit jamais avoir de pertes de données dans cette opération. l'optimisation vient de la consolidation des listes d … [327 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — Read PushMat source-list format
- bash — Read PushMat builder and encoder
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/consolidation_efferente.py`
- bash — Vectorize address counting and smoke-test
- bash — Measure efferent consolidation across layers and projections
- job_output
- bash — Aggregate consolidation measurements
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-consolidation-efferente.md`
- bash — Check measured position distribution
- bash — Add consolidation self-test and gate hook
- bash — Fix synthetic pair count and rerun gate
- bash — Update state, roadmap and counts for consolidation
- bash — Inspect current counters and race with other session
- bash — Fix counters and trim state to budget
- … et 10 autres

**Synthèse produite :**

⏵ Mesure faite : 30 frames, 30/30 exactes, ÷886 adresses — rédaction de la fiche

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/coalescence_flux.py` | 3 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/coalescence_join.py` | 2 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-coalescence-flux.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-coalescence.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-24/moteur.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/consolidation_efferente.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-consolidation-efferente.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-24/memoire.md` | 0 | 1 |

### Commandes exécutées (échantillon)

- **T1** List repository root and git state
- **T1** Inspect source tree layout
- **T1** Find event/bus related Python files
- **T1** Count lines of key files
- **T1** Search for event stream concept references
- **T1** Inspect flux analysis tool and numpy transformer
- **T1** Map output/emission functions in engine
- **T1** Check prior work on coalescence
- **T1** List flux/trace tools and gates
- **T1** Locate models, data, and trace files
- **T1** Read flux gate
- **T1** Read headers of flux tools
- **T1** Search architecture docs for coalescence/addition concepts
- **T1** Read vision document header
- **T1** Check local models and dumps
- **T1** Find trace and dump flags in engine
- **T1** Check existing flux reports and assets
- **T1** Read numpy Qwen2 forward and its users
- **T1** Read prior flux measurement summaries
- **T1** Locate threshold and trace emission code
- **T1** Find activation threshold code
- **T1** Find where TraceFlux is written during forward
- **T1** Read act_thresh docs and quantizer location
- **T1** Search Rust for list addition/coalescence
- **T1** Check model doc and roadmap for list fusion
- **T1** Check engine CLI flags for traces and PPL
- **T1** Check Q8 dequant support and numpy
- **T1** Run engine without args for usage
- **T1** Find flag parsing definitions
- **T1** Inspect flux-forcer loading and constraints
- **T1** Tokenize wikitext test with engine tokenizer
- **T1** Baseline perplexity with 64 tokens
- **T1** Baseline PPL for two activation thresholds
- **T1** Write baseline DRVF trace
- **T1** Replay baseline trace and check PPL identity
- **T1** Read DRVF v2 encoder reference
- **T1** Fix scale accounting and run coalescence study
- **T1** Check trace value range and activation levels
- **T1** Read activation levels function
- **T1** Trace PPL activation level defaults
- … et 87 autres

## 4. Mesures et résultats marquants

- **T1** `ed902a66 ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'ATTENTION (84 % DE L'ARITHMÉTIQUE, 42 % DES OCTETS), PAS UN FFN CREUX (6 %, 15 %) : SIX STRATÉGIES, LE FIT À 4,09 MO AVEC LA FENÊTRE 256, ET M0/M1`
- **T1** `docs/theorie/glossaire.md:80:   2 319 lignes de Rust sans dépendance, 5,3 G événements/s sur CPU, 16 jetons`
- **T1** `docs/theorie/histoire.md:12:| **le virage événementiel** | l'idée qui a tout changé : ne plus multiplier des matrices, mais **pousser des listes d'activation** vers leurs destinations (AER, *Address E`
- **T1** `drave-core/src/engine.rs:612:                    // événement pour économiser 0,2 % du temps de token — mesuré :`
- **T1** `croisement mesuré est à ~22 % de densité) — mais elle se prend PAR COUCHE, pas`
- **T1** `journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/rapport.md:2584:Trois chantiers avant que le GPU gagne vraiment : **noyaux coalescés** (on est loin des 380 Go/s), **lancements groupés ou flux as`
- **T1** `journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md:25028:⏵ Verdict mesuré : projections **31 → 24 ms** ✓ mais la tête explose (23 → 159 ms) — accès non coalescés. Je garde ce qui gagne`
- **T1** `journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md:25087:Trois chantiers avant que le GPU gagne vraiment : **noyaux coalescés** (on est loin des 380 Go/s), **lancements groupés ou flux as`
- **T1** `journal/sessions/d31b3d9b-58e4-4d34-85fa-381b6f6a6a76/digest.md:32247:- Measured link economics: latency law 3,4 ms/token per ms RTT; 448 fibres = +2,81 % and ÷1,8 in octets; cliff **between 448 and 3`
- **T1** `journal/sessions/d31b3d9b-58e4-4d34-85fa-381b6f6a6a76/digest.md:32275:- Measured link economics: latency law 3,4 ms/token per ms RTT; 448 fibres = +2,81 % and ÷1,8 in octets; cliff **between 448 and 3`
- **T1** `journal/2026-10-10/reprise-historique.md:733:| Déport GPU | rentable seulement au-delà de **8 Mo** par matrice ; la tête n'est **pas** déportée (noyau non coalescé, 23 → 159 ms) |`
- **T1** `# A8.3a — le régime 1 % a ses propres références et ses propres plafonds : la`
- **T1** `# l'écart entre deux nœuds, elle vérifie l'absolu. Tolérance 5e-4 (0,05 %) :`
- **T1** `printf "  %-34s %s  ❌ (mode 4 %s > mode 2 %s)\n" "$nom" "$ecart" "$ecart" "$ecart2"; echec=1`
- **T1** `réelle de 512 jetons : 132 396 736 octets en v1, **66 370 408** en v2 (−49,87 %),`
- **T1** `docs/pilotage/roadmap.md:34:| **L — le bloc langue** | surface, heuristique CPU + neuronal, [contrat](../theorie/glossaire/entrees/contrat.md), cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 lan`
- **T1** `docs/pilotage/roadmap.md:316:| **B13** | le **moteur de pensée** : RSN plurielle, arbre d'états, anytime | ✅ **state store v0** + moteur + **AC-3/alpha-bêta** + **DRVF `thought`** + **banc anytime** +`
- **T1** `docs/pilotage/roadmap.md:335:| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 | **N2.h** — corpus dédupliqué (**0 %** de fuite) : la chaîne`
- **T1** `docs/pilotage/roadmap.md:442:| **R4.4** | **vision/OCR** : scans, figures, layout | 🔬 **mesuré sur scans simulés ; ouvert sur les scans réels** : 5 familles (photo **55,9 → 6,7 %** de WER, test **5,7 `
- **T1** `docs/theorie/modele-natif.md:332:porte sur le **corps**, pas sur les agrégats. Le prix des autres fonctions est mesuré : `flou` **+2,09 %**,`
- **T1** `/dev/mapper/system-root   11T  9,1T  1,8T  84% /home/stephane/Data13TB`
- **T1** `> **activations réelles** de V4-Flash (`DRAVE_DUMP_COUCHES`, 43 couches × 4`
- **T1** `> d'hyper-connexion × 4 096, soit **65 536 octets en f32**).`
- **T1** `| 0,01 | 12 071 | 36 227 o | 55,3 % | 25 180 o | 38,4 % | **0,041** |`
- **T1** `| 0,02 | 9 448 | 28 360 o | 43,3 % | 19 935 o | 30,4 % | 0,100 |`
- **T1** `| 0,05 | 5 829 | 17 502 o | 26,7 % | 12 697 o | 19,4 % | 0,244 |`
- **T1** `| 0,10 | 3 193 | 9 593 o | 14,6 % | 7 424 o | 11,3 % | 0,441 |`
- **T1** `Le flux peut donc descendre à **un quart du dense** — au prix de 24 % d'erreur L2`
- **T1** `| **1** | 16 384 | **55,3 %** | **43,3 %** | **26,7 %** |`
- **T1** `| 4 (= les 4 copies hc) | 4 096 | 66,0 % | 61,8 % | 54,5 % |`
- **T1** `| 16 | 1 024 | 65,7 % | 60,0 % | 52,3 % |`
- **T1** `| 64 | 256 | 64,6 % | 58,3 % | 50,6 % |`
- **T1** `| 512 | 32 | 73,9 % | 68,1 % | 57,5 % |`
- **T1** `coûte 68 % du dense là où une seule en coûte 43 %. Deux raisons mesurables :`
- **T1** `l'en-tête (14 octets par liste : 7 168 octets, soit 11 % du dense, pour 512 listes)`
- **T1** `événements ≥ 5 % du max de chaque tranche gardée) ne renverse pas la conclusion :`
- **T1** `à erreur comparable, G = 64 avec ε = 1e-2 donne 28,2 % du dense pour 0,31 d'erreur,`
- **T1** `là où **une seule liste donne 26,7 % pour 0,24**.`
- **T1** `Le croisement push/pull du projet est mesuré à **~22 % de densité** — corrigé le 27/09 dans`
- **T1** `[`rapport-croisement-push-pull.md`](rapport-croisement-push-pull.md) §1 (ce rapport disait 10 %, c'était`
- **T1** `| **9** | **20,1 %** | 6 | 40,5 % |`
- **T1** `| 0 | 25,9 % | 5 | 45,6 % |`
- **T1** `| 4 | 26,7 % | **1** | **56,3 %** |`
- **T1** `| 3 | 28,8 % | 8 | 29,2 % |`
- **T1** `Neurones actifs dans au moins 90 % des jetons, par couche : **0,89 % à 1,90 %**`
- **T1** `et c'est cohérent avec la mesure d'activation du projet (0,08 % « chauds » plus`
- **T1** `de 90 % du temps sur un autre modèle et un autre seuil).`
- **T1** `Par couche, les **10 % de neurones les plus forts portent 26 % à 67 %** de la`
- **T1** `magnitude, et le 1 % le plus fort en porte 5 % à 16 %. La couche 9 est la plus`
- **T1** `concentrée (67 % pour 10 %), la couche 1 la moins (26 %) — et c'est aussi la plus`
- **T1** `**28 % à 86 %**. Les couches 5 à 8 se partagent 84-86 % de leurs neurones`
- **T1** `partage que 28 %.`
- **T1** `drave-core/src/episodique.rs:160:/// CE QU'ELLE COÛTE : `d × c` additions par état (32 768 pour 4 096 × 8), payées une`
- **T1** `29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargeme`
- **T1** `284:| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/ent`
- **T1** `occupation des poids : 99.2 % de non-nuls (489995762 sur 493961216) — attention 99.1 % · experts 0.0 %`
- **T1** `part de l'attention dans le flux total : 9.0 %`
- **T1** `63 tokens notés — perplexité cumulée 27.496  (14.7 tok/s)`
- **T1** `=== perplexité 27.4964 sur 63 tokens (0 événements, 4.3 s) ===`
- **T1** `63 tokens notés — perplexité cumulée 4532.741  (7.7 tok/s)`
- **T1** `=== perplexité 4532.7413 sur 63 tokens (439003095 événements, 8.2 s) ===`
- **T1** `63 tokens notés — perplexité cumulée 27.496  (15.1 tok/s)`
- **T1** `[trace] 3072 listes · 2750739 neurones actifs · 8 Mo`
- **T1** `=== perplexité 27.4964 sur 63 tokens (0 événements, 4.2 s) ===`
- **T1** `63 tokens notés — perplexité cumulée 27.496  (15.6 tok/s)`
- **T1** `=== perplexité 27.4964 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `[still running after 60000ms; moved to background job bash-43]`
- **T1** `=== perplexité 157.5589 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `=== perplexité 1050.7108 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `=== perplexité 72.4847 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `=== perplexité 10949.3738 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `[trace] 3072 listes · 2281623 neurones actifs · 7 Mo`
- **T1** `=== perplexité 34.9180 sur 63 tokens (46507302 événements, 8.4 s) ===`
- **T1** `[trace] 3072 listes · 1883644 neurones actifs · 6 Mo`
- **T1** `=== perplexité 52.4733 sur 63 tokens (126675857 événements, 9.6 s) ===`
- **T1** `=== perplexité 199.7193 sur 63 tokens (29213595 événements, 8.0 s) ===`
- **T1** `=== perplexité 97.8658 sur 63 tokens (35020618 événements, 8.0 s) ===`
- **T1** `- un chiffre sans dispositif (« 73 % ») ;`
- **T1** `une référence décalée de **10 %** (`61,9920` contre `68,1912`) est **refusée** — vérifié avant le`
- **T1** `- **Tolérance 5e-4** : elle attrape une dérive de 0,05 %, pas une dérive de 0,01 %.`
- **T1** `est `porte-pont` (références relatives **+2,81 % / +25,35 %** dans l’historique), puis les portes de`
- **T1** `> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko. La lire **par`
- **T1** `| [`rapport-base-reelle.md`](rapport-base-reelle.md) | **B13** — la base honnête : `--reel`, 452 phrases, POS 88,91 %, F1 79,06 % |`
- **T1** `| 09:33 | `303eba5f` | JOURNAL — LE 24/11 : LE DÉCODEUR RUST DONNE LA MÊME PERPLEXITÉ, LE 34 M TRANCHE, LE PLAN 2×2 CORRIGE (LE SIGNE SUIT LE PAS, PAS LA TAILLE), ET LES DEUX AXES QUI RESTENT SONT MES`
- **T1** ``18,56 Go` · `×2` · `×1,3` · `×2,67``
- **T1** `| 09:05 | `7b57626d` | SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2,76 / 11,3 M × DEUX RECETTES) MONTRE QUE LE SIGNE SUIT LE lr (1e-3 : MASQUÉ −0,45 À −1,32 BPB ; 5e-`
- **T1** `| 09:29 | `bf59865f` | EXÉCUTION — LA DISTRIBUTION EST MESURÉE SUR LES ACTIVATIONS : LE K-WTA GARDE 25 %, LA LISTE COÛTE ×2,67 MOINS D'OCTETS QUE LA RANGÉE DENSE, IDENTIQUE SUR LES SIX BLOCS ; LE RAPP`
- **T1** ``3,1280` · `3,1630` · `0,951` · `0,868` · `0,035` · `0,327` · `25 %` · `×2,67` · `×2``
- **T1** `| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement*`
- **T1** `54:- **A6.2 — coalescence** (24/11) : le joint exact `o+d` divise le flux par **2** (2 752 046 → 1 376 069 événements ; 8,30 → 4,15 Mo) à PPL **27,5080** contre **27,5087** ; les **adresses voisines**`
- **T1** `+| [rapport-coalescence-flux.md](rapport-coalescence-flux.md) | Coalescence des flux — l'addition avant sortie ne paie que si les adresses sont les mêmes : ÷2 sans perte sur le joint exact, ×5,7 de PP`
- **T1** `- **A2.6** (24/11) : bande **7,0 Go/s** ; **branchée** sous opt-in (**1,10 Go/jeton · 157 ms → VRAM**), **15/15** tests ; clusters **comptés**, **décision branchée** ; **clos** ; [fiche](../../reports`
- **T1** `-- **A6.2 / A5** (24/11) : **17,3 Go lus** = le **chargement** (une couche : 1,96 Go) ; lot **+31 %**, cache RAM **sans effet**, manque le **flux** — [A6.2](../../reports/rapport-a6.2-residence.md) ; `
- **T1** `-- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; le masque **amortit** le pas (**bascule ~5,5e-4**, à **11,3 M** `
- **T1** `+- **A6.2 / A5** (24/11) : **17,3 Go lus** = le **chargement** (une couche : 1,96 Go) ; lot **+31 %**, cache RAM **sans effet**, manque le **flux** — [A6.2](../../reports/rapport-a6.2-residence.md) ; `
- **T1** `+- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; le masque **amortit** le pas (**bascule ~5,5e-4**, à **11,3 M** `
- **T1** `-| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement`
- **T1** `+| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement`
- **T1** `| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 **mesurés** ; **R0.4 et R0.5 closes (négatifs nommés)** ; `
- **T1** `[still running after 60000ms; moved to background job bash-102]`
- **T1** `ca135a6e COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080 CONTRE 27,5087), LES ADRESSES VOISINES COÛTENT ×`
- **T1** `journal/2026-11-24/README.md:78:| 20:46 | `ca135a6e` | COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080 CO`
- **T1** `journal/2026-11-24/distribue.md:20:| 20:46 | `ca135a6e` | COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080`
- **T1** `| 09:19 | `5b379db1` | EXÉCUTION — LE CREUX NE GAGNE QUE 10 % SUR GPU (×1,09 AU LOT 1, ×1,32 AU LOT 64) ET PERD AU-DELÀ (×0,52 À 25 %, ×0,32 À 40 %), SUR CPU IL PERD ×2 ; LE GAIN ROBUSTE EST LA DISTRI`
- **T1** `[still running after 60000ms; moved to background job bash-106]`
- **T1** `5583fbe0 JOURNAL — LE 24/11 : LA COALESCENCE TRANCHE (JOINT ÷2 SANS PERTE, ADRESSES ×5,73), ET LA NOTE HUMAINE RESTE DANS MOTEUR`
- **T2** `[still running after 60000ms; moved to background job bash-112]`
- **T2** `53:- **A6.2 / A5** (24/11) : **17,3 Go lus** = le **chargement** (une couche : 1,96 Go) ; lot **+31 %**, cache RAM **sans effet**, manque le **flux** — [A6.2](../../reports/rapport-a6.2-residence.md) `
- **T2** `- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; le masque **amortit** le pas (**bascule ~5,5e-4** ; à 1e-3 le mas`
- **T2** `-**D** : la diversité — **11 livres** Wikisource (8,76 Mo) ; Gutenberg 503 ; étendre.`
- **T2** `+**D** : **11 livres** Wikisource (8,76 Mo), Gutenberg 503 ; étendre.`
- **T2** `[still running after 60000ms; moved to background job bash-124]`
- **T2** `[still running after 60000ms; moved to background job bash-127]`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T2** : ok [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/consolidation_efferente.py", line 242, in <module>     sys.exit(main())              ~~~~^^

## 6. Commits

- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/msg-coalescence.txt <<'EOF' COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES S
- JOURNAL — LE 24/11 : LA COALESCENCE TRANCHE (JOINT ÷2 SANS PERTE, ADRESSES ×5,73), ET LA NOTE HUMAINE RESTE DANS MOTEUR" 2>&1 | tail -8
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/msg-consolidation.txt <<'EOF' CONSOLIDATION EFFÉRENTE — UNE LISTE PAR DESTINATION, SANS PERTE :
- JOURNAL — LE 24/11 : LA CONSOLIDATION EFFÉRENTE EST MESURÉE (÷886 ADRESSES, ÷355 OCTETS, 30/30 EXACTE) ; LE FRAME CONSOLIDÉ RESTE 1,7×/9× L'ACTIVATION SI LE DES

