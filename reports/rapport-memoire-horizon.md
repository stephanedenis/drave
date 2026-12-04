# N5-k — l'écho de la mémoire : r 0,89 à un pas, 0,59 à deux, et le LoRA apprend à lire plus loin

> **Ligne de roadmap** : **N5** (campagne cerveau, la mémoire de travail) → **R2.1** · **Date** : 2026-12-04
> **Verdict** : le signal injecté est **linéairement lisible** à **un pas** (r **0,891**), à **deux pas**
> (r **0,593**), puis **0,125** à quatre pas et **0,084** à huit — une **décroissance**, pas une falaise ; le **LoRA** (rang 8, 6 époques, 4 séquences de 1 024 pas, toutes les
> couches) **augmente la lecture à deux pas** (r **0,791** contre 0,593) sans dépasser le plafond
> d'un pas.
> Le **tampon** (le passé écrit dans l'entrée) lit k=8 à R² **+0,84** — le contrôle positif montre que
> le banc sait lire un passé présent.
> ⚠️ **Le R² publié (−2,77) n'était pas une mesure de la mémoire : c'était l'échelle d'une sonde
> ajustée sur du bruit.** À **k=8**, le r dit la même chose que lui (0,083 : pas de mémoire) ; mais à
> **k=2**, le r voit un signal (0,593) que le R² manquait, et l'entraînement l'améliore (0,791). La
> conclusion de N5 valait pour **k=8** ; elle ne valait pas pour tout l'horizon — c'est la **courbe**
> qui manquait, et c'est la correction de la nuit.
> **Dispositif** : Qwen2.5-0.5B-Instruct (fp32), un jeton de base fixe, un signal `U(−2, 2)` posé sur
> le canal 0 de l'embarquement, séquences de **1 024** pas, sonde **ridge** ajustée sur la **première**
> moitié et mesurée sur la **seconde** ; **5 graines** par k ; test **apparié** (mêmes données pour les
> deux bras) ; **20 tirages** du **nul du banc** (ajuster sur une cible mélangée, mesurer sur une cible
> mélangée) ; graines 0–4.
> **Contrôles** : nul du banc (20 tirages), cibles mélangées (l'ancien contrôle), **tampon** (positif),
> **présent** (doit rester lisible), **avenir** (témoin, doit rester illisible), et la **décomposition
> par couches** (premières 4 vs dernières 4).
> **JSON** : [`memoire-horizon.json`](memoire-horizon.json) et les bruts
> [`memoire-horizon/`](memoire-horizon/) · **Outils** : [`../tools/memoire_travail.py`](../tools/memoire_travail.py),
> [`../tools/memoire_courbe.py`](../tools/memoire_courbe.py).
> **Ce qui pourrait le rendre faux** : voir § 6 — un seul modèle, sonde linéaire, un signal scalaire,
> la mesure est une **lecture**, pas un comportement.

## 1. La question

La fiche N5 ([`rapport-memoire-travail-n5.md`](rapport-memoire-travail-n5.md)) a établi un négatif :
le réseau **n'apprend pas** à retenir un scalaire injecté 8 pas plus tôt (R² **−1,091 → −2,773**,
contrôle à cibles mélangées **−2,855**), alors que le **tampon** le lit à **+0,879**. La suite
demandée par la fiche était une **courbe en k** (« un k plus court serait peut-être appris — c'est la
courbe qui manque ») et un **budget** d'entraînement plus large.

Cette passe fait la courbe, sur **5 graines** par k, avec un **nul du banc** et un test **apparié**.

## 2. Le dispositif, et pourquoi r

Un pas = le jeton de base + `v[t]` sur le canal 0. On lit l'état caché `h[t]` (896 dimensions,
dernière couche) et on ajuste un **ridge** sur la première moitié de la séquence pour prédire
`v[t−k]`, puis on mesure sur la seconde moitié.

**Le R² de ce protocole n'est pas une mesure de signal.** Un ridge ajusté sur 896 dimensions avec
~500 points peut **sur-ajuster** : sa prédiction a une échelle et un biais qui ne sont pas ceux de la
cible, et le R² (qui pénalise l'échelle) devient très négatif même quand la prédiction est **corrélée**
à la cible. Le contrôle « cibles mélangées » de la fiche N5 (ajuster sur la vraie cible, mesurer sur
une cible mélangée) donne ≈ −1 **par construction** : il ne donne pas l'échelle du hasard.

Deux corrections :

1. le **nul du banc** : ajuster la sonde sur une cible **mélangée** et la mesurer sur une cible
   **mélangée** — c'est le R² (et le r) qu'on obtient quand il n'y a **rien** à lire, avec le même
   sur-ajustement ;
2. le **r de Pearson**, borné dans [−1, 1], insensible à l'échelle : c'est lui qui dit si le signal
   est **lu**.

Le k=2 de cette passe le montre en une ligne : **R² −0,26, r +0,59** sur la même prédiction.

## 3. La courbe en k

| k | n | gelé R² | gelé **r** | z_r | entraîné R² | entraîné **r** | z_r | nul (r) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5 | +0,666 | **+0,891** | +21,8 | +0,737 | +0,890 | +22,0 | +0,001 ± 0,041 |
| 2 | 5 | −0,261 | **+0,593** | +16,3 | +0,327 | **+0,791** | +21,2 | +0,001 ± 0,040 |
| 4 | 5 | −4,839 | +0,125 | +2,7 | −2,389 | +0,239 | +4,6 | +0,010 ± 0,046 |
| 8 | 5 | −3,281 | +0,084 | +1,9 | −5,816 | +0,083 | +1,9 | +0,007 ± 0,041 |

*Moyennes de 5 graines (0–4) ; le nul est la moyenne des 20 tirages du banc par graine ; z_r est la **moyenne des z par graine**, z = (r observé − r du nul) / écart-type du nul. Les R² sont ceux du même ajustement que les r : c'est
la démonstration de § 2.*

**Lecture.** **Le signal s'éteint avec la distance.** r passe de **0,891** (k=1) à **0,593** (k=2), **0,125**
(k=4), **0,084** (k=8) : ce n'est pas une falaise, c'est une décroissance, avec un **plancher de
fuite** autour de 0,08 — le réseau ne retient pas, il **laisse passer** un peu de chaque signal. Le
z_r vaut ≈ 1,9 à k=8, sous 2 (0,084 contre un nul de 0,007 ± 0,041), mais 0,08 de corrélation
n'est pas une mémoire : c'est un résidu.

**Le R², lui, ne décrit pas la même chose.** Il vaut +0,666 (k=1), −0,261 (k=2), −4,839 (k=4),
−3,281 (k=8) : il s'effondre dès que la sonde ajuste du bruit, et son échelle n'a aucun sens.
C'est le **même protocole, les mêmes prédictions** — seul le choix de la statistique change la
lecture. La fiche N5 lisait le R² ; cette fiche lit le r.

## 4. L'entraînement apprend à lire, et il ne dépasse pas le plafond

Le LoRA ne change rien à k=1 (**0,890** contre 0,891 : le plafond est atteint), gagne **+0,198** à
k=2 (**0,791** contre 0,593), **+0,114** à k=4 (**0,239** contre 0,125) et **rien** à k=8 (0,083
contre 0,084). Il **rachète une partie du prix d'un pas** — le k=2 entraîné (0,79) est presque le
k=1 gelé (0,89) — il ne repousse pas l'horizon.

Sur les 5 graines, le gain à k=2 est là dans **4 cas** (0,884 / 0,848 / 0,461 / 0,898 / 0,863 contre
0,607 / 0,671 / 0,570 / 0,657 / 0,458) : **un échec** (0,461), et c'est le signe que le budget
d'entraînement n'est pas encore réglé — le LoRA apprend, mais pas à chaque graine.

**Où la lecture s'apprend.** Le LoRA sur les **4 premières couches** donne r **0,714 ± 0,202**
(k=2, 3 graines : 0,802 / 0,482 / 0,857), sur les **4 dernières** **0,634 ± 0,064** (0,619 / 0,705 /
0,581), et sur **les 24** **0,791 ± 0,19** (5 graines ; gelé **0,593**) — sur les 3 graines des couches, le 24-couches vaut **0,731 ± 0,23** contre **0,616**. La lecture s'apprend **surtout tôt** —
les premières couches écrivent l'information, les dernières la lisent — mais le gain croît avec le
nombre de couches : il n'est pas localisé dans une seule extrémité.

## 5. Le tampon, contrôle positif

Le tampon lit k=8 à **R² +0,841 ± 0,046** et **r +0,945 ± 0,023** (3 graines) : quand le passé est
**écrit** dans l'entrée, la lecture est immédiate. C'est le contrôle positif — le **0,084** de k=8
sans tampon n'est pas un défaut de la sonde, c'est l'absence du passé. Le LoRA, lui, ne l'améliore
pas (r **+0,852 ± 0,180**, une graine à 0,64) : il **dégrade** même la lecture quand le passé est
donné. La structure est meilleure que l'entraînement, et c'est le troisième résultat du dépôt qui le
dit (après la récurrence locale et la récurrence linéaire).

## 6. Ce qui pourrait le rendre faux

1. **Un seul modèle** (0,5 B, 24 couches) : un modèle plus profond ou plus large pourrait avoir un
   horizon plus long, et l'entraînement d'un autre modèle pourrait échouer autrement.
2. **La sonde est linéaire** : un code non linéaire (produit, seuil, porte d'attention) serait
   invisible ; le r mesure une **association linéaire**, pas toute l'information.
3. **Un signal scalaire, un canal** : la mémoire d'un fait (un contenu, pas un bruit injecté) n'est
   pas mesurée ; c'est la limite de la campagne cerveau, pas une erreur de cette passe.
4. **Un seul budget** (6 époques, 4 séquences, lr 1e-3, rang 8) : le LoRA apprend à deux pas avec ce
   budget ; un budget plus long ou un autre rang déplacerait le point, pas nécessairement le signe.
5. **La mesure est une lecture**, pas un comportement : un état qui contient l'information ne prouve
   pas que le modèle s'en sert pour prédire — c'est la distinction de N5, et elle reste.
6. **Le test apparié change les chiffres** : le test de cette passe réutilise la même séquence pour
   les deux bras, ce qui réduit la variance entre bras ; les chiffres absolus ne sont donc pas
   superposables à ceux de la fiche N5 (non appariée) — le **sens**, oui.

## 7. Limites

- Un modèle, une taille, un canal, une longueur de séquence (1 024), un signal (uniforme).
- La courbe s'arrête à k=8 ; au-delà, le tampon est la seule référence.
- Aucune mesure de **sortie** (génération) : la mémoire est mesurée comme une lecture.
- Le k=1 est presque un plafond (r 0,89) : le protocole ne peut pas dire si le modèle pourrait faire
  mieux, seulement qu'il lit déjà.

## 8. Suite

1. **La mémoire d'un contenu** : remplacer le scalaire par un jeton (ou un petit vecteur) et mesurer
   la même courbe — c'est le pas vers R2.1.
2. **Le comportement** : une tâche fermée où le modèle doit **utiliser** le passé (pas seulement le
   porter), avec le tampon comme contrôle positif.
3. **La taille** : la même courbe sur le 3B (le 0,5B est le plancher ; le 3B est le modèle local
   recommandé) — la question « l'horizon grandit-il avec le modèle ? » est ouverte.
4. **Le budget** : un k=2 à 20 époques et 8 séquences, pour séparer « ça s'apprend » de « ça s'apprend
   avec ce budget ».
