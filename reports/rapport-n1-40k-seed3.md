# N1 nat10 40k graine 3 — réplication à 3 graines : 16/61 exact réel, 45/300 littérature, 39/500 externe
**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — exact réel 16/61 ≥ 13/61 et littérature 45/300 > 32/300, avec gabarits 99,5 % / 96,0 % ≥ 90 % et parse 61/61 ; le négatif nommé n'est pas retenu.
- **Chiffre** : 40k graine 3 — réel **16/61** exact (26,23 %, F1 **0,5061**, parse 61/61), littérature **45/300** (15,00 %, F1 0,4275, parse 299/300), externe **39/500** (7,80 %, F1 0,3600, parse 496/500), gabarits 199/200 (99,5 %, F1 0,9945) et 192/200 (96,0 %, F1 0,9720) ; 3 graines 40k — exact réel moyen 14,33 (écart-type ddof=1 1,53), F1 réel moyen 0,4935 (0,0116), littérature moyenne 43,67 (1,53, F1 0,4233 ± 0,0066), externe moyen 35,67 (3,51, F1 0,3653 ± 0,0075).
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux identiques (JSON complets `work/nuit-1218/n1/q28_nat10_40k_seed3_*.json`, n = 61/300/500/200/200) ; références 32k reprises sans réévaluation (`work/n1-neural/evals/q28_nat10_32k_*.json`) et 40k graines 1 (`reports/rapport-n1-40k-48k.md`) et 2 (`reports/rapport-n1-40k-seed2.md`).
- **Dispositif** : q28 142 M (141 935 400 paramètres) ; init `work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt`, même mélange `work/n1-naturel-10x/train_mix10.jsonl` (44 000 paires), 8 000 pas, lot 4, maxlen 300, lr 1e-5, **seed 3**, GPU1, 1 214,7 s ; pré-enregistrement [`prereg-n1-40k-seed3.md`](../work/nuit-1218/prereg-n1-40k-seed3.md) (2026-12-19 00:25 EST, avant lancement), référencé sans réécriture.
- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,5 % (random) et 96,0 % (lexical), parse réel 61/61, fuite 0/61 phrase réelle dans `train_mix10.jsonl` (égalité normalisée et sous-chaîne > 25 car. : 0 ; seul recoupement court de 13 car. « le grand lit. »), déterminisme de l'évaluation vérifié sur CPU (voir Contrôles) ; **ce qui échoue** : le F1 externe le plus bas des 3 graines (0,3600 < 0,3738 graine 2 et < 0,3620 graine 1), parse non parfait sur littérature (299/300) et externe (496/500) — le moins bon des 3 graines, gabarits lexical stagnant à 192/200, et exact réel 16/61 = 26,23 % (45 échecs), littérature 15,00 % (255 échecs), externe 7,80 % (461 échecs) en absolu.
- **Ce qui pourrait le rendre faux** : effectifs faibles (écarts de 1–3/61, 1–3/300, 1–7/500 dans le bruit), trois graines seulement et même init/mélange/lr, cibles N1 classique sans gold humain, externe bon mais bas en absolu (7,80 %), parse le moins bon des 3 graines, déterminisme de l'entraînement non rejoué.

## Résultats comparatifs (0-shot, sans réglage sur les tests)

| jeu | modèle | n | exact | taux exact | parse | taux parse | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| 61 réelles | 32k (réf.) | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,5046 |
| 61 réelles | 40k seed 1 | 61 | 14 | 22,95 % | 61 | 100,0 % | 0,4909 |
| 61 réelles | 40k seed 2 | 61 | 13 | 21,31 % | 61 | 100,0 % | 0,4834 |
| 61 réelles | 40k seed 3 | 61 | **16** | **26,23 %** | 61 | 100,0 % | **0,5061** |
| littérature | 32k (réf.) | 300 | 32 | 10,67 % | 300 | 100,0 % | 0,3796 |
| littérature | 40k seed 1 | 300 | 42 | 14,00 % | 300 | 100,0 % | 0,4267 |
| littérature | 40k seed 2 | 300 | 44 | 14,67 % | 300 | 100,0 % | 0,4157 |
| littérature | 40k seed 3 | 300 | **45** | **15,00 %** | 299 | 99,67 % | **0,4275** |
| externe | 32k (réf.) | 500 | 33 | 6,60 % | 498 | 99,6 % | 0,3544 |
| externe | 40k seed 1 | 500 | 32 | 6,40 % | 499 | 99,8 % | 0,3620 |
| externe | 40k seed 2 | 500 | 36 | 7,20 % | 500 | 100,0 % | **0,3738** |
| externe | 40k seed 3 | 500 | **39** | **7,80 %** | 496 | 99,2 % | 0,3600 |
| gabarits random | 32k (réf.) | 200 | 198 | 99,0 % | 200 | 100,0 % | 0,9973 |
| gabarits random | 40k seed 1 | 200 | 200 | 100,0 % | 200 | 100,0 % | 1,0000 |
| gabarits random | 40k seed 2 | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9982 |
| gabarits random | 40k seed 3 | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9945 |
| gabarits lexical | 32k (réf.) | 200 | 193 | 96,5 % | 200 | 100,0 % | 0,9790 |
| gabarits lexical | 40k seed 1 | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |
| gabarits lexical | 40k seed 2 | 200 | 194 | 97,0 % | 200 | 100,0 % | 0,9808 |
| gabarits lexical | 40k seed 3 | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |

## Moyenne et variabilité des 3 graines 40k

| mesure | graine 1 | graine 2 | graine 3 | moyenne | écart-type (ddof=1) | étendue |
|---|---:|---:|---:|---:|---:|---|
| exact réel /61 | 14 | 13 | 16 | 14,33 (23,50 %) | 1,53 (2,51 pt) | 13–16 |
| F1 réel | 0,4909 | 0,4834 | 0,5061 | 0,4935 | 0,0116 | 0,4834–0,5061 |
| exact littérature /300 | 42 | 44 | 45 | 43,67 (14,56 %) | 1,53 (0,51 pt) | 42–45 |
| F1 littérature | 0,4267 | 0,4157 | 0,4275 | 0,4233 | 0,0066 | 0,4157–0,4275 |
| exact externe /500 | 32 | 36 | 39 | 35,67 (7,13 %) | 3,51 (0,70 pt) | 32–39 |
| F1 externe | 0,3620 | 0,3738 | 0,3600 | 0,3653 | 0,0075 | 0,3600–0,3738 |
| gabarits random /200 | 200 | 199 | 199 | 199,33 | 0,58 | 199–200 |
| gabarits lexical /200 | 192 | 194 | 192 | 192,67 | 1,15 | 192–194 |

- **Variabilité inter-graines (40k)** : exact réel **13–16** (étendue 3 items, 4,92 pt), littérature 42–45 (3 items), externe **32–39** (7 items, 1,40 pt), gabarits random 199–200 et lexical 192–194. Tous les écarts restent de faible amplitude et compatibles avec du bruit d'échantillonnage, mais l'externe porte la variabilité la plus large (écart-type 3,51 items sur 500).
- **Graine 3 vs graine 2** : réel +3/61 exact (13 → 16, +4,92 pt), F1 +0,0227 (0,4834 → 0,5061) ; littérature +1/300 (44 → 45, +0,33 pt), F1 +0,0118 (0,4157 → 0,4275), parse −1 (300 → 299) ; externe +3/500 (36 → 39, +0,60 pt), F1 −0,0138 (0,3738 → 0,3600), parse −4 (500 → 496) ; gabarits random inchangé (199, F1 −0,0037), lexical −2 items (194 → 192, F1 −0,0088).
- **Graine 3 vs graine 1** : réel +2/61 (14 → 16), F1 +0,0152 (0,4909 → 0,5061) ; littérature +3/300 (42 → 45), F1 +0,0008 (0,4267 → 0,4275), parse −1 ; externe +7/500 (32 → 39), F1 −0,0020 (0,3620 → 0,3600), parse −3 (499 → 496) ; gabarits random −1 item, lexical inchangé (192).
- **Graine 3 vs 32k** : réel +5/61 (11 → 16, +8,20 pt), **F1 réel 0,5061 > 0,5046 du 32k** (+0,0015), parse 61/61 inchangé ; littérature +13/300 (32 → 45), F1 +0,0479 (0,3796 → 0,4275), parse −1 ; **externe 39/500 > 33/500 du 32k** (+6 items, +1,20 pt), F1 +0,0056 (0,3544 → 0,3600), parse −2 (498 → 496) ; gabarits random +1 item (198 → 199), lexical −1 item (193 → 192).
- **Portée de la graine 3** : elle est la **seule des 3 graines** à dépasser à la fois le F1 réel du 32k (0,5061 > 0,5046) et l'externe exact du 32k (39/500 > 33/500) ; elle porte l'**externe moyen des 3 graines à 35,67/500, au-dessus du 32k (33/500)**, et le F1 réel moyen des 3 graines à 0,4935 (sous le 32k de 0,0111).
- **Limite du gain externe** : la graine 3 gagne en exact externe (+3 items sur la graine 2) mais son F1 externe est le **plus bas des 3 graines** (0,3600 vs 0,3738 seed 2 et 0,3620 seed 1) et son parse externe le plus mauvais (496/500) : le gain d'exact peut venir d'items faciles ou d'un compromis précision/rappel, pas d'une meilleure qualité globale.

## Verdict pré-enregistré (critères fixés avant le run)

| critère | 40k seed 3 | statut |
|---|---|---|
| exact réel ≥ 13/61 | 16/61 (26,23 %) | ✅ atteint (+3 items au-dessus du seuil) |
| littérature > 32/300 | 45/300 (15,00 %) | ✅ atteint (+13 items) |
| gabarits ≥ 90 % (random et lexical) | 199/200 = 99,5 % et 192/200 = 96,0 % | ✅ atteint |
| parse réel 61/61 | 61/61 | ✅ atteint |
| **verdict** | **positif** | négatif nommé non retenu |

**Lecture** : la règle pré-enregistrée est `(exact réel ≥ 13/61 ou littérature > 32/300)` avec gabarits ≥ 90 % et parse 61/61 ; les deux branches du « ou » sont satisfaites, avec marge (16/61 et 45/300), et les deux contrôles sont au vert, donc le verdict est **positif**. La graine 3 est aussi la meilleure des 3 graines sur l'exact réel (16/61), le F1 réel (0,5061) et la littérature exacte (45/300), et la première à dépasser le F1 réel du 32k et l'externe exact du 32k ; en revanche l'externe reste bas en absolu (7,80 %) et le F1 externe recule.

## Contrôles

- **Gabarits ≥ 90 %** : seed 3 random 199/200 (99,5 %), lexical 192/200 (96,0 %) — tous deux ≥ 90 %, aucun oubli ; références 32k 198/200 (99,0 %) / 193/200 (96,5 %), seed 1 200/200 (100,0 %) / 192/200 (96,0 %), seed 2 199/200 (99,5 %) / 194/200 (97,0 %).
- **Parse** : seed 3 réel 61/61 (100 %), littérature 299/300 (99,67 %), externe 496/500 (99,2 %), gabarits 200/200 et 200/200 (100 %) ; seed 2 100 % sur les 5 jeux ; seed 1 externe 499/500 (99,8 %), reste 100 % ; 32k externe 498/500 (99,6 %), reste 100 %. La seed 3 est la moins bonne des 3 graines en parse (2 échecs littérature + 4 extraits externes), sans impact sur le critère parse réel.
- **Fuite des 61 phrases réelles** : **0/61** phrase entière retrouvée dans `work/n1-naturel-10x/train_mix10.jsonl` (présent, 44 000 lignes ; normalisation NFC + minuscules + espaces, égalité et sous-chaîne > 25 car. : 0 égalité, 0 phrase > 25 car.). Un seul recoupement partiel court : « le grand lit. » (13 car.) inclus dans une phrase littéraire plus longue ; aucune phrase complète du test n'est présente.
- **Déterminisme** : évaluation reproductible — réexécution CPU des 61 items réels sur le checkpoint seed 3 (`PYTHONPATH=. python3 tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt --data work/n1-neural/test_reel_64.jsonl --max-octets 320 --device cpu --json /tmp/seed3_det_reel64.json`) : **identique** au JSON enregistré (16/61, F1 0,5061, parse 61/61, comparaison champ pour champ) ; décodage greedy (argmax), sans échantillonnage ; entraînement à graine fixée (`torch.manual_seed(seed)`), hyperparamètres identiques aux graines 1 et 2 sauf `seed`, mais **déterminisme de l'entraînement non rejoué** (un seul run par graine).
- **Contrôle négatif** : ce qui échoue — F1 externe le plus bas des 3 graines (0,3600 vs 0,3738 et 0,3620), parse le moins bon des 3 graines sur littérature (299/300) et externe (496/500), gabarits lexical sans progrès (192/200 = 96,0 %, comme la graine 1), et taux absolus faibles (exact réel 26,23 %, littérature 15,00 %, externe 7,80 %). Références non rejouées : q28 sans SFT 0/61 réel et 0/100 naturel ; sans mélange synthétique, gabarits oubliés à 10–13,5 % (nuit 16/12).

## Limites / ce qui pourrait le rendre faux

- **Trois graines seulement** (`seed 1`, `seed 2`, `seed 3`) : moyenne et écart-type descriptifs (ddof=1), sans intervalle de confiance ni puissance ; la variabilité inter-graines nommée (exact réel 13–16, externe 32–39, littérature 42–45) est un plancher de bruit, pas une estimation robuste.
- **Même mélange, même initialisation, même lr** : `train_mix10.jsonl` (44 000 paires) continué depuis le même checkpoint 32k, 8 000 pas, lr 1e-5 fixe, sans balayage ni sélection sur validation ; les 3 graines ne testent que le bruit d'optimisation.
- **Cible = sorties du N1 classique**, pas de gold humain : l'exact strict et le F1 sont sensibles aux variantes de forme.
- **Effectifs faibles** : les écarts de 1–3 items sur 61 et 300 et de 1–7 sur 500 peuvent être du bruit ; l'externe à 39/500 = 7,80 % reste bas en absolu et son F1 (0,3600) n'est pas le meilleur des graines.
- **Parse dégradé** : la graine 3 est la seule des 3 à perdre des parses sur littérature (299/300) et externe (496/500) ; sans effet sur le critère parse réel 61/61, mais signale une génération moins propre.
- **Déterminisme de l'entraînement non rejoué** (un seul run par graine) ; la réexécution CPU vérifie l'évaluation, pas l'entraînement ; base 32k non réévaluée et contrôles négatifs de référence non rejoués.
- **Fuite** : 1 recoupement partiel court de 13 caractères (« le grand lit. ») ; aucune phrase complète > 25 caractères du test n'est dans le train, donc pas de fuite exploitable.

## Fichiers et commandes

- **Pré-enregistrement** : [`../work/nuit-1218/prereg-n1-40k-seed3.md`](../work/nuit-1218/prereg-n1-40k-seed3.md) (référencé, non réécrit) ; **rapports de référence** : [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md) (seed 1) et [`rapport-n1-40k-seed2.md`](rapport-n1-40k-seed2.md) (seed 2).
- **JSON strict** : [`n1-40k-seed3.json`](n1-40k-seed3.json) (`json.dumps(..., allow_nan=False)`).
- **Évaluations seed 3** : `work/nuit-1218/n1/q28_nat10_40k_seed3_{reel64,naturel,externe,template_random,template_lexical}.json` ; **seed 2** : `work/nuit-1218/n1/q28_nat10_40k_seed2_*.json` ; **seed 1** : `work/nuit-1218/n1/q28_nat10_40k_*.json` ; **32k (réf.)** : `work/n1-neural/evals/q28_nat10_32k_*.json`.
- **Checkpoints** : `work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt` (+ `.pt.json`), graines 2 et 1, init `work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt` ; lancement `work/nuit-1218/lancer_n1_seed3_40k.sh`.
- **Commande d'éval** : `PYTHONPATH=. python3 tools/n1_neural_rsn.py eval --modele <ckpt> --data <jeu> --json <sortie> --max-octets 320 --device cuda` (gabarits avec `--limite 200` ; script de lancement en device cuda).
- **Intégrité** : aucun fichier existant modifié, aucun commit, aucun `git add`, seuls les deux livrables `reports/rapport-n1-40k-seed3.md` et `reports/n1-40k-seed3.json` créés ; `en-cours`/`roadmap`/`AGENTS`/`journal` non touchés.
