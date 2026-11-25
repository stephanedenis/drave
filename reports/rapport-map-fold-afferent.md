# Map-fold afférent — la consolidation est direction-agnostique (même frame à 0,18 % près) ; le mode est un choix de working set : pull quand S < D, push quand D < S

> **Ligne de roadmap** : A6.2 (le flux) · A5.4 (le matériel) · **Date** : 2026-11-24 ·
> **Verdict** : ✅ **la consolidation ne dépend pas du sens** — les listes afférentes
> (une par destination) donnent le **même frame consolidé**, au même prix (écart **0,0000 %**
> sur `attn_q`, **+0,18 %** sur `ffn_gate`, uniquement les en-têtes `D` contre `S`). ❌ **le gain
> n'est pas dans le sens** : il est dans le **mode** — garder le plus petit des deux ensembles
> chauds (`S` activations ou `D` accumulateurs) dans le cache. Sur Qwen2.5-0.5B les deux
> tiennent dans le L1 (32 Ko) ; le critère devient décisif pour les modèles plus larges.
>
> **Dispositif** : mêmes 30 frames que
> [`rapport-consolidation-efferente.md`](rapport-consolidation-efferente.md) — Qwen2.5-0.5B
> Q8_0, 5 couches, `attn_q` (S×D = 896×896) et `ffn_gate` (896×4 864), positions 16/32/48 ;
> poids i8 par ligne, activations i16 ; frame afférent = `D` lignes (écarts de **source**) ;
> frame efférent = `S` lignes (écarts de **destination**) ; working sets : `S×2` (activations),
> `D×4` (accumulateur), `NZ×2` (poids + adresse).
> **Données** : [`consolidation-efferente.json`](consolidation-efferente.json) (champs
> `afferent`, `ws_a`, `ws_acc`, `ws_poids`).
> **Matériel mesuré** : Xeon E5-2687W v3, L1d **32 Ko**, L2 **256 Ko**, L3 **25 Mo**.
> **Matériel visé** : Stratix V GS D5, 1 590 DSP, M20K, DDR3 **9,66 Go/s**, PE événementiel
> **1 évt/cycle** à 112,5 MHz ([`strategies-fpga.md`](../docs/implantation/strategies-fpga.md)).

## La question

La consolidation a été mesurée en **efférent** : chaque source émet ses contributions, on les
additionne par destination. La même opération en **afférent** consiste à prendre les listes
entrantes (une par destination, avec les sources et les poids), et à les **folder** avec le
vecteur d'activation :

```
v_d = Σ_{s ∈ ligne d} a_s · q_sd
```

C'est le **map-fold** : `map` des activations sur les poids, `fold` par destination. La question
est double : le résultat et le frame sont-ils les mêmes ? Et le sens change-t-il quelque chose
au matériel — caches CPU, flux continu de poids creux sur FPGA ?

## 1. Le frame afférent est le même

| projection | S | D | frame efférent | frame afférent | écart | consolidé |
|---|---:|---:|---:|---:|---:|---:|
| `attn_q` | 888–896 | 896 | 1 571 852–1 591 504 o | 1 571 884–1 591 504 o | **0,0000–0,00002 %** | 3 588–4 484 o |
| `ffn_gate` | 895–896 | 4 864 | 8 619 240–8 638 744 o | 8 635 116–8 654 616 o | **+0,18 %** | 24 324 o |

Les deux frames portent **les mêmes `NZ` événements** ; seule la table de lignes change
(`S+1` contre `D+1` entrées de 4 o). Pour `attn_q`, `D = S` : les deux frames sont identiques.
Pour `ffn_gate`, `D − S = 3 968` en-têtes de plus, soit **+15 872 o** sur 8,63 Mo — 0,18 %.
**Le sens de lecture ne change pas la taille du frame de poids.**

## 2. Le fold afférent donne la même pré-activation

Le fold de la ligne `d` est exactement la somme que la consolidation efférente calcule :
`v_d = Σ_s a_s · q_sd`. Les 30 frames donnent les **mêmes `v_d`** (mêmes sommes entières, même
exactitude 30/30) et le **même frame consolidé** (3 588–4 484 o / 24 324 o). C'est l'algèbre :
l'addition est commutative, et la consolidation est un **group-by-sum** — le sens de parcours
n'entre pas dans le résultat.

**Conclusion du §1–§2 : la consolidation est direction-agnostique.** Ce n'est pas un choix de
codec, ni de frame ; c'est un choix de **mode d'exécution**.

## 3. Le mode, lui, est un choix de working set (CPU)

Le map-fold afférent garde le **vecteur d'activation** (`S` valeurs) chaud et **streame les
lignes de poids** ; le push efférent garde l'**accumulateur** (`D` valeurs) chaud et **streame
les listes d'activation**. Le bon sens est celui dont l'ensemble chaud est le plus petit — et,
à taille comparable, celui qui tient dans le cache.

| projection | S | D | activations `S×2` | accumulateur `D×4` | poids `NZ×2` | L1 32 Ko |
|---|---:|---:|---:|---:|---:|---|
| `attn_q` | 896 | 896 | 1,79 Ko | **3,58 Ko** | 1,59 Mo | les deux ✅ |
| `ffn_gate` | 896 | 4 864 | **1,79 Ko** | 19,46 Ko | 8,63 Mo | les deux ✅ |
| `ffn_down` (analysis) | 4 864 | 896 | 9,73 Ko | **3,58 Ko** | 8,63 Mo | les deux ✅ |

Sur **ce** modèle, les deux ensembles tiennent dans le L1 : le critère de cache ne tranche pas,
et c'est le **nombre d'événements** qui décide — le croisement push/pull mesuré à **~22 % de
densité** ([`rapport-croisement-push-pull.md`](rapport-croisement-push-pull.md) : à 100 %, pull
0,171 ms contre push 0,801 ms sur `ffn_gate` ; à 10 %, push 0,078 contre pull 0,163). À pleine
densité, le pull gagne ; à faible densité, le push gagne.

Le critère de **dimension** apparaît quand le modèle grandit. À 4 096 cachés / 14 336 FFN :
`ffn_gate` a `S = 4 096` (8 Ko, L1) et `D = 14 336` (57 Ko, **L2**) → **pull** ; `ffn_down` a
`S = 14 336` (28,7 Ko, L1) et `D = 4 096` (16 Ko, L1) → **push**. Règle : **pull si `S < D`,
push si `D < S`**, et le croisement de densité (22 %) reste l'autre axe. Les deux se combinent :
un modèle dense (100 %) choisit par `S` contre `D` ; un modèle creux (< 22 %) reste en push.

## 4. FPGA : le flux afférent est plus régulier, pas plus rapide

Le PE événementiel du projet traite **1 événement/cycle** à 112,5 MHz (0 DSP). Pour
`ffn_gate` : **4,32 M événements** → **38,4 ms** par projection et par jeton, contre
**0,89 ms** pour streamer les 8,63 Mo de poids à 9,66 Go/s. Le goulot est donc le **nombre
d'événements**, pas les octets — et le sens du map-fold ne change pas ce nombre.

Ce que le sens change, c'est la **régularité** :

- **afférent (CSR)** : les lignes de poids sont contiguës, les événements arrivent dans l'ordre
  des destinations, l'activation `a_s` est une lecture BRAM (S×2 = 1,8 Ko pour 896, 9,7 Ko pour
  4 864), la sortie `v_d` s'écrit séquentiellement. Un pipeline `source → BRAM a_s → ×q → fold`
  sans dispersion. C'est le mode naturel pour **traiter les matrices creuses en continu**.
- **efférent (CSC)** : les listes par source arrivent dans l'ordre des sources, l'accumulateur
  `D×4` est en BRAM (3,6–19,5 Ko) et reçoit des **écritures dispersées** ; le contrôle est plus
  lourd (adresse de destination par événement, collisions).

Le frame afférent + le fold sont donc le bon contrat pour le FPGA, **à condition que la matrice
soit réellement creuse** : si les poids sont denses à 99,2 %, le flux d'événements est le même
que le flux dense et le FPGA ne gagne rien. Le gain FPGA vient de l'**élagage** (moins
d'événements), pas du sens de lecture — et l'élagage est avec perte, donc hors de l'opération
sans perte étudiée ici.

## Le contrôle négatif

- **Frame afférent contre frame efférent** : même nombre d'événements, écart nul (Wq) ou limité
  aux en-têtes (Wg, +0,18 %) — si le sens changeait la taille, c'est qu'il changerait le contenu.
- **Fold afférent contre consolidation efférente** : mêmes `v_d`, même exactitude 30/30 — le sens
  n'est pas une approximation.
- **Le croisement de densité (22 %)** est mesuré, pas supposé : c'est le contrôle qui empêche de
  lire le working set comme seul critère.
- **Le compte FPGA** : 38,4 ms d'événements contre 0,89 ms de bande passante — le contrôle qui
  interdit de vendre le « flux continu » comme un gain de débit.

## Ce qui pourrait le rendre faux

- **Aucun noyau re-timé** : les chiffres CPU sont des **tailles d'ensembles chauds**, pas des
  temps ; le croisement 22 % est le seul temps mesuré, et il vient du banc existant.
- **Le cas `ffn_down` est analytique** : l'activation de 4 864 valeurs n'est pas dans la trace ;
  la ligne du tableau est un calcul de dimensions, pas une mesure. La mesure demanderait le
  forward numpy (`mlp_gate × up`).
- **Le modèle 0,5 B tient en L1** : le critère de cache n'est pas visible sur cette machine ; la
  projection 4 k/14 k est un modèle, pas une mesure.
- **Le FPGA est un modèle de coût** (Stratix V, 1 évt/cycle), pas une synthèse : le RTL n'existe
  pas (M0/M1 avant le RTL).
- **La densité des poids** (99,2 %) est celle de Qwen2.5-0.5B Q8_0 : un modèle creusé (MoE,
  élagué) changerait le nombre d'événements et le verdict FPGA.

## Ce que ça change

- **A6.2** : la consolidation est **direction-agnostique** ; le choix efférent/afférent n'est pas
  un choix de codec mais de **mode d'exécution**. La prochaine action est de choisir le mode
  **par projection** (`pull` si `S < D`, `push` si `D < S`) et de le mesurer sur le vrai noyau,
  pas seulement sur les working sets.
- **A5.4** : le contrat FPGA est le **frame afférent + fold** (CSR, BRAM `a_s`, sortie
  séquentielle), pas le scatter ; mais le débit reste borné par les **événements** (1/cycle), et
  le gain vient de l'élagage, pas du sens.
- **La conséquence pour le journal** : le journal d'événements reste par source (efférent) ; le
  frame de transport peut être afférent ou efférent selon le destinataire — c'est le même
  contenu consolidé.

## Fichiers

- `tools/consolidation_efferente.py` — les champs `afferent`, `ws_a`, `ws_acc`, `ws_poids`.
- `reports/consolidation-efferente.json` — 30 frames, les deux frames et les working sets.
- `reports/rapport-consolidation-efferente.md` — la consolidation efférente (÷886, ÷355, 30/30).
- `reports/rapport-croisement-push-pull.md` — le croisement de densité (22 %).
- `docs/implantation/strategies-fpga.md` — la cible FPGA (Stratix V, 1 évt/cycle).
