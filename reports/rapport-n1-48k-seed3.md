# N1 nat10 48k graine 3 — réplication à 3 graines : 15/61 exact réel, 43/300 littérature, 37/500 externe
**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 15/61 ≥ 11/61 et littérature 43/300 > 32/300, avec gabarits 99,0 % / 96,5 % ≥ 90 % et parse 61/61 ; sur 3 graines 48k, la graine 3 est la meilleure en exact réel (15/61) et en externe (37/500) mais la moins bonne en littérature (43/300) et en gabarit lexical (193/200).
- **Chiffre** : 48k graine 3 — réel **15/61** exact (24,59 %, F1 **0,5046**, parse 61/61), littérature **43/300** (14,33 %, F1 0,4237, parse 299/300), externe **37/500** (7,40 %, F1 0,3592, parse 498/500), gabarits 198/200 (99,0 %, F1 0,9927) et 193/200 (96,5 %, F1 0,9763), parse 200/200 partout ; 3 graines 48k — exact réel moyen **12,67** (écart-type ddof=1 2,08 ; 11–15), F1 réel 0,4903 (0,0164), littérature moyenne 45,00 (2,00 ; 43–47, F1 0,4278 ± 0,0051), externe moyen 31,00 (5,29 ; 27–37, F1 0,3605 ± 0,0024) ; 3 graines 40k — exact réel 14,33 ± 1,53, littérature 43,67 ± 1,53 (F1 0,4233 ± 0,0066), externe 35,67 ± 3,51 (F1 0,3653 ± 0,0075).
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux identiques (JSON complets `work/nuit-1218/n1/q28_nat10_48k_seed3_*.json`, n = 61/300/500/200/200) ; références reprises des rapports [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md), [`rapport-n1-40k-seed3.md`](rapport-n1-40k-seed3.md) et [`rapport-n1-48k-seed2.md`](rapport-n1-48k-seed2.md), base 32k des JSON `work/n1-neural/evals/q28_nat10_32k_*.json`, sans réévaluation.
- **Dispositif** : q28 142 M (141 935 400 paramètres) ; init `work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt` (40k graine 3), même mélange `work/n1-naturel-10x/train_mix10.jsonl` (44 000 paires), 8 000 pas, lot 4, maxlen 300, lr 5e-6, **seed 3**, GPU1, 1 216,0 s (première tentative 02:30 rc=1, relance réussie 03:25–04:15) ; pré-enregistrement [`prereg-n1-48k-seed3.md`](../work/nuit-1218/prereg-n1-48k-seed3.md) (2026-12-19 00:25 EST, avant lancement), référencé sans réécriture ; lancement `work/nuit-1218/lancer_n1_seed3_48k.sh`.
- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,0 % (random) et 96,5 % (lexical), parse réel 61/61, parse 200/200 sur les gabarits ; fuite 0/61 phrase réelle dans `train_mix10.jsonl` (vérifiée : égalité normalisée et sous-chaîne > 25 car., 0/61) ; déterminisme d'évaluation CPU vérifié sur 2 items (deux passages identiques champ pour champ, `a == b` vraie) ; **ce qui échoue** : 48k graine 3 inférieur à 40k graine 3 en exact réel (15 vs 16/61), littérature (43 vs 45/300), externe (37 vs 39/500) et gabarit random (198 vs 199) ; sous 48k graine 2 en littérature (43 vs 47) et lexical (193 vs 197) ; F1 réel 0,5046 sous 40k graine 3 (0,5061) ; moyenne 48k sous 40k en exact (12,67 vs 14,33) et externe (31,00 vs 35,67) ; littérature 48k meilleure en moyenne (45,00 vs 43,67) mais perd à la graine 3 ; parse non parfait (299/300, 498/500).
- **Ce qui pourrait le rendre faux** : effectifs faibles et variabilité inter-graines importante à 48k (4 items sur réel/littérature, 10/500 sur externe, 1–4 sur gabarits), trois graines seulement partageant init/mélange/lr, cibles N1 classique sans gold humain, direction 48k vs 40k en littérature incohérente entre graines (+3/+3/−2), F1 réel sous 40k graine 3, externe bas en absolu (7,40 %), parse non parfait, déterminisme de l'entraînement non rejoué, réexécution complète des 61 items non faite.

## Résultats comparatifs (0-shot, sans réglage sur les tests)

| jeu | modèle | n | exact | taux exact | parse | taux parse | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| 61 réelles | 32k (réf.) | 61 | 11 | 18,03 % | 61 | 100,00 % | 0,5046 |
| 61 réelles | 40k seed 1 | 61 | 14 | 22,95 % | 61 | 100,00 % | 0,4909 |
| 61 réelles | 40k seed 2 | 61 | 13 | 21,31 % | 61 | 100,00 % | 0,4834 |
| 61 réelles | 40k seed 3 | 61 | 16 | 26,23 % | 61 | 100,00 % | 0,5061 |
| 61 réelles | 48k seed 1 | 61 | 11 | 18,03 % | 61 | 100,00 % | 0,4724 |
| 61 réelles | 48k seed 2 | 61 | 12 | 19,67 % | 61 | 100,00 % | 0,4939 |
| 61 réelles | 48k seed 3 | 61 | 15 | 24,59 % | 61 | 100,00 % | 0,5046 |
| littérature | 32k (réf.) | 300 | 32 | 10,67 % | 300 | 100,00 % | 0,3796 |
| littérature | 40k seed 1 | 300 | 42 | 14,00 % | 300 | 100,00 % | 0,4267 |
| littérature | 40k seed 2 | 300 | 44 | 14,67 % | 300 | 100,00 % | 0,4157 |
| littérature | 40k seed 3 | 300 | 45 | 15,00 % | 299 | 99,67 % | 0,4275 |
| littérature | 48k seed 1 | 300 | 45 | 15,00 % | 299 | 99,67 % | 0,4336 |
| littérature | 48k seed 2 | 300 | 47 | 15,67 % | 297 | 99,00 % | 0,4262 |
| littérature | 48k seed 3 | 300 | 43 | 14,33 % | 299 | 99,67 % | 0,4237 |
| externe | 32k (réf.) | 500 | 33 | 6,60 % | 498 | 99,60 % | 0,3544 |
| externe | 40k seed 1 | 500 | 32 | 6,40 % | 499 | 99,80 % | 0,3620 |
| externe | 40k seed 2 | 500 | 36 | 7,20 % | 500 | 100,00 % | 0,3738 |
| externe | 40k seed 3 | 500 | 39 | 7,80 % | 496 | 99,20 % | 0,3600 |
| externe | 48k seed 1 | 500 | 27 | 5,40 % | 498 | 99,60 % | 0,3632 |
| externe | 48k seed 2 | 500 | 29 | 5,80 % | 499 | 99,80 % | 0,3590 |
| externe | 48k seed 3 | 500 | 37 | 7,40 % | 498 | 99,60 % | 0,3592 |
| gabarits random | 32k (réf.) | 200 | 198 | 99,00 % | 200 | 100,00 % | 0,9973 |
| gabarits random | 40k seed 1 | 200 | 200 | 100,00 % | 200 | 100,00 % | 1,0000 |
| gabarits random | 40k seed 2 | 200 | 199 | 99,50 % | 200 | 100,00 % | 0,9982 |
| gabarits random | 40k seed 3 | 200 | 199 | 99,50 % | 200 | 100,00 % | 0,9945 |
| gabarits random | 48k seed 1 | 200 | 199 | 99,50 % | 200 | 100,00 % | 0,9991 |
| gabarits random | 48k seed 2 | 200 | 198 | 99,00 % | 200 | 100,00 % | 0,9963 |
| gabarits random | 48k seed 3 | 200 | 198 | 99,00 % | 200 | 100,00 % | 0,9927 |
| gabarits lexical | 32k (réf.) | 200 | 193 | 96,50 % | 200 | 100,00 % | 0,9790 |
| gabarits lexical | 40k seed 1 | 200 | 192 | 96,00 % | 200 | 100,00 % | 0,9720 |
| gabarits lexical | 40k seed 2 | 200 | 194 | 97,00 % | 200 | 100,00 % | 0,9808 |
| gabarits lexical | 40k seed 3 | 200 | 192 | 96,00 % | 200 | 100,00 % | 0,9720 |
| gabarits lexical | 48k seed 1 | 200 | 195 | 97,50 % | 200 | 100,00 % | 0,9843 |
| gabarits lexical | 48k seed 2 | 200 | 197 | 98,50 % | 200 | 100,00 % | 0,9913 |
| gabarits lexical | 48k seed 3 | 200 | 193 | 96,50 % | 200 | 100,00 % | 0,9763 |

## Écarts et variabilité inter-graines

- **48k graine 3 vs 48k graine 2 (même palier)** : exact réel +3/61 (12 → 15, +4,92 pt), F1 réel +0,0107 (0,4939 → 0,5046), parse inchangé 61/61 ; littérature −4/300 (47 → 43, −1,33 pt), F1 littérature −0,0025 (0,4262 → 0,4237), parse +2 (297 → 299) ; externe +8/500 (29 → 37, +1,60 pt), F1 +0,0002 (0,3590 → 0,3592), parse −1 (499 → 498) ; gabarits random 0 item (198 → 198, F1 −0,0036), lexical −4 items (197 → 193, −2,0 pt, F1 −0,0150).
- **48k graine 3 vs 48k graine 1 (même palier)** : exact réel +4/61 (11 → 15, +6,56 pt), F1 réel +0,0322 (0,4724 → 0,5046), parse inchangé ; littérature −2/300 (45 → 43, −0,67 pt), F1 −0,0099, parse inchangé (299) ; externe +10/500 (27 → 37, +2,00 pt), F1 −0,0040 (0,3632 → 0,3592), parse inchangé (498) ; gabarits random −1 item (199 → 198), lexical −2 items (195 → 193).
- **48k graine 3 vs 40k graine 3 (continuation)** : exact réel −1/61 (16 → 15, −1,64 pt), F1 réel −0,0015 (0,5061 → 0,5046), parse inchangé ; littérature −2/300 (45 → 43, −0,67 pt), F1 −0,0038 (0,4275 → 0,4237), parse inchangé (299 → 299) ; externe −2/500 (39 → 37, −0,40 pt), F1 −0,0008 (0,3600 → 0,3592), parse +2 (496 → 498) ; gabarits random −1 item (199 → 198, F1 −0,0018), lexical +1 item (192 → 193, +0,5 pt, F1 +0,0043).
- **48k graine 3 vs 32k (référence)** : exact réel +4/61 (11 → 15, +6,56 pt), F1 réel égal 0,5046 ; littérature +11/300 (32 → 43, +3,67 pt), F1 +0,0441 (0,3796 → 0,4237) ; externe +4/500 (33 → 37, +0,80 pt), F1 +0,0048 (0,3544 → 0,3592), parse inchangé (498) ; gabarits random 198/200 (0 item, F1 −0,0046), lexical 193/200 (0 item, F1 −0,0027).
- **Arbitrage 40k vs 48k sur 3 graines** : 40k est meilleur en **exact réel** (moyenne 14,33 vs 12,67 items ; direction cohérente −3/−1/−1 pour 48k vs 40k) et en **externe** (35,67 vs 31,00 ; −5/−7/−2) ; 48k est meilleur en **littérature** en moyenne (45,00 vs 43,67 ; F1 0,4278 vs 0,4233) mais la direction est incohérente entre graines (+3/+3/−2 à 48k vs 40k) ; en **F1 réel**, la graine 3 48k (0,5046) est le meilleur F1 des 48k et dépasse la moyenne 40k (0,4935), mais reste 0,0015 sous 40k graine 3 (0,5061) ; la moyenne 48k du F1 réel (0,4903 ± 0,0164) reste sous celle de 40k (0,4935 ± 0,0116).
- **Variabilité inter-graines (3 graines par palier)** : à 48k, réel exact 11–15/61 (écart 4 items = 6,56 pt ; F1 0,4724–0,5046, écart 0,0322 ; moyenne 12,67 ± 2,08 ; F1 0,4903 ± 0,0164), littérature 43–47/300 (écart 4 items = 1,33 pt ; F1 0,4237–0,4336, écart 0,0099 ; moyenne 45,00 ± 2,00 ; F1 0,4278 ± 0,0051), externe 27–37/500 (écart 10 items = 2,00 pt ; F1 0,3590–0,3632, écart 0,0042 ; moyenne 31,00 ± 5,29 ; F1 0,3605 ± 0,0024), gabarits 198–199/200 (random, 1 item ; moyenne 198,33 ± 0,58) et 193–197/200 (lexical, 4 items, 2,0 pt ; moyenne 195,00 ± 2,00). À 40k, réel exact 13–16/61 (moyenne 14,33 ± 1,53), littérature 42–45/300 (43,67 ± 1,53), externe 32–39/500 (35,67 ± 3,51), gabarits 199–200 et 192–194. Les écarts inter-graines (1–10 items) sont de faible amplitude mais l'externe à 48k varie de 10 items : aucun effet graine robuste n'est démontré, et la variabilité inter-graines doit être nommée avant tout écart de 1–4 items.

## Verdict pré-enregistré (critères fixés avant le run)

| critère | 48k seed 3 | statut |
|---|---|---|
| exact réel ≥ 11/61 | 15/61 (24,59 %) | ✅ atteint (+4 items) |
| littérature > 32/300 | 43/300 (14,33 %) | ✅ atteint (+11 items) |
| gabarits ≥ 90 % (random et lexical) | 99,0 % et 96,5 % | ✅ atteint |
| parse réel 61/61 | 61/61 | ✅ atteint |
| **verdict** | **positif** | négatif nommé non retenu |

**Lecture** : la règle pré-enregistrée est `exact réel ≥ 11/61 et littérature > 32/300`, avec gabarits ≥ 90 % et parse 61/61 ; les quatre critères sont satisfaits, donc le verdict est **positif**. La réplication à 3 graines est **contrastée** : la graine 3 48k est la meilleure des 48k en exact réel (15/61) et en externe (37/500), mais la moins bonne en littérature (43/300) et en gabarit lexical (193/200). L'arbitrage moyen est net sur l'exact réel et l'externe au profit de 40k, et sur la littérature au profit de 48k ; le F1 réel de la graine 3 48k (0,5046) est au-dessus de la moyenne 40k (0,4935) et des graines 48k 1/2, mais 0,0015 sous 40k graine 3 (0,5061). Le seuil d'exact ≥ 11/61 est un plancher de réplication, pas une supériorité sur 40k. Les écarts de 1–4 items entre graines 48k, et 10 items en externe, nomment une variabilité inter-graines qui interdit de lire ces écarts comme un effet robuste.

## Contrôles

- **Gabarits ≥ 90 %** : 48k seed 3 random 198/200 (99,0 %), lexical 193/200 (96,5 %) — tous deux ≥ 90 %, **aucun oubli** ; échecs random concentrés sur `trans` (44/46), `est_lieu` 54/54, `intr` 55/55 et `intr_lieu` 45/45 parfaits ; lexical : `intr_lieu` 54/57, `trans` 61/64, `est_lieu` 50/51, `intr` 28/28. Références : 48k seed 1 199/200 (99,5 %) / 195/200 (97,5 %) ; 48k seed 2 198/200 (99,0 %) / 197/200 (98,5 %) ; 40k seed 3 199/200 (99,5 %) / 192/200 (96,0 %) ; 32k 198/200 (99,0 %) / 193/200 (96,5 %).
- **Parse** : 48k seed 3 réel 61/61 (100 %), littérature 299/300 (99,67 %), externe 498/500 (99,6 %), gabarits 200/200 et 200/200 ; 48k seed 1 299/300 et 498/500 ; 48k seed 2 297/300 et 499/500 ; 40k seed 3 réel 61/61, littérature 299/300, externe 496/500.
- **Fuite des 61 phrases réelles** : **0/61** phrase entière retrouvée dans `work/n1-naturel-10x/train_mix10.jsonl` (44 000 lignes ; normalisation NFC + minuscules + espaces, égalité et sous-chaîne > 25 car. : 0 égalité, 0 sous-chaîne > 25 car.), vérifié dans cette passe.
- **Déterminisme** : évaluation reproductible — deux passages CPU sur les 2 premiers items réels (sous-ensemble `/tmp` dérivé de `work/n1-neural/test_reel_64.jsonl`, `~/gpu-env/bin/python`) donnent des JSON **identiques champ pour champ** (`a == b` vraie ; 0/2 exact, parse 2/2, F1 0,2857) ; décodage greedy (argmax), sans échantillonnage ; entraînement à graine fixée (`torch.manual_seed(seed)`), hyperparamètres identiques aux graines 1/2 sauf `seed`, mais **déterminisme de l'entraînement non rejoué** (un seul run par graine). La réexécution CPU complète des 61 items n'a pas été faite dans le délai de la fiche (contrôle sur 2 items seulement).
- **Contrôle négatif** : ce qui échoue — 48k graine 3 inférieur à 40k graine 3 en exact réel (15 vs 16/61), littérature (43 vs 45/300), externe (37 vs 39/500), gabarit random (198 vs 199) ; inférieur à 48k graine 2 en littérature (43 vs 47) et lexical (193 vs 197) ; F1 réel 0,5046 sous 40k graine 3 (0,5061) ; moyenne 48k sous 40k en exact (12,67 vs 14,33) et externe (31,00 vs 35,67) ; parse littérature 299/300 et externe 498/500 non parfaits. Références non rejouées : q28 sans SFT 0/61 réel et 0/100 naturel ; sans mélange synthétique, gabarits oubliés à 10–13,5 % (nuit 16/12).

## Limites / ce qui pourrait le rendre faux

- **Trois graines par palier** (`seed 1`, `seed 2`, `seed 3`) : écart-type ddof=1 descriptif, pas d'intervalle de confiance ni de test ; à 48k les écarts inter-graines sont de 4 items sur le réel et la littérature, 10/500 sur l'externe (27–37), 1–4 sur les gabarits — compatibles avec du bruit pour l'essentiel, mais l'écart externe de 10 items est substantiel.
- **Même mélange, même chaîne, même lr** : `train_mix10.jsonl` (44 000 paires) continué depuis 40k graine 3, 8 000 pas, lr 5e-6 fixe, sans balayage ni sélection sur validation ; les trois graines partagent init/mix/lr.
- **Cible = sorties du N1 classique**, pas de gold humain : l'exact strict et le F1 sont sensibles aux variantes de forme.
- **48k ne domine pas 40k** : sur 3 graines, 40k meilleur en exact réel (14,33 vs 12,67) et externe (35,67 vs 31,00) ; 48k meilleur en littérature en moyenne (45,00 vs 43,67 ; F1 0,4278 vs 0,4233) mais perd à la graine 3 (43 vs 45/300) et la direction inter-graines est incohérente (+3/+3/−2).
- **F1 réel** : graine 3 48k 0,5046 = meilleur F1 48k, au-dessus de la moyenne 40k (0,4935), mais 0,0015 sous 40k graine 3 (0,5061) et égal à 32k (0,5046) ; moyenne 48k 0,4903 < 40k 0,4935. **Externe** moyen 48k 31,00/500 (6,20 %) < 40k 35,67/500 (7,13 %) et bas en absolu ; **littérature** 43/300 (14,33 %) à la graine 3 sous la graine 2 (47/300).
- **Marges** : exact réel 15/61, +4 items au-dessus du seuil pré-enregistré (≥ 11/61) ; gabarits 198/200 et 193/200 dans le bruit de 1–4 items ; parse littérature 299/300 (1 non parsé) et externe 498/500 (2 non parsés).
- **Non testé** : déterminisme de l'entraînement ; réexécution d'évaluation complète des 61 items (contrôle sur 2 items seulement) ; base 32k non réévaluée ; contrôles négatifs de référence (q28 sans SFT, sans mélange synthétique) non rejoués ; critère global 50 % exact / F1 0,5 toujours non atteint.

## Fichiers et commandes

- **Pré-enregistrement** : [`../work/nuit-1218/prereg-n1-48k-seed3.md`](../work/nuit-1218/prereg-n1-48k-seed3.md) (référencé, non réécrit) ; **rapports de référence** : [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md), [`rapport-n1-40k-seed3.md`](rapport-n1-40k-seed3.md) et [`rapport-n1-48k-seed2.md`](rapport-n1-48k-seed2.md).
- **JSON strict** : [`n1-48k-seed3.json`](n1-48k-seed3.json) (`json.dump(..., allow_nan=False)`).
- **Évaluations seed 3 48k** : `work/nuit-1218/n1/q28_nat10_48k_seed3_{reel64,naturel,externe,template_random,template_lexical}.json` ; **seed 1 48k** : `work/nuit-1218/n1/q28_nat10_48k_*.json` ; **seed 2 48k** : `work/nuit-1218/n1/q28_nat10_48k_seed2_*.json` ; **40k seed 3** : `work/nuit-1218/n1/q28_nat10_40k_seed3_*.json` ; **40k seed 1/2** : `work/nuit-1218/n1/q28_nat10_40k_*.json` et `..._seed2_*.json` ; **32k (réf.)** : `work/n1-neural/evals/q28_nat10_32k_*.json`.
- **Checkpoints** : `work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt` (+ `.pt.json`), init `work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt` ; lancement `work/nuit-1218/lancer_n1_seed3_48k.sh`.
- **Commande d'éval** : `PYTHONPATH=. python3 tools/n1_neural_rsn.py eval --modele <ckpt> --data <jeu> --json <sortie> --max-octets 320 --device cuda` (gabarits avec `--limite 200` ; script de lancement en device cuda).
- **Intégrité** : aucun fichier existant modifié, aucun commit, aucun `git add`, seuls les deux livrables `reports/rapport-n1-48k-seed3.md` et `reports/n1-48k-seed3.json` créés ; `en-cours`/`roadmap`/`AGENTS`/`journal` non touchés.
