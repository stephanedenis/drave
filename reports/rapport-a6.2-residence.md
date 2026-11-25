# A6.2 — le MoE lit son modèle entier par passe, et ni le lot ni un cache RAM de 4 Go ne divisent ces lectures

> **En une ligne (et une correction)** : le MoE local (17,3 Go) **lit 17,3 Go par passe de 192
> jetons**, que le lot soit 1, 8 ou 192, que la passe fasse 192 ou **1 024 jetons**, et qu'un
> cache RAM fasse **0, 4 ou 16 Go** — puis, en cherchant pourquoi, la réponse : **ces 17,3 Go sont
> le CHARGEMENT du modèle, pas les lectures d'experts**. Le moteur charge ses 48 couches d'un
> bloc au démarrage ; les experts viennent ensuite de la RAM. **La mesure A6.2 qui manque n'est
> donc pas celle du lot : c'est celle d'un chargement en flux** (`--couche`, lecture à la
> demande) — c'est exactement le blocage de la « résidence 16 GiB ».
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
1. **les lectures ne dépendent ni du lot ni de la longueur** : 17,26 Go à lot 1, 17,37 Go à lot
   192, **17,61 Go à 1 024 jetons** (5× plus de jetons, même volume) ;
2. **le lot accélère le calcul** : 3,9 → 5,1 tok/s (**+31 %**) ;
3. **le cache RAM ne change rien** : 17,366 Go à **16 Go** de cache, 17,599 Go à 1 024 jetons
   contre 17,605 sans cache.

**Et la correction, qui est le vrai résultat** : 17,3 Go est **la taille du fichier**. Le moteur
charge ses 48 couches d'un bloc au démarrage (`[modele] 48 couches chargées en 7,5 s`) ; les
lectures mesurées sont **le chargement**, pas les experts par jeton. Trois contrôles le
confirment : le lot (1/8/192) ne change rien, la longueur (192/1 024 jetons) ne change rien, et
**`DRAVE_PRELIRE=0` ne change rien non plus** (17 373 Mio) — ce n'est donc pas la prélecture, c'est
le chargement. **Cette mesure ne peut pas mesurer la loi d'activité** : il faut un chargement en
flux (couche par couche, experts à la demande), qui est précisément ce que la résidence 16 GiB
demande.

## 3. Les contrôles

- **La perplexité ne bouge pas** (9,0487 → 9,0490) : le lot et le cache sont des **placements**,
  pas des précisions — un chiffre qui bougerait signalerait un défaut de calcul.
- **L'éviction est le contrôle du protocole** : sans elle, on mesurerait le cache de pages
  (l'erreur du 30/10, § 14 du rapport du lot) ; ici chaque lot repart à froid (17,3 Go évincés).
- **Le défaut du protocole, nommé** : le lot 8 lit **12,2 Go** au lieu de 17,3 — l'éviction n'est
  pas parfaite à cette granularité, une partie des pages du run précédent a survécu. Le chiffre
  du lot 8 est donc **sous-estimé** ; ceux des lots 1 et 192 (17,26/17,37 Go) sont cohérents et
  se lisent comme « le modèle entier », pas comme un partage.
- **Le contrôle qui a retourné la lecture** : `DRAVE_PRELIRE=0` donne **17 373 Mio**, soit le
  même chiffre. Si c'était la prélecture, elle aurait disparu ; c'est donc le chargement, et la
  conclusion « le lot ne divise pas les lectures d'experts » est **remplacée** par « le moteur ne
  lit pas les experts à la demande sur ce chemin ».

**Le contrôle à chaud** : une **seconde** exécution, sans éviction, relit **31 510 888 blocs =
16,1 Go** — presque autant que la froide (17,3). Ce n'est donc pas le cache de pages qui porte la
mesure : **chaque démarrage relit le modèle**, et c'est bien le **chargement**. Le contrôle
d'une seule couche le confirme par le bas.

**Le contrôle d'une seule couche** (`--couches 0:1`, 192 jetons, cache évincé) : **3 834 192
blocs de 512 o = 1,96 Go** lus pour **1** couche, contre 17,3 Go pour 48. Ce n'est pas 1/48
(0,36 Go) — la lecture d'une couche n'est pas proportionnelle à sa part : le chemin de chargement
lit au-delà. Mais c'est **1/8,8** du modèle, ce qui confirme que les 17,3 Go sont bien du
**chargement**, pas des experts par jeton.

**Le balayage des couches** (`--couches 0:N`, 8 jetons, cache évincé à chaque fois) : les octets
lus sont **linéaires en N** — **257 Mio par couche** et une **base de ~1 480 Mio** (1 734 Mio pour
1 couche, 13 824 Mio pour 48). C'est la signature du **chargement** : le coût suit les couches
chargées, pas les jetons.

| couches | 1 | 2 | 4 | 8 | 16 | 24 | 48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| lus (Mio) | 1 734 | 2 033 | 2 594 | 3 614 | 5 699 | 7 709 | **13 824** |

## 3 bis. Ce que cette fiche ne mesure PAS

**Les lectures d'experts par jeton.** Le moteur charge le modèle entier ; une fois chargé, les
experts sont en RAM et le disque ne voit plus rien. La question d'A6.2 (« les experts coûtent
1,10 Go/jeton ») ne se mesure donc **pas** avec ce dispositif : il faut un chargement en flux.

## 4. Ce qui pourrait rendre cela faux

- **Le modèle est en Q4_K, pas en MXFP4** : le cache VRAM des experts n'est câblé que pour MXFP4
  (A6.2 le dit depuis le 13/11) — cette mesure ne teste donc **que** l'offload RAM, pas le cache
  VRAM.
- **Une seule passe** : le cache RAM de 4 Go n'a pas l'occasion de servir ; sur 100 passes il
  diviserait peut-être les lectures. C'est un test à refaire en boucle (`--limit 192` répété).
- **Le débit 5,1 tok/s** est CPU, 20 fils : un cache VRAM Q4_K changerait l'ordre de grandeur, pas
  cette mesure.

## 5. Prochaine action

1. **le chargement en flux** (le vrai sujet) : charger par couches (`--couche`, ou un mode
   `--flux`), et mesurer les octets lus **par jeton** — c'est là que la loi d'activité se voit ;
2. **le cache VRAM Q4_K** : déquantifier Q4_K dans le noyau du cache (il n'est câblé que pour
   MXFP4), puis vérifier la **parité de perplexité** (le cache est un placement, pas une précision) ;
3. **la résidence 16 GiB** : le modèle fait 17,28 GiB, la carte 16 — avec le chargement en flux,
   mesurer ce qui reste sur le disque par jeton, et à quel débit.
