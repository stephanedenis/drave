# Le contrôle par permutation du ridge — sur le jeu 30 k

> **Ligne de roadmap** : **N6.3e3** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **le ridge est significatif sur le jeu complet.** Sur les **30 000** paires (train
> 24 000, test **6 000**), le ridge sparse (λ = 1) fait MRR **0,01486** (corr. +0,342) ; le nul —
> **30** permutations de l'appariement d'entraînement — vaut **0,00136 ± 0,00016** (max 0,00171) ;
> l'observé est **8,7× le maximum du nul**, **p = 0,032** (la résolution de 30 permutations). Le
> hasard du retrieval (1/6 000) vaut 0,00017 : le nul est 8× le hasard (la structure des comptes),
> l'observé 87×.
> **Dispositif** : `tools/ridge_permutation_30k.py` ; le jeu caché `work/lexique-v14/` (empreinté) ;
> le découpage 80/20 (graine 0) ; 30 permutations.
> **Contrôles** : le nul au-dessus du hasard mais loin sous l'observé ; la corrélation de l'observé
> (+0,342) cohérente avec les 5 folds.
> **JSON** : [`ridge-permutation-30k.json`](ridge-permutation-30k.json) · **Outil** :
> [`../tools/ridge_permutation_30k.py`](../tools/ridge_permutation_30k.py) · **Contexte** :
> [`rapport-lexique-consolide.md`](rapport-lexique-consolide.md).

## Les résultats

| mesure | valeur |
|---|---:|
| ridge observé | corr **+0,342** · MRR **0,01486** |
| nul (30 permutations) | **0,00136 ± 0,00016** (max 0,00171) |
| hasard (1/6 000) | 0,000167 |
| **p** | **0,032** |

**Lecture** : le nul, 8× le hasard, est le plancher de la structure des comptes (un ridge entraîné sur
des cibles mélangées retrouve un peu) ; l'observé, 87× le hasard et 8,7× le nul, est le signal de
l'appariement. Le contrôle de N6.3e3 (2 000 paires : 0,0256 contre 0,0158) est reproduit et renforcé
sur le jeu complet.

## Ce qui pourrait rendre cette fiche fausse

1. **30 permutations** : le p minimal est 0,032 ; 100 permutations affineraient.
2. **Un seul découpage** (80/20, graine 0) : les 5 folds donnent la stabilité du procédé.
3. **λ = 1** : choisi par les 5 folds (meilleur MRR).
4. **Le nul est au-dessus du hasard** : la structure des comptes contribue un peu ; c'est pourquoi le
   contrôle est permutationnel et non un simple 1/n.

## Verdict

- **Le ridge est significatif sur le 30 k** : 0,01486 contre 0,00136 (p 0,032).
- **Le signal est 87× le hasard** ; le nul, 8×, est sa structure.
- **La consolidation du lexique a son contrôle complet** : 5 folds, λ, transfert, permutation.
