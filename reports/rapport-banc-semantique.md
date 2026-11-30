# Le banc sémantique — les 14 atomes apparient les traductions (N6.8)

> **Statut** : ✅ **mesuré le 2026-11-30 à 00 h 30** : sur les **31 articles appariés** de la DUDH
> (français / anglais), la signature d'un article français retrouve son article anglais par les
> **14 atomes** — **cosinus centré MRR@30 0,3475**, **P@1 0,2581**, **p 0,0020** (500
> permutations), **sans aucun mot commun** aux deux textes. Textes complets : MRR **0,2157**
> (p 0,0036). Le **baseline lexical** (les mots, sans atomes) fait **0,842** sur les textes
> complets — les **cognates** — mais tombe à **0,235** quand on retire les 57 mots communs, **sous
> les atomes**. Le hasard est 1/31 = **0,0323**.
> **Verdict** : ✅ **les atomes traversent la langue** — au niveau de l'**article**, la projection
> V14 française et la projection V14 anglaise se rejoignent au-delà du hasard et **au-delà du
> lexical** une fois les cognates retirés. Le résultat est **modeste** (1 article sur 4 au rang 1,
> MRR 0,35) et ne juge pas une traduction ; il dit que le profil d'atomes porte un signal
> **indépendant des mots**.
> **Dispositif** : [`../tools/banc_semantique.py`](../tools/banc_semantique.py) ; les 31 articles
> `fra`+`eng` de `data/udhr/articles.jsonl` ; `signer_fr` (lexique V14, 22 999 mots) et
> `signer_en` (décomposeur, 7 542 mots) ; les **14 degrés** ; cosinus **centré** (la moyenne du
> corpus est retirée — sans quoi les atomes ∃/⊗ dominent), divergence **JS**, **permutation** des
> colonnes, **baseline lexical**, **retrait des 57 mots communs** aux deux langues.
> **JSON** : [`banc-semantique.json`](banc-semantique.json) ·
> [`banc-semantique-sans-cognates.json`](banc-semantique-sans-cognates.json).

## 1. Les chiffres

| mesure (FR → EN) | textes complets | **sans mots communs** |
|---|---:|---:|
| **cosinus** brut | 0,1723 | 0,1639 |
| **cosinus centré** | **0,2157** | **0,3475** |
| **P@1** (centré) | 0,0968 | **0,2581** |
| **P@5** (brut) | 0,2903 | 0,2258 |
| **JS** (plus proche = plus grand) | 0,1794 | 0,1544 |
| **baseline lexicale** | **0,8420** (P@1 0,7945) | **0,2352** (P@1 0,1031) |
| **hasard** | 0,0323 | 0,0323 |
| **permutation, p (centré)** | **0,0036** | **0,0001** |

**Lecture.** Avec tous les mots, les **cognates** font l'essentiel : le baseline lexical
(« conscience », « religion », « opinion »… identiques dans les deux langues) retrouve la
traduction à 84 %. Ce n'est pas de la sémantique, c'est de l'orthographe partagée. Quand on
**retire les 57 mots communs** aux deux corpus, le lexical s'effondre à 0,235 — et les **atomes
montent** (0,216 → 0,348) : le centrage révèle les profils, et le signal n'était pas les cognates.
Les atomes retrouvent la traduction **11 fois mieux que le hasard** (0,348 contre 0,032), avec
**8 articles sur 31 au rang 1**.

## 2. Ce que cela change pour la thèse des trois mondes

Le verdict de la veille (« le sens ne classe pas », `rapport-recherche-quotidien.md`) était juste
pour ce qu'il mesurait : **des titres courts** et du **reranking** de requêtes — les 14 degrés y
font 0,0 et dégradent le BM25. Ce banc mesure **autre chose** : des **articles** de ~350
caractères, **deux langues**, et un appariement **par numéro d'article**. Là, les atomes portent
un signal : la projection V14 n'est pas un simple sac de mots anglais, elle est **compatible
entre les langues**.

C'est l'usage que la RSN peut rendre : **apparier des traductions**, détecter des passages
parallèles, vérifier qu'un texte traduit parle des mêmes choses — **sans dictionnaire croisé**.
Le pont dhātu × V14 (N6.7) disait que les 7 opérateurs résument les 14 atomes ; ce banc dit que
les 14 atomes résument le **sens** assez pour traverser la langue.

## 3. Les contrôles

- **Permutation** des colonnes (**10 000 tirages**) : nul centré **0,1296 ± 0,0281** (textes
  complets), **0,1300 ± 0,0337** (sans cognates) ; observé 0,2157 (p 0,0036) et 0,3475 (p **0,0001**).
- **Baseline lexical** : 0,842 avec les cognates, 0,235 sans — le second est **sous** les atomes.
- **Retrait des mots communs** : 57 tokens identiques retirés des deux corpus (il reste 3 tokens
  partagés, artefacts de tokenisation : accents, apostrophes) ; les textes sont quasi disjoints.
- **Centrage** : sans lui, le profil moyen (∃/⊗) écrase tout et le cosinus brut ne fait que 0,17 ;
  le centrage est appliqué **aussi** au nul, donc le p reste valide.

## 4. Ce qui pourrait le rendre faux

1. **31 articles, une seule paire de langues** (fra/eng) : le résultat ne dit rien des autres
   couples. Les lexiques diffèrent (22 999 mots français contre 7 542 anglais) et les rôles
   manquent en français ; un autre couple peut donner autre chose.
2. **Les textes sont courts** (~350 caractères) et le même vocabulaire juridique les traverse :
   le profil d'atomes est grossier, et le rang 1 n'est atteint que dans 26 % des cas.
3. **La vérité est le numéro d'article**, pas un jugement de traduction : deux articles voisins
   peuvent partager leur profil sans être des traductions ; le banc mesure l'**appariement**, pas
   la **qualité**.
4. **Le centrage utilise la moyenne du corpus** (31 articles) : un corpus différent changerait la
   transformée ; le p est conditionnel à ce corpus.
5. **Les projections ne sont pas indépendantes** : les deux lexiques V14 viennent de Panini ; une
   circularité partielle est possible (mêmes définitions d'atomes), mais les mots, eux, sont
   disjoints.

**Falsification** : le résultat serait réfuté si, sur un autre couple de langues ou un autre
corpus, le cosinus centré ne dépassait pas le nul des permutations (ici p 0,002), ou si le
baseline lexical sans cognates le dépassait (il est à 0,235 contre 0,348). Il serait **affaibli**
par un corpus plus grand où le rang 1 resterait sous 10 %.

## 5. La suite

- **Un autre couple de langues — deux tentatives, un négatif** : le transfert par **embeddings**
  (bge-m3) est **bloqué** (le serveur d'embeddings ferme la connexion après 300–6 000 tâches) et la
  **co-occurrence** sur les 31 articles parallèles est **négative** (MRR **0,1199** contre un nul de
  **0,1299**, p **0,63**) — [fiche](rapport-lexique-de.md). Le FR↔EN reste acquis ; l'allemand
  demande un vrai lexique, pas un transfert de fortune.
- **Des textes plus longs** : apparier des **paragraphes** de livres bilingues, ou des **scènes**
  de théâtre traduites, pour voir si le signal tient.
- **L'usage** : l'**alignement de traductions** par les atomes (un chapitre français ↔ un chapitre
  anglais), sans dictionnaire ; et la **vérification** qu'un document traduit garde son profil.

**Ligne de roadmap** : **N6.8** (le banc sémantique, dans N6 — les trois mondes) et **R**
(aligner des traductions).
