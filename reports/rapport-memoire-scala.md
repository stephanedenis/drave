# N5-k-scala — la taille n'achète pas la mémoire : le gain explique l'horizon gelé, l'horizon appris ne tranche pas

> **Ligne de roadmap** : **N5** (campagne cerveau) → **R2.1** · **Date** : 2026-12-04
> **Verdict** : ✅ **la taille n'achète pas la mémoire.** À injection égale (gain 1,0), le 3B lit
> **moins** loin que le 0,5B — k=1 r **0,809** contre 0,908, k=2 **0,317** contre 0,618, k=4 **0,040**
> contre 0,125 — mais la **norme de l'embarquement** du 3B est **2,4×** celle du 0,5B : le signal y est
> relativement plus faible. À **gain calibré**, le 3B lit k=2 à **r 0,595 ± 0,074** (gain 1,6) et
> **0,663 ± 0,012** (gain 2,4), au niveau du 0,5B (0,618) : **l'écart gelé était l'échelle, pas la
> capacité.** L'**horizon appris** ne tranche pas
> — le 3B apprend k=4 à **0,336** contre **0,239** pour le 0,5B, mais k=2 à **0,601** contre **0,791** :
> pas d'avantage net. Le paramètre de l'horizon gelé est le **rapport signal / embarquement**, pas le
> nombre de paramètres.
> **Dispositif** : le banc de [N5-k](rapport-memoire-horizon.md) — un signal `U(−2, 2)` sur le canal 0
> de l'embarquement, jeton de base fixe, **1 024** pas, sonde **ridge** sur la première moitié,
> mesure sur la seconde, test **apparié**, **10** tirages du nul du banc ; **3 graines** par point ;
> **Qwen2.5-3B-Instruct** (36 couches, hidden 2048) et **Qwen2.5-0.5B-Instruct** (24 couches, hidden
> 896), tous deux en **bfloat16** (le contrôle de précision) ; k ∈ {1, 2, 4}.
> **Contrôles** : le 0,5B bf16 (même précision que le 3B : k=1 0,908, k=2 0,618 — la précision ne
> change pas la courbe) ; le **gain calibré** (2,4 = rapport des normes d'embarquement) ; le **présent**
> (0,98–0,99 pour le 0,5B et le 3B à gain 2,4 ; 0,93–0,96 en r pour le 3B à gain 1,0) ; l'**avenir** (négatif) ; le **tampon** k=8 du 0,5B (r **0,945**).
> **Ce qui pourrait le rendre faux** : voir § 5 — deux modèles, un canal, un signal, une longueur ; le
> gain calibré est une correction au premier ordre (norme), pas une calibration apprise ; le 3B est
> en bf16.
> **JSON** : [`memoire-scala.json`](memoire-scala.json) et les bruts
> [`memoire-scala/`](memoire-scala/) · **Outil** : [`../tools/memoire_travail.py`](../tools/memoire_travail.py).

## 1. La question

La fiche N5-k a mesuré l'horizon d'un 0,5 B : r **0,891** (k=1), **0,593** (k=2), **0,125** (k=4),
**0,084** (k=8), et le LoRA en rachète une partie. Une question simple reste ouverte : **l'horizon
grandit-il avec le modèle ?** Un 3B de 36 couches devrait, en principe, porter l'information plus loin
qu'un 0,5B de 24 couches — ou peut-être pas du tout, si la mémoire est une **structure** (le tampon)
et pas une **capacité**.

## 2. Le dispositif, et le piège du gain

Le signal est injecté avec `--gain 1.0` sur le canal 0, comme dans la campagne. Mais le canal 0 n'a
pas le même poids relatif dans les deux modèles. **Deux échelles sont possibles** : la norme moyenne
d'une ligne d'embarquement — **0,453** (0,5B) contre **1,089** (3B), rapport **2,4** — et le rms du
canal 0 — 0,0153 contre 0,0246, rapport **1,61**. Les deux ne coïncident pas : le gain **1,6** est celui du **canal injecté** (le plus petit), le **2,4**
celui du **vecteur entier**. Les deux points sont mesurés (§ 3) : à **gain 1,6**, le 3B lit k=2 à **0,595 ± 0,074** — déjà la parité
avec le 0,5B (0,618) ; à **2,4**, **0,663 ± 0,012**. C'est le piège : une différence de lecture peut être une
différence d'**échelle d'injection**, pas de capacité.

Deux corrections : le **contrôle de précision** (le 0,5B tourne aussi en bf16, comme le 3B) et le
**gain calibré**, mesuré aux **deux échelles** (1,6 et 2,4). Le reste du protocole est identique à
N5-k.

## 3. Résultats

| modèle | gain | k | gelé r | entraîné r |
|---|---|---:|---:|---:|
| 0,5B bf16 | 1,0 | 1 | **0,908 ± 0,027** | 0,761 ± 0,280 |
| 0,5B bf16 | 1,0 | 2 | **0,618 ± 0,079** | 0,614 ± 0,223 |
| 3B | 1,0 | 1 | 0,809 ± 0,024 | 0,913 ± 0,077 |
| 3B | 1,0 | 2 | 0,317 ± 0,104 | 0,601 ± 0,314 |
| 3B | 1,0 | 4 | 0,040 ± 0,074 | 0,336 ± 0,260 |
| 3B | **1,6** | 2 | **0,595 ± 0,074** | 0,697 ± 0,118 |
| 3B | **2,4** | 2 | **0,663 ± 0,012** | 0,523 ± 0,129 |
| *0,5B fp32 (rappel N5-k)* | 1,0 | 1 / 2 / 4 / 8 | 0,891 / 0,593 / 0,125 / 0,084 | 0,890 / 0,791 / 0,239 / 0,083 |

*3 graines par point ; moyenne ± écart-type ; le nul du banc est à r ≈ 0,00 ± 0,04 partout.*

## 4. Lecture

**À injection égale, le 3B est moins bon.** k=1 **0,809** contre 0,908 ; k=2 **0,317** contre 0,618 ;
k=4 **0,040** contre 0,125. La pente est plus raide, alors que le modèle est six fois plus gros.

**Le gain explique l'écart.** La lecture gelée du 3B à k=2 monte avec le gain : **0,317** (1,0) →
**0,595** (1,6) → **0,663** (2,4). À **1,6** — l'échelle du **canal injecté**, la plus petite — le 3B
est déjà au niveau du 0,5B (**0,618 ± 0,079**) ; à 2,4 il le dépasse, avec un écart-type **sept fois**
plus petit (0,012 contre 0,079). Le point de parité est donc **entre 1,0 et 1,6**, et il tient aux
deux calibrations : le paramètre qui décide de l'horizon gelé n'est pas le nombre de couches, c'est
le **rapport signal / embarquement**.

**L'horizon appris ne donne pas d'avantage net.** Le 3B apprend k=4 (**0,336**) mieux que le 0,5B
(**0,239**), mais k=2 à **0,601** contre **0,614** en bf16 — parité ; le 0,791 est le 0,5B **fp32**, hors de cette comparaison de précision. La variance est plus grande
(0,31 contre 0,22). Sur trois graines, ce n'est pas un avantage : c'est du bruit de budget.

**Ce que cela dit pour Drave.** La mémoire de travail n'est pas une affaire de taille : un 3B ne
retient pas plus loin qu'un 0,5B à échelle de signal égale. C'est la troisième mesure du dépôt qui
renvoie à la **structure** — le tampon lit k=8 à r **0,945** pour zéro paramètre — et la première qui
le dit **contre la taille**.

## 5. Ce qui pourrait le rendre faux

1. **Deux modèles, une famille** (Qwen2.5) : un autre couple, ou un couple de tailles plus éloigné
   (0,5B et 7B), pourrait donner une pente différente.
2. **Le gain calibré est une correction au premier ordre** : la norme moyenne d'une ligne
   d'embarquement n'est pas la norme du jeton de base (220) ; un gain calibré sur ce jeton, ou appris,
   déplacerait les valeurs — le **sens** (parité à échelle égale) devrait tenir, pas le chiffre.
3. **Un signal scalaire, un canal, une longueur** : la mémoire d'un contenu (un jeton, un vecteur)
   n'est pas mesurée ; 1 024 pas est une longueur, pas un régime.
4. **bf16** : le 3B ne tient pas en fp32 sur 16 Go ; la précision bf16 est contrôlée sur le 0,5B
   (elle ne change pas la courbe), mais elle n'est pas identique à fp32.
5. **La sonde est linéaire** : un code non linéaire serait invisible, et le 3B pourrait en utiliser un.
6. **Trois graines** : les écarts-types sont grands (0,26 à 0,31 pour les bras entraînés) ; seul le
   point à gain calibré a un écart-type petit (0,012), et c'est celui qui porte la conclusion.

## 6. Limites

- Un canal, un signal uniforme, une longueur, deux tailles, une famille de modèles.
- Aucune mesure de **sortie** : la mémoire est mesurée comme une lecture, pas comme un comportement.
- Le gain calibré n'est testé qu'à k=2 ; k=4 et k=1 à gain 2,4 ne sont pas mesurés.

## 7. Suite

1. **Le gain appris** : calibrer le signal sur la norme du jeton de base (220) plutôt que sur la
   moyenne, et refaire k=1, 2, 4.
2. **Le contenu** : remplacer le scalaire par un jeton et mesurer la même courbe sur les deux tailles.
3. **Le 7B** : la même courbe, à gain calibré, pour voir si la pente change au-delà de 3B.
4. **Le comportement** : une tâche fermée où le modèle doit **utiliser** le passé, avec le tampon
   comme contrôle positif — c'est le pas vers R2.1.
