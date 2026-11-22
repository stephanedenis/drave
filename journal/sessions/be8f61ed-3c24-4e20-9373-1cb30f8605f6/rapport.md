# Session be8f61ed — Ternary-Bonsai-2-27B comme candidat pour Drave

> **Journaux :** [le jour](../../2026-11-22/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `be8f61ed-3c24-4e20-9373-1cb30f8605f6` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-22 09:43 |
| Durée | 0.5 h |
| Tours | 3 |
| Messages | 83 |
| Appels d'outils | 93 |
| Fichiers touchés | 0 |
| Commandes | 75 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf est-il un bon candidat à utiliser pour Drave sur cette machine

**Tour 2** — concentre-toi sur drave comme moteur (celui en rust+cuda). il faudra probablement convertir le modèle trinaire Bonsai dans notre format et aménager une architecture optimisée pour notre matériel.

**Tour 3** — quand on parle de ternaire format drave, on parle bien des liste + et liste -, qui ignore les poids à zéro?

## 2. Déroulé, étape par étape

### Tour 1 — https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf est-il un bon candidat à utiliser pour Drave sur cette machine

*60 appels d'outils.* Actions notables :

- bash — Inspecter les ressources matérielles
- web_fetch
- bash — Lister le dépôt et les outils LLM
- read
- bash — Inspecter le garde-fou GPU et les binaires llama
- bash — Chercher les mentions de modèles locaux
- bash — Lister modèles locaux et lire la porte ressources
- bash — Lire le lecteur GGUF maison
- bash — Vérifier version llama.cpp et chaîne CUDA
- bash — Télécharger l'en-tête du GGUF Q2_0
- bash — Parser l'en-tête GGUF avec le lecteur Drave
- bash — Vérifier les périphériques CUDA et le support Hadamard
- bash — Lire les rapports 30B et débits mesurés
- bash — Sonder le support d'architectures du binaire
- … et 36 autres

**Synthèse produite :**

⏵ Suivi de la compilation isolée

### Tour 2 — concentre-toi sur drave comme moteur (celui en rust+cuda). il faudra probablement convertir le modèle trinaire Bonsai da … [75 caractères tronqués]

*27 appels d'outils.* Actions notables :

- bash — Cartographier le moteur drave-core
- bash — Lister les quantifications et l'architecture du moteur
- bash — Comprendre le chemin GPU du moteur
- bash — Lister architectures et formats du moteur
- bash — Chercher les architectures et le scan SSM implémentés
- bash — Vérifier le câblage KDA, hybride et BF16
- bash — Inventorier les noyaux GPU existants
- bash — Extraire la structure block_q2_0
- job_output
- read
- bash — Mesurer codes ternaires, entropie et échelles
- bash — Calculer le budget de conversion exact
- bash — Vérifier le dispatch hybride et le tokenizer
- bash — Lire le noyau de projection Q8_0
- … et 11 autres

**Synthèse produite :**

⏵ Rédaction du verdict chiffré

Voici le verdict, avec ce que j'ai mesuré sur la machine et non seulement ce que dit la fiche.

\## 1. C'est un bon candidat — pour une raison précise, et pas celle qu'on croit

**Oui, et c'est probablement le meilleur modèle ternaire disponible pour ça** : il est *strictement* ternaire, et après conversion il tient sur **une seule** carte. Mais le gain de Drave ne viendra pas de la sparité : je l'ai mesurée, elle est inexploitable. Il viendra des **octets** et de la **disparition de la multiplication**.

Mesures faites sur le fichier (`Q2_0`, 7,63 Go, `qwen35`) :

| mesure | résultat |
|---|---|
| codes 2 bits (0/1/2/3) | 33,6 % / **32,8 %** / 33,6 % / **0,000** → aucun `+2`, ternaire strict |
| entropie de la distribution | **1,585 b/poids** = log₂3 → uniforme, aucun gain d'un codage entropique |
| blocs de 64 tout-zéro | **0** → la sparité ne se saute pas ; une liste d'événements coûterait ≥ 2 b/poids, donc *plus* que le code dense |
| échelles des 2 blocs de 64 consécutifs | **100 % identiques** → le g128 d'origine est intact : une f16 par 128 |
| signes Hadamard | **28 672 valeurs ±1** (5120/6144/17408), **partagés par les 401 tenseurs**, bloc 1024 ; `token_embd` seul en base inverse |

\## 2. Le budget de conversion

| | paramètres | taille |
|---|---:|---:|
| ternaire actuel (Q2_0, 2,25 b/p) | 26,87 G | 7,557 Go |
| **ternaire format Drave** (base-3 5 trits/octet + f16/128, 1,71 b/p) | 26,87 G | **5,743 Go** |
| non ternaire (f32 + bf16, gardé tel quel) | 0,026 G | 0,058 Go |
| **total** | | **5,80 Go (−23,8 %)** |

En bloc aligné (128 trits = 26 octets + 2 d'échelle = 1,75 b/p) : 5,88 Go. Échelles en 8 bits : 5,59 Go.

\## 3. Ce que ça donne sur ce matériel (mesuré aujourd'hui)

Ton binaire installé (b11017) **ne sait pas lire ce fichier** : pas de support `prism.hadamard` — j'ai vérifié, il produit du charabia (`angkat有成效`). J'ai donc compilé un arbre amont séparé (`/home/stephane/IA/src/llama-upstream`, `8d60873`, SM 7.5 uniquement) :

| | une RTX 5000 | deux cartes (layer split) |
|---|---:|---:|
| pp512 | **619,8 t/s** | 630,9 t/s |
| tg128 | **32,94 t/s** | 34,57 t/s (**+5 %**) |
| profondeur 4096 | 31,48 t/s (−4,4 %) | — |
| PPL sur la prose du dépôt | **4,7165 ± 0,177** | — |
| sortie (« The capital of France is ») | `[Start thinking] … Final: Paris.` | — |

Deux enseignements d'architecture :

- **7,63 Go à 32,94 t/s = 251 Go/s**, soit **56 % du plafond bande passante** de la carte (448 Go/s, plafond 58,8 t/s). 
… [3603 caractères tronqués]

### Tour 3 — quand on parle de ternaire format drave, on parle bien des liste + et liste -, qui ignore les poids à zéro?

*6 appels d'outils.* Actions notables :

- bash — Relire le vocabulaire des listes
- bash — Lire la représentation « liste » du moteur
- bash — Mesurer les quatre encodages sur les trits réels
- bash — Lire le seuil dense/listes du glossaire
- bash — Vérifier la densité sur d'autres familles
- bash — Lire la conclusion de la parcimonie imposée

**Synthèse produite :**

Non — et la distinction est importante. Ce que j'ai proposé, c'est du **ternaire dense** (blocs de 128 trits packés en base-3), pas les listes ±. Les listes existent bien dans le moteur — `list.rs` a exactement ça, `SignedDelta` : « deux listes triées de positions (+, −) par ligne, écarts en varint, **zéro bit de valeur** ». Mais je les ai écartées pour ces poids, et voici la mesure.

\## Les quatre encodages, sur les vrais trits du fichier

Densité non-nulle mesurée : **67,2–67,3 %**, identique sur *toutes* les familles testées (`ffn_up`, `ffn_down`, `ssm_out`, `attn_q`, `attn_v`, `output.weight`, `token_embd`, `blk.63`) — c'est une propriété du schéma ternaire, pas d'un tenseur.

| encodage | bits/poids | pour 26,87 G de poids | sur une carte 16 Go ? |
|---|---:|---:|---|
| **`SignedDelta`** (listes ±, varint) | **5,38** | **18,1 Go** | non |
| `BitmapSign` (1 b masque + 1 b signe + échelle) | 1,797 | 6,04 Go | oui |
| **ternaire dense** base-3 + f16/128 | **1,710** | **5,74 Go** | oui |
| Q2_0 actuel | 2,25 | 7,56 Go | oui |

Le ternaire dense gagne, et ce n'est pas un hasard : **l'entropie mesurée est exactement 1,585 b/poids = log₂3**. La distribution est uniforme (33,6 / 32,8 / 33,6 %), donc c'est le plancher informationnel — aucune représentation sans perte ne peut descendre en dessous, listes comprises. Les listes ne font que s'en éloigner : un écart de position tient dans un octet (les écarts moyens valent ~2), soit **8 bits par non-nul → 5,38 b/p à 67 % de densité**.

\## Le seuil, et pourquoi il n'est pas atteint ici

L'arithmétique est nette : les listes ± battent le dense ternaire sous **22 % de densité non-nulle** (8p < 1,585 → p < 0,198). C'est le même ordre que la frontière que le projet a déjà mesurée — le glossaire la fixe à **~22 % de densité d'activation** pour le chemin push. Mais cette frontière-là porte sur les **activations**, pas sur les poids d'un modèle ternaire, qui sont à 67 % par construction.

Et à 20 % de densité, les listes vaudraient 1,6 b/p contre 1,585 au dense : **même à ce niveau ce serait une quasi-égalité**, pas un gain. Les listes ne gagnent vraiment qu'en dessous de ~10 %, ou quand les valeurs gardent plus de 2 bits (là `SparseK` reprend l'avantage). Conclusion : **le ternaire seul ne fait pas payer les listes ; il faudrait un modèle 5 à 8× plus creux** — c'est la ligne « parcimonie imposée », dont la campagne a mesuré le prix : 13 % d'événements en moins pour 0,5 % de perplexité, et un gain CPU mangé par la contenti
… [1836 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Inspecter les ressources matérielles
- **T1** Lister le dépôt et les outils LLM
- **T1** Inspecter le garde-fou GPU et les binaires llama
- **T1** Chercher les mentions de modèles locaux
- **T1** Lister modèles locaux et lire la porte ressources
- **T1** Lire le lecteur GGUF maison
- **T1** Vérifier version llama.cpp et chaîne CUDA
- **T1** Télécharger l'en-tête du GGUF Q2_0
- **T1** Parser l'en-tête GGUF avec le lecteur Drave
- **T1** Vérifier les périphériques CUDA et le support Hadamard
- **T1** Lire les rapports 30B et débits mesurés
- **T1** Sonder le support d'architectures du binaire
- **T1** Localiser les bibliothèques llama/ggml
- **T1** Vérifier version et support du code source llama.cpp local
- **T1** Dater l'arrivée du support hadamard/Q2_0
- **T1** Télécharger le GGUF Q2_0 en fond
- **T1** Lire le réglage local mesuré
- **T1** Chercher le noyau Hadamard CUDA
- **T1** Tracer le hint Hadamard dans les backends
- **T1** Lire le noyau FWHT CUDA
- **T1** Lire le repli quand FWHT n'est pas disponible
- **T1** Vérifier le support 1024 côté CPU et le graphe
- **T1** Lire la construction du graphe Hadamard
- **T1** Confirmer le repli dense et le support qwen35 du binaire
- **T1** Vérifier la taille téléchargée
- **T1** Générer 48 jetons pour vérifier la cohérence
- **T1** Voir l'occupation GPU et CPU du processus
- **T1** Arrêter le processus et libérer la VRAM
- **T1** Vérifier la libération de la VRAM
- **T1** Lancer et lire le journal après 45 s
- **T1** Lire le journal du début à la fin
- **T1** Arrêter le processus de test
- **T1** Comparer l'arbre local à l'amont
- **T1** Cloner et compiler llama.cpp amont pour SM 7.5
- **T1** Chercher la ligne ternaire du projet
- **T1** Lire le journal CMake
- **T1** Identifier le compilateur compatible utilisé
- **T1** Compiler llama.cpp amont avec gcc-15
- **T1** Extraire les erreurs de nvcc
- **T1** Inspecter la déclaration rsqrt de glibc
- … et 35 autres

## 4. Mesures et résultats marquants

- **T1** `CPU(s) scaling MHz:                      51%`
- **T1** `| 33%   28C    P8             16W /  180W |       1MiB /  16384MiB |      0%      Default |`
- **T1** `| 33%   26C    P8              8W /  230W |       1MiB /  16384MiB |      0%      Default |`
- **T1** `/dev/nvme1n1p2  828G  123G  705G  15% /home`
- **T1** `7690c5f9 README — LE PALIER 1 DANS LA VITRINE : LE 34 M ÉCRIT 67 % DE MOTS RÉELS, LE 100 M 75 %, LE 100 M SUR 3,4 Go 85 % — LA DONNÉE EST LE LEVIER, PAS LA TAILLE (30× MOINS DE JETONS VUS)`
- **T1** `quantifié Q8_0 (507 Mo, 494 M de poids) tourne en **mode listes d'événements** sur le`
- **T1** `généré  : 38 tokens en 3.86 s  (9.85 tok/s)`
- **T1** `18:généré  : 38 tokens en 3.86 s  (9.85 tok/s)`
- **T1** `81:| **Débit de génération** | **10,5 tok/s** (int16) · 10,6 (int8) · **11,4 en dense** |`
- **T1** `97:soit 7,6 tok/s. **Le moteur d'événements est 38 % plus rapide que numpy+BLAS** — sans`
- **T1** `116:(8,5 tok/s) parce que sa boucle de produit scalaire était limitée par une chaîne`
- **T1** `118:11,4 tok/s. La comparaison ci-dessus est celle de deux implémentations soignées.*`
- **T1** `234:14,8 tok/s le moteur d'événements est maintenant **plus rapide que le noyau dense`
- **T1** `235:int8** (11,4 tok/s) sur la même machine.`
- **T1** `250:| Débit | 10,33 tok/s | 11,78 tok/s | +14 % |`
- **T1** `> 180,7 G événements — les trois modes empruntent donc bien des chemins`
- **T1** `126:3. Le gain de bout en bout est **×1,39** (28,3 → 39,2 tok/s) pour **+26 % de`
- **T1** `this NVLink pair (+54% on the 14B, +61% on Muse Glimmer), MoE wants -sm layer`
- **T1** `(+74% on Qwen3-30B-A3B), because expert routing already crosses the GPUs and`
- **T1** `cost about 18 % of prompt processing in tensor mode. It is now installed`
- **T1** `only. `-fa on` is still worth about 8 % prompt and 4 % generation over `-fa off`.`
- **T1** `| Codestral-22B | 5.2953 | kvarn4 | **0.001350** | 1.114 % | 98.41 % |`
- **T1** `| | | kvarn4 + tail 1024 | **0.001023** | 0.999 % | 98.62 % |`
- **T1** `| | | kvarn3 | 0.003439 | 1.762 % | 97.66 % |`
- **T1** `| | | kvarn3 + tail 1024 | 0.001611 | 1.283 % | 98.21 % |`
- **T1** `| | | kvarn2 | 0.016730 | 3.932 % | 94.81 % |`
- **T1** `| | | kvarn2 + tail 1024 | 0.007574 | 2.821 % | 96.63 % |`
- **T1** `| Qwen2.5-Coder-32B | 6.8171 | kvarn4 | 0.008304 | 2.699 % | 96.34 % |`
- **T1** `| | | kvarn4 + tail 1024 | 0.001203 | 1.082 % | 98.61 % |`
- **T1** `| | | kvarn3 | 0.011541 | 2.945 % | 95.87 % |`
- **T1** `| | | kvarn3 + tail 1024 | 0.001713 | 1.209 % | 98.41 % |`
- **T1** `| DeepSeek-R1-Distill-14B | 6.1787 | kvarn4 | 0.004297 | 1.947 % | 97.08 % |`
- **T1** `| | | kvarn4 + tail 1024 | 0.003533 | 1.783 % | 97.52 % |`
- **T1** `| | | kvarn3 | 0.008306 | 2.735 % | 96.34 % |`
- **T1** `| | | kvarn3 + tail 1024 | 0.005086 | 2.161 % | 96.98 % |`
- **T1** `| | | kvarn2 | 0.048065 | 6.503 % | 90.89 % |`
- **T1** `| Qwen2.5-VL-7B | 8.0991 | kvarn4 | 0.005571 | 1.937 % | 96.96 % |`
- **T1** `| | | kvarn4 + tail 1024 | 0.003981 | 1.730 % | 96.86 % |`
- **T1** `| | | kvarn3 | 0.011422 | 2.972 % | 95.29 % |`
- **T1** `| | | kvarn3 + tail 1024 | 0.005645 | 2.213 % | 96.67 % |`
- **T1** `| | | kvarn2 | 0.167363 | 11.773 % | 84.01 % |`
- **T1** `| | | kvarn2 + tail 1024 | 0.051440 | 6.597 % | 91.40 % |`
- **T1** `port 8000: a mean KLD of 0.00135 with 98.4 % top-p agreement is well inside`
- **T1** `- **kvarn2 is where it breaks.** On Qwen2.5-VL-7B a mean KLD of 0.167 and 16 %`
- **T1** `at 64-69 ms, with probabilities from 0.87 to 1.00. The endpoint also fills`
- **T1** `Decode loses 22 % by 16K, prefill loses 47 %. Prefill is what agentic turns`
- **T1** `Drafting is a repair for CPU offload, not a general speedup: ×3.2 when the`
- **T1** `weights do not fit, −18 % when they do. Check the pairing before trusting it —`
- **T1** `| `-cmoe --no-mmap` | 10.4 | **34** | prefill +42 % |`
- **T1** `| `-cmoe --no-mmap` + EAGLE3 | **12.9** | 33 | draft accepted 594/915 = 65 % |`
- **T1** `EAGLE3 is genuinely useful here (65 % acceptance, +24 % over the no-mmap`
- **T1** `DDR4-2133 at roughly 76 % efficiency.`
- **T1** `79 % of DDR4-2133's theoretical rate, which is what a healthy STREAM-style read`
- **T1** `**+47 % decode for one wrapper command**, and the single-socket row confirms why:`
- **T1** `The interleave gain itself reproduces (+42 %, 18.5 against 13.0), so the`
- **T1** `| `llama-server` small model + `/v1/decision` | 48-90 ms |`
- **T1** `| `/v1/decision`, first call | 279 ms (pays the prefill of instructions and field catalogue) |`
- **T1** `| `/v1/decision`, warm | **46-50 ms**, correct tool at p = 0.99-1.00 |`
- **T1** ``agent-kit/README-routage.md`), where it measured 95.8 % sensitivity on a 7B`
- **T1** `against 62.5 % on a 1.5B, so the larger model is the one to keep resident;`
- **T1** `| Qwen2.5-14B | dense | 38.6 | **59.6** | tensor, +54 % |`
- **T1** `| Qwen3-30B-A3B | MoE | **108.1** | 62.2 | layer, +74 % |`
- **T1** `| Muse Glimmer 30B | dense | 19.1 | **30.8** | tensor, +61 % |`
- **T1** `[still running after 60000ms; moved to background job bash-26]`
- **T1** `0, 7614 MiB, 0 %`
- **T1** `1, 122 MiB, 0 %`
- **T2** `//! 6,5 Go/s contre 380 Go/s en lecture locale et 20 Go/s sur CPU. Déplacer les`
- **T2** `blk.0.ffn_up.weight      codes=0.336 0.328 0.336 0.000  H=1.585 b/p  blocs-tout-zéro=0  échelles-pair-identiques=100.0%  d∈[0.007484,0.01799] distinctes=917`
- **T2** `blk.0.attn_qkv.weight    codes=0.336 0.328 0.336 0.000  H=1.585 b/p  blocs-tout-zéro=0  échelles-pair-identiques=100.0%  d∈[0.005802,0.03757] distinctes=1896`
- **T2** `blk.0.ffn_down.weight    codes=0.336 0.328 0.336 0.000  H=1.585 b/p  blocs-tout-zéro=0  échelles-pair-identiques=100.0%  d∈[0.00856,0.01823] distinctes=803`
- **T2** `blk.0.ssm_out.weight     codes=0.336 0.328 0.336 0.000  H=1.585 b/p  blocs-tout-zéro=0  échelles-pair-identiques=100.0%  d∈[0.01124,0.06201] distinctes=1324`
- **T2** `total Drave : 5.801 Go  (-23.8 %)`
- **T2** `variante échelles 8 bits : 5.591 Go  (-26.6 %)`
- **T2** `asm volatile("shfl.sync.down.b32 %0, %1, %2, 0x1f, 0xffffffff;"`
- **T2** `asm volatile("shfl.sync.bfly.b32 %0, %1, %2, 0x1f, 0xffffffff;"`
- **T2** `// des adresses distantes de `nb × 34` octets, donc chaque accès était une`
- **T2** `// transaction distincte — mesuré : la tête passait de 23 à 159 ms, et le`
- **T2** `// adresses consécutives (34 octets d'écart), donc une warp couvre ~1 Ko`
- **T2** `0.02.791.786 I perplexity: tokenization took 0.012 ms`
- **T2** `0.02.792.409 I perplexity: tokenization took 0.012 ms`
- **T2** `0.04.014.057 I perplexity: tokenization took 1279.86 ms`
- **T3** `83:   du projet : le chemin « push » (listes) bat le dense en dessous de ~22 % de`
- **T3** `blk.0.ffn_up.weight    densité=67.2% | SignedDelta= 5.38 b/p | BitmapSign=1.67 b/p | ternaire dense=1.71 b/p | Q2_0=2.25 b/p`
- **T3** `blk.0.ssm_out.weight   densité=67.2% | SignedDelta= 5.38 b/p | BitmapSign=1.67 b/p | ternaire dense=1.71 b/p | Q2_0=2.25 b/p`
- **T3** `blk.0.ffn_down.weight  densité=67.2% | SignedDelta= 5.38 b/p | BitmapSign=1.67 b/p | ternaire dense=1.71 b/p | Q2_0=2.25 b/p`
- **T3** `2 319 lignes de Rust sans dépendance, 5,3 G événements/s sur CPU, 16 jetons`
- **T3** `du projet : le chemin « push » (listes) bat le dense en dessous de ~22 % de`
- **T3** `output.weight            densité non-nulle = 67.3%`
- **T3** `token_embd.weight        densité non-nulle = 67.2%`
- **T3** `blk.3.attn_q.weight      densité non-nulle = 67.2%`
- **T3** `blk.3.attn_v.weight      densité non-nulle = 67.2%`
- **T3** `blk.3.ffn_up.weight      densité non-nulle = 67.2%`
- **T3** `blk.0.ssm_out.weight     densité non-nulle = 67.2%`
- **T3** `blk.63.ffn_down.weight   densité non-nulle = 67.2%`
- **T3** `94-| mesure | charge machine | −15 % d'événements → |`
- **T3** `96-| première campagne | modérée | **−12,7 %** de CPU |`
- **T3** `97-| seconde campagne | load 8-14 | **−3,0 %** de CPU |`
- **T3** `110-   l'entraîner** — mais le budget est modeste : ~13 % d'événements pour ~0,5 %`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : CMAKE_CUDA_FLAGS:STRING= CMAKE_CUDA_FLAGS_DEBUG:STRING=-g CMAKE_CUDA_FLAGS_MINSIZEREL:STRING=-O1 -DNDEBUG CMAKE_CUDA_FLAGS_RELEASE:STRING=-O3 -DNDEBUG CMAKE_CUDA_FLAGS_RELWITHDEBINFO:STRING=-O2 -g -DN
- **T2** : sign_widths: [5120, 6144, 17408] len(sign_values): 28672 valeurs: [-1, 1] noms de poids signés: 401 | inverse: ['token_embd.weight'] blk.0.ffn_up.weight      codes=0.336 0.328 0.336 0.000  H=1.585 b/p

