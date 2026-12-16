# N1 neural sur texte naturel — corpus littéraire, golds réels et critère non atteint

**Ligne N** · **Verdict** : ⚠️ le N1 neural q28 apprend le **format** sur texte naturel
(parse **95–99,6 %**) et progresse nettement avec les données, mais le **critère pré-enregistré
n'est pas atteint** : meilleur **F1 des faits 0,295** sur la littérature (500 phrases), **0,4375** sur les 61 phrases
réelles et **14,75 % exact (9/61)** avec le meilleur compromis (init gabarits + mélange : F1 0,4308,
gabarits 97,5 / 97,5 %) ; **exact** littérature 5,2 %, réel61 9,84 % sur les golds réels seuls,
contre un seuil de **50 % exact et F1 ≥ 0,5**. **Décision : le N1 classique reste le N1 par défaut ;
pas d'intégration du neural dans le modèle à trois niveaux.**

## Dispositif

- **Corpus naturel littéraire** (`corpus-naturel`, seed 7) depuis `data/corpus_litt_propre/{train,val,test}.txt`
  (phrases 30–140 caractères, ponctuation, paragraphes recollés), cible = RSN neutre du **N1
  classique** ; les **61 phrases réelles** (`gold-analyseur` + 5 EN) sont **exclues** ; longueur
  `Q+R <= 256` octets ; 4 jeux : `train` 4 000 (ou 16 000 pour `grand`), `val` 300/500,
  `test` 300/500, `test_udhr` 7 ; rôles médians 3 ; format `RSN1|role=forme>cible;...`.
- **Corpus réel** (`corpus-reel`) : 556 phrases uniques des golds réels (`gold_reel.json` 397,
  `gold_gele.json` +159, `gold.json` 0 nouveau) après exclusion des 61 phrases d'évaluation
  (14 exclues), 145 refus classiques, 1 trop longue ; même cibles N1 classique.
- **Mélanges** : `train_mix` = 14 400 littérature + 1 600 synthétiques (grand), ou 556 réels +
  1 000 littérature + 640 synthétiques (réel).
- **Entraînement** : SFT `drave-n0` q28 142 M, `lr=5e-5`, lot 4, maxlen 264–272,
  init **q28 de base** ou **N1 gabarits** (`q28_grand_lr5e5_16000`, nuit précédente).
- **Évaluation** : `test_naturel` (littérature tenue), `test_reel_64` (61 phrases réelles),
  `test_random`/`test_lexical` (gabarits, 200) ; exact / parse / F1 des faits ; contrôles sans SFT.
- **Critère pré-enregistré** (message du matin) : exact réel **≥ 50 %**, parse **≥ 95 %**,
  F1 **≥ 0,5**, sans perte sur le banc à trois niveaux.

## Résultats

| modèle (init · train · pas) | naturel exact / parse / F1 | 61 réelles exact / parse / F1 | gabarits random / lexical |
|---|---:|---:|---:|
| **contrôles** q28 sans SFT | 0/100 · 0 % · 0 % · 0 | 0/61 · 0 % · 0 % · 0 | — |
| gabarits (avant) sur 61 réelles | — | 2/61 · 3,28 % · 85,25 % · 0,075 | 100 % / 99,3 % |
| q28 nat_mix (base · 4 000 mix · 16k) | 4/300 · 1,33 % · 98,67 % · 0,160 | 3/61 · 4,92 % · 100 % · 0,261 | 96,5 % / 95,5 % |
| q28 nat_continue (gab · 4 000 litt · 16k) | 4/300 · 1,33 % · 99,33 % · 0,172 | 1/61 · 1,64 % · 98,36 % · 0,228 | 12,5 % / 5,5 % |
| q28 nat_grand_continue (gab · 16 000 litt · 24k) | 26/500 · 5,2 % · 99,6 % · **0,295** | 4/61 · 6,56 % · 100 % · **0,395** | 10,0 % / 6,0 % |
| **q28 nat_grand_mix** (base · 16 000 mix · 16k) | 26/500 · 5,2 % · 99,6 % · 0,245 | 5/61 · 8,2 % · 100 % · **0,387** | **96,5 % / 98,5 %** |
| q28 reel_only (base · 556 réels · 8k) | 0/300 · 0 % · 95,0 % · 0,053 | **6/61 · 9,84 %** · 96,72 % · 0,303 | 13,5 % / 10,0 % |
| q28 reel_mix (base · 2 196 mix · 8k) | 1/300 · 0,33 % · 97,67 % · 0,115 | **6/61 · 9,84 %** · 98,36 % · 0,343 | 94,5 % / 92,0 % |
| **q28 nat_grand_continue_mix** (gab · 16 000 mix · 16k) | 22/500 · 4,4 % · 99,2 % · 0,247 | **9/61 · 14,75 %** · 100 % · **0,431** | **97,5 % / 97,5 %** |
| q28 nat_grand_mix_lr1e4 (base · 16 000 mix · 16k) | 26/500 · 5,2 % · 99,6 % · 0,252 | 6/61 · 9,84 % · 100 % · **0,4375** | 94,5 % / 94,5 % |

- **Effet des données** (littérature seule, continuation 4k → 16k, 16k → 24k pas) : F1 naturel
  **0,172 → 0,295**, F1 réel61 **0,228 → 0,395**, exact naturel 1,33 → 5,2 %, réel61 1,64 → 6,56 % :
  la pente est positive, mais très loin du seuil (facteur ~2 sur le F1, ~8 sur l'exact).
- **Oubli catastrophique** : sans mélange synthétique, les gabarits tombent à **10–13,5 %** ;
  avec mélange, ils restent à **96,5 % / 98,5 %** (mixte grand) ou 94,5 / 92 (réel mix).
- **Domaine des golds réels** : l'exact sur les 61 réelles monte à **9,84 %** (6/61) mais la
  littérature s'effondre (F1 0,05–0,12) : c'est un gain de domaine, pas une compétence générale.
- **Meilleur compromis final** : `q28_nat_grand_continue_mix_16000` (init gabarits + mélange) : exact réel61 **14,75 %** (9/61), F1 **0,431**, gabarits **97,5 / 97,5 %**, littérature F1 0,247 ; `lr=1e-4` mix base : F1 réel61 **0,4375**, exact 9,84 %, gabarits 94,5 / 94,5 %, littérature F1 0,252. Le seuil **50 % exact / F1 0,5** reste hors d'atteinte.
- **Qualité des cibles** : les cibles sont les sorties du N1 classique (rôles idiosyncrasiques,
  `qualité`/`qualite`, cibles partielles) ; le modèle produit des analyses valides mais différentes
  (F1 partiel 0,25–0,40), ce qui minore l'exact stricte. Le parse est quasi parfait après SFT.

## Décision et suite

**Ne pas brancher le N1 neural naturel par défaut** : critère non atteint, oubli des gabarits sans
mélange, et le N1 classique reste la référence (cible du corpus). Le meilleur compromis mesuré est
`q28_nat_grand_continue_mix_16000` (gabarits 97,5/97,5 %, naturel F1 0,247, 61 réelles exact
14,75 % / F1 0,431, parse 99,2–100 %), à garder comme **candidat** et non comme défaut. Suite : corpus naturel **10× plus grand et divers**
(wiki/presse/UDHR/littérature, découpage par document), **décodage structuré par rôles** ou
étiquetage jeton par jeton au lieu de la ligne `RSN1` complète, puis seule intégration avec repli
classique si exact ≥ 50 % et F1 ≥ 0,5 sont tenus.

## Fichiers et ce qui pourrait rendre faux

- `tools/n1_neural_rsn.py` (`corpus-naturel`, `corpus-reel`, SFT, évals), test
  [`test_n1_neural_rsn.py`](../tools/tests/test_n1_neural_rsn.py) 6/6 ; JSON complet
  [`n1-neural-naturel.json`](n1-neural-naturel.json) ; fiche précédente
  [`rapport-n1-neural.md`](rapport-n1-neural.md).
- Ce qui pourrait rendre faux : un corpus naturel beaucoup plus grand et différent (la pente
  4k→16k suggère que 100k+ changerait l'échelle) ; des cibles N1 nettoyées/normalisées ou une
  métrique par rôles ; un décodage contraint qui lève l'exact stricte ; et le biais de domaine
  des golds réels (même famille que les 61 phrases d'évaluation).
