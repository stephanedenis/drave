# Natif — le préfixe imposé gagne à l'échelle (2,3409 contre 2,3576 après coup et 2,3963 au hasard), mais 10 % de FFN coûte +10,8 % de bpb ; le format ne paie qu'en dessous de ~11 Mo

> **En une ligne** : sur le **11 299 752** paramètres natif entraîné 3 000 pas au corpus épinglé,
> le FFN à **10 %** coûte **+0,2272 bpb (+10,8 %)** quand la structure est **imposée avec un
> préfixe partagé**, contre **+0,2439** (prune → réentraînement) et **+0,2826** (masque
> aléatoire) : **le préfixe imposé est le meilleur des trois**, et il divise le coût des
> adresses par **1,65** (656,1 contre 1 082,4 bits/liste). Encodé en `liste-h`, le modèle
> entraîné est **quasi sans perte** (2,31855 contre 2,31879) et le fichier passe de **45,20 à
> 9,40 Mo (×4,81)**. À taille égale, il **bat le dense 2 bits de 0,41 bpb et le dense ternaire
> de 0,51** ; au-dessus de ~11 Mo, le **dense 4 bits** reprend la main.
>
> **Lignes de roadmap** : **N** (le modèle) et **A5** (la représentation) · **Date** : 2026-11-23 ·
> Données : [`listes-natif-12m.json`](listes-natif-12m.json) · Dispositif :
> [`bench_listes.py`](../tools/bench_listes.py), [`nuit-natif-listes.sh`](../tools/nuit-natif-listes.sh),
> format [`rapport-drvm-listes.md`](rapport-drvm-listes.md).

## 1. La question

Le banc de 575 k avait donné « la structure imposée est gratuite » (+0,011 bpb à 10 %). Tient-elle
à l'échelle, et le format `liste-h` — qui est quasi sans perte sur un modèle entraîné — donne-t-il
un point de Pareto utile face à la quantification dense ?

## 2. Les chiffres

**Quatre supports, mêmes fenêtres, mêmes graines, 3 000 pas, 501 s par course (GPU).**

| variante | bpb (2 graines) | Δ vs dense | hubs détectés | adresses (bits/liste) |
|---|---:|---:|---:|---:|
| **dense (`libre`)** | **2,1137** | — | 0 | 1 085,6 |
| **préfixe imposé (`hubs`)** | **2,3409 ± 0,010** | **+0,2272 (+10,8 %)** | 1 380 | **656,1** |
| prune → réentraînement (`taille`) | 2,3576 ± 0,008 | +0,2439 (+11,5 %) | 0 | 1 085,5 |
| masque aléatoire (`uniforme`) | 2,3963 | +0,2826 (+13,4 %) | 0 | 1 085,6 |

**Le préfixe imposé est le meilleur des trois supports à 10 %** : −0,0167 bpb contre le
prune → réentraînement, −0,0554 contre le masque aléatoire — et il coûte **39,4 % d'adresses en
moins** (656,1 contre 1 082,4, plancher-hubs 645,6 à +1,6 %). C'est la même hiérarchie que le
banc, avec des écarts plus serrés.

**Le format, sur les modèles entraînés** (support exact, densité 0, `liste-h` int8) :

| modèle | f32 bpb | `liste-h` bpb | fichier f32 | fichier `liste-h` | ratio |
|---|---:|---:|---:|---:|---:|
| `hubs` (10 % entraîné) | 2,31879 | **2,31855** | 45,20 Mo | **9,40 Mo** | **×4,81** |
| `libre` (dense) | 2,09058 | 2,09064 | 45,20 Mo | 17,55 Mo | ×2,58 |

Le format est **sans perte mesurable** sur les deux (l'écart est dans le bruit du décodage) :
c'est le **support** qui coûte, et il a été payé à l'entraînement.

**Le Pareto à taille égale** — les trois premiers formats sont **mesurés dans le conteneur**
(`int4` ajouté ce jour), les deux derniers sont des quantifications en mémoire (taille estimée) :

| format | bpb | Δ vs f32 | fichier |
|---|---:|---:|---:|
| f32 | 2,0906 | — | 45,20 Mo |
| dense int8 (formaté) | 2,0906 | +0,0001 | 17,55 Mo |
| **dense int4 (formaté)** | **2,1049** | **+0,0143** | **12,90 Mo** |
| **`hubs` 10 % + `liste-h` int8** | **2,3186** | **+0,2280** | **9,40 Mo** |
| `hubs` 10 % + `liste-h` int4 | 2,3421 | +0,2515 | 8,93 Mo |
| `hubs` 10 % + `liste-h` ternaire | 2,5246 | +0,4341 | 8,58 Mo |
| dense 2 bits (en mémoire) | 2,7294 | +0,6388 | 10,36 Mo (est.) |
| dense ternaire à échelles (en mémoire) | 2,8282 | +0,7376 | 9,20 Mo (est.) |

**Lecture** : à **9,40 Mo**, le listé entraîné (2,3186) bat le dense 2 bits (2,7294 à 10,36 Mo) de
**0,41 bpb** et le dense ternaire (2,8282 à 9,20 Mo) de **0,51**. Mais le **dense 4 bits
formaté** donne 2,1049 à 12,90 Mo : au-dessus de ~11-12 Mo, il reprend la main. La niche du
format est donc **étroite et réelle** : la compression forte (≤ ~10 Mo pour un 11,3 M), pas la
compression modérée. Pour le format lui-même, **int8 est le bon choix** (2,3186 à 9,40 Mo) :
int4 gagne 5 % de taille et perd 0,023 bpb — le support domine déjà.

## 2 bis. La courbe de densité (5 %, 10 %, 25 %)

Trois densités, une graine, mêmes fenêtres, 3 000 pas ; le dense (`libre`) vaut **2,1137** :

| densité | masque aléatoire | **préfixe imposé** | hub − aléatoire | hub vs dense |
|---|---:|---:|---:|---:|
| **5 %** | 2,5172 | **2,4245** | **−0,0927** | +0,3108 (+14,7 %) |
| **10 %** | 2,3963 | **2,3409** | **−0,0554** | +0,2272 (+10,8 %) |
| **25 %** | 2,2900 | **2,2195** | **−0,0705** | +0,1058 (+5,0 %) |

**Le préfixe gagne aux trois densités** (−0,055 à −0,093 bpb) et **son avance ne se referme pas**
au quart de densité : il coûte **−41,8 %** d'adresses à 5 %, **−39,4 %** à 10 % et **−36,0 %** à 25 %. Le coût de la parcimonie, lui, décroît régulièrement : +14,7 % à 5 %,
+10,8 % à 10 %, **+5,0 % à 25 %**. À 25 %, le listé entraîné (≈ 11,4 Mo) échange +0,115 bpb
contre 12 % de taille face au dense int4 (12,90 Mo) — la niche se resserre mais ne disparaît pas.

## 2 ter. Le miroir : ce que la sortie dit (règle 6)

Le bpb est une mesure d'**entrée**. Le banc de génération (20 prompts fixes, 64 octets, trois
réglages, contrôle aléatoire) donne la **sortie** :

| modèle | réglage | **mots valides** | distinct-2 | répétition | écho |
|---|---|---:|---:|---:|---:|
| dense | greedy | **0,971** | 0,674 | 3 | 0,14 |
| | top-20 / 0,5 | 0,902 | 0,916 | 2 | 0,10 |
| | top-40 / 0,8 | 0,787 | 0,993 | 1 | 0,05 |
| `hubs` 10 % | greedy | **0,952** | 0,542 | 4 | 0,14 |
| | top-20 / 0,5 | 0,872 | 0,936 | 1 | 0,10 |
| | top-40 / 0,8 | 0,704 | 0,996 | 1 | 0,03 |
| **aléatoire** | greedy | **0,345** | 1,000 | 1 | 0,00 |

**Le contrôle négatif discrimine** (0,345 de mots valides pour des poids au hasard — le banc ne
mesure pas le corpus). Et **la perte de sortie est plus petite que la perte d'entrée** : −1,9
point de mots valides en greedy (−3,0 en top-20) pour +10,8 % de bpb. Le bpb est un juge plus
sévère que la lecture ; la répétition, elle, monte d'un cran (3 → 4) en greedy.

**À 6 000 pas, l'écart de sortie s'inverse même** : dense **0,982** de mots valides, `hubs`
**0,994** (répétition 4 dans les deux cas), alors que le bpb reste à +0,27 pour le creux. Sur
20 prompts et 64 octets, c'est du bruit d'échantillonnage autant qu'un effet — mais cela suffit
à dire que **le bpb n'est pas un verdict de lecture**, et qu'il faut le banc de génération pour
trancher.

## 2 quater. 6 000 pas : l'écart ne se referme pas

Question ouverte du § 2 : le modèle creux rattrape-t-il avec plus de pas ? **Non.**

| budget | dense | `hubs` 10 % | écart |
|---|---:|---:|---:|
| 3 000 pas | 2,1137 | 2,3409 | **+0,2272 (+10,8 %)** |
| 6 000 pas | **1,8948** | **2,1645** | **+0,2697 (+14,2 %)** |

Les deux apprennent (dense −0,219, creux −0,176), mais **le dense apprend plus vite** : l'écart
absolu s'élargit de 0,042 bpb. La parcimonie n'est pas un retard de convergence qu'on rattrape en
entraînant plus longtemps — c'est un coût qui s'installe.

## 2 quinquies. Quantifier le dense non-FFN change la niche

Le reste du modèle (attention, embeddings, têtes : 2,01 M de paramètres) était resté en f32 et
faisait 8,04 Mo des 9,40. **Quantifié à 8 bits par le même codec** (mode dense) :

| modèle `hubs` 6 000 pas | bpb | fichier |
|---|---:|---:|
| f32 | 2,1307 | 45,20 Mo |
| `liste-h` (FFN sparse, reste f32) | 2,1304 | 9,40 Mo |
| **`liste-h` + dense non-FFN 8 bits** | **2,1304** | **3,61 Mo (×12,51)** |

**Sans perte mesurable** (2,13040 contre 2,13073) et **le fichier passe à 3,61 Mo**. Le Pareto
complet, tous les points **mesurés par le décodeur** (même modèle, 6 000 pas) :

| format | bpb | fichier |
|---|---:|---:|
| f32 | **1,8698** | 45,20 Mo |
| dense int8 + non-FFN int8 | **1,8704** | 11,77 Mo |
| **dense int4 + non-FFN int8** | **1,8916** | **7,12 Mo** |
| **`hubs` 10 % + `liste-h` + non-FFN int8** | **2,1304** | **3,61 Mo** |
| dense 2 bits + non-FFN int8 | 2,8248 | 4,33 Mo |

**La niche du format s'élargit et se précise** : à 3,61 Mo, le listé entraîné bat le dense 2 bits
(4,33 Mo) de **0,69 bpb** — et il est plus petit ; le dense int4 (7,12 Mo) le bat de 0,24 au-dessus
de ~6 Mo. Le dense 2 bits, lui, **s'effondre** avec l'entraînement (2,82 à 6 000 pas contre 2,73 à
3 000) : la quantification basse est un très mauvais choix à cette échelle.

## 3. Le dispositif

- **Modèle** : `NativeConfig(d_model=224, n_blocks=6, n_experts=8, expert_hidden=288, top_k=2,
  kwta=0,25, window=256, thought_steps=1, early_blocks=(0,))` — **11 299 752** paramètres,
  **W = 2 304**, 4 032 listes de 230 adresses (9,98 %).
- **Entraînement** : 3 000 pas, `seq` 256, lot 32, AdamW `lr` 5e-4, `weight_decay` 0,01, gradient
  clippé à 1 ; **mêmes fenêtres** (van der Corput, même compteur) et mêmes graines pour les
  quatre variantes ; 64 Mo de train épinglé (`fae5bb73…`), validation `val.txt` (2 Mo).
- **Variables** : `libre` (aucun masque) ; `uniforme` (10 % tiré à l'init) ; `hubs` (10 % dont
  la moitié en canaux partagés + queue de Zipf, imposés à l'init) ; `taille` (dense, top-k par
  magnitude à mi-parcours, puis réentraînement à masque gelé).
- **Mesure** : bpb sur la validation épinglée (8 lots de 32 × 256), fenêtres fixes ; encodage
  `liste-h` (densité 0 = support exact) avec `tools/drvm_listes.py`, bpb relu par le décodeur du
  moteur (`tools/bpb_natif.py`).
- **GPU** : une RTX 5000, 8 min par course, 67 min pour les huit.

## 4. Contrôles négatifs

1. **Quatre supports, mêmes données** : les fenêtres sont tirées par van der Corput sur le même
   compteur, les graines d'init sont appariées — l'écart mesure le support, pas l'échantillon.
2. **Deux graines** par variante, écarts-types rapportés (0,008 à 0,010).
3. **Le déclaré contre le mesuré** : `hubs` détecte **1 380** hubs (12 groupes × 115), `uniforme` et
   `taille` **zéro** — le codec ne s'invente pas de structure.
4. **Le format ne maquille pas** : densité 0 = support exact du modèle masqué ; le bpb relu après
   décodage diffère de **2,4·10⁻⁴** (bruit), et le support décodé est bit à bit celui du modèle.
5. **Le prune → réentraînement est le contrôle du « on a tout essayé »** : il perd 0,0167 bpb
   contre le préfixe imposé, à densité égale.
6. **Le plancher est vérifié** : 656,1 bits/liste pour un plancher-hubs de 645,6 (+1,6 %) — le
   codec n'est pas complaisant.

## 5. Ce qui pourrait le rendre faux

- **3 000 pas, c'est peu** : le modèle dense est à 2,11 bpb et **n'est pas convergé** ; un modèle
  creux peut avoir besoin de plus de pas pour rattraper. Le +10,8 % est le coût **à ce budget**,
  pas une constante.
- **Une seule densité (10 %), une seule taille (11,3 M), deux graines.** La courbe 5/25 % et le
  budget de pas sont la prochaine mesure (`tools/nuit-listes.sh`, `tools/nuit-natif-listes.sh`).
- **Il manque le point du dense 3 bits** (~11,5 Mo estimé) : c'est lui qui dirait si la niche du
  format s'arrête à 10 ou à 12 Mo. Les points 2 bits et ternaire restent des quantifications
  **en mémoire** (taille estimée), pas des formats du conteneur.
- **Le reste du modèle est resté en f32** : 8,04 Mo des 9,40 Mo. Quantifié à 8 bits, le fichier
  tomberait à ~3,3 Mo et **déplacerait la niche** du format.
- **La mesure de qualité est un bpb**, pas une génération : un modèle plus petit mais mieux
  aligné peut écrire mieux à bpb égal ; le banc de génération n'a pas tourné.

## 6. Verdict

**La structure imposée gagne à l'échelle, et de peu** : le préfixe partagé est le meilleur support
à 10 % (2,3409 contre 2,3576 après coup et 2,3963 au hasard), et il divise le coût des adresses
par 1,65. **Mais 10 % de FFN coûte +10,8 % de bpb** — la parcimonie n'est pas gratuite à 11,3 M,
contrairement au banc de 575 k : elle se paie, et c'est le **budget d'entraînement** qui décide.

**Le format a une niche mesurée** : sous ~11 Mo, il bat les quantifications denses basses
(−0,41 bpb contre le 2 bits, −0,51 contre le ternaire) ; au-dessus, le dense 4 bits gagne. Ce
n'est pas « les listes sont meilleures », c'est « **les listes sont le meilleur choix quand on
veut descendre très bas** » — et le reste du modèle, resté en f32, est ce qui empêche d'y aller.

**Prochaines actions** :
1. **la courbe de densité** (5 %, 25 %) et **plus de pas** (le modèle creux rattrape-t-il ?) ;
2. **quantifier le reste du modèle** (8 bits) : c'est ce qui déplace la niche et rend le ×4,81 un
   vrai levier ;
3. **le dense 4 bits formaté** (un DRVM 4 bits) pour un Pareto exact, pas estimé ;
4. **le banc de génération** sur les deux modèles à taille égale — le bpb n'est pas l'écriture.
