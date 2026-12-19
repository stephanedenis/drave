# N1 neural 40k sur corpus naturel plus grand (60 948) — positif pré-enregistré, seuil global non atteint

**Ligne N1** · **Verdict** : ✅ **positif pré-enregistré** (exact réel 16/61 et littérature 48/300 dépassent la référence 40k seed1) — mais le seuil global **50 % exact reste loin** (16/61 = 26,23 %) et **N1 classique reste le défaut**. F1 réel **0,5225** (> 0,5), littérature **48/300**, externe **43/500**, gabarits **99,0/96,5 %**, parse 61/61.
- **Chiffre** : réel **16/61 exact (26,23 %, F1 0,5225)** vs moyenne 3 graines 40k **14,33 ± 1,53 (F1 0,4935 ± 0,0116)** ; littérature **48/300 (16,0 %, F1 0,4350)** vs 43,67 ± 1,53 ; externe **43/500 (8,6 %, F1 0,3851)** vs 35,67 ± 3,51 ; gabarits random **198/200 (99,0 %)** / lexical **193/200 (96,5 %)** ; parse 61/61 réel.
- **Mesure** : `python3 tools/n1_neural_rsn.py sft --init work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt --train work/n1-naturel-20x/train_mix20.jsonl --pas 8000 --lr 1e-5 --seed 1 --device cuda --maxlen 300` (1 238,5 s) puis 5 évals `tools/n1_neural_rsn.py eval` ; JSON strict [`n1-40k-20x.json`](n1-40k-20x.json).
- **Dispositif** : `work/n1-naturel-20x/train.jsonl` = **60 948** naturels (générés par `tools/n1_neural_naturel.py`, 366,18 s, quota 90k non atteint/source littéraire épuisée) + les 4 000 synthétiques de `train_mix10` = **64 911** (6,16 % synthétique vs 9,1 %) ; q28 142 M (141 935 400 paramètres), initialisé du 32k `q28_nat10_continue_mix_32000.pt`, 8 000 pas, lot 4, lr 1e-5, maxlen 300, graine 1, **0,49 époque** (moins d'époques que les 40k 45k à 0,73).
- **Contrôle négatif** : fuite **0/61** des phrases réelles dans `train.jsonl` ; déterminisme CPU (3 exemples, deux passes identiques, SHA `9695d37436b3d764`) ; gabarits ≥ 90 % (198/200, 193/200) ; parse 61/61 ; sans preuve causale : un seul seed et **volume confondu avec époques** ; la comparaison aux 3 graines 40k (45k) est descriptive.
- **Ce qui pourrait le rendre faux** : les jeux d'évaluation 20× régénérés ne sont **pas identiques** au 10× (même seed/code différent) ; l'évaluation utilise les **anciens jeux 10×** pour la comparabilité ; +35 % de naturels seulement (pas 2×) ; template mix déséquilibré ; `resumer`/gold humain absents ; un seul seed ; la nature du gain (volume vs époques) n'est pas isolée.
- **Limites** : pas de second seed ; pas de 16k pas de contrôle époques ; pas de PPL ; pas de gold humain ; `val/test/externe` du corpus 20× non utilisés comme jeux principaux ; source littéraire épuisée.
- **Prochaine action** : confirmer par un second seed 20× et/ou un run 16k pas (contrôle époques) ; garder N1 classique par défaut ; ne pas déclarer 50 % exact.
- **Rapport** : [`rapport-n1-40k-20x.md`](rapport-n1-40k-20x.md) · **JSON** : [`n1-40k-20x.json`](n1-40k-20x.json) · **Pré-enregistrement** : `work/nuit-1218/prereg-n1-20x.md` (SHA `291e45d6…`).

## Tableau comparatif (mêmes jeux, 40k)

| modèle | réel 61 exact / F1 | littérature 300 exact / F1 | externe 500 exact / F1 | gabarits random / lexical |
|---|---:|---:|---:|---:|
| 40k seed1 (45k) | 14/61 · 0,4909 | 42/300 · 0,4267 | 32/500 · 0,3620 | 200/200 · 192/200 |
| 40k seed2 (45k) | 13/61 · 0,4834 | 44/300 · 0,4157 | 36/500 · 0,3738 | 199/200 · 194/200 |
| 40k seed3 (45k) | 16/61 · 0,5061 | 45/300 · 0,4275 | 39/500 · 0,3600 | 199/200 · 192/200 |
| **moyenne 3 graines** | **14,33 ± 1,53 · 0,4935** | **43,67 ± 1,53** | **35,67 ± 3,51** | 199,33 · 192,67 |
| **40k 20× (60 948) seed1** | **16/61 · 0,5225** | **48/300 · 0,4350** | **43/500 · 0,3851** | **198/200 · 193/200** |

**Lecture** : le corpus plus grand améliore les trois jeux naturels (F1 réel, littérature, externe) et reste dans les gabarits (contrôles >= 90 %). L'exact réel égale le meilleur seed 40k (16/61) sans dépasser la moyenne de plus d'un écart-type ; **le seuil 50 % exact n'est pas atteint**. Le pré-enregistrement prévoyait positif si exact ≥ 14/61 ou littérature > 42/300 : **satisfait** (16/61, 48/300), avec l'amendement écrit avant mesure (60 948 et non 90k, jeux comparables 10x).

## Contrôles

- **Fuite** : 0/61 phrases du test réel dans `train.jsonl` (texte brut).
- **Déterminisme** : deux passes CPU sur 3 exemples réels → JSON identiques (SHA `9695d37436b3d764`).
- **Gabarits** : random 198/200 (99,0 %), lexical 193/200 (96,5 %) — au-dessus du plancher 90 %.
- **Parse** : 61/61 réel, 300/300 littérature, 498/500 externe (0,996).
- **Contrôle négatif de causalité** : un seul seed + volume/époques confondus (0,49 vs 0,73 époque) — le résultat ne dit pas que +35 % de données suffit à toute échelle ; il dit que ce corpus 20× à budget de pas égal bat la référence 40k sur les trois jeux naturels.

## Limites nommées

- 60 948 naturels (quota 90k non atteint ; source littéraire épuisée), 4 000 synthétiques (6,16 % vs 9,1 %).
- `val/test/test_externe` du 20× ne sont pas identiques au 10× : les évaluations de comparabilité utilisent les anciens jeux 10× ; les jeux 20× restent disponibles pour un futur contrôle.
- 0,49 époque (8 000 pas × lot 4 / 64 911) : le gain peut mélanger volume et nombre d'époques ; pas de run 16k pas.
- PPL non mesurée ici ; pas de gold humain ; un seul seed ; pas d'ablation du ratio synthétique.
