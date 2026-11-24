# Le payload `liste-h` (v1) — spécification

> **Ce que ce document est.** La **spécification** du payload `liste-h` : le format qui range un
> tenseur en **listes d'adresses** (préfixe partagé + queue entropique) et en **valeurs quantifiées**.
> Il vit dans un [DRVM](../theorie/glossaire/entrees/drvm.md) (champ `quant` du tenseur).
> **Chargement :** T1 — lire ce résumé et la section utile. Code de référence :
> [`tools/codec_listes.py`](../../tools/codec_listes.py) (`encoder_matrice` / `decoder_matrice`).
> Chiffres et choix : [`reports/rapport-drvm-listes.md`](../../reports/rapport-drvm-listes.md).

Le payload porte, dans cet ordre : un **préfixe partagé** (les *hubs*, adresses présentes dans
**toutes** les listes), la **queue** de chaque liste en écarts triés codés par Huffman canonique, et
les **valeurs** en int8, int4 ou ternaire avec une échelle f32 par liste.

## 1. Le tenseur dans le manifeste

| champ | valeur |
|---|---|
| `name` | le nom du tenseur (identique à l'export f32) |
| `dtype` | `"i8"` (le payload n'est pas des f32) |
| `shape` | la forme **logique** du tenseur (le décodeur la vérifie) |
| `quant` | `"liste-h"` |
| `sparsity` | la fraction de zéros (informatif) |
| `nbytes` | la taille du payload (voir § 2) |

**Règle des moteurs** : un consommateur qui ne décode pas `liste-h` doit **refuser** le tenseur,
jamais le lire comme des f32. Le moteur Rust le fait (`Native::open`, code 3, message nommé) ; le
moteur numpy le décode (`tools/drvm_infere.py`).

## 2. L'octet-à-octet (little-endian)

`L` = nombre de listes, `N` = largeur de l'alphabet (la dimension sur laquelle on liste),
`h` = nombre de hubs, `M` = nombre de listes (répété, = `L`), `k` = taille du codebook.

| offset | type | contenu |
|---:|---|---|
| 0 | `4s` | magie `LH0\0` |
| 4 | `u8` | **version** = 1 (un décodeur refuse une autre version) |
| 5 | `u8` | **axe** : 0 = listes par **ligne** (afférentes), 1 = par **colonne** (efférentes) |
| 6 | `u8` | **mode de valeurs** : 0 = int8, 1 = ternaire, 2 = int4 |
| 7 | `u32` | `L` (nombre de listes) |
| 11 | `u32` | `N` (largeur) |
| 15 | `u32` | `h` |
| 19 | `h × u32` | les hubs, **triés**, valeurs absolues dans `[0, N)` |
| 19+4h | `u32` | `M` (= `L`) |
| 23+4h | `M × u32` | le nombre d'adresses de **queue** par liste |
| … | `u32` | `k` (taille du codebook ; `h + Σqueues = 0` ⇒ `k = 0`) |
| … | `k × u8` | les **longueurs** du code Huffman, symbole par symbole (0 = symbole absent) |
| … | `u32` | `nbits` (le nombre de bits utiles du flux — informatif) |
| … | `u32` | `nflux` (le nombre d'octets du flux) |
| … | `nflux` octets | le **flux Huffman** des écarts, listes concaténées dans l'ordre |
| … | `u32` | `nnz` (nombre total de valeurs = hubs × L + Σqueues) |
| … | selon le mode | les **valeurs** : `nnz` octets (int8), `⌈nnz/8⌉` octets (ternaire, 1 = +), `⌈nnz/2⌉` octets (int4, 4 bits + décalage 7) |
| … | `L × f32` | une **échelle** par liste |

**L'ordre des valeurs** est celui des listes, et dans chaque liste celui des **adresses croissantes**
de la liste complète (`hubs ∪ queue`, triée).

## 3. Décoder — cinq étapes

1. lire l'en-tête ; refuser une version inconnue ;
2. reconstruire l'alphabet de queue : `reste = [0..N) \ hubs` (trié) ;
3. décoder les `Σqueues` écarts du flux, les cumuler (`r = cumsum(gaps) − 1`), et lire
   `queue = reste[r]` par liste ;
4. liste complète = `tri(hubs ∪ queue)` — ou **toute la rangée** si `h + queue = N` (cas dense,
   raccourci obligatoire : c'est ce qui rend le dense int8 plus rapide que le f32) ;
5. `valeur = q × échelle`, avec `q` selon le mode : int8 signé, `±1` (ternaire), ou `nibble − 7`
   (int4). Écrire dans la matrice selon l'axe.

## 4. Les règles de l'encodeur (elles font partie du contrat)

- **Les hubs sont présents dans TOUTES les listes** (seuil 1,0, pas 0,95). À 95 %, une adresse
  absente d'une liste est réinsérée par le décodeur : mesuré, 102 adresses reconstruites contre
  100 transmises. Un préfixe n'est gratuit que s'il est toujours là.
- **Le codebook** est canonique : les longueurs suffisent, les codes se reconstruisent
  (`codes_canoniques`), et Kraft doit tenir (`Σ2^−l ≤ 1`, vérifié à la construction).
- **Une adresse de la liste est non nulle** : un arrondi à zéro est remonté à ±1 LSB (sinon le
  support transmis mentirait et la densité mesurée serait fausse).
- **L'échelle** : `max|v| / 127` (int8), `max|v| / 7` (int4), `moyenne de |v|` (ternaire — c'est
  l'α qui minimise `‖v − α·signe(v)‖²`, pas le max).
- **Le codebook est par tenseur** ; un codebook partagé par axe serait plus petit sur un modèle à
  nombreux tenseurs — piste notée, non mesurée.
- **Le cas dense** (`h = N`) écrit `N` hubs et aucun écart : c'est le mode « dense quantifié »
  (int8, int4) du même payload, utilisé pour les tenseurs non-FFN.

## 5. Ce que le format coûte, et ce qu'il rapporte (mesuré)

| modèle | format | fichier | qualité |
|---|---|---|---:|
| 11,3 M natif, FFN 10 % entraîné | `liste-h` int8 + dense non-FFN 8 bits | **3,61 Mo** (×12,5) | bpb **2,1304** contre 2,1307 (sans perte) |
| 11,3 M natif, dense | int4 + non-FFN 8 bits | 7,12 Mo | bpb 1,8916 |
| 11,3 M natif, dense | int8 + non-FFN 8 bits | 11,77 Mo | bpb 1,8704 |

**Vitesse de chargement** (moteur numpy, décodeur à table) : dense int8 **149 ms** contre 173 ms
pour le f32 (2,6× moins d'octets) ; creux 10 % 605 ms (le Huffman de la queue reste en Python).

## 6. Ce que ce format n'est pas

- **Pas un codec de valeurs** : les valeurs sont des entiers scalaires à une échelle par liste ; un
  codec de magnitude (Huffman sur les valeurs) serait un autre mode.
- **Pas un format d'exécution creuse** : le décodeur reconstruit une matrice f32 dense ; un noyau
  qui consomme les listes directement (GEMV creux) est une autre pièce, non écrite.
- **Pas encore lisible par le moteur Rust** : il **refuse** (c'est le contrat), le décodeur Rust
  est la prochaine étape.
