# FPGA et architecture native — six stratégies, leurs coûts, leurs portes

> **Document daté — dernière vérification : 2026-12-01** (voir § 11). Note de conception, pas une fiche de
> résultat : elle **calcule** à partir des mesures existantes et **projette** explicitement. La
> feuille de route courante est [`roadmap.md`](../pilotage/roadmap.md) ; l'état est
> [`en-cours.md`](../pilotage/en-cours.md).
>
> **Résumé —** Le modèle natif de 11 M change le régime du FPGA : **1,68 M d'événements par
> token** au lieu de **352,8 M** pour le 0,5 B Q8, et un fichier quantifié de **3,61 Mo**
> (mesuré sur la variante 11,3 M à 6 000 pas) pour **4,91 Mo** de M20K — à condition de ramener
> le KV à la **fenêtre 256** (0,69 Mo) ; la fenêtre 512 du point de contrôle fait déborder (104 %).
> Mais **84 % de l'arithmétique est l'attention** (projections 1,20 M + QK/AV 1,38 M), pas le FFN creux
> (**5,7 %**, 0,17 M) : la bonne implantation n'est pas un moteur d'événements homogène, c'est
> une **pipeline hétérogène par bloc** — DSP pour l'attention, LUT/événements pour le FFN,
> ALU et séquenceur pour le reste. Six stratégies, une recommandation par régime, et **une seule
> mesure à faire avant le RTL** : le fit du conteneur d'inférence (M1).
>
> **Chargement :** note de conception ; **ne pas charger par défaut**. Lire le résumé, puis § 4
> et § 8.

## 0. La réponse en une page

| # | stratégie | poids | datapath | cartes | 11,8 M (projeté) | quand elle gagne |
|---|---|---|---|---|---|---|
| **S1** | flux DDR3 | DDR3, 2 o/événement | PE événementiel, 44 voies | 1 | **1,5–2,5 k tok/s** | bring-up, secours, modèles > 12 M |
| **S2** | résident homogène | M20K, tuiles | PE événementiel tuilé | 1 | **6–20 k tok/s** | FFN creux dominant, pas l'attention |
| **S3** | **hétérogène par bloc** | M20K + DDR3 (positions, trace) | DSP dense + événements FFN + ALU | 1 | **10–40 k tok/s** | **le natif 11 M ; le meilleur fit** |
| **S4** | pipeline 4 cartes | M20K par étage | hétérogène par étage | 2–4 | **4×** (débit), latence + hops | 34 M+, ou capacité |
| **S5** | répliques | M20K par carte | S2/S3 par carte | 4 | **4×** | service, 11 M quantifié |
| **S6** | bit-sériel / ternaire | M20K | XNOR-popcount, shift-add | 1–4 | **2–4× densité** | modèle entraîné ternaire |
| **S0** | **le GPU (contrôle)** | VRAM | dense int8 | 1 | **30–100 k tok/s** | débit dense, grande échelle |

**Les trois phrases qui décident.**

1. **Le natif 11 M n'est pas le 0,5 B.** Le 0,5 B coûte 352,8 M d'événements par token et
   projette 13,7 tok/s sur une carte ; le natif coûte 1,68 M d'événements (210× moins) et tient
   dans l'ordre de grandeur de la mémoire embarquée. Le FPGA cesse d'être un lecteur de DDR3 ; il
   devient une machine résidente.
2. **Mais il est dominé par l'attention, pas par le FFN.** 84 % de l'arithmétique et 42 % des
   octets sont l'attention ; le FFN creux ne pèse que 6 % de l'arithmétique et 15 % des octets.
   Un moteur d'événements homogène optimise la mauvaise moitié du problème.
3. **La bonne stratégie est donc hétérogène et conditionnelle.** DSP pour les projections et
   QK/AV, événements pour le FFN creux, ALU/séquenceur pour les normes, le k-WTA, les routes et
   les sorties précoces. Une carte si le conteneur d'inférence passe sous **3,7 Mo** de poids ;
   sinon deux cartes en pipeline, ou le flux DDR3. **Aucune ligne de RTL avant M1.**

## 1. Ce que « natif » impose au matériel

### 1.1 Le graphe, pas la pile

L'architecture native ([`architecture-native.md`](../theorie/architecture-native.md)) n'est pas
un transformeur monolithique : c'est un **graphe de blocs typés** — `input`, `local_mixer`,
`sparse_ffn`, `state`, `early_head`, `thought`, `bridge`, `output` — avec des **routes**, des
**sorties précoces**, une **cellule de pensée** récurrente et un **pont** entre régions. Le
conteneur **DRVM** porte le graphe et les poids ; le format **DRVF** porte les activations, la
trace et le rejeu.

Le modèle de référence est `drave-n0` ([`modele-natif.md`](../theorie/modele-natif.md)) :
**11,8 M de paramètres**, 6 blocs, vocabulaire d'**octets** (256), 4 têtes, attention locale
(fenêtre 512 dans le point de contrôle disponible, 256 dans la spécification), FFN creux routé
(8 experts, top-2, k-WTA 0,25, support 10 %), 3 têtes précoces (blocs 1, 3, 5), pensée à 2 pas,
pont, têtes octet et RSN.

### 1.2 Trois flux, trois problèmes différents

| flux | nature | exemple | ce qu'il impose au matériel |
|---|---|---|---|
| **poids statiques** | listes valuées, prévisibles | `qkv`, `out`, `gate/up/down`, têtes | lecture séquentielle, accumulation, **push** |
| **activations dynamiques** | listes par token | sortie de bloc, k-WTA, KV | latence, dispersion, **pull** ou push |
| **état / KV** | dense, réutilisé | K/V de la fenêtre, état récurrent | mémoire **rapide** et **réutilisée**, pas du streaming |

Le PE événementiel existant ne traite que le premier flux : `acc[adresse] += x × poids` sur des
listes statiques. Il ne fait **ni** QK/AV (les clés changent à chaque token), **ni** softmax,
**ni** RMSNorm, **ni** RoPE ou positions, **ni** SiLU, **ni** routage, **ni** sortie précoce. Ce
sont précisément les postes qui dominent le natif 11 M (§ 3).

### 1.3 Ce que les briques existantes couvrent

| brique | état | couvre | ne couvre pas |
|---|---|---|---|
| `event_pe.sv` | vérifié sur 309 020 événements, synthétisé | `acc += x × w` 1 évt/cycle, 0 DSP | QK/AV, non-linéaire, contrôle |
| `event_reader.sv` | vérifié de bout en bout, 0,86 évt/cycle | listes DDR3 → flux | tuilage M20K, multi-token |
| image mémoire | `pack_lists.py` | listes par source, échappement | format DRVM, Huffman matériel |
| contrôleur DDR3 | **absent** | — | banques, rafraîchissement, reprises |
| séquenceur | **absent** | — | parcours des blocs, routes, early exit |
| chemin retour | **absent** | — | accumulateur → liste d'activations |
| opérations non matricielles | **absent** | — | RMSNorm, softmax, SiLU, positions |
| multi-cartes | **absent** | — | ring QSFP+, protocole, synchronisation |

Le constat de [`A5.4-fpga.md`](../pilotage/backlog/A5.4-fpga.md) reste vrai : il manque
**quatre pièces** pour un opérateur complet (contrôleur DDR3 réel, séquenceur, chemin retour,
non-matriciel). Cette note ajoute une cinquième : **le datapath dense de l'attention**.

## 2. Le point de départ mesuré

### 2.1 La carte

| ressource | valeur | source |
|---|---|---|
| FPGA | Stratix V GS D5 (`5SGSMD5`, pièce custom Microsoft) | [carte](../theorie/glossaire/entrees/fpga.md) |
| ALM | **172 600** | `carte-storey-peak.md` (dépôt `FPGA-Stratix-V`, hors dépôt) |
| M20K | **1 963** × 20 kbit = **4,91 Mo** | idem |
| DSP 18×18 | **1 590** | `rapport-pe-evenementiel.md` (dépôt `FPGA-Stratix-V`) |
| DDR3 | **9,66 Go/s** lecture, 4 Go | `carte-storey-peak.md` (dépôt `FPGA-Stratix-V`) |
| PCIe | **6,5 Go/s** par endpoint Gen3 ×8 | idem |
| QSFP+ | **4,8 Go/s** utiles par lien 40GbE | idem |
| cartes | **4** dans un *mining rig*, ring QSFP+, Ethernet dédié | [`A5.4-fpga.md`](../pilotage/backlog/A5.4-fpga.md) |

### 2.2 Les mesures qui bornent tout

| mesure | valeur | statut |
|---|---|---|
| PE événementiel | **176 ALM**, 0 DSP, 5 M20K, **112,5 MHz** | mesuré (synthèse) |
| lecteur DDR3 | **1 202 ALM**, 4 M20K, **109,9 MHz**, 0,86 évt/cycle | mesuré (simulation) |
| une voie complète | **1 378 ALM**, 16 M20K | mesuré |
| 44 voies = saturation DDR3 | **4,83 G évt/s**, **35 % ALM**, **35 % M20K** | calculé depuis les mesures |
| 0,5 B Q8, une carte, 51 voies | **~73 ms/token**, **13,7 tok/s** | projeté |
| 0,5 B Q8, CPU dense | **36,4 tok/s** | mesuré |
| 0,5 B Q8, GPU dense | **~770 tok/s** | déduit de la bande passante |
| GPU, dispersion | **29,37 G évt/s** | mesuré |

Les **44 voies** sont la saturation DDR3 à 110 MHz (lecteur compris) ; les **51 voies** sont le
Dimensionnement du 0,5 B dans le bilan (41 % de la puce) : deux calculs, deux hypothèses de
Fréquence et d'efficacité.

La conclusion de [`bilan-multi-materiel.md`](../../reports/bilan-multi-materiel.md) tient : sur le
0,5 B, **le FPGA ne bat pas le GPU** (38× plus lent sur les mêmes octets), et P1 a tranché en
faveur du noyau GPU. La question de cette note n'est pas de rouvrir P1 ; c'est de savoir si le
**natif 11 M** change le régime.

### 2.3 Le changement de régime

| | 0,5 B Qwen2.5 Q8 | natif 11,8 M |
|---|---:|---:|
| paramètres | 494 M | 11,8 M |
| événements/token | **352,8 M** (mesuré) | **1,68 M** (calculé) |
| octets de listes/token | ~0,7 Go | **3,36 Mo** (2 o/événement) |
| DDR3 à 9,66 Go/s | 72 ms | **0,35 ms** |
| tok/s, une carte, limité DDR3 | 13,7 (projeté) | **2,0 k** (calculé) |
| poids quantifiés | ~0,5 Go | **3,61 Mo** (mesuré, variante 11,3 M) |
| M20K disponible | 4,91 Mo | 4,91 Mo |

**210× moins d'événements, 200× moins d'octets.** Le FPGA passe d'un régime où il attend sa
DDR3 à un régime où le modèle tient, ou presque, dans la mémoire embarquée. C'est ce
changement — et non un gain de fréquence — qui rend le FPGA intéressant pour le natif.

## 3. Le modèle de coût

### 3.1 La formule

Pour un token, avec `E` événements, `P` PE, `f` fréquence, `η` efficacité, `B` octets et `BW`
bande passante :

```
T_token = max( E / (P · f · η) ,  B / BW ,  T_dense ,  T_contrôle )
```

- `T_dense` est le temps des opérations **dynamiques** (QK/AV, softmax) qui ne sont pas des
  listes de poids statiques ; il se calcule sur le tableau DSP ou sur une unité de produit
  scalaire, pas sur le PE événementiel.
- `T_contrôle` est le temps du séquenceur, des routes et des sorties précoces ; il est petit
  (quelques centaines de cycles par bloc) mais il peut devenir dominant si le modèle est
  minuscule.
- `η` vaut **0,86** pour le lecteur mesuré ; on l'applique aux projections. Pour un tableau
  tuilé, `η` est à mesurer (M2) ; on prend 0,80 comme hypothèse de travail.

### 3.2 Les octets réels du DRVM 11,8 M (mesuré)

Le fichier `work/listes/12m-lh-10.drvm` (hors dépôt) fait **11 654 548 octets** ; son manifeste
annonce 11 816 136 paramètres, 6 blocs, 8 experts, `top_k` 2, `kwta` 0,25, fenêtre 512,
`thought_steps` 2, têtes précoces aux blocs 1, 3, 5. Répartition par catégorie :

| catégorie | octets | part | ce que c'est |
|---|---:|---:|---|
| **attention** (`qkv` + `out`) | **4,838 Mo** | **41,5 %** | 6 blocs × (602 112 + 200 704 o f32) |
| **têtes** | **2,412 Mo** | **20,7 %** | 3 précoces + 6 locales + octet + RSN |
| **positions** | **1,835 Mo** | **15,7 %** | `pos.weight` 2 048 × 224 f32 |
| **FFN** | **1,708 Mo** | **14,7 %** | listes `liste-h` 10 % + routeur + biais |
| **pensée + pont** | **0,605 Mo** | **5,2 %** | 3 matrices 224 × 224 f32 |
| **embed + normes** | **0,257 Mo** | **2,2 %** | `embed`, `embed_canal`, LayerNorm |
| **total** | **11,655 Mo** | **100 %** | |

**Ce que ce tableau dit déjà.** Le FFN, malgré ses 9,3 M de paramètres, ne pèse que **15 %** du
fichier : le support à 10 % et le code `liste-h` ont fait leur travail. Le poste dominant est
l'**attention** (42 %), puis les **têtes** (21 %) et les **positions** (16 %). Les positions sont
un cas extrême : **1,84 Mo de table, mais une seule ligne lue par token** (224 valeurs) ; elles
n'ont rien à faire dans la M20K.

### 3.3 Les événements par token (calculé)

Le calcul compte les **poids lus** pour un token, avec le support réel (10 %) et le routage
top-2. Il exclut QK/AV, qui n'a pas de poids statique.

| poste | événements/token | part des événements statiques |
|---|---:|---:|
| projections d'attention (`qkv` + `out`) | **1 204 224** | **71,6 %** |
| FFN `gate` + `up` (top-2, 10 %) | 154 828 | 9,2 % |
| FFN `down` (top-2, k-WTA 25 %, 10 %) | 19 353 | 1,2 % |
| routeur (dense) | 10 752 | 0,6 % |
| tête octet | 57 344 | 3,4 % |
| tête RSN | 26 880 | 1,6 % |
| pont + pensée (entrée + 2 pas) | 200 704 | 11,9 % |
| embed + position + canal | 1 792 | 0,1 % |
| normes | 5 376 | 0,3 % |
| **total statique** | **1 681 254** | **100 %** |
| **QK/AV** (fenêtre 512, 4 têtes) | **1 376 256 MAC** | *hors total statique* |
| **arithmétique totale** | **3 057 510** | |

**Le partage qui commande l'architecture** : attention **84,4 %** (1,204 M + 1,376 M), FFN
**5,7 %** (0,174 M), têtes **2,7 %**, pensée + pont **6,6 %**, reste **0,2 %**. Le FFN creux
n'est pas le goulot du natif 11 M ; **c'est l'attention**.

![Ce que coûte le natif 11,8 M : l'attention domine les octets et les événements](../schemas/fpga-couts.svg)

### 3.4 Le fit sur une carte (M20K 4,907 Mo)

Le point de contrôle disponible a une fenêtre 512 ; la spécification vise 256. Le KV est compté
en int8, l'accumulateur à 0,10 Mo.

| configuration | poids | KV | accum. | total | % M20K | verdict |
|---|---:|---:|---:|---:|---:|---|
| DRVM f32 complet (11,65 Mo) | 11,65 | 1,38 | 0,10 | 13,13 | **268 %** | non |
| quantifié 3,61 Mo, fenêtre 512 | 3,61 | 1,38 | 0,10 | 5,09 | **104 %** | non (4 % au-dessus) |
| quantifié 3,61 Mo, fenêtre 256 | 3,61 | 0,69 | 0,10 | 4,40 | **90 %** | oui, tendu |
| quantifié 3,61 Mo, KV int4, fenêtre 512 | 3,61 | 0,69 | 0,10 | 4,40 | **90 %** | oui, tendu |
| **profil d'inférence** (§ 4.3), acc.+contrôle 0,15 | **3,25** | **0,69** | **0,15** | **4,09** | **83 %** | **oui** |
| quantifié 4,20 Mo, fenêtre 256 | 4,20 | 0,69 | 0,10 | 4,99 | **102 %** | non |

**Lecture.** Le fit n'est pas acquis : il dépend d'un **profil d'inférence** qui retire les
têtes mortes, met les positions en DDR3 et garde la fenêtre à 256. Le point mesuré de
**3,61 Mo** est la variante 11,3 M à 6 000 pas, seq 256 ; le point de contrôle 11,8 M à fenêtre
512, quantifié, n'a pas encore été produit. **C'est exactement la mesure M1.**

### 3.5 Les hypothèses, et ce qu'elles valent

| hypothèse | valeur | sensibilité | contrôle |
|---|---|---|---|
| événements statiques | 1,681 M | ±20 % → 1,35–2,02 M | M0 : compter sur le vrai modèle |
| QK/AV | 1,376 M MAC | fenêtre 256 → 0,688 M | M0/M1 : variante `court` |
| efficacité `η` | 0,86 (projections), 0,80 (tuiles) | ±10 % | M2 : simulateur |
| fréquence | 110–177 MHz | ×1,6 | M3 : synthèse |
| M20K utilisable | 90 % (4,42 Mo) | 85 % → 4,17 Mo | M1/M3 : placement |
| poids quantifiés | 3,61 Mo (mesuré) | 3,2–4,2 Mo | M1 : exporter |
| KV | int8, 0,69 Mo (fenêtre 256) | int4 → 0,35 Mo | M1 |
| prix de l'énergie | 8,3 nJ/événement (projeté, DDR3) | non extrapolable en résident | M5 : mesurer |

## 4. Les six stratégies

Chaque stratégie est une combinaison cohérente de cinq choix : **où vivent les poids**, **quel
datapath par bloc**, **combien de cartes**, **quel contrôle**, **quel format**. Les stratégies ne
sont pas exclusives : S3 utilise S2 pour le FFN, et S4 utilise S3 par étage.

![Six stratégies d'implantation FPGA du modèle natif](../schemas/fpga-strategies.svg)

### 4.0 S0 — le GPU, le contrôle négatif

Avant de proposer du FPGA, il faut nommer le concurrent. Sur le 0,5 B, le GPU dense fait
**~770 tok/s** (déduit) contre **13,7 tok/s** projetés pour une carte ; sur le natif 11 M, il
devrait faire **30–100 k tok/s** (projection : 22,6 MFLOP/token, 3,6 Mo de poids, 380 Go/s).
Le FPGA ne gagne **pas** le débit dense. Il peut gagner :

- la **résidence** : un modèle entier sur une carte, sans hôte GPU, sans DDR3 dans la boucle ;
- l'**énergie par token contre le CPU** (pas contre le GPU, où c'est une égalité au mieux) ;
- le **déterminisme** et le **rejeu** : les listes sont la trace ;
- la **distribution** : quatre cartes, un graphe, un ring ;
- la **latence** d'un petit modèle (brouillon spéculatif, service embarqué).

**Contrôle négatif** : si la seule métrique est le tok/s sur un modèle dense, S0 gagne et les
sections suivantes ne s'appliquent pas. C'est écrit pour que la note ne se lise pas comme une
promesse de revanche du FPGA.

### 4.1 S1 — le flux DDR3 (le chemin vérifié)

**Composition** : poids en DDR3, PE événementiel source-majeur, 44 voies, une carte, contrôle
FSM/hôte, format 2 o/événement.

**Exécution** : le lecteur parcourt les listes par source, le PE accumule, le chemin retour
écrit la liste d'activations du bloc suivant ; le modèle est exécuté bloc par bloc.

**Chiffres** : 4,83 G évt/s, 1,68 M évt/token → **2,0 k tok/s** (2,9 k sans KV, 1,75 k avec
`η` = 0,86). 35 % ALM, 35 % M20K, 0 DSP.

**Ce qu'elle préserve** : le bit-exact, le format DRVF, la simplicité, la compatibilité avec tous
les modèles (0,5 B, 34 M, 100 M). **Ce qu'elle coûte** : la DDR3 est le mur ; le KV et les
activations dynamiques ajoutent 1,38 Mo/token ; les listes de 2 o sont sous-optimales ; le PE
n'est pas fait pour l'attention.

**Quand elle gagne** : le bring-up, le secours, les modèles qui ne tiennent pas sur une carte,
et la démonstration du format. **Contrôle négatif** : un noyau dense (pull) qui lit les mêmes
poids ne doit pas être plus lent sur les blocs denses — s'il l'est, le push n'a pas d'avantage
sur ce bloc.

### 4.2 S2 — le résident homogène (le modèle dans la M20K)

**Composition** : poids en M20K, tableau de PE tuilé, une carte, FSM, format 2 o/événement.

**Exécution** : les poids sont distribués par tuiles de destinations (par exemple 32 × 32) dans
des bancs M20K ; le contrôleur diffuse la source active et sa valeur ; chaque tuile lit sa
sous-liste et accumule ; une réduction somme les tuiles à la fin de la matrice. Le KV reste en
M20K (fenêtre 256, 0,69 Mo) ou en DDR3 (fenêtre 512, 1,38 Mo/token).

**Chiffres** : 100 PE à 177 MHz = 17,7 G évt/s → **10,5 k tok/s** pour 1,68 M d'événements
(9,0 k avec `η` = 0,86) ; 200 PE → **21 k** (18 k avec `η`). Si QK/AV passent aussi par le PE
événementiel, E monte à 3,06 M et le débit tombe à **5,8 k–11,6 k** : c'est le plafond de S2.

**Ce qu'elle préserve** : le modèle entier sur une carte, le bit-exact, le déterminisme.
**Ce qu'elle coûte** : elle reste mauvaise sur l'attention (QK/AV dynamique), et le fit est
tendu (90–104 % M20K).

**Quand elle gagne** : un modèle dont le **FFN creux domine** (grands modèles à forte densité
d'experts), ou comme brique de S3 pour le FFN. **Contrôle négatif** : sur un bloc dense
(attention), S2 doit être **plus lente** que le tableau DSP de S3 ; si elle ne l'est pas, le DSP
n'apporte rien et S2 suffit.

### 4.3 S3 — l'hétérogène par bloc (le meilleur fit pour le natif)

**Composition** : poids en M20K (FFN + attention + têtes), **positions en DDR3**, KV en M20K
(fenêtre 256), DSP pour les projections et QK/AV, LUT/événements pour le FFN, ALU pour les
normes/softmax/SiLU, FSM ou soft-core pour les routes et les sorties précoces.

**Le profil d'inférence** — c'est le cœur de la stratégie :

| poste | traitement | octets |
|---|---|---:|
| attention `qkv` + `out` | int8, DSP, M20K | 1,21 Mo |
| FFN `gate/up/down` | listes 10 %, événements, M20K | 1,71 Mo |
| têtes octet + RSN | int8, DSP, M20K | 0,09 Mo |
| pensée + pont | int8, DSP, M20K | 0,15 Mo |
| embed + normes | int8/f32, M20K | 0,09 Mo |
| **poids** | | **3,25 Mo** |
| positions (2 048 × 224) | **DDR3**, une ligne par token | 1,84 Mo (hors M20K) |
| têtes locales (6 × 256 × 224) | **retirées** : sorties mortes en inférence | 0 (1,38 Mo f32 évités) |
| têtes précoces (3 × 256 × 224) | **optionnelles** : seulement si l'early exit est mesuré | 0,69 Mo f32 ou 0,17 Mo int8 |
| KV fenêtre 256, int8 | M20K | 0,69 Mo |
| accumulateurs + contrôle | M20K | 0,15 Mo |
| **total sur puce** | | **4,09 Mo (83 % M20K)** |

Les têtes locales `local_heads.0..5` sont calculées par le `forward` d'entraînement mais
n'alimentent ni `logits` ni `rsn` ; ce sont des **sorties mortes** pour l'inférence. Les retirer
économise 1,38 Mo f32 (0,35 Mo int8) sans changer les logits. Les positions ne sont lues qu'une
ligne par token : 224 valeurs, 0,9 Ko — les laisser en DDR3 coûte **0,9 Ko/token**, pas 1,84 Mo
de M20K. C'est le double gain qui fait passer le fit de 104 % à 83 %. Le total **exclut les têtes
précoces** : avec elles (0,17 Mo int8), on est à **4,26 Mo (87 %)** — l'early exit n'est pas
gratuit en mémoire, même s'il l'est en contrôle.

**Chiffres** : l'attention dense (2,58 M MAC) sur le tableau DSP : 1 590 DSP à 200 MHz, 1 MAC/DSP/cycle
= 318 GMAC/s → **8,1 µs** ; à 50 % d'utilisation, 16 µs. Le FFN (0,174 M évt) sur 100 PE à
177 MHz → **10 µs**. Les normes/softmax/SiLU : quelques µs. Le token est donc entre **20 et
40 µs**, soit **25–50 k tok/s** ; avec une marge de sécurité (DSP à 25 %, contrôle, latence),
**10–40 k tok/s**, central **20 k**. L'énergie suit : à 40–60 W, **2–6 mJ/token**.

**Ce qu'elle préserve** : le bit-exact par bloc (le contrat DRVM), la trace DRVF, la
substituabilité (le DSP et le PE sont deux implémentations du même bloc), le déterminisme.
**Ce qu'elle coûte** : le plus de RTL — tableau DSP, softmax, RMSNorm, SiLU, séquenceur, deux
layouts (row-major dense, source-majeur creux), gestion du KV. C'est la stratégie la plus
ambitieuse et la plus adaptée.

**Quand elle gagne** : le natif 11 M, l'inférence résidente, le service basse consommation, le
brouillon spéculatif. **Contrôle négatif** : le même modèle avec S1 doit être **plus lent** sur
le même matériel (sinon la complexité DSP ne paie pas) ; et S3 sans early exit ni routes doit
être **bit-exact** avec le CPU bloc par bloc.

### 4.4 S4 — le pipeline 4 cartes (le graphe réparti)

**Composition** : les blocs sont répartis sur 2–4 cartes ; chaque carte garde ses poids en M20K
et exécute son étage ; les activations traversent le ring QSFP+ (4,8 Go/s) ; un protocole de
pipeline (token t sur l'étage k, token t+1 sur l'étage k−1) donne le débit.

**Chiffres** : 6 blocs sur 4 cartes = 1,5 bloc/carte ; 2,9 Mo de poids f32 par carte (ou 0,9 Mo
quantifié), KV 0,35 Mo, accumulation : **67 % M20K**. Débit : 4× un étage, soit **30–80 k
tok/s** en régime établi ; latence d'un token : 4 étages + 3 sauts de ring, **~100 µs**, soit
**10 k tok/s** en mono-flux. Le ring ne porte que **448 o/token** (l'état caché), pas les poids :
à 10 k tok/s, 4,5 Mo/s, **1 000× sous les 4,8 Go/s**.

**Le f32 n'est pas un argument de qualité.** Le PE et le DSP calculent en int8 ; stocker le
master en f32 ne fait que déplacer la quantification au chargement. Les 4 cartes servent la
**capacité** (un modèle qui ne tient pas compressé) et la **démonstration du réparti**, pas la
précision.

**Ce qu'elle préserve** : la capacité (un modèle qui ne tient pas sur une carte), la
décomposabilité du graphe, la démonstration du réparti. **Ce qu'elle coûte** : le ring n'est
**pas apprivoisé** (aucun exemple 40G publié sur cette carte ; P2 doit mesurer 4,8 Go/s), la
synchronisation, le déséquilibre des étages, et le fait que le débit ne fait pas tout : le ring
n'est utile que si le modèle **ne tient pas** sur une carte, ou si l'on veut démontrer le
réparti.

**Quand elle gagne** : le 34 M (8–10 Mo quantifiés, 2,5 Mo/carte), le 100 M, la démonstration
multi-cartes, le placement par bloc. **Contrôle négatif** : une seule carte doit suffire au
11 M quantifié ; si le pipeline 4 cartes ne fait pas au moins **3×** une carte sur le même
modèle, le ring coûte plus qu'il ne rapporte.

### 4.5 S5 — les répliques (le service)

**Composition** : le même modèle quantifié sur chacune des 4 cartes ; l'hôte répartit les
séquences ; aucun ring, aucune synchronisation.

**Chiffres** : 4× S2/S3, soit **40–80 k tok/s** pour le 11 M quantifié. C'est la manière la
plus simple d'utiliser les 4 cartes, et la plus robuste : une carte tombe, les trois autres
continuent.

**Ce qu'elle préserve** : la simplicité, l'indépendance des flux, la latence. **Ce qu'elle
coûte** : il faut que le modèle tienne sur **une** carte (donc M1 d'abord), et elle n'aide pas
les modèles plus gros.

**Quand elle gagne** : le service du 11 M, le batch, le débit. **Contrôle négatif** : si le
modèle ne tient pas sur une carte, S5 est **impossible** — ce n'est pas une stratégie de
secours, c'est une stratégie conditionnelle.

### 4.6 S6 — le bit-sériel / ternaire (le futur entraîné)

**Composition** : poids 1–2 bits, PE à découpage temporel (bit-serial) ou XNOR-popcount,
accumulation entière, une ou plusieurs cartes.

**Chiffres** : 2–4× plus de poids par M20K ; en XNOR-popcount, plusieurs poids par cycle ; en
bit-serial, plus de cycles par poids mais moins de logique. Le PE actuel (int8, **176 ALM,
0 DSP, 112,5 MHz**) montre que l'arithmétique entière n'a pas besoin de DSP ni de fréquence ;
le ternaire est un cas plus simple, **non synthétisé seul**. La qualité est le prix : sur le
natif 11 M, le support 10 % en ternaire coûte **+0,43 bpb** contre int8 (2,5246 contre 2,3186), et le dense ternaire
est à 2,8282. **Le ternaire n'est pas gratuit ; il doit être entraîné**, pas appliqué après
coup.

**Quand elle gagne** : un modèle natif **entraîné ternaire** (la niche du format), l'énergie,
la densité. **Contrôle négatif** : un modèle ternaire après coup doit être **refusé** comme
référence de qualité ; seule une formation ternaire compte.

### 4.7 La méthode d'implémentation

| voie | outil | ce qu'elle apporte | ce qu'elle coûte |
|---|---|---|---|
| **RTL** | SystemVerilog, iverilog, Quartus 21.1 | contrôle, aire, fréquence ; l'existant | lenteur de développement |
| **HLS / OpenCL** | SDK Intel (support Stratix V historique, 17.1) | développement plus rapide en théorie | **hors chaîne validée** : non installé/testé ici ; le RTL reste la voie |
| **soft-core** | Nios II / RISC-V | graphe, routes, DRVM, slow-path | 5–10 k ALM, fmax, logiciel |
| **générateur Python** | script → RTL | tableaux de tuiles paramétrés | outillage à écrire |

La conclusion pratique : **RTL pour le datapath, soft-core pour le contrôle** ; HLS/OpenCL
n'est pas dans la chaîne validée du dépôt (le support Stratix V est
[historique](https://www.intel.com/content/www/us/en/docs/programmable/683645/17-1/legacy-board-support.html)),
donc on ne le suppose pas. Le séquenceur peut être une FSM pour le v0 (les six blocs sont
connus), et un soft-core seulement si les routes/early exit changent souvent.

## 5. Comparaison et décision

### 5.1 La table de comparaison

Les valeurs 11,8 M sont des **projections calculées** (§ 3) ; les valeurs 34 M sont des
extrapolations ; les mesures sont dans la colonne « statut ».

| | S0 GPU | S1 DDR3 | S2 résident | **S3 hétérogène** | S4 pipeline | S5 répliques | S6 bit-sériel |
|---|---:|---:|---:|---:|---:|---:|---:|
| poids | VRAM | DDR3 | M20K | **M20K + DDR3 (pos)** | M20K/étage | M20K/carte | M20K |
| 11,8 M tok/s | 30–100 k | 1,5–2,5 k | 6–20 k | **10–40 k** | 30–80 k (4×) | 40–80 k (4×) | 2–4× S2 |
| 34 M tok/s | 10–30 k | 0,7–1 k | non (fit) | non (fit) | 5–10 k (4 cartes) | non (fit) | 2–4× |
| ALM | — | 35 % | 25–45 % | **40–55 %** | par carte | par carte | 20–35 % |
| M20K | — | 35 % | 85–95 % | **80–90 %** | 60–70 %/carte | 85–95 % | 50–70 % |
| DSP | — | 0 | 0 | **1 000–1 590** | par étage | par carte | 0 |
| énergie/token | 2,5–8 mJ | 15–20 mJ | 3–7 mJ | **2–6 mJ** | 2–6 mJ | 2–6 mJ | 1–3 mJ |
| RTL | — | **faible** | moyen | **élevé** | élevé | moyen | élevé |
| risque | — | DDR3, contrôleur | fit, fmax | **DSP, contrôle** | **ring** | fit | qualité |
| statut | mesuré/déduit | briques mesurées | calculé | **calculé** | calculé | calculé | calculé |

### 5.2 L'arbre de décision

| condition | stratégie |
|---|---|
| le modèle tient sur une carte après quantification (M1) | **S3** sur une carte (10–40 k tok/s) ; **S5** pour le service 4× |
| il tient sur deux cartes, pas sur une | **S4-2** (pipeline deux cartes) |
| il ne tient pas sur deux cartes | **S4-4** (pipeline quatre cartes) ou **S1** (DDR3, une carte, plus lent) |
| le débit dense est la seule métrique | **S0** (GPU) |
| le modèle est entraîné ternaire | **S6** |
| le ring n'est pas prêt | **S1/S2/S3** sur une carte |

### 5.3 La recommandation par régime

| régime | stratégie | ce qu'on gagne | ce qu'on accepte |
|---|---|---|---|
| **bring-up, premier token** | **S1** | bit-exact, format, confiance | 1,5–2,5 k tok/s, DDR3 |
| **natif 11 M, une carte** | **S3** si M1 passe ; sinon S4-2 ou S1 | 10–40 k tok/s, 2–6 mJ/token | RTL, DSP, fit tendu |
| **service 11 M** | **S5** (4 répliques) | 4×, simplicité | modèle quantifié |
| **34 M+** | **S4** (2–4 cartes) | capacité, réparti | ring, synchronisation |
| **démonstration du graphe** | **S4** | blocs sur cartes, routes | ring |
| **recherche de format** | **S6** | densité, énergie | qualité ternaire |
| **débit dense pur** | **S0** | 30–100 k tok/s | pas de FPGA |

**La phrase.** Pour le natif 11 M, le FPGA n'est pas un accélérateur de matrices : c'est une
**machine à blocs hétérogènes** qui garde le modèle sur la puce, l'attention sur les DSP, le FFN
creux sur les LUT, et le graphe dans un séquenceur. C'est la seule architecture qui respecte à
la fois la structure du modèle et la contrainte de la carte.

## 6. Les leviers de graphe (orthogonaux)

Ces leviers ne changent pas le datapath ; ils changent **ce qu'on exécute**. Ils sont tentants
parce qu'ils sont gratuits en matériel ; ils sont dangereux parce que leur qualité n'est pas
mesurée sur le natif.

### 6.1 Les sorties précoces

Le graphe a trois têtes précoces (blocs 1, 3, 5). Le matériel peut sauter des blocs : un mux,
une horloge gatée, quelques cycles. Le gain théorique est linéaire en profondeur : sortir après le
bloc 1 (2 blocs sur 6) économise 67 % du calcul. Mais **la qualité de la sortie précoce n'est pas
mesurée sur le natif**. Sur un 0,5 B, la borne du routeur parfait était **17 %** des paires, et
le routeur réel **perdait 0,30 point** de justesse ([`rapport-design-H-sorties-precoces.md`](../../reports/rapport-design-H-sorties-precoces.md)) ;
le budget de décision montre que la profondeur est le levier dominant, mais il ne dit rien de la
qualité ([`rapport-budget-decision.md`](../../reports/rapport-budget-decision.md)).

**Règle** : l'early exit n'entre **pas** dans le budget de base. Il est un **gain conditionnel**,
mesuré par une porte (M0 : accord de la tête précoce sur le corpus épinglé). S'il ne passe pas,
le matériel doit pouvoir exécuter les 6 blocs, et c'est le cas.

### 6.2 Les routes

Une route est une condition exécutée (`position > seuil` → profil `alors`, sinon `sinon`). Le
format la porte, le moteur Rust l'exécute, le moteur numpy la refuse
([`rapport-n3-route.md`](../../reports/rapport-n3-route.md)). Sur FPGA, c'est un comparateur et
un mux. Mais la politique — **quand** router — n'est pas transférée : R0.5/R06 ont montré qu'un
seuil global ne transfère pas. **Règle** : le matériel exécute les routes ; le gain de qualité
n'est pas compté sans une mesure native.

### 6.3 La pensée

Deux pas `tanh` dans le point de contrôle ; la cellule est contractante (λ < 1). Le coût est
**0,10 M d'événements** (deux matrices 224 × 224 + l'entrée), soit **3,3 %** de l'arithmétique
(**6,6 %** avec le pont). Sur
FPGA, elle se multiplexe sur le même datapath : pas de matériel dédié, quelques microsecondes.
Le levier est la **qualité** (le nombre de pas), pas le débit.

### 6.4 Le batch

Le batch (plusieurs séquences ou positions) réutilise les poids : pour un flux DDR3, il divise
les octets de poids par `B`, mais il multiplie le travail par `B` ; il ne fait donc que déplacer
le goulot de la mémoire vers le calcul. Pour S1, qui est déjà à 0,86 évt/cycle, **le batch ne
crée pas de cycles** : il ne paie que si l'on ajoute des PE ou si l'on passe à S3. Pour S3, le
batch améliore l'utilisation des DSP et masque la latence ; il est naturel sur les répliques
(S5). **Règle** : le batch est un levier de **service**, pas un remède au sous-dimensionnement.

### 6.5 Le décodage spéculatif

Le natif 11 M est petit et rapide : il peut servir de **brouillon** pour un modèle plus gros
(0,5 B ou 30 B) exécuté sur le GPU. Le FPGA produit `k` tokens à 10–40 k tok/s, le GPU vérifie
en un passage. Le gain dépend du **taux d'acceptation**, qui dépend de la qualité du brouillon —
et le natif 11 M est faible (PPL 2,40, 0,87 de mots valides). C'est une **hypothèse** : elle
demande une mesure d'acceptation, pas une projection. Si elle tient, c'est le meilleur usage du
FPGA : pas remplacer le GPU, mais **accélérer sa boucle de décodage**.

### 6.6 Le partage préremplissage / décodage

Le préremplissage est un GEMM dense (GPU) ; le décodage est un GEMV séquentiel, limité par la
latence et la mémoire (FPGA). Un partage possible : GPU pour le préremplissage, FPGA pour le
décodage, KV transféré par PCIe. Le KV du natif 11 M est petit (0,69 Mo), le transfert coûte
~0,1 ms ; c'est jouable. Mais la synchronisation par bloc et le transfert de KV entre deux
machines ajoutent une complexité qui n'est justifiée que si le FPGA est **beaucoup** plus
efficace en décodage. **Règle** : c'est une architecture de système, à mesurer après M5, pas
avant.

## 7. Ce que le FPGA ne fera pas

- **Battre le GPU sur le débit dense.** 0,5 B : 38× plus lent ; 11 M : 3–5× plus lent
  probablement. La niche n'est pas là.
- **Remplacer le GPU.** Le FPGA est un **complément** : résidence, énergie, déterminisme,
  distribution, brouillon.
- **Corriger la qualité du modèle.** Un 11 M à PPL 2,40 reste un banc de mécanismes ; le FPGA
  l'exécute plus vite, il ne le rend pas plus intelligent.
- **Faire fonctionner l'early exit par décret.** Le matériel sait sauter des blocs ; la qualité
  de la sortie précoce n'est pas acquise.
- **Se passer de la quantification.** Le fit à 3,61 Mo suppose int8 + support 10 % + têtes
  mortes retirées ; le f32 complet fait 11,65 Mo et ne tient pas.

## 8. Le plan de mesure

Du moins cher au plus cher. **Aucune ligne de RTL avant M1.**

| id | question | dispositif | critère | contrôle négatif | coût |
|---|---|---|---|---|---|
| **M0** | combien d'événements par token ? | instrumenter le forward natif (ou compter les masques) sur le corpus épinglé | E = 1,68 M ± 20 % ; attention > 70 % des événements statiques (84 % avec QK/AV) | un modèle dense doit compter **tous** ses poids ; un token aléatoire doit donner le même compte (poids statiques) | 1 j CPU |
| **M1** | le modèle tient-il sur une carte ? | exporter le profil d'inférence : `--dense-tout`, têtes locales retirées, positions hors puce, fenêtre 256 ; mesurer les octets | poids ≤ 3,7 Mo ; total ≤ 4,4 Mo (90 % M20K) ; **M1a** : bpb de quantification ≤ 0,001 ; **M1b** : fenêtre 256 contre 512 mesurée à part (changement de fonction) | le DRVM f32 complet doit dépasser 4,9 Mo (11,65) ; un élagage aléatoire doit dégrader la bpb ; la fenêtre 256 doit être **mesurée**, pas supposée gratuite | 1 j CPU |
| **M2** | le tuilage tient-il ses promesses ? | simulateur de tuiles (Python/SystemC/iverilog) sur un bloc réel ; comparer source-majeur et tuiles | ≥ 0,8 évt/cycle/PE sur l'attention dense ; < 10 % de conflits de bancs ; accumulateur bit-exact | le même bloc en dense doit être **plus rapide** en DSP qu'en événements (sinon S3 ne paie pas) | 1 sem. |
| **M3** | 100–200 PE tiennent-ils en fréquence ? | synthèse d'un tableau de 64 tuiles avec bancs M20K ; extrapolation | fmax ≥ 150 MHz ; ≤ 203 ALM/PE ; pas de congestion | un tableau source-majeur équivalent ; le tuilage ne doit pas être pire sur le dense | 1 sem. |
| **M4** | le ring tient-il 4,8 Go/s ? | P0/P2 du rig : cartes visibles, JTAG, PCIe, I2C QSFP, deux cartes en ring | 4,8 Go/s mesurés, 4 cartes visibles, aucune erreur silencieuse | une seule carte en loopback ; un câble retiré doit **échouer**, pas ralentir | 1–2 j matériel |
| **M5** | un token sur carte | un bloc bit-exact vs CPU, puis le modèle complet ; mesurer tok/s, watt, température | logits à 1e-4 ; ≥ 1 k tok/s ; ≤ 75 W | la référence CPU ; un poids faux doit diverger ; le compte d'événements doit égaler M0 | 2–3 sem. |
| **M6** | 4 cartes : répliques ou pipeline ? | S5 puis S4 ; mesurer le scaling, la latence du ring, le déséquilibre | ≥ 3,5× une carte en répliques ; ≥ 3× en pipeline | une carte désactivée doit faire chuter le débit, pas rester identique | 1 sem. |

**L'ordre est une dépendance, pas une préférence** : M1 décide S3 contre S4 ; M2/M3 décident du
nombre de PE ; M4 décide du ring ; M5 décide de la réalité ; M6 décide du service.

## 9. Ce qui pourrait rendre cette étude fausse

| affirmation | ce qui la rendrait fausse | contrôle |
|---|---|---|
| E = 1,68 M | les têtes locales/précoces sont toutes exécutées (+0,4 M) ; le routage change | M0 |
| l'attention domine | le FFN est plus dense que 10 %, ou l'early exit saute des blocs | M0/M1 |
| le modèle tient en 3,61 Mo | le point 11,8 M quantifié fait > 4,2 Mo ; la M20K utile < 90 % | M1/M3 |
| S3 fait 10–40 k tok/s | le DSP ne tient pas 25 % d'utilisation ; fmax < 110 MHz ; congestion | M2/M3 |
| l'énergie est 2–6 mJ/token | la carte consomme 75 W à 10 k tok/s (7,5 mJ) | M5 |
| le ring à 4,8 Go/s | pas de bring-up 40G ; la synchronisation coûte plus que le gain | M4 |
| le GPU reste devant | un noyau GPU meilleur, ou un modèle plus petit | S0, à remesurer |
| l'early exit paie | la tête précoce ne maintient pas la qualité | M0 (porte qualité) |
| la fenêtre 256 est gratuite | elle change la fonction : la bpb ou le banc de génération se dégrade | M1b |
| le natif 11 M est utile | le modèle ne compose pas (0,87 mots valides) ; le FPGA n'y change rien | banc de génération |

## 10. Sources et reproductibilité

**Mesures et fiches**

- [`bilan-multi-materiel.md`](../../reports/bilan-multi-materiel.md) — PE, lecteur, 44 voies, 0,5 B.
- `rapport-pe-evenementiel.md` et `rapport-lecteur-ddr3.md` (dépôt `FPGA-Stratix-V`,
  hors dépôt) — 176 ALM, 0 DSP, 112,5 MHz ; 1 202 ALM, 0,86 évt/cycle.
- [`rapport-gpu-scatter.md`](../../reports/rapport-gpu-scatter.md) — 29,37 G évt/s.
- [`rapport-natif-listes-12m.md`](../../reports/rapport-natif-listes-12m.md) et
  [`listes-natif-12m.json`](../../reports/listes-natif-12m.json) — 3,61 Mo, 10 %, bpb, Pareto.
- [`rapport-budget-decision.md`](../../reports/rapport-budget-decision.md) et
  [`rapport-design-H-sorties-precoces.md`](../../reports/rapport-design-H-sorties-precoces.md) —
  profondeur, early exit.
- [`rapport-n3-route.md`](../../reports/rapport-n3-route.md) — routes exécutées, politique non transférée.

**Architecture et format**

- [`architecture-native.md`](../theorie/architecture-native.md) — DRVM, `drave-n0`, les blocs.
- [`modele-natif.md`](../theorie/modele-natif.md) — le graphe, les contrats, l'indifférence.
- [`format-flux.md`](format-flux.md) — DRVF, les listes, le rejeu.
- [`A5.4-fpga.md`](../pilotage/backlog/A5.4-fpga.md) — la ligne, les pièces manquantes, P1/P2.

**Reproductible**

```bash
# le DRVM natif et sa ventilation (fichier hors dépôt)
python3 tools/drvm.py inspect work/listes/12m-lh-10.drvm

# le calcul des événements et du fit (script de travail, hors dépôt)
python3 work/cout_fpga.py
```

Les formules sont dans § 3.1 ; les octets sont lus dans le DRVM, les événements sont calculés
depuis les dimensions et le support mesuré (0,900174). Le point **3,61 Mo** est mesuré dans
`reports/listes-natif-12m.json` (`pareto_6000.hubs_10_liste`) ; le point **11,65 Mo** est le
DRVM 11,8 M à fenêtre 512, non quantifié. **Le point 11,8 M quantifié n'existe pas encore :
c'est M1.**

## 11. Mise à jour du 2026-12-01 — les cartes deviennent programmables, le 40G arrive sur Hauru

> **Mise à jour du 07/12.** La **licence est validée** (`safe_idle` compile 0 erreur), le **x8 de
> référence** est prêt (SVF + JIC), le **fit M1** est calculé à **4,40 Mo** (89,7 % M20K) à fenêtre
> 256 — 5,09 Mo à 512. **Hauru n'a pas de slot libre**, mais le **riser 2×NVMe x8x4x4** rouvre
> F+ à x8 (Radeon retirée, NIC x8 + 2 NVMe, labo dans Slot2_CPU2 ou le slot NVMe libéré) — à
> vérifier (BIOS, riser, `LnkSta`). Le ring A et la PHY 40G d'abord. Le blocage restant est le
> **RTL** (PHY 40G, `ring_gateway`).

**Les faits nouveaux.** Les 4 cartes Storey Peak du *mining rig* (`GW-B856D`) passent de
« montées » à **programmables sous peu** : Quartus Prime Standard **21.1** est installé (la seule
édition qui compile Stratix V), le JTAG passe par le FT232H (`tools/jtag_*.sh`), le bitstream
`safe_idle` évite le blocage du POST, et les noyaux **K1** (distance L2 V14, 14 DSP, 2 cycles) et
**K2** (Bellman-Ford §334) sont en RTL avec leurs testbenches. Le **blocage** est la
**licence Quartus** (levée le 07/12). Le rig lui-même est une carte B85 de minage :
Celeron G1840 (2 cœurs), **8 Go DDR3 single-channel**, **aucun disque**, 1 GbE, 3 ports PEG ×16
Gen3 + 5 slots PCH ×1 Gen2 — le **plan de contrôle**, pas un hôte de calcul. Une carte **40GbE**
va être ajoutée à Hauru (le T7910) pour relier la machine à la chaîne : le Slot2_CPU2 (×16, node
NUMA 1) est libre si les 4 cartes restent au rig ; le Slot3 est ×4 Gen2 (2 Go/s, **sous** le 40G).

**Où ça sert, dans l'ordre de valeur pour Drave.**

1. **Le bus d'événements matériel — la piste nouvelle.** Les 4 cartes comme **nœuds du bus**, le
   ring QSFP+ (4,8 Go/s par lien) et le 40G vers Hauru : les **listes valuées** (le format RSN)
   sont **validées à la ligne** — le codec **`liste-h`** (×2,10 et −38 % en logiciel), les
   **identités RSN** (SHA-256 + produit de premiers, le 42/42 du bloc preuve) en matériel, la
   **trace** (le flux A6.2 : **16,6 Mo par passe de 128 jetons**, soit 130 Ko/token) et le
   **rejeu déterministe**. Débit : 10–40 k tok/s × 130 Ko = **1,3–5,2 Go/s** ; le ring à 4,8 Go/s
   est **à la limite** au haut de la plage — la note « quasi jamais le goulot » vaut pour quelques
   centaines de Ko par itération, pas pour le flux A6.2.
2. **Le natif 11 M en S3, puis le 34 M/73 M en S4.** **M1** (le fit ; **calcul 4,40 Mo à 256**,
   5,09 Mo à 512) reste la première
   mesure ; les 4 cartes rendent le **S4** (pipeline 4 étages) et le **S5** (répliques)
   exécutables. Le 73 M (293 Mo de DRVM, ~18 Mo à 2 bits) ne tient **pas** en M20K → DDR3 et S4.
3. **Les noyaux V14 (K1/K2) à l'ingestion.** La distance L2 aux 14 atomes (la projection V14 de
   Panini, le `signer_en`) et le graphe §334 (N6.7) ; les 4 cartes en **data-parallel** (aucun
   ring nécessaire) pour signer les **16 300 documents**, l'OCR, les **13 paires** de livres.
4. **Le bord / le quotidien.** Le natif 11 M (3,61 Mo) résident : latence **déterministe**,
   énergie ; le 3B Q4 (2,1 Go) tient en DDR3 mais à **~4,6 tok/s** (9,7 Go/s) — le GPU garde la
   vitesse.
5. **Le 40G sur Hauru.** Le lien **hôte ↔ ring** ; **pas** un chemin local plus rapide que le
   PCIe ×8 (6,5 Go/s) : son rôle est le **ring externe** (les cartes déportées), le **banc
   d'essai** du ring avant de sortir les cartes, et le lien Hauru ↔ rig.

**Ce que les 4 cartes ne changent pas.** Le GPU garde le **débit dense** (29,37 G év/s contre
19,3 projetés ; 30–100 k tok/s contre 10–40 k), les **30B experts** (210 Go/passe ; la DDR3
9,7 Go/s contre la HBM), l'entraînement, et la capacité au-delà de la DDR3. Le FPGA reste un
**complément** : résidence, énergie, déterminisme, distribution, **bus**.

**L'ordre des mesures** (le § 8, mis à jour) : **la licence faite** ; **M1** (le fit du
conteneur 11 M) ; **M4** (le ring : 2 cartes, le lien QSFP+ en PRBS — **aucun exemple public** sur
cette carte, c'est le risque n° 1 —, les 4 cartes visibles, le PCIe) ; **M0** (les événements par
token) ; **la spécification du bus** (le format des listes sur le fil, le codec) ; **les noyaux
K1/K2 sur le corpus** ; puis M2/M3/M5/M6.

**Les décisions à prendre.** (a) la **licence** est **faite** ; (b) le budget du **bringup du ring**
(le risque QSFP+) ; (c) la **place du 40G** sur Hauru (Slot2_CPU2 ×16 vs Slot3 ×4 Gen2 ; NUMA :
la NIC sur le node 1, les GPU sur le node 0 → le QPI) ; (d) la **nouvelle ligne « bus matériel »**
(sous-item A5.4 ou A9) ; (e) le pilote 40G (DPDK / AF_XDP) et le switch.
