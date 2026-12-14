# A6.2 — le lot 32 sur le 30B : ×1,64 de temps et ÷4,4 de flux d'experts, pour −0,03 % de PPL

> **En une ligne** : sur Qwen3-30B-A3B, 32 jetons, le **lot 32** fait **123,0 ms/jeton** contre
> **202,3** au lot 1 (**×1,64**), lit **2 766** groupes (couche, expert) au lieu de **12 288**
> (**÷4,44**), et fait passer le flux d'experts de **1,097 Go/jeton** à **0,247 Go/jeton**
> (**÷4,44**) — pour une PPL de **19,6937** contre **19,7003** (**−0,03 %**). Le lot n'est donc
> pas une approximation : c'est le **même calcul** à 0,03 % près, et il divise par 4,4 le flux
> qui coûte le plus. La question « le lot ≥ 2 assumé » a maintenant ses chiffres.
>
> **Ligne de roadmap** : **A6.2** (le flux, le placement) · **Date** : 2026-12-14 ·
> **Données** : [`placement-lot.json`](placement-lot.json) · **Bruts** :
> `work/chrono-couches/30b-lot32-*.log`.

## 1. La question

La fiche A6.2 ([`rapport-flux-a6.2.md`](rapport-flux-a6.2.md) § 7) et le compteur d'octets
([`rapport-compteur-experts.md`](rapport-compteur-experts.md)) laissaient la question du
**placement** ouverte : le lot ≥ 2 réutilise les experts (mesuré à 4 jetons : lot 4 = 0,773
Go/jeton), mais **que gagne-t-on à l'échelle d'un vrai lot**, et **à quel prix de fidélité** ?
La roadmap disait « le lot ≥ 2 assumé » — sans chiffre. C'est ce chiffre.

## 2. Le dispositif

| | |
|---|---|
| modèle | `qwen3-30b-a3b-Q4_K_M.gguf` (18,56 Go, 48 couches, hidden 2048, 128 experts, top-k 8) |
| jetons | **32** (ids `/tmp/ids30.txt`, sha256 `ef47f6a6…`), contexte 64, 20 fils |
| régimes | **lot 1** (32 forwards) et **lot 32** (1 forward) |
| drapeaux | `--chrono-couches --compte-experts` (les deux instruments de la nuit) |
| répétitions | 3 par régime (lot 1 : 2 passes chaudes + 1 avec compteur ; lot 32 : 3) |

```sh
D=./drave-core/target/release/drave; M=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf
$D "$M" --ppl /tmp/ids30.txt --limit 32 --ctx 64 --threads 20 --lot 1  --chrono-couches --compte-experts
$D "$M" --ppl /tmp/ids30.txt --limit 32 --ctx 64 --threads 20 --lot 32 --chrono-couches --compte-experts
```

## 3. Les chiffres

| | **lot 1** | **lot 32** | écart |
|---|---:|---:|---:|
| somme des couches (ms/jeton) | **202,3** | **123,0** | **×1,64** |
| temps de passe (ms/jeton) | 214,5 | 132,7 | **×1,62** |
| lectures (couche, expert) | **12 288** | **2 766** | **÷4,44** |
| Go d'experts | **35,106** | **7,919** | **÷4,43** |
| **Go/jeton** | **1,097** | **0,247** | **÷4,44** |
| PPL (31 jetons notés) | **19,7003** | **19,6937** | **−0,03 %** |
| part du MLP | 78,1 % | 69,4 % | −8,7 pts |
| couche 0 / médiane | +7,3 % | **+16,7 %** | — |
| r(MLP, total) | 0,963 | 0,963 | — |
| r(profondeur, total) | −0,19 | −0,61 | — |

**Les faits** :

- **Le temps par jeton baisse de 39 %** (202,3 → 123,0 ms, ×1,64). Le lot amortit les
  chargements et les barrières ; la passe complète (avec la tête) suit : 6,865 s → 4,248 s
  pour 32 jetons (×1,62).
- **Le flux d'experts est divisé par 4,44** : 12 288 lectures au lot 1 (= 48 couches × 8
  experts × 32 jetons) contre **2 766 groupes** au lot 32 — chaque groupe sert plusieurs
  jetons. Le flux par jeton passe de **1,097 Go** à **0,247 Go** : c'est le **même chiffre**
  que le compteur d'octets, appliqué au placement.
- **La PPL ne bouge pas** : 19,6937 contre 19,7003 (**−0,03 %**). Le lot n'est pas une
  approximation grossière ; la petite différence est la **non-equivalence du lot**. Elle valait
  **1,90 %** sur le **même 0,5B coupé à 12 couches** (A8.3c/d) ; sur le 0,5B **plein**, le lot
  8/32/128 donne **22,7297** contre **22,7321** (0,01 %). La non-equivalence est donc
  **amplifiée par la coupe**, pas par le modèle seul.
- **Les trois passes lot 32 sont identiques** : même PPL (19,6937), même compteur (2 766
  lectures, 7,919 Go), même somme à **0,5 %** (122,3–123,4 ms). Le lot est **déterministe**.
- **Le profil par couche change avec le lot** : la part du MLP tombe de 78,1 % à **69,4 %**
  (les experts, regroupés, pèsent relativement moins), la couche 0 passe de **+7,3 %** à
  **+16,7 %** (son coût fixe est moins dilué), et la corrélation avec la profondeur passe de
  −0,19 à **−0,61** (les dernières couches sont plus rapides dans le lot). Le MLP reste le
  moteur de la variation (r 0,963 dans les deux régimes).

## 4. Le contrôle négatif

1. **Le déterminisme** : les 3 passes lot 32 donnent le même compteur et la même PPL, et la
   même somme à 0,5 % — un gain de lot qui ne se reproduirait pas ne serait pas un gain.
2. **L'identité du compteur** : lot 1 = **12 288 = 48 × 8 × 32** (le produit exact) ; lot 32 =
   **2 766 groupes** (couche, expert) — la réutilisation est **mesurée**, pas supposée.
3. **La PPL** : la baisse de flux ne vient pas d'un calcul différent (19,6937 vs 19,7003,
   −0,03 %). Un lot qui aurait changé le modèle de 10 % aurait rendu la comparaison de temps
   suspecte.
4. **Le premier passage est un piège nommé** : la 1re passe lot 1 de la série vaut **289,3
   ms/jeton** (passage à froid partiel) ; le régime chaud est **200–203**. La comparaison
   n'utilise que le chaud, et le dit.
5. **Le compteur et le temps disent la même chose** : ÷4,44 de lectures et ×1,64 de temps —
   le temps ne baisse pas autant que le flux (le calcul dense, l'attention et le routage ne
   sont pas réutilisés), et c'est cohérent.

## 5. Ce qui pourrait rendre cela faux

- **32 jetons, un seul modèle MoE** : le taux de réutilisation dépend du **routage de ces 32
  jetons**. Un texte qui disperse les jetons sur 128 experts réutiliserait moins ; un texte
  plus concentré, plus.
- **La PPL du 30B (19,70 sur 31 jetons notés, contexte 64) n'est pas un contrôle de qualité** :
  l'écart de 0,03 % est celui du **chemin**, pas une preuve que le lot est neutre pour tout
  modèle (A8.3c a mesuré 1,90 % ailleurs).
- **Le temps inclut l'état du cache** : la 1re passe lot 1 était à froid partiel ; les
  passages chauds restent sensibles aux pages et aux fils.
- **Le lot 32 n'est pas bit-identique au lot 1** : 19,6937 contre 19,7003. La différence est
  petite ici (0,03 %), mais c'est une **non-equivalence** — et elle atteint **1,90 %** sur la
  coupe 0:12 du 0,5B (A8.3c), alors que le 0,5B **plein** ne bouge que de **0,01 %**.
- **La coupe est un facteur** : la non-equivalence du lot n'est pas une propriété du seul
  modèle ; elle est amplifiée par le chemin partiel (0:12), et le lot 32 du 30B (−0,03 %) est
  dans le régime **plein**.

## 6. Prochaine action

1. **Le placement à contexte plus long** : la réutilisation doit croître avec le lot, mais la
   mémoire du cache de pages et le temps d'attention aussi — il faut la courbe, pas un point.
2. **Confrontation au support** : 0,247 Go/jeton au lot 32, contre 1,097 au lot 1 — à mettre
   en face du débit du support (A2.6) et du coût du cache RAM (`DRAVE_EXPERTS_RAM`).
3. **La production** : le lot ≥ 2 est **assumé** avec ses chiffres (×1,64 de temps, ÷4,4 de
   flux, −0,03 % de PPL) ; le chemin par jetons reste la référence de fidélité.

## 7. Fichiers

- **Fiche** : `reports/rapport-placement-lot.md` · **JSON** : `reports/placement-lot.json`
- **Bruts** : `work/chrono-couches/30b-lot32-{1,2,3}.log`, `30b-32-{2,3}.log`,
  `30b-32-compte.log`
- **Code** : `--lot`, `--chrono-couches`, `--compte-experts` (aucun changement de code pour ce
  résultat — les instruments de la nuit suffisent).
