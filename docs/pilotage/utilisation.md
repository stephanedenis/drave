# UTILISER DRAVE — la vision, la recherche, et le plan vers le quotidien

> **Écrit le 28/11**, en réponse à la question d'ensemble : « où en est Drave, qu'est-ce que la recherche a établi,
> et comment l'utiliser vraiment au quotidien ? » Ce document **résume** (la [vision](../theorie/vision.md), les
> [résultats](../../reports/README.md), l'[état](en-cours.md)) et **propose un plan** ; il ne remplace ni la
> roadmap ni les fiches. Règle de lecture : ✅ = mesuré et utilisable ; 🔬 = en cours ; ❌ = manque constaté, avec
> son coût. Les chiffres sont ceux des fiches citées, au 28/11.

## 1. La vision en une page

**Drave est un bus d'événements pour l'IA.** Une activation n'est pas une case dans une matrice, c'est un **fait**
(« le neurone 2 539 de la couche 23 a valu 27,8 »), regroupé en **listes valuées poussées** vers ses lecteurs. Le
coût suit l'**activité**, pas la taille du modèle ; le modèle devient **observable**, **décomposable**,
**répartissable** et **rejouable**.

**La thèse : la structure bat la taille.** Un pont linéaire, une grille de conversion, un routage de blocs valent
mieux que des paramètres ajoutés. La mesure a tranché plusieurs fois : la sonde est **plate dès 1,5 B**, le pont
**plafonne à 0,87**, le 14 B est **dernier** à profondeur fixe (0,4833).

**Deux programmes, un seul projet** : le **moteur** (le bus, les blocs, les formats, le rejeu, les portes) et
l'**intelligence** (la langue d'abord, la pensée ensuite). L'ordre est strict dans l'intelligence — on ne bâtit pas
la pensée sur une entrée-sortie qui n'est pas fiable — mais le moteur avance en parallèle, et c'est lui qui rend
l'intelligence **observable**.

**Le trajet d'un texte** : la **surface** (les octets, les mots) → la **RSN** (des faits structurés, lisibles par
un bloc classique comme par un bloc neuronal) → la **pensée** itère sur la RSN → la sortie refait le trajet
inverse, et le **miroir** valide que ce qui sort correspond à ce qui est entré (la fluidité n'est pas la fidélité).

**L'hybridation est le point, pas un détail.** Là où le classique est plus fiable — une opération exacte, une
recherche exhaustive, une règle —, il est un **bloc classique** à part entière, branché sur le même bus ; là où
l'intuition aide, un **bloc neuronal**. Le bus fournit le contrat, la trace et la mesure.

## 2. Ce que la recherche a établi

### 2.1 Le moteur (A) — il est mature

Le format **DRVM** transporte le graphe (en-tête, index, poids, routes) ; la **trace** et le **rejeu** mesurent le
même événement ; la **consolidation** des activations est **÷886**/**÷355**, exacte ; le **dp4a** est **vivant**
(`.s32.s32`, ×1,2–1,3, exact) ; le **codec des listes** (`liste-h`) fait **×4,81** (Huffman ×2,10, préfixe −38 %) ;
le placement lit **7,0 Go/s** en bande (A2.6) ; le **croisement sparse/dense** est mesuré à **~22 %** de densité —
en dessous les listes gagnent, au-dessus le dense. Les deux chemins restent, la mesure choisit.

### 2.2 L'intelligence (B) — la langue tient, la pensée cherche

Le **bloc langue** : **398 langues à 0,9687**, script 1,0, quatre modes 0,9309/0,8226/0,8784, fusion **0,9954** ;
le **tagger** 402 **0,9643**, H50 **0,8607**, le lot 612 **0,9572** (+9,47). La **chaîne sémantique** B13 :
**183/183 portes**, gold neuronal POS **0,9415**. La **pensée** : le décodeur est levé (32,5 vs 26,7) mais le `z`
ne porte que 1,5–2,6 points ; la **pensée silencieuse** existe (elle bat le jeton) mais la boucle est expansive.

### 2.3 Le natif (N) et les trois mondes (N6) — le cœur de la session

**Le natif `drave-n0-rope`** : **34,3 M** paramètres (6 blocs, `d_model` 384, 4 têtes, MoE 8 experts top-2, k-WTA
0,25, fenêtre 1 024, vocabulaire 256 octets), entraîné **30 000** pas sur **1,017 Go** en **13 331 s CPU** ; PPL
val **2,4038** ; fenêtre 1 024 : **2,4759 / 2,4373** ; la porte propre reste à 2,7856. Ses **limites** sont
mesurées : le seuil de capacité (9,23–9,96 M), le négatif à 30 langues, la consigne courte **24/24 vus, 0/4
tenus**.

**L'écart avec Panini-Nipada** (27/11) : la V14 est **aveugle à l'ordre** (ratio **0,000**), le `z` porte l'ordre
(0,94–1,05) mais **ne sépare pas le non-sens** (0,86–0,95), le codec DTP a le **même WER** sur des positions
mélangées (5/5), et il faut **4 548 paramètres par mot** de lexique. **Conclusion : le natif est un petit modèle
de langue, pas un moteur sémantique ; les atomes sont dans les mots, pas dans l'état.**

**Les trois mondes (N6)** : le **corps RSN** a deux identités (le **sac** invariant 8/8, l'**ordre** 8/8, le hash
8/8) et **12 refus** nommés ; le statut **Ł3** à **τ = 0,01** (calibré : 5,76 % de faux vrais sous 0,005, 0 au-delà
de 0,02) ; le **bloc de preuve** 42/42, 36/36 altérés rejetés, rejeu 42/42 (4,27 ms) ; la **composition exécutée**
8/8 (un texte → M → F → N ; sur la DUDH : article 1 vrai 12/inconnu 1/faux 1, article 3 vrai 9/inconnu 5/faux
0). **Le lexique français consolidé** : 30 000 paires, couverture **90,4 %**, corr. **0,342** (5 folds), le ridge
λ=1 **0,0141** (**84×** le hasard, permutation **p 0,032**), transfert Verne **0,220** contre 0,067 (68 % de
couverture), artefact **0,86 Mo** (float16, sha256, Ȳ, refus) — **le lexique est le gagnant, pas le chef du
natif** (le MLP torch sur la lecture `mots` : 0,0209, corr +0,088 ; la lecture par token : négative).

**La parité Rust** : `drave-core` est std-seul et porte le **SHA-256** (4/4 NIST), le **JSON canonique**, le
**grand entier** (11 et 32 chiffres), les **11 codes** de refus (12/12 cas identiques au codec Python), la **porte**
6/6 ; l'option `--rsn` valide **avant** tout chargement.

### 2.4 Le lecteur (R), les structures (S), la langue (L), les données (D)

La **restitution** v3 : gold S **144/144**, rôles **18/18** ; la **famille** 66,1 % (sœurs 0,619 vs 0,0445) ; les
**structures** v7 : 61/61 types, 56 tests ; l'**UDHR 418/438** ; les **données** : 10 corpus texte intégral
(20,53 M articles, 81,2 Go), 1 927 PDF, 3 384 documents.

### 2.5 Le coût — deux usages, deux prix

**149,03 $** de DSH (l'agent) contre **0,148 $** de professeur — **1 005×** ; 60 % au plein tarif, 56 % en lecture
de cache ; la borne haute **169,41 $**. Le **local** (Qwen3-30B-A3B) : **5/5** outils, **0,42 s** contre **1,34 s**
(3,2×), **0 $**. 

## 3. Ce qui s'utilise aujourd'hui — les commandes

| quoi | la commande | l'état |
|---|---|---|
| **parler au modèle** | `python3 tools/chat.py` (REPL, 0,5 B) | ✅ mais la qualité du 0,5 B est faible (il hallucine) |
| **mesurer un modèle** | `./drave-core/target/release/drave MODELE.gguf --ppl TEXTE.txt --limit 1024` | ✅ PPL, paires poids × activation, temps |
| **inspecter un DRVM** | `./drave-core/target/release/drave --drvm-inspect MODELE.drvm` | ✅ en-tête, graphe, tenseurs |
| **signer / vérifier une RSN** | `python3 tools/drave_quotidien.py sign TEXTE --langue fr\|en` ; `python3 tools/drave_quotidien.py verify DOC.rsn.json` | ✅ 12 refus, les deux codecs d'accord, code 3 |
| **composer les trois mondes** | `python3 tools/drave_quotidien.py compose TEXTE` | ✅ un texte → M → F → N, 5/5 cohérence |
| **chercher par le sens** | `python3 tools/drave_quotidien.py search DOSSIER "requête"` | ✅ le cosinus des degrés (article 1 fr : 1,000 contre −0,153) |
| **le lexique français** | `python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json` | ✅ artefact, 5 folds, transfert |
| **les portes** | `bash tools/toutes-les-portes.sh` | ✅ 96 portes, 94/2 tolérées |
| **la documentation** | docwatch, `http://127.0.0.1:8771/drave/` | ✅ la page vivante et les fiches |

**Ce que cela ne fait pas encore** : répondre avec la qualité d'un 3–7 B ; servir une API HTTP ; signer un dossier
entier automatiquement ; penser sans verbaliser ; voir une image de bout en bout.

## 4. L'utilisation potentielle — six usages réels

1. **L'assistant local** — le chat frugal (0,5 B aujourd'hui, 3–7 B demain), **0 $**, **hors ligne**, la vie privée
   par construction. 
2. **Les documents sémantiques** — la **RSN** : le corps **exact** (le sac, l'ordre), l'**annotation floue** (les
   degrés, le statut Ł3, l'inconnu), la **trace**. Un document qu'on peut **vérifier** (le hash, le produit), pas
   seulement lire. L'usage : l'archivage, le juridique, la chaîne de preuve.
3. **La vérification** — le produit de premiers et le hash : deux identités, douze refus, une porte. Un
   document altéré est **refusé** (`RSN_HASH`), et le refus est **nommé**. L'usage : l'intégrité d'une archive, la
   comparaison de versions.
4. **Le poste frugal** — le CPU, le MoE, les 34,3 M, le DRVM : un moteur qui tourne **sans GPU** et dont le coût
   suit l'activité. L'usage : la machine modeste, le bord, l'embarqué.
5. **La composition** — un texte → les **atomes** (avec les statuts vrai/inconnu/faux) → la **porte**. L'usage :
   l'analyse d'un texte par les trois mondes, l'audit d'une traduction, la mesure de la couverture.
6. **L'observabilité** — la trace, le diff **par couche**, le rejeu. L'usage : savoir **où** un calcul diverge,
   comparer deux versions, diagnostiquer.

## 5. Le plan vers le quotidien — quatre phases

**Les principes** : l'ordre est la **valeur** et les **dépendances**, jamais une date ; chaque phase a une
**mesure** et un **critère de sortie** ; le local d'abord ; le **mesuré** avant le raconté ; les négatifs sont
écrits.

### Phase 0 — le socle (les jours qui viennent)

**Objectif** : une commande unique, un modèle qui répond, des documents qu'on signe.

| action | la commande / le livrable | le critère |
|---|---|---|
| un **CLI `drave`** qui expose l'existant | ✅ **fait le 28/11** : `tools/drave_quotidien.py` (`sign`, `verify`, `compose`, `search`, `chat`, `serve`) | les sous-commandes testées : sign en/fr, verify (deux codecs), compose (5/5), search (1,000) |
| **`--aide` et `--silence`** dans le moteur | deux drapeaux, la reconstruction, la passe | la commande se découvre sans lire la source |
| un **modèle 3–7 B** | le télécharger (quantifié), le tester avec `chat.py` | 10 questions, les réponses tiennent |
| **le premier lot signé** | ✅ **fait le 29/11** : **100** documents (DUDH + Verne) → la RSN → les deux codecs | 100/100 vérifiés, 5/5 corrompus refusés ; couverture 0,41 en / 0,77 fr |

**La première action** : ✅ **faite le 28/11** — `tools/drave_quotidien.py` (les six sous-commandes) ; la suite de la phase 0 :
les **100 documents** signés et le modèle 3–7 B.

### Phase 1 — la boucle documentaire (les semaines)

**Objectif** : un dossier vivant où chaque document est **signé**, **annoté**, **retrouvable**, **vérifiable**.

- Un **observateur de dossier** : chaque fichier nouveau → le corps RSN (les mots, l'ordre, les niveaux) + la
  **signature** (le produit, le hash) + l'**annotation** (les degrés, le statut, l'inconnu) + la **trace**.
- Un **index** : la recherche par les atomes, les statuts, les degrés ; la comparaison de deux versions (le diff
  nommé).
- La **vérification** : `drave verify` sur le dossier ; un rapport des refus (les 12 codes).
- La **mesure** : 1 000 documents, le temps de signature, les erreurs détectées, les faux refus.
- **Le critère de sortie** : un dossier réel (les documents personnels ou juridiques) que l'on **ouvre, vérifie et
  interroge** sans le code.

### Phase 2 — le modèle au service du sens (les mois)

**Objectif** : que le modèle **ajoute** au lexique, pas qu'il le remplace.

- **Le lexique dans la composition** : `compose_sens` lit l'artefact (0,86 Mo) et le ridge (0,0141) ; la
  couverture et les statuts sont mesurés sur les documents de la phase 1.
- **Le 3–7 B** : le chat de qualité, le français, le multilingue (les 398 langues du bloc langue).
- **Le natif plus grand** (le palier 1, 100–150 M, 3–6 Go) : si et seulement si le lecteur (R) et la porte propre
  le justifient ; N5 reste **gelé** tant que R11 n'a pas tranché.
- **La mesure** : la corr. du lexique sur les documents réels, la composition (les statuts), le transfert.

### Phase 3 — le produit (les trimestres)

**Objectif** : un service utilisable par d'autres, pas seulement par l'auteur.

- Le **serveur d'inférence** (`drave serve`, HTTP), le contrat d'API, la file.
- La **privacy** : le local par défaut, le réseau local, la clé.
- La **mesure du quotidien** : les tâches, le temps gagné, les erreurs attrapées, les documents signés.
- **Le critère de sortie** : une semaine d'usage réel, les chiffres dans le journal.

### La mesure du quotidien

Chaque jour : les **tâches** (le document signé, la question posée, la vérification), le **temps** (la signature,
la recherche), les **erreurs** (les refus justes, les faux refus), et **ce qui a manqué** (le modèle, la commande).
Chaque semaine : la revue — ce qui a servi, ce qui n'a pas servi, la prochaine action. **C'est le seul juge** : un
usage qui ne sert pas une tâche réelle n'est pas un usage.

## 6. Ce qui manque encore, par ordre de coût

| # | ce qui manque | ce que ça bloque | le coût |
|---|---|---|---|
| 1 | **un modèle 3–7 B** | la qualité des réponses (le 0,5 B hallucine) | le télécharger (quantifié), le tester — **le plus rentable** |
| 2 | **un serveur d'inférence** (HTTP) | appeler Drave depuis un autre programme | un `--serve` (le moteur l'a presque) |
| 3 | **`--aide` / `--silence`** | la commande se découvre dans la source | deux drapeaux, une passe |
| 4 | **la boucle documentaire** | signer un dossier entier automatiquement | l'observateur + l'index (Phase 1) |
| 5 | **la consigne du natif** (0/4) | un natif qui « suit » une consigne | le palier 1 (le corpus épinglé, le run à époques égales) |
| 6 | **la vision de bout en bout** | poser une question sur une image | le mRoPE (3 pas sur 4 sont faits) |
| 7 | **le « produit »** (un seul cerveau) | un usage clé en main des facultés | un choix de conception |

## 7. La vérité de l'ensemble

**Ce qui est solide** : le moteur (les formats, la trace, le rejeu, les portes), la RSN (les deux identités, les
refus, la parité Rust), le lexique (le 5 folds, la permutation, le transfert), le bloc langue (398 langues, le
tagger), les données.

**Ce qui est fragile** : le natif (petit, la consigne 0/4, les atomes dans les mots), la pensée (la boucle
expansive), la vision (le mRoPE), le « produit » (les facultés sont des outils, pas un service).

**La leçon de la session** : **la structure bat la taille** — le lexique (0,342) bat le chef du natif (0,0209), la
RSN range ce que le modèle ne porte pas, et la porte refuse ce que le modèle ne sait pas. Le chemin vers le
quotidien n'est pas un plus gros modèle : c'est **l'assemblage de ce qui est mesuré** (la RSN, le lexique, la
composition, les portes) et **un modèle 3–7 B pour la langue**.

## 8. Où lire la suite

- **Comprendre** : [la vision](../theorie/vision.md) · [la synthèse en huit chapitres](../theorie/synthese/index.md) ·
  [les trois mondes](../theorie/trois-mondes.md) · [la RSN](../implantation/format-rsn.md).
- **L'état et les preuves** : [en-cours](en-cours.md) · [la roadmap](roadmap.md) · [reports/](../../reports/README.md) ·
  [le journal](../../journal/).
- **Les fiches de ce document** : [l'écart natif/Nipada](../../reports/rapport-ecart-natif-nipada.md) ·
  [le lexique consolidé](../../reports/rapport-lexique-consolide.md) · [la composition](../../reports/rapport-composition-sens.md) ·
  [la parité Rust](../../reports/rapport-parite-rust.md) · [le banc des trois mondes](../../reports/rapport-banc-trois-mondes.md).
