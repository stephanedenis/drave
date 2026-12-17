# A6.2 — le flux : 16,6 Mo d'activations par passe de 128 jetons, 527 Mo de chargement — et le joint experts, 210 Go par passe, que `/proc/self/io` ne voit pas

> **En une ligne** : sur le petit modèle (0,53 Go, 24 couches), une passe de 128 jetons
> **écrit 16 592 092 o d'activations** (3,12 % du fichier) pendant qu'elle **lit 502,7 Mio**
> pour charger le modèle ; la trace ne change **ni la perplexité (22,7321) ni un seul octet
> lu**. Le flux est donc mesurable **à part** du chargement. Et le calcul sur le 30B montre
> pourquoi A6.2 s'est trompé de poste : ses **210,6 Go d'experts par passe** (11,4× le
> fichier de 18,56 Go) sont lus **en RAM**, jamais sur le disque — le disque ne peut voir
> que les 17,3 Go du chargement.
>
> **Ligne de roadmap** : A6.2 (les MoE locaux, le flux) · **Date** : 2026-12-01 · Données :
> [`flux-a6.2.json`](flux-a6.2.json) · Dispositif :
> [`work/flux-a6.2/mesure_flux.sh`](../work/flux-a6.2/mesure_flux.sh) et
> [`work/flux-a6.2/repetitions.sh`](../work/flux-a6.2/repetitions.sh) · Dépouillement :
> [`work/flux-a6.2/depouille.py`](../work/flux-a6.2/depouille.py).

## 1. Le dispositif

`Qwen2.5-0.5B-Q8_0.gguf` (531 068 480 o, **24 couches**, hidden **896**), `--ppl` sur
`/tmp/ids30.txt`, **128 jetons**, contexte 256, 20 fils. Quatre réglages croisés :
**froid** (pages du modèle évincées par `posix_fadvise(DONTNEED)`, comme
[`tools/mesure_lot_disque.sh`](../tools/mesure_lot_disque.sh)) ou **chaud**, **avec** ou
**sans** `--trace-flux`. Trois répétitions par cellule (12 passes), plus quatre contrôles :
trace d'**une** couche (`--trace-couches 0`), trace d'une couche **absente** (`99`), passe
de **32** jetons, et une passe experts sur **une** couche du 30B
(`DRAVE_TRACE_EXPERTS`, `--couches 0:1`, 8 jetons).

Ce qui est mesuré : les **octets écrits** par `TraceFlux` (compteur du moteur
`model.rs:2664`, recoupé par la taille du fichier), les **octets lus** (`File system inputs`
de `/usr/bin/time -v`, en blocs de 512 o), le temps mural, le temps de **chargement**
annoncé par le moteur (`model.rs:4765`) et le temps de **calcul** (`main.rs:8756`).

## 2. Les chiffres

**Unités** : `Mo` = 10⁶ o, `Mio` = 2²⁰ o (les deux sont dits, jamais confondus).

| passe | PPL | lus (Mio) | mur (s) | chargement annoncé (s) | calcul (s) | trace (o) |
|---|---:|---:|---:|---:|---:|---:|
| A froid, sans trace | 22,7321 | **502,7** | 9,14 | 3,17 | 5,2 | — |
| B chaud, sans trace | 22,7321 | **0** | 6,23 | 1,27 | 4,3 | — |
| C froid, trace | 22,7321 | **502,7** | 8,89 | 2,98 | 5,3 | **16 592 092** |
| D chaud, trace | 22,7321 | **0** | 6,58 | 1,19 | 4,8 | **16 592 092** |
| E froid, couche 0 seule | 22,7321 | 502,7 | 8,78 | 2,96 | 5,2 | 343 322 |
| G froid, couche 99 (absente) | 22,7321 | 502,7 | 9,01 | 2,93 | 5,4 | **16** |
| F froid, 32 jetons | 26,5973 | 502,7 | 5,35 | 2,94 | 1,8 | — |

Médianes des trois répétitions : froid sans **9,73 s** [9,15–9,77] · froid trace
**9,76** [9,26–9,82] · chaud sans **7,45** [7,38–7,65] · chaud trace **7,62** [6,59–7,64].
Le chargement par différence froid − chaud vaut **2,28 s** pour 502,7 Mio, soit
**220,5 Mio/s**.

**Le flux, par bloc** (trace C, version 2, 3 o par activation) :

- **16 592 092 o** = **15,82 Mio** écrits pour 128 jetons, soit **3,12 %** du fichier du
  modèle ; l'état caché f32 équivalent (6 144 joints × 896 × 4) ferait 22 020 096 o
  (4,15 %) ;
- **6 144 listes** = 128 jetons × 24 couches × **2 joints** (entrée de bloc `base 0`,
  entrée de FFN `base 1000`) ;
- **691 337 o par couche** en moyenne (de 689 117 à 691 613 o, **0,36 % d'écart** entre
  couches) = **5 400 o par bloc et par jeton** ;
- **5 502 020 activations** sur 6 144 listes = **895,5 / 896** canaux par liste, densité
  **99,95 %** : à 8 bits, le vecteur d'activation est **dense** ; la trace ne montre pas la
  parcimonie de la vision (0,08 % de « chauds »), elle montre le contraire ;
- le poids d'une couche (531 068 480 / 24 = **22,13 Mo**) est donc **4 098 fois** le flux
  d'un jeton dans cette couche : il faut **~4 100 jetons** pour que le flux égale les poids
  chargés. À 128 jetons, le chargement pèse **32 fois** le flux.

**Le coût du flux** : la médiane chaude passe de 7,45 à 7,62 s (+**0,17 s**, +2,3 %) et la
médiane froide de 9,73 à 9,76 s (+0,03 s) ; les intervalles se recouvrent (chaud trace :
6,59–7,64) — **le coût de l'écriture de la trace n'est pas distinguable du bruit** à ce
volume. Le temps est ailleurs : **2,28 s de chargement** et **~5,3 s de calcul à froid** par passe.

## 3. Les contrôles

- **La perplexité ne bouge pas** : **22,7321** sur les 18 passes (A–E, G et les 12
  répétitions), avec ou sans trace, à froid et à chaud. Écrire le flux est une
  **observation**, pas un calcul.
- **Les octets lus ne bougent pas** : **1 029 496 blocs de 512 o** (502,7 Mio) sur toutes
  les passes froides, **0** sur toutes les passes chaudes — la trace n'ajoute aucune lecture
  disque.
- **La couche 0 seule écrit 343 322 o** = 2,07 % du total (1/48 attendu : 2,08 %) ;
  **la couche 99, absente, écrit 16 o** (l'en-tête et le terminateur) et 0 liste. Le
  volume suit donc les couches qui tournent, pas le fichier.
- **32 jetons** : même chargement (502,7 Mio), calcul **1,8 s** au lieu de 5,2 s : le **calcul** suit les jetons ;
  la trace, elle, est linéaire par construction (2 joints × couche × jeton). La PPL de cette passe (26,5973 sur 31 jetons) n'est **pas** comparable à
  celle des 127 jetons — préfixe différent —, elle ne sert que d'échelle de temps.
- **Le compteur du moteur recoupe le fichier** : `[trace] … 17 Mo` (décimal) et
  16 592 092 o mesurés sur disque : le même volume, à l'arrondi du message près.

## 4. L'inventaire : ce qui est mesuré, ce qui manque

| objet | mesuré aujourd'hui | où (code exact) | manque |
|---|---|---|---|
| **chargement** | 17,3 Go lus = le fichier, 7,5 s sur 48 couches | `[modele] N couches chargées en …` `model.rs:4765` ; `/proc/self/io` `tools/mesure_lot_disque.sh` ; fiche `rapport-a6.2-residence.md` | le coût par couche (le loader lit au-delà de la plage : 1,70 Gio pour 1 couche) |
| **résidence** | cache RAM 4/32 Go : **plus lent** (145,1 → 151,2 → 175,5 s) | `CacheExpertsRam` `model.rs:1583` ; `DRAVE_EXPERTS_RAM` ; fiche A2.6 | un cache **VRAM** Q4_K (le cache existant n'est câblé que pour MXFP4) |
| **temps par bloc** | **4 postes agrégés** (projets-attn, rope, attention, proj+mlp) | `mdl.prof` `model.rs` / `main.rs:8832` ; `--ppl-profil` = PPL par tranche de 256 positions, pas un temps | **aucun chronomètre par couche** : la couche 0 ne se distingue pas de la 23 |
| **flux d'activations** | 16,59 Mo / 128 jetons ; 691 337 o par couche ; 99,95 % dense | `TraceFlux::nouveau` `model.rs:2542`, `ecrire` `:2584`, compteur `:2664`, résumé `main.rs:8756` ; deux joints par couche `model.rs:8442-8449` et `:7949-7956` ; lecteurs `tools/analyse_flux.py`, `tools/granularite_flux.py` | le flux **par couche et par temps** (la trace ne porte pas d'horodatage) ; les **sorties d'experts** et les **copies HC** ne sont pas tracées |
| **joint experts** | routage (8 experts/jeton), compteurs par expert, cache GPU (demandes/manques/évictions/octets) | `profil_experts` `model.rs:2894`, incrément `:8465` ; `DRAVE_TRACE_EXPERTS` `model.rs:2896`, écriture `:8470` ; compteurs GPU `model.rs:1998`, impression `main.rs:1842` | les **octets d'experts réellement lus** : le 1,097 Go/jeton vient de la reconnaissance A2.6, **pas d'un compteur du run** |
| **hyper-connexions** | la chaîne mHC (4 copies, Sinkhorn 20) est **implémentée et vérifiée** sur le fichier V4.1 de 365,7 Go | `Hc` `model.rs:2233`, champ `hc` `:3069`, config `gguf.rs:1283` ; `rapport-v41-mhc.md` | **HC compté le 17/12** dans [`rapport-a6.2-hc.md`](rapport-a6.2-hc.md) : 1 638 400 val/jeton (6 553 600 o f32), 838,86 Mo/passe de 128 (borne haute 3,36 Go) ; toujours **aucun compteur moteur** (dérivé, pas tracé) ; modèle local `FastNVMe/modeles-lourds/DeepSeek-V4.1-Flash-Q2.gguf` présent |
| **frontières** | une région amont/aval et une périphérie C8 existent ; C12 trace les **croisements** de liens | `--couches a:b` `main.rs:1640` ; `pas_aval(frontiere)` `native.rs:468-479` ; périphérie `main.rs:8156-8197` ; `trace_globale` `main.rs:4855-4890` | **ni octets ni temps par frontière** : la traversée est un `Vec<f32>` recopié, jamais pesé |

## 5. Le 30B : ce que le disque ne peut pas voir (dérivé, pas mesuré)

Les chiffres ci-dessous sont **calculés** depuis la table des tenseurs GGUF (somme des
tenseurs = **18,551 Go** contre 18,557 Go de fichier, contrôle arithmétique) et depuis les
dimensions lues par le moteur (`hidden 2048`, `48 couches`, `128 experts`, `top-8`) ; ils ne
sont pas un run.

| flux | par jeton | par passe de 192 jetons | / fichier (18,56 Go) |
|---|---:|---:|---:|
| **activations** (2 joints × 2048 × 3 o) | 12 288 o **(par couche)** | **113,2 Mo** (× 48 couches) | 0,61 % |
| **experts routés** (8 × 2,857 Mo × 48) | **1,097 Go** | **210,6 Go** | **11,4×** |
| état de frontière (1 coupe, 2048 f32) | 8 192 o | 1,5 Mio | 0,008 % |

- L'expert moyen fait **2 857 000 o** (moyenne sur 48 couches ; la couche 0 est à
  3 059 772 o, plus lourde que la moyenne) : le **1,097 Go/jeton** d'A2.6 est donc exact,
  et il est **routé**, pas partagé (Qwen3-30B-A3B n'a pas de FFN partagé).
- **Le point qui corrige A6.2** : une passe de 192 jetons brasse **210,6 Go d'experts**,
  soit **11,4 fois le fichier**, et **aucun de ces octets ne passe par le disque** — ils sont
  dans les pages du modèle (125 Go de RAM, 72 Go disponibles : le 30B y tient). Le compteur `/proc/self/io` voit 17,3 Go de **chargement** et
  conclut « le modèle entier par passe » ; le flux réel est **12,0× les poids experts** et
  il est **en RAM**. C'est pour cela que le cache RAM ne change rien : le noyau garde déjà
  les pages, et le goulot est le **lecteur unique à ~7 Go/s** (A2.6), pas le support.
- **Seuil d'amortissement** : le flux d'activations égale les poids d'une couche après
  **~31 500 jetons** ; le flux d'experts les égale après **~16 jetons**. C'est la vraie
  hiérarchie des joints : les activations sont négligeables, les experts sont tout.

## 6. Ce qui pourrait rendre cela faux

- **Un seul modèle, une seule quantification** (Q8_0) : la densité de 99,95 % est celle de
  la quantification 8 bits à `act_thresh` par défaut ; un autre seuil ou `--abits` change la
  trace. La mesure dit « la trace du moteur est dense », pas « les activations du modèle
  sont denses ».
- **La trace n'est pas l'état brut** : elle enregistre le vecteur **quantifié** (i16, 3 o par
  activation), pas le f32 ; le rapport 16,59/22,02 Mo (75,3 %) est un effet du codec.
- **Deux joints par couche, pas un** : `base 0` (entrée de bloc) et `base 1000` (entrée de
  FFN) ; compter « le flux d'un bloc » comme 5 400 o/jeton est un choix, pas une constante
  du format.
- **128 jetons, une machine, trois répétitions** : l'écart de +0,17 s pour la trace est
  dans le bruit (les intervalles se recouvrent) ; ne pas lire « la trace coûte 2,3 % ».
- **Le 30B est dérivé** : la taille moyenne d'un expert (2,857 Mo) vient de la table des
  tenseurs, pas d'un compteur de lectures ; le temps de 157 ms/jeton d'A2.6 est une mesure
  à 8 fils, pas la nôtre.
- **Les hyper-connexions sont mesurées depuis le 17/12** ([`rapport-a6.2-hc.md`](rapport-a6.2-hc.md)) : le V4.1 local est revenu et le flux HC est compté (1 638 400 val/jeton, 838,86 Mo/passe de 128) ; le compteur reste **dérivé**, sans trace moteur des copies HC.

## 7. Prochaine action

1. **Un chronomètre par couche** dans `forward` (4 postes × 48 couches) : le seul moyen de
   savoir si le temps suit les couches ou les experts, et de comparer deux découpages.
2. **Un compteur d'octets dans `Vue4`** (lecture d'un expert) et dans `CacheExpertsRam` :
   remplacer le 1,097 Go/jeton **dérivé** par un compteur de run ; c'est la mesure qui
   manque au placement.
3. **Le flux HC** : **fait le 17/12** ([`rapport-a6.2-hc.md`](rapport-a6.2-hc.md)) —
   `hc` copies × `hidden` × raccords = **1 638 400 val/jeton**, **838,86 Mo/passe de 128**
   (borne haute 3,36 Go) sur le V4.1 local ; reste optionnel une trace moteur des copies.
4. **La frontière** : peser `pas_aval(frontiere)` (octets et temps) sur le petit modèle, et
   vérifier que la coupe `--couches 12:24` coûte le même flux que la coupe `0:12`.
5. **La trace v3** (`DRAVE_TRACE_BLOCS=1`) : rejouer les 128 jetons et comparer 2 o/activation
   (i8 + échelles) à 3 o — la seule façon de savoir si le flux peut descendre sous 3,12 %.

## 8. Fichiers et commandes

```sh
# le dispositif complet (7 passes + 12 répétitions, cache évincé)
bash work/flux-a6.2/mesure_flux.sh
bash work/flux-a6.2/repetitions.sh
# le dépouillement : traces DRVF, journaux, /usr/bin/time -v
python3 work/flux-a6.2/depouille.py
# la passe experts (une couche, 8 jetons)
DRAVE_TRACE_EXPERTS=work/flux-a6.2/routage30.txt DRAVE_TRACE_EXPERTS_ORDRE=1 \
  ./drave-core/target/release/drave /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf \
  --ppl /tmp/ids30.txt --limit 8 --ctx 32 --threads 8 --couches 0:1 \
  --trace-flux work/flux-a6.2/expert0.drvf
```

- `work/flux-a6.2/mesure_flux.sh`, `repetitions.sh` — dispositif.
- `work/flux-a6.2/depouille.py` — lecteur DRVF + journaux, écrit `mesures.json`.
- `work/flux-a6.2/C.drvf` … `S3.drvf` — les traces (16,59 Mo pour 128 jetons).
- `work/flux-a6.2/routage30.txt` — 8 jetons × 8 experts de la couche 0 (64 choix,
  **43 experts distincts** ; l'expert 14 choisi 7 fois sur 8 jetons).
- [`reports/flux-a6.2.json`](flux-a6.2.json) — les chiffres de cette fiche.
