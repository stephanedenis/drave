# Session be8f61ed — Ternary-Bonsai-2-27B comme candidat pour Drave

> **Journaux :** [le jour](../../2026-11-22/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `be8f61ed-3c24-4e20-9373-1cb30f8605f6` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-22 09:43 |
| Durée | 27.6 h |
| Tours | 28 |
| Messages | 323 |
| Appels d'outils | 281 |
| Fichiers touchés | 9 |
| Commandes | 216 |
| Sous-agents | 0 |
| Commits | 17 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf est-il un bon candidat à utiliser pour Drave sur cette machine

**Tour 2** — concentre-toi sur drave comme moteur (celui en rust+cuda). il faudra probablement convertir le modèle trinaire Bonsai dans notre format et aménager une architecture optimisée pour notre matériel.

**Tour 3** — quand on parle de ternaire format drave, on parle bien des liste + et liste -, qui ignore les poids à zéro?

**Tour 4** — ok, mais est-ce que les adresses sont relatives? est-ce que les listes sont bien séparées par couches pour tenir dans des unités différentes. Peut-on optimiser les adresses des noeuds en fonction de l'ensemble des listes d'une couche pour identifier des grappes de destinations?

**Tour 5** — inverse les relations pour établir les grappes. C'est à dire que c'est les listes qui s'abonnent aux événements. On doit découpler les listes de sorties et créer des grappes de destinations très denses. Pour chaque couche on aura des patterns différents de relations et des optimisations de groupements de listes potentiellement différentes.

**Tour 6** — il y a un trè gros travail d'analyse des relations à faire. allons-y couche par couche, car je m'attends à des résultats différents d'une couche à l'autre. On est bien dans un modèle rigide à sens unique où il n'existe aucun neuronne qui contourne la couche suivante? dans ce cas on doit optimiser les adresses en triant les noeuds de destination pour aller chercher des groupements avec chevauchemen … [42 caractères tronqués]

**Tour 7** — Hadamard inverse et analyse

**Tour 8** — l'idée de base de l'étude en cours : les traitements matriciels n'ont aucun intérêt dans l'ordre des éléments d'une matrice. La création des modèles est essentiellement régie par les dimensions naturelles des tailles de matrices dans les supports matériels. Drave, au contraire, manipule des flux d'événements et à tout intérêt à avoir une forte localité des origines et destinations afin de réduire  … [342 caractères tronqués]

**Tour 9** — oui, sois autonome jusqu'a 14h

**Tour 10** — d'un point de vue cognitif-sémantique, devrait-on refaire l'analyse avec les couches du milieu? elles devraient être plus spécialisées, donc avoir des faisaux de relations moins diffus

**Tour 11** — revenons aux bases. prenons la dernière couche en relation inversée. C'est à dire que pour chaque neuronne on construit une liste triée par poid des connexions afférentes et on analyse les localités relatives entre les listes pour voir les sous-ensembles

**Tour 12** — l'idée est justement de remplacer les indices actuels (qui n'ont pas de sens puisque ensemencés aléatoirement, donc sans lien avec les données qu'ils portent) par des indices dont la séquence aurait plus de sens. On doit donc faire les vercteurs relatifs et correler les listes triées par poids afin d'arriver à des matrices multidimentionelles dont les indices ont du sens

**Tour 13** — fais la même approche sur les autres couches. fais l'exercice en liste afférentes et listes efférentes affin de voir aussi les groupements dans tous les axes

**Tour 14** — approfondie les recherche pour identifier des moyens d'optimiser en donnant un sens aux adresses des neuronnes (réorganiser pour optimiser les listes)

**Tour 15** — Y a-t-il encore de l'intérêt à tenter d'étudier un modèle trinaire pour en réduire l'entropie inhérente aux conséquences de l'ensemencement aléatoire?

**Tour 16** — ok, enregistre un rapport final de cette étude et on repart avec un grand modèle sans quantization pour étudier différents types d'élagages topologiques

**Tour 17** — L'idée ici n'est pas d'exécuter les modèles, mais les étudier d'abord en mode statique et produire des dérivés optimisables pour l'architecture Drave

**Tour 18** — On étudiera donc les modèles qui ont le plus grand nombre de couches en premier et on analysera couche par couche pour caractériser la topologie de connectivité de chaque couche

**Tour 19** — go

**Tour 20** — go

**Tour 21** — je ne suis pas sûr que tu comprends assez la vision Drave pour cette tâche. On dirait que tu essaie des approches d'optimisations pour execution matricielle au lieu de chercher des solutions axées sur la restructuration du réseau. En Drave, on gagne à segmenter les espaces d'une même couche et établir des localités de réseaus afférents et efferents. Si on part d'un grand modèle matriciel, on doit  … [306 caractères tronqués]

**Tour 22** — pour le cout en bits, évaluer s'il y a des ordonancements payants possibles afin d'adresser par deltas

**Tour 23** — on ne cherche tant pas à compacter qu'a avoir des flux d'événements efficaces et optionnelement avoir des listes ordonancées qui peuvent être dynamiquement tronquées pour accélerer (compromis qualité-performance à géométrie variable)

**Tour 24** — Ça va sembler extrême et absurde en quantité de traitement, mais je veux explorer une approche itérative pour les événements. C'est à dire que les poids quantifiés efferents de chaque neuronnes seraient un ensemble de listes par bit. e.g. pour une quantization 8 bits, on aurait 8 listes, de la plus significative à la moins significative. le compromis qualité-coût s'appliquerait sur le nombre de li … [224 caractères tronqués]

**Tour 25** — si on voulait appliquer ça aussi aux adresses, c'est à dire prendre les 12 bits d'adresses pour en faire un arbre de listes 12 niveaux, puis trouver le meilleur arbre balancé qui pourrait substituer afin de refaire l'adressage à partir de cet arbre

**Tour 26** — l'entropie d'un modèle est elle justifiée par la réalité ou bien c'est plus un effet secondaire du mode d'apprentissage?

**Tour 27** — documente-ça et ajuste ce que les différents chantiers de Drave peuvent tirer parti de ces conclusions et stratégies.

**Tour 28** — exit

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

### Tour 4 — ok, mais est-ce que les adresses sont relatives? est-ce que les listes sont bien séparées par couches pour tenir dans de … [158 caractères tronqués]

*5 appels d'outils.* Actions notables :

- bash — Lire SignedDelta : adresses absolues ou relatives
- bash — Lire BitmapSign et SparseK
- bash — Mesurer équilibre des destinations et coût des adresses
- bash — Calculer le coût de codes d'écarts plus serrés
- bash — Lire le format des grappes

**Synthèse produite :**

⏵ Rédaction : adresses, découpage, grappes mesurées

Trois réponses distinctes, et pour la troisième j'ai mesuré — elle est nette.

\## 1. Adresses : oui, relatives — mais l'encodage est 2,8× au-dessus de son propre optimum

`SignedDelta` (et `FusedSign`) encodent bien en **écarts préfixés** : `varint(len_pos), varint(len_neg)` puis `c − prev`, avec `prev` remis à 0 à chaque ligne. Chaque ligne est donc **autoportante** : aucune adresse absolue, rien à recalculer globalement, et `row_start` donne l'entrée dans la ligne. C'est la bonne propriété pour le découpage.

Mais le coût mesuré sur les vrais trits est mauvais :

| encodage des écarts | bits/poids (+ échelle) |
|---|---:|
| varint actuel (1 octet/écart) | **5,50** |
| code 3 bits + échappement | **2,60** |
| code 2 bits + échappement | 3,84 |
| plancher d'un encodage optimal deux flux | 1,97 |
| **ternaire dense base-3** | **1,71** |

Les écarts ont une moyenne de 2,97 (`P(1) = 0,335`, `P(≤3) = 0,707`) : un octet par écart gaspille 5 bits sur 8. Même optimisé à la limite entropique, **les listes ne peuvent pas battre le dense** — et c'est structurel : séparer + et − en deux flux géométriques coûte 1,97 b/p contre 1,585 pour le code joint, soit **+16 %** que l'information ne justifie pas. À noter que `FusedSign` attaque déjà le bon problème (une seule liste triée → accès **monotone** à l'accumulateur, au lieu de sauter entre les deux moitiés), mais il ajoute 1 bit de signe par événement.

\## 2. Séparation par couche : le mécanisme existe, mais il découpe des experts, pas des couches

Le format grappes (`commun.gguf` + `cluster-XX.gguf`, `mapping.tsv`) est **autonome par fichier** : un nœud n'ouvre que ce qu'il sert — mesuré sur Qwen3-30B-A3B, 3,20 Go au lieu de 18,56. Mais il tranche des **experts MoE**. Bonsai est **dense** (0 expert) : `commun.gguf` prendrait les 64 couches entières. Il faudrait un convertisseur « par plage de lignes », pas par expert.

Ce qui est déjà vrai et qui suffit : chaque tenseur porte ses listes avec son `row_start`, donc **une tranche de lignes est autoportante**. Conséquence nette pour la répartition :

- **découpe en lignes (sorties)** : gratuite, aucun changement de format, aucun all-reduce — chaque unité possède ses lignes et leurs listes ; il ne circule que **x**, 5120 f32 = 20 Ko par couche (négligeable sur NVLink, 0,1 ms pour les 64 couches).
- **découpe en colonnes (entrées)** : impossible sans all-reduce de **y**, parce que les listes sont ligne-major sur l'axe d'en
… [2399 caractères tronqués]

### Tour 5 — inverse les relations pour établir les grappes. C'est à dire que c'est les listes qui s'abonnent aux événements. On doit … [221 caractères tronqués]

*2 appels d'outils.* Actions notables :

- bash — Calculer l'amplification des accès colonne
- bash — Calculer le budget par régime d'entrée

**Synthèse produite :**

⏵ Rédaction : inversion, grappes mesurées, piège des échelles

L'inversion est la bonne réponse, et elle a un chiffre qui la justifie. Mais elle bute sur un détail du format que je n'avais pas vu — l'échelle g128 est transversale au sens de lecture.

\## 1. Pourquoi l'inversion est nécessaire : 585×

Une colonne lue dans la disposition ligne-major actuelle coûte **585× les octets utiles** (une ligne de cache de 128 o par ligne de sortie, pour 1,75 bit de charge utile) :

| matrice | 1 événement (colonne utile) | accès colonne en ligne-major | amplification |
|---|---:|---:|---:|
| `ffn_up` | 3 808 o | 655 360 o | **585×** |
| `attn_qkv` | 1 120 o | 655 360 o | **585×** |
| bloc 16×16 | 3,5 o | 56 o | 16× |

C'est **la** raison du plafond mesuré du projet — « 10× moins d'événements ne donnent que 2× de vitesse » : le chemin push payait du scatter, pas des octets. Dans l'inversion, l'adresse disparaît de la boucle chaude : **l'événement *est* l'adresse**. Un événement = une charge utile contiguë (3,8 Ko pour `ffn_up`, 1,1 Ko pour `attn_qkv`), plus aucune liste à décoder.

\## 2. « Grappes de destinations très denses » : mesuré, une seule granularité existe

Mesures sur `blk.0.ffn_up`, 4 096 positions d'entrée × 17 408 destinations :

| statistique | valeur |
|---|---:|
| support par destination (sortie) | 2 754 ± 31 — **CV 1,1 %** (bruit de Poisson) |
| support par bloc de 128 destinations | **CV 0,01 %**, max/min **1,00** |
| Jaccard entre destinations voisines | 0,5035 |
| Jaccard prédit par un support i.i.d. | 0,506 |

*(Correction de mon message précédent : les axes étaient inversés — le CV 0,0004 était par position d'entrée, le 0,0111 par destination. Les valeurs de blocs, elles, portaient bien sur les destinations.)*

Conséquence : **aucune communauté de destinations n'existe** ; le support ne porte que sa densité. La grappe dense optimale est donc **la plage de sorties entière** — la table d'abonnement est pleine, et elle s'évapore. Toute grappe plus fine ajoute une table sans rien gagner. En revanche, la découpe en deux plages (une par carte) est gratuite et **sans all-reduce** : ce qui circule est l'événement (index + valeur = 8 o), pas le vecteur de 20 Ko. C'est exactement la forme répartissable de la vision.

\## 3. Ce qui varie par couche, c'est la *densité d'entrée*, pas le graphe des poids

| famille | entrée | paramètres | part | Go @1,75 |
|---|---|---:|---:|---:|
| `ffn_gate`/`ffn_up` | résidu (dense) | 11,41 G | 42,5 % | 2,50 |
| `ffn_down` | 
… [3349 caractères tronqués]

### Tour 6 — il y a un trè gros travail d'analyse des relations à faire. allons-y couche par couche, car je m'attends à des résultats … [322 caractères tronqués]

*9 appels d'outils.* Actions notables :

- bash — Lister les tenseurs de la couche 0
- bash — Chercher la question du mode direct dans les docs
- bash — Comparer l'ordre des dimensions avec llama.cpp
- bash — Mesurer la structure des six matrices de la couche 0
- bash — Mesurer les profils d'échelle par tête
- bash — Mesurer la concentration des profils par tête
- bash — Comparer les couches 0-4 et 63
- job_output
- bash — Mesurer la concentration des profils globaux

**Synthèse produite :**

⏵ Rédaction de l'étude de la couche 0 et du balayage

\## 1. D'abord la question du câblage : à sens unique **au niveau des couches**, mais pas sans contournements

Le graphe `qwen35` (lu dans `src/models/qwen35.cpp`, amont) est sans ambiguïté :

- **aucun neurone ne saute une couche**, aucune arête inter-couches, `inpL` ne dépend que de la couche précédente ;
- mais **deux contournements additifs pleine largeur par couche** : `cur = cur + inpSA` (autour du bloc GDN/attention) et `cur = cur + ffn_residual` (autour du FFN, où `ffn_residual` est le tenseur *avant* `post_attention_norm`). Les deux font 5120 dims, sans porte ni masque.

C'est **la** raison structurelle de ce qu'on a mesuré plus tôt : chaque destination reçoit les 5120 dimensions **deux fois par couche**, une fois par le résidu et une fois par le bloc. Les 71,3 % de poids à entrée résiduelle n'ont donc pas d'entrée creuse à espérer — le résidu est l'entrée. Et au niveau de la couche, on est bien dans une chaîne de losanges, pas dans un graphe : `t_layer_inp[il]` enregistre l'entrée de chaque couche (une prise pour l'analyse), ce n'est pas une arête.

\## 2. Couche 0 : le support est *exactement* i.i.d.

Six matrices ternaires, lecture avec l'appariement correct des blocs (64 valeurs le long de l'axe d'entrée, une f16 par groupe, deux groupes partagent l'échelle → g128) :

| matrice | forme (sorties × entrées) | densité | CV blocs 128 | min/max bloc | Jaccard voisin | i.i.d. prédit |
|---|---|---:|---:|---:|---:|---:|
| `attn_qkv` | 10 240 × 5 120 | 0,6722 | 3,5·10⁻⁴ | 0,998 | 0,5067 | 0,5062 |
| `attn_gate` | 6 144 × 5 120 | 0,6722 | 4,0·10⁻⁴ | 0,998 | 0,5064 | 0,5063 |
| `ssm_out` | 5 120 × 6 144 | 0,6723 | 4,1·10⁻⁴ | 0,997 | 0,5063 | 0,5063 |
| `ffn_gate` | 17 408 × 5 120 | 0,6723 | 3,6·10⁻⁴ | 0,998 | 0,5064 | 0,5063 |
| `ffn_up` | 17 408 × 5 120 | 0,6723 | 3,7·10⁻⁴ | 0,997 | 0,5063 | 0,5064 |
| `ffn_down` | 5 120 × 17 408 | 0,6722 | 3,4·10⁻⁴ | 0,997 | 0,5063 | 0,5063 |

Le Jaccard mesuré **égale la prédiction i.i.d. à la quatrième décimale**, sur les six matrices. Trier les nœuds de destination par leur support ne peut donc rien révéler : il n'y a pas de communauté à trouver, la densité est invariante à toute granularité (CV 10⁻⁴).

\## 3. Le seul porteur de structure, ce sont les échelles — et le balayage confirme ton intuition

Corrélation des profils *log-échelle* dans un groupe de 128 destinations vs hors groupe :

| couche | type | matrice | dans le groupe | hors groupe | énergie max/min |
… [4189 caractères tronqués]

### Tour 7 — Hadamard inverse et analyse

*7 appels d'outils.* Actions notables :

- bash — Valider le dé-tournement sur une matrice plantée
- bash — Valider les deux conventions de dé-tournement
- bash — Revalider après correction de la FWHT
- bash — Dé-tourner et comparer les bases avec contrôles nuls
- bash — Vérifier l'aller-retour sur 5120 dimensions
- bash — Analyser la base primale et les contrôles nuls
- bash — Tester la robustesse au segment de signes

**Synthèse produite :**

\## 1. Ce qui est construit, et comment c'est validé

`fwht` (Sylvester normalisée, par blocs de 1024), `unrotate(W_s) = (W_s ⊙ D) H`, `rotate(W) = (W H) ⊙ D`. Aller-retour : **7·10⁻⁷** sur 5120 dims (5 blocs), **0,0** sur le fichier réel.

Le contrôle qui valide la convention est une matrice **plantée** (512×1024, 8 blocs diagonaux, densité 0,125, quantifiée en ternaire g128 exactement comme le fichier) :

| dé-tournement | corr(quantifié, recouvré) | énergie bloc diagonal / reste |
|---|---:|---:|
| **`W_s D H` — la bonne** | **+1,0000** | 5,5·10⁸ |
| `W_s H D` — l'autre ordre | −0,0001 | 1,04 |
| aucun | −0,0003 | 1,00 |

Donc : le pipeline est juste, et le mauvais ordre des signes est **discriminé** (il ne retrouve rien). Coût : **3,1 s** pour 10 240×5 120 — l'analyse des 64 couches est faisable hors ligne. *(Au passage, un bug attrapé : ma première FWHT écrasait son entrée, l'aller-retour était silencieusement faux ; corrigé, vérifié par H² = I.)*

\## 2. Sur la couche 0 (`attn_qkv`) : rien à récupérer

| base | dims pour 80 % de l'énergie (plat = 4096) | max/min du profil | cos inter-têtes | kurtosis des poids |
|---|---:|---:|---:|---:|
| **tournée** (ce que lit le GPU) | 3 963 | 1,90 | +0,989 | 2,20 |
| **primale** (dé-tournée) | 3 875 | **2,99** | +0,967 | 4,37 |
| nulle — lignes permutées | 3 896 | 2,64 | +0,983 | 3,54 |
| nulle — signes faux | 3 870 | **3,00** | +0,976 | 3,59 |

La base primale est **indiscernable de la nulle** : max/min 2,99 contre 3,00, 3 875 contre 3 870 dims, kurtosis 4,37 contre 3,59 (des poids entraînés normaux sont à 10-50, pas à 4). Et c'est robuste à l'ambiguïté du segment de signes : segment correct 3 811 dims, autre segment 3 810, signes aléatoires 3 810 — **le même résultat dans les trois hypothèses**.

\## 3. Pourquoi c'est structurel et pas un accident de mesure

Deux théorèmes, et ils se combinent mal :

1. **La rotation est orthogonale** ⇒ toute structure de Gram est **invariante** : spectre, similarités de lignes et de colonnes, corrélations de profils entre têtes. Le dé-tournement ne peut donc *rien* apporter pour ces quantités — et c'est précisément là que vivait le seul signal mesuré de la couche 0 (les têtes, +0,117/+0,144).
2. Ce que le dé-tournement pouvait restaurer, c'est **l'alignement sur les axes** — quelles dimensions d'entrée. Or la quantification ternaire l'a détruit : son erreur est i.i.d. dans la base tournée, et une transformée orthogonale d'un bruit i.i.d. reste un bruit i.i.d. Le bruit est donc i
… [2088 caractères tronqués]

### Tour 8 — l'idée de base de l'étude en cours : les traitements matriciels n'ont aucun intérêt dans l'ordre des éléments d'une matr … [622 caractères tronqués]

*3 appels d'outils.* Actions notables :

- bash — Mesurer la compressibilité de l'enveloppe d'échelle
- bash — Mesurer la compaction en fenêtre, réel contre planté
- bash — Contrôle planté à fenêtre partagée et tronçons

**Synthèse produite :**

\## A. Votre thèse, formalisée et outillée

L'énoncé se traduit en une quantité mesurable, que j'appelle la **courbe de fenêtre** : pour un groupe de destinations (ici 128 = une tête), quelle fraction de la **masse** des poids tombe dans la meilleure fenêtre de `W` origines ? C'est exactement « la localité des origines et des destinations » — et c'est ce qui décide de la taille des listes : une fenêtre = un intervalle, donc deux nombres au lieu de `W` positions.

Le contrôle qui valide la métrique : une matrice plantée où chaque groupe de 128 destinations lit une fenêtre de 640 origines **partagée** (densité 0,672 dedans, zéro dehors).

| `W` origines | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---:|---:|---:|---:|---:|---:|
| **planté** (fenêtre 640 partagée) | 20,2 % | 40,2 % | 80,1 % | **100 %** | 100 % | 100 % |
| **réel** (attn_qkv, couche 0, 32 têtes) | 2,5 % | 5,0 % | 10,0 % | 20,0 % | 40,0 % | 80,0 % |
| ligne 45° (aucune localité) | 2,5 % | 5,0 % | 10,0 % | 20,0 % | 40,0 % | 80,0 % |

Le réel est **exactement sur la ligne 45°, au dixième près, à chaque taille de fenêtre**. Et le nombre de tronçons contigus par destination : **1 137,8** pour le réel, 141,6 pour le planté, 1 pour une bande idéale. La métrique sait trouver la structure — elle la trouve à 100 % dès 1024 sur le contrôle — et sur ce fichier elle ne trouve rien.

\## B. Ce n'est pas un accident de mesure, c'est un théorème

Pour une matrice dont le support est i.i.d. de densité `p` (mesuré : 0,6722, identique à toutes les échelles, Jaccard = prédiction i.i.d. à la 4ᵉ décimale, dé-tournement indiscernable d'un nul) :

- la masse dans une fenêtre de `W` origines vaut **exactement `W/n_in`**, quelle que soit la permutation — une permutation d'une matrice i.i.d. redonne une matrice i.i.d. ;
- et les trits portent exactement `log₂3 = 1,585` bit, sans redondance : **aucune représentation sans perte ne peut descendre sous 5,74 Go**. Le réordonnancement ne peut pas compacter ce qui n'a pas de redondance.

Autrement dit : votre transformation est réelle, mais elle ne peut pas être une **permutation** de ce fichier. Une permutation ne change que le coût de *codage* des listes, or ici il n'y a plus de liste à coder — le support est du bruit uniforme.

\## C. Ce que la transformation doit donc être

La localité ne peut pas être *retrouvée*, elle doit être **imposée à la quantification** : choisir une permutation des origines et une fenêtre par groupe de destinations, puis laisser le quantifieur terna
… [2681 caractères tronqués]

### Tour 9 — oui, sois autonome jusqu'a 14h

*40 appels d'outils.* Actions notables :

- bash — Vérifier l'heure et l'espace disque
- web_fetch
- bash — Récupérer l'index et les noms de la couche 0
- bash — Télécharger deux tenseurs par requêtes partielles
- bash — Télécharger et cacher les cinq tenseurs de la couche 0
- bash — Mesurer la localité du bf16 et l'effet de la rotation
- bash — Mesurer masque top-k contre erreur et octets
- bash — Généraliser le gain top-k et tester la concentration tournée
- bash — Contrôler la métrique et balayer le seuil ternaire
- bash — Relancer le contrôle et le balayage
- bash — Trancher la théorie et comparer les bases
- read
- bash — Trouver la ligne de roadmap à nommer
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/localite-poids-27b.json`
- … et 23 autres

**Synthèse produite :**

⏵ Bilan autonome de la session

Fait jusqu'à 14 h, sans GPU, deux commits (`e0870191`, `331e2c94`). Le résultat est net et il est négatif sur la thèse de la localité.

\## Ce qui a été mesuré

**Neuf matrices sur cinq couches** (0, 3, 4, 31, 63) de `Qwen3.8-27B` bf16, lues par **requêtes HTTP partielles** (en-tête `safetensors` + `data_offsets`) — pas de téléchargement des 55,6 Go — contre le fichier `Ternary-Bonsai-2-27B` Q2_0.

| mesure | résultat |
|---|---|
| courbe de fenêtre (10/25/50 % des origines) | **0,102–0,112 · 0,254–0,266 · 0,505–0,519** — la droite 45° est 0,10/0,25/0,50 |
| fichier ternaire (128→4 096 origines) | **2,5 · 5 · 10 · 20 · 40 · 80 %** — exactement `W/n_in` |
| part du décile supérieur | **0,442–0,472** contre **0,4393** attendu d'une gaussienne |
| dé-tournement Hadamard | exact (aller-retour 0,0), mais primal **indiscernable de deux nuls** ; identique avec d'autres signes |
| rotation contre erreur ternaire | neutre sur `qkv`, **+2,2 %** sur `down` |
| seuil ternaire 0,75× au lieu de 0,5× | erreur **−5 à −7 %** à 55 % de densité ; **1,49–1,55 b/p contre 1,71** à erreur égale |

\## Ce que ça veut dire

**L'« essence d'une structure jamais étudiée » n'est pas dans les poids de ce modèle.** Les lignes sont gaussiennes, la fenêtre suit exactement la droite 45° : il n'y a pas de localité à révéler, ni avant ni après quantification, ni après dé-tournement. Le matériel standard rend le désordre gratuit, mais l'entraînement rend aussi les poids **maximalement entropiques** — il n'y a pas de redondance d'ordre à récupérer.

Deux conséquences : la conversion Drave devra **créer** la structure (permutation + fenêtres imposées à la quantification, payées en qualité), et le seul gain gratuit identifié est le **seuil de quantification** : **−9 à −13 %** de la charge ternaire (5,74 Go → 4,90–5,22 Go) à erreur de reconstruction égale.

Les contrôles sont en place : fenêtre plantée retrouvée à 100 % dès 1 024 origines, gaussienne synthétique à 0,4391 pour 0,4393 en théorie, dé-tournement d'une matrice plantée recouvré à corr 1,0000 et mauvaise convention rejetée à −0,0001, robustesse au segment de signes.

\## Livrables

- [fiche](../../reports/rapport-localite-poids-27b.md) et [JSON](../../reports/localite-poids-27b.json) (dispositif, chiffres, quatre contrôles, ce qui pourrait rendre faux) ;
- présentation en une puce dans `en-cours`, note dans `journal/2026-11-22/moteur.md`, deux commits avec le chiffre dans le titre ;
- l'arbre amont qui fait
… [561 caractères tronqués]

### Tour 10 — d'un point de vue cognitif-sémantique, devrait-on refaire l'analyse avec les couches du milieu? elles devraient être plu … [64 caractères tronqués]

*6 appels d'outils.* Actions notables :

- bash — Batterie sur les couches du milieu
- job_output
- bash — Ajouter la section des couches du milieu
- bash — Étendre le JSON et l'état
- bash — Valider l'état et commiter l'extension

**Synthèse produite :**

⏵ Réponse : le milieu n'est pas moins diffus, et pourquoi

La mesure est faite et committée (`3db1ee1e`) : la réponse est **non sur les poids**, et l'intuition n'est pas fausse — elle vise le mauvais objet.

\## Les couches du milieu, mesurées

`mlp.up_proj` (17 408 × 5 120), deux granularités de fenêtre, rang à 90 % (SVD aléatoire, 96 composantes), queue des normes de lignes :

| couche | fenêtre `B = 32` (10/25/50 %) | fenêtre `B = 128` | rang 90 % | ligne max/méd |
|---|---|---|---|---|
| 0 | 0,104 · 0,258 · 0,510 | 0,102 · 0,255 · 0,506 | 83 (86 %) | 1,64 |
| 15 | 0,105 · 0,259 · 0,511 | 0,102 · 0,255 · 0,506 | 84 (88 %) | 1,30 |
| 23 | 0,106 · 0,261 · 0,514 | 0,104 · 0,257 · 0,508 | 85 (89 %) | 1,26 |
| **31** | 0,106 · 0,262 · 0,515 | 0,103 · 0,255 · 0,507 | 84 (88 %) | 1,49 |
| 39 | 0,106 · 0,262 · 0,515 | 0,104 · 0,259 · 0,511 | 85 (89 %) | 1,58 |
| 47 | 0,106 · 0,261 · 0,515 | 0,103 · 0,256 · 0,508 | 85 (89 %) | 1,51 |
| **63** | 0,105 · 0,260 · 0,512 | 0,103 · 0,256 · 0,508 | **74 (77 %)** | **3,82** |

**Le milieu n'est pas moins diffus** : la courbe de fenêtre est identique partout, y compris à 32 origines — et c'est là que la granularité fine aurait dû révéler un faisceau serré. Et la seule couche qui sort du rang est la **dernière**, dans l'autre sens que l'intuition : rang 77 % au lieu de 86-89 %, destinations à 3,82× la médiane. C'est la signature d'une tâche de sortie de dimension effective basse (projection sur le vocabulaire), pas d'une spécialisation du milieu.

\## Pourquoi l'intuition ne se vérifie pas là

1. **Un « faisceau de relations » cognitif est un sous-espace, pas un intervalle d'indices.** Un ensemble de destinations qui répondent à la même *feature* partage une direction dans l'espace d'activation — et une direction n'est pas un bloc contigu des origines. La localité d'ordre exigerait que la base des features soit alignée sur les axes, ce qu'elle n'est pas : c'est exactement ce que la rotation de Hadamard rend explicite (et ce que son dé-tournement ne récupère pas — mesuré).
2. **La spécialisation des transformers est distribuée, pas concentrée.** Le milieu reste à rang 86-89 % : pas de goulot de basse dimension au milieu. C'est la *superposition* — beaucoup de features réparties, pas quelques dimensions dédiées. C'est précisément pour cela qu'on entraîne des dictionnaires creux (SAE) au lieu de lire les axes.
3. **Le dernier étage est le seul à se resserrer**, ce qui est cohérent avec la littérature du « logit lens » : la sor
… [1536 caractères tronqués]

### Tour 11 — revenons aux bases. prenons la dernière couche en relation inversée. C'est à dire que pour chaque neuronne on construit  … [134 caractères tronqués]

*13 appels d'outils.* Actions notables :

- bash — Repérer la tête de sortie et la couche 63
- bash — Télécharger la tête et extraire les listes top-k
- bash — Vérifier le GPU, le registre et le garde-fou
- bash — Analyser les sous-ensembles des listes afférentes
- bash — Terminer l'analyse des listes afférentes
- bash — Relancer l'analyse avec le garde-fou
- bash — Relancer avec diagnostics de progression
- bash — Recouvrement et ordre des listes, version simple
- bash — Relancer recouvrement correctement borné
- bash — Recouvrement et ordre, avec la constante 5120
- bash — Corréler les hubs aux normes de colonnes
- bash — Comparer les normes de colonnes primal et tourné
- bash — Comparer les deux bases sur les normes de colonnes

**Synthèse produite :**

Tu as raison, et mon « aucun GPU » était une sur-interprétation de la règle 11. Je la relis : *« les GPU sont **exclusivement réservés à Drave** »* — c'est-à-dire **pour** Drave, pas interdits à Drave ; ce qui est proscrit, ce sont les **serveurs** (`llama-server`, `ollama`), et le garde-fou ne tue que ces trois noms. Vérifié à l'instant : les deux cartes sont libres (1 Mio), le registre n'a **aucune réservation active**, et je n'ai jamais eu besoin de claim pour des mesures ponctuelles. Les prochaines mesures qui gagnent au GPU (activations, PPL, noyaux) y passeront, avec un `--claim` pour la visibilité ; je corrigerai la mention « CPU seule, aucun GPU » de la fiche, qui se lit à tort comme une contrainte.

\## La dernière couche en relation inversée — il y a bien des sous-ensembles, mais pas où on les cherchait

`lm_head` (248 320 neurones × 5 120 entrées), listes afférentes triées par |w| :

| mesure | résultat |
|---|---|
| étendue des listes | **4 998 / 5 120** en médiane (top-1 %) — les listes couvrent tout l'axe |
| corrélation rang ↔ indice | **−0,033** — aucun ordre local dans la liste |
| listes identiques | **0 / 20 000** |
| Jaccard entre listes | **0,034** contre 0,010 pour un tirage uniforme (**3,3×**) |
| voisines (d=1) contre éloignées (d=2500) | 0,033 contre 0,032 — **aucun effet de voisinage** |

Donc pas de sous-ensembles *locaux*. Mais la **fréquence d'apparition des dimensions** est très inégale :

| dim | présence dans les listes | norme de colonne / médiane |
|---|---:|---:|
| 3994 | **79,0 %** | **4,8×** |
| 4316 | 60,1 % | 3,3× |
| 505 | 51,9 % | 3,0× |
| 56 | 48,6 % | 2,8× |
| 3219 | 42,9 % | 2,7× |
| … | … | … |
| **5 067 des 5 120 dims** | **< 5 %** | ~1× |

La présence dans les listes est **prédite par la norme de colonne : r = 0,937**. Autrement dit la structure existe, mais elle est **de magnitude, pas d'ordre** : quelques **canaux massifs** sont lus par presque tous les neurones du vocabulaire, le reste est une queue lue par moins de 5 % d'entre eux. L'excès de Jaccard (3,3×) vient de ces hubs, pas d'un groupement entre neurones voisins.

\## Et la rotation efface précisément cette structure

| | CV des normes de colonnes | max / médiane |
|---|---:|---:|
| primal (bf16) | **0,1175** | **4,80** |
| ternaire (base tournée) | 0,0215 | 1,12 |

La Hadamard a **aplati les canaux massifs** d'un facteur 5,5 en CV — c'est exactement son rôle (supprimer les valeurs aberrantes pour rendre la ternarisation uniforme), et c'est pourquoi il
… [1186 caractères tronqués]

### Tour 12 — l'idée est justement de remplacer les indices actuels (qui n'ont pas de sens puisque ensemencés aléatoirement, donc sans … [253 caractères tronqués]

*24 appels d'outils.* Actions notables :

- bash — Spectre des corrélations entre dimensions d'entrée
- job_output
- bash — Chercher les voisins sémantiques des jetons
- bash — Clusters sémantiques et recouvrement des listes
- bash — Composantes connexes du graphe des listes afférentes
- bash — Relancer les composantes avec la bonne dimension
- bash — Voisins par Jaccard des listes, hubs retirés ou non
- bash — Voisins par listes avec bincount rapide
- bash — Voisins par listes avec recherche de jeton corrigée
- bash — Signature de hubs comme index grossier
- bash — Contrôle au hasard et cohérence des profils entre couches
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/indices-semantiques-27b.json`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-indices-semantiques-27b.md`
- bash — Mettre l'état à jour et vérifier
- … et 7 autres

**Synthèse produite :**

⏵ Bilan des trois heures autonomes

Trois heures tenues, quatre commits (`3db1ee1e`, `d6c035fc`, `e894ab02`), dépôt propre, GPU libre, contrôles verts (`verifie_en_cours`, `revue_documentation`).

\## Ce que j'ai mesuré

**1. Les couches du milieu** (ta question précédente, `3db1ee1e`) — non, elles ne sont pas moins diffuses : la courbe de fenêtre est identique partout, y compris à la granularité de 32 origines. Seule la **dernière** couche sort du rang : rang 90 % à **77 %** contre 86-89 %, lignes à **3,82×** la médiane contre 1,26-1,64. La spécialisation cognitive du milieu, si elle existe, est dans les activations, pas dans l'ordre ni la géométrie des poids.

**2. La relation inversée sur la dernière couche** (`d6c035fc`) — et là, pour la première fois, **la structure existe** :

| mesure | valeur |
|---|---|
| dim la plus afférente (3 994) | dans **79 %** des 248 320 listes, norme de colonne **4,8×** |
| hubs (>15 % des listes) | **18** dimensions ; médiane **6 hubs** par neurone |
| dims lues par <5 % des neurones | **5 067 / 5 120** |
| présence ↔ norme de colonne | **r = 0,937** |
| Jaccard des listes | **0,031** contre 0,010 uniforme ; **0,10-0,21** pour les paires apparentées |
| spectre des colonnes | 15 axes au-dessus du bruit (bord 4,00, λ₁ 40,4) mais **2 %** de la trace |

**3. Le sens dans les listes** — et la correction qui va avec (`e894ab02`). Les sondes choisies montraient « Paris » → 巴黎, Parigi, باريس ; à l'aveugle, le signal tombe : **12 %** des concepts ont une traduction dans leur top-10 (0 % au hasard), **4,9 %** de rappel morphologique (0 %). Réel, mais faible — et le top-10 est surtout occupé par les variantes de surface du même mot.

**4. Ce que la rotation détruit** — exactement la structure des canaux : CV des normes de colonnes **0,1175 → 0,0215**, max/médiane **4,80 → 1,12**. Et pas d'espace d'indices global : les couches 15-47 partagent leur profil (**r = 0,90 à 0,97**), la **tête n'a pas les canaux du corps** (**r = +0,009**).

**5. Dernière mesure, non écrite** : la quantification à **colonnes normalisées** (profil replié dans l'activation, 10 Kio par matrice) donne **−0,4 %** d'erreur sur `up_proj` L31 et **−0,7 %** sur `lm_head` (20 000 lignes) — petit, mais gratuit, et surtout **elle préserve le profil** que le format actuel efface.

\## Ce que ça dit de ton idée d'indices signifiants

Elle est **juste pour la lecture, pas pour la compaction**. La liste afférente est une empreinte : on peut indexer, retrouver, regrouper le
… [1175 caractères tronqués]

### Tour 13 — fais la même approche sur les autres couches. fais l'exercice en liste afférentes et listes efférentes affin de voir aus … [37 caractères tronqués]

*10 appels d'outils.* Actions notables :

- bash — Listes efférentes des dimensions de la tête
- bash — Comparer les deux axes sur quatre matrices
- bash — Les deux axes, quatre matrices, corrigé
- bash — Contrôler la structure efférente de la couche 0
- bash — Analyser la position des hubs dans les têtes v
- bash — Étendre fiche et JSON, valider
- bash — Valider et commiter les deux axes
- job_output
- bash — Raccourcir la puce et commiter

**Synthèse produite :**

⏵ Bilan de l'exercice à deux axes

Fait, commité (`99a5a436`, `a2c18ef8`), contrôles verts. Le résultat tient en une phrase : **la seule structure franche est précoce, efférente et dans la voie de la valeur** — les autres axes et les autres couches sont plats.

\## Le tableau

Listes top-51 dans les deux sens, quatre matrices, quatre couches :

| matrice | axe | hubs | CV des fréquences | présence max | Jaccard | nul |
|---|---|---:|---:|---:|---:|---:|
| `attn_qkv` **couche 0** | afférent | 0 | 0,29 | 3,9 % | 0,0051 | 0,0101 |
| | **efférent** | **40** | **4,46** | **52,0 %** | **0,0587** | **0,0050** |
| `attn_qkv` couche 32 | afférent | 0 | 0,47 | 4,8 % | 0,0058 | 0,0101 |
| | efférent | 0 | 0,77 | 7,0 % | 0,0037 | 0,0050 |
| `q_proj` couche 3 | afférent | 1 | 0,72 | 15,6 % | 0,0082 | 0,0101 |
| | efférent | 0 | 1,47 | 13,5 % | 0,0064 | 0,0042 |
| `up_proj` couche 31 (FFN) | afférent | 0 | 0,41 | 4,9 % | 0,0061 | 0,0101 |
| | efférent | 0 | 0,77 | 3,8 % | 0,0022 | 0,0029 |

L'axe efférent de la couche 0 est à **12× le nul**. Sa géométrie :

- les **40 hubs sont tous dans la plage `v`** (indices ≥ 4 096 = les 48 têtes de valeur), **aucun** dans `q` ni `k` ;
- ils couvrent **36 des 48 têtes v** ; par tête, un neurone de sortie est alimenté par **31,9 %** des 5 120 entrées (médiane, max 52 %) ;
- partout ailleurs, **aucun hub** et un Jaccard au niveau du nul — voire en dessous sur l'axe afférent (0,0051 contre 0,0101).

\## Le contrôle qui a corrigé ma première passe

Ma première mesure donnait un groupement par blocs d'entrée (0,0932 dans le bloc contre 0,0577 hors bloc). Avec un échantillonnage propre : blocs de 128 contigus **1,02**, blocs de 128 **aléatoires** 1,09 — c'était un **artefact d'échantillon**, pas une localité. Je l'ai écrit dans la fiche plutôt que de le garder.

\## Ce que ça dit

1. **L'asymétrie est le fait principal** : les destinations sont structurées (40 sorties massivement lues), les origines ne le sont pas. Le « groupement » est dans les neurones de sortie, pas dans les dimensions d'entrée.
2. **C'est précoce, pas central** : couche 0, la plus proche des jetons — ce qui s'explique (son entrée est le plongement du jeton, pas un mélange contextuel). Le milieu et le FFN sont plats, et la dernière couche l'est aussi sur cet axe (elle n'a que la queue de rang et les outliers de lignes).
3. **C'est la voie de la valeur uniquement** : `q` et `k` n'ont aucun hub. Dans le GDN, la valeur est ce qui alimente l'état récurrent — les hubs sont don
… [830 caractères tronqués]

### Tour 14 — approfondie les recherche pour identifier des moyens d'optimiser en donnant un sens aux adresses des neuronnes (réorgani … [30 caractères tronqués]

*12 appels d'outils.* Actions notables :

- bash — Coût des listes selon l'ordre des adresses
- bash — Coût du masque top-k selon l'ordre
- bash — Entropie des écarts par densité et par ordre
- bash — Inspecter les positions du top-51 d'une ligne
- bash — Coût corrigé par densité et par ordre
- bash — Coût d'entropie des listes efférentes
- bash — Étendre fiche et JSON avec le plancher d'entropie
- bash — Valider et commiter l'optimisation mesurée
- job_output
- bash — Raccourcir encore la puce et vérifier
- bash — Commiter la puce raccourcie

**Synthèse produite :**

⏵ Bilan : ce que vaut vraiment la réorganisation des adresses

Approfondi et mesuré. Le résultat est net, et il inclut une correction de ma part : **un ordre signifiant fait gagner 0 à 2,5 %, pas 12 %** — les listes sont déjà à leur plancher d'entropie. Le levier réel est ailleurs, dans le choix de représentation.

\## La bonne métrique d'abord

Le coût d'une liste de positions se mesure par l'**entropie des écarts** (longueur d'un code optimal), pas par `Σ log₂(écart)` — cette dernière sous-estime le code et m'a fait annoncer 12-14 %. Le chiffre juste :

`up_proj` couche 31, 2 000 lignes, coût par ligne de 5 120 poids (bits) :

| densité du masque | bitmap | plancher `N·H(p)` | ordre naturel | **ordre par norme** (hubs d'abord) | ordre aléatoire |
|---|---:|---:|---:|---:|---:|
| 1 % | 5 120 | 414 | 422 | **414** | 422 |
| 5 % | 5 120 | 1 466 | 1 477 | **1 462** | 1 477 |
| 10 % | 5 120 | 2 401 | 2 412 | **2 397** | 2 412 |
| 25 % | 5 120 | 4 154 | 4 165 | **4 154** | 4 165 |
| 40 % | 5 120 | 4 971 | 4 983 | **4 975** | 4 983 |

Le codage par écarts est **au plancher à 0,3 % près** à toutes les densités, et l'ordre par norme de colonne est celui qui l'atteint exactement. **Gain de l'ordre : −0,1 à −1,9 %.**

Sur les listes **efférentes** de la tête (51 jetons parmi 248 320, ordre des jetons déduit de leurs trois afférences dominantes) : **688** bits en ordre naturel, 694 au hasard, **677** en ordre signifiant — **−2,4 %**. Le code passe même sous le plancher binomial (698 bits) parce que la structure des hubs rend le masque non i.i.d.

\## Pourquoi ça ne peut pas donner plus

L'information d'un masque de densité `p` est `N·H(p)` — c'est un **plancher**, pas une opinion. Un ordre ne peut agir que sur la distribution des écarts ; pour un support d'ensemble donné, cette distribution est déjà presque fixée. La seule structure disponible est celle des **hubs** (les 18 dimensions présentes dans 15 à 79 % des listes) : les mettre en tête fait atteindre le plancher. Au-delà, il n'y a rien à gagner sans changer le *contenu* du masque.

\## Le levier qui reste : la représentation, pas l'ordre

À 40 % de densité (le point où l'erreur de reconstruction égale le ternaire dense : 0,4622 contre 0,4585) :

| représentation | bits par ligne de 5 120 |
|---|---:|
| ternaire dense base-3 + f16/128 | **8 756** |
| masque à écarts (4 975) + signes (2 048) + échelles (640) | **7 663** |

Soit **−12,5 % à erreur égale** — et c'est gratuit sur le plan de l'organisation, c'est un ch
… [1280 caractères tronqués]

### Tour 15 — Y a-t-il encore de l'intérêt à tenter d'étudier un modèle trinaire pour en réduire l'entropie inhérente aux conséquences … [30 caractères tronqués]

**Synthèse produite :**

Non — pas pour réduire son entropie. Mais oui pour trois autres choses, et la distinction vaut d'être posée précisément.

\## L'ensemencement aléatoire n'est pas la cause

C'est le point qui change la conclusion. Les indices sont des **étiquettes arbitraires**, et ça n'empêche rien : la structure d'une matrice est dans sa **géométrie** (le Gram, les valeurs singulières, les similarités), qui est invariante par permutation. Un bon système de coordonnées n'a pas besoin que les étiquettes « veuillent dire » quelque chose — il doit seulement exister des coordonnées où l'objet se décrit court.

Or, pour un objet **i.i.d.**, aucune coordonnée ne peut aider : sa loi est invariante par toute permutation, donc tout réordonnancement redonne le même objet. C'est un argument de symétrie, pas une opinion — et il est vérifié sur le fichier :

- le Jaccard mesuré égale la prédiction i.i.d. **à la quatrième décimale** (0,5063 contre 0,5063) ;
- le dé-tournement exact (validé sur matrice plantée à corr 1,0000) donne un primal **indiscernable de deux nuls** ;
- l'ordre signifiant ne gagne que **0 à 2,5 %**, parce que les listes sont au plancher d'entropie à 0,3 % près.

\## La vraie source d'entropie

Elle est triple, et aucune n'est l'ensemencement :

1. **L'entraînement** produit des poids gaussiens — mesuré : la part du décile supérieur vaut **0,444**, exactement la valeur d'une gaussienne (0,439) ; pas de sous-espace préféré.
2. **Le format ternaire** ne garde que **1,585 bit par poids** (les trits) plus 0,125 d'enveloppe d'échelle : tout ce qui n'est pas dans le signe est *détruit*, pas caché.
3. **La rotation de Hadamard** — repliée dans les poids pour rendre la ternarisation uniforme — **blanchit explicitement** ce qui restait : CV des normes de colonnes **0,1175 → 0,0215**, max/médiane **4,80 → 1,12**. Elle fait exactement le travail d'effacement.

Le fichier est donc **au plancher d'entropie par construction**. On ne compresse pas un objet incompressible : la question est close, et c'est une mesure, pas une intuition.

\## Ce qui garde de l'intérêt — trois choses, dans l'ordre

**1. Dépenser les bits mieux, pas moins.** À 40 % de densité, masque à écarts (4 975 bits) + signes (2 048) + échelles (640) = **7 663 bits** contre **8 756** pour le ternaire dense, à erreur de reconstruction **égale** (0,4622 contre 0,4585) : **−12,5 %**, soit ~5,0 Go au lieu de 5,74. Ce n'est pas de la réduction d'entropie, c'est du **choix d'encodage** — et c'est conditionné à la PPL, qui n
… [1986 caractères tronqués]

### Tour 16 — ok, enregistre un rapport final de cette étude et on repart avec un grand modèle sans quantization pour étudier différen … [32 caractères tronqués]

*9 appels d'outils.* Actions notables :

- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-final-bonsai-ternaire.md`
- bash — Clore l'état, la roadmap et le journal
- bash — Vérifier les deux lignes de la roadmap
- bash — Committer le rapport final et la clôture
- job_output
- bash — Inventaire local des modèles non quantifiés
- bash — Sauver le lecteur et le module Hadamard dans tools/
- bash — Commiter les outils réutilisables

**Synthèse produite :**

⏵ Bilan de clôture et préparation du chantier suivant

Le rapport final est enregistré et le chantier est clos proprement.

\## Ce qui est écrit

**[Bonsai ternaire — rapport final](reports/rapport-final-bonsai-ternaire.md)** (commit `ad9906a0`), en onze sections : la question, le dispositif, le tableau des mesures, **ce qui est fermé** (quatre impasses), **ce qui reste ouvert** (trois lignes), **les quatre erreurs attrapées par les contrôles**, ce qui est réutilisable, le programme suivant, ce qui pourrait rendre le rapport faux, et les prochaines actions.

Les deux fiches détaillées restent la référence des chiffres : [localité](reports/rapport-localite-poids-27b.md) et [indices sémantiques](reports/rapport-indices-semantiques-27b.md), avec leurs JSON. L'état, la roadmap (**A5 clos, A6 démarre**) et le journal sont à jour ; `verifie_en_cours` et `revue_documentation` verts.

**Les outils sont sauvés dans le dépôt** (commit `97eab761`) : `tools/safetensors_plages.py` (lecture d'un tenseur par plage HTTP — le moyen de travailler un modèle de 55 Go sans le télécharger) et `tools/hadamard.py` (dé-tournement validé à 5·10⁻⁷), avec les conventions et les pièges en en-tête.

\## Le chantier suivant : l'élagage topologique

Le rapport pose le plan (§ 8) ; voici ce qu'il faut trancher avant de démarrer.

**Le choix du modèle est une contrainte de faisabilité, pas de goût.** Un 27B **non quantifié** pèse 54 Go en bf16 : il ne tient **pas** dans les 31,8 Go des deux cartes, et le RAID n'a que **26 Go** libres. Trois options :

| option | faisabilité | usage |
|---|---|---|
| **7-8B bf16** (16 Go) | tient sur une carte, itérations rapides | campagne d'élagage complète |
| **14B bf16** (28 Go) | tient sur les deux cartes, à l'étroit | campagne + validation |
| **27B bf16** | PPL sur CPU (~1 t/s) ou lecture par plages pour la structure seule | analyse, pas campagne |

Ma recommandation : **8B ou 14B bf16 pour la campagne**, et le 27B bf16 gardé pour les analyses de structure par plages (l'infrastructure existe et ne coûte rien).

**Les quatre élagages à comparer**, à densité égale :
1. **magnitude** — la référence ;
2. **structuré** — têtes, canaux, blocs alignés sur la granularité événementielle ;
3. **support creux avec repousse** (type RigL) — l'état de l'art ;
4. **topologique** — par les mesures de ce rapport : hubs afférents/efférents, communautés de listes, centralité spectrale, résistance effective.

**Deux contrôles obligatoires** : l'élagage aléatoire à densit
… [862 caractères tronqués]

### Tour 17 — L'idée ici n'est pas d'exécuter les modèles, mais les étudier d'abord en mode statique et produire des dérivés optimisab … [29 caractères tronqués]

**Synthèse produite :**

Compris — et ça change le cadre utilement : **aucune exécution, aucune PPL, aucune contrainte de VRAM**. L'objet redevient le 27B bf16 **lu par plages** (aucun téléchargement des 55,6 Go), et le livrable est une **bibliothèque de représentations dérivées** que Drave pourra exécuter ensuite.

\## Ce que « statique » permet de mesurer, et ce qu'il interdit

Le mode statique donne quatre chiffres par matrice, sans forward :

| mesure | définition |
|---|---|
| **énergie retenue** | part de `Σw²` conservée par le jeu gardé |
| **erreur de reconstruction** | `‖W − Ŵ‖/‖W‖` après quantification du jeu gardé |
| **coût de représentation** | bits du masque (entropie des écarts) + signes + échelles, par le modèle au plancher |
| **fidélité structurelle** | hubs conservés, profil de colonnes préservé, recouvrement des listes |

Ce qu'il interdit : la PPL. Le mode statique ne peut pas dire si un dérivé est *bon*, seulement s'il est **fidèle** et **compact**. C'est acceptable ici, parce que le chantier précédent a calibré la relation erreur ↔ qualité (à 40 % de densité, l'erreur du masque égale celle du ternaire dense) — et parce que le tri des candidats se fait sur une **frontière de Pareto**, pas sur un verdict.

\## L'hypothèse qui rend le programme intéressant

Le critère d'élagage classique est la magnitude. Mais dans Drave, le coût n'est pas le FLOP, c'est **le bit** — et le coût d'un poids dépend de **sa position** (un poids isolé coûte un écart plein, un poids voisin d'un autre coûte presque rien). D'où deux hypothèses testables statiquement :

- **H1 — élagage conscient du coût** : à énergie retenue égale, un masque dont les positions sont **regroupées** (dans l'ordre par norme, celui qui atteint le plancher) coûte moins de bits qu'un masque de magnitude — ou garde plus d'énergie à bits égaux.
- **H2 — topologie contre magnitude** : à bits égaux, un critère topologique (hubs préservés, communautés conservées, centralité spectrale) donne une erreur de reconstruction plus basse que la magnitude.

C'est exactement « étudier en statique et produire des dérivés optimisables » : le critère d'élagage devient une décision de **format**, pas de calcul.

\## Le catalogue à produire

Pour chaque matrice du 27B (402 tenseurs ternaires, ~27 G de poids) et pour chaque famille × densité (20 %, 40 %, 60 %), un enregistrement JSON :

| famille | critère |
|---|---|
| magnitude | les plus grands \|w\| par ligne |
| structuré | têtes, canaux, blocs de 128 (la granularité Drave) |
|
… [1313 caractères tronqués]

### Tour 18 — On étudiera donc les modèles qui ont le plus grand nombre de couches en premier et on analysera couche par couche pour c … [57 caractères tronqués]

*13 appels d'outils.* Actions notables :

- bash — Calibrer le profil topologique sur 4 couches
- bash — Lancer la campagne topologique sur 64 couches
- bash — Attendre la fin de la campagne
- bash — Carte topologique des 64 couches
- bash — Profil topologique du fichier ternaire en parallèle
- bash — Déboguer le profil ternaire sur un tenseur
- bash — Corriger et relancer le profil ternaire parallèle
- bash — Comparer la topologie bf16 et ternaire
- bash — Copier les JSON et produire l'agrégé
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-topologie-64-couches.md`
- bash — Mettre l'état et le journal à jour
- bash — Committer la carte topologique
- job_output

**Synthèse produite :**

⏵ Bilan : la carte topologique des 64 couches

Campagne faite et commitée (`00b8aa14`), et la parallélisation a servi : **192 matrices bf16** lues par plages (42 Mo au lieu de 55,6 Go chacune) et **240 tenseurs ternaires** traités en 16 processus en une minute.

\## La carte : la structure se concentre à la fin

| tranche | λ₁ projeté | hubs | présence max | CV colonnes |
|---|---:|---:|---:|---:|
| 0-15 | 133,3 | 0 | 4,7 % | 0,049 |
| 16-31 | 136,0 | 0 | 5,6 % | 0,059 |
| 32-47 | 140,3 | 0,1 | 8,2 % | 0,070 |
| 48-63 | **157,7** | **1,0** | **11,4 %** | **0,080** |

- **Gradient de profondeur** : r = **+0,52** ; les dix couches les plus structurées sont **63** (272,7), **57** (226,1), **62** (210,1), **60** (172,7), **59** (166,7), **55** (164,6), **49**, **7**, **32**, **40**.
- **Les hubs n'apparaissent qu'après la couche 15** : 2 à la 15, 1 à la 47, 2 à la 55, **12 à la 57**, 6 à la 59, **9 à la 63**, avec une présence maximale de **25,8 %**.
- **Attention plus structurée que GDN** : 150,5 contre 141,1 — mais avec deux GDN notables, 57 et 62.
- **Le FFN est plat partout** : 126,4 ± 4 sur 64 couches, sans hub. C'est le **contrôle interne** de la campagne, et il tient.

\## Et le format ternaire détruit cette topologie

| | bf16 | ternaire |
|---|---:|---:|
| λ₁ moyen | 143,4 | 204,2 |
| corrélation entre les deux | **+0,42** | |
| hubs, couche 63 | 9 | **0** |
| hubs, couche 57 | 12 | **0** |

La structure forte de la fin est **partiellement** conservée (couche 63 `o_proj` : 429 → 438) et **partiellement détruite** (couche 57 `out_proj` : 358 → 225 ; couche 63 `q_proj` : 265 → 198) ; les **hubs disparaissent partout**. Le λ₁ plus haut du ternaire est en partie un artefact d'échelle (g128), à ne pas lire comme plus de structure.

\## Ce que ça donne pour les dérivés

1. **Les couches 55-63 et les projections d'attention** concentrent la topologie : c'est là qu'un élagage **topologique** a une chance de battre la magnitude, et là que le format Drave doit **préserver** la structure.
2. **Le FFN est plat** : la magnitude y suffit ; un traitement uniforme sur 64 couches serait du gaspillage de complexité.
3. **La destruction par le ternaire est chiffrée** : une quantification Drave qui garde hubs et profils de colonnes n'est plus une intuition, c'est une réponse à une perte mesurée.

\## Suite immédiate, avec la parallélisation

Les mesures lourdes sur les **12 couches structurées** (43, 47, 49, 51, 55, 57, 59, 60, 62, 63 + 32, 40) : la **co-occurrence exacte** 
… [808 caractères tronqués]

### Tour 19 — go

*4 appels d'outils.* Actions notables :

- bash — Modularité des 12 couches structurées en parallèle
- bash — Ajouter la modularité à la fiche et à l'état
- bash — Valider et commiter la modularité
- job_output

**Synthèse produite :**

⏵ Bilan : modularité mesurée, suite prête

Fait et commité (`43316839`). La parallélisation a tenu : 36 matrices (12 couches × 3), co-occurrence exacte 5120², 16 processus, une poignée de minutes.

\## Ce que la modularité dit

| matrice | Q | nul | z |
|---|---:|---:|---:|
| L60 `in_proj_qkv` | **+0,0387** | −0,0004 | +326 |
| L62 `out_proj` | +0,0380 | −0,0003 | +196 |
| L40 `in_proj_qkv` | +0,0349 | −0,0003 | +324 |
| L63 `q_proj` | +0,0348 | −0,0005 | +260 |
| L43 `o_proj` | +0,0331 | −0,0003 | +410 |
| L57 `in_proj_qkv` | +0,0312 | −0,0003 | +299 |
| **`mlp.up_proj`** (les 12 couches) | **+0,0046 à +0,0122** | −0,0002 | +58 à +163 |

**Statistiquement certaine** (z de 58 à 410), **pratiquement faible** : Q ≤ 0,04, là où une communauté franche se lit au-delà de 0,3. C'est la même histoire que tout le chantier : un support quasi uniforme ne laisse que des écarts de second ordre. Et le FFN reste le plus bas — le contrôle interne tient une troisième fois.

L'assortativité des degrés a été calculée mais sa normalisation est fausse pour des arêtes pondérées : je ne la reporte pas.

\## Ce que ça change pour les dérivés

L'élagage « par communautés » **ne peut pas être vendu comme une découverte** : il doit être jugé à **bits égaux** contre la magnitude. C'est précisément le contrôle de coût que les campagnes d'élagage classiques n'ont pas, et c'est là que le chantier A6 a une chance d'être original.

\## La suite : la campagne de dérivés

Le protocole est fixé et prêt à tourner (statique, parallèle, sans exécution) :

- **12 couches structurées** (32, 40, 43, 47, 49, 51, 55, 57, 59, 60, 62, 63) × **5 familles** (magnitude, structuré, topologique-hubs, conscient du coût, aléatoire) × **3 densités** (20, 40, 60 %) ;
- **quatre mesures** par dérivé : énergie retenue, erreur de reconstruction, **coût en bits** (masque à écarts + signes + échelles), **fidélité des hubs** ;
- **la frontière de Pareto** bits ↔ erreur, par famille et par couche ;
- **deux contrôles obligatoires** : l'aléatoire à densité égale, et le contrôle de coût (un élagage qui ne réduit pas l'entropie du masque n'est pas un gain Drave).

Sortie : les deux ou trois dérivés à matérialiser dans le format Drave, et le chiffre à opposer aux −12,5 % du masque à 40 % déjà mesuré sur le modèle ternaire.

Dis « go » et je lance la campagne — ou dis-moi si tu veux d'abord un critère topologique supplémentaire (résistance effective, centralité spectrale) dans la comparaison.

### Tour 20 — go

*10 appels d'outils.* Actions notables :

- bash — Campagne de dérivés en parallèle
- job_output
- bash — Corriger le calcul des écarts et relancer
- bash — Appliquer la correction et relancer la campagne
- bash — Frontière de Pareto et contrôles de la campagne
- bash — Écrire la section des dérivés et mettre l'état à jour
- bash — Committer la campagne de dérivés

**Synthèse produite :**

⏵ Bilan : la campagne de dérivés et la frontière de Pareto

Campagne faite et commitée (`625c7b89`) : 12 couches × 3 matrices × 5 familles × 3 densités, en statique, 14 processus. Aucune erreur.

\## La frontière

| dérivé | bits / ligne | erreur de reconstruction |
|---|---:|---:|
| `hubs_20` (colonnes entières, 20 %) | 1 784 | 0,911 |
| `cout_20` (fenêtres de 8 dans l'ordre par norme) | 2 638 | 0,857 |
| `hubs_40` | 2 879 | 0,822 |
| `hubs_60` | **3 972** | **0,717** |
| `cout_60` | **5 113** | **0,631** |
| `mag_20` | 5 714 | 0,615 |
| `mag_40` | 8 172 | **0,470** |
| `mag_60` | 9 269 | 0,451 |

\## Trois lectures

1. **Aux budgets serrés, les familles structurées gagnent.** À erreur ≈ 0,72, les hubs coûtent **3 972 bits** là où la magnitude en demande ≈ 5 700 (et le structuré naïf 8 972) : **1,4× moins cher** pour la même fidélité.
2. **Aux budgets larges, la magnitude est seule.** Elle atteint 0,470 à 8 172 bits et **aucune** famille structurée n'y arrive : un dérivé unique ne peut pas servir les deux régimes.
3. **Le conscient-du-coût domine le structuré naïf partout** (2 638 contre 5 088 à 20 %, 4 050 contre 7 747 à 40 %) — choisir des positions **regroupées** dans l'ordre par norme paie à masse gardée égale. C'est la contribution propre de ce chantier : un critère d'élagage qui intègre le coût de l'adresse, pas seulement la magnitude.

Le **contrôle aléatoire est le plus mauvais partout** à densité égale (0,846 à 40 % pour 8 181 bits), et le FFN suit le même ordre — l'instrument ne fabrique pas le classement.

\## Les deux ou trois dérivés à retenir

- **budget serré** : `hubs_60` (colonnes entières, les canaux massifs) — 3 972 bits, erreur 0,717, et il préserve la topologie des hubs par construction ;
- **budget moyen** : `cout_60` — 5 113 bits, erreur 0,631 ;
- **budget large** : `mag_40` — 8 172 bits, erreur 0,470, la seule option à ce niveau.

\## Ce qui pourrait rendre ce classement faux

Le coût de masque est une estimation par l'entropie des écarts sur 600 lignes ; le masque des hubs est partagé entre les lignes (12 bits imputés par ligne, surcoût réel mais négligeable) ; et surtout **l'erreur de reconstruction n'est pas la perplexité**. Le classement à bits égaux doit être rejoué en PPL sur les trois dérivés retenus — c'est la seule mesure qui manque, et elle est hors de portée en statique.

\## Où on en est

Le chantier A6 a maintenant : la carte topologique des 64 couches, la modularité, la Pareto des cinq familles, et deux critères qui tienne
… [581 caractères tronqués]

### Tour 21 — je ne suis pas sûr que tu comprends assez la vision Drave pour cette tâche. On dirait que tu essaie des approches d'opti … [586 caractères tronqués]

*9 appels d'outils.* Actions notables :

- bash — Calibrer la segmentation par profils positifs et négatifs
- job_output
- bash — Vérifier torch et CUDA
- bash — Segmentation GPU : partage de support et noyaux négatifs
- bash — Corriger et relancer la segmentation GPU
- bash — Synthèse de la segmentation
- bash — Consigner la segmentation et conclure

**Synthèse produite :**

⏵ Bilan : la segmentation ne trouve pas de groupes — et ce que ça implique

Campagne faite sur **GPU** (torch 2.11, 2 × RTX 5000) : 8 couches × 3 matrices, balayage des seuils positifs (1, 5, 10, 20 %) et du seuil d'accord, avec le **noyau négatif**. Le GPU a servi : 24 matrices × 4 seuils de similarité 4096² en ~3 minutes, contre une heure sur CPU.

\## Le résultat, dans le bon cadre

| q+ (positifs) | seuil d'accord | groupes | taille méd. | span méd. | **partage** \|union\|/Σ | noyau négatif |
|---|---:|---:|---:|---:|---:|---:|
| 1 % | 0,05 | 174 | **2** | 0,019 | **0,951** | 4 % |
| 5 % | 0,05 | **1** | 4 096 | 1,00 | 0,005 | 0 % |
| 10 % | 0,05 | **1** | 4 096 | 1,00 | 0,002 | 0 % |
| 20 % | 0,15 | 47 | **2** | 0,347 | **0,859** | 4 % |

Deux régimes seulement, et aucun n'est utilisable : **ou tout chaîne** (un seul groupe de 4 096 neurones dès que le seuil positif dépasse ~5 %, le défaut classique du lien simple), **ou des paires** (taille médiane 2) qui ne partagent presque rien — le partage \|union\|/Σ de 0,86 à 0,95 dit que l'union de leurs supports vaut 86-95 % de la somme : **chaque neurone a son jeu de connexions privé**.

Le **noyau négatif** (l'intersection de leurs 20 % de connexions les plus faibles) est à **4 %** : les neurones ne partagent pas non plus ce qu'ils *ignorent*.

C'est la **cinquième mesure indépendante** qui converge : support i.i.d. (Jaccard = prédiction à la 4ᵉ décimale), courbe de fenêtre sur la droite 45°, indistinguabilité du dé-tournement, modularité Q ≤ 0,04, et maintenant la segmentation positive/négative.

\## Ce que ça veut dire pour la restructuration

La vision est juste, et c'est le modèle qui ne fournit pas la matière : **il n'y a pas de localités afférentes ou efférentes à découvrir dans un réseau entraîné sans contrainte de structure**. Les groupes doivent donc être **produits**, et c'est là que l'expérience devient intéressante — elle est statique, donc faisable :

1. **Imposer une partition** : G groupes de m neurones (par exemple 32 × 128 sur 4 096) et, pour chaque groupe, un **span partagé** de s origines (choisi par l'énergie agrégée du groupe, pas par neurone).
2. **Quantifier** : les poids hors du span du groupe sont mis à zéro ; dedans, ternaire g128.
3. **Mesurer** : énergie retenue, erreur de reconstruction, **coût en bits** (le span est adressé **une fois par groupe**, le masque est relatif au span, les signes restent par poids).
4. **Comparer** : au **libre** (masque par neurone, sans span) **à bits
… [758 caractères tronqués]

### Tour 22 — pour le cout en bits, évaluer s'il y a des ordonancements payants possibles afin d'adresser par deltas

*1 appels d'outils.* Actions notables :

- bash — Comparer les ordonnancements pour l'adressage delta

**Synthèse produite :**

⏵ Bilan : les ordonnancements payants pour l'adressage par deltas

Mesuré sur la représentation **groupée** (32 groupes de 128 neurones, span partagé de 1 024 origines, soit 20 %), en comparant quatre ordres des origines — et c'est le résultat que tu attendais : **oui, il y a des ordonnancements payants**, mais pas ceux qu'on croit.

| ordre des origines | bits du masque (L63 `q_proj`) | bits du masque (L31 `up_proj`) | tronçons par span |
|---|---:|---:|---:|
| naturel | 1 646 | 1 502 | 815 / 821 |
| **par norme** (hubs d'abord) | 1 545 (**−6 %**) | 1 358 (**−10 %**) | 631 / 618 |
| **première apparition** (groupes) | **1 427 (−13,3 %)** | **1 300 (−13,5 %)** | **498 / 535** |
| aléatoire (contrôle) | 1 648 | 1 503 | 822 / 819 |

\## Ce qui paie, et pourquoi

**L'ordre « première apparition »** — trier les origines par le premier groupe dont le span les contient, puis par énergie — est le meilleur : il place le **préfixe partagé** (les hubs, que tous les groupes ont dans leur span) en tête, puis les origines **propres à chaque groupe** à la suite, une plage par groupe. Résultat : les positions d'un neurone se regroupent dans **une seule plage de son groupe** au lieu d'être éparpillées — d'où **−13,4 %** de bits de masque, et le nombre de tronçons par span tombe de 815 à **498**.

C'est un ordonnancement **structurel** : il n'existe que parce qu'on a d'abord imposé la partition en groupes. Sans groupes, l'ordre par norme ne donnait que 0-2,5 % — la différence entre les deux mesures est exactement le gain de la restructuration, et il est **réel mais modeste**.

\## La limite, et elle est importante

Le **span lui-même ne compacte pas** : l'union des 32 spans couvre **96,9 %** des origines à la couche 63 (`q_proj`) et **76,0 %** à la couche 31 (`up_proj`). Autrement dit les groupes ne se partagent pas un *sous-espace* étroit : tous les spans recouvrent presque tout l'espace d'entrée. L'adressage du span reste donc à ~25 bits par groupe quel que soit l'ordre — c'est le préfixe partagé qui paie, pas l'intervalle.

\## Ce que ça change dans le modèle de coût

Le coût en bits d'un dérivé groupé se décompose maintenant en trois termes mesurés :

1. **le préfixe partagé** (les hubs dans tous les spans) — une fois, quasi gratuit ;
2. **les origines propres à chaque groupe** — adressées par plage, l'ordonnancement « première apparition » les rend contiguës (**−13 %** sur le masque) ;
3. **les positions par neurone dans son groupe** — les deltas internes, dont le coût d
… [633 caractères tronqués]

### Tour 23 — on ne cherche tant pas à compacter qu'a avoir des flux d'événements efficaces et optionnelement avoir des listes ordonan … [113 caractères tronqués]

*2 appels d'outils.* Actions notables :

- bash — Courbes de troncature des listes afférentes et efférentes
- job_output

**Synthèse produite :**

⏵ Bilan : les listes sont tronquables, mais sans géométrie variable

Mesuré sur trois matrices, dans les deux sens — et le résultat est net : **la courbe de troncature existe, elle est lisse, et elle n'a presque rien à faire varier**.

\## Les courbes

| préfixe n | efférent L63 `q_proj` | efférent L31 `up_proj` | efférent L63 `o_proj` | afférent (L63 `q_proj`) |
|---|---:|---:|---:|---:|
| 1 | 0,6 % | 0,4 % | 0,6 % | 0,4 % |
| 8 | 3,1 % | 2,4 % | 3,0 % | 2,3 % |
| 32 | 8,6 % | 7,3 % | 8,4 % | 6,8 % |
| 128 | 22,6 % | 20,7 % | 22,0 % | 18,8 % |
| 256 | 35,4 % | 33,2 % | 34,6 % | 30,0 % |
| **n pour 80 %** | **1 228 / 4 096** | **1 276 / 4 096** | **1 267 / 4 096** | **1 584 / 5 120** |

Deux lectures, et elles commandent tout :

1. **Pas de coude.** Les magnitudes d'une ligne (ou d'une colonne) sont quasi uniformes — c'est la gaussienne déjà mesurée. Un budget d'événement réaliste (lire 8 ou 32 entrées) capte **3 ou 9 %** du flux ; pour 80 % il faut lire **30 % de la liste**. Le compromis existe (couper à 30 % économise 70 % des lectures pour 20 % d'énergie perdue, soit ~10 % d'erreur sur le produit scalaire pour une activation uniforme), mais c'est une **rampe lisse**, pas un seuil.
2. **La géométrie variable est quasi absente.** L'écart p10↔p90 du *n* nécessaire à 80 % est de quelques dizaines d'entrées sur 4 096 (1 171-1 262 pour `q_proj` ; 1 446-1 620 pour l'afférent) : toutes les origines demandent le **même budget**. Un réglage global par couche suffit — il n'y a pas de sous-population à servir plus court.

\## La seule exception, et elle est cohérente

**L63 `o_proj`** — la matrice la plus structurée du modèle — a la seule dispersion exploitable : à n = 256, la part captée va de **13,6 % à 87,2 %** selon l'origine, et **12,4 % des origines** atteignent déjà 80 %. C'est exactement là où la topologie mesurée (λ₁ = 429, 9 hubs) laissait attendre une géométrie variable — et elle y est, faiblement.

\## Conséquence pour la vision

- **La troncature dynamique est un levier global**, pas par événement : un budget par couche (et par matrice), décidé une fois, avec la courbe ci-dessus comme cahier des charges. C'est un compromis qualité-performance **réglable**, mais **uniforme**.
- **Les hubs sont non tronquables** : les 18 dimensions massives alimentent tout le monde avec un fan-out plat — elles doivent être servies en entier, ce qui confirme qu'elles forment un préfixe dense à part.
- **La vraie géométrie variable n'est pas dans les poids**, elle est dans l'
… [692 caractères tronqués]

### Tour 24 — Ça va sembler extrême et absurde en quantité de traitement, mais je veux explorer une approche itérative pour les événem … [504 caractères tronqués]

*1 appels d'outils.* Actions notables :

- bash — Densité et énergie des plans de bits

**Synthèse produite :**

⏵ Bilan : les plans de bits comme hiérarchie d'application

Mesuré sur la quantization 8 bits (échelle par 128 entrées, plan du plus significatif au moins) — et l'idée **tient**, avec une propriété qu'il faut voir : les listes sont **emboîtées**, donc le coût d'application est l'**union** des plans, pas la somme.

\## La matière : densité et énergie par plan

| plan (magnitude) | densité du plan | cumul des événements | énergie captée | erreur |
|---|---:|---:|---:|---:|
| bit 6 (poids ≥ 64/127) | 14,2 % | **14,2 %** | **57,3 %** | 0,427 |
| + bit 5 (≥ 32) | 33,5 % | **44,1 %** | **91,1 %** | **0,089** |
| + bit 4 (≥ 16) | 42,6 % | 69,7 % | 98,7 % | 0,013 |
| + bit 3 (≥ 8) | 46,8 % | 84,9 % | 99,9 % | 0,0015 |
| plan de signe | 99,0 % | — | — | à appliquer d'emblée |

Le mécanisme se lit ainsi : **le plan 6 est une liste de 14 % des destinations qui porte 57 % de l'énergie** ; en ajoutant le plan 5, on applique **44 % des poids pour 91 % de l'énergie** — c'est un **seuil de magnitude sur une grille de puissances de 2**, avec la propriété décisive que les listes sont **emboîtées** (les 1 du plan haut sont inclus dans l'union des plans bas). Le convertisseur à précision variable est donc réalisable exactement comme tu le décris : on applique les plans dans l'ordre et on **s'arrête**.

\## Ce que ça donne, et ce que ça ne donne pas

**Ça donne un vrai bouton qualité-coût, net et progressif** : 1 plan = 14 % des applications pour 57 % de l'énergie ; 2 plans = 44 % pour 91 % ; 3 plans = 70 % pour 99 %. Le coût d'application est l'union, pas la somme — sinon les plans bas (50 % de densité) ruisselleraient sur tout, et c'est le point fort de la décomposition.

**Ça ne donne pas de compaction de stockage** : chaque « liste de 1 » doit porter ses **adresses** (~12 bits chacune), et le total des 1 sur 7 plans vaut ~4,5 n adresses = 54 n bits, contre 8 n bits pour le poids dense. Le gain est un gain d'**exécution** (le nombre d'événements appliqués), pas de taille de fichier — sauf si les adresses sont delta-codées par l'ordonnancement group-aware (les −13 % mesurés), ce qui reste à simuler sur ces listes emboîtées.

**Et la géométrie variable est encore quasi absente** : l'énergie captée par les 2 plans hauts, calculée **par origine**, vaut 0,910 en médiane avec p10 = 0,896 et p90 = 0,924. Toutes les origines demandent les **mêmes plans** — le budget se règle par couche, pas par événement. C'est la septième mesure qui dit la même chose, et elle commence à faire un fai
… [828 caractères tronqués]

### Tour 25 — si on voulait appliquer ça aussi aux adresses, c'est à dire prendre les 12 bits d'adresses pour en faire un arbre de lis … [128 caractères tronqués]

*1 appels d'outils.* Actions notables :

- bash — Entropie des adresses et gain du code de préfixe

**Synthèse produite :**

⏵ Bilan : l'arbre d'adresses se heurte à l'entropie des adresses

Mesuré, et avec une correction de ma part sur la première passe (les adresses des plans sont les **5 120 dimensions d'entrée**, pas les 4 096 sorties que j'avais écrites — l'alphabet changeait la référence).

\## Le chiffre

| cas | entropie des adresses | code préfixe optimal (Huffman) | plat | gain |
|---|---:|---:|---:|---:|
| plans de bits, L63 `q_proj` (dimensions) | 12,29 – 12,32 bits | 12,33 – 12,40 | **12,00** | **0 %** (le code est plus long que le plat) |
| plans de bits, L31 `up_proj` | 12,29 – 12,32 | 12,32 – 12,40 | 12,00 | 0 % |
| listes afférentes du `lm_head` (top-51) | **11,68** | **11,71** | 12,32 | **+5,2 %** |

Deux constats, et le second est le plus important :

1. **Sur les listes denses (les plans de bits), l'arbre ne peut rien** : la distribution des adresses est essentiellement uniforme — l'entropie touche le maximum (12,32/12,32) et un code préfixe *coûte* même 3 % de plus que le codage plat, à cause de la redondance entière des longueurs. Un trie de 12 niveaux sur une distribution uniforme **est** le codage plat : 12 bits, sans gain.
2. **Sur les listes creuses et biaisées (le `lm_head`), l'arbre gagne 5,2 %** — et ce gain vient des **hubs** : quelques adresses très fréquentes prennent un code court, la queue un code long. C'est le seul endroit du modèle où l'arbre d'adresses a de la matière.

\## Ce que ça dit de l'idée

L'arbre de préfixes est borné par l'entropie, et l'entropie des adresses est presque maximale partout — même raison que tout le reste : la distribution des poids et des supports est uniforme. **L'arbre balancé ne peut pas substituer au plat quand les adresses sont équiprobables** ; là où elles ne le sont pas (les hubs), il rapporte ~5 %, ce qui reste modeste.

La lecture *hiérarchique* de l'idée — un arbre où les nœuds sont des **groupes** d'adresses co-occurrentes, et où l'adressage est un chemin dans l'arbre — se ramène à la segmentation mesurée précédemment : le partage des supports est de 0,78 à 0,95 (l'union vaut 78-95 % de la somme), donc un nœud d'arbre regroupant des adresses fréquemment ensemble **n'existe presque jamais** ; l'arbre dégénère en plat.

\## Ce qui reste vrai

L'arbre garde un intérêt **d'exécution**, pas de codage : si les adresses sont ordonnées group-aware (les −13 % mesurés sur le masque), alors un trie à deux niveaux — « quel groupe » puis « quelle adresse dans le groupe » — réduit le **chemin de décodage** (un préfixe de 
… [780 caractères tronqués]

### Tour 26 — l'entropie d'un modèle est elle justifiée par la réalité ou bien c'est plus un effet secondaire du mode d'apprentissage?

**Synthèse produite :**

⏵ Réponse : la question se dissout en deux entropies

La réponse honnête est : **les deux, mais pas au même endroit** — et c'est la distinction qui compte pour Drave. Il y a **deux entropies** dans ce qu'on a mesuré, et elles n'ont pas la même origine.

\## 1. L'entropie alignée sur les axes — un artefact

C'est celle que toutes mes mesures d'adresses voient : le support en ±1/0 i.i.d., la distribution gaussienne des poids, l'entropie des adresses au maximum, l'arbre de préfixes sans gain. Elle vient de trois choses, aucune n'étant la donnée :

- **la symétrie de permutation de l'architecture** : permuter les neurones d'une couche (avec l'entrée et la sortie correspondantes) donne la même fonction. Le réseau n'a donc *aucune raison* d'aligner ses indices sur quoi que ce soit — il n'existe pas de base canonique. Toute structure alignée sur les axes (blocs, listes, arbres) serait **accidentelle**, pas nécessaire ;
- **l'initialisation et la décroissance des poids** : les poids partent d'une gaussienne i.i.d. (l'init de variance contrôlée est la distribution d'entropie maximale à norme donnée), et l'entraînement les déplace dans un espace de grande dimension sans les *réorganiser*. La mesure du décile à **0,444** contre **0,439** pour une gaussienne dit exactement ça : distributionnellement, les poids sont presque restés à l'init ;
- **la rotation du format ternaire** : elle blanchit explicitement ce qui restait (CV des colonnes 0,1175 → 0,0215). C'est un artefact de la *compression*, pas du modèle.

\## 2. L'entropie sans coordonnées — la réalité

Le spectre, lui, est **invariant** : il ne dépend pas de la base, donc il décrit la fonction, pas la paramétrisation. Or nos mesures disent qu'il est **proche de Marchenko-Pastur** (15 valeurs propres au-dessus du bruit, 2 % de la trace) : le réseau utilise réellement **beaucoup de directions**, et ce n'est pas un artefact de l'init — une fonction de bas rang aurait un spectre concentré, et l'entraînement ne peut pas le disperser.

C'est là que la donnée parle : un modèle de 27 B qui prédit du texte quelconque **a besoin** de cette richesse — ce que la littérature appelle la superposition (bien plus de « features » que de dimensions, donc non orthogonales, donc non alignées sur les axes). L'entropie spectrale est donc **justifiée par la réalité**.

\## 3. Ce qui trancherait, et ce que la littérature dit déjà

Le test décisif : **une structure imposée à l'entraînement peut-elle égaler la qualité ?** Trois résultats con
… [1878 caractères tronqués]

### Tour 27 — documente-ça et ajuste ce que les différents chantiers de Drave peuvent tirer parti de ces conclusions et stratégies.

*7 appels d'outils.* Actions notables :

- bash — Repérer la place de la doc théorie
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/deux-entropies.md`
- bash — Lire le tableau de la carte documentaire
- bash — Ajuster la carte, la roadmap, l'état et le journal
- bash — Corriger les liens et la puce
- bash — Committer la théorie et le réajustement
- job_output

**Synthèse produite :**

⏵ Bilan : la théorie écrite et les chantiers réajustés

\## Le document

**[`docs/theorie/deux-entropies.md`](../../docs/theorie/deux-entropies.md)** — la théorie, sans tableaux de chiffres (ils restent dans les fiches, liées en § 10), en dix sections :

- **la symétrie de permutation** : permuter les neurones laisse la fonction identique, donc l'ordre n'a **jamais eu de raison d'être appris** — ce n'est pas une propriété manquante, c'est une symétrie ;
- **l'initialisation et la décroissance** : le prior gaussien d'entropie maximale, et la redondance de la paramétrisation (10× en bits par poids pour quelques pour cent de qualité) ;
- **la rotation du format** : le blanchiment délibéré, qui fait lire la platitude du fichier ternaire comme un fait du format, pas du modèle ;
- **le spectre** : invariant, proche du bruit — la fonction utilise beaucoup de directions (superposition), et c'est la donnée qui le force ;
- **les trois régimes** : *exploiter* (coût nul), *imposer* (coût de qualité à mesurer), *chercher* (mesuré nul, clos) ;
- **les cinq erreurs interdites** et **ce qui pourrait renverser la conclusion** (un modèle entraîné avec une pénalité de localité, une architecture à base fixe, une mesure d'activation).

La formule à retenir : **l'entropie alignée est le prix de la liberté de base ; l'entropie spectrale est le prix de la donnée.**

\## L'ajustement des chantiers

Nouvelle section de la [roadmap](../../docs/pilotage/roadmap.md) : « Ce que les deux entropies changent ».

| programme | ce qui change concrètement |
|---|---|
| **A — le moteur** | plus de recherche d'ordre dans les poids. Le levier est le **choix de représentation** et la **géométrie réelle** : hubs en préfixe dense, profil de colonnes préservé et replié dans l'activation, **plans de bits** comme précision progressive (un bouton par couche, pas par événement), ordonnancement **group-aware** seulement (−13 % sur les masques), et la **parcimonie d'activation** comme vrai levier d'activité. Placement : partition par **lignes** gratuite, par colonnes non. |
| **N — le natif** | c'est lui qui hérite du plus gros changement : **la structure s'impose dès l'init** (pénalité de localité, quantification structurée entraînée) et la distillation vise un **élève structuré** — plus de compression après coup. La thèse devient : *la structure s'impose, elle ne se découvre pas*. |
| **B — l'intelligence** | l'étage se construit sur la **géométrie sans coordonnées** (Gram, similarités), et les groupes 
… [1052 caractères tronqués]

### Tour 28 — exit

**Synthèse produite :**

⏵ Clôture de la session

Session terminée. Tout est commité et vert.

\## Ce que la session a laissé

**Les fiches** (avec leurs JSON) : [localité des poids](../../reports/rapport-localite-poids-27b.md) · [indices sémantiques et deux axes](../../reports/rapport-indices-semantiques-27b.md) · [topologie des 64 couches](../../reports/rapport-topologie-64-couches.md) · [rapport final du ternaire](../../reports/rapport-final-bonsai-ternaire.md) · [segmentation](../../reports/segmentation-27b.json) et [dérivés](../../reports/derives-27b.json).

**La théorie** : [les deux entropies](../../docs/theorie/deux-entropies.md) — l'entropie alignée est un artefact (symétrie de permutation, init, base), l'entropie spectrale est la fonction ; les quatre programmes A/B/N/R réajustés dans la roadmap.

**Les outils** : `tools/safetensors_plages.py` (lecture par plages, aucun téléchargement de 55 Go) et `tools/hadamard.py` (dé-tournement validé à 5·10⁻⁷).

**Les commits**, du premier au dernier : `e0870191` → `8c137d90` (16 commits sur le chantier), le dernier portant la théorie et le réajustement des programmes.

**L'état** : `en-cours` à jour (10 puces, A5 clos / A6 ouvert), roadmap avec la nouvelle section, journal au fil des jours, `revue_documentation` et `verifie_en_cours` verts, dépôt propre.

\## La phrase à retenir

> **L'entropie alignée est le prix de la liberté de base ; l'entropie spectrale est le prix de la donnée.** L'ordre des neurones n'a jamais été appris ; la structure s'impose, elle ne se découvre pas.

\## Reprise

Deux points d'entrée, selon l'humeur du jour :

1. **La mesure qui manque** : l'activation (densité, co-utilisation, features) — la seule où la structure dynamique peut exister là où la géométrie statique est plate, et le GPU est disponible pour ça.
2. **Le programme N** : entraîner avec la structure imposée dès l'init (localité, quantification structurée), distillation vers un élève structuré — les méthodes mesurées (hubs, spans partagés, plans de bits, ordonnancement group-aware) y sont prêtes à servir.

Le bloc-notes de travail (`/tmp/sft_cache`, `/tmp/topo_27b.json`, `/tmp/derives_27b.json`) survit jusqu'au prochain redémarrage ; les résultats importants sont, eux, dans le dépôt.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/localite-poids-27b.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-localite-poids-27b.md` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-22/moteur.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/indices-semantiques-27b.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-indices-semantiques-27b.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-final-bonsai-ternaire.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-topologie-64-couches.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/deux-entropies.md` | 1 | 0 |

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
- … et 176 autres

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
- **T4** `code 2 bits + échappement 1 octet : couverture 55.8% -> 3.72 b/p (+ échelle f16/128 = 3.84 b/p)`
- **T4** `code 3 bits + échappement 1 octet : couverture 91.5% -> 2.48 b/p (+ échelle f16/128 = 2.60 b/p)`
- **T4** `code 4 bits + échappement 1 octet : couverture 99.7% -> 2.71 b/p (+ échelle f16/128 = 2.83 b/p)`
- **T4** `18,56** et **625 ms au lieu de 3,9 s** sur Qwen3-30B-A3B.`
- **T5** `ffn_gate/up (entrée = résidu)               128       11.41 G  42.5%     2.50 Go`
- **T5** `ffn_down (entrée = silu(gate)*up)            64        5.70 G  21.2%     1.25 Go`
- **T5** `qkvz (entrée = résidu)                       96        4.03 G  15.0%     0.88 Go`
- **T5** `ssm_out (entrée = norme à porte)             48        1.51 G   5.6%     0.33 Go`
- **T5** `sortie (norme finale, dense)                  1        1.27 G   4.7%     0.28 Go`
- **T5** `plongement (table, non matvec)                1        1.27 G   4.7%     0.28 Go`
- **T5** `attn_q/k/v (entrée = résidu)                 48        1.17 G   4.4%     0.26 Go`
- **T5** `attn_output (entrée = attn)                  16        0.50 G   1.9%     0.11 Go`
- **T5** `TOTAL                                       402       26.87 G 100.0%     5.88 Go`
- **T5** `poids dont l'entrée est une activation intermédiaire (creusable) : 7.72 G = 28.7%`
- **T5** `poids dont l'entrée est le résidu (dense)                      : 19.15 G = 71.3%`
- **T5** `à densité 50% sur les seules entrées intermédiaires : 5.03 Go/jeton (0.26x)  -> plafond 448 Go/s : 89 t/s`
- **T5** `à densité 22% sur les seules entrées intermédiaires : 4.56 Go/jeton (0.28x)  -> plafond 448 Go/s : 98 t/s`
- **T5** `à densité 13% sur les seules entrées intermédiaires : 4.41 Go/jeton (0.29x)  -> plafond 448 Go/s : 102 t/s`
- **T6** `docs/pilotage/roadmap.md:350:2. **Le saut de calcul existe, le saut de contenu n'existe pas.** La sortie précoce gagne **24,05 %** de temps en`
- **T6** `docs/theorie/histoire.md:12:| **le virage événementiel** | l'idée qui a tout changé : ne plus multiplier des matrices, mais **pousser des listes d'activation** vers leurs destinations (AER, *Address E`
- **T6** `groupes d'entrée portant 80 % de l'énergie, par groupe de 128 destinations : médiane=32/40 min=32 max=32`
- **T6** `groupes d'entrée portant 80 % de l'énergie, par groupe de 128 destinations : médiane=32/40 min=31 max=32`
- … (tronqué)

## 5. Erreurs rencontrées

21 sorties en erreur ou divergentes. Les premières :

- **T1** : CMAKE_CUDA_FLAGS:STRING= CMAKE_CUDA_FLAGS_DEBUG:STRING=-g CMAKE_CUDA_FLAGS_MINSIZEREL:STRING=-O1 -DNDEBUG CMAKE_CUDA_FLAGS_RELEASE:STRING=-O3 -DNDEBUG CMAKE_CUDA_FLAGS_RELWITHDEBINFO:STRING=-O2 -g -DN
- **T2** : sign_widths: [5120, 6144, 17408] len(sign_values): 28672 valeurs: [-1, 1] noms de poids signés: 401 | inverse: ['token_embd.weight'] blk.0.ffn_up.weight      codes=0.336 0.328 0.336 0.000  H=1.585 b/p
- **T4** : matrice échantillon : (4096, 17408) densité 0.6723   par ligne    moyenne= 11703.3 écart-type=   4.3 CV=0.0004 min=11696 max=11724   par colonne  moyenne=  2753.7 écart-type=  30.6 CV=0.0111 min=2631 
- **T7** : [stderr] Traceback (most recent call last):   File "<stdin>", line 10, in <module> ValueError: could not broadcast input array from shape (64,128) into shape (64,0) [exit code: 1]
- **T7** : segments de signes : [5120, 6144, 17408] -> (0, 5120) (5120, 11264) (11264, 28672) [stderr] Traceback (most recent call last):   File "<stdin>", line 23, in <module>   File "/tmp/hadamard.py", line 22
- **T8** : réel : 4096 destinations, densité 0.6722 réel (attn_qkv couche 0)   W=256: 5.0%  W=512:10.0%  W=1024:20.0%  W=2048:40.0%  W=4096:80.0%   (ligne 45° = 5% … 80%) planté : fenêtre de 640    W=256: 6.2%  
- **T9** : === localité du bf16 de base (avant toute quantification) === qkv   (10240, 5120)  fenêtre sur 10/25/50 % des origines -> 0.11  0.27  0.52   (sans localité : 0.10 0.25 0.50) | top10 % d'une destinatio
- **T9** : [stderr] Traceback (most recent call last):   File "<stdin>", line 8, in <module>   File "/tmp/hadamard.py", line 8, in fwht     b = a.reshape(-1, n//(2*h), 2, h) ValueError: cannot reshape array of s
- **T9** : contrôle gaussien : top-10 % = 0.439 (théorie 0,325) | après rotation = 0.439  matrice   seuil  densité  erreur  b/p dense  b/p masque qkv        0.50    0.690  0.4585       1.71        1.82 qkv      
- **T9** : JSON mis à jour [stderr]   ❌ commit refusé : 2 fait(s) stagé(s) sans docs/pilotage/en-cours.md      · reports/localite-poids-27b.json      · reports/rapport-localite-poids-27b.md      → mettre l'état 
- **T11** : === k=51 — 248320 neurones, 51 entrées === fréquence par dimension : moyenne=2474 (attendu si uniforme 248320) CV=2.267 max=196251 p99=12879 min=615   dimensions les plus afférentes : [3994, 4316, 505
- **T11** : === k=51 (100.0% des entrées) — 248320 neurones === fréquence par dimension : moyenne=2474 (uniforme 248320) CV=2.27 max=196251 (79% des listes) p50=1886 min=615   hubs : [3994, 4316, 505, 56, 3219] -
- **T11** : === top-51 (100.0 % des entrées) — 248320 neurones === frequence : moyenne=2474 (uniforme 248320) CV=2.27 max=196251 (79% des listes) mediane=1886 min=615   hubs : [3994, 4316, 505, 56, 3219] -> [1962
- **T11** : === top-51 (100.0 % des entrees) — 248320 neurones === frequence : moyenne=2474 (uniforme 248320) CV=2.27 max=196251 (79% des listes)   jac ok [stderr] Traceback (most recent call last):   File "<stdi
- **T11** : [stderr] Traceback (most recent call last):   File "<stdin>", line 15, in <module> IndexError: list index out of range [exit code: 1]

## 6. Commits

- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add docs/pilotage/en-cours.md reports/rapport-localite-poids-27b.md reports/localite-poids-27b.json jo
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' import json p='reports/localite-poids-27b.json' d=json.load(open(p)) d['resultats']['loca
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' p='docs/pilotage/en-cours.md' s=open(p).read() old="la fenêtre d'origines suit la **droit
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' p='docs/pilotage/en-cours.md'; s=open(p).read() import re i=s.index('- **A5 — localité de
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' p='journal/2026-11-22/moteur.md'; s=open(p).read() note = """ ### 16 h 20 — A5 : la liste
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' p='docs/pilotage/en-cours.md'; s=open(p).read() i=s.index('- **A5 — indices sémantiques, 
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' p='docs/pilotage/en-cours.md'; s=open(p).read() i=s.index('- **A5 — indices sémantiques, 
- ÉTAT — LA PUCE A5 DES INDICES SÉMANTIQUES RAMENÉE SOUS 80 MOTS : 58 MOTS, LE VERDICT ET LES DEUX LIENS CONSERVÉS" && git log --oneline -1
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' p='docs/pilotage/en-cours.md'; s=open(p).read() i=s.index('- **A5 — indices sémantiques, 
- ÉTAT — LA PUCE A5 RAMENÉE À 55 MOTS : LE VERDICT SUR L'ORDRE (0-2,5 %) ET SUR LE MASQUE (−12,5 %) CONSERVÉ, LES LIENS AUSSI" && git log --oneline -3 && git stat
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add reports/rapport-final-bonsai-ternaire.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md journa
- OUTILS — LE LECTEUR SAFETENSORS PAR PLAGES ET LE MODULE HADAMARD ENTRENT DANS tools/ POUR LE CHANTIER D'ÉLAGAGE : AUCUN TÉLÉCHARGEMENT DE 55,6 Go, DÉ-TOURNEMENT
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add reports/rapport-topologie-64-couches.md reports/topologie-64-couches-agrege.json reports/topologie
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' p='docs/pilotage/en-cours.md'; s=open(p).read() i=s.index('- **A5 clos / A6 ouvert**'); j
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add reports/rapport-topologie-64-couches.md reports/derives-27b.json docs/pilotage/en-cours.md journal
- A6 — LA SEGMENTATION PAR SEUILS POSITIFS ET NÉGATIFS NE TROUVE PAS DE GROUPES (PARTAGE 0,78-0,95, NOYAU NÉGATIF 4 %, PAIRES OU CHAÎNES) : CHAQUE NEURONE A SON J
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add docs/theorie/deux-entropies.md docs/README.md docs/pilotage/roadmap.md docs/pilotage/en-cours.md j

