# N2 — la porte propre : **2,6835** au 142 M q28, le prior pré-entraîné porte le gain (aléatoire 2,9612, lr 2e-4 2,8170) ; le seuil 2,5 manque de **0,1835**

> **Ligne de roadmap** : **N2** (la porte propre < 2,5) · **Date** : 2026-12-14 (pose) · **15/12** (contrôles)
> **Verdict** : ✅ **le meilleur point de la porte propre est 2,6835** en validation (test **2,7368**)
> — **−0,1021** sous la référence 2,7856, **36 %** de l'écart au seuil 2,5 comblé ; il reste
> **0,1835**. Les **contrôles du 15/12** disent d'où vient le gain : à architecture égale (142 M),
> le **142 M aléatoire** fait **2,9612** (+0,2777 par rapport au q28) et le **142 M lr 2e-4** fait
> **2,8170** (+0,1335) ; le **34 M lr 1e-4** fait **2,7551** (+0,0716), le **73 M aléatoire**
> **2,8533**, le **73 M init palier 1** **2,9303**. **Le gain vient du prior q28 + lr 1e-4**, pas de
> la taille seule ; la capacité aléatoire (73 M ou 142 M) ne bat pas le 34 M à lr 1e-4. Tous les
> bras sont **déterministes** (`val == val_bis`), la **permutation** est sensible (725–3 328 > 100),
> le test est au-dessus du val ; `porte-n2.sh --mode mesure` ne pose aucun seuil (code 0).
> **Dispositif** : `work/n2ac/entrainer_rope.py` (RoPE, seq = window 512, lot 8, graine 1,
> 8 000 pas = 33 Mo vus ; lr 1e-4 sauf mention) ; `tools/porte-n2.sh <pt> --mode mesure --json …`
> (mètre RoPE L 1 024, 8 lots × 16 fenêtres, canal fourni) et `work/n2ac/eval_longueurs.py --rope`
> pour la courbe ; corpus `data/corpus_propre` (train 3 244 858 o, val/test 180 224 o, sha256
> épinglés).
> **Contrôles négatifs** : 34 M lr 1e-4 (lr), 73 M aléatoire (capacité), 73 M init palier 1 (prior),
> **142 M aléatoire** (taille vs prior), **142 M lr 2e-4** (lr sur q28), permutation des octets
> (graine 0), deux exécutions du val.
> **Ce qui pourrait le rendre faux** : **une graine** ; **lr non balayé** au-delà de 1e-4/2e-4 ;
> taille, pré-entraînement et budget de pré-entraînement (q28 100 k pas, palier 1 30 k) restent
> **confondus** ; `corpus_propre` est **3,24 Mo** (8 000 pas = 33 Mo vus ≈ 10 époques) ; le seuil
> **< 2,5 n'est pas atteint** (**0,1835** restant) ; le meilleur checkpoint vit dans `work/` et
> n'est pas épinglé dans `tools/porte-n2.sh` (référence 2,7856 conservée).
> **JSON** : [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json) · **Fiche amont** :
> [`rapport-n2-porte-propre.md`](rapport-n2-porte-propre.md) (2,7856, 3 nov) · **Porte** :
> [`../tools/porte-n2.sh`](../tools/porte-n2.sh) · **Corpus** :
> [`corpus-propre.json`](corpus-propre.json).

## 1. La question

La porte propre de N2 est **PPL < 2,5** sur `data/corpus_propre` (val 180 224 o, tenue à l'écart,
sha256 épinglés). La référence publiée était **2,7856** (34 M `propre512-8k`, RoPE, fenêtre 512,
init `base-wiki-45m`, lr 3e-4, 8 000 pas = 33 Mo vus), soit **0,2856** au-dessus du seuil. Le
14/12 a testé la **capacité** et le **prior pré-entraîné** ; le 15/12 a ajouté les **contrôles
142 M** (aléatoire, lr 2e-4) pour séparer taille, pré-entraînement et lr.

## 2. Le dispositif

| bras | params | init | lr | pas | durée | rôle |
|---|---:|---|---:|---:|---:|---|
| **référence** `propre512-8k` | 34 301 224 | `base-wiki-45m.pt` | **3e-4** | 8 000 | 26 min | le chiffre publié 2,7856 (3 nov) |
| `34m_lr1e4` | 34 301 224 | `base-wiki-45m.pt` | **1e-4** | 8 000 | 1 512 s | contrôle lr |
| `73m` | 73 366 568 | `mix1024-100m-palier1.pt` | 1e-4 | 8 000 | 2 846 s | prior palier 1 |
| `73m_random` | 73 366 568 | aléatoire | 1e-4 | 8 000 | 2 735 s | capacité seule (73 M) |
| **`142m`** | **141 935 400** | **`work/nuit-26-11/q28.pt`** | **1e-4** | 8 000 | 5 476 s | **le candidat q28** |
| **`142m_random`** (15/12) | 141 935 400 | aléatoire | 1e-4 | 8 000 | 5 426 s | **contrôle taille/prior** |
| **`142m_lr2`** (15/12) | 141 935 400 | `q28.pt` | **2e-4** | 8 000 | 4 540 s | **contrôle lr** |

Tous : RoPE, **seq 512 = window 512**, lot 8, graine 1, **8 000 pas = 33 Mo vus** (le budget de
`propre512-8k`), corpus `data/corpus_propre/train.txt` + `train.canal`. Mesure :
`tools/porte-n2.sh <pt> --mode mesure --json …` (mètre `work/n2ac/eval_longueurs.py --rope`,
**8 lots × 16 fenêtres**, canal fourni, **L 1 024**) et courbe `eval_longueurs.py --rope
--longueurs 128,256,512,1024 --val data/corpus_propre`. `--mode mesure` : **aucun seuil appliqué**.

## 3. Les résultats (val 1 024, mètre de la porte)

| bras | val 1 024 | test 1 024 | permuté (graine 0) | val = val_bis | manque à 2,5 | écart à la réf. 2,7856 |
|---|---:|---:|---:|:---:|---:|---:|
| référence `propre512-8k` (lr 3e-4) | 2,7856 | 2,8566 | 1 636,11 | oui | 0,2856 | — |
| `34m_lr1e4` | 2,7551 | 2,7773 | 1 084,41 | oui | 0,2551 | −0,0305 |
| `73m` (init palier 1) | 2,9303 | 2,9484 | 724,58 | oui | 0,4303 | +0,1447 |
| `73m_random` | 2,8533 | 2,8886 | 907,78 | oui | 0,3533 | +0,0677 |
| **`142m` (init q28, lr 1e-4)** | **2,6835** | **2,7368** | **2 113,03** | oui | **0,1835** | **−0,1021** |
| `142m_random` (15/12) | 2,9612 | 3,0551 | 1 586,57 | oui | 0,4612 | +0,1756 |
| `142m_lr2` (init q28, lr 2e-4) | 2,8170 | 2,8876 | 3 328,38 | oui | 0,3170 | +0,0314 |

**La courbe de longueur** (val, 128 / 256 / 512 / 1 024 octets) :

| bras | 128 | 256 | 512 | 1 024 |
|---|---:|---:|---:|---:|
| référence `propre512-8k` | 2,9726 | 2,8988 | 2,8443 | 2,7856 |
| `34m_lr1e4` | 2,9213 | 2,8305 | 2,7986 | 2,7551 |
| `73m` (init palier 1) | 3,1018 | 3,0096 | 2,9735 | 2,9303 |
| `73m_random` | 3,0203 | 2,9389 | 2,8993 | 2,8533 |
| **`142m` (init q28)** | **2,8610** | **2,7666** | **2,7323** | **2,6835** |
| `142m_random` | 3,0810 | 3,0078 | 3,0059 | 2,9612 |
| `142m_lr2` | 2,9993 | 2,9083 | 2,8804 | 2,8170 |

**Les contrôles** : chaque bras est **déterministe** (deux exécutions du val : chiffres égaux) ;
la **permutation** des octets de validation (graine 0, même canal) donne 725–3 328, très au-dessus
de 100 ; le **test est au-dessus du val** pour tous ; les sept JSON `porte-n2 --mode mesure`
sortent **code 0**, sans anomalie. Le corpus propre est intact (sha256 val `d9ffb0bb…`, test
`566d467e…`).

## 4. Ce que les contrôles disent (15/12)

1. **Le prior q28 porte le gain, pas la taille** : à architecture égale 142 M, `142m_random`
   fait **2,9612** contre **2,6835** pour l'init q28 — **−0,2777** par le seul pré-entraînement.
   La capacité aléatoire est même **pire** que le 73 M aléatoire (2,8533) et que le 34 M à lr 1e-4
   (2,7551).
2. **Le lr compte** : `142m_lr2` (2e-4) fait **2,8170**, soit **+0,1335** de plus que lr 1e-4
   sur la même init — et +0,0619 de plus que le 34 M à lr 1e-4. Le lr 1e-4 (celui de la recette
   palier 1/q28) est le meilleur des deux testés.
3. **Le prior palier 1 nuit** : le 73 M init palier 1 fait **2,9303**, pire que le 73 M aléatoire
   (2,8533) et que la référence 34 M (2,7856) — un prior de résumés Wikipédia ne transfère pas à
   `corpus_propre`.
4. **Le lr paie aussi sur le 34 M** : 2,7551 à lr 1e-4 contre 2,7856 à lr 3e-4 (**−0,0305**) ;
   une partie du chiffre publié était du lr.

## 5. Ce que ça change

1. **Nouveau meilleur : 2,6835** (test 2,7368), seuil 2,5 manqué de **0,1835** (contre 0,2856) —
   **36 %** de l'écart comblé. **Décomposition** : +0,2777 pour le prior q28 (vs aléatoire), +0,1335
   pour lr 1e-4 (vs 2e-4) ; le reste tient au corpus et à la recette.
2. **La règle d'arrêt du plan** (≤ 2,65 → 12 k pas) n'a **pas** déclenché : 2,6835 > 2,65. Le
   levier suivant nommé est un **corpus propre plus large** (3,24 Mo ≈ 10 époques) — pas plus de
   pas sur le même corpus.
3. **La porte propre < 2,5 reste ouverte** à **0,1835** ; le checkpoint `142m_rope_8k.pt` n'est pas
   épinglé dans `tools/porte-n2.sh` (la référence 2,7856 y reste pour la non-régression).

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Une graine** (1) : pas de barre d'erreur ; les écarts de 0,03–0,10 sont de l'ordre observé
   ailleurs.
2. **Taille, pré-entraînement et budget de pré-entraînement confondus** : pas de contrôle 142 M
   avec un prior de même budget que q28 ; le contrôle aléatoire isole le pré-entraînement, pas la
   taille.
3. **Le lr n'est pas balayé** au-delà de 1e-4/2e-4 sur le 142 M ; 5e-5 ou 3e-4 ne sont pas testés.
4. **`corpus_propre` est petit** (3,24 Mo, 8 000 pas = 33 Mo vus ≈ 10 époques) : la val est
   disjointe (0 % de fuite, sha256 épinglés) mais la marge est mince.
5. **Le seuil 2,5 n'est pas appliqué** (`--mode mesure`) : la fiche ne prétend pas la porte
   atteinte, **0,1835** reste.
6. **Le meilleur checkpoint est dans `work/`** (non suivi, 568 Mo) : il n'est pas épinglé ; un
   clone neuf ne le rejoue pas.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json) | les 6 bras (params, init, lr, mesures, courbes, sha256), la référence 2,7856, les limites |
| [`rapport-n2-porte-propre.md`](rapport-n2-porte-propre.md) | la fiche de la porte à 2,7856 (3 nov) |
| [`../tools/porte-n2.sh`](../tools/porte-n2.sh) | le mètre de la porte (`--mode mesure`) |

```bash
# exemples de bras (scripts complets : work/n2-clean-nuit/chaine.sh, non suivi)
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n2ac/entrainer_rope.py \
  --corpus data/corpus_propre/train.txt --canal data/corpus_propre/train.canal \
  --seq 512 --window 512 --lot 8 --lr 1e-4 --graine 1 --dim 896 --expert-hidden 896 \
  --init work/nuit-26-11/q28.pt --pas 8000 \
  --sortie work/n2-clean-nuit/142m_rope_8k.pt --drvm work/n2-clean-nuit/142m_rope_8k.drvm
bash tools/porte-n2.sh work/n2-clean-nuit/142m_rope_8k.pt --mode mesure \
  --json work/n2-clean-nuit/mesure-142m.json
~/gpu-env/bin/python work/n2ac/eval_longueurs.py work/n2-clean-nuit/142m_rope_8k.pt \
  --longueurs 128,256,512,1024 --rope --val data/corpus_propre
```

## 8. Verdict

- **Meilleur point : 2,6835** (test 2,7368), **−0,1021** sous 2,7856, **36 %** de l'écart comblé ;
  **il reste 0,1835** avant 2,5.
- **Le gain vient du prior q28 + lr 1e-4** : `142m_random` **2,9612**, `142m_lr2` **2,8170**,
  `34m_lr1e-4` **2,7551**, `73m_random` **2,8533**, `73m` palier 1 **2,9303**.
- **Capacité seule : non** (142 M aléatoire 2,9612) ; **lr 2e-4 : non** (2,8170) ; **prior palier 1 :
  non** (2,9303).
- **Prochain levier nommé** : corpus propre plus large ; la porte reste ouverte à **0,1835**.
