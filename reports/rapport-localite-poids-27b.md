# Localité et structure des poids — rien dans le bf16, rien à compacter dans le ternaire

> **En une ligne** : sur `Qwen3.8-27B` (bf16) comme sur le ternaire qui en dérive, la **localité des origines et des
> destinations est nulle** — la fenêtre d'origines suit exactement la droite 45°, et les lignes sont **gaussiennes**
> (part du décile supérieur 0,444 mesurée contre 0,439 attendue d'une gaussienne). Le seul gain trouvé est un
> **seuil de quantification ternaire meilleur** : **−9 à −13 % d'octets à erreur de reconstruction égale** sur la couche 0.

Ligne de roadmap : **A5** (formats, matériels) ; intersecte **A7** (format sparse, grappe intra-couche).

## 1. La question

L'algèbre matricielle est **invariante à l'ordre** des lignes et des colonnes : une permutation des origines ou des
destinations ne change pas la fonction. Le matériel standard rend donc le désordre **gratuit** (le coût d'une tuile est
fixe) ; Drave, qui manipule des flux d'événements, paierait au contraire le désordre en taille de listes et en
compaction des destinations. D'où l'hypothèse : il existerait dans un modèle populaire une **structure d'ordre jamais
étudiée** (forte localité origines/destinations), qu'une conversion Drave pourrait révéler et exploiter.

Ce qui a été mesuré : (a) la localité existe-t-elle dans les poids du modèle de base ? (b) survit-elle à la rotation de
Hadamard du format ternaire ? (c) la quantification ternaire peut-elle compacter davantage à qualité égale ?

## 2. Le chiffre

### 2.1 Localité des origines : la droite 45°, exactement

Part de l'énergie d'un groupe de 128 destinations tenue par la **meilleure fenêtre** de `W` origines, sur la couche 0 du
bf16 (fenêtres alignées sur des blocs de 128) :

| fenêtre | 10 % des origines | 25 % | 50 % |
|---|---:|---:|---:|
| `in_proj_qkv` (10 240 × 5 120) | 0,11 | 0,27 | 0,52 |
| `in_proj_z` (6 144 × 5 120) | 0,11 | 0,27 | 0,53 |
| `out_proj` (5 120 × 6 144) | 0,11 | 0,27 | 0,52 |
| `down_proj` (5 120 × 17 408) | 0,11 | 0,26 | 0,52 |
| **sans aucune localité** (`W/n_in`) | **0,10** | **0,25** | **0,50** |

Les couches **3, 4, 31 et 63** (mêmes tenseurs `up_proj` et `down_proj`) donnent **0,102–0,112 · 0,254–0,266 ·
0,505–0,519**, avec un décile de 0,442–0,472 : la couche 0 est représentative, y compris la dernière couche (0,472,
la moins gaussienne des neuf matrices).

Et dans le fichier ternaire `Ternary-Bonsai-2-27B-Q2_0.gguf`, la même courbe pour
`W = 128, 256, 512, 1024, 2048, 4096` donne **2,5 % · 5,0 % · 10,0 % · 20,0 % · 40,0 % · 80,0 %** : exactement `W/n_in`
au dixième près, à chaque taille.

**La localité n'existe pas**, ni avant ni après quantification.

### 2.2 Concentration par destination : c'est une statistique d'ordre

La part du décile supérieur d'une ligne vaut **0,444** (`qkv`), 0,445 (`z`), 0,446 (`out`), 0,444 (`down`). Une matrice
gaussienne de même forme donne **0,4391** mesuré, **0,4393** en théorie. L'apparente « concentration » est donc la
statistique d'ordre d'une ligne gaussienne : **les lignes sont gaussiennes**, sans sous-espace préféré.

### 2.3 Le seuil ternaire est sous-optimal : −9 à −13 % d'octets à erreur égale

Erreur de Frobenius relative de la reconstruction ternaire g128 (seuil `0,5 × moyenne|w|` par groupe, échelle au
moindre carré — reproduit 30,9 % de zéros contre 32,8 % dans le fichier), et coût en bits par poids :

| schéma | densité | erreur `qkv` | erreur `down` | b/p |
|---|---:|---:|---:|---:|
| dense (le fichier) | 0,690 | 0,4585 | 0,4485 | 1,71 |
| seuil 0,75 | 0,550 | **0,4341** | **0,4146** | 1,67 (masque) |
| seuil 1,00 | 0,425 | 0,4532 | 0,4332 | **1,55 (masque)** |
| top-40 % | 0,400 | 0,4622 | 0,4494 | **1,49 (positions)** |
| top-30 % | 0,300 | 0,5274 | 0,5153 | 1,31 (positions) |

Le ternaire dense **gaspille des symboles ±1 sur la queue** de la distribution : en coupant à 55 % de densité, l'erreur
**baisse de 5 à 7 %** *et* le coût diminue. À erreur égale (0,46 sur `qkv`, 0,45 sur `down`), le coût tombe à
**1,49–1,55 b/p contre 1,71**, soit **−9 à −13 %** sur la part ternaire du fichier (26,87 G de poids → 5,74 Go devient
4,90–5,22 Go).

### 2.4 La rotation de Hadamard n'aide pas

Erreur ternaire de `qkv` selon la taille de bloc de la rotation : 0,4589 (B = 64), 0,4590 (128), 0,4588 (256), 0,4587
(512), 0,4586 (1024) — **identique**, et identique à la base primale (0,4585). Sur `down`, la rotation **coûte** 2,2 %
(0,4485 primal contre 0,4586). Le dé-tournement exact (validé ci-dessous) ne récupère aucune structure : sur `qkv`, la
base primale est **indiscernable de deux nuls** (dims pour 80 % de l'énergie : 3 875 primales contre 3 870 et 3 896 pour
les nuls, sur 5 120 ; max/min du profil 2,99 contre 3,00 ; kurtosis 4,37 contre 3,54–3,59), et le résultat est identique
avec l'autre segment de signes ou des signes aléatoires.

### 2.5 Ce qui reste exploitable : l'enveloppe d'échelle

R² de l'identité de la tête sur les log-échelles, et rang nécessaire pour 90 % de leur variance (40 ou 48 groupes) :

| matrice | R² tête | rang 90 % |
|---|---:|---:|
| `attn_qkv` couche 0 | **30,7 %** | **4** |
| `attn_gate` couche 0 | 11,3 % | 23 |
| `ssm_out` couche 0 | 3,1 % | 21 |
| `ssm_out` couche 1 | 1,7 % | 35 |
| `attn_output` couche 3 | 1,9 % | 35 |
| `ffn_up` couche 0 | 7,8 % | 33 |

Une seule matrice de la couche 0 a une enveloppe franchement bas rang. L'enveloppe coûte **0,125 b/p = 7 % du fichier** :
le gain plafonne donc à quelques pour cent, et seulement sur quelques matrices.

### 2.6 Les couches du milieu ne sont pas moins diffuses — la seule qui diffère est la dernière

Hypothèse testée : si les couches du milieu sont les plus **spécialisées** cognitivement, leurs destinations
devraient avoir des **faisceaux d'origines moins diffus**. Mesuré sur `mlp.up_proj` (17 408 × 5 120) à deux
granularités, plus le rang et les valeurs extrêmes :

| couche | fenêtre `B = 32` (10/25/50 %) | fenêtre `B = 128` (10/25/50 %) | rang 90 % (sur 96) | ligne max/méd |
|---|---|---|---|---|
| 0 | 0,104 · 0,258 · 0,510 | 0,102 · 0,255 · 0,506 | 83 (86 %) | 1,64 |
| 15 | 0,105 · 0,259 · 0,511 | 0,102 · 0,255 · 0,506 | 84 (88 %) | 1,30 |
| 23 | 0,106 · 0,261 · 0,514 | 0,104 · 0,257 · 0,508 | 85 (89 %) | 1,26 |
| 31 | 0,106 · 0,262 · 0,515 | 0,103 · 0,255 · 0,507 | 84 (88 %) | 1,49 |
| 39 | 0,106 · 0,262 · 0,515 | 0,104 · 0,259 · 0,511 | 85 (89 %) | 1,58 |
| 47 | 0,106 · 0,261 · 0,515 | 0,103 · 0,256 · 0,508 | 85 (89 %) | 1,51 |
| **63** | 0,105 · 0,260 · 0,512 | 0,103 · 0,256 · 0,508 | **74 (77 %)** | **3,82** |

Deux lectures :

1. **La courbe de fenêtre est identique partout**, y compris à la granularité de 32 origines : le milieu n'a pas de
   faisceaux moins diffus. La localité d'ordre n'est pas une propriété de la position de la couche.
2. **Seule la dernière couche diffère**, et dans l'autre sens que l'intuition : son rang à 90 % tombe de 86-89 % à
   **77 %**, et ses destinations ont des normes **3,82×** la médiane (contre 1,26-1,64 ailleurs). C'est cohérent avec
   une tâche de sortie de dimension effective plus basse (projection sur le vocabulaire), pas avec une spécialisation
   sémantique du milieu.

La spécialisation cognitive du milieu, si elle existe, est donc du côté des **activations** (directions de features),
pas de la géométrie ni de l'ordre des poids. C'est la mesure suivante — densité d'activation par couche, avec le
même contrôle (masque aléatoire de même densité) — et elle est indépendante de tout ce qui précède.

## 3. Le dispositif

- **Modèle de base** : `Qwen/Qwen3.8-27B`, bf16, 27,78 G de paramètres, 18 fragments `safetensors`. Lu par
  **requêtes HTTP partielles** (en-tête safetensors puis `data_offsets` du tenseur) : aucun téléchargement des 55,6 Go.
- **Tenseurs sondés** : couche 0, `in_proj_qkv` (10 240 × 5 120), `in_proj_z` (6 144 × 5 120), `out_proj` (5 120 × 6 144),
  `up_proj` (17 408 × 5 120), `down_proj` (5 120 × 17 408) ; plus `attn_qkv`, `attn_gate`, `ssm_out`, `ffn_up`,
  `ffn_down` de la couche 0 du fichier ternaire, et `ssm_out` L1, `attn_output` L3, `ffn_up` L3/L4/L63.
- **Métriques** : courbe de fenêtre (énergie par groupe de 128 destinations et par bloc de `B` origines) ; part du
  décile supérieur ; erreur de Frobenius relative ; coût en bits par poids (dense base-3 + f16/128 = 1,710 ; masque
  `1 + densité + 0,125` ; positions `log₂C(n_in,k)/n_in + densité + 0,125`).
- **Hadamard inverse** : FWHT de Sylvester normalisée, par blocs de 1024, puis signes explicites (`prism.hadamard.*`) —
  `W = (W_s ⊙ D) H`. Coût **3,1 s** pour 10 240 × 5 120 ; aller-retour exact (0,0 sur le fichier, 7 · 10⁻⁷ sur 5 120
  dimensions).
- **Machine** : Hauru, **CPU seule**, aucun GPU. Données brutes : [`localite-poids-27b.json`](localite-poids-27b.json).

## 4. Contrôles négatifs

1. **Fenêtre plantée** — une matrice où chaque groupe de 128 destinations lit une fenêtre de 640 origines **partagée**
   donne 20,2 % · 40,2 % · 80,1 % · **100 %** · 100 % · 100 % pour les mêmes fenêtres : la métrique trouve une localité
   quand il y en a une, et la localise (saut à 100 % dès 1 024).
2. **Gaussienne synthétique** — 4 000 lignes de 5 120 valeurs normales : part du décile **0,4391**, théorie **0,4393**.
   La valeur mesurée sur le modèle (0,444) est celle d'une gaussienne : il n'y a pas de concentration à expliquer.
3. **Dé-tournement sur matrice plantée** — 8 blocs diagonaux quantifiés puis tournés : la bonne convention recouvre
   **+1,0000**, la mauvaise **−0,0001**, l'absence de dé-tournement −0,0003. Le dé-tournement est juste et le contrôle
   sait rejeter une convention fausse.
4. **Segments de signes** — le segment correct, un autre segment et des signes aléatoires donnent le même profil
   (3 811, 3 810, 3 810 dimensions pour 80 % de l'énergie) : le verdict ne dépend pas de l'hypothèse de segmentation.

## 5. Ce qui pourrait le rendre faux

- **L'erreur de Frobenius n'est pas la PPL.** Un gain d'octets à erreur égale peut déplacer la PPL dans les deux sens :
  seul un passage par le modèle complet tranche.
- **Cinq couches** sont sondées (0, 3, 4, 31, 63 ; neuf matrices) ; les couches intermédiaires ne sont pas toutes
  testées, et la courbe de fenêtre est par groupe de 128 destinations — d'autres granularités ne sont pas testées.
- **Mon quantifieur n'est pas exactement celui de Prism** (30,9 % de zéros contre 32,8 %) : un déplacement de seuil de
  ±0,05 change les erreurs de quelques pour cent.
- **Révision du modèle de base** : le fichier ternaire date du 04/11, le dépôt du 07/11 ; une révision différente
  introduirait du bruit, non de la structure.
- **Lecture par plages** : elle suppose les offsets `safetensors` ; les formes et les écarts-types (0,0157) le
  confirment, mais un décalage donnerait des valeurs aberrantes — ce n'est pas le cas.
- **Le résultat porte sur les poids, pas sur les activations** : la localité peut exister dans les flux d'activation
  (creux, dynamiques) sans exister dans les poids. C'est la mesure suivante, et elle est indépendante de celle-ci.

## 6. Verdict

**L'« essence d'une structure jamais étudiée » n'est pas dans les poids de ce modèle.** Les lignes sont gaussiennes, le
support est i.i.d., la fenêtre suit la droite 45° — dans le bf16 comme dans le ternaire, avant comme après
dé-tournement. Le matériel standard rend le désordre gratuit, mais l'entraînement rend aussi les poids **maximalement
entropiques** : il n'y a pas de redondance d'ordre à récupérer.

Deux conséquences pour la conversion Drave :

1. **La transformation est une création de structure, pas une révélation** : permutation et fenêtres doivent être
   *imposées à la quantification* (et payées en qualité), jamais extraites du fichier.
2. **Le seul gain gratuit est le seuil** : **−9 à −13 %** sur la part ternaire à erreur égale, à valider par PPL.

## 7. Prochaine action

Écrire un écrivain GGUF (Q2_0 avec en-tête `prism.hadamard`) pour produire le modèle à seuil 0,75 et 1,00 et mesurer la
**PPL** contre la référence **4,7165 ± 0,177** (même extrait, même dispositif) ; contrôle négatif : le même écrivain
avec le seuil du fichier doit reproduire 4,7165.
