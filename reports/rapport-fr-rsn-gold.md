# Gold structure/style fr-RSN (F1a) — structure 87,50 % (macro F1 90,54 %, p 0,001), style 93,75 % (macro F1 96,43 %, p 0,001)

> **Ligne de roadmap** : **F1a** (fr-RSN, gold structure/style déclaré) · **Date** : 2026-12-21
> **Suite** : le correctif ciblé `--`/listes et le gold tenu à l'écart sont dans
> [`rapport-fr-rsn-gold-bis.md`](rapport-fr-rsn-gold-bis.md) (gold1 89,77 %, gold2 93,33 %) et la version finale dans [`rapport-fr-rsn-gold-ter.md`](rapport-fr-rsn-gold-ter.md) ;
> cette fiche reste la baseline avant correctif.
> **Verdict** : ✅ **le détecteur flou gelé — aucune règle ajustée sur le gold — obtient
> 87,50 % de justesse sur 88 blocs de structure** (77/88 ; majorité 52,27 % ; hasard stratifié
> 29,84 % ; **macro F1 90,54 %**) et **93,75 %** sur 16 extraits de style (15/16 ; majorité
> 25 % ; **macro F1 96,43 %**), avec **p = 0,001** (1 000 permutations des étiquettes) pour
> les deux. Les erreurs sont nommées : **8 paragraphes → dialogue** (prose à citations
> d'Alice), **2 listes → dialogue** (listes Markdown à tirets longs), **1 titre → paragraphe**,
> et **1 strophe → exclamatif** (une strophe contenant `!` a un degré exclamatif 1,0 >
> vers 0,36). **Dispositif** : gold **d'agent déclaré** (pas humain) dans
> [`fr-rsn-gold.json`](fr-rsn-gold.json) : 88 blocs (15 aléatoires par document Gutenberg +
> les 43 blocs de `docs/implantation/format-rsn.md`, graine 20261221, extraits bruts lus
> sans voir les prédictions) et 16 extraits de style (4 vers d'Alice, 4 répliques de Roméo,
> 4 sections structurées de `format-rsn.md`, 4 articles de l'UDHR). **Ce qui pourrait le
> rendre faux** : gold d'agent, pas humain ; le découpage en blocs est celui du modèle
> (on mesure le type, pas la frontière) ; classes rares (vers, citation : 1 exemple) ;
> style = argmax sur 7 dimensions co-actives ; échantillon petit. **JSON** :
> [`fr-rsn-gold-mesure.json`](fr-rsn-gold-mesure.json) ·
> **Outil** : [`../tools/fr_rsn_gold.py`](../tools/fr_rsn_gold.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py) (2 tests) ·
> **Modèle** : [`../tools/fr_rsn.py`](../tools/fr_rsn.py) (règles gelées avant annotation).

## 1. La question

F0–F3 avaient mesuré le modèle sur des documents entiers, mais la qualité des **8 types de
blocs** et des **7 degrés de style** n'était contrôlée que par des tests unitaires et la
séparation de documents (sonde 81,25 % LOO). F1a pose la question : *les règles floues
gelées classent-elles correctement des blocs et des extraits annotés indépendamment ?*
Le gold a été constitué **après** le gel du détecteur (F0) et **sans regarder ses
prédictions** ; aucune règle n'a été modifiée depuis.

## 2. Le gold

| volet | échantillon | annotation |
|---|---|---|
| **structure** | **88 blocs** : 15 aléatoires par document Gutenberg (UDHR, Alice, Roméo) + les **43 blocs** de `format-rsn.md` ; graine 20261221 ; extraits bruts (3 premières lignes, 220 car.) | 8 types : titre, paragraphe, vers, dialogue, liste, tableau, code, citation ; taxonomie dans [`fr-rsn-gold.json`](fr-rsn-gold.json) |
| **style** | **16 extraits réels** : 4 strophes d'Alice, 4 répliques de Roméo, 4 sections structurées de `format-rsn.md`, 4 articles de l'UDHR | classe attendue = dimension dominante attendue (`vers`, `dialogue`, `technique`, `prose_dense`) ; prédiction = argmax des 7 degrés |

**Contrôles** : exactitude, baseline majoritaire, hasard stratifié, **1 000 permutations**
des étiquettes (graine 20261221, `p = (1 + #{nul ≥ observé}) / 1001`), matrice de confusion et
F1 par classe. **Gold d'agent déclaré** : l'annotation a été faite par l'agent à partir des
extraits bruts, pas par un humain ; c'est une limite nommée, pas un gold humain.

## 3. Structure : 87,50 %, macro F1 90,54 %, p = 0,001

| mesure | valeur |
|---|---:|
| blocs | **88** |
| justesse | **0,8750** (77/88) |
| baseline majoritaire (`paragraphe`) | 0,5227 (46/88) |
| hasard stratifié | 0,2984 |
| **macro F1** (8 classes) | **0,9054** |
| contrôle permuté (1 000) | nul 0,2981 ± 0,0411, max 0,4432, **p = 0,001** |

**Par document** : `udhr_fr` **1,000** (15/15) ; `format_rsn_md` **0,9535** (41/43) ;
`romeo_fr` **0,9333** (14/15) ; `alice_fr` **0,4667** (7/15) — la prose à citations d'Alice
est le point faible.

**Par classe** :

| classe | support | prédit | précision | rappel | F1 |
|---|---:|---:|---:|---:|---:|
| citation | 1 | 1 | 1,000 | 1,000 | 1,000 |
| code | 4 | 4 | 1,000 | 1,000 | 1,000 |
| dialogue | 13 | 23 | 0,565 | 1,000 | 0,722 |
| liste | 4 | 2 | 1,000 | 0,500 | 0,667 |
| paragraphe | 46 | 39 | 0,974 | 0,826 | 0,894 |
| tableau | 6 | 6 | 1,000 | 1,000 | 1,000 |
| titre | 13 | 12 | 1,000 | 0,923 | 0,960 |
| vers | 1 | 1 | 1,000 | 1,000 | 1,000 |

**Les 11 erreurs, nommées** : **8 `paragraphe` → `dialogue`** (blocs de prose d'Alice
contenant des citations) ; **2 `liste` → `dialogue`** (listes Markdown à tirets longs que
la règle `dialogue` capte avant `liste`) ; **1 `titre` → `paragraphe`** (ligne de couverture
« The Project Gutenberg eBook of Roméo et Juliette » dans `romeo_fr`). Sur les 15 blocs
d'Alice, 7 sont corrects (4 paragraphes, 2 titres, 1 vers) et 8 sont ces paragraphes à
citations. Le rappel de `dialogue` est 1,000 mais sa précision 0,565 : la règle est **trop
large** sur les citations et les listes à tirets.

## 4. Style : 93,75 %, macro F1 96,43 %, p = 0,001

| mesure | valeur |
|---|---:|
| extraits | **16** |
| justesse | **0,9375** (15/16) |
| baseline majoritaire | 0,2500 |
| **macro F1** (4 classes attendues) | **0,9643** |
| contrôle permuté (1 000) | **p = 0,001** |

**Par classe** : `dialogue` 4/4, `technique` 4/4, `prose_dense` 4/4, `vers` 3/4 (F1 0,857).
**L'erreur unique** : l'extrait `vers_3` (« Le conteur (espoir chimérique!)… ») obtient
`exclamatif = 1,00` contre `vers = 0,36` parce qu'il contient un `!` ; l'argmax choisit
`exclamatif` alors que la classe attendue est `vers`. C'est une **co-activation** de
dimensions (vers + exclamatif) que l'argmax unique ne représente pas ; le degré `vers`
reste 0,36, non nul.

## 5. Ce qui pourrait rendre ce résultat faux

1. **Gold d'agent déclaré, pas humain** : 88 blocs et 16 extraits annotés par l'agent ;
   aucun accord inter-annotateurs, aucune relecture humaine. Les règles étaient gelées avant
   l'annotation, mais l'agent connaissait la taxonomie et le modèle.
2. **Découpage du modèle** : les blocs sont ceux du parseur (`fr_rsn`), donc F1a mesure le
   **type** d'un bloc déjà découpé, pas la qualité des frontières de blocs.
3. **Classes rares** : `vers` et `citation` n'ont **qu'un** exemple de gold chacune ; leur
   F1 = 1,000 est fragile. `alice_fr` est sous-représenté (15 blocs, dont 12 paragraphes) et
   concentre les erreurs ; le gold de format-rsn (43 blocs) pèse la moitié de l'échantillon.
4. **Pas de correction après le gold** : les règles sont restées gelées ; les 8 paragraphes →
   dialogue et 2 listes → dialogue sont des défauts **mesurés** que F1a-bis devra corriger
   sur un **second** échantillon tenu à l'écart, pour éviter de sur-ajuster ce gold.
5. **Style = argmax d'un vecteur de 7 degrés** : les dimensions ne sont pas exclusives
   (une strophe peut être `vers` et `exclamatif`) ; la classe attendue unique force un
   argmax. Le gold de style est ciblé (4 classes, 4 extraits chacune), pas un échantillon
   aléatoire de documents.
6. **Contrôle par permutations** : 1 000 tirages sur 88/16 étiquettes ; p = 0,001 est la
   borne de résolution (1/1001) ; il teste le signal, pas l'accord humain.
7. **Le gold contient des extraits des documents du banc** : il sert à mesurer les règles
   (pas à entraîner un modèle) ; aucun apprentissage n'a lieu dessus.

## 6. Décision et prochaine action

**F1a est mesuré, écrit et rejouable** : le détecteur flou gelé classe correctement
87,50 % des blocs (macro F1 90,54 %, p = 0,001) et 93,75 % des extraits de style
(p = 0,001), avec ses erreurs nommées (dialogue sur prose citée et listes à tirets ;
exclamatif sur strophe). **Prochaine action F1a-bis** : corriger la règle `dialogue`
(citations en prose et listes à tirets) et évaluer sur un **second** gold tenu à l'écart
ou un accord humain ; **F3/T2** : brancher le pack `fr-RSN` dans les modules langue de
traduction.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-gold.json`](fr-rsn-gold.json) | gold : 88 blocs (id, doc, bloc, type, extrait, taxonomie) + 16 extraits de style |
| [`fr-rsn-gold-mesure.json`](fr-rsn-gold-mesure.json) | résultat strict : justesse, baselines, F1, confusion, permutations, style |
| [`../tools/fr_rsn_gold.py`](../tools/fr_rsn_gold.py) | évaluateur et CLI (`--json`, `--permutations`) |
| [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py) | 2 tests (évaluation, refus) |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | détecteur gelé (aucune règle ajustée sur ce gold) |

```bash
python3 tools/fr_rsn_gold.py --json reports/fr-rsn-gold-mesure.json
python3 tools/tests/test_fr_rsn_gold.py -v
```

## 8. Verdict

- **Structure** : **87,50 %** (majorité 52,27 %, hasard stratifié 29,84 %), macro F1
  **90,54 %**, **p = 0,001** ; défauts nommés : dialogue sur prose citée (8) et listes
  Markdown à tirets (2), titre → paragraphe (1).
- **Style** : **93,75 %**, macro F1 **96,43 %**, **p = 0,001** ; une co-activation
  `vers + exclamatif` fait perdre 1 extrait sur 16.
- **Le gold est déclaré agent, gelé avant annotation, avec ses limites** ; il donne à F1b
  une cible pour corriger `dialogue`/`liste` sans toucher au reste.
