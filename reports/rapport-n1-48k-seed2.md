# N1 nat10 48k graine 2 — réplication : 12/61 exact réel, 47/300 littérature, 29/500 externe
**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 12/61 ≥ 11/61 et littérature 47/300 > 32/300, avec gabarits 99,0 % / 98,5 % ≥ 90 % et parse 61/61 ; 48k graine 2 fait toutefois moins bien que 40k graine 2 en exact (12 vs 13) et mieux en littérature (47 vs 44/300).
- **Chiffre** : 48k graine 2 — réel 12/61 exact (19,67 %, F1 0,4939, parse 61/61), littérature 47/300 (15,67 %, F1 0,4262, parse 297/300), externe 29/500 (5,80 %, F1 0,3590, parse 499/500), gabarits 198/200 (99,0 %, F1 0,9963) et 197/200 (98,5 %, F1 0,9913), parse 200/200 partout.
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux identiques (JSON complets `work/nuit-1218/n1/q28_nat10_48k_seed2_*.json`, n = 61/300/500/200/200) ; références reprises des rapports [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md) et [`rapport-n1-40k-seed2.md`](rapport-n1-40k-seed2.md) sans réévaluation.
- **Dispositif** : q28 142 M (141 935 400 paramètres) ; init `work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt` (40k graine 2), même mélange `work/n1-naturel-10x/train_mix10.jsonl` (44 000 paires), 8 000 pas, lot 4, maxlen 300, lr 5e-6, **seed 2**, GPU0, 1 448,4 s ; pré-enregistrement [`prereg-n1-48k-seed2.md`](../work/nuit-1218/prereg-n1-48k-seed2.md) (2026-12-18 23:38 EST, avant lancement), référencé sans réécriture ; lancement `work/nuit-1218/lancer_n1_seed2_48k.sh`.
- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,0 % (random) et 98,5 % (lexical), parse réel 61/61, parse 200/200 sur les gabarits ; fuite 0/61 phrase réelle dans `train_mix10.jsonl` (vérifiée : égalité normalisée et sous-chaîne > 25 car., 0/61) ; **ce qui échoue** : 48k graine 2 répresse face à 40k graine 2 en exact réel (12 vs 13/61), en externe (29 vs 36/500) et en gabarit random (198 vs 199), et son F1 réel (0,4939) reste sous 32k (0,5046) ; la continuation gagne la littérature (47 vs 44/300) mais perd l'exact.
- **Ce qui pourrait le rendre faux** : effectifs faibles (1/61, 1–7/200–500 dans le bruit), deux graines par palier seulement, même mélange/lr/chaîne 40k seed2, cibles N1 classique sans gold humain, seuil exact ≥ 11/61 dépassé d'un item, externe bas en absolu (5,80 %), déterminisme de l'entraînement non rejoué.

## Résultats comparatifs (0-shot, sans réglage sur les tests)

| jeu | modèle | n | exact | taux exact | parse | taux parse | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| 61 réelles | 32k (réf.) | 61 | 11 | 18,03 % | 61 | 100,0 % | **0,5046** |
| 61 réelles | 40k seed 1 | 61 | **14** | **22,95 %** | 61 | 100,0 % | 0,4909 |
| 61 réelles | 48k seed 1 | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,4724 |
| 61 réelles | 40k seed 2 | 61 | 13 | 21,31 % | 61 | 100,0 % | 0,4834 |
| 61 réelles | 48k seed 2 | 61 | 12 | 19,67 % | 61 | 100,0 % | 0,4939 |
| littérature | 32k (réf.) | 300 | 32 | 10,67 % | **300** | **100,0 %** | 0,3796 |
| littérature | 40k seed 1 | 300 | 42 | 14,00 % | **300** | **100,0 %** | 0,4267 |
| littérature | 48k seed 1 | 300 | 45 | 15,00 % | 299 | 99,67 % | **0,4336** |
| littérature | 40k seed 2 | 300 | 44 | 14,67 % | **300** | **100,0 %** | 0,4157 |
| littérature | 48k seed 2 | 300 | **47** | **15,67 %** | 297 | 99,00 % | 0,4262 |
| externe | 32k (réf.) | 500 | 33 | 6,60 % | 498 | 99,6 % | 0,3544 |
| externe | 40k seed 1 | 500 | 32 | 6,40 % | 499 | 99,8 % | 0,3620 |
| externe | 48k seed 1 | 500 | 27 | 5,40 % | 498 | 99,6 % | 0,3632 |
| externe | 40k seed 2 | 500 | **36** | **7,20 %** | **500** | **100,0 %** | **0,3738** |
| externe | 48k seed 2 | 500 | 29 | 5,80 % | 499 | 99,8 % | 0,3590 |
| gabarits random | 32k (réf.) | 200 | 198 | 99,0 % | 200 | 100,0 % | 0,9973 |
| gabarits random | 40k seed 1 | 200 | **200** | **100,0 %** | 200 | 100,0 % | **1,0000** |
| gabarits random | 48k seed 1 | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9991 |
| gabarits random | 40k seed 2 | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9982 |
| gabarits random | 48k seed 2 | 200 | 198 | 99,0 % | 200 | 100,0 % | 0,9963 |
| gabarits lexical | 32k (réf.) | 200 | 193 | 96,5 % | 200 | 100,0 % | 0,9790 |
| gabarits lexical | 40k seed 1 | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |
| gabarits lexical | 48k seed 1 | 200 | 195 | 97,5 % | 200 | 100,0 % | 0,9843 |
| gabarits lexical | 40k seed 2 | 200 | 194 | 97,0 % | 200 | 100,0 % | 0,9808 |
| gabarits lexical | 48k seed 2 | 200 | **197** | **98,5 %** | 200 | 100,0 % | **0,9913** |

## Écarts et variabilité inter-graines

- **48k graine 2 vs graine 1 (même palier)** : exact réel +1/61 (11 → 12, +1,64 pt), F1 réel +0,0215 (0,4724 → 0,4939), parse inchangé 61/61 ; littérature +2/300 (45 → 47, +0,67 pt), F1 littérature −0,0074 (0,4336 → 0,4262), parse −2 (299 → 297, 99,67 → 99,00 %) ; externe +2/500 (27 → 29, +0,40 pt), F1 −0,0042 (0,3632 → 0,3590), parse +1 (498 → 499, 99,6 → 99,8 %) ; gabarits random −1 item (199 → 198, −0,5 pt), F1 −0,0028 ; gabarits lexical +2 items (195 → 197, +1,0 pt), F1 +0,0070.
- **48k graine 2 vs 40k graine 2 (continuation)** : exact réel −1/61 (13 → 12, −1,64 pt), F1 réel +0,0105 (0,4834 → 0,4939), parse inchangé 61/61 ; littérature +3/300 (44 → 47, +1,00 pt), F1 +0,0105 (0,4157 → 0,4262), parse −3 (300 → 297, 100,0 → 99,00 %) ; externe −7/500 (36 → 29, −1,40 pt), F1 −0,0148 (0,3738 → 0,3590), parse −1 (500 → 499, 100,0 → 99,8 %) ; gabarits random −1 item (199 → 198), F1 −0,0019 ; gabarits lexical +3 items (194 → 197, +1,5 pt), F1 +0,0105.
- **48k graine 2 vs 32k** : exact réel +1/61 (11 → 12, +1,64 pt), F1 réel −0,0107 (0,5046 → 0,4939) ; littérature +15/300 (32 → 47, +5,00 pt), F1 +0,0466 (0,3796 → 0,4262) ; externe −4/500 (33 → 29, −0,80 pt), F1 +0,0046 (0,3544 → 0,3590), parse +1 ; gabarits random 0 item (198 → 198, F1 −0,0010), lexical +4 items (193 → 197, +2,0 pt, F1 +0,0123).
- **48k graine 2 vs 40k graine 1** : exact réel −2/61 (14 → 12, −3,28 pt), F1 +0,0030 ; littérature +5/300 (42 → 47, +1,67 pt), F1 −0,0005 ; externe −3/500 (32 → 29, −0,60 pt), F1 −0,0030 ; gabarits random −2 items (200 → 198), lexical +5 items (192 → 197).
- **Variabilité inter-graines (2 graines par palier)** : à 48k, réel exact 11–12/61 (écart 1 item = 1,64 pt ; F1 0,4724–0,4939, écart 0,0215), littérature 45–47/300 (écart 2 items = 0,67 pt ; F1 0,4262–0,4336, écart 0,0074 ; parse 297–299), externe 27–29/500 (écart 2 items = 0,40 pt ; F1 0,3590–0,3632, écart 0,0042), gabarits 198–199/200 (random, 0,5 pt) et 195–197/200 (lexical, 1,0 pt). À 40k, réel exact 13–14/61 (écart 1), littérature 42–44/300 (écart 2), externe 32–36/500 (écart 4), gabarits 199–200 (random) et 192–194 (lexical). Tous les écarts inter-graines sont de faible amplitude (1–4 items) et compatibles avec du bruit d'échantillonnage ; aucun effet graine robuste n'est démontré. La direction 48k vs 40k est en revanche cohérente entre graines pour la littérature (+3/300 dans les deux : 42 → 45 et 44 → 47), l'exact réel (−3 et −1) et l'externe (−5 et −7).

## Verdict pré-enregistré (critères fixés avant le run)

| critère | 48k seed 2 | statut |
|---|---|---|
| exact réel ≥ 11/61 | 12/61 (19,67 %) | ✅ atteint (+1 item) |
| littérature > 32/300 | 47/300 (15,67 %) | ✅ atteint |
| gabarits ≥ 90 % (random et lexical) | 99,0 % et 98,5 % | ✅ atteint |
| parse réel 61/61 | 61/61 | ✅ atteint |
| **verdict** | **positif** | négatif nommé non retenu |

**Lecture** : la règle pré-enregistrée est `exact réel ≥ 11/61 et littérature > 32/300`, avec gabarits ≥ 90 % et parse 61/61 ; les quatre critères sont satisfaits, donc le verdict est **positif**. La réplication est **contrastée** : 48k graine 2 fait moins bien que 40k graine 2 en exact réel (12 vs 13/61), en externe (29 vs 36/500) et en gabarit random (198 vs 199), mais mieux en littérature (47 vs 44/300), en gabarit lexical (197 vs 194) et en F1 réel (0,4939 vs 0,4834). Le seuil d'exact ≥ 11/61 est un plancher de réplication, pas une supériorité sur 40k graine 2. Les écarts entre graines 1 et 2 à 48k (1–2 items) nomment une variabilité inter-graines modérée qui interdit de lire ces écarts comme un effet robuste.

## Contrôles

- **Gabarits ≥ 90 %** : 48k seed 2 random 198/200 (99,0 %), lexical 197/200 (98,5 %) — tous deux ≥ 90 %, **aucun oubli** ; échecs concentrés sur `trans` (45/46) et `intr_lieu` (44/45) en random, et `intr_lieu` (54/57) en lexical ; `est_lieu` et `intr` parfaits (54/54, 55/55, 51/51, 28/28) ; `trans` lexical 64/64. Références : 48k seed 1 199/200 (99,5 %) / 195/200 (97,5 %) ; 40k seed 2 199/200 (99,5 %) / 194/200 (97,0 %) ; 32k 198/200 (99,0 %) / 193/200 (96,5 %).
- **Parse** : 48k seed 2 réel 61/61 (100 %), littérature 297/300 (99,0 %), externe 499/500 (99,8 %), gabarits 200/200 et 200/200 ; 48k seed 1 littérature 299/300 (99,67 %) et externe 498/500 (99,6 %) ; 40k seed 2 100 % sur les 5 jeux.
- **Fuite des 61 phrases réelles** : **0/61** phrase entière retrouvée dans `work/n1-naturel-10x/train_mix10.jsonl` (44 000 lignes ; normalisation NFC + minuscules + espaces, égalité et sous-chaîne > 25 car. : 0 égalité, 0 sous-chaîne > 25 car.), vérifié dans cette passe.
- **Déterminisme** : évaluation reproductible — deux passages CPU sur les 3 premiers items réels (sous-ensemble `/tmp` dérivé de `work/n1-neural/test_reel_64.jsonl`, `~/gpu-env/bin/python`) donnent des JSON **identiques champ pour champ** (`a == b` vraie ; 1/3 exact, parse 3/3, F1 0,5455) ; décodage greedy (argmax), sans échantillonnage ; entraînement à graine fixée (`torch.manual_seed(seed)`), hyperparamètres identiques à la graine 1 sauf `seed` (1 → 2), mais **déterminisme de l'entraînement non rejoué** (un seul run par graine). La réexécution CPU complète des 61 items n'a pas abouti dans le délai de la fiche (première tentative interrompue à 600 s avec l'interpréteur système, second passage avec `~/gpu-env/bin/python` non terminé à la clôture) ; la comparaison champ pour champ au JSON enregistré sur les 61 items n'est donc pas conclue.
- **Contrôle négatif** : ce qui échoue — exact réel inférieur à 40k graine 2 (12 vs 13/61), externe inférieur à 40k graine 2 (29 vs 36/500) et à 32k (29 vs 33/500), gabarit random inférieur à 40k graine 2 (198 vs 199), F1 réel inférieur à 32k (0,4939 vs 0,5046), parse littérature en recul vs 40k graine 2 (297 vs 300/300). Références non rejouées : q28 sans SFT 0/61 réel et 0/100 naturel ; sans mélange synthétique, gabarits oubliés à 10–13,5 % (nuit 16/12).

## Limites / ce qui pourrait le rendre faux

- **Deux graines par palier** (`seed 1`, `seed 2`) : aucune variance robuste ni intervalle de confiance ; les écarts de 1–4 items sur 61/300/500/200 sont compatibles avec du bruit. La variabilité inter-graines à 48k est de 1 item sur le réel, 2 sur la littérature et l'externe, 1–2 sur les gabarits.
- **Même mélange, même chaîne, même lr** : `train_mix10.jsonl` (44 000 paires) continué depuis 40k graine 2, 8 000 pas, lr 5e-6 fixe, sans balayage ni sélection sur validation.
- **Cible = sorties du N1 classique**, pas de gold humain : l'exact strict et le F1 sont sensibles aux variantes de forme.
- **48k ne domine pas 40k graine 2** : −1 exact réel, −7/500 externe, −1 gabarit random, parse littérature 297 vs 300 ; les gains sont en littérature (+3/300), gabarit lexical (+3) et F1 réel (+0,0105). Profil du même type que graine 1 (48k y perdait 3/61 exact et 5/500 externe pour +3/300 littérature).
- **F1 réel** 0,4939 sous 32k (0,5046) ; **externe** 29/500 (5,80 %) sous 32k (33/500) et bas en absolu ; **littérature** 15,67 % exact et F1 0,4262, sous la graine 1 48k en F1 (0,4336) malgré +2 items exacts.
- **Marges faibles** : exact réel 12/61, +1 item au-dessus du seuil pré-enregistré (≥ 11/61) ; gabarits 198/200 et 197/200 dans le bruit de 1–2 items ; parse littérature 297/300 (3 non parsés).
- **Non testé** : déterminisme de l'entraînement ; réexécution d'évaluation complète des 61 items (contrôle sur 3 items seulement) ; base 32k non réévaluée ; contrôles négatifs de référence (q28 sans SFT, sans mélange synthétique) non rejoués ; critère global 50 % exact / F1 0,5 toujours non atteint.

## Fichiers et commandes

- **Pré-enregistrement** : [`../work/nuit-1218/prereg-n1-48k-seed2.md`](../work/nuit-1218/prereg-n1-48k-seed2.md) (référencé, non réécrit) ; **rapports de référence** : [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md) et [`rapport-n1-40k-seed2.md`](rapport-n1-40k-seed2.md).
- **JSON strict** : [`n1-48k-seed2.json`](n1-48k-seed2.json) (`json.dump(..., allow_nan=False)`).
- **Évaluations seed 2 48k** : `work/nuit-1218/n1/q28_nat10_48k_seed2_{reel64,naturel,externe,template_random,template_lexical}.json` ; **seed 1 48k** : `work/nuit-1218/n1/q28_nat10_48k_*.json` ; **40k seed 2** : `work/nuit-1218/n1/q28_nat10_40k_seed2_*.json` ; **40k seed 1** : `work/nuit-1218/n1/q28_nat10_40k_*.json` ; **32k (réf.)** : `work/n1-neural/evals/q28_nat10_32k_*.json`.
- **Checkpoints** : `work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed2.pt` (+ `.pt.json`), init `work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt` ; lancement `work/nuit-1218/lancer_n1_seed2_48k.sh`.
- **Commande d'éval** : `PYTHONPATH=. python3 tools/n1_neural_rsn.py eval --modele <ckpt> --data <jeu> --json <sortie> --max-octets 320 --device cuda` (gabarits avec `--limite 200` ; script de lancement en device cuda).
- **Intégrité** : aucun fichier existant modifié, aucun commit, aucun `git add`, seuls les deux livrables `reports/rapport-n1-48k-seed2.md` et `reports/n1-48k-seed2.json` créés ; `en-cours`/`roadmap`/`AGENTS`/`journal` non touchés.
