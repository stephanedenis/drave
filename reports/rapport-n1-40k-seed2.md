# N1 nat10 40k graine 2 — réplication : 13/61 exact réel, 44/300 littérature, 36/500 externe
**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 13/61 ≥ 13/61 et littérature 44/300 > 32/300, avec gabarits 99,5 % / 97,0 % ≥ 90 % et parse 61/61 ; le négatif nommé « bruit de graine » n'est pas retenu.
- **Chiffre** : 40k graine 2 — réel 13/61 exact (21,31 %, F1 0,4834, parse 61/61), littérature 44/300 (14,67 %, F1 0,4157, parse 300/300), externe 36/500 (7,20 %, F1 0,3738, parse 500/500), gabarits 199/200 (99,5 %, F1 0,9982) et 194/200 (97,0 %, F1 0,9808), parse 200/200 partout.
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux identiques (JSON complets `work/nuit-1218/n1/q28_nat10_40k_seed2_*.json`, n = 61/300/500/200/200) ; références 32k reprises sans réévaluation (`work/n1-neural/evals/q28_nat10_32k_*.json`) et 40k graine 1 (`work/nuit-1218/n1/q28_nat10_40k_*.json`).
- **Dispositif** : q28 142 M (141 935 400 paramètres) ; init `work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt`, même mélange `work/n1-naturel-10x/train_mix10.jsonl` (44 000 paires), 8 000 pas, lot 4, maxlen 300, lr 1e-5, **seed 2**, GPU1, 1 210,3 s ; pré-enregistrement [`prereg-n1-40k-seed2.md`](../work/nuit-1218/prereg-n1-40k-seed2.md) (2026-12-18 21:06 EST, avant lancement), référencé sans réécriture.
- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,5 % (random) et 97,0 % (lexical), parse réel 61/61, parse 100 % sur les 5 jeux ; fuite 0/61 phrase réelle dans `train_mix10.jsonl` (égalité normalisée et sous-chaîne > 25 car., présence vérifiée) ; contrôle négatif de référence (non rejoué) : q28 sans SFT 0/61 réel ; **ce qui échoue** : le gain de F1 réel (0,4834 < 0,5046 du 32k et < 0,4909 de la graine 1) et l'exact réel recule d'un item face à la graine 1 (13 vs 14/61).
- **Ce qui pourrait le rendre faux** : effectifs faibles (1/61, 1–4/200–500 dans le bruit), deux graines seulement, même mélange/lr/initialisation, cibles N1 classique sans gold humain, exact réel à 13/61 par égalité au seuil, externe de la graine 2 meilleur mais bas en absolu (7,20 %), déterminisme de l'entraînement non vérifié.

## Résultats comparatifs (0-shot, sans réglage sur les tests)

| jeu | modèle | n | exact | taux exact | parse | taux parse | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| 61 réelles | 32k (réf.) | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,5046 |
| 61 réelles | 40k seed 1 | 61 | **14** | **22,95 %** | 61 | 100,0 % | **0,4909** |
| 61 réelles | 40k seed 2 | 61 | 13 | 21,31 % | 61 | 100,0 % | 0,4834 |
| littérature | 32k (réf.) | 300 | 32 | 10,67 % | 300 | 100,0 % | 0,3796 |
| littérature | 40k seed 1 | 300 | 42 | 14,00 % | 300 | 100,0 % | 0,4267 |
| littérature | 40k seed 2 | 300 | **44** | **14,67 %** | 300 | 100,0 % | 0,4157 |
| externe | 32k (réf.) | 500 | 33 | 6,60 % | 498 | 99,6 % | 0,3544 |
| externe | 40k seed 1 | 500 | 32 | 6,40 % | 499 | 99,8 % | 0,3620 |
| externe | 40k seed 2 | 500 | **36** | **7,20 %** | **500** | **100,0 %** | **0,3738** |
| gabarits random | 32k (réf.) | 200 | 198 | 99,0 % | 200 | 100,0 % | 0,9973 |
| gabarits random | 40k seed 1 | 200 | 200 | 100,0 % | 200 | 100,0 % | 1,0000 |
| gabarits random | 40k seed 2 | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9982 |
| gabarits lexical | 32k (réf.) | 200 | 193 | 96,5 % | 200 | 100,0 % | 0,9790 |
| gabarits lexical | 40k seed 1 | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |
| gabarits lexical | 40k seed 2 | 200 | **194** | **97,0 %** | 200 | 100,0 % | **0,9808** |

## Écarts et variabilité inter-graine

- **Graine 2 vs graine 1 (40k)** : réel −1/61 exact (14 → 13, −1,64 pt), F1 −0,0075 (0,4909 → 0,4834), parse inchangé 61/61 ; littérature +2/300 (42 → 44, +0,67 pt), F1 −0,0110 (0,4267 → 0,4157) ; externe +4/500 (32 → 36, +0,80 pt), parse +1 (499 → 500, 99,8 → 100 %), F1 +0,0118 (0,3620 → 0,3738) ; gabarits random −1 item (200 → 199, −0,5 pt), F1 −0,0018 ; gabarits lexical +2 items (192 → 194, +1,0 pt), F1 +0,0088.
- **Graine 2 vs 32k** : réel +2/61 (11 → 13, +3,28 pt), F1 −0,0212 (0,5046 → 0,4834) ; littérature +12/300 (32 → 44, +4,00 pt), F1 +0,0361 (0,3796 → 0,4157) ; externe +3/500 (33 → 36, +0,60 pt), F1 +0,0194 (0,3544 → 0,3738) ; gabarits random +0,5 pt, lexical +0,5 pt.
- **Variabilité inter-seed (2 graines seulement)** : réel exact 12–14 sur l'ensemble 32k/seed1/seed2, soit 13–14 entre graines 40k (écart 1/61 = 1,64 pt, F1 0,4834–0,4909, écart 0,0075) ; littérature 42–44 (écart 2/300 = 0,67 pt, F1 0,4157–0,4267, écart 0,0110) ; externe 32–36 (écart 4/500 = 0,80 pt, F1 0,3620–0,3738, écart 0,0118) ; gabarits 199–200 (random) et 192–194 (lexical, écart 2/200 = 1,0 pt). Tous les écarts sont de faible amplitude et compatibles avec du bruit d'échantillonnage ; **l'externe est le meilleur pour la graine 2** (36/500, F1 0,3738) devant 32k (33/500, F1 0,3544) et la graine 1 (32/500, F1 0,3620), sans dépasser 8 % en absolu.

## Verdict pré-enregistré (critères fixés avant le run)

| critère | 40k seed 2 | statut |
|---|---|---|
| exact réel ≥ 13/61 | 13/61 (21,31 %) | ✅ atteint (égalité au seuil) |
| littérature > 32/300 | 44/300 (14,67 %) | ✅ atteint |
| gabarits ≥ 90 % (random et lexical) | 99,5 % et 97,0 % | ✅ atteint |
| parse réel 61/61 | 61/61 | ✅ atteint |
| **verdict** | **positif** | négatif nommé « bruit de graine » non retenu |

**Lecture** : la règle pré-enregistrée est `(exact réel ≥ 13/61 ou littérature > 32/300)` avec gabarits ≥ 90 % et parse 61/61 ; les deux branches du « ou » sont satisfaites et les deux contrôles sont au vert, donc le verdict est **positif**. La réplication est en revanche **partielle sur l'ampleur** : l'exact réel est à l'égalité du seuil et recule d'un item face à la graine 1, et le F1 réel reste sous 32k et sous la graine 1 ; le gain en littérature (+2 items sur la graine 1) et en externe (+4 items sur la graine 1) ne compense pas la baisse du F1 réel.

## Contrôles

- **Gabarits ≥ 90 %** : seed 2 random 199/200 (99,5 %), lexical 194/200 (97,0 %) — tous deux ≥ 90 %, aucun oubli ; références 32k 198/200 (99,0 %) / 193/200 (96,5 %) et seed 1 200/200 (100,0 %) / 192/200 (96,0 %).
- **Parse** : seed 2 100 % sur les 5 jeux (réel 61/61, littérature 300/300, externe 500/500, gabarits 200/200 et 200/200) ; seed 1 externe 499/500 (99,8 %), le reste 100 % ; 32k externe 498/500 (99,6 %), le reste 100 %.
- **Fuite des 61 phrases réelles** : **0/61** phrase entière retrouvée dans `work/n1-naturel-10x/train_mix10.jsonl` (présent, 44 000 lignes ; normalisation NFC + minuscules + espaces, égalité et sous-chaîne > 25 car. : 0 égalité, 0 sous-chaîne > 25 car.). Recoupements partiels courts seulement : « le grand lit. » (13 car.) inclus dans une phrase littéraire plus longue, et « la voisine arrive » (18 car.) si la ponctuation est retirée ; aucune phrase complète du test n'est présente.
- **Déterminisme** : évaluation reproductible — réexécution CPU des 61 items réels sur le checkpoint seed 2 (`PYTHONPATH=. python3 tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt --data work/n1-neural/test_reel_64.jsonl --max-octets 320 --device cpu --json /tmp/seed2_det_reel64.json`) : **identique** au JSON enregistré (13/61, F1 0,4834, parse 61/61, comparaison champ pour champ `a == b` vraie) ; décodage greedy (argmax), sans échantillonnage ; entraînement à graine fixée (`torch.manual_seed(seed)`), hyperparamètres identiques à la graine 1 sauf `seed`, mais **déterminisme de l'entraînement non rejoué** (un seul run par graine).
- **Contrôle négatif** : ce qui échoue — pas de gain de F1 réel (0,4834 vs 0,5046 à 32k et 0,4909 à la graine 1) et exact réel inférieur d'un item à la graine 1 (13 vs 14/61), bien que le seuil pré-enregistré soit atteint par égalité. Références non rejouées : q28 sans SFT 0/61 réel et 0/100 naturel ; sans mélange synthétique, gabarits oubliés à 10–13,5 % (nuit 16/12).

## Limites / ce qui pourrait le rendre faux

- **Deux graines seulement** (`seed 1`, `seed 2`) : aucune variance robuste ni intervalle de confiance ; les écarts de 1 item sur 61, 2 sur 300 et 1–4 sur 200–500 sont compatibles avec du bruit.
- **Même mélange, même initialisation, même lr** : `train_mix10.jsonl` (44 000 paires) continué depuis le même checkpoint 32k, 8 000 pas, lr 1e-5 fixe, sans balayage ni sélection sur validation.
- **Cible = sorties du N1 classique**, pas de gold humain : l'exact strict et le F1 sont sensibles aux variantes de forme.
- **Externe meilleur pour la graine 2** (36/500 = 7,20 %, F1 0,3738) devant 32k (33/500, 6,60 %, F1 0,3544) et la graine 1 (32/500, 6,40 %, F1 0,3620) : à nommer comme le seul gain net de la réplication, mais il reste bas en absolu et l'écart de 4 items sur 500 peut être du bruit.
- **F1 réel** : 0,4834, sous 32k (0,5046) et sous la graine 1 (0,4909) ; F1 littérature 0,4157, sous la graine 1 (0,4267) malgré +2 items exacts.
- **Exact réel à 13/61 par égalité au seuil** : aucune marge ; littérature 44/300 (+2 items sur la graine 1) et gabarits dans le bruit de 1–2 items.
- **Déterminisme de l'entraînement non testé** ; base 32k non réévaluée ; contrôles négatifs de référence non rejoués.

## Fichiers et commandes

- **Pré-enregistrement** : [`../work/nuit-1218/prereg-n1-40k-seed2.md`](../work/nuit-1218/prereg-n1-40k-seed2.md) (référencé, non réécrit) ; **rapport de référence** : [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md).
- **JSON strict** : [`n1-40k-seed2.json`](n1-40k-seed2.json) (`json.dumps(..., allow_nan=False)`).
- **Évaluations seed 2** : `work/nuit-1218/n1/q28_nat10_40k_seed2_{reel64,naturel,externe,template_random,template_lexical}.json` ; **seed 1** : `work/nuit-1218/n1/q28_nat10_40k_*.json` ; **32k (réf.)** : `work/n1-neural/evals/q28_nat10_32k_*.json`.
- **Checkpoints** : `work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt` (+ `.pt.json`), init `work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt` ; lancement `work/nuit-1218/lancer_n1_seed2_40k.sh`.
- **Commande d'éval** : `PYTHONPATH=. python3 tools/n1_neural_rsn.py eval --modele <ckpt> --data <jeu> --json <sortie> --max-octets 320 --device cuda` (gabarits avec `--limite 200` ; script de lancement en device cuda).
- **Intégrité** : aucun fichier existant modifié, aucun commit, aucun `git add`, seuls les deux livrables `reports/rapport-n1-40k-seed2.md` et `reports/n1-40k-seed2.json` créés ; `en-cours`/`roadmap`/`AGENTS`/`journal` non touchés.
