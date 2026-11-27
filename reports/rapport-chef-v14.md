# Le chef `v14` — l'état du natif ne bat pas le lexique

> **Ligne de roadmap** : **N6.3b** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ⚠️ **négatif, et propre.** Sur **2 000** paires FR/EN (1 600 pour l'entraînement,
> **400** pour le test), un chef ridge `z(FR) → v14(EN)` (ACP 20 + ridge λ 10) obtient une
> corrélation **centrée +0,108**, un **MRR 0,0169** et **p = 0,317** (100 permutations) ; le
> **lexique** (l'instrument, sur les **mêmes** paires) fait **+0,152** et **0,0219** ; le hasard est à
> **0,0164**. Le chef est **au-dessus du hasard** (0,0169 > 0,0164) mais **en dessous du lexique**, et
> **non significatif**. **Conclusion : `z` (la moyenne des états) ne porte pas les atomes mieux que la
> surface des mots ; l'intégration du natif demande une autre lecture, pas un ridge de plus.**
> **Dispositif** : 2 000 paires tirées au hasard du corpus 30 k (`work/nuit-27-11/paires-30k.json`) ;
> la cible est la signature V14 **anglaise** de la paire (décomposeur à graphe) ; la lecture est `z`
> du texte **français** (natif `mix1024-60k`, fenêtre 192 o) ; découpage par paire ; le lexique de
> `v14_francais.py` sur les mêmes paires ; 100 permutations de l'appariement d'entraînement.
> **Contrôles négatifs** : permutation de l'appariement (p = 0,317), hasard du retrieval (0,0164), et
> le lexique comme référence **sur le même test**.
> **Ce qui pourrait le rendre faux** : le chef est **linéaire** (ridge sur les 20 premières ACP) ; `z`
> est une **moyenne** (elle dilue le token) ; 400 tests, un seul split ; la cible est le signal
> anglais, pas le sens ; et le modèle est un 34,3 M entraîné 3,7 h. Voir § 5.
> **JSON** : [`chef-v14-2k.json`](chef-v14-2k.json) · **Outil** :
> [`../tools/chef_v14.py`](../tools/chef_v14.py) · **Cible** :
> [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md).

## 1. La question

La cible française existe ([1 000 paires](rapport-v14-francais.md) : p = 0,013 ;
[30 000 paires](rapport-v14-francais-30k.md) : couverture 90 %, p = 0,010). La question de N6.3b :
**l'état du natif porte-t-il cette cible, et fait-il mieux que le lexique ?** C'est la question qui
décide si l'intégration est un **chef** (l'information est là) ou un **entraînement** (elle n'y est
pas).

## 2. Le dispositif

| pièce | choix |
|---|---|
| corpus | 2 000 paires tirées au hasard du corpus 30 k filtré |
| cible | signature V14 **anglaise** de la paire (décomposeur à graphe) |
| lecture | `z` = moyenne des états cachés du natif sur le texte **français** (fenêtre 192 o) |
| découpage | 1 600 / **400** (par paire, graine 0) |
| chef | ACP 20 (62 % de variance) + ridge λ 10, fermé |
| référence | le lexique de `v14_francais.py` sur les **mêmes** 400 paires |
| inférence | 100 permutations de l'appariement d'entraînement (le chef réapprend) |

## 3. Le résultat

| lecture | corrélation centrée | MRR | p |
|---|---:|---:|---:|
| **chef `z(FR) → v14(EN)`** | **+0,108** | **0,0169** | **0,317** |
| **lexique (instrument)** | **+0,152** | **0,0219** | — |
| hasard | 0 | 0,0164 | — |

**Trois lectures.**

1. **Le chef est au-dessus du hasard, à peine** : 0,0169 contre 0,0164, soit **+3 %** — et p = 0,317.
   Ce n'est pas un signal, c'est un bruit qui penche.
2. **Le chef est en dessous du lexique** : 0,0169 contre 0,0219 (MRR), 0,108 contre 0,152
   (corrélation). La moyenne des états **perd** l'information que les mots portent directement.
3. **Ce n'est pas un échec du dispositif** : le lexique, sur le même test, fait mieux que le hasard ;
   le chef, avec 1 600 exemples, ne l'atteint pas. C'est `z` qui est pauvre, pas la mesure.

## 4. Pourquoi `z` est pauvre — et ce que cela confirme

`z` est la **moyenne** des états cachés sur les positions. Une moyenne dilue le token : deux phrases
qui diffèrent par un mot ont des moyennes proches, et la signature V14 est justement une **somme de
mots**. Le lexique, lui, lit les mots directement — il a l'avantage par construction.

C'est la troisième mesure qui dit la même chose : la **sonde** sur la DUDH (p = 0,067 / 0,334), la
**confrontation** (`z` ne sépare pas l'ordre du contenu, ni le non-sens d'un texte), et ce **chef**
(p = 0,317). `z` est une statistique de bas niveau ; le contrat RSN a raison d'exiger un
**canoniseur** explicite.

## 5. Ce qui pourrait rendre cette fiche fausse

1. **Le chef est linéaire.** Un ridge sur les 20 premières ACP ne voit pas une interaction
   non linéaire (un mot qui change le sens d'un autre). Un MLP entraîné (torch) pourrait faire mieux ;
   ce n'est pas testé ici.
2. **`z` est une moyenne.** Une lecture par token (l'état de chaque position), une attention de
   pooling ou la dernière position changeraient la question. La dernière position est mesurée dans la
   confrontation : elle est sensible à l'ordre, pas au sens.
3. **400 tests, un split.** Le MRR 0,0169 contre 0,0164 est un écart de 0,0005 : dans le bruit. Un
   split répété (5 folds) dirait si le +3 % est stable ; p = 0,317 dit déjà que non.
4. **La cible est un signal anglais.** Le lexique et le chef prédisent la signature **anglaise** de la
   paire ; un désalignement de la paire (traduction libre) ajoute du bruit aux deux.
5. **Le modèle.** 34,3 M, 3,7 h, 1 Go : un résultat sur ce modèle ne dit rien d'un modèle plus grand.
   Il dit que **ce** modèle, avec cette lecture, ne porte pas les atomes.

## 6. Ce que cela change pour la suite

| action | pourquoi | mesure |
|---|---|---|
| **N6.3b2 — la lecture par token** | `z` dilue le token | la sonde sur les états par position, pas la moyenne |
| **N6.3b3 — le MLP entraîné** | le linéaire ne voit pas les interactions | torch, un MLP sur `z` ou sur les états |
| **N6.3g — le pooling appris** | une attention de pooling vaut mieux qu'une moyenne | la même cible, un pooling entraîné |
| **N6.6 — le banc à trois colonnes** | la colonne N n'a pas de chef `v14` | la composition, avec ce qui existe |

**La conclusion de conception** : le natif n'a pas à apprendre l'identité (elle se calcule) ; il doit
apprendre les **degrés**. Ce chef-là est un **premier pas négatif** : la moyenne des états n'est pas
la bonne lecture. Le contrat n'est pas en cause ; la lecture l'est.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/chef_v14.py`](../tools/chef_v14.py) | le chef, le split, le lexique de référence, les permutations |
| [`chef-v14-2k.json`](chef-v14-2k.json) | les résultats et les contrôles |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | la cible (30 000 paires) |
| [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) | la sonde (négative) sur la DUDH |
| [`rapport-ecart-natif-nipada.md`](rapport-ecart-natif-nipada.md) | `z` n'est pas un canoniseur |

Reproduction :

```bash
python3 tools/chef_v14.py --source work/nuit-27-11/paires-30k.json --paires 2000 --test 400 \
        --permutations 100 --json reports/chef-v14-2k.json
```

## 8. Verdict

- **Le chef ne bat pas le lexique** : MRR 0,0169 contre 0,0219, corrélation 0,108 contre 0,152.
- **Il est à peine au-dessus du hasard** (0,0169 contre 0,0164) et **non significatif** (p = 0,317).
- **`z` est la limite** : la moyenne des états dilue le token ; trois mesures le disent maintenant.
- **La suite est une autre lecture, pas un autre ridge** : par token, pooling appris, ou MLP entraîné.
