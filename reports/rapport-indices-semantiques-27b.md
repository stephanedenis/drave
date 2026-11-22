# Indices sémantiques — la liste afférente est une empreinte de sens, mais elle ne compacte rien

> **En une ligne** : la liste des connexions afférentes d'un neurone de sortie, triée par poids, porte une
> **empreinte sémantique faible mais réelle** — 12 % des concepts ont une traduction dans leur top-10 (0 % au
> hasard) et 4,9 % de rappel morphologique (0 % au hasard) ; le recouvrement des listes est **5 à 7×** le hasard
> pour les paires apparentées. Mais cette
> structure est **locale par paire, pas communautaire** (pas de groupes, pas de fenêtre partagée), et elle ne donne
> **aucun espace d'indices global** : les couches 15-47 partagent leur profil de colonnes (r ≥ 0,90), la tête de
> sortie est **non corrélée** avec elles (r ≈ 0,00).

Ligne de roadmap : **A5** (formats, matériels) ; intersecte **A1** (observer) et **A7** (format sparse).

## 1. La question

Les indices d'un modèle sont **ensemencés aléatoirement** : la dimension 3994 n'a aucun lien nécessaire avec les
données qu'elle porte, et l'algèbre matricielle ne s'en soucie pas. L'idée testée : **remplacer ces indices par une
séquence qui a du sens**, en construisant pour chaque neurone la liste de ses connexions afférentes triées par poids,
puis en corrélant ces listes pour faire émerger des sous-ensembles et, à terme, des matrices multidimensionnelles
indexées par un espace qui porte du contenu.

## 2. Ce que disent les listes

### 2.1 Une empreinte sémantique

`lm_head` (248 320 neurones × 5 120 entrées), listes top-51 (1 % des entrées) triées par |w|, Jaccard entre listes :

| jeton sonde | voisins par Jaccard des listes (valeur) |
|---|---|
| `ĠParis` | Paris 0,15 · Ġparis 0,11 · **巴黎** 0,11 · ĠPARIS 0,10 · **ĠParigi** 0,06 · **باريس** 0,06 |
| `Ġwalking` | ĠWalking 0,19 · Ġwalked 0,13 · walking 0,12 · Walking 0,12 · ĠWalk 0,07 · Ġwalks 0,07 |
| `Ġmusic` | music 0,21 · **音樂** 0,15 · **音乐** 0,15 · ĠMusic 0,15 · Music 0,13 · **음악** 0,12 |
| `Ġking` | ĠKing 0,15 · King 0,11 · king 0,09 · Ġkings 0,07 · Ġkitten 0,06 |
| `ĠFrance` | France 0,17 · Ġfrance 0,07 · **ĠFrankreich** 0,07 |
| `Ġoxygen` | ĠOxygen 0,17 · **氧气** 0,16 |

Cinq sondes sur six sont franchement cohérentes : ce sont les **traductions** et la **famille morphologique**. La
liste afférente, réduite à 51 nombres par neurone, porte donc du sens — et c'est exactement l'objet de Drave (des
listes, pas des matrices denses).

### 2.1 bis La métrique non biaisée : signal réel mais faible

Les six sondes du § 2.1 ont été choisies après coup parmi les réussites — c'est un biais de sélection qu'il faut
corriger par une métrique automatique, sur des listes de concepts fixées d'avance :

| test | mesure | contrôle |
|---|---|---|
| **traductions** (16 concepts × 2-5 langues) | au moins une traduction dans le top-10 : **2/16 = 12 %** | **0/200** pour un jeton au hasard |
| **familles morphologiques** (24 bases × 3,4 formes) | rappel@10 : **0,049** | **0,000** (famille d'une autre base) |

Le signal n'est donc pas nul — 12 % contre 0 %, 4,9 % contre 0 — mais il est **faible**, et très inférieur à
l'impression laissée par les sondes choisies. `Paris`, `music` et `king` réussissent ; `water`, `fire`, `tree`,
`house`, `city` échouent. Le top-10 est surtout occupé par les **variantes de surface** du même mot (avec ou sans
espace, capitales, mojibake), pas par les traductions.

### 2.2 Une structure de canaux massifs

Mais la fréquence d'apparition des dimensions est très inégale :

| mesure | valeur |
|---|---|
| dimensions présentes dans **plus de 15 %** des listes | **18** (`56, 220, 505, 663, 1236, 2205, 2560, 2823, 3090, 3091, 3219, 3994, 4316, 4528, 4534, 4832, 4908, 5094`) |
| dimension la plus afférente | **3994**, dans **79 %** des listes, norme de colonne **4,8×** la médiane |
| corrélation présence ↔ norme de colonne | **0,937** |
| dimensions lues par **moins de 5 %** des neurones | **5 067 / 5 120** |
| hubs par neurone | médiane **6**, moyenne 5,9, max 18 |
| signatures de hubs distinctes | **47 051** ; la plus grande (16 976 jetons) est celle des **sans-hub** (ponctuation, symboles) |

Jaccard moyen hors diagonale : **0,031** contre **0,010** pour un tirage uniforme. Pour les paires apparentées :
0,10 à 0,21.

### 2.3 Pas de communautés, pas de compaction

Au seuil de Jaccard 0,12, le graphe des listes donne **1 616 composantes** mais une **composante géante de 878**
jetons qui mélange jetons de bourrage, mojibake et mots sans lien : la similarité des listes **chaîne** (Paris →
Parigi → …) au lieu de **grouper**. La structure sémantique est donc **locale par paire**, pas communautaire. Et une
paire apparentée ne partage que 10 à 21 % de ses top-51 : il n'existe **aucune fenêtre d'origines partageable** —
la compaction mesurée précédemment (droite 45°) n'est pas secourue par le sens.

### 2.4 Pas d'espace d'indices global

Spectre de la matrice de corrélation des colonnes (échantillon de 50 000 neurones) : bord de Marchenko-Pastur à
**4,00**, **15 valeurs propres au-dessus** (λ₁ = 40,4 ; λ₂ = 12,8 ; λ₃ = 9,2), mais elles ne portent que **1,2 %**
de la trace (top 3) et **2,0 %** (top 10) : structure réelle et **faible**.

Et les profils de normes de colonnes ne s'accordent pas d'un bout à l'autre du modèle :

| paire | r |
|---|---:|
| couches 15 vs 31 | +0,900 |
| couches 31 vs 47 | +0,972 |
| couches 23 vs 39 | +0,961 |
| couche 0 vs 31 | +0,411 |
| couche 47 vs 63 | +0,394 |
| **couche 31 vs tête** | **+0,009** |
| **couche 15 vs tête** | **−0,094** |

Les couches intermédiaires **partagent** leur notion de dimension importante (r ≥ 0,90) ; la **tête de sortie a la
sienne** (non corrélée). Il n'y a donc pas un espace d'indices unique : il y en a **un par étage**, au mieux.

### 2.5 La rotation efface le profil

| | CV des normes de colonnes | max / médiane |
|---|---:|---:|
| primal (bf16) | **0,1175** | **4,80** |
| ternaire (base tournée) | 0,0215 | 1,12 |

La Hadamard du format ternaire a **aplati les canaux massifs** (facteur 5,5 en CV) : c'est son rôle — supprimer les
valeurs aberrantes pour rendre la ternarisation uniforme — et c'est pourquoi le fichier livré ne porte plus cette
structure.

### 2.7 Les deux axes, couche par couche : la structure est précoce, efférente et dans la valeur

Même exercice dans les deux sens — liste **afférente** (par neurone de sortie, ses entrées triées) et liste
**efférente** (par dimension d'entrée, les sorties qu'elle alimente) — sur quatre matrices :

| matrice | axe | hubs | CV des fréquences | présence max | Jaccard | nul |
|---|---|---:|---:|---:|---:|---:|
| `attn_qkv` couche 0 (10 240 × 5 120) | afférent | 0 | 0,29 | 3,9 % | 0,0051 | 0,0101 |
| | **efférent** | **40** | **4,46** | **52,0 %** | **0,0587** | **0,0050** |
| `attn_qkv` couche 32 (10 240 × 5 120) | afférent | 0 | 0,47 | 4,8 % | 0,0058 | 0,0101 |
| | efférent | 0 | 0,77 | 7,0 % | 0,0037 | 0,0050 |
| `q_proj` couche 3 (12 288 × 5 120) | afférent | 1 | 0,72 | 15,6 % | 0,0082 | 0,0101 |
| | efférent | 0 | 1,47 | 13,5 % | 0,0064 | 0,0042 |
| `up_proj` couche 31 (17 408 × 5 120) | afférent | 0 | 0,41 | 4,9 % | 0,0061 | 0,0101 |
| | efférent | 0 | 0,77 | 3,8 % | 0,0022 | 0,0029 |

Un seul axe est franchement structuré : **l'efférent de la couche 0**, avec 12× le nul. Et sa géométrie est précise :

- les **40 hubs sont tous dans la plage `v`** (indices ≥ 4 096, soit les 48 têtes de valeur) — **aucun** dans `q` ni
  dans `k` ;
- ils couvrent **36 des 48 têtes v** ; par tête, un neurone de sortie est alimenté par **31,9 %** des 5 120
  dimensions d'entrée (médiane ; max 52,0 %) ;
- les autres matrices n'ont **aucun hub** et leur Jaccard est au niveau du nul, voire en dessous.

Le groupement par blocs d'entrée, lui, ne résiste pas au contrôle : avec un échantillonnage propre, les blocs de 128
contigus donnent un rapport **1,02** (et des blocs **aléatoires** 1,09) — le 0,0932/0,0577 de la première passe était
un artefact d'échantillon.

**Lecture** : la structure n'est ni au milieu, ni dans le FFN, ni bilatérale. Elle est **précoce** (couche 0, la plus
proche des jetons), **efférente** (ce sont des sorties qui sont massivement lues, pas des entrées) et **dans la voie
de la valeur**. Pour Drave, cela veut dire un régime par matrice : à la couche 0, 40 destinations « hub » à lire
densément (une par tête v), le reste en queue ; ailleurs, pas de hub à traiter.

### 2.8 Ce que vaut vraiment un ordre « signifiant » : le plancher d'entropie

Le coût d'une liste de positions se mesure proprement par l'**entropie des écarts** (codage optimal), et non par
`Σ log₂(écart)` — cette dernière formule sous-estime le code et m'a d'abord fait croire à un gain de 12-14 %.

`up_proj` couche 31, 2 000 lignes échantillonnées, coût par ligne de 5 120 poids (en bits) :

| densité du masque | bitmap | plancher `N·H(p)` | listes, ordre naturel | listes, **ordre par norme** | listes, ordre aléatoire |
|---|---:|---:|---:|---:|---:|
| 1 % | 5 120 | 414 | 422 | **414** | 422 |
| 5 % | 5 120 | 1 466 | 1 477 | **1 462** | 1 477 |
| 10 % | 5 120 | 2 401 | 2 412 | **2 397** | 2 412 |
| 25 % | 5 120 | 4 154 | 4 165 | **4 154** | 4 165 |
| 40 % | 5 120 | 4 971 | 4 983 | **4 975** | 4 983 |
| 60 % | 5 120 | 4 971 | 4 983 | **4 978** | 4 983 |

Le codage par écarts est **au plancher d'entropie à 0,3 % près** à toutes les densités, et l'ordre par norme de
colonne (les canaux massifs d'abord) est celui qui l'atteint : le gain de l'ordre est de **−0,1 à −1,9 %**.

Même résultat sur les listes **efférentes** de la tête (51 jetons parmi 248 320, ordre des jetons déduit de leurs trois
afférences dominantes) : **688** bits en ordre naturel, **694** au hasard, **677** en ordre sémantique — **−2,4 %**,
pour un plancher de masque à 698 bits (le code passe sous le plancher binomial parce que la structure des hubs rend le
masque non i.i.d.).

**Conclusion** : donner du sens aux adresses (hubs d'abord, jetons triés par leur empreinte) fait gagner **0 à 2,5 %**
sur l'encodage des listes, parce que ces listes sont **déjà à leur plancher**. Le levier n'est pas l'ordre, c'est le
**choix de représentation** : à 40 % de densité, le masque à écarts (4 975 bits) + les signes (2 048) + les échelles
(640) coûtent **7 663 bits** contre **8 756** pour le ternaire dense — **−12,5 % à erreur de reconstruction égale**
(0,4622 contre 0,4585 mesurés plus haut).

## 3. Le dispositif

- **Modèle de base** : `Qwen/Qwen3.8-27B` bf16, `lm_head` (248 320 × 5 120, 2,5 Go) et `mlp.up_proj` des couches 0,
  15, 23, 31, 39, 47, 63, lus par **plages HTTP** (en-tête safetensors + `data_offsets`).
- **Fichier ternaire** : `Ternary-Bonsai-2-27B-Q2_0.gguf`, `output.weight` en base tournée, pour la comparaison des
  profils de colonnes.
- **Jetons** : `tokenizer.ggml.tokens` du GGUF (248 320, même ordre que les lignes de `lm_head`).
- **Mesures** : listes top-51 / top-256 triées par |w| ; Jaccard de listes (postings par dimension) ; présence par
  dimension ; spectre de la corrélation des colonnes (50 000 neurones) ; profils de normes de colonnes.
- **Machine** : CPU. Le GPU est libre et n'était pas utile ici (tris et matrices creuses, pas de produit dense).
- Données brutes : [`indices-semantiques-27b.json`](indices-semantiques-27b.json).

## 4. Contrôles négatifs

1. **Jetons au hasard** — `'aturen'` ramène `ATURE 0,17 · ERSION 0,17 · μία 0,17 · ว่า 0,16` et `'stara'` ramène
   `tricité · tivité · técn · 機翻訳` : des **affixes** et des fragments, sans famille sémantique. La cohérence des
   sondes n'est donc pas un artefact du tokenizer.
2. **Bord de Marchenko-Pastur** — 4,00 : les 15 valeurs propres au-dessus sont significatives, le reste est du bruit ;
   le spectre n'est pas lu « à l'œil ».
3. **Nul de Jaccard** — 0,0101 pour un tirage uniforme de 51 dimensions sur 5 120 : le 0,031 mesuré est un excès réel,
   dû aux hubs.
4. **Rotation** — la comparaison primal/tourné isole l'effet du format : CV 0,1175 → 0,0215.

## 5. Ce qui pourrait le rendre faux

- **La cohérence sémantique est faible** (12 % de traductions, 4,9 % de morphologie) et dépend des concepts : un
  dictionnaire plus large pourrait déplacer les chiffres ; les six sondes du § 2.1 sont un biais de sélection.
- **L'ordre des jetons** du GGUF est supposé identique à celui des lignes de `lm_head` ; les voisins sémantiques le
  confirment, mais ce n'est pas une preuve indépendante.
- **Révision du modèle de base** inconnue (fichier ternaire du 04/11, dépôt du 07/11).
- **Le spectre** est calculé sur 50 000 neurones sur 248 320.
- **Le top-51** est un choix : un autre k déplacerait les Jaccard sans changer la conclusion sur les hubs.

## 6. Verdict

**Les indices peuvent recevoir du sens — mais ce sens est faible, et ce n'est pas une structure de compaction.** La liste afférente est
une empreinte sémantique (traductions, morphologie) qui organise la **lecture** et l'**observabilité** : on peut
indexer, retrouver et regrouper les neurones par leur empreinte. Elle ne donne ni communautés disjointes, ni fenêtres
d'origines partagées, ni espace d'indices global — la tête de sortie a ses propres canaux, non corrélés à ceux du
corps.

Pour Drave, cela sépare deux usages qui étaient confondus :

1. **l'index sémantique** (l'empreinte de 51 afférences) est un **outil de lecture** : il rend le modèle navigable,
   il ne réduit pas les octets ; et la seule structure franche trouvée est l'**efférent de la couche 0** (40 hubs
   dans la voie `v`), pas les listes afférentes ;
2. **la compaction** (format, fenêtres, listes) reste bornée par la droite 45° et le seuil ternaire — c'est là que se
   trouve le gain d'octets, et il est ailleurs.

## 7. Prochaine action

Deux mesures, dans l'ordre :

1. **Métrique sémantique quantitative** : 100 sondes avec vérité terrain (traductions et familles morphologiques),
   mesurer le rappel@10 des voisins de liste contre le contrôle au hasard — pour substituer un chiffre au jugement
   à l'œil.
2. **Quantification à colonnes normalisées** (le profil de colonnes replié dans l'activation, 5 120 multiplications
   par jeton) contre la quantification libre, à erreur de reconstruction puis à **PPL** (référence 4,7165 ± 0,177),
   avec l'écrivain GGUF et le contrôle « même seuil que le fichier ».
