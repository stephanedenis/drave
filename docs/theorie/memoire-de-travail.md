# Écho, structure, filtre — trois régimes de la mémoire de travail

> **En une ligne.** Un modèle ne « retient » pas : il **laisse passer** un écho de un ou deux pas, il
> **lit** une structure quand on la lui donne (le tampon : k=8 à r 0,945), et il **échoue** quand des
> entités concurrentes sont séparées par du texte — un **filtre classique** répare ce dernier point
> (83–93 % à 118 jetons). Confondre ces trois régimes est l'erreur qui a fait lire un R² comme une
> mémoire. Les chiffres sont dans les fiches (liens en § 7) ; cette page est la **théorie**.

## 1. Les trois questions

La « mémoire » d'un modèle recouvre trois questions distinctes, et elles n'ont pas la même réponse :

| question | ce qu'on mesure | le régime |
|---|---|---|
| le modèle porte-t-il les pas **récents** ? | r ou exactitude de `v[t−k]` | **l'écho** |
| que faut-il **écrire** pour lire un passé lointain ? | la même lecture avec un tampon | **la structure** |
| pourquoi le lecteur se trompe-t-il dans un **document** ? | l'exactitude selon les entités en concurrence | **le filtre** |

## 2. L'écho — une fuite, pas une mémoire

Sur un signal injecté, la lecture **décroît** avec la distance : r **0,891** (k=1), **0,593** (k=2),
**0,125** (k=4), **0,084** (k=8) pour un **scalaire** ; pour un **contenu** (16 classes), l'exactitude
passe de **0,725** à **0,156** puis **0,075** (hasard 0,0625). Ce n'est pas une falaise : c'est une
fuite, avec un plancher de bruit autour de 0,08.

Trois faits contraignent la théorie :

1. **L'entraînement rachète un pas, pas l'horizon.** Un LoRA porte k=2 de 0,593 à **0,791** (surtout
   dans les premières couches) et ne fait rien à k=8 (0,083).
2. **La taille ne porte pas le scalaire** : la parité avec le 3B revient à **gain calibré** (0,595 à
   1,6 ; 0,663 à 2,4 contre 0,618) — l'écart gelé était le **rapport signal/embarquement**.
3. **La taille porte le contenu** : le 3B lit **0,977** (k=1) et **0,281** (k=2) contre **0,725** et
   **0,156** pour le 0,5B. Un identifiant trouve dans un état plus riche un code plus lisible.

**Le corollaire méthodologique.** Le R² d'une sonde ridge ajustée sur une cible bruitée vaut **≈ −5** (de −4,7 à −5,6 selon les
tirages) sans
que rien ne soit faux : il mesure l'**échelle** de la prédiction. C'est **r** (borné, insensible à
l'échelle) qui dit si le signal est lu. La fiche N5 avait lu le R² et conclu « le réseau n'apprend
pas » ; relue au r, la même prédiction donne R² −0,26 et **r +0,59**.

## 3. La structure — ce qu'on écrit dans l'entrée

Quand le passé est **écrit** dans l'entrée (le tampon), la lecture devient immédiate : **r 0,945** à
k=8 pour le scalaire, pour **zéro paramètre**. Le contenu, lui, remonte à **0,392** (0,5B) et
**0,510** (3B) : l'état additionne les embarquements, et le classifieur doit séparer le jeton d'il y a
deux pas de celui du présent. **La structure est le levier, l'entraînement ne l'est pas** : le LoRA
n'améliore pas le tampon (il le dégrade parfois, 0,852 contre 0,945).

**Le LoRA n'est pas le canal.** Pour le scalaire, il **dégrade** la lecture du tampon (0,852 contre
0,945) ; pour le contenu, il l'**améliore** (0,392 → 0,477 au 0,5B ; 0,510 → 0,620 au 3B). La
structure reste le levier, mais un apprentissage de **lecture** peut s'y ajouter — c'est la nuance de
N5 : le réseau apprend à *lire* une mémoire, pas à *être* une mémoire.

**Ce que cela impose.** La mémoire de travail n'est pas une capacité à entraîner : c'est un **canal**
à écrire. Un modèle plus grand ne remplace pas le canal (la taille ne porte pas le scalaire) ; le
canal ne remplace pas la sélection (§ 4).

## 4. Le filtre — la séparation des concurrents

Dans un document, le lecteur ne se trompe pas parce que le fait est **loin** : le fait loin, sans
concurrents, reste à **83,4 %**. Il se trompe parce que les **entités concurrentes** sont **séparées**
par du texte :

| contexte | jetons | correct |
|---|---:|---:|
| trois mentions **adjacentes** | 168 | **100 %** |
| le fait **seul** | 486 | **94,4 %** |
| le fait **loin**, sans quasi-appariement | 860 | **83,4 %** |
| le fait **proche**, concurrents **séparés** | 544 | **4,4 %** |
| document entier | 4 823 | **10–13 %** |

Le modèle **sait** comparer les qualificatifs quand les concurrents sont sous ses yeux (100 %) ; il
les perd quand du texte les sépare. Un **filtre classique** — garder la phrase de l'entité **exacte**,
écarter les mentions qu'un modificateur change — retrouve **30/30** la bonne phrase et rend **88,3 %**
(3B, 60 documents) et **1,000** (0,5B) à **118 jetons**, sans savoir où est le fait.

**La leçon.** La mémoire de travail utile n'est pas celle qui **stocke** plus, c'est celle qui
**sélectionne** : réduire le contexte à l'entité, pas l'agrandir. Le gist oracle et le filtre
classique font aussi bien l'un que l'autre ; le second est déployable.

## 5. Ce que les trois régimes imposent à R2.1

1. **Ne pas compter sur la mémoire du modèle** : écrire la structure (le tampon, le gist) pour ce qui
   doit être retenu — et **mesurer** ce qu'elle rend (0,51 pour le contenu, pas 1,0).
2. **Filtrer avant de générer** : un store d'entités (la phrase exacte, les qualificatifs) est le
   levier de R2.1 ; il rend 83–93 % à 118 jetons contre 10–13 % au document entier.
3. **Le modèle plus grand aide le contenu** (0,28 contre 0,16 à k=2) **et pas le scalaire** ; il ne
   dispense ni du canal ni du filtre.
4. **La citation est la preuve** — quand elle est mesurable : le gist cite sa section (90 %), le
   document entier 8–10 %, le 0,5B jamais (0 %). Les bras du filtre ne portent pas d'étiquette de
   section : leur citation n'est **pas** mesurée. Une réponse sans citation est une extraction, pas
   une lecture.

## 6. Ce qui pourrait renverser cette page

- **Un code non linéaire** : toute la lecture est linéaire ; un code par produit ou par seuil serait
  invisible et changerait l'horizon.
- **Un corpus réel** (pas des documents synthétiques) : les quasi-appariements sont construits ; un
  document naturel a d'autres formes de concurrence.
- **Une résolution d'entité apprise** : le filtre est un lexique de 22 modificateurs ; un modèle
  pourrait faire mieux, ou pire.
- **Le natif** : tout est mesuré sur Qwen ; `drave-n0` n'est pas testé.

## 7. Les fiches

- **L'écho** : [`rapport-memoire-horizon.md`](../../reports/rapport-memoire-horizon.md) (scalaire,
  5 graines, 5 couches), [`rapport-memoire-contenu.md`](../../reports/rapport-memoire-contenu.md)
  (contenu, 0,5B et 3B).
- **La structure** : les mêmes fiches, bras tampon ; [`rapport-memoire-scala.md`](../../reports/rapport-memoire-scala.md)
  (la taille et le gain).
- **Le filtre** : [`rapport-r21-gist.md`](../../reports/rapport-r21-gist.md) (les six bras, l'isolation
  des concurrents, le filtre classique).
- **Le pont** (hors mémoire) : [`rapport-sonde-atomes-3b.md`](../../reports/rapport-sonde-atomes-3b.md),
  [`rapport-chef-v14-3b.md`](../../reports/rapport-chef-v14-3b.md),
  [`rapport-pont-dhatu-v14-fr.md`](../../reports/rapport-pont-dhatu-v14-fr.md).
