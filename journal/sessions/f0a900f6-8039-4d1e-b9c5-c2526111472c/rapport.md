# Session f0a900f6 — Optimisation flux événements par coalescence

> **Journaux :** [le jour](../../2026-11-24/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f0a900f6-8039-4d1e-b9c5-c2526111472c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-24 20:10 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 40 |
| Appels d'outils | 53 |
| Fichiers touchés | 1 |
| Commandes | 43 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — étudie la faisabilité d'optimiser les flux d'événement en utilisant une approche une approche avec coalescence / addition avant sortie pour réduire la taille du flux

## 2. Déroulé, étape par étape

### Tour 1 — étudie la faisabilité d'optimiser les flux d'événement en utilisant une approche une approche avec coalescence / additio … [45 caractères tronqués]

*53 appels d'outils.* Actions notables :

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
- … et 33 autres

**Synthèse produite :**

⏵ Écriture de l'outil de coalescence (bucket + addition) et de son banc

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/coalescence_flux.py` | 3 | 0 |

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
- … et 3 autres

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

