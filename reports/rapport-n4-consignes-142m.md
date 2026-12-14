# N4.9 — consignes courtes : 35/40 sur mots tenus au 142 M q28, mais un 34 M pré-entraîné en fait 27–31/40 — le 0/40 de N4.8 venait de l'init (absente)

> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-14
> **Verdict** : ✅ **la règle se généralise aux mots jamais vus — et le contrôle corrige la
> lecture naïve.** Même jeu que N4.8 (`data/consignes_train.jsonl` 2 000 paires, 50 mots ;
> `data/consignes_val.jsonl` 40 paires, **10 mots tenus** × 4 règles, **0 overlap** vérifié), même
> budget (800 pas, lot 4, perte sur la réponse, préfixe `Q: …\nR:` et `startswith`, protocole
> N4.8) :
> - **142 M q28** (`work/nuit-26-11/q28.pt`, 141 935 400 params, PPL val 2,760) : **0/40** avant SFT
>   → **35/40** sur les mots tenus après SFT, **40/40** sur l'échantillon vu de 40 paires.
> - **34 M pré-entraîné** (`work/n2ac/mix1024-60k.pt`, 34 301 224 params, PPL val 2,404) : **0/40**
>   avant SFT → **27/40** (lr 1e-4) et **31/40** (lr 2e-4) sur les mêmes tenus, **40/40** vus.
> - **N4.8 (34 M `prof20k`, 0/40)** : son init `/tmp/drave-n0-prof20k-5.pt` **n'existe plus** (absent
>   de `/tmp`), elle n'est **pas rejouée** — l'écart 0/40 → 27–31/40 mêle **init, provenance et lr**.
> Le 142 M n'est donc pas la condition de la généralisation : **un 34 M pré-entraîné la produit
> déjà** (27–31/40) ; le 142 M fait **+4 à +8 points** (35/40). **Mais exact** (`txt.strip() ==
> attendu`) : **0/40** pour les trois — la cible n'a **pas de jeton de fin**, le modèle écrit la
> bonne réponse puis continue à répéter (`DÉSERTRERERER…`). Les 5 échecs des tenus au 142 M sont
> les mots **accentués** (`île` 1/4 ; `forêt` majuscules ; `DÉSERT` minuscules) ; par règle :
> **Répète 10/10**, **Écris deux fois 9/10**, **Majuscules 8/10**, **Minuscules 8/10**.
> **Dispositif** : `tools/sft_natif.py --init <modèle> --data data/consignes_train.jsonl --pas 800
> --lot 4 --lr 1e-4 --device cuda` ; `work/n4-sft-142m/eval_consignes.py` (greedy 32 octets,
> préfixe) ; rejeu du 142 M identique (`eval-sft.json == eval-sft-bis.json`).
> **Contrôles** : **0 overlap** mots/paires ; base q28 **0/40** ; base 34 M **0/40** ; échantillon
> vu **40/40** (les trois modèles) ; rejeu déterministe ; 34 M à **deux lr** (27 et 31/40).
> **Ce qui pourrait le rendre faux** : critère **préfixe** (l'exact est 0/40 : l'arrêt n'est pas
> appris) ; **N4.8 non rejoué** (init absente) ; **une graine**, un lr pour q28 ; **toutes les
> règles sont vues** (on tient les **mots**, pas des consignes inédites) ; échantillon vu = 40/2 000 ;
> q28 (142 M, 100 k pas) et 34 M (mix 60 k pas) diffèrent par **taille, pré-entraînement et
> budget** — le +4 à +8 points n'est pas attribuable à la taille seule.
> **JSON** : [`n4-consignes-142m.json`](n4-consignes-142m.json) · **Fiche précédente** :
> [`rapport-native-consignes.md`](rapport-native-consignes.md) (N4.8, 0/40) ·
> **Jeu** : [`../tools/jeu_consignes.py`](../tools/jeu_consignes.py).

## 1. La question

N4.8 avait montré un négatif net sur un **34 M** (`/tmp/drave-n0-prof20k-5.pt`, PPL 2,708) :
2 000 consignes procédurales (majuscules, minuscules, répète, écris deux fois) sur 50 mots, 800
pas, **0/40** sur 10 mots tenus. La question de N4.9 : le **142 M q28** et un **34 M pré-entraîné**
(`mix1024-60k.pt`, PPL 2,404) généralisent-ils la règle à des mots jamais vus, avec le **même
jeu** et le **même budget** ?

## 2. Le dispositif

| élément | valeur |
|---|---|
| train | `data/consignes_train.jsonl` — 2 000 paires, 49 mots distincts, 4 règles |
| val (tenus) | `data/consignes_val.jsonl` — 40 paires, 10 mots tenus × 4 règles |
| overlap | **0** paire, **0** mot (train ∩ val = ∅) |
| inits | **142 M q28** (`work/nuit-26-11/q28.pt`) · **34 M mix** (`work/n2ac/mix1024-60k.pt`) |
| recette | 800 pas, lot 4, graine 1, perte sur les octets de la réponse, max 128 o ; lr 1e-4 (q28 et 34 M) et 2e-4 (contrôle 34 M) |
| évaluation | greedy 32 octets, préfixe `Q: …\nR:`, `startswith(attendu)` (protocole de N4.8) |
| échantillon vu | 40 paires de train, une sur 50 (`[::50]`) |
| rejeu | deux évaluations du 142 M SFT : identiques |

## 3. Les résultats

| modèle / étape | tenus (40) | vus (40) | exact tenus |
|---|---:|---:|---:|
| q28 142 M **avant** SFT | **0/40** | 0/40 | 0/40 |
| 34 M mix **avant** SFT | **0/40** | 0/40 | 0/40 |
| **q28 142 M après SFT (lr 1e-4)** | **35/40** | **40/40** | **0/40** |
| **34 M mix après SFT (lr 1e-4)** | **27/40** | **40/40** | **0/40** |
| **34 M mix après SFT (lr 2e-4)** | **31/40** | **40/40** | **0/40** |
| N4.8 — 34 M `prof20k` (lr 2e-4) | 0/40 | — | — |

**Par règle (142 M, tenus, préfixe)** : `Répète` **10/10**, `Écris deux fois` **9/10**, `Mets en
majuscules` **8/10**, `Mets en minuscules` **8/10**.

**Par mot (142 M, tenus, préfixe)** : `tour` 4/4, `neige` 4/4, `nuage` 4/4, `vent` 4/4, `pont` 4/4,
`plage` 4/4, `orage` 4/4, `désert` 3/4, `forêt` 3/4, **`île` 1/4**.

**Les 5 échecs du 142 M** (tous sur des mots accentués / majuscules) :

| question | attendu | obtenu |
|---|---|---|
| Mets en minuscules : DÉSERT | désert | `femin Désert Désert Désert D` |
| Mets en minuscules : ÎLE | île | `émine Île Île émine Île é` |
| Écris deux fois : île | île île | `île éle éle éle éle éle �` |
| Mets en majuscules : forêt | FORÊT | `FORÈTRENORENORENORENORENORENOR` |
| Mets en majuscules : île | ÎLE | `ÈLERERERERERERERERERERERERERER` |

**L'arrêt n'est pas appris.** La cible d'entraînement est `Q: …\nR:` + `" " + réponse`, sans jeton
de fin ; la perte ne porte que sur les octets de la réponse. Après la bonne réponse, le modèle
continue : `Répète : forêt` → `forêt forêt forêt forêt for`, `Mets en majuscules : plage` →
`PLAGERERERERERERER…`. C'est pourquoi le **préfixe** compte **35/40** (142 M) / **27–31/40**
(34 M) et l'**exact** **0/40** : le protocole N4.8 mesure la **règle**, pas l'**arrêt**.

## 4. Les contrôles

| contrôle | résultat |
|---|---|
| **fuite** : mots et paires train ∩ val | **0** mot, **0** paire |
| base q28 (avant SFT) sur les tenus | **0/40** |
| base 34 M mix (avant SFT) sur les tenus | **0/40** |
| 34 M mix après SFT, lr 1e-4 / 2e-4 | **27/40** / **31/40** |
| référence N4.8 (34 M `prof20k`, lr 2e-4) | 0/40 — **init absente, non rejouée** |
| échantillon vu après SFT | **40/40** (q28 et 34 M) |
| rejeu déterministe de l'évaluation 142 M | identique (35/40, 40/40) |
| perte d'entraînement 142 M | ~0,001 dès le pas 300 |

## 5. Ce que ça change

1. **La généralisation aux mots tenus n'est pas propre au 142 M** : un **34 M pré-entraîné**
   (`mix1024-60k`, PPL 2,404) fait déjà **27/40** (lr 1e-4) et **31/40** (lr 2e-4) après 800 pas ;
   le 142 M q28 fait **35/40**, soit **+4 à +8 points**. Le **0/40 de N4.8** venait de **son init**
   (`/tmp/drave-n0-prof20k-5.pt`, absente aujourd'hui) — et/ou de sa provenance — pas d'une
   impossibilité d'un 34 M à généraliser.
2. **L'échec restant est nommé : l'arrêt** — pas de jeton de fin dans la cible, donc exact 0/40
   et répétition après la réponse. C'est un défaut de **données**, pas de capacité : ajouter un
   terminator (newline ou EOS) à la réponse et mesurer l'exact.
3. **Les accents restent le maillon faible** : au 142 M, les 8 mots non accentués passent 4/4
   (ou 3/4 pour `désert`/`forêt`), `île` 1/4. Le byte-level gère la casse simple, pas les
   diacritiques rares.
4. **Pour la roadmap N4** : la consigne courte n'est plus « 24/24 vus, 0/4 tenus » ; elle est
   **35/40 tenus (préfixe)** à 142 M et **27–31/40** à 34 M pré-entraîné, **0/40 exact** ; la
   prochaine action est le **jeton de fin** (l'arrêt), puis une consigne **inédite** (template
   tenu à l'écart) et un contrôle d'init (rejouer `prof20k` s'il existe ailleurs).

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Préfixe vs exact** : 35/40 (142 M) et 27–31/40 (34 M) en préfixe, **0/40** en exact.
   « Tenu » au sens de N4.8 n'est pas « réponse exacte et arrêtée ».
2. **N4.8 non rejoué** : son init a disparu ; l'écart 0/40 → 27–31/40 n'est pas décomposé entre
   init, provenance du modèle et lr.
3. **Une graine, un lr pour q28** (1e-4) ; le 34 M a deux lr, qui diffèrent de 4 points (27 vs
   31) — la variance du protocole est du même ordre que l'écart 34 M → 142 M.
4. **Les règles sont vues** : toutes les 4 règles sont dans le train ; seuls les **mots** sont
   tenus. On ne mesure pas la généralisation à une consigne inédite.
5. **Échantillon vu de 40** sur 2 000 paires ; les tenus sont 10 mots.
6. **Taille, pré-entraînement et budget sont confondus** : q28 142 M (100 k pas) vs mix 34 M
   (60 k pas) ; le +4 à +8 points ne s'attribue pas à la taille seule.
7. **La perte** descend à 0,001 dès 300 pas : le SFT mémorise vite ; le 27–35/40 tient malgré tout
   sur des mots jamais vus.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/sft_natif.py`](../tools/sft_natif.py) | le SFT (utilisé tel quel, `--init` q28 ou 34 M) |
| [`../work/n4-sft-142m/eval_consignes.py`](../work/n4-sft-142m/eval_consignes.py) | l'évaluation GPU/base/SFT (work, non suivi) |
| [`n4-consignes-142m.json`](n4-consignes-142m.json) | résultats base/SFT des deux modèles, par règle/mot, échecs, contrôles |
| [`../tools/jeu_consignes.py`](../tools/jeu_consignes.py) | le jeu (2 000 / 40, 50 / 10 mots) |

```bash
# 142 M q28
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/sft_natif.py \
  --init work/nuit-26-11/q28.pt --data data/consignes_train.jsonl \
  --pas 800 --lot 4 --lr 1e-4 --device cuda --sortie work/n4-sft-142m/q28-sft.pt
# 34 M pré-entraîné (contrôle)
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/sft_natif.py \
  --init work/n2ac/mix1024-60k.pt --data data/consignes_train.jsonl \
  --pas 800 --lot 4 --lr 1e-4 --device cuda --sortie work/n4-sft-142m/ref34m-sft.pt
# évaluation (préfixe, greedy 32 octets)
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n4-sft-142m/eval_consignes.py \
  --modele work/n4-sft-142m/q28-sft.pt --device cuda --sortie work/n4-sft-142m/eval-sft.json
```

## 8. Verdict

- **Généralisation aux mots tenus : oui**, à 142 M **35/40** et à 34 M pré-entraîné **27–31/40**
  (préfixe, protocole N4.8), contre **0/40** avant SFT et **0/40** pour N4.8 — l'init de N4.8 est
  absente, non rejouée.
- **0/40 en exact** pour les deux : l'arrêt n'est pas appris (pas de jeton de fin).
- **Les 5 échecs du 142 M** sont accentués (`île` 1/4) ; **Répète 10/10**, **Écris deux fois
  9/10**, **Majuscules 8/10**, **Minuscules 8/10**.
- **Le 142 M fait +4 à +8 points** sur le 34 M pré-entraîné ; la généralisation n'est pas
  réservée au 142 M, et le 0/40 de N4.8 n'est pas reproduit avec `mix1024-60k`.
