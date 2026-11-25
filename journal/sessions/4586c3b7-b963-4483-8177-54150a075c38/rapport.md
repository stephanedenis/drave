# Session 4586c3b7 — Stratégies DRave natif sur FPGA

> **Journaux :** [le jour](../../2026-11-24/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4586c3b7-b963-4483-8177-54150a075c38` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-24 19:12 |
| Durée | 0.7 h |
| Tours | 1 |
| Messages | 113 |
| Appels d'outils | 138 |
| Fichiers touchés | 1 |
| Commandes | 108 |
| Sous-agents | 0 |
| Commits | 2 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — étudie différe3ntes stratégies d'implémentation d'architecture drave natif sur fpga

## 2. Déroulé, étape par étape

### Tour 1 — étudie différe3ntes stratégies d'implémentation d'architecture drave natif sur fpga

*138 appels d'outils.* Actions notables :

- bash — List repository root and docs
- bash — Find existing FPGA mentions
- job_kill
- bash — Check docs sizes and implantation folder
- read
- bash — List theory docs and hardware reports
- grep
- bash — Locate A5.4 roadmap lines and related reports
- bash — Inspect FPGA submodule and git state
- bash — Locate the FPGA hardware repository
- bash — Read converter/format implementation doc
- bash — Inspect FPGA repo structure and README
- bash — Read board hardware reference
- bash — Read event PE and DDR3 reader reports
- … et 110 autres

**Synthèse produite :**

⏵ Étude FPGA terminée, commitée et vérifiée

L'étude est dans **[`docs/implantation/strategies-fpga.md`](../docs/implantation/strategies-fpga.md)**, avec deux schémas : [`fpga-strategies.svg`](../docs/schemas/fpga-strategies.svg) et [`fpga-couts.svg`](../docs/schemas/fpga-couts.svg). Commit : `ed902a66` (état synchronisé par `9537f909`).

\## Le résultat qui change la question

Le natif 11,8 M n'est **pas** le 0,5 B :

| | 0,5 B Q8 | natif 11,8 M |
|---|---:|---:|
| événements/token | **352,8 M** (mesuré) | **1,68 M** (calculé) |
| octets de listes/token | ~0,7 Go | **3,36 Mo** |
| tok/s, une carte, limite DDR3 | 13,7 (projeté) | **2,0 k** (calculé) |
| poids quantifiés | ~0,5 Go | **3,61 Mo** (mesuré, variante 11,3 M) |

Mais le point contre-intuitif : **le natif 11 M est dominé par l'attention**, pas par le FFN creux.

- **84,4 %** de l'arithmétique : projections d'attention 1,20 M + QK/AV 1,38 M ;
- **5,7 %** seulement pour le FFN creux (0,17 M), malgré ses 9,3 M de paramètres ;
- **42 %** des octets du DRVM sont l'attention, **15 %** le FFN ; les positions pèsent **16 %** du fichier mais **0,01 %** des événements.

Un moteur d'événements homogène optimise donc la mauvaise moitié du problème. La bonne implantation est **hétérogène par bloc** : DSP pour l'attention, LUT/événements pour le FFN, ALU et séquenceur pour les normes, le k-WTA, les routes et les sorties précoces.

\## Les six stratégies

| stratégie | 11,8 M (projeté) | verdict |
|---|---:|---|
| **S1 — flux DDR3** | 1,5–2,5 k tok/s | bring-up, secours, modèles > 12 M ; briques déjà vérifiées |
| **S2 — résident M20K homogène** | 6–20 k tok/s | bon si le FFN domine ; plafonné par QK/AV dynamique |
| **S3 — hétérogène par bloc** | **10–40 k tok/s** | **le meilleur fit pour `drave-n0`** ; DSP + événements + ALU |
| **S4 — pipeline 4 cartes** | 30–80 k tok/s (4×) | capacité et démonstration du réparti ; ring à apprivoiser |
| **S5 — répliques 4 cartes** | 40–80 k tok/s (4×) | service ; le modèle doit tenir sur une carte |
| **S6 — bit-sériel / ternaire** | 2–4× densité | seulement avec un modèle **entraîné** ternaire |
| **S0 — GPU (contrôle)** | 30–100 k tok/s | reste devant en débit dense ; le FPGA ne gagne pas là |

La recommandation : **S3** si le fit passe, sinon **S4-2/S4-4** (capacité, 34 M+) ou **S1** (une carte, DDR3). **S5** pour le service. Le GPU reste le contrôle négatif : si la seule métrique est le tok/s dense, il gagne.

\## Le fit est conditionnel — et c'est la première mesure

Le pr
… [1691 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md` | 1 | 9 |

### Commandes exécutées (échantillon)

- **T1** List repository root and docs
- **T1** Find existing FPGA mentions
- **T1** Check docs sizes and implantation folder
- **T1** List theory docs and hardware reports
- **T1** Locate A5.4 roadmap lines and related reports
- **T1** Inspect FPGA submodule and git state
- **T1** Locate the FPGA hardware repository
- **T1** Read converter/format implementation doc
- **T1** Inspect FPGA repo structure and README
- **T1** Read board hardware reference
- **T1** Read event PE and DDR3 reader reports
- **T1** Find native model sizing details
- **T1** Read native 12M list report highlights
- **T1** Read drave-n0 specification
- **T1** Read DRVF activation stream format
- **T1** Find native model training dimensions
- **T1** Read native model factsheet
- **T1** Inspect native list benchmark JSON
- **T1** Find size breakdown of liste-h format
- **T1** Clarify model file size breakdown
- **T1** Find non-FFN quantization measurement
- **T1** Check date and journal format
- **T1** Read doc header style and SVG validation rules
- **T1** Find early-exit measurements
- **T1** Check native training config for thought/early heads
- **T1** Read early-exit cost and quality evidence
- **T1** Inspect documentation review constraints
- **T1** Check gitignore and journal entry format
- **T1** Read documentation review heuristics
- **T1** Check native checkpoints and torch availability
- **T1** Inspect native model forward for event counting
- **T1** Inspect native 11M DRVM container
- **T1** Find provenance of 12m DRVM file
- **T1** Inspect DRVM list encoder CLI and non-FFN quantization
- **T1** Confirm non-FFN quantized size measurement
- **T1** Inspect DRVM reader API
- **T1** Break down native DRVM bytes by tensor category
- **T1** Break down DRVM tensor bytes by category
- **T1** Break down DRVM tensor bytes by category
- **T1** Inspect DRVM tensor entry structure
- … et 68 autres

## 4. Mesures et résultats marquants

- **T1** `[still running after 60000ms; moved to background job bash-2]`
- **T1** `docs/pilotage/roadmap.md:29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement**, pas `
- **T1** `docs/pilotage/roadmap.md:287:| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4 bloqué** (FPGA) ; le 8 bits tardif est gratuit (+0,03 %) ; **le ternaire 27B est clos** ([rap`
- **T1** `docs/pilotage/roadmap.md:508:| A5.4 FPGA | l'accès au rig (4 cartes + ring 40G + Ethernet, à bringup) et le programme RTL | **P1 tranché** (GPU 29,37 G > 19,3 G projetés : le débit ne justifie pas le `
- **T1** `docs/pilotage/en-cours.md:101:- **A5.4** : **P1 tranché** — GPU **29,37 G év/s** contre FPGA projeté (19,3) → le kernel GPU.`
- **T1** `| mémoire crête (fichier 353 Mo) | ~700 Mo | **413 Mo** |`
- **T1** `| MXFP4 (gpt-oss-120b, 4 tenseurs) | **12,0 – 17,9 %** |`
- **T1** `| Q8_0 (Qwen2.5-0.5B) | 0,76 % |`
- **T1** `| 0 % | 16,0 o | 20,0 o | −25 % |`
- **T1** `| 12 % | 16,0 o | 18,1 o | −13 % |`
- **T1** `| 18 % | 16,0 o | 17,1 o | −7 % |`
- **T1** `| **25 %** | 16,0 o | 16,0 o | **0 %** |`
- **T1** `| 40 % | 16,0 o | 13,6 o | +15 % |`
- **T1** `| 70 % | 16,0 o | 8,8 o | +45 % |`
- **T1** `➡️ **Le seuil est à 25 %, et MXFP4 est à 12–18 % : en dense, abolir les zéros`
- **T1** `produit aucun événement. 15 % de zéros MXFP4 = 0,30 octet/poids économisé,`
- **T1** `soit 15 % du flux d'événements ;`
- **T1** `que **3 %** des poids du FFN. Ce n'est plus de l'abolition de zéros, c'est du`
- **T1** `un élagage *contigu* est 30 % plus rapide qu'un élagage *dispersé* à taux`
- **T1** `(`ffn` 18 944 pour un 7B : accumulateur de 76 Ko, donc hors L1).`
- **T1** `| DDR3 de la carte FPGA | 9,66 Go/s | lecture de listes |`
- **T1** `| CPU, 16 threads | 14–25 Go/s | tout ce qui précède |`
- **T1** `| PCIe x8 (gen 3) | 6,5 Go/s | transfert CPU↔GPU |`
- **T1** `| QSFP+ | 4,8 Go/s | inter-nœuds |`
- **T1** `| NVLink (2× Quadro RTX 5000) | 25,78 Go/s | inter-GPU |`
- **T1** `| GPU, lecture | 380 Go/s | poids denses |`
- **T1** `| GPU, dispersion d'événements | 18,1 G év/s | mode push |`
- **T1** `- **NUMA d'abord** : 20,7 → **24,7 Go/s** en liant un socket (mesuré au banc).`
- **T1** `Un plan de placement qui ignore les nœuds NUMA laisse 20 % sur la table, et`
- **T1** `- **La route PCIe est le goulot d'un montage hybride** : à 6,5 Go/s, envoyer un`
- **T1** `le CPU tient 5,3 G év/s (≈ 10,6 Go/s d'événements). **Le seuil d'intérêt du`
- **T1** `en-tête      magie, version, nb_couches, nb_tenseurs, alignement (2 Mo), graine`
- **T1** `sections     blocs de poids, alignés 2 Mo (grosses pages, lecture directe)`
- **T1** `v14_l2_distance.sv        Kernel 1 — Distance L2 V14 (Q0.16, 14 DSP, 2 cycles)`
- **T1** `nipada_k1.sdc             Contraintes timing 200 MHz`
- **T1** `nipada_k2.sdc             Contraintes timing 200 MHz`
- **T1** `| Carte installée | `a1:00.0` Microsoft `1414:b101`, firmware d'usine, **Gen3 ×8**, NUMA 1 |`
- **T1** `| 2ᵉ carte | **Slot2_CPU2 (×16 Gen3) est libre** → ajout local possible |`
- **T1** `| NVLink | 2× Quadro RTX 5000, **25,78 Go/s** par lien |`
- **T1** `| K1 — V14 L2 distance | `v14_l2_distance.sv` | erreur max=0.096%, PASS |`
- **T1** `| K2 — Dijkstra graphe §334 | `v14_graph_dijkstra.sv` | R²=1.000000, PASS |`
- **T1** `| Die de référence | `5SGSMD5` (D5), boîtier F40 (1517-FBGA, 40×40 mm), température industrielle |`
- **T1** `| Format | 111 mm × 168 mm, hauteur pleine, demi-longueur, **refroidissement actif obligatoire** |`
- **T1** `| Blocs M20K | **1 963** | 20 Kb chacun → **39,9 Mb ≈ 4,9 Mo** de RAM embarquée |`
- **T1** `| DSP 18×18 | **[à vérifier]** (ordre de 1 000+) | non utilisé par les kernels « zéro DSP » |`
- **T1** `> ⚠️ **Correction d'une erreur fréquente** : les chiffres « ~622 000 ALM / 2 567 M20K / 66`
- **T1** `> `device/5SGSKF40I3LNAC.md`) ne correspondent **pas** au D5. Le D5 = 172 600 ALM, 1 963 M20K.`
- **T1** `**Conséquence directe** : 4,9 Mo de RAM embarquée = ~19,6 M poids en 2 bits. Tout modèle ou`
- **T1** `| DDR3 | **4 Go**, DIMM 240 broches, **72 bits avec ECC**, 1600 MT/s | **9 662 Mo/s lecture / 7 816 Mo/s écriture** (mesuré, [blog part 6](https://j-marjanovic.io/stratix-v-accelerator-card-from-ebay-`
- **T1** `| PCIe | Connecteur x16, **2 Hard IP PCIe Gen3 x8 distincts** (pièce custom) | **6,5 Go/s par interface**, **11–12 Go/s** avec les deux ([blog part 8](https://j-marjanovic.io/stratix-v-accelerator-car`
- **T1** `| Réseau | **2 × QSFP+ 40GbE** (SFF-8436) | 40GBASE-CR4/SR4 = **4 voies × 10,3125 Gbps** par port, ≈ 5 Go/s brut, ≈ 4,8 Go/s utiles |`
- **T1** `| `CLK_125M` | `PIN_M23` | 125 MHz | horloge générale |`
- **T1** `| `CLK_PCIE1` | `PIN_AF6/AF5` | 100 MHz (période 10 ns) | refclk Hard IP PCIe n°1 |`
- **T1** `| `CLK_PCIE2` | `PIN_AF34/AF35` | 100 MHz | refclk Hard IP PCIe n°2 |`
- **T1** `| `CLK_QSFP_OSC` | `PIN_T7/T6` | **644,53125 MHz** (période 1,551 ns) | **refclk des transceivers 40G** |`
- **T1** `> Le 644,53125 MHz est la refclk standard du 10,3125 Gbps : la chaîne QSFP+ dispose donc`
- **T1** `| BAR | Region 0 = **256 Mo**, Region 2 = 1 Ko |`
- **T1** `| Lien | **Gen3 8 GT/s, largeur ×8** ; le port amont du slot est **×16** → c'est l'endpoint d'usine qui ne présente qu'un x8 |`
- **T1** `**×16 Gen3**, sur le root complex du CPU2 → **une seconde carte est possible localement**`
- **T1** `| [chisel-stuff / pcie-endpoint](https://github.com/j-marjanovic/chisel-stuff/tree/master/example-14-pcie-endpoint) | Endpoint PCIe + DMA écrit en Chisel (6,5 Go/s par x8) |`
- **T1** `courant — 99,2 % des événements d'un modèle dense ont un écart de 1 — se décode`
- **T1** `| PE, **décalages + additions** | **176** | 220 | **0** | 5 | **112,5 MHz** |`
- **T1** `| PE, avec multiplieur | 115 | 220 | 1 | 5 | 112,2 MHz |`
- **T1** `➡️ La contrainte du CDC coûte **+61 ALMs par PE (×1,53)** et **pas un hertz** :`
- **T1** `le chemin critique n'est pas le multiplieur. Sur 1 590 DSP et 172 600 ALMs, cela`
- **T1** `| ALMs | **6 498** (4 % de la puce), soit ~203 par PE |`
- **T1** `| Mémoire | **384 M20K** (19 %), 12 par PE — banc de 8192 × 24 bits |`
- **T1** `| **fmax** | **177 MHz** |`
- **T1** `| Débit | 1 événement/cycle/PE → **5,7 G événements/s** pour 32 PE |`
- **T1** `> virtuelles** donnait 1 841 ALMs pour 32 PE — Quartus traite les broches`
- **T1** `| **DDR3 : 9,66 Go/s ÷ 2 octets/événement** | **27 PE** |`
- **T1** `➡️ **La carte sature sa propre mémoire DDR3 avec 27 PE** — soit 3 % de la`
- **T1** `logique et 16 % de la mémoire embarquée. Au-delà, ajouter des PE ne sert à rien :`
- **T1** `| 27 PE à 177 MHz | **4,8 G événements/s** (limité par la DDR3) |`
- **T1** `| 32 PE (mesuré en synthèse) | 5,7 G événements/s si le flux suivait |`
- **T1** `| CPU mesuré (20 cœurs, 16 threads) | **3,9 G événements/s** |`
- **T1** `3. Une carte sature sa DDR3 avec **3 % de sa logique** — le reste de la puce est`
- **T1** `≈ 4,8 G événements/s ≈ un CPU 20 cœurs. Le gain n'est donc pas la cadence`
- **T1** `(0,62 Mo)      (listes + activations)                             (1 évt/cycle)`
- **T1** `| 8 sources × 512 destinations | ✅ 4 080 événements, aucune divergence |`
- **T1** `| **64 sources × 4 864 destinations** | ✅ **309 020 événements, aucune divergence** |`
- **T1** `place, la chaîne délivre 0,86 événement par cycle, soit 86 % de la capacité du PE`
- **T1** `| `event_pe` (rappel) | 176 | 5 | **0** | 112,5 MHz |`
- **T1** `| **`event_reader`** | **1 202** | 4 | **0** | **109,9 MHz** |`
- **T1** `| **Une voie complète** | **1 378** | 16 | **0** | ~110 MHz |`
- **T1** `À 110 MHz, une voie délivre 110 M événements/s. Pour saturer les 9,66 Go/s de`
- **T1** `DDR3 (2 octets par événement, soit 4,83 G événements/s) il faut **44 voies** :`
- **T1** `| Logique | 60 632 ALMs — **35 %** de la puce |`
- **T1** `| Mémoire embarquée | 704 M20K — **35 %** |`
- **T1** `| Débit | 4,83 G événements/s (limité par la DDR3) |`
- **T1** `et 3 % de la logique en ne comptant que les PE. Avec le lecteur, c'est 44 voies et`
- **T1** `**35 % de la puce**. La conclusion de fond ne change pas — une carte ≈ un CPU`
- **T1** `1. **La fréquence est limitée par le lecteur** (110 MHz contre 177 pour le banc de`
- **T1** `fréquence **baisse** légèrement (106,4 au lieu de 109,9 MHz). Le chemin`
- **T1** `| 1 | **le FFN des vrais natifs en listes** | le codec + les checkpoints | 1 min | **0,571 b/poids** à 10 % (×3,5 le ternaire dense), **0 hub** | ✅ [mesuré](../../reports/rapport-listes-modele-natif.m`
- **T1** `| 2 | **le 11,3 M avec préfixe imposé** | `tools/nuit-natif-listes.sh` | 67 min GPU | bpb contre dense à pas égaux | ✅ [fait](../../reports/rapport-natif-listes-12m.md) : **+10,8 %** à 10 %, le préfix`
- **T1** `| 4 | **quantifier le dense non-FFN** | un quantificateur 8 bits + la PPL | 1 nuit CPU | le fichier : ×4,4 → ×15 | ⏳ |`
- **T1** `| 6 | **le noyau creux** (2:4, tuilage) | un banc GEMV contre BLAS | 1 jour | le temps : aujourd'hui **×0,5** (les listes perdent) | ⏳ |`
- **T1** `- **le gain des listes est un gain d'octets, pas de temps** : à 10 % de densité, un GEMV`
- **T1** `qu'un noyau dédié pourrait gagner ×3 — c'est un chantier de **noyau**, pas de format ;`
- **T1** `- **le fichier ne gagne que ×4,4** tant que le reste est en f32 : sans la ligne 4, on`
- **T1** `# Natif — le préfixe imposé gagne à l'échelle (2,3409 contre 2,3576 après coup et 2,3963 au hasard), mais 10 % de FFN coûte +10,8 % de bpb ; le format ne paie qu'en dessous de ~11 Mo`
- **T1** `> le FFN à **10 %** coûte **+0,2272 bpb (+10,8 %)** quand la structure est **imposée avec un`
- **T1** `> 9,40 Mo (×4,81)**. À taille égale, il **bat le dense 2 bits de 0,41 bpb et le dense ternaire`
- **T1** `> de 0,51** ; au-dessus de ~11 Mo, le **dense 4 bits** reprend la main.`
- **T1** `Le banc de 575 k avait donné « la structure imposée est gratuite » (+0,011 bpb à 10 %). Tient-elle`
- **T1** `| **préfixe imposé (`hubs`)** | **2,3409 ± 0,010** | **+0,2272 (+10,8 %)** | 1 380 | **656,1** |`
- **T1** `| prune → réentraînement (`taille`) | 2,3576 ± 0,008 | +0,2439 (+11,5 %) | 0 | 1 085,5 |`
- **T1** `| masque aléatoire (`uniforme`) | 2,3963 | +0,2826 (+13,4 %) | 0 | 1 085,6 |`
- **T1** `**Le préfixe imposé est le meilleur des trois supports à 10 %** : −0,0167 bpb contre le`
- **T1** `prune → réentraînement, −0,0554 contre le masque aléatoire — et il coûte **39,4 % d'adresses en`
- **T1** `moins** (656,1 contre 1 082,4, plancher-hubs 645,6 à +1,6 %). C'est la même hiérarchie que le`
- **T1** `| `hubs` (10 % entraîné) | 2,31879 | **2,31855** | 45,20 Mo | **9,40 Mo** | **×4,81** |`
- **T1** `| `libre` (dense) | 2,09058 | 2,09064 | 45,20 Mo | 17,55 Mo | ×2,58 |`
- **T1** `| f32 | 2,0906 | — | 45,20 Mo |`
- **T1** `| dense int8 (formaté) | 2,0906 | +0,0001 | 17,55 Mo |`
- **T1** `| **dense int4 (formaté)** | **2,1049** | **+0,0143** | **12,90 Mo** |`
- **T1** `| **`hubs` 10 % + `liste-h` int8** | **2,3186** | **+0,2280** | **9,40 Mo** |`
- **T1** `| `hubs` 10 % + `liste-h` int4 | 2,3421 | +0,2515 | 8,93 Mo |`
- **T1** `| `hubs` 10 % + `liste-h` ternaire | 2,5246 | +0,4341 | 8,58 Mo |`
- … (tronqué)

## 5. Erreurs rencontrées

5 sorties en erreur ou divergentes. Les premières :

- **T1** : 12m-lh-10.drvm 12m-lh-10.drvm.json 2x2-11m-banc.log 2x2-1m8-natif.log 73m-dense-i8.drvm 73m-dense-i8.drvm.json 73m-lh-10.drvm 73m-lh-10.drvm.json 73m-lh-10-tern.drvm 73m-lh-10-tern.drvm.json --- absol
- **T1** : <class 'tools.drvm.DrvmFile'> ['close', 'manifest', 'payload_offset', 'tensor', 'tensors'] tensors 127 [stderr] Traceback (most recent call last):   File "<stdin>", line 9, in <module> AttributeError:
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 5, in <module> KeyError: slice(None, 5, None) [exit code: 1]
- **T1** : <class 'dict'> 127 ['blocks.0.ffn.down.bias', 'blocks.0.ffn.down.weight', 'blocks.0.ffn.gate.bias', 'blocks.0.ffn.gate.weight', 'blocks.0.ffn.router.bias', 'blocks.0.ffn.router.weight', 'blocks.0.ffn.
- **T1** : == octets DRVM 12m (mesuré) == attention       4.838 Mo   41.5% heads           2.412 Mo   20.7% positions       1.835 Mo   15.7% ffn             1.708 Mo   14.7% thought         0.403 Mo    3.5% embe

## 6. Commits

- ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'ATTENTION (84 % DE L'ARITHMÉTIQUE, 42 % DES OCTETS), PAS UN FFN CREUX (6 %, 15 %) : SIX STRATÉGIES, LE FIT À 4,09 M
- ÉTAT — LE RUN DE NUIT A ÉCRIT UN JSON DE PLUS ; LE COMPTEUR SUIT LE DISQUE" 2>&1 | tail -8

