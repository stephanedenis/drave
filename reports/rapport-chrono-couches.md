# A6.2 — le chronomètre par couche : le profil dense est reproductible et plat ; le MoE, le cache d'abord, puis les experts

> **En une ligne** : le moteur a maintenant un **chronomètre par couche** (`--chrono-couches`,
> 4 postes + total) ; sur Qwen2.5-0.5B il rend un profil **reproductible** (r **0,97** entre
> passes) et **plat** — 23 des 24 couches sont à ±2 % de la médiane (**1,096 ms/jeton**), la
> couche 0 paie **+15,5 %** — et le **MLP fait 84,6 %** du corps d'une couche. Sur le 30B-A3B
> MoE, le même instrument montre d'abord le **cache** : à froid, **1 117 ms/jeton** et une
> dispersion de **×1,56** qui ressemble à du routage ; à chaud, **232 ms/jeton**, **×1,15**, et
> un profil **non reproductible à 4 jetons** (r **0,36–0,60**). **À 32 jetons, le profil devient
> reproductible (r 0,84)** et le **MLP le porte (r 0,96)** : le temps par couche du MoE suit le
> routage des experts, pas la profondeur — mais la première passe reste froide, et le
> **compteur d'octets** reste la mesure du **flux**.
> **Qwen3-0.6B** (28 couches) reproduit le profil plat (**27/28** à ±2 %, couche 0 **+10,5 %**),
> mais sa part de MLP tombe à **61,4 %** : elle suit la **largeur de la FFN** (3×hidden contre
> 5,4×), pas une constante du moteur.
>
> **Ligne de roadmap** : **A6.2** (le flux, le temps par couche) · **Date** : 2026-12-14 ·
> **Données** : [`chrono-couches.json`](chrono-couches.json) · **Porte** :
> [`porte-chrono-couches`](../tools/porte-chrono-couches.sh) · **Bruts** : `work/chrono-couches/`.

## 1. La question

La fiche A6.2 ([`rapport-flux-a6.2.md`](rapport-flux-a6.2.md) § 7) nommait le manque :
« **aucun chronomètre par couche** : la couche 0 ne se distingue pas de la 23 ». Les quatre
postes agrégés (`matvec-attn`, `rope`, `attention`, `matvec+mlp`) ne disent pas si le temps
**suit la profondeur** ou le **routage des experts** — et c'est cette question qui décide où
placer un calcul, et ce qu'un découpage en couches coûte.

Le moteur porte désormais `--chrono-couches` : à chaque couche, quatre postes et le **total du
corps de la couche** sont accumulés, puis imprimés avec la somme et le temps de la passe. Le
drapeau est **additif** : il ne change aucun calcul (la PPL est identique au chiffre près), il
change seulement ce qui est mesuré.

## 2. Le dispositif

| | dense | MoE |
|---|---|---|
| modèle | `Qwen2.5-0.5B-Q8_0.gguf` (531 068 480 o, 24 couches, hidden 896, sha256 `25130a98…`) | `qwen3-30b-a3b-Q4_K_M.gguf` (18,56 Go, 48 couches, hidden 2048, 128 experts, top-k 8) |
| jetons | **128** (ids `/tmp/ids30.txt`, sha256 `ef47f6a6…`) | **4** (mêmes ids) |
| contexte / fils | 256 / 20 | 8 / 20 |
| régimes | **lot 1** (le dispositif de la fiche A6.2, PPL 22,7321) et **lot 128** (préremplissage par lots) | **froid** (1 passe) et **chaud** (3 passes) |
| répétitions | 3 par régime | 3 chaudes, 1 froide |

Les valeurs sont des **ms par jeton** (cumul sur les jetons de la passe, divisé par le nombre
d'appels `forward`), **médianes de 3 passes** ; `total` = corps de la couche, sans l'embedding
ni la tête. Les ids viennent des 3 000 premiers caractères de
`data/wiki_mix/propre/val.txt`, tokenisés par le 30B (vocabulaire partagé Qwen2.5, 151 936).

**Commandes** (reproductibles) :

```sh
D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q8_0.gguf
$D "$M" --ppl /tmp/ids30.txt --limit 128 --ctx 256 --threads 20 --chrono-couches
$D "$M" --ppl /tmp/ids30.txt --limit 128 --ctx 256 --threads 20 --lot 128 --chrono-couches
$D /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf \
   --ppl /tmp/ids30.txt --limit 4 --ctx 8 --threads 20 --chrono-couches
```

## 3. Le dense : un profil plat, reproductible, et le MLP à 84,6 %

**Le tableau complet** (lot 1, médiane de 3 passes ; `min–max` = les 3 totaux par couche) :

| couche | total (ms/jeton) | MLP (ms/jeton) | part du MLP | min–max (3 passes) |
|---:|---:|---:|---:|---:|
| 0 | **1,267** | 1,059 | 83,6 % | 1,257–1,287 |
| 1 | 1,114 | 0,931 | 83,6 % | 1,099–1,115 |
| 2 | 1,097 | 0,927 | 84,5 % | 1,092–1,102 |
| 3 | 1,098 | 0,928 | 84,5 % | 1,088–1,101 |
| 4 | 1,098 | 0,928 | 84,5 % | 1,091–1,101 |
| 5 | 1,089 | 0,923 | 84,8 % | 1,084–1,091 |
| 6 | 1,095 | 0,930 | 84,9 % | 1,084–1,095 |
| 7 | 1,095 | 0,925 | 84,5 % | 1,083–1,101 |
| 8 | 1,091 | 0,926 | 84,9 % | 1,086–1,097 |
| 9 | 1,092 | 0,926 | 84,8 % | 1,088–1,098 |
| 10 | 1,101 | 0,934 | 84,8 % | 1,093–1,114 |
| 11 | 1,097 | 0,926 | 84,4 % | 1,088–1,097 |
| 12 | 1,101 | 0,932 | 84,7 % | 1,098–1,121 |
| 13 | 1,101 | 0,928 | 84,3 % | 1,091–1,108 |
| 14 | 1,097 | 0,927 | 84,5 % | 1,094–1,097 |
| 15 | 1,091 | 0,925 | 84,8 % | 1,087–1,101 |
| 16 | **1,087** | 0,923 | 84,9 % | 1,086–1,100 |
| 17 | 1,092 | 0,926 | 84,8 % | 1,088–1,101 |
| 18 | 1,093 | 0,925 | 84,6 % | 1,084–1,111 |
| 19 | 1,090 | 0,926 | 85,0 % | 1,079–1,099 |
| 20 | 1,097 | 0,930 | 84,8 % | 1,085–1,098 |
| 21 | 1,093 | 0,927 | 84,8 % | 1,084–1,098 |
| 22 | 1,096 | 0,930 | 84,9 % | 1,079–1,102 |
| 23 | 1,099 | 0,931 | 84,7 % | 1,079–1,100 |

**Les chiffres** :

- **somme des 24 couches : 26,47 ms/jeton** ; la passe vaut **33,87 ms/jeton** (4,33 s pour
  128 jetons) → les couches sont **78,2 %** de la passe, le reste est l'embedding, la tête et
  la notation. La couche médiane vaut **1,096 ms** ; **23/24** sont à **±2 %**.
- **La couche 0 paie +15,5 %** (1,267 contre 1,096) ; la **couche 23 est à +0,2 %** (1,099).
  Le temps ne suit donc **pas** la profondeur : c'est un **plat** avec un **péage d'entrée**,
  pas un gradient (r profondeur × total = **−0,39**, porté par la couche 0).
- **Le MLP fait 84,6 %** du corps de la couche (0,933 ms de 1,096) ; le bloc d'attention
  (projections qkv + rope + attention) fait **~0,17 ms**, dont l'attention seule est
  **~0,03 ms** (dérivée : le poste `attention` du chemin jeton contient la projection qkv).
- **La reproductibilité est le contrôle** : entre deux passes, le profil par couche a
  **r = 0,979 / 0,968 / 0,976** — les différences de couche sont **réelles**, pas du bruit.

**Le régime par lots (lot 128)** donne un autre chiffre, et il est instructif : **19,62 ms/jeton**
pour la somme des couches (passe **25,77 ms/jeton**, couches **76,1 %**), couche 0 à **+2,9 %**,
couche 23 à **−0,1 %**, MLP **84,0 %**, postes **additifs à −1,0 %** (les quatre postes ne se
recouvrent pas). Mais son **profil par couche n'est pas reproductible** : r = **0,11–0,23**
entre passes. Seuls les agrégats (MLP, part, somme) tiennent ; le détail par couche du lot 128
est du bruit de mesure à cette taille.

### 3 bis. La généralité : un second modèle dense, et la part du MLP qui suit la FFN

**Qwen3-0.6B-Q8_0** (28 couches, hidden 1024, **ffn 3072 = 3×hidden**), même dispositif
(`--ppl-texte` sur les 3 000 caractères, 128 jetons, 20 fils, 3 passes) :

| | Qwen2.5-0.5B | Qwen3-0.6B |
|---|---:|---:|
| couches | 24 | **28** |
| somme des couches (ms/jeton) | 26,47 | **35,18** |
| couche médiane (ms) | 1,096 | **1,252** |
| couches à ±2 % de la médiane | **23/24** | **27/28** |
| couche 0 | **+15,5 %** | **+10,5 %** |
| dernière couche | +0,2 % | +0,1 % |
| **part du MLP** | **84,6 %** | **61,4 %** |
| FFN / hidden | 5,43× | **3,00×** |
| r entre passes | 0,97 | **0,86–0,94** |
| couches / passe | 78,2 % | **81,3 %** |

**Le profil plat se reproduit** : 27 des 28 couches sont à ±2 % de la médiane, le péage
d'entrée est là (**+10,5 %**), la dernière couche est au niveau de la médiane (+0,1 %), et la
reproductibilité reste haute (r 0,86–0,94). **Mais la part du MLP n'est pas une constante** :
**61,4 %** ici contre **84,6 %** sur Qwen2.5-0.5B. La différence suit la **largeur de la FFN**
(3×hidden contre 5,4×) : le chrono mesure l'**architecture**, pas seulement la profondeur.
C'est un résultat de plus — et un avertissement : « le MLP fait 84 % » est vrai pour
Qwen2.5-0.5B, pas pour tout modèle dense.

### 3 ter. La quantification : Q4_0 tient le profil — et n'est pas plus rapide

**Qwen2.5-0.5B-Q4_0** (mêmes 24 couches, hidden 896, fichier **353 Mo**), même dispositif :

| | Q8_0 | **Q4_0** |
|---|---:|---:|
| somme des couches (ms/jeton) | **26,47** | **31,84** |
| couches à ±2 % de la médiane | 23/24 | **23/24** |
| couche 0 | +15,5 % | **+14,5 %** |
| dernière couche | +0,2 % | −0,6 % |
| **part du MLP** | 84,6 % | **85,1 %** |
| r entre passes | 0,97 | **0,93–0,96** |
| couches / passe | 78,2 % | **81,5 %** |
| PPL (avec/sans le drapeau) | 22,7321 | **23,9006** |

**Le profil plat et reproductible tient à une autre quantification** : 23/24 à ±2 %, couche 0 à
+14,5 %, MLP à 85,1 %, r 0,93–0,96. **Mais Q4_0 est ~20 % plus LENT que Q8_0** (31,84 contre
26,47 ms/jeton) : le fichier plus petit (353 Mo contre 531) ne fait pas un calcul plus rapide sur
CPU — la déquantification Q4_0 coûte plus que ce que la taille économise. Un modèle plus léger
n'est pas un modèle plus rapide : c'est le noyau, pas le fichier, qui paie.

## 4. Le MoE : le cache d'abord, le routage ensuite

**Le contraste froid → chaud est le fait principal** :

| régime | somme des couches | passe | part des couches | MLP | dispersion par couche | r entre passes |
|---|---:|---:|---:|---:|---:|---:|
| 30B **froid** (1 passe) | **1 117,2 ms/jeton** | 1 147,0 | 97,4 % | **94,9 %** (lectures comprises) | **×1,56** (18,6–29,2) | — |
| 30B **chaud** (3 passes, 4 jetons) | **232,4 ms/jeton** | 241,8 | 96,1 % | **76,5 %** | ×1,15 (4,41–5,74) | **0,36–0,60** |
| 30B **chaud, 32 jetons** (2 passes) | **201,8 ms/jeton** | 214,4 | 94,1 % | **77,5 %** | ×1,13 (4,03–4,57) | **0,84** |

- **Le froid coûte 4,81× le chaud**, et sa dispersion par couche (**×1,56**) est un effet de
  **lecture** : la couche 0 paie **25,8 ms** à froid ; à 4 jetons chauds elle est la plus
  **rapide** (rang **41–47/48**), à **32 jetons** elle redevient la plus **lente** (**+7,0 %**,
  rang **48/48**). Le même instrument donne deux profils opposés selon l'état du cache — c'est
  le contrôle qui interdit de lire le froid comme du routage.
- **À chaud, 4 jetons** : le MLP fait **76,5 %** du corps et **r(MLP, total) = 0,93**, mais
  **r entre passes = 0,36–0,60** — à cette taille le profil n'est **pas reproductible**. Une
  couche « lente » dans une passe ne l'est pas dans la suivante.
- **À chaud, 32 jetons** : **r entre passes = 0,84**, **r(MLP, total) = 0,96**, MLP **77,5 %**,
  et **r(profondeur, total) = −0,25**. Le profil **devient reproductible**, et la variation par
  couche suit le **MLP** (les experts), pas la profondeur. Le négatif de 4 jetons était un
  **effet d'échantillon**, pas une propriété du moteur.
- **La conclusion honnête** : le chronomètre **mesure le cache et les fils autant que le
  calcul** dès que le modèle ne tient pas dans les pages ; mais à **échantillon suffisant**
  (32 jetons), le profil du MoE est stable et **attribuable aux experts** (r 0,96). Le
  **compteur d'octets** reste la mesure du **flux** (1,097 Go/jeton au lot 1) ; le chrono mesure
  le **temps**, avec le cache comme limite nommée.

## 5. Le contrôle négatif, et ce qui pourrait rendre cela faux

**Les contrôles** (tous dans `chrono-couches.json` → `controles`) :

1. **La PPL ne bouge pas** : 22,7321 avec et sans le drapeau, sur les **4** passes lot 1 ;
   22,7297 sur les **4** passes lot 128. Le drapeau est un **diagnostic**, pas un chemin.
2. **La somme des couches reste sous la passe** : 78,2 % (lot 1), 76,1 % (lot 128), 96,1 %
   (30B chaud), 97,4 % (30B froid). Une somme **supérieure** à la passe serait une preuve que
   les postes se recouvrent ou que le total n'est pas le corps de la couche.
3. **L'additivité des postes** : lot 128 à **−1,0 %** du total (additif) ; lot 1 à **+11,9 %**
   (non additif — le poste `attention` y **contient** la projection qkv, et le rapport
   l'imprime désormais). Les colonnes du lot 1 ne s'additionnent **pas** ; le total et le MLP
   sont les colonnes propres.
4. **La reproductibilité comme contrôle positif et négatif** : lot 1 **r 0,97** (le profil est
   réel) ; lot 128 **r 0,1** et 30B chaud **r 0,4** (les profils ne le sont pas — et c'est un
   résultat, pas une gêne).
5. **La couche 0 est un piège de médiane** : dans la médiane des 3 passes chaudes du 30B, elle
   est le **maximum** (5,228) ; dans **chaque** passe, elle est au rang **41–47/48** (parmi les
   plus rapides). Une médiane de profils n'est pas un profil : la fiche donne les rangs, pas
   seulement la médiane.

**Ce qui pourrait rendre cela faux** :

- **Le temps n'est pas une propriété du modèle** : il dépend de la fréquence, des fils, du
  cache de pages et de l'ordre des lectures. Les 3 répétitions et les corrélations entre
  passes bornent la confiance ; elles ne la remplacent pas.
- **Trois modèles denses, deux quantifications** (Q8_0, Q4_0), 128 jetons : le profil plat se
  reproduit (23/24, 27/28, 23/24 à ±2 %) ; la part du MLP dépend de la **largeur de la FFN**
  (84,6 % contre 61,4 %) ; Q4_0 est ~20 % plus lent que Q8_0.
- **Le 30B a été mesuré à 4 et à 32 jetons** : le profil **stable** est celui de 32 (r 0,84) ;
  la **première** passe de la série à 32 est un passage à froid partiel (**289,3 ms/jeton**), et
  la PPL du 30B n'est pas un contrôle de qualité — c'est une sonde de temps.
- **Le chemin jeton (lot 1) a des postes qui se recouvrent** ; le total et le MLP sont les
  seules colonnes comparables entre les deux chemins.
- **Le chrono coûte lui-même du temps** : quatre `Instant::now()` par couche ; l'écart mural
  avec/sans est dans le bruit à 128 jetons, mais il n'est pas nul par construction.

## 6. Prochaine action

1. **Le compteur d'octets** dans `Vue4` (lecture d'un expert) et `CacheExpertsRam` : remplacer
   le **1,097 Go/jeton dérivé** par un compteur de run — c'est la mesure qui manque au
   placement, et la seule qui attribue le temps du MoE aux **experts** plutôt qu'au cache.
2. **Le flux HC** : quand un V4.1 est local, compter `hc` copies × `hidden` × raccords ; sinon
   le négatif est nommé (pas de modèle, pas de chiffre).
3. **La frontière** : peser `pas_aval(frontiere)` sur le petit modèle (coupe `0:12` contre
   `12:24`), et vérifier que la coupe coûte le même flux.

## 7. Fichiers et porte

```sh
# la porte (24 couches, PPL intacte, somme sous la passe, postes additifs au lot)
bash tools/porte-chrono-couches.sh

# la mesure complète (rejoue les deux régimes et le 30B)
D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q8_0.gguf
$D "$M" --ppl /tmp/ids30.txt --limit 128 --ctx 256 --threads 20 --chrono-couches
$D "$M" --ppl /tmp/ids30.txt --limit 128 --ctx 256 --threads 20 --lot 128 --chrono-couches
$D /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf \
   --ppl /tmp/ids30.txt --limit 4 --ctx 8 --threads 20 --chrono-couches
```

- **Fiche** : `reports/rapport-chrono-couches.md` · **JSON** : `reports/chrono-couches.json`
- **Bruts** : `work/chrono-couches/lot1-*.log`, `lot128-*.log`, `30b-*.log` (gitignorés)
- **Code** : `drave-core/src/model.rs` (`chrono_couches`, `activer_chrono_couches`,
  `rapport_chrono_couches`) et `drave-core/src/main.rs` (`--chrono-couches`).
