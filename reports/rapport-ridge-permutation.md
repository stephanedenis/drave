# Le contrôle du ridge — significatif, et le nul est au hasard

> **Ligne de roadmap** : **N6.3e3** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **le ridge a son contrôle, et il tient.** Sur les **2 000** paires dont les cibles
> sont sauvées, le ridge sparse (`lsqr`, λ = 1) atteint un **MRR 0,0256** (corr +0,134) ; la
> distribution nulle — **30 permutations** de l'appariement d'entraînement — vaut **0,0158 ± 0,0021**
> (maximum 0,0201), soit le **hasard** (0,0164) ; l'observé est **au-dessus du maximum du nul**,
> **p = 0,032** (la résolution de 30 permutations). La limite nommée de N6.3e est close.
> **Dispositif** : `tools/ridge_permutation.py` ; les 2 000 paires du corpus 30 k (états et cibles
> `work/nuit-27-11/etats-2k.npz`) ; découpage 1 600/400 ; le ridge sur les comptes de mots
> (`X^T X + λI` par `lsqr`, 14 sorties) ; 30 permutations.
> **Contrôles** : le nul est **au niveau du hasard** (0,0158 contre 0,0164) ; l'observé est
> **au-dessus du maximum** du nul ; et le contrôle **positif** est le signal lui-même (le nul est
> plat, l'observé décroche).
> **Ce qui pourrait le rendre faux** : 30 permutations (p minimal 0,032) ; 2 000 paires (un
> sous-ensemble du 30 k) ; un seul découpage ; λ = 1 non réglé ; et le ridge n'est pas le centroïde
> (la comparaison des deux est dans N6.3e).
> **JSON** : [`ridge-permutation.json`](ridge-permutation.json) · **Outil** :
> [`../tools/ridge_permutation.py`](../tools/ridge_permutation.py) · **Ridge** :
> [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) § 8 bis.

## 1. La question

Le ridge triple le retrieval du centroïde sur le corpus 30 k (0,0288 contre 0,0094), mais il n'avait
pas de **contrôle par permutation** : un MRR élevé peut venir de la structure des comptes (les mots
fréquents) plutôt que de l'appariement. La question : **le ridge observé dépasse-t-il le ridge
entraîné sur des cibles mélangées ?**

## 2. Les résultats

| mesure | valeur |
|---|---:|
| **ridge observé** | corr **+0,134** · MRR **0,0256** |
| nul (30 permutations) | **0,0158 ± 0,0021** (max 0,0201) |
| hasard du retrieval | 0,0164 |
| **p** | **0,032** |

**Trois lectures.**

1. **Le nul est au hasard** : 0,0158 contre 0,0164. Un ridge entraîné sur des cibles mélangées ne
   retrouve rien — le signal vient bien de l'appariement, pas de la structure des comptes.
2. **L'observé décroche** : 0,0256 > le maximum du nul (0,0201). Le p = 0,032 est la **résolution**
   de 30 permutations (1/31) : l'observé est au-delà de toutes les permutations tirées.
3. **Le résultat est cohérent avec le 30 k** : 0,0288 sur 28 000 paires d'entraînement, 0,0256 sur
   1 600 — plus de données, un peu plus de signal.

## 3. Ce que cela change

- **La limite de N6.3e est close** : le ridge n'est pas un artefact de la structure des mots.
- **Le levier du lexique reste le ridge** : 0,0288 (30 k) contre 0,0094 (centroïde), et son contrôle
  tient.
- **Le filtre de noms reste inutile** (N6.3e2) : le ridge, lui, exploite les corrélations sans
  filtrer.

## 4. Ce qui pourrait rendre cette fiche fausse

1. **30 permutations** : le p minimal est 0,032 ; pour un p plus fin, il faudrait 100 ou 1 000
   permutations (le ridge est plus cher que le centroïde : 14 `lsqr` par permutation).
2. **2 000 paires** : un sous-ensemble ; le 30 k n'a pas son contrôle (le coût serait de 30 × 14
   `lsqr` sur 28 000 × 23 000, prohibitif en l'état).
3. **Un seul découpage** (1 600/400, graine 0) : pas de variance entre folds ici (le contrôle est
   permutationnel).
4. **λ = 1** n'est pas réglé : un autre λ changerait le MRR et peut-être le p.
5. **Le ridge n'est pas le centroïde** : ce contrôle ne dit rien du centroïde (qui a son propre p,
   dans la fiche 30 k).

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/ridge_permutation.py`](../tools/ridge_permutation.py) | le ridge, les permutations, le p |
| [`ridge-permutation.json`](ridge-permutation.json) | l'observé, le nul, les 30 MRR, le p |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | le ridge (le résultat) |

Reproduction :

```bash
python3 tools/ridge_permutation.py --permutations 30
```

## 6. Verdict

- **Le ridge est significatif** : MRR 0,0256 contre un nul de 0,0158 (hasard 0,0164), p = 0,032.
- **Le nul est plat** : la structure des comptes ne suffit pas ; l'appariement porte le signal.
- **La limite nommée de N6.3e est close** ; il reste la parité Rust de la porte RSN (N6.6d).
