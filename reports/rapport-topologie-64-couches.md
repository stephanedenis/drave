# Topologie de connectivité des 64 couches — la structure se concentre à la fin

> **En une ligne** : la concentration de la co-occurrence des connexions fortes (λ₁ projeté) **croît avec la
> profondeur** (r = **+0,52**) et culmine aux couches **55-63** — la couche **63** est à **272,7** contre **125,5** au
> minimum (couche 11). Les **hubs n'apparaissent que dans le dernier tiers** (9 à la couche 63, 12 à la 57), et les
> projections d'attention sont plus structurées que celles du GDN (**150,5** contre **141,1**). Le FFN, lui, est
> uniformément plat : c'est le **contrôle interne** de toute la campagne.

Ligne de roadmap : **A6** (élagage) — première pièce statique du chantier.

## 1. La question

Étudier les modèles **profonds** en premier, et caractériser la **topologie de connectivité de chaque couche** :
quelles entrées alimentent quelles sorties, avec quelle concentration, et comment cela évolue avec la profondeur —
pour en déduire des représentations dérivées optimisables pour Drave.

## 2. Le dispositif

- **Modèle** : `Qwen/Qwen3.8-27B` **bf16 non quantifié**, lu par **plages HTTP** (4 096 lignes par matrice, 42 Mo par
  matrice au lieu de 55,6 Go) — aucune exécution.
- **Couverture** : **64 couches × 3 matrices** (la projection locale, le FFN `up_proj`, la projection de sortie), soit
  **192 matrices** ; la couche de sortie `lm_head` traitée à part.
- **Mesures par matrice** : les 51 afférences fortes de chaque sortie (top-51 par |w|), puis
  (a) l'**entropie** et le **Gini** de la fréquence des dimensions d'entrée, (b) le nombre de **hubs** (> 15 % des
  sorties), (c) la **présence maximale**, (d) le **CV des normes de colonnes**, (e) le **spectre projeté** de la
  co-occurrence (128 dimensions, 6 valeurs propres).
- **Contrôle interne** : le FFN `up_proj` de chaque couche, dont la topologie doit rester plate si l'instrument est sain.
- **Machine** : CPU, 16 processus pour le fichier ternaire. Données : [agrégé](topologie-64-couches-agrege.json),
  [brut bf16](topologie-64-couches-bf16.json), [brut ternaire](topologie-64-couches-ternaire.json).

## 3. Ce qui est mesuré

### 3.1 Un gradient de profondeur

| tranche de couches | λ₁ moyen | hubs | présence max | CV des colonnes |
|---|---:|---:|---:|---:|
| 0-15 | 133,3 | 0 | 4,7 % | 0,049 |
| 16-31 | 136,0 | 0 | 5,6 % | 0,059 |
| 32-47 | 140,3 | 0,1 | 8,2 % | 0,070 |
| 48-63 | 157,7 | 1,0 | 11,4 % | 0,080 |

Les dix couches les plus structurées : **63** (272,7), **57** (226,1), **62** (210,1), **60** (172,7), **59** (166,7),
**55** (164,6), **49** (157,1), **7** (150,7), **32** (150,3), **40** (149,8).
Les dix moins structurées : 11, 13, 53, 3, 18, 4, 22, 19, 17, 2 — toutes sous 131.

**Attention contre GDN** : λ₁ moyen **150,5** contre **141,1** ; et les outliers forts de la fin sont surtout des
couches d'attention (55, 59, 63), avec deux GDN notables (57, 62).

### 3.2 Par type de matrice

| matrice | n | λ₁ moyen | λ₁ max |
|---|---:|---:|---:|
| `mlp.up_proj` (FFN) | 64 | **126,4** | 134,2 |
| `linear_attn.out_proj` | 48 | 137,7 | 357,8 |
| `linear_attn.in_proj_qkv` | 48 | 159,3 | 263,2 |
| `self_attn.o_proj` | 16 | 161,9 | 429,0 |
| `self_attn.q_proj` | 16 | 162,8 | 264,9 |

Le FFN est **invariablement le plus plat** (126,4 ± 4) : c'est le contrôle interne, et il tient. Toute la structure
est dans les projections, et surtout dans les **sorties** d'attention (`o_proj`, max 429 à la couche 63).

### 3.3 Les hubs n'existent qu'à la fin

Aucun hub avant la couche 15. Puis : 2 à la couche 15, 1 à la 47, 2 à la 55, **12 à la 57**, 6 à la 59, 9 à la 63 ;
présence maximale jusqu'à **25,8 %** (couche 63, `q_proj`).

### 3.4 Et le format ternaire détruit cette topologie

Mêmes mesures sur le fichier `Ternary-Bonsai-2-27B` (240 tenseurs, 16 processus) :

| | bf16 | ternaire |
|---|---:|---:|
| λ₁ moyen | 143,4 | 204,2 |
| étendue | 115 → 429 | 169 → 438 |
| corrélation entre les deux | **+0,42** | |
| hubs (couche 63) | 9 | **0** |
| hubs (couche 57) | 12 | **0** |

La structure forte des dernières couches est **partiellement** conservée (couche 63 `o_proj` : 429 → 438) et
**partiellement détruite** (couche 57 `out_proj` : 357,8 → 224,5 ; couche 63 `q_proj` : 264,9 → 197,9) ; les hubs
disparaissent **partout**. La valeur plus haute du ternaire est en partie un **artefact d'échelle** (les échelles de
groupe g128 favorisent certaines positions), à ne pas lire comme « plus de structure ».

### 3.5 Modularité : statistiquement réelle, pratiquement faible

Sur les 12 couches les plus structurées, co-occurrence **exacte** (top-51, 5120²) et partition des dimensions par
k-moyennes dans la projection (k = 32), contre 120 partitions aléatoires de mêmes tailles :

| matrice | Q | nul | z |
|---|---:|---:|---:|
| L60 `in_proj_qkv` | **+0,0387** | −0,0004 | +326 |
| L62 `out_proj` | +0,0380 | −0,0003 | +196 |
| L63 `q_proj` | +0,0348 | −0,0005 | +260 |
| L40 `in_proj_qkv` | +0,0349 | −0,0003 | +324 |
| L43 `o_proj` | +0,0331 | −0,0003 | +410 |
| L57 `in_proj_qkv` | +0,0312 | −0,0003 | +299 |
| L59 `q_proj` | +0,0266 | −0,0004 | +235 |
| **`mlp.up_proj` (les 12 couches)** | **+0,0046 à +0,0122** | −0,0002 | +58 à +163 |

**Lecture** : la structure communautaire existe — z de 58 à 410, sans ambiguïté statistique — mais son **amplitude
reste faible** : Q ≤ **0,04**, là où une communauté franche se lit au-delà de 0,3. C'est cohérent avec tout le
chantier : un support quasi uniforme ne laisse que des écarts de second ordre. Le FFN, encore une fois, est le plus
bas (0,005) et sert de contrôle.

*(L'assortativité des degrés a été calculée mais sa normalisation est fausse pour des arêtes pondérées : elle n'est pas
reportée.)*

## 4. Contrôles négatifs

1. **Le FFN** : 126,4 ± 4 sur les 64 couches, sans hub ni présence au-delà de 8,6 % — l'instrument ne fabrique pas de
   structure là où il n'y en a pas.
2. **La profondeur** : le gradient (r = +0,52) n'est pas une tendance imposée par le protocole — les couches 11, 13,
   53 restent basses alors qu'elles sont tardives, et la couche 7 est haute alors qu'elle est précoce.
3. **Le ternaire** : la comparaison isolée bf16/ternaire montre que la structure des hubs n'est pas une propriété
   générique du modèle mais bien une propriété **du format d'origine**.

## 5. Ce qui pourrait le rendre faux

- **Le spectre projeté** est un proxy : 128 dimensions tirées au hasard, 6 valeurs propres ; une structure à plus
  faible énergie pourrait échapper.
- **L'échantillon** est de 4 096 lignes par matrice sur 5 120 à 17 408 : les hubs rares (présence < 2 %) sont mal
  estimés.
- **Le ternaire** mêle la structure des poids et celle des échelles : sa λ₁ n'est pas comparable directement.
- **Un seul modèle** (64 couches, un seul entraînement) : le gradient de profondeur est une observation, pas une loi.
- **Les mesures sont statiques** : aucune exécution, donc aucune PPL ; la fidélité des dérivés ne sera validée que
  plus tard.

## 6. Ce que ça donne pour les dérivés

1. **Les couches 55-63 et les projections d'attention** concentrent la topologie : c'est là qu'un élagage
   **topologique** (hubs préservés, communautés conservées) a une chance de battre la magnitude, et c'est là que le
   format Drave doit **préserver** la structure au lieu de la blanchir.
2. **Le FFN est plat** : la magnitude y suffit, et un traitement uniforme sur les 64 couches serait du gaspillage de
   complexité.
3. **La destruction par le ternaire est mesurée** : une quantification Drave qui garde les hubs et les profils de
   colonnes est justifiée par un chiffre, pas par une intuition.
4. **Les communautés existent mais sont faibles** (Q ≤ 0,04) : un élagage « par communautés » ne doit pas être vendu
   comme une découverte — il doit être comparé à la magnitude à bits égaux, et c'est la frontière de Pareto qui
   tranchera.

## 5. La campagne de dérivés : la Pareto départage les familles

12 couches structurées × 3 matrices, 5 familles × 3 densités, en statique : énergie retenue, erreur de reconstruction
après quantification ternaire du jeu gardé, **coût en bits** (masque à écarts dans l'ordre par norme + signes +
échelles), sur les quatre mesures déjà définies. Données : [derives-27b.json](derives-27b.json).

| famille | densité | énergie retenue | erreur | bits / ligne |
|---|---:|---:|---:|---:|
| magnitude | 20 % | 0,664 | **0,6147** | 5 714 |
| magnitude | 40 % | 0,878 | **0,4698** | 8 172 |
| magnitude | 60 % | 0,967 | **0,4510** | 9 269 |
| structuré (blocs 128) | 40 % | 0,462 | 0,7988 | 7 747 |
| **hubs** (colonnes entières) | 60 % | 0,653 | 0,7168 | **3 972** |
| **conscient du coût** (fenêtres de 8) | 60 % | 0,793 | **0,6314** | **5 113** |
| aléatoire (contrôle) | 40 % | 0,400 | 0,8461 | 8 181 |

**La frontière de Pareto** (bits croissants → erreur) :

| dérivé | bits | erreur |
|---|---:|---:|
| `hubs_20` | 1 784 | 0,9112 |
| `cout_20` | 2 638 | 0,8566 |
| `hubs_40` | 2 879 | 0,8215 |
| `hubs_60` | 3 972 | 0,7168 |
| `cout_60` | 5 113 | 0,6314 |
| `mag_20` | 5 714 | 0,6147 |
| `mag_40` | 8 172 | 0,4698 |
| `mag_60` | 9 269 | 0,4510 |

**Trois lectures :**

1. **Aux budgets serrés, les familles structurées gagnent** : à erreur ≈ 0,72, `hubs_60` coûte **3 972 bits** là où la
   magnitude en demande ≈ 5 700 (et `struct_60` 8 972). À erreur ≈ 0,63, `cout_60` coûte 5 113 contre 5 714 pour
   `mag_20`.
2. **Aux budgets larges, la magnitude est seule** : elle atteint 0,470 à 8 172 bits, et **aucune** famille
   structurée n'y arrive. Un dérivé unique ne peut donc pas servir les deux régimes.
3. **Le conscient-du-coût domine le structuré naïf partout** (2 638 contre 5 088 à 20 % ; 4 050 contre 7 747 à 40 %) :
   c'est la contribution propre du chantier — choisir les positions **regroupées** dans l'ordre par norme paie, à
   masse gardée égale.

**Le contrôle aléatoire** est le plus mauvais partout à densité égale (0,846 à 40 % pour 8 181 bits) : l'ordre des
familles n'est pas un artefact. Et le FFN, bien que moins structuré, suit le **même ordre** — les masques de colonnes
y sont simplement plus faciles à encoder, ce qui ne change pas la comparaison entre familles.

**Ce qui pourrait rendre ce classement faux** : le coût de masque est estimé par l'entropie des écarts sur 600 lignes ;
le masque des `hubs` est partagé par toutes les lignes (12 bits imputés par ligne, surcoût négligeable mais réel) ; et
l'erreur de reconstruction n'est pas la perplexité — le classement à bits égaux devra être rejoué en PPL sur les deux
ou trois dérivés retenus.

## 7. Prochaines actions

1. **Les mesures lourdes sur les 12 couches structurées** : modularité et communautés de la co-occurrence (partition
   par k-moyennes dans la projection, modularité exacte sur la matrice creuse) — 16 processus, quelques minutes.
2. **Les dérivés** : pour ces 12 couches, cinq familles d'élagage × trois densités, avec les quatre mesures statiques
   (énergie retenue, erreur de reconstruction, coût en bits, fidélité des hubs) et la frontière de Pareto.
3. **Le contrôle de coût** : à bits égaux, comparer magnitude et topologique — c'est la seule comparaison qui dise si
   « donner du sens aux adresses » vaut quelque chose pour l'élagage.
