# T1 — La baseline RSN/interlingua est négative sur les 30 directions du banc V1 : chrF 15,87 contre plancher 23,33 (−7,46) ; le pivot interlingua est fidèle (11 180/11 180) mais ne transfère pas la langue

> **Ligne de roadmap** : **T1 / R53** · **Date** : 2026-12-21 · **Verdict** : ❌ **NÉGATIF** (attendu, honnête) — le pipeline existant **surface → RSN → interlingua → surface** (`n1_surface.encoder/decoder` + `interlingua` + `formats.rendre console-texte`) **n'atteint le plancher sur aucune des 30 directions `banc_v1`** : **chrF moyen 15,87 contre un plancher copie source 23,33** (**delta −7,46** ; IC bootstrap apparié par direction dans le JSON), et **0/30 directions positives**. Le bras **RSN seul** (sans interlingua) est à **15,42** (−7,91) ; l'étape interlingua/format ajoute **+0,45** par le conteneur `TITRE:/PARAGRAPHE:` mais **100 % des projections interlingua sont fidèles** (**11 180/11 180** en V1, **11 448/11 448** avec Pride) et **aucune sortie ne change quand la langue cible est permutée** (0/30 directions) : **aucun module existant ne réalise une surface en langue cible**.
> **Dispositif** : pré-enregistrement [`work/traduction-rsn/t1/prereg-t1.md`](../work/traduction-rsn/t1/prereg-t1.md) (`T1-RSN-PREREG-V1`, SHA-256 `ca2bd25e…`, écrit le 21/12 à 10 h 30, 5 min avant les sorties) ; outil [`tools/traduction_rsn_t1.py`](../tools/traduction_rsn_t1.py) ; tests [`test_traduction_rsn_t1.py`](../tools/tests/test_traduction_rsn_t1.py) (**8 tests**) ; JSON strict [`traduction-rsn-t1.json`](traduction-rsn-t1.json) ; tracé par exemple `work/traduction-rsn/t1/resultats-par-exemple.jsonl`, échantillon `work/traduction-rsn/t1/echantillon-t1.md`.
> **Banc** : T0 figé (`sha256_canonique` `df656ad1…`), **split test seul**, **16 paires dans les deux sens** (15 `banc_v1` + 1 exploratoire Pride EN→DE), **5 724 paires test** (11 448 exécutions) ; aucun entraînement, aucun réglage ni sélection sur le test.

## 1. Les chiffres

- **Banc V1 (15 paires, 30 directions)** : **macro plancher 23,33** · **macro RSN 15,42** · **macro RSN+interlingua 15,87** · **delta plein − plancher −7,46** · micro plancher 23,80 / RSN 16,38 / plein 16,84 · **0/30 directions positives**.
- **Exploratoire Pride EN→DE** (hors macro V1) : plancher **20,82** · RSN **7,15** · plein **8,00** (en→de 20,35 → 13,20 ; de→en 21,28 → 2,81).
- **Contrôles négatifs (V1)** : surface source = **plancher 23,33** ; sortie vide = **0** ; paragraphes mélangés (référence décalée) = **11,27** (inférieur au bras plein dans **28/30** directions ; les 2 exceptions sont `de→en`, où la sortie est déjà au bruit : 2,20 contre 2,46) ; **langue cible permutée** : **0/30** directions changent ne serait-ce qu'une sortie non vide (`taux_changement = 0,000` partout) — le contrôle attendu **échoue**, ce qui prouve que la langue cible n'entre que dans l'annotation de format et n'est jamais réalisée.
- **Couverture du contrat** : `interlingua_ok` **11 180/11 180** (V1) et **11 448/11 448** (16 paires), `format_ok` **11 180/11 180**, **0 refus RSN** ; **442/11 180** sorties RSN vides en V1 (3,95 %) — concentrées sur l'allemand et l'espagnol (voir diagnostic).
- **Rejeu et traçabilité** : chaque exemple porte ses hashes source/référence/sorties, ses compteurs RSN et ses scores dans `work/traduction-rsn/t1/resultats-par-exemple.jsonl` (SHA-256 `79c23c6a…`) ; pré-enregistrement respecté (`mtime` 10:30:36 < trace 10:35:10).

### Par direction (macro des 15 paires V1)

| groupe | directions | n | plancher | RSN | RSN+interlingua | décalée | chg. langue permutée max |
|---|---:|---:|---:|---:|---:|---:|---:|
| en→fr | 12 | 4 740 | 23,23 | 13,66 | 14,43 | 10,68 | 0,000 |
| fr→en | 12 | 4 740 | 23,92 | 20,29 | 20,38 | 13,08 | 0,000 |
| en→es | 1 | 701 | 19,49 | 10,80 | 11,60 | 8,96 | 0,000 |
| es→en | 1 | 701 | 19,62 | 7,88 | 8,89 | 7,92 | 0,000 |
| en→de | 2 | 149 | 23,39 | 16,47 | 16,77 | 15,55 | 0,000 |
| de→en | 2 | 149 | 24,12 | 1,80 | 2,20 | 2,46 | 0,000 |

### Par paire (test T0, deux sens)

| paire | statut | n test | sens A | plancher A | RSN A | plein A | sens B | plancher B | RSN B | plein B |
|---|---|---:|---|---:|---:|---:|---|---:|---:|---:|
| `alice-au-pays-des-merveilles_en-fr` | banc_v1 | 104 | en->fr | 19,59 | 12,08 | 12,89 | fr->en | 20,45 | 18,34 | 18,36 |
| `bel-ami_en-fr` | banc_v1 | 413 | en->fr | 22,38 | 13,14 | 14,11 | fr->en | 22,77 | 18,49 | 18,86 |
| `crime-et-chatiment_en-es` | banc_v1 | 701 | en->es | 19,49 | 10,80 | 11,60 | es->en | 19,62 | 7,88 | 8,89 |
| `frankenstein_en-de` | banc_v1 | 128 | de->en | 22,96 | 2,40 | 2,93 | en->de | 21,95 | 15,35 | 15,76 |
| `germinal_en-fr` | banc_v1 | 415 | en->fr | 24,98 | 16,36 | 16,86 | fr->en | 25,13 | 21,96 | 22,01 |
| `la-mare-au-diable_en-fr` | banc_v1 | 114 | en->fr | 22,24 | 13,54 | 14,14 | fr->en | 22,74 | 20,13 | 20,28 |
| `le-pere-goriot_en-fr` | banc_v1 | 267 | en->fr | 24,33 | 13,73 | 14,41 | fr->en | 23,59 | 19,91 | 20,01 |
| `le-rouge-et-le-noir_en-fr` | banc_v1 | 587 | en->fr | 28,00 | 19,42 | 19,69 | fr->en | 27,27 | 24,19 | 24,18 |
| `madame-bovary_en-fr` | banc_v1 | 454 | en->fr | 23,34 | 14,46 | 15,20 | fr->en | 23,76 | 20,32 | 20,43 |
| `metamorphosis_en-de` | banc_v1 | 21 | de->en | 25,27 | 1,20 | 1,47 | en->de | 24,83 | 17,59 | 17,79 |
| `monte-cristo_en-fr` | banc_v1 | 430 | en->fr | 21,77 | 13,31 | 13,93 | fr->en | 22,66 | 19,91 | 19,91 |
| `pride_prejudice_en-de` | exploratoire | 134 | de->en | 21,28 | 1,81 | 2,81 | en->de | 20,35 | 12,48 | 13,20 |
| `romeo-et-juliette_en-fr` | banc_v1 | 178 | en->fr | 20,99 | 6,94 | 8,67 | fr->en | 23,55 | 17,06 | 17,47 |
| `tour-du-monde-80-jours_en-fr` | banc_v1 | 194 | en->fr | 23,69 | 13,34 | 14,12 | fr->en | 25,40 | 21,38 | 21,29 |
| `trois-mousquetaires_en-fr` | banc_v1 | 1340 | en->fr | 25,55 | 14,57 | 15,29 | fr->en | 25,76 | 20,87 | 20,94 |
| `vingt-mille-lieues_en-fr` | banc_v1 | 244 | en->fr | 21,95 | 13,00 | 13,80 | fr->en | 23,94 | 20,97 | 20,83 |

### Diagnostic de couverture RSN par langue source (16 paires, 11 448 exécutions)

| langue | n | prédications / paragraphe | candidats / paragraphe | sorties RSN vides | interlingua ok | format ok |
|---|---:|---:|---:|---:|---:|---:|
| en | 5 724 | 8,97 | 228,27 | 3,79 % | 5 724/5 724 | 5 724/5 724 |
| fr | 4 740 | 14,80 | 229,63 | 1,12 % | 4 740/4 740 | 4 740/4 740 |
| es | 701 | 4,04 | 187,49 | 20,40 % | 701/701 | 701/701 |
| de | 283 | 1,61 | 338,86 | 31,45 % | 283/283 | 283/283 |

## 2. Dispositif et contrôles

- **Pipeline exact** : `n1_surface.encoder(texte, langue_src)` → RSN v1 ; `corps_canonique(etat)` ; `n1_surface.decoder(etat)` (bras RSN) ; objet interlingua `creer_objet("document", corps_doc, annotation du corps canonique)` → `projeter_rsn` → `deprojet_rsn` → `equivalents` ; puis `formats.rendre(corps, "console-texte", langue=cible)` (bras primaire). Aucun poids, lexique, corpus ou seuil existant n'a été modifié ; aucun entraînement ; aucune sélection sur le test.
- **Métrique** : `tools.traduction_rsn_commun.chrf` (n=1..6, β=2, échelle 0–100) ; plancher copie source recalculé sur les mêmes paires test (il redonne les planchers T0 : Alice en→fr 19,59, Crime en→es 19,49, Le Rouge en→fr 28,00, etc.) ; IC95 bootstrap 2000 tirages (graine 0) et IC de la différence appariée par direction dans le JSON.
- **Contrôles** : copie source = plancher (contrôle inclus dans la table) ; sortie vide = 0 ; langue cible permutée = `formats.rendre(..., langue=langue_src)` (les étapes amont ne dépendent pas de la langue cible) — **0 changement** ; paragraphes mélangés = `chrF(sortie_i, référence_{i+1})` — **11,27** macro V1 contre **15,87** apparié. Le contrôle langue cible **échoue** comme prévu : il n'existe pas de réalisation L2.
- **Échantillon** : `work/traduction-rsn/t1/echantillon-t1.md` (2 par direction, 64 exemples) : les sorties sont des **morceaux de la langue source** (ex. Alice EN→FR : `Only a thimble.` ou `They to her And to him She a good character But.`), ce qui n'est pas une traduction ; l'étape interlingua ne fait qu'envelopper `TITRE: rsn / PARAGRAPHE: …`.
- **Fidélité interlingua** : la projection RSN↔interlingua est **réversible 11 180/11 180** (V1) et `formats.rendre` réussit **11 180/11 180** ; le blocage n'est ni le format ni la preuve, mais l'absence d'analyseur/réalisateur multilingue.

## 3. Ce que ça apprend, et ce qui pourrait le rendre faux

- **La langue cible n'est jamais réalisée** : le décodeur `n1_surface.decoder` rend les **formes de la langue source** (il ignore la langue cible, et le contrôle permuté ne change aucune sortie) ; l'étape interlingua transporte le corps canonique et un format, elle ne traduit pas. Le verrou de T1 est donc **nommé** : modules langue (analyse + réalisation) avant tout décodeur (T2), pas un réglage de décodeur (T3).
- **Le progrès apparent fr→en (20,38 vs plancher 23,92) n'est pas une traduction** : les formes françaises recopiées partagent des caractères, des noms propres et de la ponctuation avec la référence anglaise ; le chrF de surface récompense cette ressemblance. À l'inverse, EN→FR (14,43 vs 23,23) et l'ES (11,60 vs 19,49) montrent le coût de mots de la mauvaise langue.
- **L'allemand s'effondre à l'analyse** : 1,61 prédication/paragraphe et 31,45 % de sorties RSN vides contre 14,80 et 1,12 % en français ; `de→en` tombe à 2,20 contre un plancher 24,12, et son contrôle « paragraphes mélangés » (2,46) ne baisse pas car la sortie est déjà au bruit. `en→de` reste sous le plancher (16,77 vs 23,39) même si le décodeur recopie les formes anglaises.
- **Ce qui pourrait le rendre faux** : (1) `n1_surface` est l'heuristique monolingue existante, pas un traducteur ; le mesurer ne teste pas la qualité d'un décodeur RSN (T3), seulement ce que les modules actuels savent faire ; (2) le conteneur `console-texte` ajoute des caractères qui **augmentent** légèrement le chrF du bras plein (+0,45) par rapport au bras RSN — ce n'est pas du sens ; (3) le plancher et les scores partagent la même métrique de surface, et un recopiage partiel de la source peut flatter un score ; (4) le banc T0 reste limité aux paires 1:1 et aux défauts d'édition déjà nommés (Wikisource FR, Pride exploratoire, Vingt mille lieues abrégé) ; (5) aucun humain n'a jugé les sorties ; (6) le diagnostic de couverture mélange les 15 paires V1 et Pride dans ses totaux (la macro V1 l'exclut) ; (7) le pré-enregistrement vit dans `work/` (non versionné), mais son SHA-256 est dans le JSON et son `mtime` précède la trace.
- **Ce que T1 ne fixe pas** : le sens exact de « simple » (phrase vs paragraphe), l'élargissement du corpus et l'éventuel professeur local Qwen restent des décisions humaines consolidées dans `en-cours`.

## 4. Décision et prochaine action

**T1 est fait et négatif** : sur le banc T0, la baseline RSN/interlingua existante est **sous le plancher sur chaque direction** (0/30 V1), ne conditionne pas à la langue cible, et son pivot interlingua est **fidèle** (11 448/11 448) sans réalisation L2. Le verrou pour T2 est chiffré : **analyse/réalisation par langue** — commencer par **en/fr**, puis **de/es** ; l'allemand (1,61 prédication/paragraphe, 31,45 % de sorties vides) et l'espagnol (20,40 % de vides) sont les premiers trous à combler avant tout entraînement de décodeur T3. **Prochaine action : T2** — spécifier l'implantation dans `docs/implantation/` (analyse, réalisation, trace), construire le lexique/morphologie et la réalisation RSN→surface par langue, mesurer couverture lexicale et parité Python/Rust, puis rejouer ce même banc et ces mêmes contrôles.

**JSON strict** : [`traduction-rsn-t1.json`](traduction-rsn-t1.json) · **Banc T0** : [`rapport-traduction-rsn-t0.md`](rapport-traduction-rsn-t0.md) · **Roadmap** : [`roadmap-t-traduction.md`](../docs/pilotage/roadmap-t-traduction.md) · **Fiche** : [`R53`](../docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md) · **Audit** : [`rapport-rsn-traduction-gutenberg.md`](rapport-rsn-traduction-gutenberg.md).
