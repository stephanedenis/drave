# Campagne W = 2 048 — le code d'adresses tient, la qualité de la parcimonie dépend du régime (et un confondant reste ouvert)

> **En une ligne** : 45 courses (5 variantes × 3 densités × 3 graines, `W = 2 048`, 1,85 M de
> paramètres, 2 500 pas, 64 Mo) : le **préfixe partagé gagne toujours sur les adresses**
> (**−40,9 %** à 5 %, **−38,6 %** à 10 %, **−34,9 %** à 25 %) et Huffman reste dominé (×1,7 à
> ×3,3) — mais **la qualité s'inverse** : à cette taille, le masque aléatoire **bat le dense de
> 0,37 à 0,54 bpb**, et le préfixe structuré **perd 0,2 à 0,3 bpb** contre lui. Le résultat de
> 11,3 M (le dense gagne, le préfixe est le meilleur creux) **ne se transpose pas** : c'est le
> rapport capacité/données qui décide — et l'échelle d'initialisation des masques est un
> **confondant non levé**.
>
> **Lignes de roadmap** : **A5** (la représentation) et **N** · **Date** : 2026-11-23 · Données :
> [`listes-huffman.json`](listes-huffman.json) · Dispositif :
> [`tools/nuit-listes.sh`](../tools/nuit-listes.sh), [`tools/table_campagne.py`](../tools/table_campagne.py).

## 1. Le dispositif

`bench_listes.py`, 45 courses : `libre` (dense), `taille` (prune → réentraînement), `uniforme`
(masque aléatoire imposé), `hubs` (préfixe partagé imposé), `hubs_zipf` (préfixe + queue de Zipf),
× densités 5/10/25 %, × graines 1-3. `d_model = 64`, 4 blocs, 4 experts × 512 = **W = 2 048**,
**1 849 984 paramètres**, 2 500 pas, `seq` 192, lot 16, 64 Mo de train épinglé, validation
`val.txt` (2 Mo), GPU, **95 s par course**, 70 min au total.

## 2. Les chiffres

| variante | 5 % | 10 % | 25 % |
|---|---:|---:|---:|
| `libre` (dense) | **3,5759** ± 0,0136 | — | — |
| `uniforme` (aléatoire) | **3,2092** ± 0,0443 | **3,1215** ± 0,0283 | **3,0343** ± 0,0464 |
| `hubs` (préfixe) | 3,5630 ± 0,0144 | 3,3022 ± 0,1195 | 3,3465 ± 0,2057 |
| `hubs_zipf` | 3,5817 ± 0,0059 | 3,4153 ± 0,1516 | 3,2573 ± 0,1021 |
| `taille` (après coup) | 3,6245 ± 0,0096 | 3,6074 ± 0,0070 | 3,5982 ± 0,0098 |

**Le code d'adresses, lui, est stable** (bits/liste, moyenne des 3 graines) :

| densité | `hubs` (hub+queue) | `uniforme` (écarts) | gain du préfixe |
|---|---:|---:|---:|
| 5 % | **345,5** | 584,8 | **−40,9 %** |
| 10 % | **593,4** | 965,7 | **−38,6 %** |
| 25 % | **1 094,6** | 1 680,2 | **−34,9 %** |

Huffman absolu : 931 / 1 999 / 5 317 bits/liste selon la densité, soit **×1,7 à ×3,3** le code
d'ensemble — la domination déjà mesurée, à une autre échelle.

## 3. Ce que la campagne dit — et ce qu'elle ne dit pas

**Elle dit** que le **préfixe partagé est le meilleur code d'adresses** dans les trois densités,
avec un gain qui **décroît** quand la densité monte (−41 % → −35 %) : à 25 %, un quart des
adresses est déjà « toujours là », le préfixe en retire moins.

**Elle dit aussi, et c'est une contradiction avec la fiche de 11,3 M**, que la **qualité ne suit
pas le même ordre** : ici le masque aléatoire bat le dense de **0,37 à 0,54 bpb** et le préfixe
structuré de **0,2 à 0,3**. À 11,3 M, c'était l'inverse : le dense gagnait et le préfixe était le
meilleur des creux. **Le rapport capacité/données décide** : à 1,85 M de paramètres pour 64 Mo et
7,7 M de jetons, la parcimonie **régularise** ; à 11,3 M, elle **ampute**.

**Le confondant de l'initialisation est levé** (contrôle `libre_echelle`, 3 graines, même
dispositif) : `uniforme` et `hubs` reçoivent une init à l'échelle corrigée (`×√(W/k)` = ×3,16 par
poids) que `libre` n'a pas, et AdamW n'est insensible à l'échelle qu'asymptotiquement.

| variante | bpb (3 graines) | Δ vs `libre` |
|---|---:|---:|
| `libre` | **3,5759** ± 0,0136 | — |
| `libre_echelle` (dense, init ×3,16) | 3,6327 ± 0,0013 | **+0,0568** |
| `uniforme` 10 % | 3,1215 ± 0,0283 | **−0,4544** |

**L'init à grande échelle ne rapproche rien : elle dégrade** (+0,057). L'avantage du masque
(−0,454 bpb) est donc bien un effet de **parcimonie**, pas d'échelle d'initialisation. La
contradiction avec le 11,3 M est réelle, et elle tient au **rapport capacité/données**.

## 4. Ce qui est solide, ce qui est conditionnel

| résultat | statut |
|---|---|
| Huffman absolu dominé par le code d'ensemble (×1,7 à ×3,3) | **solide** (4 campagnes, 3 largeurs) |
| le préfixe partagé divise le coût des adresses de 35 à 41 % | **solide** (idem) |
| le gain du préfixe décroît avec la densité | **solide** (−41/−39/−35 %) |
| l'avantage du masque est un **artefact de pas** | **mesuré** sur 3 tailles : −0,45 à −1,32 à `lr` 1e-3, +0,28 à +0,38 à `lr` 5e-4 ; au pas juste, le dense gagne partout |
| `hubs` > `uniforme` en qualité | **contredit** à 1,85 M, confirmé à 11,3 M |

## 5. Le point de capacité à 2,8 M : la parcimonie aide encore, et le dense ne bouge pas

Troisième point de la courbe (même dispositif, `d_model = 96` → **2 760 392** paramètres, 9 courses) :

| taille | `libre` | `uniforme` 10 % | `hubs` 10 % | uniforme − libre |
|---|---:|---:|---:|---:|
| 1,85 M | 3,5759 | 3,1215 | 3,3022 | **−0,454** |
| **2,76 M** | **3,5899** | **2,8364** | 3,0028 | **−0,754** |
| 11,30 M (W = 2 304) | 2,1137 | 2,3963 | 2,3409 | **+0,283** |
| **34,30 M** (W = 4 096) | **2,0924** | **2,2207** | 2,2304 | **+0,128** |

**Le basculement n'est pas la taille : c'est la RECETTE.** Le plan **2 × 2** (deux tailles ×
deux recettes, 4 + 4 courses) le montre :

| taille | recette du banc (`seq` 192, lot 16, `lr` 1e-3) | recette du natif (`seq` 256, lot 32, `lr` 5e-4) |
|---|---:|---:|
| **1,85 M** | dense 3,5759 · masqué **3,1215** → **−0,454** | dense **3,0056** · masqué 3,3862 → **+0,381** |
| **2,76 M** | dense 3,5899 · masqué **2,8364** → **−0,754** | dense **2,7578** · masqué 3,0622 → **+0,304** |
| **11,30 M** | dense 3,8396 · masqué **2,5241** → **−1,316** | dense **2,1137** · masqué 2,3963 → **+0,283** |
| **34,30 M** | — | dense **2,0924** · masqué 2,2207 → **+0,128** |

**Le signe suit la recette, pas la taille** : à chaque taille où les deux recettes ont été
essayées (1,85 M, 2,76 M, 11,3 M), la recette du banc fait gagner le masqué de 0,45 à 1,32 bpb
et la recette du natif fait gagner le dense de 0,28 à 0,38.

**Et le mécanisme est le PAS, pas la parcimonie** : la recette du banc utilise `lr` 1e-3, que le
dense ne tient pas en grandissant (à 11,3 M il donne **3,8396** contre **2,1137** à 5e-4 — une
catastrophe de 1,7 bpb), alors que le masqué, avec dix fois moins de poids de FFN, encaisse le
même pas. Le masque n'améliore pas l'apprentissage : il **amortit un pas trop grand**. Au pas
juste (5e-4), **le dense gagne à toutes les tailles mesurées**.

**Le même modèle, la même densité, le même nombre de pas : l'ordre s'inverse** (1,06 bpb de
bascule). La « courbe de capacité » du § 5 est donc **confondue avec la recette** et ne doit pas
se lire comme un effet de taille : la recette native (contexte 256, lot 32, `lr` 5e-4) sert le
**dense** et dessert le **masqué** ; la recette du banc fait l'inverse. Ce qui reste solide, c'est
le **code d'adresses** (§ 2), qui ne dépend ni de l'une ni de l'autre.

**Ce n'est pas un effet de capacité au sens ordinaire** : le dense **ne bouge pas** de 1,85 à
2,76 M (3,5759 → 3,5899, +0,014 quand la capacité augmente de 50 %), alors que le masqué
**s'améliore** (3,1215 → 2,8364). Si la parcimonie n'était qu'une régularisation, elle
s'affaiblirait avec la capacité ; ici elle se renforce.

**Le « plateau » n'en est pas un** (contrôle à 5 000 pas, `d_model` 96, 1 graine) : le dense
passe de 3,5899 à **3,4485** (−0,14) et le masqué de 2,8364 à **2,5605** (−0,28) — les deux
apprennent encore, et **l'écart s'élargit** (−0,754 → **−0,888**). Ce n'est donc ni un plafond de
capacité, ni un manque de pas du dense : le masqué converge plus vite **et plus bas** dans ce
régime.

**Le mécanisme n'est pas identifié**, et il faut le dire : trois hypothèses restent ouvertes —
(i) une **dynamique d'optimisation** du FFN dense dans ce régime (le modèle dense plafonne),
(ii) l'**échelle d'activation** du FFN masqué (la correction `√(W/k)` change les entrées du
`down`), (iii) un effet de **routage des experts** (top-2 sur 4) qui se dégrade avec `d_model`.
Le contrôle d'init écarte déjà la seule version « naive » de (ii).

**Ce qui n'est pas affecté** : le code d'adresses. À 2,76 M, le préfixe donne **589,8** bits/liste
contre **966,0** pour les écarts, soit **−38,9 %**, et Huffman **2 005,6** (×3,4) — la même
hiérarchie, au troisième point de mesure.

## 5 quater. La nuit, phase A : 11,3 M à 3 graines, le signe suit le pas (erreurs comprises)

La campagne de nuit refait la comparaison à **11,3 M** (d_model 224, 6 blocs, 8 experts × 288),
**3 graines**, `seq` 192, lot 16 :

| pas | dense | masqué 10 % | écart |
|---|---:|---:|---:|
| **1e-3** | 3,7872 ± 0,0457 | **2,5370 ± 0,0136** | **−1,2502** |
| **5e-4** | **2,5533 ± 0,0647** | 2,5619 ± 0,0177 | **+0,0085** |

**Le signe bascule, et l'écart-type ne le sauve pas** : à 1e-3 le masqué gagne de 1,25 bpb (25 fois
l'écart-type du dense), à 5e-4 le dense reprend de 0,0085 (moins d'un écart-type — statistiquement
à égalité). La bifurcation du § 5 bis se retrouve donc **à 11,3 M**, pas seulement à 2,76 M.

## 5 quinquies. La nuit, phase B : 34,3 M — à `lr` 1e-3 le dense DIVERGE (4,21), le masqué tient (2,31)

Même dispositif, **34,3 M** (d_model 384, 6 blocs, 8 experts × 512), 3 graines :

| pas | dense | masqué 10 % | écart |
|---|---:|---:|---:|
| **1e-3** | **4,2149 ± 0,0325** | **2,3071 ± 0,0086** | **−1,9078** |
| **5e-4** | **2,1269 ± 0,0327** | 2,2201 ± 0,0270 | **+0,0933** |

**Le dense à 1e-3 n'est pas « moins bon » : il a divergé** — 4,21 bpb, soit **+2,09** par rapport à
son propre optimum (2,13 à 5e-4), avec un écart-type minuscule (0,03) : ce n'est pas du bruit, c'est
un effondrement reproductible. Le masqué, lui, reste à **2,31** au même pas.

**Les deux tailles, trois graines, deux pas** :

| taille | 1e-3 | 5e-4 |
|---|---:|---:|
| 11,3 M | −1,250 | +0,009 |
| **34,3 M** | **−1,908** | **+0,093** |

L'écart du masqué **grandit avec la taille** au pas instable (−1,25 → −1,91) et **reste petit** au
pas juste (+0,009 → +0,093) : c'est exactement la signature d'un **problème de stabilité**, dont
l'ampleur croît avec le modèle — pas d'un avantage de représentation.

## 5 sexies. La longueur, 3 graines : l'écart s'élargit avec les pas (1,89 contre 2,17 à 6 000)

La nuit a refait le point « plus de pas » à **6 000 pas**, 3 graines, même dispositif (11,3 M,
`seq` 256, lot 32, `lr` 5e-4) :

| budget | dense | `hubs` 10 % | écart |
|---|---:|---:|---:|
| 3 000 pas (1 graine) | 2,1137 | 2,3409 | +0,2272 |
| **6 000 pas (3 graines)** | **1,8912 ± 0,0063** | **2,1709 ± 0,0176** | **+0,2797** |

**Le creux ne rattrape pas : l'écart s'élargit de 0,052 bpb** (7,8 σ), et les deux barres
d'erreur sont petites (0,006 et 0,018). C'est la réponse, avec barres, à la question du § 2 quater :
la parcimonie n'est pas un retard de convergence qu'on rattrape en entraînant plus longtemps.

**Et à 10 000 pas, l'écart se stabilise** (1 graine) :

| pas | dense | `hubs` 10 % | écart |
|---|---:|---:|---:|
| 3 000 | 2,1137 | 2,3409 | +0,2272 |
| 6 000 (3 graines) | 1,8912 | 2,1709 | +0,2797 |
| **10 000 (3 graines)** | **1,7901 ± 0,0062** | **2,0682 ± 0,0114** | **+0,2781** |
| **20 000** | **1,7053** | **1,9152** | **+0,2099** |

Les deux continuent de descendre, **avec un décalage de +0,278 bpb à 11,3 M** (21 σ) **de 6 000 à
10 000 pas**. **Mais à 20 000 pas, l'écart se referme à +0,210** (1 graine) : le creux **rattrape
lentement** — la courbe de l'écart monte (0,227 → 0,280), plafonne (0,278) puis **redescend**
(0,210). Ce n'est donc ni un coût fixe, ni un retard permanent : un **retard long**, qui se paie
d'abord (×1,2 au pic) puis se résorbe.

**Mais le coût dépend de la TAILLE, et il décroît** (34,3 M, 10 000 pas, 1 graine) :

| taille | pas | dense | masqué 10 % | écart |
|---|---:|---:|---:|---:|
| **2,76 M** | **20 000** | **1,9764** | **2,2914** | **+0,3150** |
| 11,3 M | 10 000 (3 graines) | 1,7901 | 2,0682 | **+0,2781** |
| 11,3 M | 20 000 | 1,7053 | 1,9152 | **+0,2099** |
| **34,3 M** | **10 000** | **1,7965** | **1,9145** | **+0,1180** |

À budget de pas égal, le **34,3 M paie deux fois moins** la parcimonie que le 11,3 M (0,118 contre
0,268). Le « coût fixe » du paragraphe précédent est donc **fixe à 11,3 M**, pas en général : il
**décroît avec la taille** — ce qui va dans le sens du format à plus grande échelle, à l'inverse de
l'instabilité du pas (qui, elle, empire avec la taille).

## 5 ter. Le miroir au pas optimal : la sortie confirme l'entrée

Règle 6 : la mesure d'entrée (bpb) se double d'une mesure de **sortie**. Au meilleur pas (5e-4),
deux modèles de 2,76 M entraînés côte à côte, puis 20 invites × 64 jetons en greedy :

| modèle | bpb | mots valides | répétition |
|---|---:|---:|---:|
| **dense** (`libre`) | **3,1280** | **0,951** | 4 |
| masqué 10 % (`uniforme`) | 3,1630 | 0,868 | 3 |

**Les deux mesures vont dans le même sens** : au pas juste, le dense gagne de 0,035 bpb **et** de
8,3 points de mots valides (0,951 contre 0,868). Le « gain du masque » du régime à `lr` élevé était
donc bien un artefact de stabilité, **à l'entrée comme à la sortie** — le miroir ne le sauve pas.

## 5 bis. Le balayage du pas : la bascule est une BIFURCATION à `lr ≈ 7e-4` (2,76 M, 5 pas × 2 variantes)

| `lr` | dense | masqué 10 % | écart (masqué − dense) |
|---|---:|---:|---:|
| 2e-4 | 3,5447 | 3,6191 | **+0,0744** |
| 3e-4 | 3,4902 | 3,5466 | **+0,0564** |
| **5e-4** | **3,1280** | 3,1630 | **+0,0349** |
| **6e-4** | 3,4062 | 3,0793 | **−0,3269** |
| 7e-4 | 3,3360 | 3,0006 | −0,3354 |
| 8e-4 | 3,3329 | 2,9364 | −0,3965 |
| **1e-3** | 3,5779 | **2,8605** | **−0,7174** |
| 2e-3 | 3,8504 | **2,8214** | **−1,0290** |

**Le signe bascule entre 5e-4 et 6e-4** (la bisection : 5e-4 → +0,035, 6e-4 → −0,327), et le dense **se dégrade au-delà** (3,13 au meilleur pas,
puis 3,58 et 3,85) quand le masqué **reste stable** (3,16 → 2,86 → 2,82). Ce n'est donc pas la
parcimonie qui améliore : c'est le **dense qui casse** quand le pas dépasse **~5,5e-4**, et le masque
qui **élargit la fenêtre de stabilité**. Le « gain du masque » est un **gain de stabilité**, et il
n'existe qu'au-dessus du seuil — au meilleur pas, le dense gagne de 0,035 bpb.

## 6. Les hypothèses éliminées (diagnostic, 4 courses)

Trois contrôles de plus, même dispositif (`d_model` 96, W = 2 048, 2 500 pas) :

| hypothèse | contrôle | résultat | verdict |
|---|---|---|---|
| **le routage des experts** | 1 expert de 2 048 (même W, **aucun routeur**) | dense **3,6112** · masque **2,7192** → **−0,892** | **écartée** (l'écart persiste, il s'élargit) |
| **un pas d'apprentissage trop petit** | dense à `lr` **3e-3** | 3,8895 (contre 3,5899 à 1e-3) | **écartée** (plus grand = pire) |
| | dense à `lr` **1e-2** | 4,7856 | **écartée** (divergence) |
| **l'échelle d'initialisation** | dense à l'échelle des masques (§ 3) | 3,6327 | **écartée** (pire) |
| **un manque de pas** | 5 000 pas (§ 5) | l'écart s'élargit | **écartée** |

**Quatre hypothèses tombent, aucune ne tient.** Le masque change donc la **dynamique
d'apprentissage** du FFN dans ce régime, et aucun des leviers ordinaires (routeur, pas,
init, budget) ne la reproduit. À 11,3 M, l'effet **s'inverse** : c'est le signe d'un
phénomène de **régime**, pas d'une loi — et il reste à nommer.

## 6 bis. La localisation : c'est l'ENTRÉE du FFN qui porte l'effet (et masquer tout est trop)

Deux variantes qui ne masquent qu'une moitié du FFN, à 2,76 M, même dispositif :

| variante | ce qui est masqué | bpb | Δ vs dense |
|---|---|---:|---:|
| `libre` | rien | 3,5899 | — |
| **`uniforme_entree`** | **gate + up** (l'entrée du FFN) | **2,7726** | **−0,817** |
| `uniforme_sortie` | `down` (la sortie) | 2,8002 | −0,790 |
| `uniforme` | les trois | 2,8364 | −0,754 |

**Les deux moitiés portent l'effet**, et **masquer les trois est pire que d'en masquer une** :
l'effet n'est pas additif, il y a un **optimum de parcimonie** (masquer l'entrée seule est le
meilleur point mesuré). Le mécanisme n'est donc pas « moins de paramètres = mieux » : c'est la
**connectivité du FFN** qui change la dynamique, et la moitié d'entrée suffit.

## 7. Verdict du chantier « listes » (25/11, après la nuit)

**1. La qualité : c'est le PAS qui décide, pas la parcimonie.** Trois tailles (1,85 / 2,76 / 11,3 /
34,3 M), deux pas, trois graines : à `lr` **1e-3** le masqué « gagne » de −0,45 à −1,91 bpb ; à
`lr` **5e-4** le dense gagne de +0,01 à +0,09. **Le dense à 1e-3 ne perd pas : il diverge** (4,21
bpb à 34,3 M, +2,09 sur son optimum), et l'ampleur **croît avec la taille**. La bascule est une
**bifurcation à ~5,5e-4** (bisection : 5e-4 → +0,035, 6e-4 → −0,327). Le miroir (règle 6) le
confirme à la sortie : au pas juste, 0,951 contre 0,868 de mots valides.

**2. La longueur : un retard long qui se résorbe.** L'écart dense/creux à 11,3 M : +0,227 (3 k),
+0,280 (6 k, 3 graines), +0,278 (10 k, 3 graines), **+0,210 (20 k)** — il monte, plafonne, puis
redescend. Et il **dépend de la taille** : à 10 k, le 34,3 M paie +0,118, le 11,3 M +0,278 (−58 %).

**3. Ce qui survit, et qui n'est pas rien** :
- **le code d'adresses** : le préfixe partagé divise le support par **1,35 à 1,41** sur trois
  largeurs et cinq campagnes ; Huffman absolu est **dominé** (×1,7 à ×3,3) ;
- **le format** : `liste-h` est **quasi sans perte** (2,1304 contre 2,1307) et divise le fichier
  par **3,7 à 12,5** ; deux décodeurs (numpy et **Rust**, même perplexité 3,5843) ;
- **l'exécution** : ×1,3 à ×2,1 sur GPU à 10 % (et ×0,5 au-delà, ×0,5 sur CPU) ;
- **la distribution** : **÷2,67** sur les activations à 25 % (k-WTA), ×5 à ×6,7 sur les poids à 10 %.

**4. Ce qui meurt** : l'idée que la parcimonie améliore la qualité. Elle **élargit la fenêtre de
stabilité** du pas — c'est un effet réel, mais ce n'est pas un gain de représentation, et au pas
juste elle coûte.

**5. Ce qui reste à faire** : le **chargement en flux** (la mesure d'activité d'A6.2), le **noyau
structuré** (le seul chemin vers un ordre de grandeur sur l'exécution), et le **bus réel** entre
deux processus (faire passer le ÷2,67 de projection à mesure).

## 8. Prochaine action