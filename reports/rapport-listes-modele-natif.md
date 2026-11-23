# Listes — sur les vrais modèles natifs, le prix ne dépend que de la densité (0,571 b/poids à 10 %)

> **En une ligne** : sur les deux `drave-n0` réellement entraînés — **11 816 136** paramètres
> (W = 2 304) et **73 366 568** paramètres (W = 5 120) — le FFN rangé en listes coûte
> **0,571 b/poids à 10 %**, **0,927 à 20 %** et **1,399 à 40 %** (support + signes), soit
> **×3,5 / ×2,16 / ×1,43** le ternaire dense à 2 b/poids. Les deux modèles donnent **le même
> chiffre au millième** : le coût ne dépend que de la densité, pas de la largeur ni de la
> taille. Et les deux modèles contiennent **0 hub** — la structure qui ferait baisser ce prix
> n'est pas là, il faut l'imposer (le banc : **−38 à −46 %**).
>
> **Lignes de roadmap** : **A5** (la représentation) et **A — le format** (le FFN mérite une
> liste) · **Date** : 2026-11-23 · Données : [`listes-modele-73m.json`](listes-modele-73m.json).
> Outil : [`tools/listes_modele.py`](../tools/listes_modele.py).

## 1. La question

Le banc ([`rapport-listes-huffman.md`](rapport-listes-huffman.md)) a mesuré la structure
imposée sur un modèle de 575 k. Avant de porter un format `liste-h` dans DRVM, il faut
savoir **ce qu'un vrai natif coûterait** — c'est-à-dire si le FFN d'un modèle déjà entraîné
gagne à être rangé en listes, et de combien.

## 2. Le chiffre

Les 18 matrices FFN (6 blocs × `gate`, `up`, `down`) sont découpées en **top-k par liste**,
puis codées avec le codec de la fiche précédente (écarts entropiques, codebook partagé par
axe, en-tête compté). Le coût **total** ajoute 1 bit de signe par non-nul (valeur ternaire ;
les échelles par ligne, 32 bits/liste, valent +0,014 b/poids à 10 % et ne changent pas
l'ordre).

| densité | 11,8 M (W = 2 304) | 73,4 M (W = 5 120) | × le ternaire dense (2 b/poids) |
|---|---:|---:|---:|
| **10 %** | **0,571** | **0,571** | **×3,50** |
| **20 %** | 0,927 | 0,927 | ×2,16 |
| **40 %** | 1,399 | 1,399 | ×1,43 |

Détail du 11,8 M à 10 % : support **1 085,6 bits/liste** (plancher binomial 1 074,1, soit
**+1,1 %**), Huffman absolu **2 557,5** (**×2,36**, encore dominé), signes 0,93 Mbit,
support 4,38 Mbit.

**Le coût est une fonction de la densité seule.** 4 032 listes de 2 304 et 11 520 listes de
5 120 donnent 0,571 au même millième : la théorie le prédisait (`log₂ C(N,k)/N → H(d)`), la
mesure le confirme sur deux modèles qui n'ont ni la même largeur, ni la même taille, ni le
même corpus.

**Et aucun hub.** `hub_entropie` est identique à `ecarts_entropie` sur les deux modèles, à
toutes les densités : comme A5 l'avait trouvé, le support découvert est au hasard. Le prix
mesuré ici est donc le **plancher du régime « découvrir »** — celui qu'un modèle imposé peut
battre de 38 à 46 % (banc).

## 2 bis. Le rodage à l'échelle (100 pas, config 11,8 M)

Le script de nuit a été **rodé** sur la config exacte du 11,8 M (3 bras, 100 pas, GPU) :
le support imposé y reproduit le banc — **656,1 bits/liste avec le préfixe contre 1 082,4
sans, soit −39,4 %** (plancher-hubs 645,6, à +1,6 %), Huffman absolu à **2 291,7** (×3,5).
Le bpb à 100 pas donne déjà l'ordre du banc : `hubs` **3,7490** contre `uniforme` **3,7634**
et `libre` **3,7073**. Coût mesuré : **17 s / 100 pas**, soit ≈ **8,5 min** pour 3 000 pas —
la campagne de nuit tient en **≈ 51 min** à six courses.

Ce que ce rodage n'est pas : une mesure de qualité (100 pas ne convergent pas). C'est une
validation de dispositif — et une reproduction du **−39 %** sur un modèle 20× plus gros.

## 3. Ce que ça fait au fichier

| modèle | FFN | f32 | listes 10 % + ternaire | autres tenseurs f32 | total |
|---|---:|---:|---:|---:|---:|
| 11,8 M | 9,29 M | 47,3 Mo | 0,66 Mo | 10,11 Mo | **10,8 Mo (×4,4)** |
| 73,4 M | 58,98 M | 293,5 Mo | 4,21 Mo | 57,53 Mo | **61,7 Mo (×4,8)** |

Le gain sur le FFN est de **×56** (10 % de listes, valeurs ternaires), mais le fichier ne
gagne que ×4,4 à ×4,8 : **le reste du modèle est en f32 et devient le poste dominant**
(embeddings, têtes, attention, LayerNorm). À 8 bits pour les autres tenseurs, le 11,8 M
tomberait à **3,2 Mo (×15)** et le 73,4 M à **18,6 Mo (×16)**.

C'est une conclusion d'ingénierie, pas une note de bas de page : **le format des listes ne
suffit pas, il faut aussi quantifier le dense** — sinon on optimise 20 % du fichier.

## 4. Le dispositif

- **Modèles** : `work/n2ac/cap-1147m-512.pt` (11 816 136 paramètres, `d_model` 224, 6 blocs,
  8 experts × 288, W = 2 304) et `work/n2ac/mix1024-100m-30k.pt` (73 366 568 paramètres,
  `d_model` 640, 6 blocs, 8 experts × 640, W = 5 120) — les deux checkpoints natifs du
  programme N.
- **Découpage** : top-k par liste sur |w| ; `gate`/`up` en listes **efférentes** (une par
  entrée), `down` en **afférentes** (une par sortie) ; 6 blocs × 3 matrices.
- **Codec** : [`tools/codec_listes.py`](../tools/codec_listes.py) — écarts entropiques
  (Huffman canonique, Kraft vérifié), codebook partagé par axe, en-tête compté, hubs
  détectés **par tenseur** (présence ≥ 95 %).
- **Machine** : CPU ; 44 s pour le 11,8 M, ≈ 6 min pour le 73,4 M.

## 4 bis. Le stockage n'est pas la vitesse (mesuré aussi)

Le format de listes gagne **×56 en octets** sur le FFN. Gagne-t-il en **temps** ? Mesuré sur
la forme réelle d'une matrice du 11,8 M (2 304 × 224), 8 fils, médianes de 5 séries :

| densité | jeton seul, dense | jeton seul, CSR | lot 32, dense | lot 32, CSR |
|---|---:|---:|---:|---:|
| 10 % | **22,6 µs** | 44,7 µs (**×0,51**) | **137 µs** | 450 µs (**×0,30**) |
| 20 % | 19,2 µs | 88,2 µs (×0,22) | 144 µs | 894 µs (×0,16) |
| 40 % | 19,4 µs | 191,6 µs (×0,10) | 140 µs | 1 699 µs (×0,08) |

Deux implémentations indépendantes donnent le même verdict (scipy 0,51 ; `torch.sparse_csr`
0,49 à 10 %). Le dense est **borné par la bande passante** (2,06 Mo en 22,6 µs = **91 Go/s**) ;
le CSR générique, lui, boucle en C et perd sur les deux tableaux.

La borne informationnelle dit pourtant qu'un noyau **dédié** gagnerait : à 10 %, il lirait
620 Ko de valeurs+indices, soit ≈ 7 µs, **×3** le dense. C'est donc un **problème de noyau**,
pas d'information : le format ne promet la vitesse que si quelqu'un écrit le noyau
(blocs 2:4, tuilage, ou GPU). **Tant qu'on ne l'écrit pas, les listes sont un gain d'octets,
pas de temps** — et « le coût proportionnel à l'activité » reste une hypothèse de moteur, pas
un acquis.


## 5. Contrôles négatifs

1. **Deux modèles, un chiffre** : 0,571 sur W = 2 304 et sur W = 5 120 — un artefact de
   largeur ou de taille serait visible ; il ne l'est pas.
2. **Le code d'ensemble est au plancher** (1 085,6 contre 1 074,1, +1,1 %) : le modèle de
   coût n'est pas complaisant ; A5 reproduit.
3. **Huffman absolu dominé** (×2,36) : le résultat de la fiche précédente tient sur un vrai
   modèle, pas seulement sur le banc.
4. **Zéro hub détecté** sur les deux modèles : le codec ne s'invente pas de structure ; le
   « gain de préfixe » qu'on annoncera viendra d'une structure **imposée**, pas d'un artefact
   de détection.
5. **Les signes sont comptés** (1 b/non-nul) et les échelles aussi dans la marge : le total
   n'est pas un support nu.

## 6. Ce qui pourrait le rendre faux

- **La qualité du top-k n'est pas mesurée** : ces listes sont extraites *après* entraînement,
  sans réentraînement à support fixe — c'est le régime « découvrir », dont le banc montre
  qu'il coûte **+0,0274 bpb** à 10 % (le pire des cinq). Le prix de 0,571 est donc un
  **plancher de représentation**, pas une recette de compression validée en PPL.
- **Les valeurs sont supposées ternaires** (signe + échelle par ligne). À 4 bits de magnitude
  par non-nul, le total à 10 % passe à ≈ 0,97 b/poids et le gain tombe à ×2,05 — l'ordre
  reste, l'ampleur change. La PPL tranchera.
- **Le choix du top-k par |w|** est le plus naïf des choix de support ; un support appris
  (ou imposé) peut faire mieux en qualité, pas en bits (le coût est le même à densité égale).
- **Le corpus et la recette** du checkpoint ne sont pas rappelés ici : ce sont ceux du
  programme N (`docs/pilotage/natif-plan.md`), pas une campagne fraîche.

## 7. Verdict

Sur les vrais natifs, **un FFN en listes coûte 0,571 b/poids à 10 % — trois fois et demie
moins que le ternaire dense — et ce prix ne dépend que de la densité**. Mais les modèles
entraînés n'ont **aucune structure d'adresses** : le gain du préfixe partagé (**−38 à −46 %**)
exige un modèle **entraîné avec la contrainte**, pas un modèle compressé après coup. Et le
fichier ne gagne que ×4,4 tant que le reste est en f32.

**Quatre choses à faire, dans cet ordre** :
1. **entraîner le 11,8 M avec le préfixe imposé** (10 %) et mesurer le bpb contre le même
   modèle dense à pas égaux — c'est la campagne de nuit ;
2. **quantifier le dense non-FFN** (8 bits) : sans ça, le gain des listes se noie ;
3. **`liste-h` dans DRVM** (format + décodeur numpy + refus explicite du moteur Rust), avec
   la parité de logits — c'est là que le mécanisme devient un moteur ;
4. **le noyau creux** : mesurer un GEMV à blocs (2:4) contre BLAS — sans lui, le gain reste
   dans les octets.
