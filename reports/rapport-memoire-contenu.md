# N5-contenu — la mémoire d'un jeton : fragile à 0,5B, portée par la taille à 3B

> **Ligne de roadmap** : **N5** (campagne cerveau) → **R2.1** · **Date** : 2026-12-04
> **Verdict** : le **contenu** (un jeton parmi 16) se lit à **0,725** à un pas (hasard **0,0625**),
> mais tombe à **0,156** à deux pas et à **0,075** (le hasard) à quatre : il se perd **beaucoup plus
> vite** que le **scalaire**, dont r restait à 0,593 à k=2 (r² 0,35). Normalisé au-dessus du hasard,
> le contenu vaut **0,71 / 0,10 / 0,01** contre **0,79 / 0,35 / 0,02** pour le scalaire. Le **LoRA**
> double la part au-dessus du hasard à k=2 (0,10 → 0,26) sans tenir à k=4. Le **tampon** (le jeton de
> t−k ajouté à l'entrée) remonte à **0,392** — il aide, mais il ne restaure pas le contenu, là où il
> restaurait le scalaire à **0,945** : **un identifiant de 16 classes ne se copie pas comme une
> amplitude.** Mais **la taille porte le contenu** : sur un **3B**, le même banc lit **0,977** (k=1) et
> **0,281** (k=2), contre **0,725** et **0,156** pour le 0,5B — la représentation plus riche porte
> l'identifiant plus loin, là où le scalaire, lui, était limité par le **gain** (N5-k-scala).
> **Dispositif** : Qwen2.5-0.5B-Instruct (fp32) ; à chaque pas, l'entrée est l'embarquement d'un jeton
> tiré uniformément parmi **16** (ids 1000–1015, pas de jeton de base) ; **1 024** pas ; sonde
> **linéaire** (moindres carrés vers les 16 indicatrices) ajustée sur la première moitié, mesurée sur
> la seconde, **exactitude top-1** ; **3 graines** ; test **apparié** ; **10 tirages** du nul du banc
> (étiquettes mélangées à l'ajustement et à la mesure).
> **Contrôles** : nul du banc (0,0617 ± 0,0043, le hasard), tampon k=2 (positif), et le rappel du
> scalaire ([`rapport-memoire-horizon.md`](rapport-memoire-horizon.md)).
> **JSON** : [`memoire-contenu.json`](memoire-contenu.json) et les bruts
> [`memoire-contenu/`](memoire-contenu/) · **3B** : [`memoire-contenu-3b.json`](memoire-contenu-3b.json) et
> [`memoire-contenu-3b/`](memoire-contenu-3b/) · **Mots réels** : [`memoire-contenu-mots.json`](memoire-contenu-mots.json) · **Outil** : [`../tools/memoire_contenu.py`](../tools/memoire_contenu.py).
> **Ce qui pourrait le rendre faux** : voir § 5 — les 16 jetons sont arbitraires (pas des mots
> porteurs de sens), la sonde est linéaire, deux modèles (0,5B, 3B).

## 1. La question

La fiche N5-k a mesuré la mémoire d'un **scalaire** injecté sur un canal : r **0,891** (k=1), **0,593**
(k=2), **0,125** (k=4), **0,084** (k=8), et le tampon lit k=8 à **r 0,945**. Mais R2.1 ne demande pas
de retenir une **amplitude** : il demande de retenir une **entité** — un contenu, un identifiant.

Un scalaire est unidimensionnel : il peut fuiter par n'importe quelle direction de l'état. Un contenu
est **16-dimensionnel** : il demande un code plus précis, et l'état doit le séparer du reste. La même
courbe, sur un contenu, est donc la vraie question de la mémoire de travail.

## 2. Le dispositif

À chaque pas, l'entrée est l'embarquement d'un **jeton tiré uniformément parmi 16** (ids 1000–1015,
sans jeton de base). On lit l'état caché `h[t]` (896 dimensions) et on ajuste un **classifieur
linéaire** (moindres carrés vers les 16 indicatrices) sur la **première moitié** de la séquence,
mesuré sur la **seconde** : **exactitude top-1**, hasard **1/16 = 6,25 %**.

Trois bras :

- **gelé** : la sonde seule ;
- **entraîné** : LoRA (rang 8, 6 époques, 4 séquences, 24 couches) + classifieur appris ensemble ;
- **tampon** : le jeton d'il y a k pas est **ajouté à l'entrée** du pas courant (contrôle positif) ;
- et le **nul du banc** : classifieur ajusté sur des étiquettes mélangées, mesuré sur des étiquettes
  mélangées — le taux du hasard avec le même sur-ajustement.

## 3. Résultats

| k | n | gelé | entraîné | tampon (gelé) | nul |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | **0,725 ± 0,051** | **0,904 ± 0,049** | — | 0,062 ± 0,004 |
| 2 | 3 | **0,156 ± 0,015** | **0,306 ± 0,120** | **0,392 ± 0,034** | 0,062 |
| 4 | 3 | 0,075 ± 0,012 | 0,092 ± 0,013 | — | 0,062 |

*Exactitude top-1 sur 16 classes ; hasard 0,0625 ; moyenne ± écart-type de 3 graines ; le nul est
mesuré par 10 tirages d'étiquettes mélangées.*

**Normalisé au-dessus du hasard** (0,725 → 0,71 ; 0,156 → 0,10 ; 0,075 → 0,01), contre le scalaire
(r² : 0,79 / 0,35 / 0,02) : à k=2, le contenu est **3,5 fois plus faible** que le scalaire.

### 3 bis. Le 3B : la taille porte le contenu (ajouté le 04/12)

Le même banc sur **Qwen2.5-3B-Instruct** (bf16 ; l'injection est l'**embarquement du jeton**, donc à
l'échelle du modèle, sans gain à choisir — le contrôle de **gain** de N5-k-scala ne s'applique pas
ici ; la **précision**, elle, diffère (fp32 / bf16) et n'est pas contrôlée), 3 graines :

| k | 0,5B (fp32) | 3B (bf16) | au-dessus du hasard (0,5B / 3B) |
|---:|---:|---:|---:|
| 1 | 0,725 | **0,977** | 0,71 / 0,98 |
| 2 | 0,156 | **0,281** | 0,10 / 0,23 |
| tampon k=2 | 0,392 | **0,510** | 0,35 / 0,48 |

**Lecture.** Le 3B lit le contenu **beaucoup mieux** : +0,25 à k=1, +0,13 à k=2, +0,12 avec le tampon.
Normalisé au-dessus du hasard, le contenu à k=2 passe de **0,10** à **0,23** — **2,3×**. C'est une
différence de **représentation** : la taille ne portait pas le **scalaire** (N5-k-scala : la parité
revenait à gain calibré), elle porte le **contenu**. Un identifiant de 16 classes trouve dans l'état
d'un 3B un code plus riche que dans celui d'un 0,5B.

**Le LoRA, au 3B, ne prolonge pas** : il baisse le gelé (0,962 / 0,227 contre 0,977 / 0,281) et
n'améliore que le tampon (0,620 contre 0,510). Le gain d'entraînement observé sur le 0,5B (k=2 :
0,306 contre 0,156) n'est pas reproduit sur le 3B : à cette taille, la lecture gelée est déjà au
plafond du banc.

**Ce que cela change pour la lecture.** La mémoire d'une **entité** n'est pas hors de portée par
principe : elle est hors de portée à 0,5B, et le 3B la lit deux fois mieux à deux pas. Le levier de
R2.1 (le filtre d'entités) reste le bon — un modèle plus grand rend seulement le filtre plus facile.

### 3 ter. Des mots réels (ajouté le 04/12)

Le même banc avec **16 mots réels** (chat, chien, maison, arbre, voiture, livre, table, chaise,
fleur, rivière, montagne, soleil, lune, étoile, nuage, pluie) au lieu d'ids arbitraires :

| k | 16 ids | 16 mots réels | entraîné (ids / mots) |
|---:|---:|---:|---:|
| 1 | 0,725 | **0,818** | 0,904 / 0,812 |
| 2 | 0,156 | **0,193** | 0,306 / **0,425** |

**Lecture.** Les mots réels sont **plus lisibles** : +0,09 à k=1, +0,04 à k=2 ; et l'entraînement
lit k=2 à **0,425** contre 0,306. La **structure sémantique** des embarquements aide — les 16 ids
arbitraires étaient une **borne basse**. Un vocabulaire réel rend le contenu plus traçable, pas
moins : la « mémoire d'un jeton » dépend de la **représentation** du jeton.

## 4. Lecture

**Le contenu se perd vite.** À k=1, le jeton est lu à **0,725** — loin du hasard. À k=2, il tombe à
**0,156** (10 % au-dessus du hasard) ; à k=4, il est au hasard (**0,075**). L'écho d'un identifiant
ne survit pas deux pas.

**Le tampon aide, mais ne restaure pas.** Avec le jeton de t−2 ajouté à l'entrée, la lecture remonte à
**0,392** (35 % au-dessus du hasard) — mieux que 0,156, mais loin du **0,945** du scalaire. Un
identifiant de 16 classes **ne se copie pas** comme une amplitude : l'état additionne les
embarquements, et le classifieur doit séparer le jeton d'il y a deux pas de celui du présent.

**Le LoRA prolonge un peu — au 0,5B.** Il porte k=1 à **0,904**, k=2 à **0,306** (le double de la
part au-dessus du hasard), et ne fait rien à k=4 (0,092). Au 3B, il ne prolonge pas (0,962 / 0,227
contre 0,977 / 0,281 gelé). C'est le même geste que sur le scalaire : il rachète une partie d'un pas,
pas l'horizon — et seulement quand la lecture gelée n'est pas déjà au plafond.

**Ce que cela dit pour R2.1.** Retenir **qui** est plus dur que retenir **combien**. C'est pourquoi le
levier du lecteur n'est pas un tampon plus grand, mais un **filtre** : la fiche R2.1 montre que le
gist gagne en retirant les entités concurrentes ([`rapport-r21-gist.md`](rapport-r21-gist.md)) — il
n'a pas à porter 16 identifiants, il n'en garde qu'un.

## 5. Ce qui pourrait le rendre faux

1. **Les 16 jetons sont arbitraires** (ids 1000–1015) : leurs embarquements ont des corrélations
   propres, et le classifieur peut exploiter la géométrie plutôt que l'identité. Un jeu de mots réels,
   ou des jetons orthogonaux par construction, changerait les chiffres.
2. **La sonde est linéaire** : un code non linéaire (produit, porte) serait invisible ; le contenu
   pourrait être là sans être linéairement séparable.
3. **Deux modèles** (0,5 B, 3 B) : le 7B n'est pas testé ; il déplacerait peut-être la courbe.
4. **Le tampon additionne l'embarquement** (pas de canal dédié) : c'est un choix ; un canal séparé
   rendrait la lecture plus facile, et le 0,392 est un **plancher** du tampon.
5. **16 classes, pas 16 000** : un vocabulaire réel rend le problème **plus facile** (0,818 / 0,193 contre 0,725 / 0,156) ; un vocabulaire de 16 000 le rendrait plus dur.

## 6. Limites

- Un modèle, une taille, un canal, une longueur (1 024), un tirage uniforme.
- Aucune mesure de **sortie** : la mémoire est mesurée comme une lecture, pas comme un comportement.
- La comparaison avec le scalaire est **inter-métrique** (exactitude normalisée contre r²) : elle donne
  un ordre de grandeur, pas une égalité.

## 7. Suite

1. **Le 7B** : la même courbe, sur un modèle plus grand, pour voir si le contenu continue de croître.
2. **Le canal dédié** : un tampon sur des canaux propres (pas une addition), pour séparer le plancher
   du tampon de son plafond.
3. **Le filtre** : un store d'entités qui retire les concurrents, mesuré sur les quasi-appariements
   de R2.1 — le vrai levier.
4. **Le canal dédié** : un tampon sur des canaux propres (pas une addition d'embarquements), pour séparer le plancher du plafond.
