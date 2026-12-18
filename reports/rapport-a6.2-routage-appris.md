# A6.2 — routage appris avec le coût de flux : ÷2 d'experts routés au mieux sur le petit MoE local, pas de run 30B

> **En une ligne** : sur `work/n2h/base-propre.drvm` (6 blocs, 8 experts, top-2,
> 47,28 Mo), une politique linéaire apprise par bloc à partir de l'**état d'entrée
> du routeur + position** retrouve le routage oracle à **99,3 % (top-1)** et
> **99,6 % (recouvrement top-2)** ; au budget **k = 1 expert/jeton/bloc**, elle
> divise le flux d'experts routés par **2** face au top-2 existant et par **8**
> face au dense (**4 658 688 o/jeton** contre **9 317 376** et **37 269 504**),
> avec une perplexité de test **32,30** contre **32,39** pour l'oracle top-1 et
> **35,99** pour l'oracle top-2. **La porte « qualité égale, coût ÷10 » n'est pas
> atteinte** (÷2 vs le routeur existant), et **aucun run 30B n'a été relancé** :
> le 30B reste dérivé des fiches A6.2.
>
> **Ligne de roadmap** : A6.2 · **Date** : 2026-12-18 · **JSON** :
> [`a6.2-routage-appris.json`](a6.2-routage-appris.json) · **Outil** :
> [`tools/a62_routage_appris.py`](../tools/a62_routage_appris.py) · **Tests** :
> [`tools/tests/test_a62_routage_appris.py`](../tools/tests/test_a62_routage_appris.py).

## 1. Le dispositif exact

**Modèle local** : `work/n2h/base-propre.drvm` (DRVM v0 `drave-n0`), **47 278 428 o**,
11,8 M paramètres, **6 blocs**, `d_model` 224, **8 experts**, **top-2**, `expert_hidden`
288, 4 têtes, fenêtre 256, `kwta` 0,25, sortie bytes (vocab 256). Aucun gros GGUF
(137 Go ou 18,56 Go) n'est ouvert.

**Corpus** : `data/corpus_en_val.txt` (2 032 162 o), fenêtres contiguës de **128 octets**,
trois tranches **disjointes** (`fuite = 0 o`, vérifiée par `verifier_splits`) :

| tranche | offsets octets | jetons | usage |
|---|---|---:|---|
| train | 0 .. 2 048 | 2 048 | entraînement des politiques |
| dev | 10 000 .. 10 512 | 512 | choix de la régularisation L2 |
| test | 20 000 .. 21 024 | 1 024 | fidélité + perplexité (jamais lu à l'entraînement) |

**Features d'entrée** (collectées jeton par jeton, bloc par bloc, sur la trajectoire
du routeur oracle) :

- `etat` : **état d'entrée du routeur** (sortie de LayerNorm avant FFN, 224 dims) +
  position normalisée → **225 dims** ;
- `surface` : **octet courant one-hot** (256) + position normalisée → **257 dims**
  (contrôle : le routage est-il prévisible sans l'état ?).

**Politique apprise** : régression softmax **linéaire par bloc** (8 classes),
distillée des logits du routeur existant (`softmax(logits_routeur)`), Adam pleine
passe, 250 époques, lr 0,05, L2 choisie sur dev entre `1e-4` et `1e-2` (retenu
`1e-4` pour les deux jeux), graine 20261218, CPU. Budget de flux **k = 1 ou 2**
experts par jeton et par bloc (k = 8 = dense).

## 2. Coût de flux dérivé (formule paramétrée, aucune constante en dur)

Source : table des tenseurs du manifeste DRVM, tranches propres aux experts
`gate.weight`, `gate.bias`, `up.weight`, `up.bias`, `down.weight`, divisées par
`n_experts = 8` :

- **776 448 o par expert et par bloc** (6 blocs → **4 658 688 o** par expert et
  par jeton) ;
- octets partagés (routeur + `down.bias`) : **48 576 o/jeton**, hors flux routé ;
- **k = 1** : 4 658 688 o/jeton = **596 312 064 o par passe de 128** (12,61× le fichier) ;
- **k = 2** (oracle top-2) : 9 317 376 o/jeton = **1 192 624 128 o par passe de 128**
  (25,23× le fichier) ;
- **dense** (8 experts) : 37 269 504 o/jeton = **4 770 496 512 o par passe de 128**
  (100,90× le fichier).

La formule `flux(k) = k × Σ_blocs E_bloc` est vérifiée exactement par les tests sur
deux configurations synthétiques différentes ; aucune constante de `base-propre`
n'apparaît dans le code. **Ce flux est dérivé du manifeste**, pas compté par un
compteur moteur de lectures d'octets.

## 3. A/B honnête : qualité et flux

Fidélité = accord au routage oracle, **teacher-forced** sur les états du test
(1 024 jetons × 6 blocs). Perplexité = **boucle fermée** (routage substitué pendant
la passe avant, 1 024 jetons de test, 1 016 positions notées) ; ΔNLL apparié vs
`oracle_top2`, IC bootstrap 95 % (1 000 tirages).

| régime | k | flux experts o/jeton | ÷ dense | top-1 | recouv. top-2 | PPL test | ΔNLL vs oracle_top2 [IC95] |
|---|---:|---:|---:|---:|---:|---:|---|
| oracle_top2 (routeur existant) | 2 | 9 317 376 | 4,00 | 1,000 | 1,000 | 35,99 | 0 (référence) |
| oracle_top1 | 1 | 4 658 688 | 8,00 | 1,000 | 0,500 | 32,39 | −0,1052 [−0,1817 ; −0,0315] |
| **appris_etat_top2** | 2 | 9 317 376 | 4,00 | **0,993** | **0,996** | 35,44 | −0,0153 [−0,0349 ; +0,0035] |
| **appris_etat_top1** | 1 | **4 658 688** | **8,00** | **0,993** | 0,500 | **32,30** | −0,1082 [−0,1808 ; −0,0362] |
| appris_surface_top2 | 2 | 9 317 376 | 4,00 | 0,381 | 0,517 | 33,89 | −0,0601 [−0,1359 ; +0,0100] |
| appris_surface_top1 | 1 | 4 658 688 | 8,00 | 0,381 | 0,299 | 32,78 | −0,0934 [−0,1742 ; −0,0061] |
| random_top2 | 2 | 9 317 376 | 4,00 | 0,118 | 0,242 | 35,29 | −0,0196 [−0,1225 ; +0,0791] |
| random_top1 | 1 | 4 658 688 | 8,00 | 0,118 | 0,121 | 38,23 | +0,0606 [−0,0470 ; +0,1639] |
| majorite_top2 | 2 | 9 317 376 | 4,00 | 0,226 | 0,375 | 33,11 | −0,0832 [−0,1779 ; +0,0095] |
| majorite_top1 | 1 | 4 658 688 | 8,00 | 0,226 | 0,193 | 35,00 | −0,0278 [−0,1382 ; +0,0836] |
| fixe_top2 | 2 | 9 317 376 | 4,00 | 0,183 | 0,303 | 30,81 | −0,1553 [−0,2622 ; −0,0608] |
| fixe_top1 | 1 | 4 658 688 | 8,00 | 0,183 | 0,173 | 36,11 | +0,0033 [−0,1041 ; +0,1010] |
| dense (8 experts) | 8 | 37 269 504 | 1,00 | 0,183* | 1,000* | 51,09 | +0,3505 [+0,2367 ; +0,4550] |

\* Pour `dense`, la « fidélité top-1 » n'a pas de sens (le premier index est toujours
0) et le recouvrement top-2 vaut 1 trivialement : le dense lit tous les experts,
mais paie **4×** le flux du top-2.

**Lecture honnête** :

1. **Le routage appris sur l'état fonctionne** : 0,993 de top-1 et 0,996 de
   recouvrement top-2, au-dessus de toutes les baselines (majorité 0,226, fixe
   0,183, aléatoire 0,118). Les features `surface` seules (0,381) montrent que
   l'octet+position porte un peu d'information, mais **l'état est nécessaire**.
2. **Gain de flux** : au budget k = 1, le flux experts est divisé par **2** contre
   le routeur existant top-2 et par **8** contre le dense, avec une fidélité top-1
   de 0,993 et une perplexité 32,30 (oracle top-1 : 32,39 ; oracle top-2 : 35,99).
   Le budget k = 2 de la politique apprise ne réduit **rien** (même flux que
   l'oracle top-2).
3. **Pourquoi la perplexité baisse à k = 1** : dans ce modèle, le masque d'experts
   ne pondère pas le mélange par les poids de routage ; retirer le 2e expert change
   la somme et **améliore** la NLL ici (même l'oracle top-1 fait −0,105 vs top-2,
   et `fixe_top2` fait −0,155 : la perplexité n'est pas un oracle de qualité
   parfait sur ce petit modèle). Le dense, lui, **dégrade** fortement (+0,351 NLL,
   PPL 51,09). On ne lit donc pas « k = 1 gagne en qualité » : on lit « qualité
   mesurée égale ou légèrement meilleure sur ce test de 1 024 jetons, avec un
   flux divisé par 2 ; aucune garantie au-delà de ce modèle ».
4. **La porte A6.2 (÷10, qualité égale) n'est pas franchie** : ÷2 au mieux face au
   routeur existant, pas ÷10. Le résultat est **positif sur le flux mais partiel
   et local** ; il ne prétend rien sur le 30B.

## 4. Contrôles négatifs

| contrôle | résultat |
|---|---|
| split disjoint | `fuite = 0 o` (offsets 0/2 048, 10 000/10 512, 20 000/21 024 ; SHA-256 des trois tranches distincts) |
| étiquettes permutées (mêmes features état) | top-1 **0,1815** (vs 0,993), recouvrement 0,3225, ensemble top-2 0,0690 |
| aléatoire (graine fixe) | top-1 0,1175 ; top-1 PPL 38,23 |
| majorité (fréquence train) | top-1 0,2261 ; PPL 35,00 |
| top-k fixe [0] / [0,1] | top-1 0,1825 ; PPL 36,11 / 30,81 |
| dense | même flux ×4 que top-2, PPL 51,09, ΔNLL +0,3505 [+0,2367 ; +0,4550] |
| budgets | budget 1 : `appris_etat_top1`, `oracle_top1`, `random_top1`… **RESPECTE** ; `oracle_top2`, `appris_etat_top2`, `dense`… **NON_RESPECTE** ; budget 2 : seul `dense` **NON_RESPECTE** |
| refus nommés | entrée test état → `ACCEPTE` ; NaN → `REFUS_NAN` ; mauvaise dimension → `REFUS_DIMENSION` ; norme > 50,589 (max train 16,863) → `HORS_DOMAINE_NORME` ; octet 0 jamais vu en train → `HORS_DOMAINE_BYTE_INCONNU` |
| hors domaine réel (français) | `data/corpus_fr_val.txt`, 256 o / 2 séquences : état accepté, fidélité top-1 0,9896, recouvrement 0,9954, PPL 3,5056 vs oracle 3,4833 (**PPL non comparable entre corpus**) ; surface refusée `HORS_DOMAINE_BYTE_INCONNU` |
| déterminisme | réentraînement identique bloc 0 : écart max **0,0** ; deux exécutions CLI complètes donnent le même JSON hors `duree_mesure_s` |
| JSON strict | `allow_nan=False`, `NaN`/`Infinity` refusés par `json_strict` (testé) |
| aucune constante inventée | formule de flux paramétrée et testée sur deux configurations ; octets issus du manifeste ; aucun 30B relancé |

**Trace externe 30B** : `work/flux-a6.2/routage30.txt` (8 jetons × 8 experts,
couche 0) comptée : **64 choix**, **43 experts distincts**, expert 14 le plus
fréquent (**7/64 = 10,94 %**). C'est **hors** entraînement et hors A/B : trop
petite et sans features d'état dans la trace.

## 5. Limites (ce qui pourrait rendre cela faux)

- **Petit modèle local** (`base-propre.drvm`, 8 experts, top-2) : les octets/jeton
  (4,66 Mo à k = 1) ne sont **pas** ceux du 30B (128 experts, top-8, **1,097 Go/jeton**
  dérivé, 210,6 Go par passe de 192 dans [`rapport-flux-a6.2.md`](rapport-flux-a6.2.md)).
  **Aucun run 30B** n'a été fait ; les chiffres 30B ci-dessus sont des rappels
  dérivés de la fiche A6.2.
- **Un seul corpus, une seule graine, 1 024 jetons de test** : les IC bootstrap
  portent sur les jetons, pas sur les corpus ; la perplexité de ce petit modèle
  varie peu avec des routages très différents (fixe/majorité proches de l'oracle),
  donc la NLL n'est pas un juge de qualité très sensible ici.
- **Features teacher-forced** : la fidélité est mesurée sur les états de la
  trajectoire oracle ; la perplexité, elle, est en boucle fermée (les états
  dérivent sous la politique). Les deux ne mesurent pas la même chose.
- **Flux dérivé, pas compté** : `E_bloc` vient du manifeste (découpage des matrices
  `gate`/`up`/`down` partagées en 8 tranches), pas d'un compteur d'octets lu par
  le moteur ; routeur partagé, `down.bias` et activations sont exclus du flux routé.
- **Architecture différente du 30B** : ici les experts sont des tranches de
  matrices partagées, pas des fichiers d'experts séparés comme dans Qwen3-30B-A3B ;
  le résultat « k = 1 suffit » est propre à ce petit modèle et ne se transpose pas
  sans mesure.
- **La perplexité plus basse à k = 1** est une observation sur ce dispositif
  (masque sans poids de routage, 1 024 jetons) ; ne pas la lire comme « un expert
  vaut mieux que deux » en général.

## 6. Prochaine action

1. **Rejouer le même banc sur un MoE local plus grand** (p. ex. `work/nuit-26-11/q28.drvm`
   ou Qwen3-30B-A3B si un run dédié est décidé), avec un **compteur d'octets par
   expert côté moteur** au lieu d'une dérivation du manifeste.
2. **Features bon marché réelles** (sortie du bloc précédent, position, identifiant)
   contre le routeur existant à budget k = 1 et k = 2, sur plusieurs corpus et
   plusieurs graines ; c'est la seule façon de savoir si le ÷2 observé ici tient
   avec le flux du 30B (1,097 Go/jeton).

## 7. Fichiers et commandes

```sh
# mesure complète (~22 s) et JSON strict
python3 tools/a62_routage_appris.py --mesure --json reports/a6.2-routage-appris.json
# tests rapides (<9 s, fixture synthétique + CLI bornée en tmpdir)
python3 -m unittest tools.tests.test_a62_routage_appris -v
```

- [`tools/a62_routage_appris.py`](../tools/a62_routage_appris.py) — collecte, politiques,
  flux, A/B, contrôles, CLI `--mesure`.
- [`tools/tests/test_a62_routage_appris.py`](../tools/tests/test_a62_routage_appris.py) —
  8 tests, **8,7 s** : formule de flux, budgets, apprentissage/déterminisme/permutation,
  fidélité, splits, refus, JSON strict, CLI bornée (tmpdir).
- [`reports/a6.2-routage-appris.json`](a6.2-routage-appris.json) — résultats complets.
