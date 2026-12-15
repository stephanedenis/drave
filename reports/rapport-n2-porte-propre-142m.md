# N2 — la porte propre au 142 M q28 : **2,6835** en validation (test 2,7368), nouveau meilleur ; le seuil 2,5 manque de **0,1835**

> **Ligne de roadmap** : **N2** (la porte propre < 2,5) · **Date** : 2026-12-14
> **Verdict** : ✅ **le meilleur point de la porte propre baisse de 2,7856 à 2,6835** (test
> **2,7368** contre 2,8566) — **−0,1021** en validation, soit **36 %** de l'écart au seuil 2,5
> comblé (il reste **0,1835**). Le gain vient du **142 M q28** initialisé sur son pré-entraînement
> (`work/nuit-26-11/q28.pt`, 141 935 400 params), affiné en **RoPE, fenêtre 512, 8 000 pas
> (33 Mo vus), lr 1e-4** sur `data/corpus_propre` : **2,8610 / 2,7666 / 2,7323 / 2,6835** à
> 128 / 256 / 512 / 1 024 octets (référence `propre512-8k` : 2,9726 / 2,8988 / 2,8443 / 2,7856).
> Les contrôles disent **d'où ne vient pas le gain** : le **34 M à lr 1e-4** fait **2,7551**
> (mieux que 2,7856 : le lr paie **−0,0305**, mais reste 0,0716 au-dessus du 142 M) ; la
> **capacité seule** (73 M à init aléatoire) donne **2,8533**, ≈ la saturation déjà mesurée
> (34 M aléatoire : 2,8662) ; le **73 M initialisé palier 1** fait **2,9303**, **pire** que
> l'init aléatoire — ce prior-là nuit sur ce corpus. Tous les bras sont **déterministes**
> (`val == val_bis`), la **permutation** est sensible (724–2 113 > 100), le test est au-dessus du
> val ; `porte-n2.sh --mode mesure` ne pose aucun seuil (code 0, aucune anomalie).
> **Dispositif** : `work/n2ac/entrainer_rope.py` (RoPE, `--init`, seq = window 512, lot 8,
> graine 1, 8 000 pas = 33 Mo vus, lr 1e-4 pour les 4 bras) ; `tools/porte-n2.sh <pt> --mode
> mesure --json …` (le mètre RoPE à 1 024 o, 8 lots × 16 fenêtres, canal fourni) et
> `work/n2ac/eval_longueurs.py --rope` pour la courbe ; corpus `data/corpus_propre` (train
> 3 244 858 o, val/test 180 224 o, sha256 épinglés par la porte).
> **Contrôles négatifs** : 34 M lr 1e-4 (isole le lr), 73 M aléatoire (capacité seule), 73 M init
> palier 1 (prior palier 1), permutation des octets (graine 0, > 100), deux exécutions du val.
> **Ce qui pourrait le rendre faux** : **une graine** ; **pas de contrôle 142 M aléatoire** —
> taille et pré-entraînement restent confondus (le 73 M aléatoire suggère que la capacité seule
> ne suffit pas, mais 142 M aléatoire n'est pas mesuré) ; **lr 1e-4** pour tous les bras (la
> référence 2,7856 était à 3e-4 ; le contrôle 34 M lr 1e-4 donne 2,7551) ; `corpus_propre` est
> **3,24 Mo** (≈ 10 époques en 8 000 pas) : allonger peut mémoriser, pas apprendre ; le seuil
> **< 2,5 n'est pas atteint** — la porte reste à **0,1835** du seuil.
> **JSON** : [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json) · **Fiche amont** :
> [`rapport-n2-porte-propre.md`](rapport-n2-porte-propre.md) (2,7856, 3 nov) · **Porte** :
> [`../tools/porte-n2.sh`](../tools/porte-n2.sh) · **Corpus** :
> [`corpus-propre.json`](corpus-propre.json).

## 1. La question

La porte propre de N2 est **PPL < 2,5** sur `data/corpus_propre` (val 180 224 o, tenue à l'écart,
sha256 épinglés). Le meilleur point publié était **2,7856** (34 M `propre512-8k`, RoPE, fenêtre
512, init `base-wiki-45m`, lr 3e-4, 8 000 pas = 33 Mo vus), soit **0,2856** au-dessus du seuil. La
fiche d'amorce ([`rapport-n2-porte-propre.md`](rapport-n2-porte-propre.md) § « ce qui suit ») avait
écarté « plus de pas » (mémorisation) et la capacité aléatoire (saturée à ~2,87) et laissé deux
leviers : un **corpus plus large** ou un **modèle pré-entraîné plus fort**. Ce cycle teste le
second, et **ré-ouvre le lr** avec un contrôle à lr égal.

## 2. Le dispositif

| bras | params | init | lr | pas | durée | rôle |
|---|---:|---|---:|---:|---:|---|
| **référence** `propre512-8k` | 34 301 224 | `work/n2j/base-wiki-45m.pt` | **3e-4** | 8 000 | 26 min | le chiffre publié 2,7856 (3 nov) |
| `34m_lr1e4` | 34 301 224 | `base-wiki-45m.pt` | **1e-4** | 8 000 | 1 512 s | **contrôle lr** |
| `73m` | 73 366 568 | `work/n2ac/mix1024-100m-palier1.pt` | 1e-4 | 8 000 | 2 846 s | **prior palier 1** |
| `73m_random` | 73 366 568 | aléatoire | 1e-4 | 8 000 | 2 735 s | **capacité seule** |
| **`142m`** | **141 935 400** | **`work/nuit-26-11/q28.pt`** | 1e-4 | 8 000 | 5 476 s | **le candidat q28** |

Tous : RoPE, **seq 512 = window 512**, lot 8, graine 1, **8 000 pas = 33 Mo vus** (le budget de
`propre512-8k`), corpus `data/corpus_propre/train.txt` + `train.canal`. Mesure :
`tools/porte-n2.sh <pt> --mode mesure --json …` (mètre `work/n2ac/eval_longueurs.py --rope`,
**8 lots × 16 fenêtres**, canal fourni, **L 1 024**) et courbe `eval_longueurs.py --rope
--longueurs 128,256,512,1024 --val data/corpus_propre`. `--mode mesure` : **aucun seuil appliqué**
(le verdict est un chiffre ; le seuil 2,5 est imprimé nulle part comme contrainte).

## 3. Les résultats (val 1 024, mètre de la porte)

| bras | val 1 024 | test 1 024 | permuté (graine 0) | val = val_bis | manque à 2,5 | écart à la réf. 2,7856 |
|---|---:|---:|---:|:---:|---:|---:|
| référence `propre512-8k` (lr 3e-4) | 2,7856 | 2,8566 | 1 636,11 | oui | 0,2856 | — |
| `34m_lr1e4` | **2,7551** | 2,7773 | 1 084,41 | oui | 0,2551 | **−0,0305** |
| `73m` (init palier 1) | 2,9303 | 2,9484 | 724,58 | oui | 0,4303 | +0,1447 |
| `73m_random` | 2,8533 | 2,8886 | 907,78 | oui | 0,3533 | +0,0677 |
| **`142m` (init q28)** | **2,6835** | **2,7368** | **2 113,03** | oui | **0,1835** | **−0,1021** |

**La courbe de longueur** (val, 128 / 256 / 512 / 1 024 octets) :

| bras | 128 | 256 | 512 | 1 024 |
|---|---:|---:|---:|---:|
| référence `propre512-8k` | 2,9726 | 2,8988 | 2,8443 | 2,7856 |
| `34m_lr1e4` | 2,9213 | 2,8305 | 2,7986 | 2,7551 |
| `73m` (init palier 1) | 3,1018 | 3,0096 | 2,9735 | 2,9303 |
| `73m_random` | 3,0203 | 2,9389 | 2,8993 | 2,8533 |
| **`142m` (init q28)** | **2,8610** | **2,7666** | **2,7323** | **2,6835** |

**Les contrôles** : chaque bras est **déterministe** (deux exécutions du val : chiffres égaux) ;
la **permutation** des octets de validation (graine 0, même canal) donne 724–2 113, très au-dessus
de 100 (le mètre mesure bien l'ordre) ; le **test est au-dessus du val** pour les quatre ; les
quatre JSON `porte-n2 --mode mesure` sortent **code 0**, sans anomalie. Le corpus propre est
intact (sha256 val `d9ffb0bb…`, test `566d467e…`, conformes à `porte-n2`).

## 4. Ce que les contrôles disent

1. **Le lr paie, mais pas tout** : le 34 M à **lr 1e-4** fait **2,7551** contre 2,7856 à 3e-4
   (**−0,0305**) sur la même init et le même budget. Une partie du « 2,7856 » était donc du lr ;
   le 142 M q28 reste **0,0716** en dessous du 34 M à lr égal.
2. **La capacité seule ne suffit pas** : le **73 M à init aléatoire** donne **2,8533**, à peine
   mieux que le 34 M aléatoire déjà mesuré (2,8662, lr 3e-4) — la saturation de la capacité
   tient ; 73 M de paramètres supplémentaires sans pré-entraînement n'achètent rien.
3. **Le prior palier 1 nuit** : le 73 M initialisé sur `mix1024-100m-palier1.pt` fait **2,9303**,
   **pire** que son homologue aléatoire (2,8533) et que la référence 34 M (2,7856) — un prior
   entraîné sur des résumés Wikipédia 30 k pas ne transfère pas à `corpus_propre`.
4. **Le prior q28, lui, transfère** : le 142 M initialisé sur `q28.pt` (100 k pas, PPL 2,760 sur
   `wiki_mix`) fait **2,6835**, **0,1021** sous la référence — la meilleure valeur jamais
   mesurée sur la porte propre, à tous les longueurs (2,8610 dès 128 o contre 2,9726).

## 5. Ce que ça change

1. **Nouveau meilleur au 142 M q28** : **2,6835** (test 2,7368), seuil 2,5 manqué de **0,1835**
   (contre 0,2856). L'écart comble **36 %** de ce qui restait.
2. **Le levier n'est pas « plus de paramètres »** : c'est **un prior fort** (q28, 100 k pas) +
   **RoPE fenêtre 512** + **lr 1e-4** ; la capacité aléatoire (73 M) n'apporte rien et le prior
   palier 1 (30 k pas) dégrade. Le prochain contrôle manquant est le **142 M aléatoire à lr 1e-4**
   (pour séparer taille et pré-entraînement).
3. **La porte propre < 2,5 reste ouverte** à **0,1835** ; le checkpoint `142m_rope_8k.pt` n'est
   pas épinglé dans `tools/porte-n2.sh` (la référence 2,7856 y reste pour la non-régression) —
   ré-épingler est une décision à prendre (le meilleur chiffre vit dans `work/n2-clean-nuit/`).
4. **Pour la suite N2** : un 142 M **aléatoire** (contrôle), un balayage lr court sur 142 M
   (1e-4 vs 2e-4), et le corpus : `corpus_propre` (3,24 Mo) est à ~10 époques ; allonger sans
   corpus plus large répète la leçon « mémorisation, pas donnée ». Un corpus propre plus large
   (ou une distillation à fenêtre longue) reste le levier non essayé.

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Une graine** (1) : pas de barre d'erreur ; les écarts de 0,03–0,10 sont de l'ordre de la
   variance observée ailleurs (la graine n'est pas testée ici).
2. **Taille et pré-entraînement confondus** : pas de **142 M aléatoire** pour isoler la capacité ;
   le 73 M aléatoire (2,8533) et le 73 M palier 1 (2,9303) suggèrent que le gain vient du prior,
   pas de la taille, mais ce n'est pas une preuve pour 142 M.
3. **Le lr n'est pas balayé** pour le 142 M (1e-4 seulement ; le 34 M montre que 1e-4 vs 3e-4
   vaut 0,03) ; la référence publiée est à 3e-4.
4. **`corpus_propre` est petit** (3,24 Mo, 8 000 pas = 33 Mo vus ≈ 10 époques) : le modèle peut
   surapprendre ; la val est disjointe (0 % de fuite, sha256 épinglés) mais la marge est mince.
5. **Le seuil 2,5 n'est pas appliqué** (`--mode mesure`) ; la fiche ne prétend pas la porte
   atteinte : **0,1835** reste.
6. **Le meilleur checkpoint est dans `work/`** (non suivi, 568 Mo) : il n'est pas encore épinglé
   dans la porte ; un clone neuf ne le rejoue pas.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json) | les 4 bras (params, init, lr, mesures, courbes, sha256), la référence 2,7856, les limites |
| [`rapport-n2-porte-propre.md`](rapport-n2-porte-propre.md) | la fiche de la porte à 2,7856 (3 nov) |
| [`../tools/porte-n2.sh`](../tools/porte-n2.sh) | le mètre de la porte (`--mode mesure`) |
| [`../docs/implantation/`](../docs/implantation/) | — |

```bash
# un bras (exemple 142 M, GPU 0)
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n2ac/entrainer_rope.py \
  --corpus data/corpus_propre/train.txt --canal data/corpus_propre/train.canal \
  --seq 512 --window 512 --lot 8 --lr 1e-4 --graine 1 --dim 896 --expert-hidden 896 \
  --init work/nuit-26-11/q28.pt --pas 8000 \
  --sortie work/n2-clean-nuit/142m_rope_8k.pt --drvm work/n2-clean-nuit/142m_rope_8k.drvm
# la mesure de la porte, puis la courbe
bash tools/porte-n2.sh work/n2-clean-nuit/142m_rope_8k.pt --mode mesure \
  --json work/n2-clean-nuit/mesure-142m.json
~/gpu-env/bin/python work/n2ac/eval_longueurs.py work/n2-clean-nuit/142m_rope_8k.pt \
  --longueurs 128,256,512,1024 --rope --val data/corpus_propre
```

Les commandes des quatre bras sont dans `work/n2-clean-nuit/chaine.sh` (work, non suivi) ;
la synthèse est `work/n2-clean-nuit/synthese.json` (recopiée dans le JSON suivi).

## 8. Verdict

- **Nouveau meilleur point de la porte propre : 2,6835** (test 2,7368), **−0,1021** sous le
  chiffre publié 2,7856, **36 %** de l'écart au seuil 2,5 comblé ; **il reste 0,1835**.
- **Le 142 M q28 (init pré-entraînée, RoPE 512, lr 1e-4, 8 000 pas)** est le meilleur bras ;
  **déterministe**, **permutation sensible**, test > val.
- **La capacité seule ne suffit pas** (73 M aléatoire 2,8533) ; **le prior palier 1 nuit**
  (73 M : 2,9303) ; **le lr 1e-4 aide** le 34 M (2,7551 contre 2,7856).
- **La porte < 2,5 n'est pas atteinte** ; le contrôle 142 M aléatoire, le balayage lr et le corpus
  plus large restent les prochaines mesures.
