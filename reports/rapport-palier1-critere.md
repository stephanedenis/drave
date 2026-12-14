# N — le critère du palier 1 réécrit (v2) : le 142 M q28 échoue d'une seule règle (une boucle de 8 octets), le 73 M de deux, la référence 34 M sur les mots

> **Ligne de roadmap** : **N** (le palier 1, le 142 M q28 candidat) · **Date** : 2026-12-14
> **Verdict** : ⚠️ **le critère v2, pré-enregistré avant la mesure, refuse les deux paliers — et dit
> pourquoi.** Sur 3 prompts × 200 octets en **top-40 / T = 0,5** (graine 1 234) : le **142 M q28**
> passe **3 règles sur 4** — UTF-8 3/3, mots pleins V14 **0,681** (≥ 0,50), syntaxe **3/3** sorties
> avec GV, ciment **0,595** (≥ 0,40) — et **échoue sur la boucle** : une seule sortie sur trois
> contient une répétition immédiate de 8 octets (` au rang au rang`), un cycle consécutif de 8 o
> (seuil 8). Le **palier 1 73 M** échoue sur **deux** règles : **2/3** boucles (cycles 15 et 19 o,
> dont ` de la construction de la construction…`) et **trigrammes 5** (> 3), avec V14 **0,615** et
> ciment **0,652**. La **référence 34 M** échoue sur les **mots** (V14 **0,038**) et la **syntaxe**
> (ciment 0,271) ; son UTF-8 n'est strict que 2/3. Les **contrôles négatifs** échouent : poids au
> hasard (UTF-8 0/3, 283 octets invalides, V14 0,000) et unigramme d'octets (UTF-8 0/3, 39 octets
> invalides, V14 0,012). Le **greedy**, mesuré mais non jugeant, **boucle** chez les trois modèles
> (q28 : cycles 12 et 39 o ; 73 M : 80 et 78 o ; 34 M : 8 o) — le régime de production est bien le
> top-40.
> **Robustesse exploratoire (3 graines, § 5 bis)** : q28 passe le critère sur **2/3** graines (7 et 42 : 0 boucle, V14 0,689, 3/3 GV), pas sur la graine pré-enregistrée 1 234 (une boucle de 8 o) ; le 73 M passe **1/3** (graine 42) et échoue sur 1 234 et 7.
> **Dispositif** : [`tools/banc_palier1_critere.py`](../tools/banc_palier1_critere.py), critère v2
> **pré-enregistré** dans [`docs/pilotage/natif-plan.md`](../docs/pilotage/natif-plan.md) § 6 bis
> (commit `3dd10e161`) ; torch (`NativeModel`) sur GPU ; modèles : q28
> (`work/nuit-26-11/q28.pt`, 141 935 400 params, 100 000 pas, PPL val 2,760), palier 1
> (`work/n2ac/mix1024-100m-palier1.pt`, 73 366 568 params, PPL 3,021), référence
> (`work/n2ac/mix1024-60k.pt`, 34 301 224 params, PPL 2,404) ; contrôles : poids au hasard
> (architecture q28, graine 1 234), unigramme d'octets (4 Mo du corpus palier 1).
> **Contrôles** : déterminisme (deux générations identiques pour chaque modèle et chaque régime) ;
> deux contrôles négatifs refusés ; 50 octets (préfixe des mêmes sorties) rapportés pour la
> continuité avec le banc du 01/12 — et le q28 y bat le 73 M en V14 comme en syntaxe.
> **Ce qui pourrait le rendre faux** : **une seule graine** d'échantillonnage (1 234) et **un seul
> décodage** jugé ; **3 prompts** ; le seuil de boucle à **8 octets** est sévère — un seul bigramme
> répété (` au rang au rang`) suffit à refuser q28, alors que ses 3 sorties sont du français
> lisible ; les seuils sont ancrés sur le banc du 01/12 à 50 octets (73 M : V14 0,5455, ciment
> 0,5665 ; 34 M : 0,1005, 0,2741) ; le juge est l'analyseur **heuristique** (`bl.Heuristique`), pas
> le gold ; q28 et le 73 M diffèrent aussi par le **budget** (100 000 vs 30 000 pas) et non
> seulement par la taille — le critère juge un modèle, pas la taille.
> **JSON** : [`palier1-critere.json`](palier1-critere.json) · **Critère** :
> [`../docs/pilotage/natif-plan.md`](../docs/pilotage/natif-plan.md) § 6 bis · **Banc amont** :
> [`rapport-palier1-banc.md`](rapport-palier1-banc.md).

## 1. La question

Le critère du palier 1 disait « **50 octets cohérents sur 3 prompts ; répétition ≤ 3** ». Le banc
du 01/12 ([`rapport-palier1-banc.md`](rapport-palier1-banc.md) § 7) a montré qu'il ne mesure pas
ce qu'on croit : à 50 octets, la répétition ≤ 3 est satisfaite par du bruit, la longueur ne
contient qu'un cycle, le décodage n'est pas nommé et la cohérence n'a pas de juge. Le critère
**v2** a été pré-enregistré (commit `3dd10e161`) avant toute mesure, puis appliqué au candidat
**142 M q28** et aux deux modèles de référence.

## 2. Le critère v2 (pré-enregistré)

Décodage **top-40 / T = 0,5**, graine **1 234**, 3 prompts fixes (« La France est », « Le chat »,
« Dans la ville »), **200 octets** générés par prompt. Un modèle franchit le palier ssi :

| règle | condition |
|---|---|
| **UTF-8** | 3/3 sorties strictes, 0 octet invalide |
| **mots** | mots pleins V14 de la génération ≥ **0,50** en moyenne |
| **boucle** | aucun **cycle consécutif ≥ 8 o**, aucun **segment ≥ 12 o répété ≥ 3 fois** (non chevauchant) ; trigrammes de mots générés ≤ **3** |
| **syntaxe** | ≥ **2/3** sorties avec au moins une **GV**, et **ciment** moyen ≥ **0,40** |

Le **greedy** est mesuré mais **ne juge pas** (régime bouclant connu). Les métriques à **50 o**
(préfixe des mêmes générations) sont rapportées pour la continuité.

## 3. Les résultats (200 octets, top-40 / T = 0,5) — le tableau de jugement

| modèle | UTF-8 | mots V14 ≥ 0,50 | boucle (0, ≤ 3 trigr.) | syntaxe (≥ 2/3 GV, ciment ≥ 0,40) | verdict v2 |
|---|---:|---:|---:|---:|---|
| **q28 142 M** | 3/3 | **0,681** | **NON** : 1/3 boucle (` au rang` ×2) ; trigr. 3 | 3/3 GV, ciment **0,595** | **refusé** (1 règle) |
| palier 1 73 M | 3/3 | 0,615 | **NON** : 2/3 boucles (15, 19 o) ; trigr. **5** | 3/3 GV, ciment 0,652 | **refusé** (2 règles) |
| référence 34 M | 2/3 | **0,038** | oui (0 boucle, trigr. 1) | **NON** : ciment 0,271 | **refusé** (3 règles) |
| contrôle aléatoire | **0/3** (283 o inv.) | 0,000 | oui | oui (ciment 0,817) | **refusé** (2 règles) |
| contrôle unigramme | **0/3** (39 o inv.) | 0,012 | oui | **NON** : ciment 0,376 | **refusé** (3 règles) |

**Détail des règles** (`jugement` du JSON, `true` = règle tenue) :

| modèle | régime | utf8 | mots | boucle | syntaxe | passe |
|---|---|:---:|:---:|:---:|:---:|:---:|
| q28 142 M | greedy | oui | oui | **non** | oui | non (non jugé) |
| **q28 142 M** | **top-40/0,5** | oui | oui | **non** | oui | **non** |
| palier 1 73 M | greedy | oui | oui | **non** | **non** | non (non jugé) |
| palier 1 73 M | top-40/0,5 | oui | oui | **non** | oui | non |
| référence 34 M | greedy | oui | **non** | **non** | **non** | non (non jugé) |
| référence 34 M | top-40/0,5 | **non** | **non** | oui | **non** | non |

**Déterminisme** : les deux générations de contrôle sont identiques pour les trois modèles et les
deux régimes (`deterministe: true`). Les **50 premiers octets** donnent les mêmes classements
(q28 : V14 0,715, 0 boucle ; 73 M : V14 0,585, 2 boucles ; 34 M : V14 0,112, 0 boucle ; voir
`premiers_50_agregat` du JSON).

## 4. Les sorties (verbatim, top-40 / T = 0,5)

**q28 142 M** — les trois sorties sont du français lisible ; la seule faute de boucle est un
bigramme répété dans la troisième :

| prompt | 200 octets générés |
|---|---|
| La France est | ` de forme et de noir de couleur vert ou bleu primaire. Dérivés L'avertissement de la face est le produit de la face extérieure (Bourg-en-Bresse) et de la face extérieure (Bourg-en-Bresse). En cas ` |
| Le chat | ` de Rouen est l'abbé et le chat de Rouen et procureur du roi du Mouvement de Rouen en 1889. Son chat de Rouen est également procureur de la République de Rouen en 1911 et de Rouen à la fin du . Il` |
| Dans la ville | ` de Rome, en Italie, de la côte du Monte Carpino et de la Corte d'Italie. Elle a été élevée au rang au rang de la partie située dans le nord de la partie supérieure de la ville de Rome, dans la` |

La boucle détectée sur « Dans la ville » est le **cycle consécutif** ` au rang` (8 octets) : la seule
règle manquée. La sortie 1 répète « de la face extérieure (Bourg-en-Bresse) » **deux** fois (42 o),
ce que la règle pré-enregistrée (segment ≥ 12 o répété **≥ 3** fois) ne sanctionne pas.

**palier 1 73 M** — les boucles sont franches :

| prompt | 200 octets générés |
|---|---|
| La France est | ` de , avec des parties de la chapelle de la Légende et à son propre travaillant dans le cadre de la Légende de la Légende. Elle est professeur pour la première fois en 1994 et conserve par les co` |
| Le chat | `tant la concession de la concession de sa construction. À son retour de la construction de la construction de la construction de la consistance de la construction de la construction de la constructio` |
| Dans la ville | ` de Rome en 1992. Il est décrit par l'Armée royale de Saint-Martin et le décrivain de la famille de Chaudon de Hérault. Il a été nommé par l'Armée de la Mauna. Le , le , le conseil d'administr` |

**Greedy (non jugeant)** — q28 boucle aussi (cycle de 39 o : « est de la commune de Barcelone, à
l'ouest de la commune de Barcelone… » ; cycle de 12 o : « Bernhard de Bernhard de »), et le 73 M
rejoue ses boucles connues (cycles 80 et 78 o : « de Jean Bertrand et de Jean Bertrand… », « de
Paris et de la commune de Paris… »).

**Référence 34 M** — le bruit numérique d'avant (V14 0,038, ciment 0,271) : le critère v2 le
refuse comme il doit. Son output 2 de top-40 finit sur un octet incomplet (UTF-8 strict 2/3, 0
octet de remplacement) ; la règle 1 exige la stricte.

## 5. Ce que ça change

1. **Le critère v2 nomme l'échec** : le q28 ne perd pas sur la langue (mots V14 0,681 contre
   0,038 pour la référence ; ciment 0,595 contre 0,271 ; 3/3 sorties avec GV) mais sur **une**
   répétition immédiate de 8 octets dans 1 sortie sur 3. Le 73 M perd sur **deux** règles (boucles
   franches et trigrammes 5) ; la référence 34 M reste sous le plancher lexical et syntaxique.
2. **Le 142 M q28 est le meilleur candidat mesuré** : il bat le 73 M sur le V14 généré (0,681
   contre 0,615) et sur les boucles en top-40 (1 contre 2), tout en restant derrière sur le
   ciment (0,595 contre 0,652). Il n'est pas encore au palier 1 au sens strict du critère v2.
3. **Les contrôles tombent** : poids au hasard et unigramme échouent par l'UTF-8 et les mots ; le
   ciment seul (0,817 pour le hasard) n'est pas un juge suffisant — ce qui confirme que la règle
   « mots V14 » est nécessaire.
4. **Le critère est falsifiable et sévère** : un seuil de boucle à 8 o refuse un bigramme répété
   sans refuser la langue. Un **critère v3** (par exemple un seuil de cycle ≥ 12 o, ou ≥ 3
   occurrences, sur **plusieurs graines**) est à **pré-enregistrer** avant d'être mesuré — pas à
   ajuster après avoir vu q28.

## 5 bis. Contrôle de robustesse (exploratoire, 3 graines)

Après le verdict pré-enregistré (graine 1 234), le même protocole top-40/0,5 a été rejoué avec
les graines 7 et 42 (`work/n2-clean-nuit/critere_seeds.py`, JSON
[`palier1-critere-seeds.json`](palier1-critere-seeds.json)). **Exploratoire** : cela ne change pas
le verdict du critère pré-enregistré, cela mesure sa sensibilité au tirage.

| modèle | graine | boucles | trigr. max | V14 | ciment | GV | verdict v2 |
|---|---:|---:|---:|---:|---:|---:|---|
| q28 142 M | 1 234 (pré-enr.) | **1** | 3 | 0,681 | 0,595 | 3/3 | refusé (boucle) |
| q28 142 M | 7 | **0** | 3 | 0,689 | 0,544 | 3/3 | **PASSE** |
| q28 142 M | 42 | **0** | 3 | 0,689 | 0,571 | 3/3 | **PASSE** |
| palier 1 73 M | 1 234 (pré-enr.) | **2** | **5** | 0,615 | 0,652 | 3/3 | refusé (2 règles) |
| palier 1 73 M | 7 | **2** | **5** | 0,624 | 0,546 | 3/3 | refusé (2 règles) |
| palier 1 73 M | 42 | **0** | 3 | 0,620 | 0,568 | 3/3 | **PASSE** |

**Lecture.** La boucle de « au rang » est bien un **accident de tirage** (graine 1 234) : sur les
deux autres graines, q28 est **0 boucle** et passe les 4 règles (V14 0,689, ciment 0,544–0,571,
3/3 GV). Le 73 M, lui, ne passe qu'**1 graine sur 3** : sur 7 il boucle encore (2 boucles,
trigrammes 5). Le critère v2 **sépare donc les deux candidats en robustesse** : **q28 2/3**,
**73 M 1/3** — et confirme que la règle « boucle » est la plus fragile (elle dépend du tirage au
seuil de 8 o).

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Une graine, un décodage** : la boucle de « au rang » est un accident de tirage — mesuré au
   § 5 bis (q28 passe 2/3 graines, 73 M 1/3). Le verdict pré-enregistré porte sur la graine 1 234 ;
   la robustesse est exploratoire, sur 3 graines seulement.
2. **3 prompts, 200 octets** : un échantillon ; un autre prompt peut déclencher une autre boucle.
3. **Le seuil de boucle 8 o** est un choix de critère, pas une mesure ; la règle « ≥ 3
   occurrences » du segment de 12 o ne sanctionne pas la répétition double (face extérieure).
4. **Le juge est heuristique** (`bl.Heuristique`), pas le gold ; le ciment du contrôle aléatoire
   (0,817) montre que ce chiffre seul ne dit pas la langue.
5. **Taille et budget confondus** : q28 a 100 000 pas, le 73 M 30 000 ; le critère juge le
   modèle, pas la taille.
6. **Fenêtres** : 256 octets pour q28 et le 73 M, 1 024 pour la référence 34 M (le contexte de
   200 octets n'est pas au-delà de 256).

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/banc_palier1_critere.py`](../tools/banc_palier1_critere.py) | le banc : critère v2, génération torch, juge, contrôles |
| [`../docs/pilotage/natif-plan.md`](../docs/pilotage/natif-plan.md) | le critère v2 pré-enregistré (§ 6 bis) |
| [`palier1-critere.json`](palier1-critere.json) | les 3 modèles × 2 régimes, les contrôles, les jugements |
| [`palier1-critere-seeds.json`](palier1-critere-seeds.json) | robustesse exploratoire : q28 et 73 M, graines 1 234 / 7 / 42 |
| [`rapport-palier1-banc.md`](rapport-palier1-banc.md) | le banc v1 (50 octets) et la dette du critère |

```bash
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/banc_palier1_critere.py \
    --modeles q28_142m,palier1_73m,reference_34m --controles \
    --sortie reports/palier1-critere.json
```

Durée mesurée : **60,8 s** sur GPU (chargement des 3 modèles + génération + contrôles).

## 8. Verdict

- **Critère v2 mesuré** : q28 142 M **refusé d'une règle** (boucle de 8 o, ` au rang au rang`,
  1/3 sorties) ; 73 M **refusé de deux** (2 boucles + trigrammes 5) ; 34 M **refusé de trois**
  (UTF-8, mots, syntaxe).
- **q28 est le meilleur candidat** sur la langue : V14 **0,681**, ciment **0,595**, 3/3 GV — contre
  0,038 / 0,271 pour la référence 34 M.
- **Les contrôles échouent** (aléatoire : UTF-8 0/3, V14 0 ; unigramme : UTF-8 0/3, V14 0,012).
- **Robustesse** (exploratoire, 3 graines) : q28 passe **2/3** (7 et 42), le 73 M **1/3** (42) —
  la boucle de 8 o de la graine 1 234 est un accident de tirage ; la règle « boucle » reste la plus
  fragile.
- **La suite** : pré-enregistrer un critère v3 (seuil de boucle, **plusieurs graines**, juge) avant
  de rejouer q28 ; en v2, le palier 1 est **franchi par q28 sur 2 graines sur 3** (exploratoire),
  pas par le 73 M en majorité.
