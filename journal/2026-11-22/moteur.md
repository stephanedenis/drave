# 2026-11-22 — Moteur : chargement, calcul, listes, quantification

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (1)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 01:41 | `49931b79` | PORTES ROUGES — LE TERRAIN : MODELS/ N'A QUE DEUX QUANTIFICATIONS DU 0,5 B (Q4_0, Q8_0) ET UN DOSSIER VISION ; AUCUN 7 B NI 14 B LOCAL — LES DEUX PORTES SONT ROUGES PAR CONSTRUCTION DU TERRAIN, PAS PAR DÉFAUT DE CODE | `en-cours.md`, `README.md`, `memoire.md` (+5) |

## Sessions actives ce jour

- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 4.3 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `be8f61ed-3c24-4e20-9373-1cb30f8605f6` — Ternary-Bonsai-2-27B comme candidat pour Drave (début 2026-11-22 09:43, 8.4 h) → [rapport](../sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/rapport.md) · [digest](../sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/digest.md)
- `e181ce02-cd50-488a-a6be-e84b79d40dcc` — Documentation Drave avec diagrammes et implémentation (début 2026-10-31 17:40, 516.9 h) → [rapport](../sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/rapport.md) · [digest](../sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/digest.md)

## Mesures et rapports touchés

- [reports/rapport-portes-rouges.md](../../reports/rapport-portes-rouges.md)

<!-- notes -->
### 13 h 20 — A5 : la localité n'existe pas, le seuil oui

On cherchait la « structure d'ordre jamais étudiée » : une forte localité des origines et des destinations qui
rendrait les listes compactes. Mesure sur `Qwen3.8-27B` bf16 (couche 0, cinq matrices lues par **plages HTTP**,
aucun téléchargement des 55,6 Go) et sur le fichier ternaire : la meilleure fenêtre de `W` origines tient
exactement `W/n_in` de l'énergie — **2,5 · 5 · 10 · 20 · 40 · 80 %** pour 128 → 4 096 origines, la droite 45° au
dixième près. Les lignes sont **gaussiennes** (part du décile 0,444 contre **0,439** attendu), donc la
« concentration » n'est qu'une statistique d'ordre, pas une structure.

Le dé-tournement Hadamard est **exact** (aller-retour 0,0 ; matrice plantée recouvrée à corr **1,0000**, mauvaise
convention rejetée à **−0,0001**) mais ne récupère rien : la base primale est indiscernable de deux nuls, et le
résultat ne dépend pas du segment de signes. La rotation n'aide pas non plus à l'erreur ternaire (identique sur
`qkv`, **+2,2 %** sur `down`).

Ce qui reste : **le seuil ternaire est sous-optimal**. À 0,75× la moyenne|w| au lieu de 0,5×, l'erreur baisse de
**5 à 7 %** à 55 % de densité ; à erreur égale le coût tombe à **1,55 b/p contre 1,71**, soit **−9 à −13 %**.
Prochaine action : écrivain GGUF puis **PPL** contre **4,7165 ± 0,177**.

### 16 h 20 — A5 : la liste afférente est une empreinte de sens

Retour aux bases : et si les indices, ensemencés au hasard, pouvaient recevoir du sens ? Pour chaque neurone de sortie
de `lm_head`, la liste de ses connexions afférentes triées par |w| — puis le Jaccard entre listes. « Paris » ramène
Paris, paris, **巴黎**, PARIS, **Parigi**, **باريس** ; « walking » ramène walked, walks, Walk ; « music » ramène **音樂**,
**音乐**, **음악**. Sur six sondes choisies, cinq répondent — mais ce choix est un biais : la métrique automatique (16 concepts × 2-5 langues, 24 familles morphologiques) donne **12 %** de traductions dans le top-10 contre 0 % au hasard et **4,9 %** de rappel morphologique contre 0. Le signal est réel, il est faible, et la liste de 51 nombres porte surtout les variantes de surface du même mot.

Mais la structure s'arrête là : au seuil 0,12, les composantes connexes donnent une **composante géante de 878**
jetons (bourrage, mojibake, mots sans lien) — la similarité **chaîne** au lieu de **grouper** — et une paire
apparentée ne partage que 10 à 21 % de ses top-51, donc aucune fenêtre partageable. Le spectre des colonnes confirme :
**15 axes significatifs** (bord de Marchenko-Pastur 4,00, λ₁ 40,4) mais **2 % de la variance**. Et pas d'espace
d'indices global : les couches 15-47 partagent leur profil de colonnes (r = 0,90 à 0,97), la **tête de sortie est non
corrélée** (r = +0,009 avec la couche 31). La rotation du format ternaire aplatit ce profil (CV 0,1175 → 0,0215).

Conclusion : le sens se lit dans les listes, il ne compacte pas les poids. Deux usages à séparer — l'index sémantique
pour l'observabilité, la compaction pour les octets, et elle est bornée ailleurs (seuil ternaire).

### 18 h 45 — A5 : ce que vaut un ordre « signifiant »

Dernière question du cycle : réorganiser les adresses pour optimiser les listes. Coût mesuré par l'entropie des écarts
(codage optimal) sur `up_proj` L31 : à toutes les densités de masque (1 % à 60 %), le codage par écarts est **au
plancher d'entropie à 0,3 % près**, et l'ordre par norme de colonne (les canaux massifs d'abord) est celui qui
l'atteint — gain **−0,1 à −1,9 %**. Sur les listes efférentes de la tête, l'ordre des jetons déduit de leurs trois
afférences dominantes donne **−2,4 %** (688 → 677 bits).

Au passage, une correction : ma première mesure annonçait 12-14 % avec `Σ log₂(écart)`, qui **sous-estime** la longueur
du code. Le vrai gain d'un ordre signifiant est de **0 à 2,5 %**.

Le levier n'est donc pas l'ordre, c'est la **représentation** : à 40 % de densité, un masque à écarts (4 975 bits) +
les signes (2 048) + les échelles (640) = **7 663 bits** contre **8 756** pour le ternaire dense, soit **−12,5 % à
erreur de reconstruction égale** (0,4622 contre 0,4585).

Trois commits pour ce cycle : `99a5a436` (les deux axes), `a2c18ef8` (l'état), et celui-ci.

### 19 h 20 — A5 clos : le rapport final, et ce qui reste

Le chantier ouvert le matin se ferme sur un rapport : [Bonsai ternaire — rapport final](../../reports/rapport-final-bonsai-ternaire.md).
Quatre impasses mesurées (pas de localité d'ordre, le dé-tournement ne récupère rien, l'ordre ne gagne que 0-2,4 %, pas
d'espace d'indices global), deux gains réels (seuil ternaire −9 à −13 %, masque à 40 % −12,5 % à erreur égale, à valider
en PPL), et quatre erreurs attrapées par les contrôles (la métrique `Σ log₂`, les six sondes choisies, le groupement par
blocs, le GPU évité à tort).

**La leçon qui ouvre la suite** : la structure doit être étudiée **avant** la quantification. Le programme suivant est
donc un **grand modèle non quantifié** et des **élagages topologiques** — magnitude, structuré, support avec repousse,
et topologique (hubs, communautés, centralité) — avec deux contrôles obligatoires : l'élagage aléatoire à densité égale,
et un contrôle de **coût** (un élagage qui ne réduit pas l'entropie du masque n'est pas un gain Drave).


### 23/11, 8 h 20 — A6 : la topologie des 64 couches

Campagne statique sur le bf16 (lecture par plages, 4 096 lignes par matrice) : 64 couches × 3 matrices, plus le
fichier ternaire en parallèle (16 processus). La concentration de la co-occurrence des connexions fortes **croît avec
la profondeur** (r = +0,52) et culmine aux couches 55-63 — la 63 à **272,7** contre 125,5 au minimum. Les **hubs
n'apparaissent que dans le dernier tiers** (9 à la 63, 12 à la 57), les projections d'attention sont plus structurées
que le GDN (150,5 contre 141,1), et le **FFN est plat partout** (126,4 ± 4) — le contrôle interne tient.

Le format ternaire **détruit** cette topologie : corrélation de seulement **+0,42** entre les deux, et les hubs
tombent à **zéro** (9 → 0 à la couche 63). Une quantification Drave qui préserve hubs et profils de colonnes est donc
justifiée par un chiffre.

Suite : la modularité des 12 couches structurées, puis les cinq familles d'élagage à trois densités.


### 23/11 — A6 : la modularité, réelle mais faible

Co-occurrence exacte (top-51, 5120²) sur les 12 couches les plus structurées, partition des dimensions par k-moyennes
dans la projection, 120 partitions aléatoires comme nul : Q de **+0,0046 à +0,0387**, z de **+58 à +410**. La
structure communautaire est donc statistiquement certaine et **pratiquement faible** (une communauté franche se lit
au-delà de 0,3). Le FFN reste le plus bas et sert de contrôle. Conséquence pour les dérivés : l'élagage « par
communautés » doit être comparé à la magnitude **à bits égaux**, pas proclamé.


### 23/11 — A6 : la campagne de dérivés et la Pareto

12 couches × 3 matrices × 5 familles × 3 densités, statique. **Aux budgets serrés, les familles structurées
gagnent** : à erreur ≈ 0,72, les hubs (colonnes entières) coûtent **3 972 bits** contre ≈ 5 700 pour la magnitude ;
à 0,63, le conscient-du-coût coûte 5 113 contre 5 714. **Aux budgets larges, la magnitude est seule** (0,470 à
8 172 bits, aucune famille structurée n'y arrive). Et le **conscient-du-coût domine le structuré naïf partout**
(2 638 contre 5 088 à 20 %) : choisir des positions regroupées dans l'ordre par norme paie à masse égale.
Le contrôle aléatoire est le plus mauvais partout.


### 23/11 — A6 : la segmentation par profils positifs et négatifs

Le bon cadre (restructurer, pas compresser) : profils ternaires par neurone (top-q % positif, bas-20 % négatif),
groupement par accord de profils, balayage des seuils, **8 couches × 3 matrices sur GPU** (torch, 2 × RTX 5000).

**Pas de groupes partagés.** À q+ = 1 %, 174 groupes de taille médiane 2 couvrent 72 % (chaînage) avec un partage |union|/Σ = **0,95** ; à q+ = 5-20 % et seuil 0,05, **un seul groupe** couvre 100 % (chaînage classique) ; au seuil
0,15, 47 groupes de taille 2, partage 0,86. Le **noyau négatif** (intersection des bas-20 %) est à **4 %**. Autrement
dit : chaque neurone a son jeu de connexions **privé**, en positif comme en négatif.

C'est la cinquième mesure indépendante qui dit la même chose. La segmentation que la vision demande n'existe pas dans
ce modèle : elle doit être **produite** (quantification structurée à groupes imposés, ou entraînement avec un objectif
de localité), et les architectures d'élagage devront être testées **sur ces groupes imposés**, avec le coût de qualité
comme mesure.


### 23/11 — la théorie des deux entropies

Le dossier des mesures se referme sur une distinction qui vaut mieux que les chiffres : **l'entropie alignée sur les
axes** (support, blocs, adresses, listes) est un **artefact** — la symétrie de permutation interdit à l'ordre d'être
appris, l'init gaussienne et la décroissance maintiennent la distribution, et la rotation du format ternaire blanchit
ce qui restait. **L'entropie spectrale** (le Gram, le rang) est la **fonction**, forcée par la donnée (la
superposition). Trois régimes en découlent : **exploiter** la géométrie existante (coût nul), **imposer** une structure
alignée (coût de qualité à mesurer), **chercher** dans un modèle entraîné (nul, clos).

Théorie dans `docs/theorie/deux-entropies.md` ; les quatre programmes A/B/N/R sont réajustés dans la roadmap — c'est le
natif qui hérite du plus gros changement : la structure s'impose dès l'init, elle ne se compresse pas après coup.

<!-- /notes -->
