# N5-contenu — la mémoire d'un jeton se perd plus vite que celle d'un scalaire

> **Ligne de roadmap** : **N5** (campagne cerveau) → **R2.1** · **Date** : 2026-12-04
> **Verdict** : le **contenu** (un jeton parmi 16) se lit à **0,725** à un pas (hasard **0,0625**),
> mais tombe à **0,156** à deux pas et à **0,075** (le hasard) à quatre : il se perd **beaucoup plus
> vite** que le **scalaire**, dont r restait à 0,593 à k=2 (r² 0,35). Normalisé au-dessus du hasard,
> le contenu vaut **0,71 / 0,10 / 0,01** contre **0,79 / 0,35 / 0,02** pour le scalaire. Le **LoRA**
> double la part au-dessus du hasard à k=2 (0,10 → 0,26) sans tenir à k=4. Le **tampon** (le jeton de
> t−k ajouté à l'entrée) remonte à **0,392** — il aide, mais il ne restaure pas le contenu, là où il
> restaurait le scalaire à **0,945** : **un identifiant de 16 classes ne se copie pas comme une
> amplitude.**
> **Dispositif** : Qwen2.5-0.5B-Instruct (fp32) ; à chaque pas, l'entrée est l'embarquement d'un jeton
> tiré uniformément parmi **16** (ids 1000–1015, pas de jeton de base) ; **1 024** pas ; sonde
> **linéaire** (moindres carrés vers les 16 indicatrices) ajustée sur la première moitié, mesurée sur
> la seconde, **exactitude top-1** ; **3 graines** ; test **apparié** ; **10 tirages** du nul du banc
> (étiquettes mélangées à l'ajustement et à la mesure).
> **Contrôles** : nul du banc (0,0617 ± 0,0043, le hasard), tampon k=2 (positif), et le rappel du
> scalaire ([`rapport-memoire-horizon.md`](rapport-memoire-horizon.md)).
> **JSON** : [`memoire-contenu.json`](memoire-contenu.json) et les bruts
> [`memoire-contenu/`](memoire-contenu/) · **Outil** : [`../tools/memoire_contenu.py`](../tools/memoire_contenu.py).
> **Ce qui pourrait le rendre faux** : voir § 5 — les 16 jetons sont arbitraires (pas des mots
> porteurs de sens), la sonde est linéaire, un seul modèle.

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

## 4. Lecture

**Le contenu se perd vite.** À k=1, le jeton est lu à **0,725** — loin du hasard. À k=2, il tombe à
**0,156** (10 % au-dessus du hasard) ; à k=4, il est au hasard (**0,075**). L'écho d'un identifiant
ne survit pas deux pas.

**Le tampon aide, mais ne restaure pas.** Avec le jeton de t−2 ajouté à l'entrée, la lecture remonte à
**0,392** (35 % au-dessus du hasard) — mieux que 0,156, mais loin du **0,945** du scalaire. Un
identifiant de 16 classes **ne se copie pas** comme une amplitude : l'état additionne les
embarquements, et le classifieur doit séparer le jeton d'il y a deux pas de celui du présent.

**Le LoRA prolonge un peu.** Il porte k=1 à **0,904**, k=2 à **0,306** (le double de la part au-dessus
du hasard), et ne fait rien à k=4 (0,092). C'est le même geste que sur le scalaire : il rachète une
partie d'un pas, pas l'horizon.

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
3. **Un seul modèle** (0,5 B, 24 couches) : le 3B ou le 7B déplacerait la courbe.
4. **Le tampon additionne l'embarquement** (pas de canal dédié) : c'est un choix ; un canal séparé
   rendrait la lecture plus facile, et le 0,392 est un **plancher** du tampon.
5. **16 classes, pas 16 000** : un vocabulaire réel rend le problème plus dur, pas plus facile.

## 6. Limites

- Un modèle, une taille, un canal, une longueur (1 024), un tirage uniforme.
- Aucune mesure de **sortie** : la mémoire est mesurée comme une lecture, pas comme un comportement.
- La comparaison avec le scalaire est **inter-métrique** (exactitude normalisée contre r²) : elle donne
  un ordre de grandeur, pas une égalité.

## 7. Suite

1. **Les mots réels** : remplacer les 16 ids par 16 mots porteurs de sens, et mesurer la même courbe.
2. **Le canal dédié** : un tampon sur des canaux propres (pas une addition), pour séparer le plancher
   du tampon de son plafond.
3. **Le filtre** : un store d'entités qui retire les concurrents, mesuré sur les quasi-appariements
   de R2.1 — le vrai levier.
4. **Le 3B** : la même courbe, à gain calibré, pour voir si le contenu tient plus loin.
