# Le chef non linéaire — le MLP n'ajoute rien, et sa corrélation est nulle

> **Ligne de roadmap** : **N6.3b3** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ❌ **le chef non linéaire ne paie pas.** Sur les **2 000** paires dont les états sont
> sauvés (lecture `mots`, les **mêmes 5 folds** que N6.3b2), un MLP numpy **384→64→14** (ReLU, Adam,
> 300 époques, poids décroissants) donne un MRR **0,0193 ± 0,0037** contre **0,0183 ± 0,0009** pour
> le ridge linéaire — **+0,0011 ± 0,0033**, dans le bruit des folds, gagnant dans **2/5** seulement.
> Et le diagnostic décisif : sa **corrélation centrée est −0,006** (le ridge +0,105, le lexique
> +0,162). **Le MLP n'apprend pas le profil des atomes** ; il apprend une prédiction lisse dont le
> MRR n'est pas une preuve (son **nul**, cibles d'entraînement mélangées, vaut 0,0175 ± 0,0041 —
> il recouvre l'observé).
> **Dispositif** : `tools/chef_v14_mlp.py` ; les états `work/nuit-27-11/etats-2k.npz` (`Z_mots`,
> `Y`) ; les 5 folds de `chef_v14_folds.py` (graine 0) ; quatre lectures : le **lexique**, le
> **ridge** (ACP 20 + λ 10 sur `Z_mots`), le **MLP**, et le **MLP sur cibles mélangées**.
> **Contrôles** : les 5 folds (l'écart-type), le nul (cibles mélangées), et la **corrélation
> centrée** — le seul indicateur qui ne se laisse pas berner par une prédiction lisse.
> **Ce qui pourrait le rendre faux** : 2 000 paires (un sous-ensemble) ; les hyperparamètres du MLP
> sont **fixés** (H 64, 300 époques, pas d'arrêt précoce) ; le nul a une **forte variance** ; le
> MLP est en numpy (torch absent) ; et la cible est le signal anglais.
> **JSON** : [`chef-v14-mlp.json`](chef-v14-mlp.json) · **Outil** :
> [`../tools/chef_v14_mlp.py`](../tools/chef_v14_mlp.py) · **Lectures** :
> [`rapport-chef-v14-lectures.md`](rapport-chef-v14-lectures.md).

## 1. La question

N6.3b2 a montré que la lecture `mots` (l'état aux fins de mots) est la meilleure des quatre, et la
validation 5 folds a tempéré son avantage sur `z`. N6.3b3 pose la question qui reste : **un chef non
linéaire sur cette lecture bat-il le ridge linéaire et le lexique ?** Torch n'étant pas installé, le
MLP est en **numpy** (Adam, ReLU, poids décroissants) — sans dépendance lourde.

## 2. Les résultats

| lecture | MRR moyen | écart-type | corr. centrée |
|---|---:|---:|---:|
| **lexique** (les mots) | **0,0262** | 0,0027 | **+0,162** |
| ridge (linéaire sur `Z_mots`) | 0,0183 | **0,0009** | **+0,105** |
| **MLP** (384→64→14) | 0,0193 | 0,0037 | **−0,006** |
| nul (MLP, cibles mélangées) | 0,0175 | 0,0041 | — |

**Trois lectures.**

1. **Le MRR ne tranche pas** : MLP 0,0193 ± 0,0037 contre ridge 0,0183 ± 0,0009 ; l'écart apparié
   +0,0011 ± 0,0033, gagnant dans **2/5** folds. C'est un **match nul**, pas une victoire.
2. **La corrélation tranche** : le MLP a une corrélation centrée de **−0,006** — il ne suit pas le
   profil des atomes. Le ridge, lui, suit (+0,105) ; le lexique mieux (+0,162). Le MRR du MLP est
   donc porté par la **structure lisse** de ses prédictions (comme le montre son nul), pas par le
   sens.
3. **Le nul recouvre l'observé** : 0,0175 ± 0,0041 contre 0,0193 ± 0,0037. Un contrôle qui recouvre
   l'observé n'est pas un contrôle : c'est le signe que la métrique seule ne suffit pas ici.

## 3. La leçon

**Ce n'est pas la non-linéarité qui manque, c'est le signal.** La lecture `mots` porte un signal
**linéaire faible** (le ridge, corr +0,105) ; ajouter de la capacité (64 unités cachées, 300 époques)
n'extrait pas les atomes — le MLP apprend la moyenne conditionnelle lisse et perd le profil. La
prochaine lecture à tester n'est pas « un plus gros MLP », c'est **une autre lecture** : par token
(chaque position, pas la fin de mot), ou un **pooling appris** (attention), ou un **modèle plus
grand** (N5, gelé).

**La composition ne dépend pas de ce chef** : N6.6e tourne avec l'instrument (le décomposeur). Le
chef `v14` reste un **chantier ouvert**, et ce négatif dit où il ne faut pas chercher.

## 4. Ce qui pourrait rendre cette fiche fausse

1. **Les hyperparamètres sont fixés** : H 64, 300 époques, λ… un autre réglage (H 256, arrêt
   précoce, dropout) pourrait changer le résultat ; le négatif vaut pour ce réglage.
2. **2 000 paires** : un sous-ensemble du corpus 30 k ; plus de données pourraient aider le MLP
   (mais le ridge, avec les mêmes 2 000, fait mieux en corrélation).
3. **Le nul est bruité** : 0,0175 ± 0,0041 (la variance entre folds) ; il recouvre l'observé, ce qui
   affaiblit le MRR comme preuve — c'est justement la conclusion.
4. **Le MLP est en numpy** : une implémentation torch (avec l'arrêt précoce et la régularisation
   adaptée) pourrait faire mieux ; ce n'est pas testé.
5. **La cible** : la signature anglaise du décomposeur ; son bruit est partagé par les quatre
   lectures.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/chef_v14_mlp.py`](../tools/chef_v14_mlp.py) | le MLP numpy, les 5 folds, les quatre lectures, le nul |
| [`chef-v14-mlp.json`](chef-v14-mlp.json) | les MRR et corrélations par fold |
| [`rapport-chef-v14-lectures.md`](rapport-chef-v14-lectures.md) | les quatre lectures (N6.3b2) |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | le lexique (le plafond de l'instrument) |

Reproduction :

```bash
python3 tools/chef_v14_mlp.py --folds 5 --epochs 300
```

## 6. Verdict

- **Le MLP ne bat pas le ridge** : +0,0011 ± 0,0033, 2/5 folds — un match nul.
- **Sa corrélation est nulle** (−0,006) : il n'apprend pas le profil des atomes, et son nul recouvre
  son observé. Le MRR seul aurait menti.
- **Le signal de la lecture `mots` est linéaire et faible** ; la capacité ne l'extrait pas.
- **La suite n'est pas un plus gros MLP** : une autre lecture (par token, pooling appris) ou un
  modèle plus grand.
