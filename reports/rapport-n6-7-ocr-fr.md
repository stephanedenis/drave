# Le pont dhātu × V14 sur les textes OCR français — mesuré sur les termes de la campagne et sur les OCR bruts CEGEP (N6.7)

> **Statut** : ✅ **mesuré le 2026-12-17** — **campagne OCR française** (186 documents `fra` indexés, **76 contenus uniques**) :
> **11 690 observables, 5 576 succès, taux 0,4770** contre un nul de table de **0,1529**, **p 0,0001** (10 000 permutations,
> graine 20261203) ; sur les **76 contenus uniques** : **3 894 observables, 0,4848** contre **0,1512** (**p 0,0001**).
> **OCR bruts** (protocole exact du pont FR, 6 textes CEGEP/par-doc) : **374 observables, 0,5481** contre **0,1649**
> (**p 0,0001**). Contrôles négatifs : atomes mélangés **0,1680** (p 0,0001), listes mélangées **0,1532** (p 0,0001),
> listes échangées **0,1540** (p 0,0005) sur la campagne ; tous significatifs aussi sur les OCR bruts. Comparaison
> **anglais OCR** reprise de l'artefact existant : **1 552 observables, 0,511** contre 0,1499 (p 0,0005).
> ⚠️ **Réserve** : le texte brut des 186 documents OCR de la campagne n'est **pas stocké** (seuls `rsn-ocr/` et
> `termes-ocr.jsonl` top-600 le sont) ; les observables campagne sont donc un **plancher** et la couverture une
> approximation. Artéfact V14 français = projection apprise (bruit) ; clés sales réparées, le taux campagne 76
> tombe à **0,4076** (p 0,0003) et l'OCR brut à **0,4635** (p 0,0001) — le pont tient, l'ampleur est incertaine.
> **Dispositif** : [`../tools/mesurer_pont_ocr_fr.py`](../tools/mesurer_pont_ocr_fr.py) (importe `dhatu_v14_fr.py`
> et `dhatu_v14.py` sans les modifier ; `signer_fr` de `drave_quotidien.py` pour les RSN) ; lexique
> [`lexique-v14-30k.npz`](lexique-v14-30k.npz) (sha256 `aaa505f7…`) ; table gelée
> [`table-pont-dhatu-v14.json`](table-pont-dhatu-v14.json) (sha256 `737a72d6…`, identique à `MAPPING`) ;
> **JSON** : [`n6-7-ocr-fr.json`](n6-7-ocr-fr.json) (134 136 o) ; **test** :
> [`../tools/tests/test_pont_ocr_fr.py`](../tools/tests/test_pont_ocr_fr.py) (4/4, 0,3 s). **Roadmap : N6.7**.

## 1. Ce qui est mesuré, et ce qui bloque

**Deux populations, deux régimes.**

1. **La campagne OCR française** (`work/dossier-vivant/ocr-index.jsonl` : 186 lignes `fra`, 3 798 pages,
   76 contenus uniques — 110 copies de catalogues différents). Les textes bruts de cette campagne **ne sont pas
   stockés** : `work/dossier-vivant/rsn-ocr/` ne contient que la RSN (atomes V14, degrés — **186/186 valides**,
   toutes `langue: fra`, 186 vérifiées par `tools.rsn_codec.verifier`), et `work/dossier-vivant/termes-ocr.jsonl`
   contient un **index de termes top-600** par document (comptes, sur les 40 000 premiers caractères ré-OCRés à
   150 dpi) plus un extrait de 400 caractères. Le pont mot ↔ dhātu ne peut donc pas relire ces textes mot à mot :
   il travaille sur les comptes de termes, retokenisés avec la règle FR (`tokeniser` de `dhatu_v14_fr.py`, qui
   coupe les élisions), filtrés par `est_contenu`, puis restreints au lexique V14 et aux listes `FRANCAIS`.
   **Les observables campagne sont un plancher** : l'index amont a déjà retiré les tokens de longueur < 3 et les
   mots-outils `STOP_FR|STOP_EN`, et n'a gardé que les 600 termes les plus fréquents par document.
2. **Les OCR bruts disponibles** (`work/ocr/cegep64/par-doc/`, 5 documents uniques après déduplication SHA-256 ;
   `work/ocr/cegep64/propre/train.txt` premiers 40 000 caractères ; `.../val.txt` ; le `test.txt` du corpus CEGEP,
   mesuré puis écarté car non français). Là, le protocole est **exactement** celui du pont FR
   ([`rapport-pont-dhatu-v14-fr.md`](rapport-pont-dhatu-v14-fr.md)) : tokenisation `[^\W\d_]+`, NFC, minuscule,
   élisions coupées, 71 stopwords, mots de contenu de longueur ≥ 2, atome dominant = argmax du vecteur 14 du
   lexique, observable si le mot déclenche ≥ 1 dhātu dans `FRANCAIS`, succès si `MAPPING[atome]` y est. Chaque
   texte est aussi signé par **`signer_fr` + le lexique** : les 8 RSN produites sont **valides** (codec Python).

**Ce qui n'est pas mesuré** : le cosinus / vecteur global à 7 dimensions (le pont FR natif ne le mesure pas non
plus), la direction inverse, l'ordre des mots (sac de mots), la fidélité OCR/WER (non mesurée sur ces corpus), la
comparaison anglaise recalculée (artefact existant repris).

**Blocage nommé (partiel)** : pour un protocole strictement identique sur les 186 documents de la campagne, il
faut soit ré-OCRer leurs PDF sources (chemins dans `termes-ocr.jsonl`, champ `path`), soit modifier `ocr_scans.py`
pour écrire le texte brut à côté de la RSN — ce n'est pas fait ici (outil partagé non touché). Aucun blocage total :
la mesure est possible sur les termes de la campagne et sur les OCR bruts CEGEP/par-doc.

## 2. Dispositif

- **Table 14 → 7** : `MAPPING` de `dhatu_v14.py` (importée), identique à `table-pont-dhatu-v14.json`
  (sha256 `737a72d66ecb6f9b7aeaeb25af58b56352d066b7117ca9a0e755b96ed8ed699c`) ; groupes COMM 2, ITER 1, TRANS 1,
  DECIDE 3, LOCATE 2, GROUP 4, SEQ 1. **Artefact** : `lexique-v14-30k.npz`, 22 999 mots, 14 dimensions
  (`charger()` vérifie format, version, sha256, forme).
- **Statistique** : taux = succès / observables ; couverture = observables / mots de contenu. Pour la campagne,
  deux dénominateurs sont donnés : `couverture_index` = observables / `n` de `termes-ocr.jsonl` (tokens
  longueur ≥ 3 hors `STOP_FR|STOP_EN`, 40 000 car.) et `couverture_termes` = observables / mots de contenu
  reconstruits depuis les seuls termes top-600 — le second est plus flatteur et n'est pas comparable au 3,89 % du
  pont FR natif.
- **Contrôles** (10 000 tirages, graine **20261203**, `p = (1 + #{nul ≥ observé}) / (1 + tirages)`) : table
  permutée (`permuter`), atomes mélangés (`melanger_atomes`), listes mélangées (signatures échangées entre types),
  listes échangées (7 listes permutées), plus la constante (atome le plus fréquent).
- **Dédoublonnage** : la campagne indexée contient 186 lignes `fra` pour **76 contenus uniques** (hash OCR dans
  `ocr-index.jsonl`, 110 copies). Le pool 186 est rapporté tel qu'indexé ; le pool 76 est le contrôle de
  non-indépendance. 148/186 documents (59/76 contenus uniques) ont au moins un observable.
- **Langue** : le libellé `fra` vient de `ocr_scans.py` (comptage de mots-outils sur les 4 000 premiers
  caractères), non revérifié mot à mot. Cinq copies d'un même contenu (`555567217-site.pdf`) ont un extrait de
  400 caractères plus anglais que français (7 mots-outils FR / 19 EN) ; les retirer change 3 894 → 3 892
  observables et 0,4848 → 0,4851 (p 0,0001). Le `test.txt` CEGEP (49 FR / 87 EN) est mesuré à part et exclu.

## 3. Résultats

### 3.1 Campagne OCR française (`termes-ocr.jsonl`)

| population | docs | pages | n index | contenu top-600 | observables | couv. index | couv. termes | succès | taux | nul table | **p table** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **186 docs `fra`** | 186 | 3 798 | 330 488 | 219 947 | **11 690** | 3,54 % | 5,31 % | 5 576 | **0,4770** | 0,1529 | **0,0001** |
| **76 contenus uniques** | 76 | 1 270 | 115 145 | 75 375 | **3 894** | 3,38 % | 5,17 % | 1 888 | **0,4848** | 0,1512 | **0,0001** |
| 75 sans langue suspecte | 75 | 1 268 | 115 042 | 75 272 | 3 892 | 3,38 % | 5,17 % | 1 888 | 0,4851 | 0,1512 | 0,0001 |
| niveau **type** (76 uniques) | — | — | — | — | 87 types | — | — | 34 | 0,3908 | 0,1488 | 0,0001 |
| sans les **cognats** anglais | — | — | — | — | 3 425 | — | — | 1 647 | 0,4809 | 0,1472 | 0,0001 |
| **clés sales réparées** (76) | — | — | — | — | 4 401 | — | — | 1 794 | 0,4076 | 0,1551 | 0,0003 |

**Lecture.** La campagne OCR française reproduit le pont FR natif (0,4671) : **0,4848** sur les contenus uniques,
**3,2×** le nul de table ; le pool 186 non dédoublonné donne 0,4770, **3,1×** le nul. La couverture est le facteur
limitant (3,4–3,5 % des tokens indexés), du même ordre que le français natif (3,89 %). Au niveau type, le taux
reste au-dessus du nul (0,3908 contre 0,1488, p 0,0001) : ce n'est pas la répétition des jetons d'un petit nombre
de mots. Retirer les 11 types cognats anglais (469 jetons) ne baisse pas le taux (0,4809 ; les cognats seuls font
0,5139) : le signal n'est **pas** porté par les racines partagées. Les **clés sales** de l'artefact (17,4 % de clés
avec ponctuation de bord, cf. [`rapport-pont-dhatu-v14-fr.md`](rapport-pont-dhatu-v14-fr.md)) réparées et fusionnées
ramènent le taux à **0,4076** (p 0,0003) — même réserve que le pont natif : le signe tient, l'ampleur est un haut
de fourchette. 87 types observables sur les 93 mots des listes `FRANCAIS` présents dans l'artefact ; les 6 absents
sont `appartenir`, `contenir`, `d'abord`, `dedans`, `falloir`, `jusqu'ici` (`d'abord` et `jusqu'ici` sont
inatteignables par la tokenisation qui coupe l'apostrophe, comme dans le pont FR natif ; les 4 autres ne sont pas
dans les top-600 de la campagne).

**Par dhātu prédit (76 contenus uniques)** : COMM **0,6368** (413 obs), ITER **0,7123** (212), TRANS 0,3552 (563),
DECIDE **0,0402** (199), LOCATE 0,4873 (1 377), GROUP 0,5611 (565), SEQ 0,4920 (565). La table est validée **en
moyenne**, pas atome par atome : `λ → DECIDE` 0/155, `∆ → DECIDE` 0/36, `◇ → DECIDE` 8/8 ; `∃ → LOCATE` 671/1 377.
Le meilleur prédicteur constant (COMM) plafonne à 0,2594, la constante `∃ → LOCATE` vaut 0,1859 (marge de LOCATE)
— le taux observé 0,4848 les dépasse.

**Par document (76 contenus uniques, table seule, 10 000 tirages)** : 59 documents ont des observables ; **30/59**
ont un p ≤ 0,05 (brut, non corrigé pour tests multiples ; p médian 0,0392, moyenne 0,3012) ; 17/76 n'ont aucun
observable. Les plus gros : `ee621851` 309 obs, 0,6343, p 0,0026 ; `ae02f906` 238 obs, 0,5924, p 0,0034 ;
`86bd3f1f` 217 obs, 0,5760, p 0,0001 ; `5d1fb08e` 212 obs, 0,4387, p 0,0002. Détail des 76 dans le JSON.

### 3.2 OCR bruts — protocole exact du pont FR

| texte | car. | mots de contenu | observables | couverture | succès | taux | nul table | **p table** | RSN `signer_fr` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `par-doc/01_DOC` | 210 | 28 | 0 | 0,00 % | 0 | — | — | — | valide (couv. 0,167) |
| `par-doc/02_Choquette c. Chagnon` | 7 575 | 680 | 9 | 1,32 % | 2 | 0,2222 | 0,1576 | 0,4529 | valide (0,697) |
| `par-doc/05_DOC1` | 25 470 | 2 347 | 114 | 4,86 % | 52 | 0,4561 | 0,1558 | **0,0115** | valide (0,642) |
| `par-doc/06_DOC2` (quasi-double DOC1) | 19 101 | 1 842 | 90 | 4,89 % | 27 | 0,3000 | 0,1150 | 0,0743 | valide (0,597) |
| `par-doc/07_Assurance pour stagiaires` | 2 021 | 176 | 4 | 2,27 % | 3 | 0,7500 | 0,2152 | 0,1632 | valide (0,671) |
| `cegep_train_40k` (40 000 car.) | 40 000 | 3 897 | 192 | 4,93 % | 120 | 0,6250 | 0,1643 | **0,0001** | valide (0,638) |
| `cegep_val` | 12 159 | 1 094 | 55 | 5,03 % | 28 | 0,5091 | 0,1834 | **0,0042** | valide (0,663) |
| `cegep_test` (non français, exclu) | 10 355 | 1 482 | 6 | 0,40 % | 1 | 0,1667 | 0,2360 | 0,6274 | valide (0,323) |

**Pools OCR bruts** : **pool FR principal** (sans DOC2 quasi-double ni test non français ; 6 textes, 5 avec
observables) **374 observables, 205 succès, taux 0,5481**, couverture 4,55 % (374 / 8 222), nul table 0,1649,
**p 0,0001** ; contrôles : atomes 0,1804 (p 0,0001), listes 0,1637 (p 0,0001), listes échangées 0,1533 (p 0,0005).
Sensibilités : tous sauf test (avec DOC2) 464 obs, 0,5000, nul 0,1552, p 0,0006 ; sans DOC1 ni DOC2 260 obs,
0,5885, nul 0,1689, p 0,0001 ; **clés réparées** 397 obs, 184 succès, 0,4635, nul 0,1667, p 0,0001. Par dhātu
(pool principal) : COMM 0,6452 (62), ITER 0,5833 (12), TRANS 0,7037 (54), DECIDE **0,1200** (25), LOCATE 0,3701
(127), GROUP 0,7742 (62), SEQ 0,6875 (32). Les 8 RSN `signer_fr` sont acceptées par le codec.

### 3.3 Contrôles négatifs (10 000 tirages, graine 20261203)

| population | **table** (nul / p) | **atomes mélangés** (nul / p) | **listes mélangées** (nul / p) | **listes échangées** (nul / p) |
|---|---:|---:|---:|---:|
| campagne 186 docs | 0,1529 / **0,0001** | 0,1680 / **0,0001** | 0,1532 / **0,0001** | 0,1540 / **0,0005** |
| campagne 76 contenus uniques | 0,1512 / **0,0001** | 0,1676 / **0,0001** | 0,1542 / **0,0001** | 0,1546 / **0,0005** |
| niveau type (76) | 0,1488 / **0,0001** | 0,1535 / **0,0001** | 0,1538 / **0,0001** | 0,1487 / **0,0005** |
| OCR bruts (pool FR 374 obs) | 0,1649 / **0,0001** | 0,1804 / **0,0001** | 0,1637 / **0,0001** | 0,1533 / **0,0005** |

p minimal atteignable = 1/10 001 ≈ 0,0001. Les quatre contrôles s'effondrent vers 0,15–0,18 contre 0,48–0,55 :
ce n'est ni la table en général, ni la fréquence des atomes, ni la taille des listes qui porte le taux ; c'est
l'appariement mot ↔ atome et mot ↔ dhātu.

## 4. Comparaison avec l'anglais OCR (artefact existant, non recalculé)

`reports/pont-dhatu-v14-ocr.json` et `pont-dhatu-v14-ocr-pool.json` (8 textes OCR anglais de `work/ocr-eng/`,
décomposeur Panini, 10 000 permutations par document, pool 2 000 permutations, graine 20261129) : **1 552
observables, 793 succès, taux 0,511** contre un nul de table **0,1499** (**p 0,0005**), mélange 0,1669 (p 0,0005),
cosinus 0,9018 (p 0,0245). Par document : 0,4025 à 0,7590 (8/8 p ≤ 0,005). Les SHA-256 des 8 textes
`work/ocr-eng/*.txt` sont reportés dans le JSON ; aucune ré-OCR ni chargement du décomposeur n'a été refait.
**Comparaison prudente** : le français OCR brut (0,5481) et la campagne sur termes (0,4770–0,4848) sont du même
ordre que l'anglais OCR (0,511), mais les sources d'atomes diffèrent (lexique français appris par projection vs
décomposeur anglais), les textes diffèrent, et la campagne française est vue par un index top-600.

## 5. Ce qui pourrait le rendre faux

1. **Le texte brut de la campagne manque.** Les observables campagne sont un plancher (top-600, tokens ≥ 3,
   `STOP_FR|STOP_EN` amont, ré-OCR 150 dpi des 40 premiers milliers de caractères) ; la couverture est
   approximative et la comparaison au pont natif n'est pas strictement à dispositif égal. Le `rsn-ocr` de la
   campagne a été signé sur 20 000 car., `termes-ocr` sur 40 000 : ce ne sont pas exactement les mêmes fenêtres.
2. **Répétition et dépendance.** 186 lignes = 76 contenus uniques (110 copies de catalogues) ; le pool 186 gonfle
   les effectifs. Le contrôle par contenus uniques donne le même taux (0,4848 vs 0,4770), mais le p reste un p de
   jetons, pas de documents indépendants ; 30/59 documents sont significatifs sans correction pour tests multiples.
3. **Langue détectée, pas vérifiée.** `fra` est un seuil de mots-outils sur 4 000 car. ; 5 copies d'un contenu à
   extrait plutôt anglais sont signalées (effet quasi nul : 2 observables). Le `cegep_test` non français montre
   qu'un texte hors langue tombe à 0,1667 (nul 0,2360, p 0,63) — le taux peut donc refléter la langue autant que le
   pont si un document est mal étiqueté.
4. **Artefact bruité et clés sales.** L'artefact V14 français est une projection apprise (corrélation 0,340 en
   5 folds), pas un lexique ; 17,4 % des clés portent une ponctuation de bord. Réparées, le taux baisse (campagne
   0,4848 → 0,4076, p 0,0003 ; OCR brut 0,5481 → 0,4635, p 0,0001), comme dans le pont FR natif (0,4671 →
   0,3539). L'ampleur mesurée est donc un **haut de fourchette** ; le signe, lui, survit.
5. **Listes et table de la même main.** 128 mots français, 35 absents de l'artefact, 6 jamais observés dans la
   campagne ; table déclarée a priori mais par l'auteur ; p conditionnel à cette table. Le pont est validé en
   moyenne mais pas atome par atome (`λ`, `∆` en DECIDE échouent complètement ; DECIDE global 0,04–0,12).
6. **OCR bruité sans vérité terrain.** La WER des corpus OCR n'est pas mesurée (`rapport-ocr-cegep.md`), l'OCR
   est brut (rotation, colonnes, césures non traités) ; le bruit OCR n'a pas effondré le taux sur ces textes, mais
   un scan très dégradé reste non testé.
7. **Pas de cosinus ni de vecteur 7D** ici, pas de direction inverse, pas de syntaxe : mesure lexicale en sac de
   mots, héritée du lexique et des listes.

## 6. Blocage, levée, fichiers, commandes

- **Aucun blocage total.** Blocage partiel : texte brut des 186 documents OCR de la campagne non conservé. Pour le
  lever : ré-OCRer les PDF sources (chemins dans `termes-ocr.jsonl`, champ `path`) avec `work/ocr/root/usr/bin/tesseract`
  (`-l fra+eng`, 150 dpi), ou faire écrire le texte brut par `ocr_scans.py` (outil partagé, hors périmètre ici).
- **Reproduire** (CPU, ~212 s) :
  `python3 tools/mesurer_pont_ocr_fr.py --json reports/n6-7-ocr-fr.json`
- **Tester** (CPU, 0,3 s) : `python3 tools/tests/test_pont_ocr_fr.py` → 4/4 (table 14→7 et fichier gelé,
  tokenisation/termes, texte mini + `signer_fr` RSN valide, contrôles signal/bruit/reproductibilité).
  Vérifiés verts aussi : `python3 tools/tests/test_n1_neural_rsn.py` (6/6) et
  `python3 tools/tests/test_rsn_noyau.py` (5/5) — aucun outil partagé modifié.
- **Fichiers créés** : `tools/mesurer_pont_ocr_fr.py`, `tools/tests/test_pont_ocr_fr.py`,
  `reports/rapport-n6-7-ocr-fr.md`, `reports/n6-7-ocr-fr.json`, `work/n6-7-ocr-fr/run-final.log`.
  Sources relues (non modifiées) : `reports/pont-dhatu-v14-ocr.json`, `pont-dhatu-v14-ocr-pool.json`,
  `table-pont-dhatu-v14.json`, `rapport-pont-dhatu-v14-fr.md`, `rapport-pont-dhatu-v14.md`,
  `tools/dhatu_v14.py`, `tools/dhatu_v14_fr.py`, `tools/drave_quotidien.py`, `tools/lexique_v14.py`,
  `work/dossier-vivant/ocr-index.jsonl`, `rsn-ocr/`, `termes-ocr.jsonl`, `work/ocr/cegep64/par-doc/`,
  `work/ocr/cegep64/propre/`, `data/corpus_ocr_cegep/test.txt`.

**Ligne de roadmap** : **N6.7** (le pont des vocabulaires, N6). **Suite** : conserver le texte brut OCR de la
campagne (ou ré-OCRer) pour rejouer le protocole exact sur les 186 documents ; reconstruire l'artefact avec des clés
propres ; pré-enregistrer listes et table par un tiers ; tester un scan volontairement très dégradé.
