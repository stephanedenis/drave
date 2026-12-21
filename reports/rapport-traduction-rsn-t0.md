# T0 — Le banc Gutenberg multilingue au paragraphe est figé : 16 paires, 26 321 paires 1:1, plancher chrF macro 23,01, fuite 0

> **Ligne de roadmap** : **T0 / R53** · **Date** : 2026-12-21 · **Verdict** : ✅ **banc T0 figé et reproductible** — l'inventaire est nommé (17 œuvres documentées, 39 fichiers, 4 langues, **16 paires** : 12 en→fr, 1 en→es, 3 en→de, plus **1 paire bloquée** Dracula), l'alignement au paragraphe est mesuré et validé (**26 321 paires 1:1**), les splits train/val/test sont disjoints par chapitre/bloc avec **0 fuite exacte résiduelle**, et le **plancher chrF « copie source »** est calculé par paire : **macro test 23,01**, **micro test 23,61**, **référence décalée 14,69**, sortie vide 0. **15 paires** forment le banc V1 ; **1 paire est exploratoire** (Pride and Prejudice EN→DE, traduction allemande libre de 1830, alignement localement instable).
> **Dispositif** : [`tools/traduction_rsn_t0.py`](../tools/traduction_rsn_t0.py) + [`tools/traduction_rsn_commun.py`](../tools/traduction_rsn_commun.py) + [`test_traduction_rsn_t0.py`](../tools/tests/test_traduction_rsn_t0.py) (17 tests) ; sorties non versionnées dans `work/traduction-rsn/` (inventaire, bench JSONL, échantillon), JSON strict versionné [`traduction-rsn-t0.json`](traduction-rsn-t0.json).
> **Suite** : **T1** — baseline RSN/interlingua sur ce banc (en→fr puis fr→en), avec contrôles surface source, langue permutée et paragraphes mélangés.

## 1. Ce qui est figé (chiffres)

- **Corpus** : `data/livres_paralleles` (13 œuvres, paires en/fr et en/es) + `Panini/data/gutenberg_multilingual_verified` (6 œuvres, dont 3 paires en/de retenues ; Alice et Tour du monde y sont des copies des mêmes fichiers). **17 œuvres** documentées, **39 fichiers**, **4 langues** (en, fr, de, es). Décision de langues initiales : **en→fr d'abord** (12 paires), puis **en→de** (3) et **en→es** (1). Aucune langue hors corpus n'est revendiquée.
- **Paires bloquée / écartée** : **Dracula en→fr** est **bloquée** — `dracula_fr.txt` de Panini est un autre texte anglais (« Vocations Explained », 87 871 octets) et non la traduction française (EN 870 683 octets) ; `bel-ami/en_wikisource_partiel.txt` est écarté comme doublon partiel (51 672 mots). Les autres versions manquantes/partielles sont nommées dans l'inventaire (Monte-Cristo FR tome I 31/117 chapitres, Crime ES 40 unités contre EN 41, préface Roméo FR 3 871 mots coupée, appareil critique de Bovary exclu, édition anglaise de Vingt mille lieues abrégée).
- **Alignement** : 26 321 perles **1:1** (un paragraphe source, un paragraphe cible) retenues sur les 16 paires ; les perles multi-paragraphes (découpes d'édition) et non appariées sont comptées et écartées. Le détail par paire (beads, multi, non appariés) est dans le JSON.
- **Splits** : **train 17 886 / val 2 711 / test 5 724** après contrôle de fuite ; split par chapitre (ou bloc synthétique de 20 paragraphes quand les deux textes n'ont pas de titres), 70/10/20, graine 20261221, pas de chapitre partagé entre deux splits.
- **Plancher chrF** (copie source = `chrF(surface source, référence cible)`, test) : **macro banc V1 23,01** (15 paires), **micro 23,61**, **inverse (cible→source) 23,66**, **référence décalée d'un paragraphe 14,69**, sortie vide 0. Le plancher par paire va de **19,49** (Crime EN→ES) à **28,00** (Le Rouge et le Noir EN→FR). *Ce plancher est propre au banc littéraire au paragraphe ; le seuil **39,6** de R52 reste la cible T3/T4, pas une mesure acquise ici.*
- **Fuite** : sur tous les splits et toutes les paires, hash sha256 du texte normalisé (casse/espaces) sur source **et** cible ; quasi-doublons 5-grammes de mots (Jaccard ≥ 0,8) par langue et par côté. **10 doublons exacts + 1 quasi-doublon retirés du train**, **0 fuite exacte résiduelle** entre train et val/test.
- **Rejeu** : deux exécutions complètes consécutives donnent le même manifeste de bench canonique (`sha256_canonique` `df656ad1bd046931933875cbfa6f42ce1a12c4f490c4876678c1ec024adb0a60`) ; les 17 tests unitaires passent.
- **Échantillon** : 2 paires par paire (32 paires, 30 % et 70 % du bench) lues : **31/32 correspondent** ; la seule réserve est un décalage d'une réplique (Tour du monde, chapitre 28, « on the other side » / « à douze milles »). L'échantillon est écrit dans `work/traduction-rsn/echantillon.md` et hashé dans le JSON.

### Table par paire

| paire | statut | mode | unités | 1:1 | train/val/test | plancher test [IC95] | décalée | n-grammes tenus r0 / r±1 / mélange | nombres r0 (n) |
|---|---|---|---:|---:|---|---:|---:|---|---|
| `alice-au-pays-des-merveilles_en-fr` | banc_v1 | par_chapitre | 12 | 659 | 472/83/104 | 19.59 [18.7,20.5] | 13.65 | 0.271 / 0.293 / 0.023 | 0.00 (0) |
| `bel-ami_en-fr` | banc_v1 | global | 18 | 1485 | 894/178/413 | 22.38 [21.8,23.0] | 13.60 | 0.354 / 0.374 / 0.005 | 0.60 (20) |
| `crime-et-chatiment_en-es` | banc_v1 | crime_custom | 34 | 2228 | 1322/205/701 | 19.49 [19.0,20.0] | 12.32 | 0.121 / 0.140 / 0.007 | 0.38 (8) |
| `frankenstein_en-de` | banc_v1 | par_chapitre | 27 | 524 | 346/50/128 | 21.95 [21.5,22.4] | 17.83 | 0.128 / 0.154 / 0.027 | 0.55 (11) |
| `germinal_en-fr` | banc_v1 | global | 40 | 2430 | 1748/267/415 | 24.98 [24.4,25.6] | 14.16 | 0.415 / 0.424 / 0.004 | 0.43 (30) |
| `la-mare-au-diable_en-fr` | banc_v1 | global | 20 | 537 | 351/72/114 | 22.24 [21.3,23.2] | 16.43 | 0.293 / 0.332 / 0.017 | 0.00 (1) |
| `le-pere-goriot_en-fr` | banc_v1 | global | 86 | 1314 | 926/121/267 | 24.33 [23.5,25.1] | 13.46 | 0.272 / 0.305 / 0.005 | 0.62 (13) |
| `le-rouge-et-le-noir_en-fr` | banc_v1 | global | 74 | 2472 | 1656/229/587 | 28.00 [27.5,28.4] | 17.16 | 0.437 / 0.443 / 0.004 | 0.66 (109) |
| `madame-bovary_en-fr` | banc_v1 | global | 35 | 1809 | 1215/140/454 | 23.34 [22.7,24.0] | 13.77 | 0.452 / 0.462 / 0.006 | 0.25 (57) |
| `metamorphosis_en-de` | banc_v1 | global | 3 | 70 | 23/26/21 | 24.83 [24.1,25.6] | 22.09 | 0.169 / 0.291 / 0.084 | 0.00 (0) |
| `monte-cristo_en-fr` | banc_v1 | par_chapitre | 31 | 2201 | 1617/154/430 | 21.77 [21.2,22.4] | 13.06 | 0.334 / 0.349 / 0.009 | 0.66 (122) |
| `pride_prejudice_en-de` | exploratoire | par_chapitre | 61 | 1020 | 773/113/134 | 20.35 [19.6,21.1] | 15.22 | 0.123 / 0.140 / 0.015 | 0.10 (42) |
| `romeo-et-juliette_en-fr` | banc_v1 | par_chapitre | 24 | 679 | 424/77/178 | 20.99 [20.0,22.1] | 11.07 | 0.252 / 0.268 / 0.021 | 0.00 (0) |
| `tour-du-monde-80-jours_en-fr` | banc_v1 | par_chapitre | 37 | 1068 | 775/99/194 | 23.69 [22.8,24.7] | 13.94 | 0.373 / 0.399 / 0.030 | 0.91 (131) |
| `trois-mousquetaires_en-fr` | banc_v1 | global | 67 | 6621 | 4595/686/1340 | 25.55 [25.1,25.9] | 14.41 | 0.468 / 0.474 / 0.002 | 0.63 (19) |
| `vingt-mille-lieues_en-fr` | banc_v1 | global | 46 | 1204 | 749/211/244 | 21.95 [21.1,22.8] | 13.43 | 0.316 / 0.370 / 0.004 | 0.31 (504) |

*Notes* : `crime_custom` = parties 1–5 chapitre à chapitre (31 unités), partie 6 en bloc (8 chapitres EN contre 7 ES), épilogue en 2 unités ; `romeo-et-juliette` est du **théâtre versifié** (l'unité est la réplique/bloc, 71 notes FR `[Note …]` exclues) ; `pride_prejudice` est **exploratoire** (hors plancher macro V1) à cause de la traduction allemande libre de 1830 (décalages ±1 paragraphe, validation 0,123 contre contrôle 0,015).

## 2. Dispositif, contrôles et ce que la mesure ne dit pas

- **Nettoyage** : retrait des marqueurs/en-têtes/pieds Project Gutenberg ; blocs séparés par ligne vide (Gutenberg, Standard Ebooks, Projekt Gutenberg-DE) ; Wikisource FR : lignes recollées si la précédente ne se termine pas par une ponctuation terminale ; paragraphes < 20 caractères ou sans 3 lettres exclus ; titres de chapitres exclus. Les coupes d'édition (préfaces, notices, appareils, index, notes) sont déclarées paire par paire dans [`traduction-rsn-t0.json`](traduction-rsn-t0.json) et dans `work/traduction-rsn/inventaire.json`.
- **Alignement** : programmation dynamique de Gale-Church au paragraphe (perles 1:1, 1:2, 2:1, 1:3, 3:1, 2:2, 1:0, 0:1), coût log-longueur + prioritaire **moins 20 × cosinus TF-IDF de n-grammes de caractères 3–4 rares** (df ≤ 30, lettres seules). Chapitre à chapitre quand les deux côtés ont le même nombre d'unités, sinon global ; Crime et Châtiment a le plan `crime_custom`. Aucun modèle, aucun réseau.
- **Validation de l'alignement** : les n-grammes rares sont **séparés par parité de hash** — une moitié sert au score, l'autre moitié est **tenue à l'écart** pour mesurer le rappel exact / à ±1 perle, avec **mélange aléatoire des perles cibles** comme contrôle ; les **nombres** (exclus du score, donc indépendants) sont comptés séparément. Les colonnes du tableau rapportent ces chiffres : partout le rappel tenu dépasse nettement le mélange (sauf `metamorphosis` : 0,169/0,291 contre 0,084, petit N = 70) ; pour l'EN→DE le signal de n-grammes est faible par construction (langues moins proches) et l'échantillon sert de garde-fou.
- **Splits** : par chapitre (ou bloc synthétique de 20 paragraphes) ; aucun chapitre n'est partagé entre train/val/test ; graine fixée ; les comptes avant/après retrait de fuite sont dans le JSON.
- **Contrôles négatifs** : copie source = **le plancher lui-même** (toute traduction doit le dépasser) ; **référence décalée** d'un paragraphe = 14,69 macro (vs 23,01) ; **sortie vide** = 0 ; **fuite** = 0 exacte résiduelle. Le contrôle « langue cible permutée » et le contrôle « paragraphes mélangés » de la traduction seront mesurés en T1 (protocole R53).
- **Ce que chrF ne dit pas** : c'est une ressemblance de surface à une référence humaine ; un alignement localement décalé abaisse le plancher et rend la tâche plus facile. Le plancher du banc est **plus bas que 39,6** parce que les unités sont des paragraphes littéraires longs et non des articles UDHR ; il ne remplace pas le seuil R52.

## 3. Ce qui pourrait le rendre faux

1. **Alignement** : sans plongement multilingue, les n-grammes rares partagent peu entre langues éloignées ; les paires 1:1 restantes peuvent contenir des décalages locaux (l'échantillon en a trouvé 1 sur 32 ; Pride est écarté du macro pour cette raison ; `vingt-mille-lieues` a une édition anglaise abrégée et un contrôle `metamorphosis` faible).
2. **Segmentation Wikisource FR** : lignes recollées par heuristique et lettrines perdues à l'extraction (mots initiaux manquants dans certaines lignes) ; les paragraphes 1:2/2:1 sont écartés, donc la couverture réelle par paire est inférieure au nombre de paragraphes bruts (comptée dans le JSON).
3. **Généralisation** : les splits sont intra-œuvre et par chapitre ; une œuvre entière tenue à l'écart (T4), une langue non vue, ou une autre édition ne sont pas testées.
4. **Contamination externe** : les textes Gutenberg sont du domaine public et peuvent être présents dans les corpus d'entraînement antérieurs (N1/N2) ; la fuite contrôlée ici est **interne au banc**. Un contrôle des corpus d'entraînement reste à faire en T3/T4.
5. **Petits N et genres** : `metamorphosis` n'a que **70 paires** (3 sections, IC large) et `romeo-et-juliette` mêle théâtre versifié et prose ; `pride_prejudice` est hors banc V1.
6. **Orientation** : tous les bancs sont orientés **en→X** dans le JSON ; le plancher inverse est donné pour information (23,66) mais T1 doit pré-enregistrer son protocole avant de lancer les deux sens.

## 4. Décision et prochaine action

**Le verrou T0 est levé** : le banc est figé par empreintes, l'inventaire nomme les versions manquantes/partielles et bloque Dracula FR, les splits sont sans fuite exacte, le plancher et ses contrôles sont écrits. **T1** démarre sur ce banc : pré-enregistrer la baseline RSN/interlingua (en→fr puis fr→en) et ses contrôles négatifs (surface source, langue cible permutée, paragraphes mélangés, sortie vide), sans sélection sur le test.

**JSON strict** : [`traduction-rsn-t0.json`](traduction-rsn-t0.json) · **Roadmap** : [`roadmap-t-traduction.md`](../docs/pilotage/roadmap-t-traduction.md) · **Fiche** : [`R53`](../docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md) · **Audit** : [`rapport-rsn-traduction-gutenberg.md`](rapport-rsn-traduction-gutenberg.md).
