# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)

> **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** (10 000 permutations,
> graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1596 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le
> taux des mots de contenu tombe à **0,3539** (p 0,0175) — le pont tient, l'ampleur est incertaine. L'UDHR seul n'est pas significatif au contrôle de table (25 obs, p 0,0838).
> **Dispositif** : [`tools/dhatu_v14_fr.py`](../tools/dhatu_v14_fr.py), qui importe `MAPPING`, `FRANCAIS`, `permuter`, `melanger_atomes`, `normaliser` de
> [`dhatu_v14.py`](../tools/dhatu_v14.py) (non modifié) ; artefact [`lexique-v14-30k.npz`](lexique-v14-30k.npz) (sha256 `aaa505f7…`) ; 3 textes ; graine
> **20261203**. **JSON** : [`pont-dhatu-v14-fr.json`](pont-dhatu-v14-fr.json) (sha256 `665be38d…`, deux exécutions identiques bit à bit). **Roadmap** : **N6.7**.

## 1. Dispositif

**L'artefact.** 22 999 mots, vecteurs V14 de 14 dimensions (float16), ridge sur paires OpenSubtitles en-fr ; corrélation **0,340** en 5 folds, **84×** le hasard
([`rapport-lexique-consolide.md`](rapport-lexique-consolide.md)). `charger()` vérifie format, version, sha256 et forme : l'artefact est refusable. C'est une
**projection apprise**, pas un lexique : le vecteur français est la *prédiction* d'atomes anglais, et la mesure hérite de ce bruit.

**Les textes.** (a) les **30 articles** français de `data/udhr/articles.jsonl` (`iso3 == "fra"`, `art ≥ 1` ; le préambule, art 0, est exclu), 9 305 car. ; (b) **40 000** car. de `data/corpus_fr.txt` ; (c) **40 000** de `data/corpus_fr_litterature.txt`. Découpe `[^\W\d_]+` (lettres Unicode, accents), NFC, minuscule, ponctuation retirée — l'élision coupe (`l'homme` → `l` + `homme`). Mots de contenu = jetons de longueur ≥ 2 hors **71 stopwords** :
`a, au, aux, avec, c, ce, ces, cet, cette, combien, comme, comment, d, dans, de, des, dont, du,`
`elle, elles, en, est, et, il, ils, j, l, la, le, les, leur, leurs, m, mais, moins, n, ne, on, ou, où, par, pas,`
`plus, pour, pourquoi, qu, quand, que, quel, quelle, quelles, quels, qui, quoi, s, sa, se, ses, si, son, sont, sur,`
`t, tous, tout, toute, toutes, un, une, y, à` (provenance `tools/lecteur_controleur.py` + élisions ; liste complète dans le JSON).

**La règle.** Atome dominant = **argmax** du vecteur 14 ; observable si le mot déclenche au moins un dhātu dans `FRANCAIS` ; succès si `MAPPING[atome dominant]` est
dans ces dhātu. Listes : **128 mots, 132 entrées** (4 mots à double liste : `après`, `avant`, `ordre`, `tout`), **93 présents dans l'artefact** — les 35 absents sont
nommés dans le JSON (`dans`, `sur`, `si`, `ou`, `tout`, `fait`, `dire`…). Table 14 → 7 : groupes COMM 2, ITER 1, TRANS 1, DECIDE 3, LOCATE 2, GROUP 4, SEQ 1. Taux =
succès / observables ; couverture = observables / mots de contenu. **10 000 tirages**, graine **20261203**, **p = (1 + #{nul ≥ observé}) / (1 + tirages)**. Aucun
stopword n'est observable (`observables_hors_contenu = 0`) : la variante « tous les jetons » donne le même taux.

## 2. Résultats

| texte | car. | mots de contenu | observables | couverture | succès | taux | nul table | **p table** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| UDHR français (art 1–30) | 9 305 | 811 | 25 | 0,0308 | 10 | 0,4000 | 0,1881 | 0,0838 |
| *corpus_fr* (technique) | 40 000 | 3 415 | 158 | 0,0463 | 74 | **0,4684** | 0,1710 | **0,0026** |
| *corpus_fr_litterature* | 40 000 | 3 982 | 136 | 0,0342 | 65 | **0,4779** | 0,1320 | **0,0037** |
| **réunis** | 89 305 | 8 208 | **319** | **0,0389** | **149** | **0,4671** | **0,1557** | **0,0012** |

**Lecture.** Réunis, le taux fait **3,0×** le nul des tables ; la couverture est le facteur limitant (**3,9 %** des mots de contenu). Deux textes sur trois sont
significatifs seuls au contrôle de table ; l'UDHR (25 observables, registre juridique) ne l'est pas — **manque de puissance**, pas réfutation, comme l'UDHR anglais du pont (0/40). Par
dhātu prédit : LOCATE **0,615** (96 obs), GROUP 0,571 (35), DECIDE 0,533 (15), COMM 0,529 (34), SEQ 0,444 (54), ITER 0,310 (29), **TRANS 0,196** (56) — la table est
validée **en moyenne**, pas atome par atome (`∼ → GROUP` 1/10, `∆ → DECIDE` 0/2, `λ → DECIDE` 0/5).

**Sensibilités (réunis).** Sans les 3 mots à double liste observés (47 jetons) : **0,3750** (272 obs, p 0,0027). Sans les **24 jetons cognats** des listes anglaises :
**0,4915** (295 obs, p 0,0005 ; cognats seuls 0,1667) — le signal n'est **pas** porté par les racines partagées. Au **niveau type** (60 types) : **0,3833** (p
0,0002) — la répétition des jetons gonfle l'effectif, pas le signe.

## 3. Les trois contrôles négatifs

| contrôle (10 000 tirages) | nul réunis | **p réunis** | nul UDHR | p UDHR | nul corpus | p corpus | nul litt. | p litt. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **a.** table permutée | 0,1557 | **0,0012** | 0,1881 | 0,0838 | 0,1710 | 0,0026 | 0,1320 | 0,0037 |
| **b.** atomes mélangés entre mots | 0,1860 | **0,0001** | 0,1829 | 0,0072 | 0,1815 | 0,0001 | 0,2183 | 0,0001 |
| **c.** listes mélangées entre elles | 0,1596 | **0,0001** | 0,1660 | 0,0592 | 0,1561 | 0,0002 | 0,1870 | 0,0016 |
| **c′.** listes échangées entre étiquettes | 0,1647 | 0,0022 | 0,1617 | 0,0605 | 0,1709 | 0,0022 | 0,1580 | 0,0069 |

- **a. Table permutée** (`permuter`) : 0,467 → 0,156. Ce n'est pas la table en général, c'est **celle-ci**.
- **b. Atomes mélangés** (`melanger_atomes`) : mot ↔ atome rompu, marges gardées ; 0,186, p 0,0001. Ce n'est pas la fréquence des atomes.
- **c. Listes mélangées** : les signatures de dhātu sont échangées entre les types observés — chaque dhātu garde **exactement sa taille en mots**, chaque type sa
  fréquence de jetons, le multiensemble des degrés est conservé ; seule la liaison mot ↔ liste est rompue ; 0,160, p 0,0001. **c′** est la variante littérale (les
  sept listes échangées entre les sept étiquettes, tailles par étiquette permutées) : 0,165, p 0,0022. Les deux disent : **c'est le mot qui appelle ses dhātu**.
- **Constante** : atome constant le plus fréquent, **∃ → LOCATE** (96/319 jetons), taux **0,2288**, exactement la marge de LOCATE (73/319) ; par texte 0,0400 /
  0,1835 / 0,3162. Le meilleur prédicteur constant serait SEQ (0,3292) : le taux observé le dépasse encore. La constante est au niveau **des marges**, pas du taux.
- **Reproductibilité** : deux exécutions complètes donnent le même JSON **bit à bit** (sha256 `665be38d…`), taux 0,4671 et p 0,0012.

## 4. Ce qui pourrait le rendre faux

1. **L'artefact est une projection apprise, pas un lexique.** Corr. 0,340 seulement : l'argmax d'un vecteur bruité peut être arbitraire ; un pont mesuré sur une
   prédiction **hérite de son bruit** et mesure une compatibilité de projections, pas une structure profonde.
2. **Les clés sales sélectionnent les mots faciles.** 3 995 clés sur 22 999 (17,4 %) portent une ponctuation de bord (`dit-`, `peut-`, `dire-`, `tout-`) ; le
   protocole les ignore. Réparées (normalisation + moyenne), `dit`, `peut`, `dire` — fréquents et listés — redeviennent observables et **échouent** : **0,3539** (421
   obs, p 0,0175) pour les mots de contenu, 0,2403 (p 0,29) toutes populations. Le 0,4671 est un **haut de fourchette** ; un artefact reconstruit donnerait ~0,35.
3. **Le français et l'anglais partagent des racines.** Contrôle fait : retirer les 24 jetons cognats **augmente** le taux (0,4915) ; les cognats seuls font 0,1667.
   Ce n'est pas l'explication.
4. **Les listes françaises sont petites et de la même main que la table.** 128 mots, 35 absents de l'artefact ; le p est **conditionnel à cette table** (« bat-elle
   les tables au hasard », pas « est-ce la meilleure »). Une table pré-enregistrée par un tiers manque.
5. **La cible V14 française est elle-même une prédiction.** Le contrôle des atomes garde la marge globale, **pas la marge par fréquence** : un mot fréquent pourrait
   recevoir ∃ plus souvent qu'un mot rare sans que ce soit sémantique.
6. **Le p est un p de jetons, pas de mots indépendants.** Les mots de liste les plus fréquents pèsent une dizaine de fois (les fréquences par mot ne sont pas sauvées dans le JSON) ; au niveau type le taux est 0,3833 (p 0,0002) — plus bas, toujours
   au-dessus du nul.

## 5. Limites (ce qui n'est pas testé)

- **Trois textes, deux registres** (technique, littéraire) plus le juridique ; pas de français parlé, pas d'OCR, pas de poésie, pas de code-switching. Or l'artefact
  est appris sur des sous-titres.
- **Une seule liste** (128 mots) et **une seule table** ; aucun autre lexique français de dhātu, aucun test de la direction inverse (dhātu → atome), aucun test du
  vecteur global à 7 dimensions.
- **Sac de mots** : ni ordre, ni syntaxe, ni composition phrastique ; le taux ne dit rien de la structure. **Couverture 3,9 %** : la mesure porte sur l'intersection
  artefact × listes, pas sur le français ; les 35 mots de liste absents de l'artefact (`dans`, `sur`, `si`, `ou`, `tout`) sont invisibles.
- **Pas de réplication indépendante** : le même auteur a écrit l'artefact, la table et les listes ; le JSON est reproductible, pas la conception.

## 6. Suite

1. **Reconstruire l'artefact avec des clés propres** (ponctuation de bord retirée, élisions gardées) et rejouer : c'est le test qui dira si 0,467 est un artefact de
   clés ou le vrai niveau (~0,35).
2. **Faire pré-enregistrer la table et les listes par un tiers** : l'artefact [`pont-dhatu-v14-table.json`](pont-dhatu-v14-table.json) et l'option `--table` du pont
   anglais existent ; la déclaration antérieure vérifiable reste à faire pour le français.
3. **Élargir le lexique français de dhātu** (les 35 absents, des synonymes, des formes fléchies) pour sortir des 319 observables, et **contrôler par fréquence**
   (mélange apparié) plutôt que par marge.
4. **Tester d'autres registres et l'OCR français**, puis la direction inverse et le vecteur à 7 dimensions au niveau document.
