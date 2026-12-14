# N4.9 — consignes courtes sur le 142 M q28 : 35/40 sur mots tenus (contre 0/40 au 34 M), mais l'arrêt n'est pas appris (exact 0/40)

> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-14
> **Verdict** : ✅ **la règle se généralise aux mots jamais vus, à 142 M pré-entraîné** — et le
> résultat nomme la pièce qui manque. Même jeu que N4.8 (`data/consignes_train.jsonl` 2 000 paires,
> 50 mots ; `data/consignes_val.jsonl` 40 paires, **10 mots tenus** × 4 règles, **0 overlap** vérifié),
> même budget (800 pas, lot 4, perte sur la réponse) : le **142 M q28** (`work/nuit-26-11/q28.pt`,
> 141 935 400 paramètres, PPL val 2,760) part de **0/40** sur les tenus et **0/40** sur un
> échantillon vu ; après SFT, il rend **35/40** sur les **mots tenus** (préfixe, protocole N4.8) et
> **40/40** sur l'échantillon vu de 40 paires. Le 34 M de N4.8 était à **0/40**. **Mais** exact
> (`txt.strip() == attendu`) : **0/40** — la cible d'entraînement n'a **pas de jeton de fin**, le
> modèle écrit la bonne réponse puis continue à répéter (ex. `DÉSERTRERERER…`). Les 5 échecs sur
> les tenus sont les mots **accentués** (`île` : 1/4 ; `forêt` majuscules ; `DÉSERT` minuscules) ;
> par règle : **Répète 10/10**, **Écris deux fois 9/10**, **Majuscules 8/10**, **Minuscules 8/10**.
> **Dispositif** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data
> data/consignes_train.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda` (perte finale ~0,001 dès
> le pas 300) ; `work/n4-sft-142m/eval_consignes.py` (greedy 32 octets, préfixe `Q: …\nR:`,
> `startswith`) ; l'évaluation de base et l'évaluation SFT sont **identiques au rejeu** (deux
> exécutions, `eval-sft.json == eval-sft-bis.json`).
> **Contrôles** : **0 overlap** de mots et de paires entre train et val ; base q28 **0/40** ;
> référence 34 M (N4.8) **0/40** ; échantillon vu **40/40** ; rejeu déterministe.
> **Ce qui pourrait le rendre faux** : le critère est le **préfixe** (protocole N4.8), pas
> l'exactitude — en exact, **0/40** (l'arrêt n'est pas appris) ; **une graine**, un lr (1e-4 ;
> N4.8 était à 2e-4 sur un 34 M) ; **toutes les règles sont vues** à l'entraînement (on tient les
> **mots**, pas des consignes inédites) ; l'échantillon vu est 40 paires sur 2 000 ; taille et
> pré-entraînement sont **confondus** (q28 142 M pré-entraîné vs 34 M prof20k).
> **JSON** : [`n4-consignes-142m.json`](n4-consignes-142m.json) · **Fiche précédente** :
> [`rapport-native-consignes.md`](rapport-native-consignes.md) (N4.8, 34 M) ·
> **Jeu** : [`../tools/jeu_consignes.py`](../tools/jeu_consignes.py).

## 1. La question

N4.8 avait montré un négatif net sur le **34 M** (`drave-n0-prof20k-5.pt`, PPL 2,708) : 2 000
consignes procédurales (majuscules, minuscules, répète, écris deux fois) sur 50 mots, 800 pas,
**0/40** sur 10 mots tenus à l'écart — le modèle mémorisait les mots, pas la règle. La question de
N4.9 : le **142 M q28** (pré-entraîné 100 000 pas sur 3,69 Go, PPL val 2,760), avec le **même jeu**
et le **même budget**, généralise-t-il la règle à des mots jamais vus ?

## 2. Le dispositif

| élément | valeur |
|---|---|
| init | `work/nuit-26-11/q28.pt` — 141 935 400 paramètres, PPL val 2,760 |
| train | `data/consignes_train.jsonl` — 2 000 paires, 49 mots distincts, 4 règles |
| val (tenus) | `data/consignes_val.jsonl` — 40 paires, 10 mots tenus × 4 règles |
| overlap | **0** paire, **0** mot (train ∩ val = ∅) |
| recette | 800 pas, lot 4, lr 1e-4, graine 1, perte sur les octets de la réponse, max 128 o |
| évaluation | greedy 32 octets, préfixe `Q: …\nR:`, `startswith(attendu)` (le protocole de N4.8) |
| échantillon vu | 40 paires de train, une sur 50 (`[::50]`) |
| rejeu | deux évaluations du modèle SFT : identiques |

## 3. Les résultats

| modèle / étape | tenus (40) | vus (40) | exact tenus |
|---|---:|---:|---:|
| q28 **avant** SFT | **0/40** | **0/40** | 0/40 |
| 34 M (N4.8) | **0/40** | — | — |
| **q28 après SFT (800 pas)** | **35/40** | **40/40** | **0/40** |

**Par règle (tenus, préfixe)** : `Répète` **10/10**, `Écris deux fois` **9/10**, `Mets en
majuscules` **8/10**, `Mets en minuscules` **8/10**.

**Par mot (tenus, préfixe)** : `tour` 4/4, `neige` 4/4, `nuage` 4/4, `vent` 4/4, `pont` 4/4,
`plage` 4/4, `orage` 4/4, `désert` 3/4, `forêt` 3/4, **`île` 1/4**.

**Les 5 échecs** (tous sur des mots accentués / majuscules) :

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
`PLAGERERERERERERER…`. C'est pourquoi le **préfixe** compte **35/40** et l'**exact** **0/40** :
le protocole N4.8 mesure la **règle**, pas l'**arrêt**.

## 4. Les contrôles

| contrôle | résultat |
|---|---|
| **fuite** : mots et paires train ∩ val | **0** mot, **0** paire |
| base q28 (avant SFT) sur les tenus | **0/40** |
| référence 34 M (N4.8) | **0/40** |
| échantillon vu après SFT | **40/40** (la mémorisation est intacte) |
| rejeu déterministe de l'évaluation SFT | identique (35/40, 40/40) |
| perte d'entraînement | ~0,001 dès le pas 300 (mémorisation) |

## 5. Ce que ça change

1. **La généralisation aux mots tenus existe à 142 M** : 35/40 contre 0/40 au 34 M et 0/40 à
   l'init. Le 34 M ne factorisait pas « consigne + mot » ; le 142 M pré-entraîné le fait en
   800 pas, sans les mots tenus. **La taille/pré-entraînement débloque N4.9** (les deux restent
   confondus).
2. **L'échec restant est nommé : l'arrêt** — pas de jeton de fin dans la cible, donc exact 0/40
   et répétition après la réponse. C'est un défaut de **données**, pas de capacité : ajouter un
   terminator (newline ou EOS) à la réponse et mesurer l'exact.
3. **Les accents restent le maillon faible** : les 8 mots non accentués passent 4/4 (ou 3/4 pour
   `désert`/`forêt`) ; `île` 1/4. Le byte-level gère la casse simple, pas encore les diacritiques
   rares.
4. **Pour la roadmap N4** : la consigne courte n'est plus « 24/24 vus, 0/4 tenus » — elle est
   **35/40 tenus (préfixe)** à 142 M, **0/40 exact** ; la prochaine action est le **jeton de fin**
   (l'arrêt) puis les consignes **inédites** (templates tenus à l'écart).

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Préfixe vs exact** : 35/40 en préfixe, **0/40** en exact. « Tenu » au sens de N4.8 n'est pas
   « réponse exacte et arrêtée ».
2. **Une graine, un lr** : graine 1, lr 1e-4 (N4.8 : graine 0, lr 2e-4 sur 34 M) ; l'écart
   34 M → 142 M mêle taille, pré-entraînement et lr.
3. **Les règles sont vues** : toutes les 4 règles sont dans le train ; seuls les **mots** sont
   tenus. On ne mesure pas la généralisation à une consigne inédite.
4. **Échantillon vu de 40** sur 2 000 paires ; les tenus sont 10 mots.
5. **L'analyse** : greedy 32 octets sans jeton de fin ; la boucle après la réponse est un
   artefact du protocole, pas une faute de la règle.
6. **La perte** descend à 0,001 dès 300 pas : le SFT mémorise vite ; le 35/40 tient malgré tout
   sur des mots jamais vus.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/sft_natif.py`](../tools/sft_natif.py) | le SFT (utilisé tel quel, `--init` q28) |
| [`../work/n4-sft-142m/eval_consignes.py`](../work/n4-sft-142m/eval_consignes.py) | l'évaluation GPU/base/SFT (work, non suivi) |
| [`n4-consignes-142m.json`](n4-consignes-142m.json) | résultats base/SFT, par règle/mot, échecs, contrôles |
| [`../tools/jeu_consignes.py`](../tools/jeu_consignes.py) | le jeu (2 000 / 40, 50 / 10 mots) |

```bash
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/sft_natif.py \
  --init work/nuit-26-11/q28.pt --data data/consignes_train.jsonl \
  --pas 800 --lot 4 --lr 1e-4 --device cuda --sortie work/n4-sft-142m/q28-sft.pt
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n4-sft-142m/eval_consignes.py \
  --modele work/n4-sft-142m/q28-sft.pt --device cuda --sortie work/n4-sft-142m/eval-sft.json
```

## 8. Verdict

- **35/40 sur les mots tenus** (préfixe, protocole N4.8) contre **0/40** au 34 M et **0/40** à
  l'init ; **40/40** sur l'échantillon vu ; **0 overlap** ; rejeu identique.
- **0/40 en exact** : l'arrêt n'est pas appris — la prochaine action est le **jeton de fin**.
- **Les 5 échecs** sont les mots accentués (`île` 1/4) ; **Répète 10/10**, **Écris deux fois
  9/10**, **Majuscules 8/10**, **Minuscules 8/10**.
- **Le 142 M pré-entraîné généralise là où le 34 M mémorisait** ; taille, pré-entraînement et lr
  restent confondus dans cette mesure.
