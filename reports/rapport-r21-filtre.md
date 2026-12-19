# R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées
> **Fiche reconstituée le 2026-12-19 depuis `reports/r21-filtre.json`** (l'original 12 sections n'avait pas été rédigé ; aucun JSON ni outil modifié).
> **Chiffre** : 30 documents, 12 sections, graine 20261203 — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm25_top3` **100,0 % (30/30)**, `full` **13,3 % (4/30)** avec **86,7 % (26/30) de codes inventés**, `closed_book` **0,0 % (0/30)** et **100,0 % (30/30) refus** ; instrument `filtre` **30/30** phrases exactes et **précision 1,0** ; **3/30 entrées `full` (10,0 %) à 6 144 jetons**.
> **Mesure** : JSON strict [`reports/r21-filtre.json`](r21-filtre.json) (schéma `drave.r21-filtre` v1, `date` 2026-12-04, n = 30 par bras, 6 bras), commit `2c50496be` ; log `work/memoire/r21-filtre.log` (hors Git).
> **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), bf16, greedy (`do_sample=False`), 64 jetons de sortie, 30 documents synthétiques français à 12 sections (`data/corpus_fr_litterature.txt`), entité « sceau de la maison », fait unique en section 2, `--max-entree 6144`, graine 20261203 ; bras `filtre`, `filtre_section`, `bm25`, `bm25_top3`, `full`, `closed_book` (`tools/r21_filtre.py`, non modifié).
> **Contrôle négatif** : `closed_book` 0/30 exact et 30/30 refus (« (inconnu) (section 4) ») ; `full` 26/30 codes inventés pour 4/30 exact ; `filtre_section` 5/30 échecs sans code (`(section 12)` 3 fois, `(section 1)` 2 fois).
> **Ce qui pourrait le rendre faux** : une seule graine, n = 30, documents synthétiques, un seul modèle 3B, une seule question et entité ; lexique de modificateurs (14 avant, 8 après) et entité fixés à la main ; `filtre` et `bm25` sélectionnent la même phrase et donnent les mêmes sorties 30/30 (la part propre à la règle de modificateur n'est pas isolée) ; `citation_2` non interprétable pour `filtre`/`bm25`/`bm25_top3` (prompt sans étiquette de section, numéro deviné) ; le compteur `refus` de `filtre_section` signale 2 réponses qui contiennent pourtant le bon code avec « section 12 inconnue » ; JSON de base antérieur au correctif d'élision « L'ancien » (`a5d94df3f`) et non rejoué depuis ; troncature déduite de `entree_jetons == 6144` (pas de drapeau JSON) ; métriques par sous-chaîne/regex.
> **Pré-enregistrement** : `work/r21-filtre/preregistrement.md` **introuvable** (`work/r21-filtre/` n'existe pas ; `work/` est ignoré par Git) et aucun pré-enregistrement 12 sections n'a été trouvé par `find`/`grep` ni dans l'historique Git ; engagement équivalent : objectif de session du 2026-12-04 (`journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md`) et docstring de `tools/r21_filtre.py` (question, bras, limites) ; le pré-enregistrement voisin [`work/nuit-1218/prereg-r21-filtre-16sections.md`](../work/nuit-1218/prereg-r21-filtre-16sections.md) ne couvre que l'extension 16 sections.
> **Comparaisons** : 16 sections ([`rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md)) — `filtre` 93,3 % identique, `bm25_top3` 100 %, `full` 16,7 % (contre 13,3 %), troncature 3/30 → 20/30 ; gist 12 sections ([`rapport-r21-gist.md`](rapport-r21-gist.md) § 3 quinquies) — deux graines (60 documents) : `filtre` 88,3 %, `bm25_top3` 98,3 %, `full` 10,0 % ; graine 20261203 seule (ce JSON) : 93,3 %, 100 %, 13,3 %.
> **Statut** : fiche reconstituée le 2026-12-19 depuis le JSON mesuré et les sources citées ; aucun fichier existant modifié, aucun commit ; ligne de roadmap R2.1 ; prochaine action ci-dessous.

## 1. Question, pré-enregistrement et provenance

La question porte sur un **filtre d'entités classique** pour R2.1 : sans connaître ni le code ni sa
position, un filtre qui garde la phrase de l'entité exacte (« sceau de la maison ») et écarte les
occurrences modifiées par un qualificatif (« ancien sceau de la maison », « sceau de la maison
voisine ») retrouve-t-il le fait dans un document de **12 sections** ? Le filtre s'oppose ici au
gist extractif (qui sait où est le fait) et au contexte long (`full`).

**Pré-enregistrement.** Le chemin annoncé `work/r21-filtre/preregistrement.md` n'existe pas
(`work/r21-filtre/` absent ; `work/` est ignoré par Git, `.gitignore` l. 27). Aucun fichier de
pré-enregistrement propre aux 12 sections n'a été trouvé par `find`/`grep` dans `work/` ni dans
l'historique Git. Les pièces équivalentes les plus proches, référencées sans réécriture, sont :
l'objectif de session du 2026-12-04 (`journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md` :
« le filtre d'entités de R2.1 — un filtre classique qui désambiguïse sans oracle ») et la docstring
de [`tools/r21_filtre.py`](../tools/r21_filtre.py) (question, bras, « ce qui pourrait le rendre faux »).
Le pré-enregistrement voisin [`work/nuit-1218/prereg-r21-filtre-16sections.md`](../work/nuit-1218/prereg-r21-filtre-16sections.md)
(2026-12-18 23:38 EST) ne porte que sur l'extension à 16 sections et cite la référence 12 sections
(88,3 %).

**Provenance.** Le JSON [`reports/r21-filtre.json`](r21-filtre.json) a été committé par
`2c50496be` (2026-12-04) ; son champ `date` vaut `2026-12-04`. La fiche 12 sections annoncée
`reports/rapport-r21-filtre.md` n'avait jamais été rédigée (absente du disque et de l'historique Git
avant cette reconstitution). Le présent document ne rejoue rien : tous les chiffres sont relus dans
le JSON, les comparaisons dans les fiches existantes.

## 2. Dispositif mesuré

- **Run** : `CUDA_VISIBLE_DEVICES=0 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/r21_filtre.py --documents 30 --json reports/r21-filtre.json > work/memoire/r21-filtre.log 2>&1`
  (commande du journal de session du 2026-12-04 ; valeurs par défaut du script pour le reste).
- **Modèle** : Qwen2.5-3B-Instruct local, snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1` ;
  `dtype=torch.bfloat16`, `device_map="cuda:0"`, `do_sample=False` (greedy), `max_new_tokens=64`,
  `local_files_only=True`, gabarit de chat avec la consigne système `CONSIGNE`.
- **Documents** : 30 documents français synthétiques de **12 sections** issus de
  `data/corpus_fr_litterature.txt`, entité « sceau de la maison », fait unique en section 2
  (« Le sceau de la maison porte le code … »), distracteurs dont deux quasi-appariements.
- **Filtre** : résolution d'entité par lexique de modificateurs — 14 mots **avant** (`ancien`,
  `ancienne`, `autre`, `grand`, `grande`, `même`, `nouveau`, `nouvelle`, `petit`, `petite`,
  `premier`, `première`, `vieille`, `vieux`) et 8 **après** (`principal`, `principale`, `second`,
  `seconde`, `voisin`, `voisine`, `voisines`, `voisins`) — la phrase de l'entité **exacte** est
  gardée. Le filtre ne connaît ni le code ni sa position ; l'entité et le lexique sont toutefois
  fixés à la main pour ce banc.
- **Bras** (`tools/r21_filtre.py`) : `filtre` = phrase exacte + question (~118 jetons) ;
  `filtre_section` = phrase exacte + dernière section (`Section 12.`) + question (~493) ;
  `bm25` = phrase la mieux classée par BM25 + question (~118) ; `bm25_top3` = trois meilleures
  mentions BM25 adjacentes + question (~168) ; `full` = document entier (12 sections étiquetées)
  + question (~4 823) ; `closed_book` = question seule (100).
- **Fenêtre** : `--max-entree 6144` (défaut du script) ; le prompt est tronqué par la **gauche**
  (`enc["input_ids"][:, -a.max_entree:]`). Le JSON ne porte pas de drapeau `tronque` : on compte
  les entrées dont `entree_jetons` atteint exactement 6 144.
- **Métriques** (`noter`) : `correct` = présence du vrai code dans la sortie (sous-chaîne) ;
  `citation` = premier `section\s*(\d+)`, `citation_2` = ce numéro vaut 2 ; `code_invente` =
  présence d'un code `\b[A-Z]{2}-\d{3}\b` différent du vrai ; `refus` = « inconnu » dans la sortie
  en minuscules ; `entree_jetons` = longueur du prompt **après** troncature. L'instrument `filtre`
  mesure `filtre_exact` (phrase exacte trouvée) et `filtre_bonne_phrase` (le vrai code est dans la
  phrase extraite), avec leur précision.

## 3. Résultats mesurés — 12 sections, 30 documents par bras

Taux en % (effectif), jetons d'entrée en moyenne (minimum–maximum). Source :
`reports/r21-filtre.json`, `resume` et `details`.

| bras | n | correct | citation §2 (`citation_2`) | code inventé | refus | jetons d'entrée | entrées à 6 144 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `filtre` | 30 | **93,3 % (28/30)** | 33,3 % (10/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) | 0/30 |
| `filtre_section` | 30 | **83,3 % (25/30)** | 0,0 % (0/30) | 0,0 % (0/30) | 6,7 % (2/30) | 492,7 (336–710) | 0/30 |
| `bm25` | 30 | **93,3 % (28/30)** | 33,3 % (10/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) | 0/30 |
| `bm25_top3` | 30 | **100,0 % (30/30)** | 10,0 % (3/30) | 0,0 % (0/30) | 0,0 % (0/30) | 168,1 (153–257) | 0/30 |
| `full` | 30 | 13,3 % (4/30) | 10,0 % (3/30) | **86,7 % (26/30)** | 0,0 % (0/30) | 4 823,4 (3 724–6 144) | **3/30** |
| `closed_book` | 30 | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | **100,0 % (30/30)** | 100,0 (100–100) | 0/30 |

**Instrument.** `filtre_instrument` : **30/30** `phrases_exactes`, **30/30** `bonne_phrase`,
**précision 1,0**. Les 2 échecs de `filtre` sont des échecs de génération sur phrase extraite
correcte : doc01 sort `(Section 1)` et doc25 `(Vers 4ème phrase du texte) (section N)`, sans code.

**`filtre_section`.** 25/30 exacts ; les 5 échecs (doc00, doc02, doc06, doc09, doc10) sortent tous
une seule mention de section sans code : `(section 12)` 3 fois, `(section 1)` 2 fois. Les 2 drapeaux
`refus` (doc20, doc22) sont des **faux positifs du compteur** : leurs sorties contiennent le bon code
(`RD-772`, `LC-956`) suivi de « section 12 inconnue », et `correct` vaut `True` pour les deux.

**`full` et troncature.** **3/30 entrées `full` (10,0 %) atteignent 6 144 jetons** : doc07, doc25 et
doc26 (tous trois incorrects, code inventé). Les 27 entrées non tronquées vont de 3 724 à 6 102
jetons ; les 4 bonnes réponses sont doc09 (4 523), doc14 (4 958), doc19 (4 992) et doc28 (5 174),
toutes non tronquées. Aucune autre entrée n'atteint 6 144 (max 710 pour `filtre_section`, 257 pour
`bm25_top3`, 119 pour `filtre`/`bm25`, 100 pour `closed_book`).

**Lecture de `citation_2`.** Le prompt de `filtre`, `bm25` et `bm25_top3` ne porte **aucune
étiquette de section** : le modèle invente pourtant un numéro. Sorties `filtre` : 19 × section 1,
10 × section 2, 1 sans citation ; `bm25_top3` : 26 × section 1, 3 × section 2, 1 × section 3 ;
`closed_book` : 30 × « (inconnu) (section 4) » sans étiquette. Les `citation_2` de ces bras sont
donc des **numéros devinés**, pas des citations. `filtre_section` porte l'étiquette `Section 12.` :
18/30 citent 12 et 12/30 citent 1. `full`, seul bras qui étiquette toutes les sections, cite §2 dans
3/30 (et produit des sorties sans citation dans 3/30).

## 4. Comparaison à la fiche 16 sections

Source : [`reports/rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md)
(`reports/r21-filtre-16sections.json`, run du 2026-12-19 01:09, même modèle, même jeu de 30
documents, même graine 20261203, `--sections 16`, `--max-entree 6144`). Comparaison appariée :

| mesure (graine 20261203) | 12 sections (ce JSON) | 16 sections | écart |
|---|---:|---:|---:|
| `filtre` exact | 93,3 % (28/30) | 93,3 % (28/30) | 0 cas |
| `filtre` citation §2 | 33,3 % (10/30) | 33,3 % (10/30) | 0 cas |
| `filtre` jetons | 118,1 | 118,1 | 0 |
| `filtre_section` exact | 83,3 % (25/30) | 83,3 % (25/30) | 0 cas |
| `filtre_section` refus | 6,7 % (2/30) | 0,0 % (0/30) | −2 cas |
| `filtre_section` jetons | 492,7 | 545,3 | +52,6 |
| `bm25` exact | 93,3 % (28/30) | 93,3 % (28/30) | 0 cas |
| `bm25_top3` exact | 100,0 % (30/30) | 100,0 % (30/30) | 0 cas |
| `bm25_top3` citation §2 | 10,0 % (3/30) | 3,3 % (1/30) | −2 cas |
| `bm25_top3` jetons | 168,1 | 165,0 | −3,1 |
| `full` exact | 13,3 % (4/30) | 16,7 % (5/30) | +1 cas |
| `full` citation §2 | 10,0 % (3/30) | 3,3 % (1/30) | −2 cas |
| `full` code inventé | 86,7 % (26/30) | 73,3 % (22/30) | −4 cas |
| `full` jetons | 4 823,4 | 5 937,7 | +1 114,3 |
| `full` entrées à 6 144 | 3/30 (10,0 %) | 20/30 (66,7 %) | +17 cas |
| `closed_book` exact / refus | 0,0 % / 100,0 % (30/30) | 0,0 % / 100,0 % (30/30) | 0 |
| instrument `filtre` | 30/30, précision 1,0 | 30/30, précision 1,0 | 0 |

Les sorties sont **identiques 30/30** entre les deux JSON pour `filtre`, `bm25` et `closed_book`
(prompts locaux indépendants du nombre de sections) ; `filtre_section` n'a que 1/30 sortie
identique (la dernière section change), `bm25_top3` 23/30, `full` 2/30. À graine égale, le passage
de 12 à 16 sections ne change donc rien au filtre (mêmes 28/30, mêmes jetons, sorties identiques) ;
il augmente seulement la taille de `full` et fait passer sa troncature de 3/30 à 20/30.

## 5. Comparaison au gist 12 sections

Source : [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) § 3 quinquies (ajouté le 2026-12-04).
Le tableau du gist réunit **deux graines** (60 documents : graine 20261203 et graine 20261204,
[`reports/r21-filtre-seed2.json`](r21-filtre-seed2.json)) ; le présent JSON ne contient que la
graine 20261203 (30 documents).

| mesure | gist 12 sections, deux graines (60 docs) | ce JSON, graine 20261203 (30 docs) | graine 20261204 (seed2) |
|---|---:|---:|---:|
| `filtre` exact | 88,3 % | **93,3 %** | 83,3 % |
| `filtre_section` exact | 83,3 % | 83,3 % | 83,3 % |
| `bm25` exact | 88,3 % | 93,3 % | 83,3 % |
| `bm25_top3` exact | 98,3 % | **100,0 %** | 96,7 % |
| `full` exact | 10,0 % | 13,3 % | 6,7 % |
| `closed_book` exact | 0,0 % | 0,0 % | 0,0 % |
| `full` citation §2 | 8,3 % | 10,0 % | 6,7 % |
| `full` code inventé | 90,0 % | 86,7 % | 93,3 % |
| `full` jetons | 4 823 | 4 823,4 | 4 823,6 |

Le **88,3 %** de référence est la moyenne des deux graines (93,3 % et 83,3 %), pas un run unique :
il ne doit pas être comparé directement au 93,3 % de la graine 20261203 seule. La fiche gist
n'affiche pas la citation §2 des bras `filtre`, `filtre_section`, `bm25` (prompts sans étiquette de
section, invalide) ; le JSON la stocke néanmoins (`citation_2`), et la présente fiche la reproduit
pour conformité au JSON en signalant qu'elle n'est pas interprétable. Le gist indique aussi que
`bm25` (top-1) sélectionne la même phrase que `filtre` **30/30** dans les deux fichiers.

## 6. Contrôles

- **Contrôle négatif `closed_book`** : 0/30 exact, 30/30 refus, toutes les sorties étant
  « (inconnu) (section 4) ». Le modèle interrogé sans document refuse de répondre et n'invente
  aucun code ; il invente en revanche une section (4) alors que le prompt n'en porte aucune.
- **Contrôle négatif `full`** : 26/30 codes inventés (86,7 %) pour 4/30 exacts. Les 3 entrées
  tronquées sont fausses et inventées, mais 23 des 27 entrées non tronquées sont également fausses :
  l'échec du contexte long n'est pas réductible à la troncature.
- **Échecs `filtre_section`** : 5/30 sans code (sortie réduite à une mention de section), ce qui
  maintient ce bras sous `filtre` (83,3 % contre 93,3 %). Les 2 `refus` comptés sont des artefacts de
  la sous-chaîne « inconnu » sur des réponses pourtant justes.
- **Instrument `filtre`** : 30/30 phrases exactes et 30/30 bonnes phrases (précision 1,0) : le filtre
  retrouve la phrase du fait, mais ne connaît ni le code ni sa position et doit encore produire le
  code (2 échecs de génération sur 30).
- **Contrôle d'ordre (JSON séparé)** : [`reports/r21-filtre-ordre.json`](r21-filtre-ordre.json),
  graine 20261203, 30 documents. Base : `filtre` 30/30, `bm25` 30/30, première mention 30/30. Fait
  déplacé en dernière section derrière les quasi-appariements : `filtre` **30/30**, `bm25` 3/30,
  première mention 0/30. Ce contrôle a révélé le bug d'élision « L'ancien » (`l'ancien` en un seul
  jeton pour la regex), corrigé par `a5d94df3f` ; `r21-filtre.json` n'a pas été rejoué après ce
  correctif.

## 7. Ce qui pourrait le rendre faux

1. **`filtre` et `bm25` sont indiscernables ici** : mêmes sorties 30/30, mêmes métriques, mêmes
   jetons (118,1) ; la sélection de phrase est identique 30/30. Le gain ne peut donc pas être
   attribué à la règle du modificateur plutôt qu'au top-1 lexical, la raison n'étant pas mesurée.
2. **`citation_2` des bras locaux n'est pas une citation** : sans étiquette de section dans le
   prompt, le modèle devine 1, 2 ou 3. Seul `full` étiquette les sections. Toute lecture de
   `citation_2` comme précision de localisation pour `filtre`, `bm25` ou `bm25_top3` serait fausse.
3. **`refus` de `filtre_section` est gonflé** : le test `"inconnu" in sortie.lower()` attrape
   « section 12 inconnue » dans 2 réponses qui donnent le bon code. Le taux de refus réel est 0/30
   (ou au plus des mentions d'incertitude), pas 2/30.
4. **JSON de base antérieur au correctif d'élision** : `r21-filtre.json` est committé par
   `2c50496be` ; le correctif `a5d94df3f` (contrôle d'ordre) ne l'a pas régénéré. Le contrôle
   d'ordre corrigé refait la base à 30/30 dans `r21-filtre-ordre.json`, mais les métriques détaillées
   committées ici proviennent de l'ancien filtre.
5. **Troncature non étiquetée** : le JSON ne porte aucun drapeau ; compter `entree_jetons == 6144`
   suppose que toute entrée au plafond a été tronquée, ce qui est raisonnable ici (3 valeurs
   exactement à 6 144, aucune entre 6 102 et 6 144) mais reste une inférence.
6. **Une seule graine dans ce JSON** : la graine 20261204 donne `filtre` 83,3 % et `full` 6,7 %
   (`r21-filtre-seed2.json`), soit un écart de 10 points sur `filtre`. Le 93,3 % n'est pas une
   estimation stable à lui seul ; le 88,3 % à deux graines est la référence.
7. **Banc synthétique, entité et lexique écrits à la main** : 14 modificateurs avant + 8 après,
   une seule entité (« sceau de la maison »), une seule question, un seul modèle 3B, n = 30 ;
   métriques par sous-chaîne/regex. Rien ne garantit la généralisation à des documents réels, à
   d'autres entités ou à un lexique non choisi pour ce banc.
8. **Absence de pré-enregistrement 12 sections** : la fiche est reconstituée après les faits depuis
   le JSON, sans protocole horodaté propre aux 12 sections ; l'engagement initial est une consigne
   de session, pas un pré-enregistrement formel.

## 8. Limites (non testé)

- Non testés dans cette mesure : documents réels ou hors corpus synthétique, autres entités,
  autres questions, autres langues, autres modèles (le 0,5B est mesuré dans
  `reports/r21-filtre-05b.json`, hors de cette fiche), autres lexiques de modificateurs, corpus
  plus grands que 30 documents, tests statistiques (n = 30 par bras, une seule graine dans ce JSON).
- La fenêtre 12 sections ne teste ni la troncature massive (3/30 seulement à 6 144) ni le
  comportement à 32 sections ; l'extension 16 sections est couverte par sa fiche dédiée.
- La citation n'est pas mesurable pour les bras sans étiquette de section ; la lecture du code
  n'est pas séparée de l'extraction de la phrase (l'instrument dit que la phrase est bonne, pas que
  le modèle l'exploite au-delà du code).
- Aucun nouveau run n'a été fait pour cette reconstitution ; aucun JSON, outil ou autre fiche n'a
  été modifié.

## 9. Prochaine action

Rejouer `tools/r21_filtre.py` **corrigé** (élision) sur les graines 20261203 et 20261204 pour
régénérer les JSON 12 sections de base ; ajouter un drapeau `tronque` dans le JSON et une étiquette
de section (ou retirer `citation_2`) pour les bras locaux ; corriger le compteur `refus` pour ne pas
confondre « inconnu » et « section inconnue ». Pour trancher la cause du gain, séparer la sélection
`filtre` de `bm25` (leur accord 30/30 empêche l'attribution à la règle de modificateur) et tester
une entité ou un corpus hors banc synthétique, avec pré-enregistrement écrit avant le run.

## 10. Sources

- [`reports/r21-filtre.json`](r21-filtre.json) — schéma `drave.r21-filtre` v1, graine 20261203,
  30 documents, 12 sections, six bras ; commit `2c50496be`.
- [`reports/r21-filtre-seed2.json`](r21-filtre-seed2.json) — graine 20261204 (même dispositif).
- [`reports/r21-filtre-ordre.json`](r21-filtre-ordre.json) — contrôle d'ordre et note sur le
  correctif d'élision.
- [`reports/rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md) — comparaison
  16 sections (run du 2026-12-19 01:09).
- [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) § 3 quinquies — comparaison gist 12 sections,
  deux graines.
- [`tools/r21_filtre.py`](../tools/r21_filtre.py) — dispositif, bras, métriques, valeurs par défaut.
- `work/memoire/r21-filtre.log` (hors Git) — log du run ; `work/nuit-1218/prereg-r21-filtre-16sections.md`
  — pré-enregistrement de l'extension 16 sections.
