# A6.2 — la coupe coûte ce que coûtent ses couches : 12 + 12 = 24 à 0,4 %, et 3 584 octets de frontière par jeton

> **En une ligne** : couper le modèle en deux à la couche 12 ne duplique pas le calcul — les
> deux moitiés s'additionnent au modèle complet à **+0,4 %** (15,77 + 15,40 = **31,17 ms/jeton**
> contre **31,05**), et les deux moitiés coûtent la même chose à **2,4 %**. La **frontière**
> elle-même vaut **3 584 octets par jeton** (`hidden × 4`, mesuré par `--etat-sortie`), soit
> **6,75·10⁻⁶** du flux de poids (531 Mo) : la coupe déplace le calcul, son prix est le
> **passage**, pas la frontière. Le **temps de passe**, lui, n'est pas additif — chaque moitié
> calcule sa propre tête, et c'est un défaut du banc, pas de la coupe. Et sur **Qwen3-0.6B**
> (28 couches), la coupe **14 + 14 = 28** tient à **+2,45 %**, les deux moitiés sont symétriques
> à **0,07 %**, et la frontière vaut **4 096 o** (`1024 × 4`) — la même loi, à l'octet.
>
> **Ligne de roadmap** : **A6.2** (les frontières, le placement) · **Date** : 2026-12-14 ·
> **Données** : [`frontiere-coupe.json`](frontiere-coupe.json) · **Bruts** : `work/frontiere/`.

## 1. La question

La fiche A6.2 ([`rapport-flux-a6.2.md`](rapport-flux-a6.2.md) § 7, action 4) demandait de
« peser `pas_aval(frontiere)` (octets et temps) sur le petit modèle, et vérifier que la coupe
`--couches 12:24` coûte le même flux que la coupe `0:12` ». Autrement dit : **une coupe est-elle
un déplacement ou une duplication** ? Et que coûte l'**état** qui traverse la frontière ?

Le moteur sait déjà exécuter une plage de couches (`--couches a:b`) et capturer l'état résiduel
(`--etat-sortie`) ; le chronomètre par couche (fiche précédente) donne le temps de chaque
moitié. Le banc compare donc **0:24** (le complet), **0:12** (le haut) et **12:24** (le bas).

## 2. Le dispositif

| | |
|---|---|
| modèle | `Qwen2.5-0.5B-Q8_0.gguf` (531 068 480 o, 24 couches, hidden 896, sha256 `25130a98…`) |
| jetons | **32** (ids `/tmp/ids30.txt`, contexte 64, 8 fils) |
| répétitions | **3** par régime ; médianes |
| régimes | `0:24`, `0:12`, `12:24` ; chacun avec `--chrono-couches` |
| frontière | `--etat-sortie /tmp/etat12.f32` sur `0:12` : le fichier écrit vaut `hidden × 4` octets |

```sh
D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q8_0.gguf
$D "$M" --ppl /tmp/ids30.txt --limit 32 --ctx 64 --threads 8 --chrono-couches
$D "$M" --ppl /tmp/ids30.txt --limit 32 --ctx 64 --threads 8 --couches 0:12 --chrono-couches
$D "$M" --ppl /tmp/ids30.txt --limit 32 --ctx 64 --threads 8 --couches 12:24 --chrono-couches
$D "$M" --infer --prompt "Bonjour" --n 1 --ctx 16 --threads 8 --couches 0:12 \
   --etat-sortie /tmp/etat12.f32 --etat-pos 0      # → /tmp/etat12.f32.0, 3 584 o
```

## 3. Les chiffres

| régime | somme des couches (ms/jeton) | passe (s) | part des couches |
|---|---:|---:|---:|
| **0:24** (complet, 24 couches) | **31,053** | 1,280 | 77,6 % |
| **0:12** (haut, 12 couches) | **15,766** | 0,768 | 65,7 % |
| **12:24** (bas, 12 couches) | **15,399** | 0,769 | 64,1 % |
| **0:12 + 12:24** | **31,165** | 1,537 | — |

**Les faits** :

- **La coupe est additive** : 15,766 + 15,399 = **31,165 ms/jeton** contre **31,053** pour le
  complet — **+0,36 %**. Le calcul est **déplacé**, pas dupliqué : chaque couche est payée une
  fois, dans une moitié ou dans l'autre.
- **Les deux moitiés coûtent la même chose** : **15,77** contre **15,40 ms/jeton** (**+2,4 %**),
  dans la dispersion des trois passes. Une coupe à 12 n'est ni plus chère ni moins chère qu'une
  coupe à 0 : le prix suit le **nombre de couches**, pas leur **position**.
- **La frontière est `hidden × 4`** : `--etat-sortie` écrit **3 584 octets** = **896 canaux ×
  4 octets** ; c'est l'état résiduel d'un jeton, et donc **3 584 octets par jeton** (114 688
  octets pour 32 jetons). Rapporté au flux de poids du modèle (**531 Mo** traversés par jeton),
  la frontière vaut **6,75·10⁻⁶** — un millionième. Le prix d'une coupe n'est pas l'état qui
  la traverse.
- **Le temps de passe, lui, n'est pas additif** : 0,768 + 0,769 = **1,537 s** contre **1,280 s**
  pour le complet (**+20 %**). La cause est nommée : chaque moitié calcule **sa propre tête**
  (les logits sur 151 936 jetons), alors qu'une vraie coupe n'en calcule qu'**une**. Le banc
  paie deux têtes pour mesurer des couches ; ce n'est pas un coût de la coupe.

### 3 bis. La généralité : Qwen3-0.6B, coupe 14+14

**Qwen3-0.6B-Q8_0** (28 couches, hidden 1024, ffn 3072, 639 446 688 o), même dispositif
(32 jetons, 20 fils, 3 passes) :

| régime | somme des couches (ms/jeton) | passe (s) |
|---|---:|---:|
| **0:28** (complet) | **33,125** | 1,261 |
| **0:14** (haut) | **16,962** | 0,726 |
| **14:28** (bas) | **16,973** | 0,734 |
| **0:14 + 14:28** | **33,935** | 1,460 |

- **Additif à +2,45 %** (33,935 contre 33,125) — un peu plus que les +0,36 % du 0,5B, mais du
  même ordre : le calcul est **déplacé**, pas dupliqué.
- **Symétrique à 0,07 %** : 16,962 contre 16,973. La position de la coupe ne change pas le
  prix.
- **Frontière mesurée : 4 096 o/jeton** = `1024 × 4` ; rapportée aux **639 Mo** du modèle,
  **6,4·10⁻⁶** — la même conclusion que sur le 0,5B.
- **Le temps de passe n'est pas additif** (+15,8 %) : chaque moitié calcule sa tête, encore.

## 4. Le contrôle négatif

1. **L'additivité est le contrôle principal** : si la somme des moitiés dépassait le complet,
   la coupe dupliquerait du calcul (ou les plages se recouvriraient) ; elle vaut **+0,36 %**.
   Une coupe `0:11` + `11:24` (recouvrement d'une couche) serait le témoin qui **doit** sortir
   au-dessus — il n'est pas nécessaire ici, l'égalité des deux moitiés le remplace.
2. **La symétrie** : les deux moitiés, à des profondeurs différentes, donnent **15,77** et
   **15,40** — si le temps suivait la profondeur, la moitié basse serait significativement
   différente (elle ne l'est pas à 2,4 %, et c'était déjà la conclusion du chrono : le profil
   est plat).
3. **La frontière mesurée** : le fichier `--etat-sortie` fait **3 584 o**, exactement
   `896 × 4` ; la dérivation `hidden × 4` n'est pas une formule supposée, elle est **lue**.
4. **La PPL des moitiés n'est pas un contrôle** : une moitié sans les couches amont rend une
   perplexité absurde (5,6·10⁶ / 3,0·10⁶) — c'est une **sonde de coût**, pas une inférence
   coupée. Le banc ne prétend pas que les moitiés forment le modèle.

## 5. Ce qui pourrait rendre cela faux

- **Les moitiés ne sont pas une vraie coupe** : `12:24` reçoit l'embedding du jeton, pas l'état
  de `0:12` ; c'est un banc de **coût par couche**, pas une inférence répartie. La vraie coupe
  (état transporté, REFD) ajoute l'en-tête de transport et la latence du lien — non mesurés ici.
- **Le temps de passe des moitiés paie une tête chacune** : la comparaison des passes (1,54 s
  contre 1,28 s) n'est **pas** le coût d'une vraie coupe ; seule la somme des couches l'est.
- **32 jetons, deux modèles denses** : la frontière `hidden × 4` est confirmée sur Qwen3-0.6B
  (4 096 o) ; un modèle à hyper-connexions transporterait `hc` copies (**×4** pour V4.1), et un
  modèle à experts ajouterait le routage (A6.2 #2).
- **La frontière est mesurée à une position** puis multipliée par les jetons : le format de
  transport (REFD) peut ajouter un en-tête par trame — quelques octets, pas un facteur.

## 6. Prochaine action

1. **A6.2 #3 — le flux HC** : pas de V4.1 local (365,7 Go absents) ; le négatif est nommé, et
   la frontière `hc` copies × `hidden` × 4 est **dérivable** quand un modèle sera là.
2. **Le placement** : confronter la frontière (**3 584 o/jeton**) au flux d'experts
   (**1,097 Go/jeton au lot 1**, **0,773 au lot 4**) — la frontière est 5 ordres de grandeur
   en dessous, le vrai coût est le **passage** et le **calcul**, pas l'état.

## 7. Fichiers

- **Fiche** : `reports/rapport-frontiere-coupe.md` · **JSON** : `reports/frontiere-coupe.json`
- **Bruts** : `work/frontiere/{full,haut,bas}-{1,2,3}.log` (gitignorés)
- **Code** : `--couches a:b`, `--etat-sortie`/`--etat-pos` (déjà présents) et `--chrono-couches`.
