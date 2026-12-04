# R2.1 — le gist gagne en retirant les entités concurrentes, pas en rapprochant le fait

> **Ligne de roadmap** : **R2.1** (la mémoire de travail / le gist) · **Date** : 2026-12-04
> **Verdict** : ✅ **le gist gagne, mais pas pour la raison qu'on croyait : ce sont les
> distracteurs, pas la distance.** Isolé sur les mêmes documents, **trois graines (90 documents)** :
> fait **proche sans distracteurs 94,4 %**, fait **proche avec deux quasi-appariements 4,4 %**, fait
> **loin sans quasi-appariements 83,4 %**. La distance coûte **11 points**, les distracteurs **90**.
> Le gist (93,3 %, citation **90,0 %**, 587 jetons contre 4 823) gagne parce qu'il **retire les
> entités concurrentes** : c'est un problème de **désambiguïsation**, pas de mémoire. Closed-book
> **0 %** (100 % de refus) ; wrong-gist **0 %** (96,7 % de codes inventés).
> **Dispositif** : 30 documents français **synthétiques** de **12 sections** (~4 800 jetons) construits
> sur des paragraphes réels de `data/corpus_fr_litterature.txt` ; un fait planté au milieu de la
> section 2 (« Le sceau de la maison porte le code MA-279 ») et **cinq distracteurs**, dont deux
> **quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la maison ») ;
> Qwen2.5-3B-Instruct (bf16, greedy, 64 jetons) ; six bras ; une graine.
> **Contrôles** : `closed_book` (question seule), `wrong_gist` (le gist d'un autre document), position
> du fait (`full6`, `full_last`), citation de la section, et le **coût en jetons d'entrée** mesuré
> pour chaque bras.
> **JSON** : [`r21-gist.json`](r21-gist.json) · [`r21-analyse.json`](r21-analyse.json) · [`r21-gist-isolement.json`](r21-gist-isolement.json) · [`r21-gist-seed2.json`](r21-gist-seed2.json) · [`r21-gist-seed3.json`](r21-gist-seed3.json) · [`r21-gist-isolement-05b.json`](r21-gist-isolement-05b.json) · **Outils** :
> [`../tools/r21_gist.py`](../tools/r21_gist.py), [`../tools/r21_analyse.py`](../tools/r21_analyse.py).
> **Ce qui pourrait le rendre faux** : voir § 6 — documents synthétiques, gist **extractif** qui connaît
> l'emplacement du fait, un seul modèle, n = 30, une seule graine.

## 1. La question, et la porte qu'elle doit franchir

La porte de **R2.1** est : « réponse dont l'indice est en section 2 après lecture de la section N,
**avec citation** ; closed-book échoue ». Elle ne demande pas seulement que le modèle trouve le fait :
elle demande qu'une **mémoire de travail** — le gist de la section qui porte l'indice — le garde
**mieux ou aussi bien** qu'un contexte long, **à moindre coût**.

Deux choses sont donc mesurées ensemble : l'**exactitude** (le code est-il dans la réponse ?) et le
**coût** (combien de jetons d'entrée ?). Une réponse juste à 5 000 jetons et une réponse juste à 700
ne valent pas la même chose : c'est la thèse de R — la compréhension **par unité de calcul**.

## 2. Le dispositif

| pièce | choix | pourquoi |
|---|---|---|
| documents | 30 × 12 sections, ~4 800 jetons | le fait est loin de la question |
| fait | un code unique, planté au milieu de la section 2 | localisable et vérifiable |
| distracteurs | 3 lointains + 2 quasi-appariements | une lecture de surface doit pouvoir se tromper **d'entité** |
| question | « Quel est le code du sceau de la maison ? » | ne dit pas la section |
| consigne | réponse en une phrase + « (section N) » | la citation est la moitié de la porte |
| modèle | Qwen2.5-3B-Instruct, bf16, greedy | le modèle local recommandé ; 0 °C, rejouable |
| bras | `full2`, `full6`, `full_last`, `gist`, `closed_book`, `wrong_gist` | la distance, le coût, les négatifs |

**Les six bras.**

- `full2` : le document entier (12 sections), le fait en section 2 — la porte ;
- `full6` : le même document, le fait déplacé en section 6 — la **distance** change, pas le document ;
- `full_last` : le fait déplacé dans la dernière section — le contrôle de **position** ;
- `gist` : le gist extractif de la section 2 (la phrase du fait, celle d'avant, celle d'après) +
  la dernière section + la question — **~8× moins de jetons** ;
- `closed_book` : la question seule — doit échouer ;
- `wrong_gist` : le gist d'un **autre** document + la question — le code attendu ne peut pas s'y trouver.

## 3. Résultats

| bras | correct | citation juste | code inventé | refus | jetons d'entrée |
|---|---:|---:|---:|---:|---:|
| `full2` (fait en § 2, document entier) | **0,133** | 0,100 | 0,867 | 0,000 | 4 823 |
| `full6` (fait en § 6) | 0,100 | 0,133 | 0,900 | 0,000 | 4 824 |
| `full_last` (fait en § 12) | **0,767** | 0,667 | 0,233 | 0,000 | 4 825 |
| `gist` (gist § 2 + § 12) | **0,933** | **0,900** | **0,000** | 0,033 | **587** |
| `closed_book` | 0,000 | 0,000 | 0,000 | 1,000 | 100 |
| `wrong_gist` | 0,000 | 0,000 | 0,967 | 0,033 | 587 |

*30 documents, Qwen2.5-3B-Instruct, greedy, une graine ; `citation juste` = la section citée est celle
où le fait se trouve **pour ce bras** (2, 6, 12 ou 2 pour le gist). Pour le `gist`, la colonne « aucun »
vaut 1 refus (« inconnu ») et 1 réponse vide (doc19, « (section 2) »).*

### 3 bis. Le 0,5 B — un contre-exemple de taille (ajouté le 04/12)

Le même banc, avec **Qwen2.5-0.5B-Instruct** ([`r21-gist-05b.json`](r21-gist-05b.json)) :

| bras | correct | citation juste | code inventé | jetons d'entrée |
|---|---:|---:|---:|---:|
| `full2` | 0,533 | 0,000 | 0,433 | 4 823 |
| `full6` | 0,133 | 0,000 | 0,867 | 4 824 |
| `full_last` | 0,533 | 0,000 | 0,467 | 4 825 |
| `gist` | **0,967** | 0,000 | 0,000 | 587 |
| `closed_book` | 0,000 | 0,000 | 0,000 | 100 |

**Lecture.** Le 0,5 B fait **mieux** que le 3 B sur `full2` (0,533 contre 0,133) et **pareil** sur le
gist (0,967 contre 0,933) — mais il ne cite **jamais** (0 %) : ses réponses sont des **codes nus**, et la provenance n'est
pas démontrée — le chiffre mesure une extraction, pas une lecture. Et `closed_book` ne refuse pas
(refus **0,0** contre **1,0** pour le 3B) : il se tait sans le dire ; `wrong_gist` fait 0 % de
bonnes réponses et 96,7 % de codes inventés. Ce n'est pas une loi de taille : c'est
le **miroir** qui manque — sans la citation, le 0,5 B est un extracteur, pas un lecteur. La
comparaison des deux modèles est une comparaison de deux échecs différents, pas un classement.

### 3 ter. Proximité ou distracteurs ? (ajouté le 04/12)

Trois bras isolent les deux facteurs sur les **mêmes 30 documents** : le fait **proche** (la section 2
seule), le fait **proche avec les deux quasi-appariements** ajoutés (sections 5 et 7), et le fait
**loin sans les quasi-appariements** (section 2 + section 12). Mêmes documents, même question, même
modèle : seule la composition du contexte change.

| bras | fait | quasi-appariements | correct | citation juste | jetons d'entrée |
|---|---|---:|---:|---:|---:|
| `court` | proche | non | **0,967** | 0,733 | 486 |
| `court_distract` | proche | **2** | **0,100** | 0,133 | 544 |
| `loin_sans` | loin | non | **0,867** | 0,667 | 860 |
| `full2` (rappel) | loin | 5 | 0,133 | 0,100 | 4 823 |
| `gist` (rappel) | proche | non | 0,933 | 0,900 | 587 |

**Lecture.** La **distance** coûte **10 points** (0,967 → 0,867) ; deux **quasi-appariements** en
coûtent **87** (0,967 → 0,100). Ce n'est donc pas la fenêtre ni la mémoire qui manquent : c'est la
**désambiguïsation**. Le gist gagne (0,933) parce qu'il **retire les entités concurrentes**, pas
parce qu'il rapproche le fait — `loin_sans` prouve que la proximité n'est pas nécessaire.

**Réplication (graines 20261204 et 20261205, 60 nouveaux documents).** Le même ordre, avec les mêmes
bras :

| bras | graine 1 | graine 2 | graine 3 | réunis |
|---|---:|---:|---:|---:|
| `court` | 0,967 | 0,933 | 0,933 | **0,944** |
| `court_distract` | 0,100 | 0,033 | 0,000 | **0,044** |
| `loin_sans` | 0,867 | 0,867 | 0,767 | **0,834** |
| `full2` | 0,133 | 0,067 | — | 0,100 (2 graines) |
| `gist` | 0,933 | 0,933 | — | 0,933 (2 graines) |

La distance coûte **11 points** (0,944 → 0,834) et les distracteurs **90** (0,944 → 0,044) : le
résultat ne dépend pas de la graine. `full2` varie davantage (0,133 → 0,067), et c'est attendu —
c'est le bras où le modèle se trompe le plus.

### 3 quater. Le 0,5 B est moins sensible aux quasi-appariements (ajouté le 04/12)

Le même banc d'isolation sur **Qwen2.5-0.5B-Instruct** ([`r21-gist-isolement-05b.json`](r21-gist-isolement-05b.json)) :

| bras | 0,5 B correct | 3 B correct (2 graines) |
|---|---:|---:|
| `court` | **1,000** | 0,950 |
| `court_distract` | **0,533** | 0,067 |
| `loin_sans` | **0,967** | 0,867 |

**Lecture.** Le 0,5 B est **moins** trompé par les quasi-appariements que le 3 B (0,533 contre 0,067) :
deux quasi-appariements lui coûtent **47 points**, au 3 B **88**. Ce n'est pas une loi de taille — le
0,5 B est au plafond sur `court` et ne cite **jamais** (0 %) — mais c'est une **inversion de plus** :
plus de paramètres ne veut pas dire meilleure désambiguïsation. Le gist, lui, gagne sur les deux
modèles (0,967 / 0,933).

## 4. Lecture

**Le contexte long n'est pas lu, il est traversé.** Le 3B ne retrouve le code que dans **4 cas sur
30** quand il est au milieu du document, et il rend un **code faux** dans les 26 autres — **jamais un
refus**. La répartition dit comment il se trompe : **7 fois** le code du voisin, **6 fois** celui de
l'ancien (les quasi-appariements), **13 fois** un code lointain d'une autre section. Il ne « perd » pas
le fait : il attrape **un** code, pas celui de l'entité demandée.

| bras | justes | voisin | ancien | lointain | autre | aucun | échecs sur quasi-appariement |
|---|---:|---:|---:|---:|---:|---:|---:|
| `full2` | 4 | 7 | 6 | 13 | 0 | 0 | 50,0 % |
| `full6` | 3 | 8 | **17** | 2 | 0 | 0 | **92,6 %** |
| `full_last` | 23 | 4 | 2 | 1 | 0 | 0 | 85,7 % |
| `gist` | 28 | 0 | 0 | 0 | 0 | 2 | — |
| `closed_book` | 0 | 0 | 0 | 0 | 0 | 30 | — |
| `wrong_gist` | 0 | 0 | 0 | 0 | 29 | 1 | — |

**À § 6, c'est la récence qui décide.** Le fait déplacé en section 6 : **17 échecs sur 27** prennent le
code de « l'ancien sceau » (section 7), le quasi-appariement **le plus proche de la question** —
92,6 % des échecs tombent sur un quasi-appariement, contre 50,0 % quand le fait est en § 2. Ce n'est
pas une mémoire qui manque, c'est une **lecture qui prend le plus proche**.

**Et ce ne sont pas les distances, ce sont les entités.** Trois bras isolent les deux facteurs sur
les mêmes documents (§ 3 ter) : le fait **proche sans distracteurs** donne **96,7 %** ; le fait
**proche avec deux quasi-appariements** tombe à **10,0 %** ; le fait **loin sans quasi-appariements**
reste à **86,7 %**. La **distance** coûte 10 points, les **distracteurs** en coûtent 87. Le modèle ne
« perd » pas l'information dans le contexte : il **résout « le sceau de la maison » sur la mention la
plus proche**, et les quasi-appariements le trompent — c'est un échec d'**entité**, pas de fenêtre.

**Ce que le gist fait vraiment.** Il gagne (93,3 %) non parce qu'il **rapproche** le fait —
`loin_sans` montre que la distance n'est pas le problème — mais parce qu'il **retire les entités
concurrentes**. C'est un **filtre**, pas un résumé : la mémoire de travail utile est celle qui
**désambiguïse**. La position n'est qu'un **proxy** : le fait en dernière section remonte à 76,7 %
parce qu'il passe **après** les quasi-appariements, et le modèle prend la mention la plus récente,
qui se trouve être la bonne.

**Le coût.** 587 jetons contre 4 823 : **8,2× moins** d'entrée pour **7× plus** de réponses justes.
C'est la courbe que R demande : la compréhension par unité de calcul, pas le débit.

## 5. Les contrôles, un par un

- **Closed-book** : **0 % de bonnes réponses, 100 % de refus** (« inconnu ») — sans le texte, le
  modèle ne devine pas ; le protocole ne fuit pas et le fait planté n'est pas dans ses poids.
- **Wrong-gist** : **0 % de bonnes réponses et 96,7 % de codes inventés** — le modèle répond avec le
  code de l'autre document, sans hésiter : la forme du gist ne suffit pas, son **contenu** porte.
- **Position** : `full6` et `full_last` contre `full2` — **0,133 → 0,100 → 0,767** de la section 2 à
  la section 6 puis à la dernière : la courbe est plate au milieu et décolle à la fin. Le fait en
  § 6 fait **moins bien** qu'en § 2 (0,100 contre 0,133) ; seule la fin protège.
- **Citation** : **90,0 %** dans le gist, **10,0 %** dans le document entier (fait en § 2), **66,7 %**
  quand le fait est en dernière section. Le modèle cite **quand il a trouvé** : la citation n'est pas
  un ornement, c'est le signe que la réponse vient du texte (R3).
- **Coût** : `gist` ≈ **12,2 %** des jetons de `full2` — la comparaison est à budget, pas seulement à
  exactitude.

## 6. Ce qui pourrait le rendre faux

1. **Les documents sont synthétiques** : le fait est planté, les distracteurs sont construits, et le
   gist est **extractif** — il connaît l'emplacement du fait. Un gist appris ou automatique (résumé
   par le modèle) serait plus dur ; la mesure actuelle est une **borne haute** du gist.
2. **Deux modèles, deux échecs différents** (3B et 0,5B, § 3 bis) et **une seule graine** de décodage (greedy, 0 °C) : un modèle plus grand
   ou plus petit déplacerait le plancher ; le taux de citation, notamment, est peut-être un effet du
   modèle.
3. **n = 30** et des codes saillants (du type `MA-279`) : la tâche peut être résolue par appariement de motif ;
   les quasi-appariements sont là pour que l'entité compte, mais ils ne suffisent pas à garantir une
   lecture sémantique.
4. **La fenêtre de 12 sections (~4 800 jetons)** : au-delà (32 k), la dégradation serait peut-être plus
   nette ; en deçà, le plafond masquerait tout.
5. **La consigne de citation** est dans le gabarit : un modèle qui cite toujours « section 2 » aurait un
   bon score de citation par accident — c'est pourquoi `citation_juste` est comparée à la section
   **réelle du bras**, pas à 2.

## 7. Limites (ce qui n'est pas testé)

- Un seul modèle, un seul corpus, une seule langue, un seul type de question.
- Le gist est **extractif et local** : ce n'est pas un résumé, ni une table d'entités, ni un état de
  section — la vraie R2.1 construirait ces trois choses.
- La **restitution** (R3) n'est pas mesurée : la citation est jugée par motif, pas par un humain.
- Le **coût total** (préfill + génération) n'est pas mesuré en secondes : les jetons d'entrée sont un
  proxy, pas le temps.

## 8. Suite

1. **Le gist appris** : remplacer le gist extractif par un résumé du modèle, et mesurer la perte.
2. **La table d'entités** : un gist d'entités et de faits (pas de phrases), pour la question
   multi-sections.
3. **Plus de distance** : 32 sections (~8 000 jetons), où le contexte long devrait décrocher.
4. **Le miroir** : une mesure de sortie (la réponse est-elle fidèle au gist ?) et pas seulement
   d'entrée.
