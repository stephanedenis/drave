# UTILISER DRAVE — la vision, ce que la recherche a établi, et le chemin vers le quotidien

> **Écrit le 28/11, révisé le 29/11 à 21 h 50**, après le dossier vivant et la campagne OCR. Ce document
> **résume** (la [vision](../theorie/vision.md), les [résultats](../../reports/README.md), l'[état](en-cours.md)) et
> **propose un plan exécuté cette nuit** ; il ne remplace ni la roadmap ni les fiches. Règle de lecture : ✅ =
> mesuré et utilisable ; 🔬 = en cours ; ❌ = manque constaté, avec son coût. Les chiffres sont ceux des fiches
> citées, au 29/11.

## 1. La vision en une page

**Drave est un bus d'événements pour l'IA.** Une activation n'est pas une case dans une matrice, c'est un **fait**
(« le neurone 2 539 de la couche 23 a valu 27,8 »), regroupé en **listes valuées poussées** vers ses lecteurs. Le
coût suit l'**activité**, pas la taille du modèle ; le modèle devient **observable**, **décomposable**,
**répartissable** et **rejouable**.

**La thèse : la structure bat la taille.** Un pont linéaire, une grille de conversion, un routage de blocs valent
mieux que des paramètres ajoutés. La mesure a tranché plusieurs fois : la sonde est **plate dès 1,5 B**, le pont
**plafonne à 0,87**, le 14 B est **dernier** à profondeur fixe (0,4833) — et le **lexique** (corr. 0,342) bat le
**chef du natif** (0,0209).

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

## 2. Ce que la recherche a établi — l'état au 29/11

### 2.1 Le moteur (A) — il est mature

Le format **DRVM** transporte le graphe ; la **trace** et le **rejeu** mesurent le même événement ; la
**consolidation** est **÷886**/**÷355**, exacte ; le **dp4a** est **vivant** (×1,2–1,3, exact) ; le **codec des
listes** fait **×4,81** ; le placement lit **7,0 Go/s** ; le croisement sparse/dense est mesuré à **~22 %** de
densité. Les deux chemins restent, la mesure choisit.

### 2.2 L'intelligence (B) — la langue tient, la pensée cherche

Le **bloc langue** : **398 langues à 0,9687**, script 1,0, fusion **0,9954** ; le **tagger** 402 **0,9643**, H50
**0,8607**. La **chaîne sémantique** B13 : **183/183 portes**, gold neuronal POS **0,9415**. La **pensée** : le
décodeur est levé (32,5 vs 26,7) mais le `z` ne porte que 1,5–2,6 points ; la **pensée silencieuse** existe mais la
boucle est expansive.

### 2.3 Le natif (N) et les trois mondes (N6)

**Le natif `drave-n0-rope`** : **34,3 M** paramètres, 30 000 pas sur **1,017 Go**, **13 331 s** CPU ; PPL val
**2,4038** ; fenêtre 1 024 : **2,4759 / 2,4373** ; la porte propre reste à **2,7856**. Limites mesurées : le seuil de
capacité (9,23–9,96 M), le négatif à 30 langues, la consigne courte **24/24 vus, 0/4 tenus**.

**L'écart avec Panini-Nipada** : la V14 est **aveugle à l'ordre** (0,000), le `z` porte l'ordre (0,94–1,05) mais
**ne sépare pas le non-sens** (0,86–0,95), la DTP a le **même WER** (5/5), et il faut **4 548 paramètres par mot**.
Conclusion : **le natif est un petit modèle de langue, pas un moteur sémantique ; les atomes sont dans les mots,
pas dans l'état.**

**Les trois mondes (N6)** : le **corps RSN** a deux identités (sac **8/8**, ordre **8/8**, hash **8/8**) et **12
refus** nommés ; le statut **Ł3** à **τ = 0,01** ; le **bloc de preuve** 42/42, 36/36 altérés rejetés, rejeu 42/42
(4,27 ms) ; la **composition exécutée** 8/8 ; **la parité Rust** 12/12 et la porte 6/6.

**Le lexique français consolidé** : 30 000 paires, couverture **90,4 %**, corr. **0,342** (5 folds), ridge λ=1
**0,0141** (**84×** le hasard, permutation **p 0,032**), transfert Verne **0,220** contre 0,067, artefact **0,86
Mo**.

**Le pont dhātu × V14 (N6.7, 29/11)** : la table a priori **14 atomes → 7 dhātu** tient **mot par mot** sur **3
textes anglais sur 4** — Mandarin **0,447** (p **0,0003**), *corpus_en* **0,313** (**p 0,0127**), *wikitext2*
**0,522** (**p 0,0003**), réunis **583 observables, 0,403 contre 0,143, p 0,0008** ; le **mélange des atomes**
effondre le taux (p 0,0001). Négatifs nommés : UDHR **0/40** (couverture), cosinus groupé **p 0,064**. La table est
un artefact pré-enregistrable (`reports/pont-dhatu-v14-table.json`, option `--table`).

### 2.4 Le lecteur (R), les structures (S), la langue (L), les données (D)

La **restitution** v3 : gold S **144/144**, rôles **18/18** ; les **structures** v7 : 61/61 types ; l'**UDHR
418/438** ; les **données** : 10 corpus (20,53 M articles, 81,2 Go), 1 927 PDF, 3 384 documents.

**Le dossier vivant (29/11)** : **17 537** documents distincts des trois bibliothèques, **16 300** signés (RSN),
1 237 erreurs nommées, en **2 h 25** (**120,5 docs/min**), couverture **0,3821** (fra 0,6352 · eng 0,3277) ; la
recherche et la vérification passent sur le dossier réel.

**La campagne OCR (29/11)** : les **1 232** « texte vide » traités — **285 textes** signés (RSN), **947 erreurs**
nommées (646 pages au texte < 50 car., 210 PDF sans pages, 91 pages minuscules), **285/285 RSN valides**, **4 h
37**, couverture **0,4584**. **Le « 794 vrais scans » était un surcompte par les pages** : la bibliothèque compte
**16 585 signatures** pour **7 335 textes distincts** — le **hash RSN** révèle **9 228 copies**
(les mêmes livres dans `catalogue`, `catalogue_OLD` et `Divers/Biblio`).

### 2.5 Le coût — deux usages, deux prix

**149,03 $** de DSH contre **0,148 $** de professeur — **1 005×** ; le local (Qwen3-30B-A3B) : **5/5** outils, **0,42
s** contre **1,34 s**, **0 $**.

## 3. Ce qui s'utilise aujourd'hui

| quoi | la commande | l'état |
|---|---|---|
| **parler au modèle** | `python3 tools/chat.py` (REPL, 0,5 B) | ✅ mais le 0,5 B hallucine |
| **mesurer un modèle** | `./drave-core/target/release/drave MODELE.gguf --ppl TEXTE.txt --limit 1024` | ✅ |
| **inspecter un DRVM** | `./drave-core/target/release/drave --drvm-inspect MODELE.drvm` | ✅ |
| **signer / vérifier une RSN** | `python3 tools/drave_quotidien.py sign TEXTE --langue fr\|en` ; `verify DOC` | ✅ 12 refus, deux codecs |
| **composer les trois mondes** | `python3 tools/drave_quotidien.py compose TEXTE` | ✅ 8/8 |
| **chercher par le sens** | `python3 tools/drave_quotidien.py search DOSSIER "requête"` | ✅ mais le cosinus des **14 degrés** est grossier (0,0 sur le banc) |
| **chercher dans la bibliothèque** | `python3 tools/drave_quotidien.py search-livre "requête"` | ✅ **7 335** textes, **MRR 0,8917**, **0,3 ms** |
| **la bibliothèque par HTTP** | `python3 tools/drave_quotidien.py serve-recherche` | ✅ `/cherche?q=…` et `/etat` en JSON |
| **le lexique français** | `python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json` | ✅ |
| **l'état de la campagne OCR** | `python3 tools/etat_ocr.py [--json]` | ✅ |
| **vérifier un OCR** | `python3 tools/verifier_ocr.py --lignes 19-27` | ✅ 7/7 |
| **le pont dhātu × V14** | `python3 tools/dhatu_v14.py --campagne --pool` | ✅ p 0,0008 |
| **les portes** | `bash tools/toutes-les-portes.sh` | ✅ 94/96, 2 tolérées |

**Ce que cela ne fait pas encore** : chercher **par les mots** dans les 16 585 textes (le cosinus des 14 degrés
n'a pas la finesse d'un index de termes) ; rendre un **extrait** du document trouvé ; servir une **API HTTP** ;
signer un dossier **automatiquement** ; répondre avec la qualité d'un 3–7 B ; penser sans verbaliser ; voir une
image de bout en bout.

## 4. L'utilisation potentielle — six usages réels

1. **La bibliothèque interrogeable** — 16 585 textes signés, 3 sources, 17 537 documents : « où est ce passage ? »,
   « quels livres parlent de ceci ? », avec le **chemin**, la **couverture**, le **statut** et l'**identité** du
   document. C'est l'usage le plus proche : la matière est là, il manque l'index de **termes**.
2. **L'archive vérifiable** — la RSN : le corps exact (sac, ordre), l'annotation floue, la trace ; deux identités,
   douze refus. L'usage : l'archivage, le juridique, la chaîne de preuve.
3. **L'analyse des textes** — `compose` : un texte → les atomes (vrai/inconnu/faux) → la porte. L'usage : l'audit
   d'une traduction, la mesure de couverture, le tri des documents par lisibilité.
4. **Le poste frugal** — CPU, MoE, 34,3 M, DRVM : un moteur sans GPU dont le coût suit l'activité.
5. **L'assistant local** — le chat frugal (0,5 B aujourd'hui, 3–7 B demain), 0 $, hors ligne, la vie privée par
   construction.
6. **L'observabilité** — la trace, le diff par couche, le rejeu : savoir **où** un calcul diverge, comparer deux
   versions.

## 5. Le plan vers le quotidien — et ce que la nuit exécute

**Les principes** : l'ordre est la **valeur** et les **dépendances**, jamais une date ; chaque phase a une
**mesure** et un **critère de sortie** ; le local d'abord ; le **mesuré** avant le raconté ; les négatifs sont
écrits.

### Phase A — la bibliothèque interrogeable *(cette nuit, 29/11 22 h → 30/11 8 h)*

**Objectif** : chercher **par les mots** dans les 16 585 textes signés et rendre un chemin, un extrait, un statut.

| action | le livrable | le critère |
|---|---|---|
| l'**index de termes** des 16 563 fichiers | ✅ 7 335 textes distincts, 299 329 termes, 12 min | 16 563 lignes, reprise, ETA, 0 doublon |
| la **recherche BM25** + métadonnées + extrait | ✅ `tools/recherche.py` ; `drave search-livre` | **MRR 0,8917**, **P@5 0,95**, **0,3 ms** |
| le **dédoublonnage par le hash** | ✅ 9 228 copies repliées, index ÷2, MRR **+0,065** | l'index est plus petit et meilleur |
| la **fusion mot + sens** | ❌ **négative** : sens 0,0 ; fusion 0,835 < BM25 0,8917 ; rerank 0,871/0,793 | la fusion bat le mot seul — **non** ; les atomes ne classent pas |
| l'**état de la bibliothèque** | ✅ `drave etat-biblio` | 17 537 documents, 16 300 signés, 1 237 erreurs |
| la **fiche** | ✅ `reports/rapport-recherche-quotidien.md` + JSON | chiffres, contrôle négatif, falsification |

**Le critère de sortie** : une question réelle trouve **le bon document dans le top 5**, avec son extrait, en moins
d'une seconde, et la fiche dit **ce qui pourrait la rendre fausse**.

### Phase B — le dossier qui se signe seul *(les jours)*

- **L'observateur incrémental** : un dossier surveillé → la RSN → l'index ; le nouvel arrivant est cherchable en
  quelques secondes.
- **La reprise** : l'index de termes se met à jour sans refaire les 16 300.
- **La mesure** : 100 nouveaux fichiers, le délai, les erreurs.

### Phase C — le modèle au service du sens *(les mois)*

- ✅ **Le 3–7 B est mesuré** : Qwen2.5-3B-Instruct **23/24 (95,8 %) à 123 tok/s**, le 7B **23/24**
  à 71 tok/s, le 0,5 B **17/24** (hallucinations) — **le 3 B est recommandé** (2,1 Go, 0 $, GPU
  2× RTX 5000). Le lexique (0,86 Mo) reste la couverture ; le natif plus grand **seulement si** le
  lecteur le justifie (N5 gelé).
- **La mesure** : la corr. du lexique sur les documents réels, les statuts, le transfert.

### Phase D — le produit *(les trimestres)*

- Le **serveur HTTP** (`drave serve`), le contrat d'API, la file ; la **privacy** (local par défaut, clé, réseau
  local).
- **Le critère de sortie** : une semaine d'usage réel, les chiffres dans le journal.

### La mesure du quotidien

Chaque jour : les **tâches** (le document trouvé, la question posée, la vérification), le **temps**, les
**erreurs** (les refus justes, les faux refus), et **ce qui a manqué**. Chaque semaine : la revue. **C'est le seul
juge** : un usage qui ne sert pas une tâche réelle n'est pas un usage.

## 6. Ce qui manque encore, par ordre de coût

| # | ce qui manque | ce que ça bloque | le coût |
|---|---|---|---|
| 1 | ~~**l'index de termes**~~ | ~~chercher dans les 16 585 textes~~ | ✅ **fait** (Phase A : 7 335 textes, MRR 0,8917) |
| 2 | **un modèle 3–7 B** | la qualité des réponses | le télécharger, le tester — **le plus rentable ensuite** |
| 3 | **le serveur HTTP** | appeler Drave depuis un autre programme | un `--serve` (le moteur l'a presque) |
| 4 | **la fusion mot + sens** | les requêtes sans mot-clé | ❌ **mesurée négative** (sens 0,0) ; le banc sémantique reste à faire |
| 5 | **la consigne du natif** (0/4) | un natif qui « suit » une consigne | le palier 1 |
| 6 | **la vision de bout en bout** | poser une question sur une image | le mRoPE (3 pas sur 4) |
| 7 | **le « produit »** (un seul cerveau) | un usage clé en main | un choix de conception |

## 7. La vérité de l'ensemble

**Ce qui est solide** : le moteur (formats, trace, rejeu, portes), la RSN (deux identités, refus, parité Rust), le
lexique (5 folds, permutation, transfert), le bloc langue (398 langues, tagger), les données — et désormais **16 585
textes signés** et un **pont mesuré** entre les 7 dhātu et les 14 atomes.

**Ce qui est fragile** : le natif (petit, consigne 0/4, atomes dans les mots), la pensée (boucle expansive), la
vision (mRoPE), le « produit » (des outils, pas un service), et la **recherche** (un cosinus de 14 degrés, pas un
index de mots).

**La leçon** : **la structure bat la taille** — le lexique bat le chef du natif, la RSN range ce que le modèle ne
porte pas, la porte refuse ce que le modèle ne sait pas, et le **pont dhātu × V14** montre que les deux
vocabulaires sont compatibles. Le chemin vers le quotidien n'est pas un plus gros modèle : c'est **l'assemblage de
ce qui est mesuré** — et il commence par rendre la bibliothèque **interrogeable**.

## 8. Où lire la suite

- **Comprendre** : [la vision](../theorie/vision.md) · [la synthèse en huit chapitres](../theorie/synthese/index.md) ·
  [les trois mondes](../theorie/trois-mondes.md) · [la RSN](../implantation/format-rsn.md).
- **L'état et les preuves** : [en-cours](en-cours.md) · [la roadmap](roadmap.md) · [reports/](../../reports/README.md) ·
  [le journal](../../journal/).
- **Les fiches de ce document** : [l'écart natif/Nipada](../../reports/rapport-ecart-natif-nipada.md) ·
  [le lexique consolidé](../../reports/rapport-lexique-consolide.md) · [la composition](../../reports/rapport-composition-sens.md) ·
  [la parité Rust](../../reports/rapport-parite-rust.md) · [le dossier vivant](../../reports/rapport-dossier-vivant.md) ·
  [la campagne OCR](../../reports/rapport-ocr-campagne.md) · [le pont dhātu × V14](../../reports/rapport-pont-dhatu-v14.md).
