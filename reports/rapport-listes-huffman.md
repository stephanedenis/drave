# Listes — l'adressage Huffman est dominé (×2,10) ; le gain est le préfixe partagé, et il faut l'imposer (−38 %, qualité au moins égale)

> **En une ligne** : sur un petit `drave-n0` (575 540 paramètres, octets, FFN en listes de
> 1 024 adresses à 10 % de densité), le support coûte **480 bits/liste** au code d'ensemble
> (1,2 % au-dessus du plancher de 474), **1 008 bits** à un Huffman sur les adresses absolues
> (**×2,10** : il est aveugle à la structure), et **294 bits** — **−38,4 %** — à un code à deux
> niveaux **une fois qu'un préfixe partagé a été imposé à l'init** ; avec une queue de Zipf, la
> queue tombe à **250 bits (−45,5 %)**. Le coût qualité de cette structure est **nul** :
> **+0,0073 à +0,0109 bpb** contre **+0,0125** pour un masque uniforme et **+0,0274** pour
> prune → réentraînement.
>
> **Ligne de roadmap** : **A5** (formats, la représentation) et **N** (« la structure s'impose
> dès l'init », [`deux-entropies.md`](../docs/theorie/deux-entropies.md) § 7) · **Date** : 2026-11-23.
> Données : [`listes-huffman-rodage.json`](listes-huffman-rodage.json) · porte
> [`porte-codec-listes`](../tools/porte-codec-listes.sh).

## 1. La question

A5 a clos la recherche de structure : le support d'une matrice entraînée est quasi i.i.d.,
le codage par écarts est au plancher d'entropie à 0,3 % près, et **l'ordre des adresses ne
gagne que 0 à 2,5 %** ([fiche](rapport-indices-semantiques-27b.md) § 2.8). L'idée qui restait
sur la table est **l'adressage Huffman** : donner aux adresses fréquentes des codes courts,
aux rares des codes longs, et payer la liste au prix de sa distribution. La théorie des
[deux entropies](../docs/theorie/deux-entropies.md) dit que la structure alignée est un
**artefact** et qu'il faut donc l'**imposer** ; la question devient donc double :

1. **Un Huffman sur les adresses peut-il battre le code d'ensemble** (bitmap à haute densité,
   écarts entropiques à basse densité) quand la structure est celle d'un modèle ordinaire ?
2. **Quel code faut-il pour une structure imposée** — et que coûte cette structure en qualité ?

Ce banc répond aux deux, avec un modèle qu'on peut entraîner en 75 s par variante, et un
codec qui compte des **bits exacts** (pas une formule approchée).

## 2. Le fait négatif : un Huffman d'adresses est aveugle, et il est dominé

### 2.1 Le théorème, vérifié à la machine

Un code de Huffman statique sur les adresses a un coût par liste de

    Σ_{a∈S} −log₂ π̂(a)

où `π̂` est la **marginale** des adresses. Il ne dépend donc **que** de la marginale : il est
**invariant par toute permutation de l'alphabet**. Réordonner les adresses — les hubs d'abord,
les jetons triés par leur empreinte sémantique — ne change **pas un seul bit**. Le banc le
vérifie exactement (`invariance_huffman = 0,0000` dans l'autotest) et vérifie que le code par
écarts, lui, **voit** la permutation (`ecart_permutation_ecarts = 0,0016`).

Conséquence : le Huffman d'adresses ne peut exploiter **ni** l'ordre, **ni** la localité,
**ni** un préfixe partagé, **ni** la structure de blocs — c'est-à-dire rien de ce que A5/A6
ont mesuré et rien de ce que la théorie dit qu'il faut imposer. Il ne lui reste que la
marginale, et à basse densité la marginale ne suffit pas.

### 2.2 L'écart au plancher, sur cinq sources

64 listes de 2 048 adresses, 2 % et 10 % de densité, hubs partagés ou non
(`python3 tools/codec_listes.py --synthetique`) :

| source | écart. entropie | plancher | écart / plancher | **Huffman abs.** | **Huffman / écart** |
|---|---:|---:|---:|---:|---:|
| uniforme 2 % | 286,6 | 285,9 | **1,002** | 429,5 | **1,50** |
| uniforme 10 % | 965,8 | 956,0 | **1,010** | 2 242,2 | **2,32** |
| hubs 2 % (16 hubs) | 280,2 | 285,9 | 0,980 | 356,8 | 1,27 |
| **hubs 10 % (128 hubs)** | 958,3 | 956,0 | 1,002 | 1 921,3 | **2,00** |
| **hub + queue (10 %)** | **486,9** | **461,7**¹ | 1,055 | — | — |

¹ plancher *une fois le préfixe connu* : log₂ C(N−h, k−h) — 462 bits contre 956 sans le
préfixe. La ligne « hub + queue » est le code à deux niveaux : les 128 hubs sortent de
l'alphabet (coût d'en-tête `h·log₂N` amorti), la queue est codée séparément.

Lectures :

- **le code d'ensemble est au plancher** (1,002 à 1,010) — A5 reproduit, à 1 % près ;
- **Huffman absolu est à ×1,50 (2 %) et ×2,32 (10 %)** du code d'ensemble : à 10 % de densité
  il coûte **0,985 b/poids, soit presque le bitmap** (1,0) qu'il prétendait remplacer ;
- **imposer un préfixe partagé divise le plancher par deux** (956 → 462 à 10 %) — et le code
  à deux niveaux le suit (486,9, à 5 % du plancher-hubs) ;
- **Huffman absolu ne voit pas ce gain** : 1 921 bits là où le code à deux niveaux en coûte 487.

### 2.3 La leçon du ×2,17, appliquée

Le dépôt a déjà retiré un gain de ×2,17 parce que le code proposé violait l'inégalité de
Kraft (Σ2^−l ≈ 1,99 > 1). Le codec de ce banc **refuse** un tel code
(`verifier_kraft([1,1,1])` lève), vérifie Kraft ≤ 1 sur chaque construction (mesuré : **1,0000**),
fait l'**aller-retour exact** des symboles, et **compte l'en-tête du codebook** (`K` longueurs
× ⌈log₂ λmax⌉ bits, amorties sur l'axe) — le terme que le modèle de coût du ×2,17 avait omis.
Sans lui, un code paraît moins cher qu'il n'est — c'est exactement l'erreur du ×2,17.

## 3. Le fait positif : le préfixe partagé, imposé, et gratuit

### 3.1 Le banc

Un **tout petit `drave-n0`** natif (octets, 3 blocs, `d_model = 48`, FFN creux, 575 540
paramètres) dont les trois matrices FFN (`gate`, `up`, `down`) sont lues comme des **listes de
1 024 adresses** : `gate`/`up` efférentes (une liste par entrée), `down` afférentes (une liste
par sortie). Cinq variantes, **même densité (10 %), mêmes fenêtres, mêmes graines** :

| variante | ce qui est imposé | régime |
|---|---|---|
| `libre` | rien (dense) | la référence de qualité |
| `taille` | top-k par liste à mi-parcours, puis gelé | **découvrir puis imposer** |
| `uniforme` | masque uniforme, tiré à l'init | même densité, **pas de skew** |
| `hubs` | 51 canaux partagés par toutes les listes d'un tenseur + queue uniforme | le **préfixe** |
| `hubs_zipf` | les 51 mêmes + queue de Zipf | préfixe + queue à popularité |

### 3.2 Les chiffres (3 graines, 800 pas, 575 540 paramètres)

| variante | bpb (moyenne ± écart-type des 3 graines) | Δ vs dense | support (bits/liste) | **vs `uniforme`** |
|---|---:|---:|---:|---:|
| `libre` | 3,6514 ± 0,0021 | — | 480,2 ² | — |
| `taille` | 3,6788 ± 0,0007 | **+0,0274** | 480,2 | 0 % |
| `uniforme` | 3,6639 ± 0,0027 | **+0,0125** | 479,9 | — |
| `hubs` | 3,6623 ± 0,0019 | **+0,0109** | **293,7** | **−38,4 %** |
| `hubs_zipf` | **3,6587 ± 0,0008** | **+0,0073** | **250,1** | **−45,5 %** |

² post-hoc (top-k) : le support est extrait des poids entraînés, il n'est pas celui d'un
modèle compressé — c'est le régime « découvrir » de A5.

Le détail par code, à 10 % de densité (`ffn_total`, moyenne des 3 graines) :

| variante | bitmap | gamma | **écarts entropie** | **Huffman abs.** | blocs (combinatoire) | **hub + queue** | hubs détectés |
|---|---:|---:|---:|---:|---:|---:|---:|
| `libre` | 1 024 | 580,3 | 480,2 | 989,7 | 729,5 | 480,3 | 0 |
| `taille` | 1 024 | 580,4 | 480,2 | 991,7 | 728,8 | 480,2 | 0 |
| `uniforme` | 1 024 | 581,5 | 479,9 | **1 008,4** | 730,8 | 480,0 | 0 |
| `hubs` | 1 024 | 583,4 | 476,7 | 887,1 | 729,1 | **293,7** | 306 = 6 × 51 |
| `hubs_zipf` | 1 024 | 530,2 | 458,8 | 825,3 | 666,8 | **250,1** | 322 |

Trois choses que ce tableau dit, et qu'aucune formule ne donnait :

1. **Le support découvert n'a aucune structure** : `taille` (top-k par magnitude, le meilleur
   choix « classique ») a exactement le même coût d'adresses que le hasard — 480,2 contre
   479,9 — et aucun hub détecté. C'est A5, sur un modèle **entraîné par ce banc**.
2. **Huffman absolu capte un peu du skew** (1 008 → 887 → 825, soit −12 à −18 %) mais reste à
   **×3,02 et ×3,30** du code à deux niveaux : la marginale voit les hubs, elle ne voit pas
   qu'ils sont *toujours là* — et c'est cette certitude-là qui vaut 38 %.
3. **Le code par blocs ne paie pas à 10 %** : 730 bits (blocs de 32, masque intra-bloc
   combinatoire) contre 480 pour les écarts — à cette densité les blocs sont presque tous
   non vides, et le codage de blocs paie un niveau de plus sans rien retirer.

### 3.3 Le compte en bits par poids

À 10 % de densité, signes à 1 bit par non-nul (le reste — échelles — est égal pour toutes
les variantes, donc absent de la comparaison) :

| variante | support | signe | **total** | vs ternaire dense (2 b/poids) |
|---|---:|---:|---:|---:|
| `uniforme` / `taille` | 0,469 | 0,100 | **0,568** | **×3,52** |
| `hubs` | 0,287 | 0,100 | **0,386** | **×5,18** |
| `hubs_zipf` | 0,244 | 0,100 | **0,344** | **×5,82** |
| Huffman absolu | 0,985 | 0,100 | 1,085 | ×1,84 (pire que le masque) |

## 4. Le prix de la structure : il est nul, ici

Le résultat qui n'était pas acquis : **imposer la structure ne coûte pas de qualité, il en
rapporte**. `hubs_zipf` est **meilleur** que `uniforme` de 0,0052 bpb (**3,2 σ** sur l'erreur type de la
différence à 3 graines) et meilleur que `taille` de 0,0202 bpb (**32 σ**), tout en coûtant 45 %
de moins en adresses ; `hubs` et `uniforme` sont, eux, indiscernables (0,8 σ). L'ordre des
variantes est stable sur les 3 graines pour `taille` > `uniforme` > `hubs` > `hubs_zipf`.

Deux lectures, non exclusives :

- **l'initialisation compte plus que le choix post-hoc** : un masque tiré à l'init laisse
  l'optimisation s'adapter à sa structure ; un masque découvert après 400 pas puis gelé
  enferme le modèle dans un choix fait sans lui ;
- **un préfixe partagé est une brique utile** (un tronc commun de canaux FFN lus par toutes
  les entrées), pas une contrainte : il agit comme un *bottleneck* partagé qui régularise.

C'est exactement ce que la théorie prescrivait — *la structure s'impose, elle ne se découvre
pas* — et c'est la première fois qu'elle est **chiffrée sur les listes** : la même structure
qui ne coûte rien en qualité divise le coût du masque par 1,6 à 1,8.

## 5. Le dispositif

- **Modèle** : `drave-n0` natif, octets (vocab 256), 3 blocs, `d_model = 48`, 4 experts ×
  256 = **W = 1 024**, top-2, k-WTA 0,25, fenêtre locale 256, cellule de pensée 1 pas ;
  **575 540 paramètres**. Les trois matrices FFN par bloc (`gate` 1 024 × 48, `up` 1 024 × 48,
  `down` 48 × 1 024) portent les listes : **432 listes**, `nnz` = 102 par liste, densité
  **9,96 %**.
- **Entraînement** : 800 pas, `seq = 192`, lot 16, AdamW `lr = 1e-3`, `weight_decay = 0,01`,
  gradient clippé à 1 ; **mêmes fenêtres** pour toutes les variantes (van der Corput sur le
  compteur de pas), graines 1–3 pour l'init. 75 s par course, **1 125 s** pour les 15 courses,
  CPU (le GPU n'est pas utile à cette taille).
- **Corpus** : `data/wiki_mix/propre/train.txt` (tranche de 16 Mo, sha256 `5f44ab12…`),
  validation `val.txt` (1,5 Mo, sha256 `d2904baa…`), corpus **épinglé** `fae5bb73…` —
  la provenance est recopiée dans le JSON.
- **Codec** : [`tools/codec_listes.py`](../tools/codec_listes.py) — Huffman canonique
  (Kraft vérifié, aller-retour exact), bitmap, Elias gamma, **écarts entropiques**,
  blocs + masque intra-bloc, **préfixe partagé + queue**, et les planchers
  (`log₂ C(N,k)`, `k·H(π)`, `log₂ C(N−h, k−h)`). Le codebook est partagé par axe et son
  en-tête est **compté** ; les hubs sont détectés **par tenseur** (présence ≥ 95 %), pas sur
  l'union des blocs — mesurer sur l'union dilue leur présence à 1/3 et les fait disparaître.
- **Banc** : [`tools/bench_listes.py`](../tools/bench_listes.py) — cinq variantes, mêmes
  fenêtres, export DRVM, points de contrôle sauvegardés.
- **Reproductibilité** : `bash tools/porte-codec-listes.sh` (les invariants du codec),
  puis `python3 tools/bench_listes.py --variantes … --densites 0.10 --graines 1 2 3 …`
  avec la config de `listes-huffman-rodage.json`.

## 6. Contrôles négatifs

1. **Sans hub, le « préfixe » ne gagne rien** : sur une source à h = 0, `hub_entropie` est
   **identique à l'octet** à `ecarts_entropie` (gain exactement 0, `sans_hub_gain = 0,0000`).
2. **Le masque uniforme ne produit aucun hub** : `uniforme` détecte **0 hub** et son coût
   « hub + queue » est **480,0** contre 479,9 pour les écarts — le code ne s'invente pas un
   préfixe.
3. **Permutation** : Huffman est invariant (0 bit) ; le code par écarts change (0,16 %) — la
   preuve que l'ordre ne peut pas nourrir un Huffman d'adresses.
4. **Kraft** : le vérificateur refuse un code de Σ2^−l = 1,5 ; toutes les constructions
   mesurent 1,0000 ; l'aller-retour rend les 4 000 symboles.
5. **Même densité, mêmes fenêtres, mêmes graines** : les cinq variantes ont 102 non-nuls par
   liste et voient les mêmes 800 fenêtres — la comparaison est appariée.
6. **`taille` choisit le meilleur support possible** (top-k par magnitude après 400 pas de
   dense) : il perd quand même 0,0274 bpb — le contrôle du « on a tout essayé ».
7. **Le code par écarts est au plancher** (479,9 / 474,4 = 1,012) : le modèle de coût du banc
   reproduit A5, donc il n'est pas complaisant envers le préfixe.

## 7. Ce qui pourrait le rendre faux

- **L'échelle** : 575 540 paramètres, 800 pas, `bpb` 3,65 — le modèle est loin d'être mûr
  (un 34 M du palier 1 est à ~2,4). Les écarts de qualité (0,007 à 0,027 bpb) sont petits et
  mesurés à **3 graines** ; la domination de `hubs_zipf` sur `uniforme` (3,2 σ) doit être
  repassée à 3 densités et `W = 2 048` (la campagne de nuit, `tools/nuit-listes.sh`).
- **Les hubs sont tirés au hasard**, pas appris : un modèle réel pourrait préférer d'autres
  canaux partagés. C'est un point **en faveur** de la conclusion (la structure imposée est
  gratuite) mais il ne dit pas quelle structure est la meilleure.
- **Le gain dépend de h et de W** : −38 % ici (51 hubs, W = 1 024), −49 % sur la source
  synthétique à 128 hubs et W = 2 048. Ce n'est pas une constante, c'est une courbe — la
  fiche donne le mécanisme (le préfixe sort h adresses de l'alphabet), pas un chiffre unique.
- **Le coût des valeurs n'est pas mesuré** : seule l'adresse l'est. Le total en b/poids
  suppose 1 bit par non-nul (signe) et ignore les échelles ; à densité égale elles s'annulent
  entre variantes, mais un vrai format doit les compter.
- **Le code de queue est un Huffman sur les écarts**, pas un code arithmétique : A5 mesurait
  le plancher à 0,3 % ; ici on est à 1,2 %, donc il reste ~1 % de marge, et un code adaptatif
  (contexte par bloc) pourrait en reprendre une partie.
- **Un seul corpus, une seule densité, une seule taille**. La conclusion « la structure
  imposée domine » est solide sur le codec (théorème + mesures exactes) et **préliminaire**
  sur la qualité (petit modèle, peu de pas).

## 8. Verdict

**L'adressage Huffman, au sens d'un code statique sur les adresses absolues, est le mauvais
mécanisme** : il ne voit que la marginale, il est invariant par permutation — donc l'ordre
sémantique, la localité et les blocs lui échappent par construction — et il coûte ×1,5 à ×2,3
le code d'ensemble, jusqu'à ×3,3 le code à deux niveaux. À 10 % de densité, il coûte
**0,985 b/poids**, c'est-à-dire **le bitmap**.

**Le mécanisme qui gagne est le préfixe partagé, imposé à l'init** : il divise le coût du
support par **1,62** (`hubs`) à **1,83** (`hubs_zipf`), il est **gratuit en qualité** (au
contraire du prune → réentraînement, qui coûte 2,5× plus de bpb), et il se code en deux
niveaux (préfixe connu + `bitmap` de queue) : pas d'arbre à parcourir au décodage. Le Huffman y garde un rôle : c'est un bon code de **queue**,
pas un code d'adresse.

C'est la première vérification chiffrée de la prescription de [`deux-entropies.md`](../docs/theorie/deux-entropies.md)
au niveau des listes : **la structure ne se découvre pas (480 bits au hasard comme au top-k),
elle s'impose (294 à 250 bits) — et elle ne coûte rien.**

## 9. Prochaine action

1. **La campagne de nuit** (`tools/nuit-listes.sh`) : `W = 2 048`, 3 densités (5/10/25 %),
   3 graines, 2 500 pas, GPU — elle fixe la courbe `bits ↔ bpb` et tranche la domination de
   `hubs_zipf` à 3 densités. C'est elle qui donnera le chiffre de la fiche définitive
   (`reports/listes-huffman.json`).
2. **Porter le code dans le moteur** : un `quant: "liste-h"` dans DRVM (préfixe + queue +
   signes), avec un décodeur dans `drvm_infere.py` et la parité de logits contre le DRVM f32.
   C'est là que le format devient réel — et que la porte `porte-codec-listes` vérifie les deux
   côtés (codec et lecteur).
3. **La densité est le vrai levier** : à 10 %, le FFN listé coûte 0,34–0,39 b/poids contre 2
   au ternaire dense ; il reste à mesurer **jusqu'où la qualité tient** (25 % ? 15 % ?) sur un
   modèle plus grand — c'est la question de N, pas de A.
