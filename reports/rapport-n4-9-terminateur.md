# N4.9 — l'arrêt s'apprend : jeton de fin `\n` → **exact 35/40** au 142 M q28 (0/40 sans), 28/40 au 34 M ; les règles inédites restent 0/20

> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-15
> **Verdict** : ✅ **ajouter un `\n` à la fin de la cible SFT apprend l'arrêt** : sur les 40 paires
> tenues (10 mots jamais vus × 4 règles), le **142 M q28** passe de **0/40 exact** (sans
> terminateur, 14/12) à **35/40 exact** (préfixe 35/40, donc réponse **exacte et arrêtée** ; 5
> échecs, tous accentués) ; le **34 M pré-entraîné** (`mix1024-60k`) passe de **0/40 exact** à
> **28/40 exact** (préfixe 29/40). L'échantillon vu est **40/40 exact** pour les deux ; le rejeu
> du 142 M est **identique** (`eval == eval-bis`). **Contrôle négatif des règles inédites** :
> sur 20 paires de **2 règles jamais vues** (crochets, trois fois) avec des mots vus, les deux
> modèles font **0/20** (ils recopient le mot ou répètent le début) — la généralisation porte sur
> les **mots**, pas sur une **règle inédite**.
> **Dispositif** : `tools/sft_natif.py --terminateur` (cible `" " + réponse + "\n"`, 800 pas,
> lot 4, lr 1e-4, graine 1) ; `work/n4-sft-142m/eval_consignes.py` (greedy 32 o qui coupe sur
> l'octet 10, `startswith` **et** égalité exacte) ; jeux : `data/consignes_train.jsonl` (2 000),
> `data/consignes_val.jsonl` (40 tenus), `work/n4-sft-142m/consignes_inedites.jsonl` (20, deux
> règles inédites sur 10 mots vus).
> **Contrôles** : 0 overlap train/val (repris de N4.9), base q28 **0/40**, échantillon vu **40/40
> exact**, rejeu déterministe, règles inédites **0/20** (négatif nommé).
> **Ce qui pourrait le rendre faux** : terminateur = octet `\n`, pas un jeton EOS séparé ; les
> **5 échecs** du 142 M sont les mots **accentués** (`DÉSERT` → `mère`, `ÎLE` → `Île`, `île` ×2 →
> `éle éle`, `forêt` → `FORÈT`, `île` maj. → `ÈLE`) ; **une graine, un lr** ; 10 mots tenus ;
> **2 règles inédites seulement**, testées **zéro-shot** (pas d'apprentissage sur d'autres règles) ;
> l'évaluation est greedy, 32 octets.
> **JSON** : [`n4-9-terminateur.json`](n4-9-terminateur.json) · **Fiche précédente** :
> [`rapport-n4-consignes-142m.md`](rapport-n4-consignes-142m.md) (préfixe 35/40, exact 0/40) ·
> **Outil** : [`../tools/sft_natif.py`](../tools/sft_natif.py).

## 1. La question

N4.9 (14/12) a montré que le 142 M q28 généralise la règle aux mots tenus (**35/40** en préfixe),
mais que la cible d'entraînement n'avait **pas de jeton de fin** : le modèle écrivait la bonne
réponse puis continuait à répéter (`DÉSERTRERERER…`), d'où **0/40 exact**. La question du 15/12 :
ajouter un **`\n`** à la fin de la cible apprend-il l'**arrêt**, et une **règle inédite** est-elle
généralisée ?

## 2. Le dispositif

| élément | valeur |
|---|---|
| données | `data/consignes_train.jsonl` (2 000, 49 mots, 4 règles) ; `data/consignes_val.jsonl` (40, 10 mots tenus × 4 règles) ; `work/n4-sft-142m/consignes_inedites.jsonl` (20 = 10 mots vus × 2 règles inédites : *crochets*, *trois fois*) |
| cible SFT | `Q: …\nR:` + `" " + réponse + "\n"` (`--terminateur`) ; perte sur la réponse et le `\n` |
| recette | 800 pas, lot 4, lr 1e-4, graine 1 (identique à N4.9) |
| modèles | **142 M q28** (`work/nuit-26-11/q28.pt`) et **34 M pré-entraîné** (`work/n2ac/mix1024-60k.pt`) |
| évaluation | greedy 32 octets, arrêt sur l'octet 10 ; **préfixe** (`startswith`) et **exact** (`==`) |
| rejeu | évaluation du 142 M deux fois : **identique** |

## 3. Les résultats

| modèle / étape | tenus (40) préfixe | tenus (40) **exact** | vus (40) exact | inédites (20) exact |
|---|---:|---:|---:|---:|
| **q28 142 M** — sans terminateur (14/12) | 35/40 | **0/40** | 40/40 (préfixe) | — |
| **q28 142 M — terminateur `\n`** (15/12) | **35/40** | **35/40** | **40/40** | **0/20** |
| **34 M mix** — sans terminateur (14/12, lr 1e-4) | 27/40 | **0/40** | 40/40 (préfixe) | — |
| **34 M mix — terminateur `\n`** (15/12) | **29/40** | **28/40** | **40/40** | **0/20** |

**Les 5 échecs exacts du 142 M** (tous accentués ; ce sont les mêmes mots que les 5 échecs du
préfixe en 14/12) :

| question | attendu | obtenu |
|---|---|---|
| Mets en minuscules : DÉSERT | désert | `mère` |
| Mets en minuscules : ÎLE | île | `Île` |
| Écris deux fois : île | île île | `éle éle` |
| Mets en majuscules : forêt | FORÊT | `FORÈT` |
| Mets en majuscules : île | ÎLE | `ÈLE` |

**Les règles inédites (0/20).** Sur « Mets entre crochets : canard » → `canard` (pas de
crochets), « Écris trois fois : canard » → `canard` (une fois) ; le modèle recopie le mot ou
répète le début de la règle apprise, il ne transfère pas une **règle jamais vue**.

## 4. Les contrôles

| contrôle | résultat |
|---|---|
| 0 overlap mots/paires train ∩ val | oui (repris de N4.9) |
| base q28 avant SFT | **0/40** |
| échantillon vu après SFT | **40/40 exact** (les deux modèles) |
| rejeu de l'évaluation 142 M | **identique** (préfixe 35/40, exact 35/40, inédites 0/20) |
| règles inédites | **0/20** pour les deux modèles (négatif nommé) |

## 5. Ce que ça change

1. **L'arrêt est une affaire de données, pas de capacité** : le même modèle, le même jeu, le même
   budget passent de **0/40** à **35/40 exact** au 142 M (et 0 → 28/40 au 34 M) par le seul ajout
   du `\n` terminal. Le défaut nommé la veille est **fermé**.
2. **Le 142 M reste devant** : 35/40 exact contre 28/40 pour le 34 M pré-entraîné (même écart
   qu'en préfixe, +6 à +7 points).
3. **Les accents restent le maillon faible** : les 5 échecs du 142 M sont exactement les mots
   accentués / majuscules (`île` 1/4, `forêt`, `DÉSERT`).
4. **La règle inédite n'est pas généralisée zéro-shot** : 0/20 pour les deux modèles. Pour tester
   cette généralisation, il faudra un **split par règle** avec des exemples d'entraînement sur
   d'autres règles, ou un curriculum — c'est la prochaine action N4.

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Terminateur = octet `\n`** : l'arrêt est appris pour les consignes dont la réponse ne
   contient pas de `\n` ; ce n'est pas un jeton EOS séparé.
2. **Les 5 échecs** (accentués) sont comptés dans le 35/40 ; un mot tenu sur deux (`île`) échoue.
3. **Une graine, un lr** (graine 1, lr 1e-4) ; 34 M testé à un seul lr avec terminateur.
4. **Deux règles inédites seulement**, testées **zéro-shot** ; 10 mots vus.
5. **Échantillon vu = 40 paires** sur 2 000 ; évaluation greedy 32 octets.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/sft_natif.py`](../tools/sft_natif.py) | `--terminateur` (ajout du `\n` à la cible) |
| [`../work/n4-sft-142m/eval_consignes.py`](../work/n4-sft-142m/eval_consignes.py) | évaluation GPU, préfixe + exact + inédites (work, non suivi) |
| [`n4-9-terminateur.json`](n4-9-terminateur.json) | résultats terminés, échecs, inédites, contrôles |
| [`../work/n4-sft-142m/consignes_inedites.jsonl`](../work/n4-sft-142m/consignes_inedites.jsonl) | 20 paires de 2 règles inédites (work, non suivi) |

```bash
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/sft_natif.py \
  --init work/nuit-26-11/q28.pt --data data/consignes_train.jsonl \
  --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur \
  --sortie work/n4-sft-142m/q28-sft-termin.pt
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n4-sft-142m/eval_consignes.py \
  --modele work/n4-sft-142m/q28-sft-termin.pt --device cuda \
  --inedites work/n4-sft-142m/consignes_inedites.jsonl \
  --sortie work/n4-sft-142m/eval-q28-termin.json
```

## 8. Verdict

- **L'arrêt s'apprend par les données** : **exact 35/40** au 142 M (contre 0/40 sans terminateur),
  **28/40** au 34 M pré-entraîné, **40/40** sur l'échantillon vu, rejeu identique.
- **Les 5 échecs** du 142 M sont les mots accentués (`île` 1/4) ; **Répète 10/10** (14/12),
  réponse exacte et arrêtée.
- **Règle inédite : 0/20** pour les deux modèles — le prochain pas est un **split par règle**
  (apprendre sur des règles, tester sur d'autres), pas un mot tenu de plus.
