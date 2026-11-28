# Le chef par token — la lecture locale n'ajoute pas, et le MRR ment

> **Ligne de roadmap** : **N6.3b4** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ❌ **la lecture par token n'ajoute pas.** Sur **1 000** paires (5 folds, 11 315 mots),
> un chef torch **par mot** (linéaire 384→14 partagé, la paire = la **somme** des mots) fait MRR
> **0,0384 ± 0,0038** et corr. **+0,078** ; l'**attention apprise** par mot fait 0,0375 et +0,068 ;
> le **ridge** (moyenne des mots) 0,0330 et **+0,111** ; le **lexique** 0,0451 et **+0,147**. Le
> **nul** (cibles mélangées) vaut **0,0285** — 5,7× le hasard (0,005) : le MRR est **gonflé** par la
> structure lisse des prédictions, et **la corrélation est le seul juge**. Elle place les deux chefs
> par token **sous** le ridge et le MLP torch (+0,088).
> **Dispositif** : `tools/etats_mots.py` (l'état du natif à la fin de chaque mot, `X` 11 315 × 384) ;
> `tools/chef_v14_mots.py` (torch 2.15 CPU, venv `work/venv-torch`) ; les 5 folds (graine 0) ; le
> lexique, le ridge (moyenne des mots), les deux chefs, et le nul.
> **Contrôles** : les 5 folds, le nul (cibles mélangées — il **invalide le MRR**), et la corrélation.
> **Ce qui pourrait le rendre faux** : 1 000 paires (le MRR y est plus haut qu'à 2 000) ; le chef par
> mot est **linéaire** (une somme de projections) ; l'attention est un softmax par paire ; le nul a
> une variance ; et la cible est le signal anglais.
> **JSON** : [`chef-v14-mots.json`](chef-v14-mots.json) · **Outils** :
> [`../tools/etats_mots.py`](../tools/etats_mots.py) · [`../tools/chef_v14_mots.py`](../tools/chef_v14_mots.py)
> · **Contexte** : [`rapport-chef-v14-mlp.md`](rapport-chef-v14-mlp.md).

## 1. La question

Les lectures testées (moyenne, dernière, max, fin de mot moyennée) sont des **poolings** ; le MLP
torch sur la moyenne des mots fait 0,0209 (corr +0,088). La question de N6.3b4 : **lire chaque mot
séparément** — un mot → 14 atomes, la paire = la somme — capture-t-il mieux les atomes ? Et
**l'attention** (apprendre quels mots comptent) ajoute-t-elle ?

## 2. Les résultats

| lecture | MRR (5 folds) | écart-type | corr. centrée | verdict |
|---|---:|---:|---:|---|
| **lexique** (les mots) | **0,0451** | 0,0114 | **+0,147** | la référence |
| ridge (moyenne des mots) | 0,0330 | 0,0054 | **+0,111** | le pooling simple |
| **mots_somme** | 0,0384 | 0,0038 | **+0,078** | sous le ridge en corrélation |
| **mots_attention** | 0,0375 | 0,0036 | **+0,068** | l'attention n'aide pas |
| **nul** (cibles mélangées) | **0,0285** | 0,0040 | — | **5,7× le hasard** : le MRR ment |

**Trois lectures.**

1. **Le MRR est gonflé** : le nul à 0,0285 (chance 0,005) montre que la métrique récompense une
   prédiction lisse. Comparer les chefs par le MRR seul aurait fait croire que `mots_somme` bat le
   ridge (0,0384 > 0,0330) — c'est faux : sa **corrélation** est plus basse (+0,078 contre +0,111).
2. **La lecture par token n'ajoute pas** : les deux chefs sont **sous** le ridge (moyenne des mots) et
   sous le MLP torch (+0,088 sur 2 000) en corrélation. Lire chaque mot séparément ne récupère pas
   les atomes que la moyenne dilue : le signal n'est pas dans la localité.
3. **L'attention n'aide pas** : 0,0375 et +0,068 contre 0,0384 et +0,078 pour la somme. Apprendre
   quels mots comptent n'ajoute rien — le modèle n'a pas, dans ces états, de quoi choisir.

## 3. La leçon

**Le plafond n'est pas la lecture, c'est l'information.** Trois lectures testées (la moyenne, le MLP
torch, le par-token avec attention) plafonnent entre +0,07 et +0,11 de corrélation, contre +0,147
pour le lexique. Le modèle de 34,3 M, entraîné 3,7 h sur 1 Go, **ne porte pas les atomes** mieux que
la co-occurrence des mots ; la non-linéarité bien réglée en extrait un peu (+0,088), la localité
n'ajoute rien. **La prochaine échelle n'est pas un chef, c'est un modèle** (N5, gelé) ou une autre
source d'annotation.

**Ce que cela ne dit pas** : que la lecture par token est inutile en général — elle l'est **sur ce
modèle, à cette échelle**, avec une tête linéaire somme/attention.

## 4. Ce qui pourrait rendre cette fiche fausse

1. **1 000 paires** : le MRR y est plus haut qu'à 2 000 (le lexique 0,0451 contre 0,0262) ; la
   corrélation, elle, est comparable (+0,147 contre +0,162) — c'est pourquoi elle est le juge.
2. **Le chef par mot est linéaire** : une somme de projections 384→14. Un chef par mot **non
   linéaire** (un petit MLP par mot) ou une attention multi-têtes pourraient faire mieux ; ce n'est
   pas testé.
3. **L'attention** est un softmax scalaire par paire ; un mécanisme plus riche (requêtes/clés) n'est
   pas testé.
4. **Le nul** a une variance ; il est calculé une fois par fold (5 valeurs).
5. **La cible** est la signature anglaise du décomposeur ; son bruit est partagé.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/etats_mots.py`](../tools/etats_mots.py) | l'extraction des états par mot (1 000 paires, 11 315 mots) |
| [`../tools/chef_v14_mots.py`](../tools/chef_v14_mots.py) | les deux chefs (somme, attention), les 5 folds, le nul |
| [`chef-v14-mots.json`](chef-v14-mots.json) | les MRR, corrélations et nuls par fold |
| [`rapport-chef-v14-mlp.md`](rapport-chef-v14-mlp.md) | le MLP torch (le meilleur résultat côté modèle) |

Reproduction (le venv torch) :

```bash
python3 tools/etats_mots.py --paires 1000
work/venv-torch/bin/python tools/chef_v14_mots.py --folds 5 --epoques 300
```

## 6. Verdict

- **La lecture par token n'ajoute pas** : corr +0,078 (somme), +0,068 (attention), sous le ridge
  (+0,111) et le MLP torch (+0,088).
- **Le MRR ment** : son nul à 0,0285 (5,7× le hasard) invalide les comparaisons de MRR ; la
  corrélation est le seul juge.
- **L'attention n'aide pas** : apprendre quels mots comptent n'ajoute rien.
- **Le plafond est l'information, pas la lecture** : le lexique (+0,147) reste devant ; la suite est
  un modèle plus grand ou une autre annotation.
