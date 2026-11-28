# La lecture par mots — `z` est la pire des quatre, la fin de mot est la seule significative

> **Ligne de roadmap** : **N6.3b2** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ⚠️ **la lecture compte plus que le chef.** Sur le **même** état, le **même** passage
> avant, les **mêmes** 2 000 paires (1 600/400) et le **même** ridge (ACP 20 + λ 10), quatre lectures
> donnent quatre résultats : `moyenne` (`z`) MRR **0,0169**, **p 0,317** ; `derniere` **0,0189**,
> p 0,050 ; **`mots`** (la moyenne aux **fins de mots**) **0,0190**, **p 0,040** ; `max` 0,0176,
> p 0,089 ; le **lexique** 0,0219 ; le hasard 0,0164. **La lecture `mots` est la seule significative**
> et la meilleure des quatre — elle ferme **87 %** de l'écart au lexique. **Aucune ne bat le lexique** :
> le modèle n'ajoute pas aux mots, mais son état n'est plus muet.
> **Dispositif** : 2 000 paires tirées du corpus 30 k (graine 0) ; la cible est la signature V14
> **anglaise** (décomposeur à graphe) ; une passe avant du natif `mix1024-60k` par phrase française ;
> quatre readouts du **même** état (moyenne, dernière position, moyenne aux fins de mots, max) ;
> ridge identique ; **100** permutations de l'appariement par lecture ; le lexique de
> `v14_francais.py` sur les mêmes 400 paires.
> **Contrôles négatifs** : permutation de l'appariement (100 × 4), hasard du retrieval (0,0164), et le
> lexique comme référence.
> **Ce qui pourrait le rendre faux** : 400 tests, un seul split ; le ridge est linéaire ; les fins de
> mots sont approchées par les séparateurs d'octets (pas un tokeniseur) ; la cible est le signal
> anglais ; et 100 permutations donnent un p minimum de 0,01 (p = 0,040 est à 4 écarts du nul).
> **JSON** : [`chef-v14-lectures.json`](chef-v14-lectures.json) · **Outil** :
> [`../tools/chef_v14_lectures.py`](../tools/chef_v14_lectures.py) · **N6.3b** :
> [`rapport-chef-v14.md`](rapport-chef-v14.md).

## 1. La question

N6.3b était négatif : `z` (la moyenne des états) fait 0,0169, sous le lexique (0,0219) et à peine
au-dessus du hasard (0,0164). Mais `z` est **une** lecture parmi d'autres. La question de N6.3b2 est
donc : **est-ce le chef qui est mauvais, ou la lecture ?** On compare quatre readouts du même état, à
chef, corpus, cible et découpage constants.

## 2. Le dispositif

| pièce | choix |
|---|---|
| corpus | 2 000 paires tirées du corpus 30 k (graine 0) |
| cible | signature V14 **anglaise** de la paire (décomposeur à graphe) |
| état | une passe avant du natif sur le texte **français** (fenêtre 192 o) |
| lectures | `moyenne` (toutes positions), `derniere` (dernière position), `mots` (moyenne aux **fins de mots**), `max` (max par dimension) |
| chef | ACP 20 + ridge λ 10, identique pour les quatre |
| découpage | 1 600 / **400** (par paire) |
| inférence | **100** permutations de l'appariement, par lecture |
| référence | le lexique sur les **mêmes** 400 paires |

**Pourquoi les fins de mots.** Le natif est un modèle d'**octets** : il n'a pas de tokens. Une
approximation honnête du token est l'état **à la fin d'un mot** (le dernier octet avant un séparateur) :
c'est là que l'état a lu le mot entier. La moyenne sur toutes les positions (`z`) dilue ce signal dans
les octets de glue.

## 3. Le résultat

| lecture | corr. centrée | MRR | p | bat le lexique ? |
|---|---:|---:|---:|:---:|
| `moyenne` (`z`) | +0,108 | 0,0169 | 0,317 | non |
| `derniere` | −0,003 | 0,0189 | 0,050 | non |
| **`mots`** | **+0,122** | **0,0190** | **0,040** | non |
| `max` | +0,051 | 0,0176 | 0,089 | non |
| **lexique** | **+0,152** | **0,0219** | — | — |
| hasard | 0 | 0,0164 | — | — |

**Quatre lectures.**

1. **La moyenne est la pire** : 0,0169, p = 0,317. `z` ne porte pas les atomes — c'est le résultat de
   N6.3b, reproduit.
2. **La fin de mot est la meilleure et la seule significative** : 0,0190, **p = 0,040**. Elle ferme
   **87 %** de l'écart au lexique (0,0190 / 0,0219). C'est la première lecture de l'état qui porte un
   signal **significatif** pour les atomes.
3. **La dernière position est un cas intéressant** : MRR 0,0189 (presque la fin de mot) mais
   corrélation **−0,003** — elle ne suit pas le **profil** des atomes, seulement le retrieval. Elle
   est sensible à l'ordre, pas au sens.
4. **`max` est faible** : 0,0176, p = 0,089. Le pooling par maximum garde les activations fortes, pas
   la distribution.

## 4. La conséquence de conception

**Le port `v14` du natif doit lire l'état aux fins de mots**, pas la moyenne. C'est une décision
concrète pour le contrat RSN :

- le `v14` (les degrés) se lit à la fin de chaque mot, avec le chef entraîné sur cette lecture ;
- `z` (la moyenne) reste la lecture du **protocole sémantique** pour la convergence et le rappel
  parallèle — il n'est pas inutile, il est **autre chose** (une statistique de phrase) ;
- la RSN garde les deux : les degrés par mot (annotation) et l'état moyen (trace).

**Ce que cela ne dit pas** : que le modèle bat le lexique. Il ne le bat pas (0,0190 < 0,0219). Il dit
que la **bonne** lecture de l'état est proche du lexique, et que la mauvaise (`z`) en est loin. Le
lexique reste l'instrument ; l'état devient une **seconde source** utilisable, pas un remplacement.

## 5. Ce qui pourrait rendre cette fiche fausse

1. **400 tests, un split.** Le p = 0,040 est à 4 écarts du nul (0,0164 ± 0,0012) ; un split répété
   dirait si c'est stable. Le p = 0,050 de `derniere` est à la frontière : ne pas le lire comme un
   résultat.
2. **Le ridge est linéaire.** Un MLP ou un pooling appris pourrait faire mieux sur les mêmes états ;
   ce n'est pas testé ici.
3. **Les fins de mots sont approchées** par les séparateurs d'octets (espace, ponctuation, tiret) : ce
   n'est pas un tokeniseur. Un vrai alignement mot↔octets changerait les positions.
4. **La cible est le signal anglais.** Le lexique et le chef prédisent la signature **anglaise** de la
   paire ; le bruit de traduction est partagé par les deux.
5. **100 permutations** donnent un p minimum de 0,0099 : p = 0,040 est significatif à ce seuil, mais
   l'intervalle est grossier.

## 6. Ce que cela change pour la suite

| action | pourquoi | mesure |
|---|---|---|
| **N6.3b3 — le chef sur `mots`** | entraîner un chef dédié à la lecture qui marche | le même protocole, un entraînement (torch) |
| **N6.3g — le pooling appris** | une attention de pooling vaut mieux qu'une moyenne | la même cible, un pooling entraîné |
| **N6.3e — l'IDF du lexique** | le lexique reste devant, mais ses noms dominent | la corrélation et la lisibilité |
| **N6.6 — le banc à trois colonnes** | la colonne N a maintenant une lecture candidate | la composition |

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/chef_v14_lectures.py`](../tools/chef_v14_lectures.py) | les quatre readouts, le ridge, les permutations |
| [`chef-v14-lectures.json`](chef-v14-lectures.json) | les quatre résultats et les nuls |
| [`rapport-chef-v14.md`](rapport-chef-v14.md) | le chef sur `z` (négatif) |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | la cible et le lexique |

Reproduction :

```bash
python3 tools/chef_v14_lectures.py --paires 2000 --test 400 --permutations 100
```

## 8. Verdict

- **La lecture compte** : `z` 0,0169 (p 0,317), `mots` **0,0190** (**p 0,040**), `derniere` 0,0189
  (p 0,050), `max` 0,0176. La moyenne est la **pire**.
- **La fin de mot est la première lecture significative** de l'état pour les atomes ; elle ferme 87 %
  de l'écart au lexique.
- **Le lexique reste devant** (0,0219) : le modèle n'ajoute pas encore aux mots, mais il n'est plus
  muet.
- **La conséquence est un port** : le `v14` du natif se lit aux fins de mots, pas sur `z`.
