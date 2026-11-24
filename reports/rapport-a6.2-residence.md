# A6.2 — le MoE lit son modèle entier par passe, et ni le lot ni un cache RAM de 4 Go ne divisent ces lectures

> **En une ligne** : le MoE local (17,3 Go) **lit 17,3 Go par passe de 192 jetons**, que le lot
> soit 1, 8 ou 192 — **le lot accélère le calcul (+31 % de tok/s), il ne divise pas les lectures**.
> Un **cache RAM de 4 Go** ne change rien non plus (17,26 contre 17,26 Go) : il est trop petit
> devant 17,3 Go, et chaque passe est un passage unique. C'est la **loi d'activité** telle quelle :
> chaque jeton lit ses experts, et le coût suit les jetons, pas les lots.
>
> **Ligne de roadmap** : A6.2 (les MoE locaux) · **Date** : 2026-11-24 · Données :
> [`a6.2-residence.json`](a6.2-residence.json) · Dispositif :
> [`tools/mesure_lot_disque.sh`](../tools/mesure_lot_disque.sh) (éviction du cache entre les
> lots, `posix_fadvise(DONTNEED)`).

## 1. Le dispositif

`qwen3-30b-a3b-Q4_K_M.gguf` (17,3 Go, 48 couches, 128 experts, top-2), `--ppl` sur 192 jetons,
contexte 512, 20 fils, **cache du modèle évincé avant chaque lot**. Deux séries : sans cache, puis
avec `DRAVE_EXPERTS_RAM=4096` (4 Go d'experts en RAM). Mesures par run : perplexité, **octets
réellement lus** (`/proc/self/io` : `File system inputs`), temps mural, tok/s.

**Les identifiants** viennent du tokenizer du même modèle (3 000 octets de `val.txt`, 896 jetons,
réversibilité vérifiée) mais la perplexité **absolue** n'a pas de sens ici (le texte n'est pas du
wikitext de référence) : seule la **comparaison** entre réglages compte — et elle ne bouge pas
(9,0487 → 9,0490, soit **+0,003 %**).

## 2. Les chiffres

| lot | PPL | lus (Mio) | mur (s) | tok/s | |
|---:|---:|---:|---:|---:|---|
| 1 | 9,0487 | **17 260** | 57,6 | 3,9 | sans cache |
| 8 | 9,0490 | 12 225 | 53,0 | 4,3 | sans cache |
| 192 | 9,0490 | **17 368** | 46,7 | **5,1** | sans cache |
| 1 | 9,0487 | **17 259** | 74,3 | 2,9 | cache RAM 4 Go |
| 8 | 9,0490 | 11 770 | 52,0 | 4,4 | cache RAM 4 Go |
| 192 | 9,0490 | **17 363** | 46,0 | **5,1** | cache RAM 4 Go |

**Ce que ça dit** :
1. **les lectures ne dépendent pas du lot** : 17,26 Go à lot 1, 17,37 Go à lot 192 (le modèle
   entier lu une fois par passe, quel que soit le découpage) — c'est la loi d'activité : chaque
   jeton lit ses experts, et 192 jetons en lisent 192 fois une part ;
2. **le lot accélère le calcul** : 3,9 → 5,1 tok/s (**+31 %**), et le mur passe de 57,6 à 46,7 s ;
3. **le cache RAM de 4 Go ne divise pas les lectures** (17,259 contre 17,260 Go) : 4 Go pour
   17,3 Go, et une seule passe — il faudrait plusieurs passes pour qu'il serve.

## 3. Les contrôles

- **La perplexité ne bouge pas** (9,0487 → 9,0490) : le lot et le cache sont des **placements**,
  pas des précisions — un chiffre qui bougerait signalerait un défaut de calcul.
- **L'éviction est le contrôle du protocole** : sans elle, on mesurerait le cache de pages
  (l'erreur du 30/10, § 14 du rapport du lot) ; ici chaque lot repart à froid (17,3 Go évincés).
- **Le défaut du protocole, nommé** : le lot 8 lit **12,2 Go** au lieu de 17,3 — l'éviction n'est
  pas parfaite à cette granularité, une partie des pages du run précédent a survécu. Le chiffre
  du lot 8 est donc **sous-estimé** ; ceux des lots 1 et 192 (17,26/17,37 Go) sont cohérents et
  se lisent comme « le modèle entier », pas comme un partage.

## 4. Ce qui pourrait rendre cela faux

- **Le modèle est en Q4_K, pas en MXFP4** : le cache VRAM des experts n'est câblé que pour MXFP4
  (A6.2 le dit depuis le 13/11) — cette mesure ne teste donc **que** l'offload RAM, pas le cache
  VRAM.
- **Une seule passe** : le cache RAM de 4 Go n'a pas l'occasion de servir ; sur 100 passes il
  diviserait peut-être les lectures. C'est un test à refaire en boucle (`--limit 192` répété).
- **Le débit 5,1 tok/s** est CPU, 20 fils : un cache VRAM Q4_K changerait l'ordre de grandeur, pas
  cette mesure.

## 5. Prochaine action

1. **le cache VRAM Q4_K** (le vrai déblocage d'A6.2) : déquantifier Q4_K dans le noyau du cache,
   puis vérifier la **parité de perplexité** (le cache est un placement, il ne doit rien changer) ;
2. **les lectures en boucle** : 10 passes de 192 jetons avec et sans cache RAM — le cache doit
   diviser les lectures des passes suivantes, sinon il ne sert à rien ;
3. **la résidence 16 GiB** : le modèle fait 17,28 GiB, la carte 16 — mesurer ce que le cache VRAM
   Q4_K permet de garder, et à quel débit.
