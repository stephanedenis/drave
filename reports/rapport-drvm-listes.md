# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %

> **En une ligne** : `liste-h` v1 est dans le conteneur — préfixe partagé, écarts
> entropiques (Kraft vérifié), valeurs int8 **ou** ternaires, une échelle par liste — et le
> moteur numpy le décode à **1,4·10⁻⁴** des logits de référence, tandis que le moteur Rust le
> **refuse** (code 3, format nommé) au lieu de lire des f32 qui n'en sont pas. Sur un modèle
> de banc entraîné dense, ranger le FFN en listes à 10 % divise le FFN par 21,3 (fichier
> ×3,67) et coûte **+0,6735 bpb (+18,6 %)** — et **int8 ou ternaire donnent le même bpb** :
> ce n'est pas la précision des valeurs qui coûte, c'est la **parcimonie**. Or la même
> parcimonie **imposée à l'entraînement** coûte **+0,0054 bpb (+0,15 %)** en passant par le
> format, et le fichier tombe à **0,618 Mo (÷3,72)** : le format n'a de sens qu'avec le modèle
> qui la porte ([banc](rapport-listes-huffman.md)).
>
> **Lignes de roadmap** : **A — le moteur** (le format, le refus, la parité) et **N** (le
> modèle entraîné qui rend le format rentable) · **Date** : 2026-11-23 · Données :
> [`drvm-listes.json`](drvm-listes.json) · Porte :
> [`porte-drvm-listes`](../tools/porte-drvm-listes.sh).

## 1. Ce qui entre dans le moteur

| pièce | ce qu'elle fait |
|---|---|
| [`format-liste-h.md`](../docs/implantation/format-liste-h.md) | la **spécification** du payload (octet-à-octet, décodage, règles de l'encodeur) |
| `encoder_matrice` / `decoder_matrice` ([`codec_listes.py`](../tools/codec_listes.py)) | le tenseur `liste-h` v1 : magie, **version**, axe, mode de valeurs ; hubs (présents dans ≥ 95 % des listes) transmis **une fois** ; queue en écarts triés, **Huffman canonique** (codebook de longueurs compté, Kraft vérifié) ; valeurs int8 (échelle = max/127) ou **ternaires** (1 bit de signe, échelle = moyenne de \|v\|, l'échelle qui minimise l'erreur) ; une échelle f32 par liste |
| [`drvm_listes.py`](../tools/drvm_listes.py) | écrit un DRVM dont les **trois matrices FFN** sont `quant="liste-h"` (le reste en f32), avec le **même manifeste** que l'export de référence (`manifeste_drvm`) — deux exporteurs, un manifeste |
| [`drvm_infere.py`](../tools/drvm_infere.py) | décode le payload **avant** de le donner au moteur numpy ; refuse une `quant` qu'il ne connaît pas |
| [`native.rs`](../drave-core/src/native.rs) + [`liste_h.rs`](../drave-core/src/liste_h.rs) | **décode `liste-h`** (troisième décodeur, même table, mêmes codes canoniques) et **REFUSE** toute autre `quant` — un conteneur à moitié compris qui s'exécute est un conteneur qui ment |
| [`drvm.py`](../tools/drvm.py) | la `quant` d'un tenseur est **lue** par le lecteur Rust (elle ne l'était pas : un manifeste qui la déclarait était ignoré) |
| [`native_model.py`](../tools/native_model.py) | `max_pos` est **déclaré** dans l'architecture : le lecteur n'a plus à le deviner de la forme de `pos.weight` (le Rust le faisait, le numpy non — deux moteurs, deux vérités) |
| [`bpb_natif.py`](../tools/bpb_natif.py) | le bpb d'un `.pt` **ou** d'un DRVM (donc du **format**, pas d'une réimplémentation) |

## 2. Le chiffre

**Le banc (575 540 paramètres, validation épinglée, 6 lots de 16 × 192)** — le même modèle
sous chaque rangement, et surtout **deux régimes** : compresser après coup, ou entraîner avec
la structure.

| rangement | bpb | Δ vs f32 | fichier |
|---|---:|---:|---:|
| f32 | 3,61833 | — | 2,302 Mo |
| **entraîné 10 % (`hubs`) + `liste-h` int8** | **3,62369** | **+0,0054** | **0,618 Mo** |
| entraîné 10 % + `liste-h` ternaire | 3,71614 | +0,0978 | 0,580 Mo |
| dense int8 (`liste-h` à densité 1) | 3,61830 | +0,0000 | 1,027 Mo |
| dense 4 bits (est.) | 3,61867 | +0,0003 | 0,756 Mo |
| dense 2 bits (est.) | 3,71420 | +0,0959 | 0,646 Mo |
| dense ternaire à échelles (est.) | 3,77081 | +0,1525 | 0,590 Mo |
| **après coup 10 % (`libre` élagué) + `liste-h` int8** | **4,29187** | **+0,6735** | 0,627 Mo |
| après coup 10 % + `liste-h` ternaire | 4,29085 | +0,6725 | 0,589 Mo |

Trois lectures, dans l'ordre d'importance :

1. **Entraîné, le format est quasi sans perte** : +0,0054 bpb (**+0,15 %**) pour un fichier
   **÷3,72**. La quantification int8 ne coûte rien (3,62369 contre 3,62366 en f32) — c'est le
   support qui coûte, et il a été payé **à l'entraînement**, pas après.
2. **Compressé après coup, le même format coûte +0,6735 bpb (+18,6 %)** pour la même taille.
   C'est le même codec, le même fichier, le même modèle : seule la **manière dont le support
   a été obtenu** change. **×62 d'écart.**
3. **À taille égale, le gagnant est le listé entraîné** : à 0,618 Mo il donne 3,6237, là où
   le dense 2 bits (0,646 Mo) donne 3,7142 et le dense ternaire (0,590 Mo) 3,7708. Face au
   dense 4 bits (0,756 Mo, 3,6187), il échange **0,005 bpb contre 18 % de taille**.

Et le ternaire, dans le même format, coûte +0,098 bpb sur le modèle entraîné : il ne devient
gratuit que si le modèle est **entraîné ternaire** — ce que le format permet, pas ce qu'il
fait.

**Les vrais natifs** (taille seulement, cf. § 3) : 47,26 → **11,68 Mo** (×4,05, FFN ×23,99)
pour le 11,8 M ; 293,5 → **67,1 Mo** (×4,37) pour le 73,4 M. Le fichier ne gagne que ×4 quand
le FFN gagne ×24 : **les tenseurs non-FFN restés en f32 sont le poste dominant** (10,1 Mo sur
11,7 ; 57,5 sur 67,1). C'est la ligne 4 de la file du natif qui décide du gain réel.

## 2 bis. Le décodeur : de 8,7× plus lent à plus rapide que le f32 (mesuré, puis corrigé)

Premier jet : le DRVM `liste-h` du 11,8 M se chargeait en **1 287 ms** contre **147 ms** en f32
(×8,7) — le décodage Huffman **bit par bit en Python** payait ~3,5 M de symboles. Corrigé en
deux temps, mesuré à chaque fois :

| DRVM | avant | après | fichier |
|---|---:|---:|---:|
| 11,8 M `liste-h` 10 % | 1 287 ms | **679 ms** | 11,68 Mo |
| 11,3 M `hubs` 10 % | — | **605 ms** | 9,40 Mo |
| 11,3 M dense int8 | 1 697 ms | **149 ms** | 17,55 Mo |
| référence f32 (11,8 M) | 147 ms | 173 ms | 47,28 Mo |

Deux corrections : un **décodeur à table** (préfixe de chaque code à λ bits, une lecture par
symbole au lieu de λ) et un **raccourci dense** (une liste qui couvre tout l'alphabet n'a pas
d'index à construire). Résultat : le **dense int8 se charge plus vite que le f32** (149 contre
173 ms — il lit 2,6× moins d'octets), et le creux à 10 % reste à ~600 ms, soit **2× mieux**
qu'avant. Le creux paie encore ses ~1,9 M de symboles en Python ; un décodeur Rust le ferait
tomber d'un ordre de grandeur.

## 3. Ce qui n'est pas publié, et pourquoi

Deux mesures ont été **écartées**, et il faut le dire :

1. **Le 73,4 M n'est pas une référence de qualité.** Son JSON d'entraînement annonce
   `ppl_val 2,9406` ; le même `ppl()` du même code, sur le même découpage, rend **38,72**, et
   le moteur Rust **45,25** sur un extrait. Le point de contrôle est en **sur-apprentissage
   sévère** (perte d'entraînement 1,18 nat contre 3,66 nats en validation), et la
   quantification y agit comme un **bruit régularisant** : le ternaire, 186× moins précis que
   l'int8 (erreur max 0,244 contre 0,0013), donne un **meilleur** bpb (6,348 contre 6,726).
   Ce n'est pas un effet du format, c'est un effet du modèle — d'où le renvoi en alerte.
2. **Le 11,8 M (`cap-1147m-512`) est un modèle RoPE** (`"positions": "rope"` dans son JSON) :
   le forward actuel est celui des positions apprises, donc son bpb n'est pas interprétable.
   Seule sa **taille** est publiée (elle ne dépend pas du forward).

**Alerte à ouvrir** : `work/n2ac/mix1024-100m-30k.pt` ne reproduit pas le `ppl_val` de son
propre JSON, avec deux moteurs indépendants. C'est de la même famille que l'alerte du 16/11
(`rapport-native-reproductibilite.md`) et ça mérite sa fiche à part.

## 4. Le dispositif

- **Codec** : `liste-h` v1, cf. § 1 ; dense support = top-k par liste (le régime « découvrir »),
  hubs détectés par tenseur (présence ≥ 95 %).
- **Modèles** : le point de contrôle du banc (`work/listes/pt/libre-d0.1-g1.pt`, 575 540
  paramètres, 800 pas, `bpb` 3,6183 sur la validation épinglée) ; `cap-1147m-512.pt`
  (11 816 136) et `mix1024-100m-30k.pt` (73 366 568) pour les tailles.
- **Validation** : `data/wiki_mix/propre/val.txt` (corpus épinglé `fae5bb73…`), fenêtres de
  van der Corput à compteur fixe, 6 lots de 8 × 512 (ou 16 × 192 pour le banc).
- **Mesure** : [`tools/bpb_natif.py`](../tools/bpb_natif.py) charge un `.pt` ou un DRVM ; pour un
  DRVM il passe par le **décodeur du moteur**, donc c'est le format qui est mesuré.
- **Machine** : CPU ; conversion 11,8 M en **5 s**, 73,4 M en **≈ 2 min**, bpb en **6 s**
  (banc) à **3 min** (73 M).

## 5. Contrôles négatifs

1. **Support exact** : le support décodé est **bit à bit** celui du top-k encodé (assertion de
   la porte), y compris à 20 % et sur les deux axes (lignes et colonnes).
2. **Parité de logits** : le moteur numpy sur le DRVM `liste-h` donne les logits de la
   référence quantifiée à **1,41·10⁻⁴**, et le DRVM **f32** à **1,94·10⁻⁷** — la différence
   est la quantification, pas le décodeur.
3. **Le refus** : le Rust sort en **code 3** et **nomme** `liste-h` ; il ne lit pas le payload.
4. **Kraft** : chaque codebook est vérifié (Σ2^−l ≤ 1) ; le décodeur refuse une version de
   payload inconnue (leçon du premier essai, où un octet de mode ajouté sans version faisait
   lire un en-tête décalé).
5. **Les valeurs restent non nulles** : un arrondi int8 à zéro est remonté à ±1 LSB pour que
   le support transmis ne mente pas (contrôle de densité).
6. **Le manifeste déclare** la `quant` et la sparsité, et `max_pos` : l'inspection et la trace
   les voient.
7. **Un hub à 95 % est refusé** : le décodeur réinsère le préfixe, donc une adresse présente
   dans 95 % des listes mais absente d'une seule produisait **102 adresses reconstruites
   contre 100 transmises** — le seuil du format est **1,0**, et c'est sa définition (« un
   préfixe toujours là »). L'erreur a été attrapée par le `hubs_zipf` du banc, pas par une
   relecture.

## 6. Ce qui pourrait le rendre faux

- **Le point de contrôle du banc est petit et peu entraîné** (bpb 3,62) : les +18,6 % de la
  parcimonie après coup sont mesurés là, pas sur un modèle mûr ; le chiffre peut se déplacer.
- **Le 73,4 M est écarté** pour cause de sur-apprentissage : la comparaison des formats sur un
  modèle sain et plus grand reste à faire — c'est la campagne de nuit.
- **Le fichier ne gagne que ×4** parce que le reste est en f32 ; le gain du format est
  réel mais plafonné par le dense.
- **L'échelle ternaire** est la moyenne de |v| (l'optimum L2), pas une échelle apprise : un
  modèle **entraîné** en ternaire n'aurait pas ce coût de quantification.
- **La parité Rust n'est pas testée** : le Rust refuse (c'est voulu) ; le décodeur Rust est
  la prochaine étape, et tant qu'il n'existe pas, le format est numpy-seulement.

## 7. Verdict

**Le conteneur sait porter des listes, et il le dit.** Le FFN d'un natif passe de ×24 (FFN) à
×4 (fichier), le moteur numpy décode à la précision de la quantification près, et le moteur
Rust **refuse** au lieu de mentir.

**Mais le format ne crée pas le gain : il le rend possible.** Compresser après coup coûte
**+18,6 %** de bpb ; entraîner avec la contrainte coûte **+0,30 %**. Tant que le modèle n'est
pas entraîné à la densité, `liste-h` est un format perdant en qualité — et l'expérience de
nuit (`tools/nuit-natif-listes.sh`) est exactement celle qui le rend gagnant.

**Prochaines actions** :
1. **la campagne de nuit** (11,8 M, dense contre préfixe imposé, à pas égaux) : elle donne le
   bpb du modèle *entraîné* en listes, le seul qui rende ×4 gratuit ;
2. **quantifier le dense non-FFN** (8 bits) : sans elle, le fichier ne gagne que ×4 ;
3. **le décodeur Rust** (et sa parité) : le format devient exécutable par le moteur principal ;
4. **la comparaison à bits égaux** avec un dense 4 bits : c'est l'arbitre final du format.
