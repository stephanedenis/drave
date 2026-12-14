# A6.2 — le compteur d'octets des experts : 1,097 Go/jeton **mesuré** (et 0,773 au lot 4)

> **En une ligne** : au lieu du **1,097 Go/jeton dérivé** de la table des tenseurs, le moteur
> **compte** maintenant les octets d'experts que le calcul traverse. Sur le 30B-A3B, 4 jetons :
> **1 536 lectures**, **4,388 Go**, **2,857 Mo/lecture**, **1,097 Go/jeton** — le dérivé est
> **exact au chiffre près**. Et le lot **réutilise** les experts : **1 252 lectures / 0,895 Go**
> au lot 2, **1 082 / 0,773 Go** au lot 4 — **−29,5 %** de flux par jeton. C'est le chiffre qui
> manquait au placement : un lot ≥ 2 ne lit pas 1,097 Go par jeton.
>
> **Ligne de roadmap** : **A6.2** (le flux, le placement) · **Date** : 2026-12-14 ·
> **Données** : [`compteur-experts.json`](compteur-experts.json) · **Code** : `--compte-experts`
> (`model.rs` : `EXPERTS_OCTETS`, `EXPERTS_LECTURES`) · **Bruts** : `work/chrono-couches/30b-compte-*.log`.

## 1. La question

La fiche A6.2 ([`rapport-flux-a6.2.md`](rapport-flux-a6.2.md) § 5 et 7) donnait **1,097 Go
d'experts par jeton** et **210,6 Go par passe de 192 jetons** — mais c'était un **dérivé** :
la table des tenseurs GGUF × les dimensions lues par le moteur, **pas un compteur de run**.
La prochaine action était explicite : « un compteur d'octets dans `Vue4` (lecture d'un expert)
et dans `CacheExpertsRam` : remplacer le 1,097 Go/jeton dérivé par un compteur de run ».

Le compteur est maintenant au **site de routage** : pour chaque expert retenu, on ajoute la
taille de ses trois matrices (`gate`, `up`, `down`) — `octets_expert()` de la `Vue4` — et on
compte la lecture. Un expert = **2,857 Mo** (Q4_K_M, `ffn_exp` 768) ; 8 experts × 48 couches
= **384 lectures par jeton**, **1,097 Go**.

## 2. Le dispositif

| | |
|---|---|
| modèle | `qwen3-30b-a3b-Q4_K_M.gguf` (18 556 686 752 o, 48 couches, hidden 2048, 128 experts, top-k 8, Q4_K_M) |
| jetons | **4** (ids `/tmp/ids30.txt`, sha256 `ef47f6a6…`) |
| contexte / fils | 8 / 20 |
| régimes | **lot 1** (4 forwards), **lot 2** (2 forwards), **lot 4** (1 forward) ; 2 passes lot 1 |
| drapeau | `--compte-experts` (deux atomiques par expert ; aucun calcul changé) |
| compteur | au routage : `gate[k] + up[k] + down[k]`, `k = moe.ou(e)` ; une lecture par (couche, expert) et par groupe au lot |

```sh
D=./drave-core/target/release/drave
$D /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf \
   --ppl /tmp/ids30.txt --limit 4 --ctx 8 --threads 20 --compte-experts [--lot 2|4]
```

## 3. Les chiffres

| régime | lectures | Go | Mo/lecture | **Go/jeton** | écart au lot 1 |
|---|---:|---:|---:|---:|---:|
| lot 1 (répétition a) | **1 536** | **4,388** | 2,857 | **1,097** | — |
| lot 1 (répétition b) | 1 536 | 4,388 | 2,857 | 1,097 | 0,0 % |
| lot 2 | 1 252 | 3,578 | 2,858 | **0,895** | **−18,4 %** |
| lot 4 | **1 082** | **3,093** | 2,858 | **0,773** | **−29,5 %** |

**Les identités qui rendent le chiffre lisible** :

- **1 536 = 48 couches × 8 experts × 4 jetons** : le lot 1 fait exactement le produit, et
  **4,388 Go / 4 = 1,097 Go par jeton**.
- **2,857 Mo par lecture** = la taille d'un expert (gate + up + down) de la table des
  tenseurs ; le compteur la retrouve **sans la lire**.
- **Le dérivé de la fiche A6.2 est donc exact** : `experts_par_jeton_octets = 1 097 000 000`
  dans `reports/flux-a6.2.json` → **1,097 Go** mesuré. La dérivation n'était pas fausse ;
  elle est maintenant **rejouable**.
- **Le lot réutilise les experts** : au lot 4, une lecture sert le groupe de jetons qui ont
  choisi le même expert ; **1 082 lectures au lieu de 1 536** (×**1,42** moins) et
  **0,773 Go/jeton au lieu de 1,097** — c'est la première mesure du **gain de placement**
  que le lot apporte, et il n'était pas dans le dérivé.

## 4. Le contrôle négatif

1. **Sans experts, le compteur est muet** : sur `Qwen2.5-0.5B-Q8_0` (0 expert), aucune ligne
   `experts :` n'est imprimée — le compteur ne fabrique pas de chiffre là où il n'y a rien.
2. **La répétition est identique** : deux passes lot 1 chaudes donnent **4,388 Go**, au chiffre
   près ; une passe **froide** (cache évincé) donne **4,388 Go** aussi — le compteur ne dépend
   pas du cache, et c'est ce qui le distingue du chrono.
3. **La réutilisation est monotone** : lot 1 (1 536) > lot 2 (1 252) > lot 4 (1 082) — un
   compteur qui ne verrait pas le regroupement donnerait le même nombre partout ; il le voit.
4. **Le compte par lecture est stable** : 2,857 / 2,858 / 2,858 Mo — l'écart de 1 Ko est
   l'arrondi de l'affichage, pas une variation de la taille des experts.

## 5. Ce qui pourrait rendre cela faux

- ****Le compteur mesure le flux du CALCUL, pas le disque** : il compte les octets d'un expert
  que le routage retient, que les pages soient en cache ou non. C'est le chiffre du placement
  (ce que le calcul doit traverser), pas celui du support (ce que le NVMe lit). **Mesuré** :
  la passe **froide** (cache évincé) donne **4,388 Go** et **1,097 Go/jeton**, exactement comme
  la chaude — mais elle prend **4,5 s** contre **1,0 s**. Le compteur est indépendant du cache ;
  le chrono de la fiche précédente ne l'est pas. C'est la paire de contrôles qui sépare le
  **calcul** du **support**.
- **4 jetons, un seul modèle** : le taux de réutilisation du lot (×1,42 à 4) dépend du
  **routage de ces 4 jetons** ; un texte qui répartit les jetons sur des experts différents
  réutilise moins. Le chiffre est un **plancher de lecture pour ce lot**, pas une constante
  du modèle.
- **Le lot 4 ne fait qu'UN forward** : les 1 082 lectures sont un mélange de 48 couches et
  d'experts distincts ; ce n'est pas « 1 082 experts différents » mais « 1 082 lectures
  (couche, expert) ».
- **La PPL du 30B (6 289,64 sur 3 jetons notés) n'est pas un contrôle de qualité** — c'est
  une sonde de flux ; le compteur ne dépend pas de la justesse de la PPL.
- **Le compteur ne voit pas le « shared expert »** ni les poids denses : il ne compte que les
  experts **routés**, ce que le dérivé comptait aussi. La part partagée est dans `paires` et
  dans le chrono, pas ici.

## 6. Prochaine action

1. **Le flux HC** : quand un V4.1 est local, compter `hc` copies × `hidden` × raccords ; sinon
   le négatif est nommé (pas de modèle, pas de chiffre).
2. **La frontière** : peser `pas_aval(frontiere)` sur le petit modèle (coupe `0:12` contre
   `12:24`), et vérifier que la coupe coûte le même flux.
3. **Le placement** : confronter **0,773 Go/jeton au lot 4** au coût du cache RAM et au débit
   du support (A2.6) — le lot ≥ 2 est le levier, et il est maintenant chiffré.

## 7. Fichiers

- **Fiche** : `reports/rapport-compteur-experts.md` · **JSON** : `reports/compteur-experts.json`
- **Bruts** : `work/chrono-couches/30b-compte-{1,2,lot2,lot4}.log` (gitignorés)
- **Code** : `drave-core/src/model.rs` (`EXPERTS_OCTETS`, `EXPERTS_LECTURES`,
  `COMPTE_EXPERTS`) et `drave-core/src/main.rs` (`--compte-experts`).
