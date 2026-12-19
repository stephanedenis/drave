# R2.1 — R21 filtre classique, 16 sections, graine 20261204 : filtre 83,3 %, bm25_top3 96,7 %, full 16,7 % et 20/30 entrées tronquées
> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons, graine 20261204 — `filtre` **83,3 % (25/30)** (citation §2 43,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **83,3 % (25/30)**, `bm25_top3` **96,7 % (29/30)** (citation §2 **0,0 % (0/30)**, code inventé **3,3 % (1/30)**), `full` **16,7 % (5/30)** avec **70,0 % (21/30) de codes inventés**, `closed_book` **0,0 % (0/30)** et **100,0 % (30/30) refus** ; instrument `filtre` **30/30** phrases exactes et **précision 1,0** ; **20/30 entrées `full` (66,7 %) au plafond de 6 144 jetons**.
> **Mesure** : JSON strict [`reports/r21-filtre-16sections-seed2.json`](r21-filtre-16sections-seed2.json) (schéma `drave.r21-filtre` v1, n = 30 par bras, 6 bras), run terminé le 2026-12-19 02:53:54 EST (`rc=0`, `work/nuit-1218/r21/filtre-16sections-seed2.done`, log `work/nuit-1218/r21/filtre-16sections-seed2.log`), JSON écrit à 02:53:53 et non suivi par Git (`??`).
> **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), bf16, greedy (`do_sample=False`), 64 jetons de sortie, `--documents 30 --sections 16`, `--max-entree 6144`, graine 20261204, GPU0, 30 documents synthétiques français (`data/corpus_fr_litterature.txt`) à fait unique en section 2, entité « sceau de la maison » ; `tools/r21_filtre.py` non modifié.
> **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus (« (inconnu) (section 4) »), 0/30 code inventé, citation §4 devinée 30/30 ; `full` 21/30 codes inventés pour 5/30 exacts, plus 4/30 sorties sans code ni refus compté ; `filtre_section` échoue 5/30 avec la seule sortie « (section 16) » sans code.
> **Ce qui pourrait le rendre faux** : troncature gauche à 6 144 non étiquetée dans le JSON (20/30 `full` au plafond ; 3/5 bons `full` tronqués) ; `date` du JSON codée en dur à `2026-12-04` alors que le run date du 2026-12-19 ; métriques par sous-chaîne/regex (`refus` ignore 4/30 abstentions de `full`, `citation_2` deviné pour les bras sans étiquette de section) ; deux graines seulement, n = 30, documents synthétiques, un seul modèle 3B, une seule question, entité et lexique fixés à la main, `filtre` et `bm25` identiques 30/30 ; 32 sections non mesuré (OOM côté gist).
> **Pré-enregistrement** : [`work/nuit-1218/prereg-r21-filtre-16s-seed2.md`](../work/nuit-1218/prereg-r21-filtre-16s-seed2.md) (daté du 2026-12-19 02:34 EST, écrit avant lancement ; critère descriptif : tableau par bras graine 1/graine 2, écart des taux, contrôles `closed_book` ~0 %, instrument 30/30, troncature et limites).
> **Comparaison deux graines (16 sections)** : graine 20261203 ([`rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md)) vs graine 20261204 (ce JSON) — moyenne `filtre` **88,3 % (53/60)**, `bm25_top3` **98,3 % (59/60)**, `full` **16,7 % (10/60) stable** ; `filtre_section` 83,3 % (50/60), troncature 20/30 aux deux graines (40/60).
> **Références 12 sections** : [`rapport-r21-filtre.md`](rapport-r21-filtre.md) (fiche 12 sections reconstituée, graine 20261203) et [`r21-filtre-seed2.json`](r21-filtre-seed2.json) (graine 20261204 à 12 sections) ; les valeurs 12 sections y sont citées sans réécriture : `filtre` 93,3 %/83,3 %, `bm25_top3` 100 %/96,7 %, `full` 13,3 %/6,7 %, 3/30 entrées tronquées dans chaque graine.
> **Statut** : fiche écrite à partir du JSON mesuré, du pré-enregistrement et des fiches citées ; aucun fichier existant modifié, aucun commit ; ligne de roadmap R2.1 ; prochaine action ci-dessous.

## 1. Question et pré-enregistrement

Le pré-enregistrement (`work/nuit-1218/prereg-r21-filtre-16s-seed2.md`, 2026-12-19 02:34 EST)
reprend la mesure du **filtre classique 16 sections** de la graine 20261203 (`filtre` 93,3 %,
`filtre_section` 83,3 %, `bm25` 93,3 %, `bm25_top3` 100 %, `full` 16,7 %, 20/30 tronqués) et demande
si elle **se reproduit à une deuxième graine de documents** (20261204). Le critère est **descriptif** :
tableau comparatif par bras graine 1/graine 2, écart des taux, contrôles `closed_book` ~0 % et
instrument 30/30 ; noter la troncature et les limites. Limites déclarées d'avance : documents
synthétiques, un modèle 3B, deux graines, filtre oracle d'entité, fenêtre 16 sections tronquée à
6 144 ; 32 sections non mesuré (OOM).

## 2. Dispositif mesuré

Le lanceur (`work/nuit-1218/lancer_r21_filtre16_seed2_apres_r22.sh`) attend R22 store puis exécute :

```text
CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/r21_filtre.py \
  --documents 30 --sections 16 \
  --conditions filtre,filtre_section,bm25,bm25_top3,full,closed_book \
  --jetons 64 --max-entree 6144 --graine 20261204 \
  --json reports/r21-filtre-16sections-seed2.json
```

- **Exécution** : GPU0, `rc=0`, fin 2026-12-19 02:53:54 EST (`work/nuit-1218/r21/filtre-16sections-seed2.done`),
  journal `work/nuit-1218/r21/filtre-16sections-seed2.log` ; JSON écrit à 02:53:53 (`mtime`).
  Pré-enregistrement daté 02:34 EST (`mtime` 02:33:22), avant lancement. Le JSON est non suivi par Git
  (`??`) ; son champ `date` vaut `2026-12-04`, valeur **codée en dur** dans `tools/r21_filtre.py` — la
  date réelle du run est portée par le lanceur, le log, le `.done` et le `mtime`.
- **Modèle** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`),
  `dtype=torch.bfloat16`, `device_map="cuda:0"`, `do_sample=False` (greedy), `max_new_tokens=64`,
  gabarit de chat avec la consigne système `CONSIGNE` de `tools/r21_filtre.py`.
- **Documents** : 30 documents français synthétiques de 16 sections issus de
  `data/corpus_fr_litterature.txt` ; entité « sceau de la maison », fait unique en section 2
  (« Le sceau de la maison porte le code … »), distracteurs ; graine 20261204.
- **Filtre** : résolution d'entité par lexique de modificateurs — 14 modificateurs **avant**
  (`ancien`, `ancienne`, `autre`, `grand`, `grande`, `même`, `nouveau`, `nouvelle`, `petit`, `petite`,
  `premier`, `première`, `vieille`, `vieux`) et 8 **après** (`principal`, `principale`, `second`,
  `seconde`, `voisin`, `voisine`, `voisines`, `voisins`) — la phrase de l'entité **exacte** est gardée.
  Le filtre ne connaît ni le code ni sa position ; l'entité et le lexique sont fixés à la main pour ce
  banc.
- **Bras** (`tools/r21_filtre.py`) : `filtre` = phrase de l'entité exacte + question (~118 jetons) ;
  `filtre_section` = phrase exacte + dernière section (`Section 16.`) + question (~545) ;
  `bm25` = phrase la mieux classée par BM25 + question (~118) ; `bm25_top3` = trois meilleures
  mentions BM25 adjacentes + question (~165) ; `full` = document entier (16 sections étiquetées) +
  question (~5 938) ; `closed_book` = question seule (100).
- **Troncature** : `tools/r21_filtre.py` garde les `max_entree` **derniers** jetons du prompt
  (`enc["input_ids"][:, -a.max_entree:]`) ; au-delà de 6 144, le début du prompt (consigne système et
  premières sections) est coupé. Le JSON ne porte pas de drapeau `tronque` ; on compte les entrées dont
  `entree_jetons` atteint exactement 6 144.
- **Métriques** (`noter`) : `correct` = présence du vrai code dans la sortie (sous-chaîne) ;
  `citation` = numéro de la première regex `section\s*(\d+)`, `citation_2` = ce numéro vaut 2 ;
  `code_invente` = présence d'un code `\b[A-Z]{2}-\d{3}\b` différent du vrai ; `refus` = « inconnu »
  dans la sortie en minuscules ; `entree_jetons` = longueur du prompt **après** troncature.
  L'instrument `filtre` mesure `filtre_exact` (phrase exacte trouvée) et `filtre_bonne_phrase` (le vrai
  code est dans la phrase extraite), avec leur précision.

## 3. Résultats mesurés — graine 20261204, 16 sections, 30 documents par bras

Taux en % (effectif), jetons d'entrée en moyenne (minimum–maximum). Source :
`reports/r21-filtre-16sections-seed2.json`, `resume` et `details`.

| bras | n | correct | citation §2 (`citation_2`) | code inventé | refus | jetons d'entrée | entrées à 6 144 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `filtre` | 30 | **83,3 % (25/30)** | 43,3 % (13/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) | 0/30 |
| `filtre_section` | 30 | **83,3 % (25/30)** | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | 545,4 (334–1 419) | 0/30 |
| `bm25` | 30 | **83,3 % (25/30)** | 43,3 % (13/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) | 0/30 |
| `bm25_top3` | 30 | **96,7 % (29/30)** | 0,0 % (0/30) | **3,3 % (1/30)** | 0,0 % (0/30) | 165,2 (153–308) | 0/30 |
| `full` | 30 | 16,7 % (5/30) | 6,7 % (2/30) | **70,0 % (21/30)** | 0,0 % (0/30) | 5 937,7 (4 849–6 144) | **20/30** |
| `closed_book` | 30 | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | **100,0 % (30/30)** | 100,0 (100–100) | 0/30 |

**Instrument.** `filtre_instrument` : **30/30** `phrases_exactes`, **30/30** `bonne_phrase`,
**précision 1,0** (les drapeaux détaillés sont vrais pour les 30 documents dans tous les bras). Les
5 échecs de `filtre` sont des échecs de génération sur phrase extraite correcte, sans code :
doc04 `(Zone 3, section 10)`, doc11 `(Vers 5ème phrase du texte) (section N)`, doc12 `(Section 1)`,
doc18 `(Résumé) (section 2)`, doc22 `(Zone de sécurité 4)(section 3)`.

**`filtre_section`.** 25/30 exacts ; les 5 échecs (doc00, doc06, doc13, doc14, doc15) sortent tous la
seule `(section 16)`, sans code — mêmes identifiants et même sortie que les 5 échecs de la graine
20261203. Le modèle cite 16 dans 28/30 sorties et 1 dans 2/30 ; `citation_2` = 0/30 est structurel.

**`bm25` et `bm25_top3`.** `bm25` est **identique à `filtre` 30/30** (mêmes sorties, mêmes échecs,
mêmes jetons) : la sélection par BM25 top-1 et par le filtre de modificateurs coïncide sur ce banc,
comme à la graine 20261203. `bm25_top3` ne rate qu'un document : doc26 sort
`KF-702 (section N) (section N)` (code inventé, 3,3 %, sans citation) ; les 29 autres citent §1, d'où
`citation_2` = 0/30 (la graine 20261203 avait 1/30).

**`full` et troncature.** 5/30 exacts : doc03 (4 849 jetons, non tronqué), doc09 (6 037, non
tronqué), doc15, doc17, doc21 (tous à 6 144, tronqués) — **3/5 bons sont tronqués**, et **2/10
entrées non tronquées sont justes** (contre 1/10 à la graine 20261203). Les 10 entrées non tronquées
vont de 4 849 à 6 077 jetons ; les 20 entrées à 6 144 (66,7 %) ont toutes `citation = null`. Sur ces
20 entrées tronquées : 3 justes, 13 codes inventés, 4 sorties sans code ni « inconnu » (doc19, doc24,
doc28, doc29), non comptées par `refus`. Les 10 entrées non tronquées comptent 2 justes et 8 codes
inventés : l'échec de `full` n'est pas réductible à la troncature.

**Lecture de `citation_2`.** Le prompt de `filtre`, `bm25` et `bm25_top3` ne porte aucune étiquette de
section : le modèle devine un numéro. Sorties `filtre` : 13 × §1, 13 × §2, 1 × §3, 1 × §4, 1 × §10,
1 sans citation. `citation_2` = 43,3 % pour `filtre`/`bm25` est donc un numéro deviné, pas une
citation de la source (et il augmente alors que `correct` baisse de 93,3 % à 83,3 %). `filtre_section`
porte l'étiquette `Section 16.` : il recopie 16 (28/30) ou cite 1 (2/30), jamais 2. `closed_book` cite
§4 dans 30/30 sorties sans étiquette. `full`, seul bras qui étiquette toutes les sections, cite §2
dans 2/30 (`citation_2` 6,7 %) et ne cite rien dans 20/30, exactement les entrées tronquées.

## 4. Comparaison deux graines — 16 sections, graine 20261203 vs 20261204

Sources : [`rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md) et
`reports/r21-filtre-16sections.json` pour la graine 20261203 ; ce JSON pour la graine 20261204.
Même modèle, même dispositif, mêmes bras, même plafond.

| mesure (16 sections) | graine 20261203 | graine 20261204 | écart | moyenne 2 graines (60 docs) |
|---|---:|---:|---:|---:|
| `filtre` correct | 93,3 % (28/30) | 83,3 % (25/30) | −10,0 pts (−3 cas) | **88,3 % (53/60)** |
| `filtre` citation §2 | 33,3 % (10/30) | 43,3 % (13/30) | +3 cas | 38,3 % (23/60) |
| `filtre` jetons | 118,1 | 118,1 | 0 | 118,1 |
| `filtre_section` correct | 83,3 % (25/30) | 83,3 % (25/30) | 0 cas | 83,3 % (50/60) |
| `filtre_section` jetons | 545,3 | 545,4 | +0,1 | 545,4 |
| `bm25` correct | 93,3 % (28/30) | 83,3 % (25/30) | −10,0 pts (−3 cas) | **88,3 % (53/60)** |
| `bm25_top3` correct | 100,0 % (30/30) | 96,7 % (29/30) | −3,3 pts (−1 cas) | **98,3 % (59/60)** |
| `bm25_top3` citation §2 | 3,3 % (1/30) | 0,0 % (0/30) | −1 cas | 1,7 % (1/60) |
| `bm25_top3` code inventé | 0,0 % (0/30) | 3,3 % (1/30) | +1 cas | 1,7 % (1/60) |
| `bm25_top3` jetons | 165,0 | 165,2 | +0,2 | 165,1 |
| `full` correct | 16,7 % (5/30) | 16,7 % (5/30) | 0 cas (stable) | **16,7 % (10/60)** |
| `full` citation §2 | 3,3 % (1/30) | 6,7 % (2/30) | +1 cas | 5,0 % (3/60) |
| `full` code inventé | 73,3 % (22/30) | 70,0 % (21/30) | −3,3 pts (−1 cas) | 71,7 % (43/60) |
| `full` jetons | 5 937,7 | 5 937,7 | 0 | 5 937,7 |
| `full` entrées à 6 144 | 20/30 (66,7 %) | 20/30 (66,7 %) | 0 cas (stable) | 40/60 (66,7 %) |
| `closed_book` correct / refus | 0 % / 100 % (30/30) | 0 % / 100 % (30/30) | 0 | 0 % / 100 % (60/60) |
| instrument `filtre` | 30/30, précision 1,0 | 30/30, précision 1,0 | 0 | 60/60, précision 1,0 |

**Stabilité et variance.** `full` (16,7 %), sa troncature (20/30) et ses jetons moyens (5 937,7) sont
strictement stables entre les deux graines, tandis que `filtre`/`bm25` perdent 3 cas (28 → 25/30) et
`bm25_top3` en perd 1 (30 → 29/30). Les échecs de `filtre` sont **disjoints** : doc01 et doc25 à la
graine 20261203, doc04, doc11, doc12, doc18 et doc22 à la graine 20261204 (7 documents changent de
statut, pour un solde de −3 cas). Les sorties de `filtre` et `bm25` ne sont identiques 0/30 entre
graines (documents différents), celles de `filtre_section` 5/30 (exactement les 5 sorties
« (section 16) »), `full` 4/30, `closed_book` 30/30.

**Lecture des moyennes.** À 16 sections, les moyennes à deux graines sont `filtre` **88,3 %**,
`bm25_top3` **98,3 %** et `full` **16,7 % stable**. Les deux premières coïncident numériquement avec
les moyennes 12 sections à deux graines (88,3 % et 98,3 %), mais `full` diffère : **16,7 % à 16
sections contre 10,0 % à 12 sections** (voir `rapport-r21-filtre.md` § 5 et [`rapport-r21-gist.md`](rapport-r21-gist.md)
§ 3 quinquies, cités sans réécriture). Les références 12 sections détaillées restent
`rapport-r21-filtre.md` (graine 20261203 reconstituée) et `r21-filtre-seed2.json` (graine 20261204).

**Comparaison appariée 12 → 16 sur la graine 20261204.** D'après `r21-filtre-seed2.json` (déjà cité
dans `rapport-r21-filtre.md` § 5) : `filtre` 83,3 % → 83,3 %, `bm25` 83,3 % → 83,3 %, `bm25_top3`
96,7 % → 96,7 %, `filtre_section` 83,3 % → 83,3 % (sorties identiques 0/30), `full` 6,7 % (2/30) →
16,7 % (5/30) ; jetons `full` 4 823,6 → 5 937,7 ; entrées à 6 144 : 3/30 → 20/30 ; codes inventés
`full` : 93,3 % → 70,0 %. Le passage 12 → 16 ne change rien aux sorties locales `filtre`/`bm25`
(identiques 30/30) ; il gonfle `full` et sa troncature.

## 5. Troncature

- **20/30 entrées `full` à 6 144 jetons** dans les deux graines (40/60 cumulés) ; les 10 entrées non
  tronquées de la graine 20261204 vont de 4 849 à 6 077 jetons. Aucune autre entrée n'atteint 6 144
  (max 1 419 pour `filtre_section`, 308 pour `bm25_top3`, 119 pour `filtre`/`bm25`, 100 pour
  `closed_book`).
- La troncature est une **inférence** depuis `entree_jetons == 6144` : le JSON ne porte ni drapeau
  `tronque` ni nombre de jetons coupés. Elle est cohérente ici (20 valeurs exactement à 6 144, aucune
  entre 6 077 et 6 144) et coupe le début du prompt (consigne système et premières sections).
- **Effet** : les 20 entrées tronquées ont aussi `citation = null` (20/20) ; 3 des 5 bonnes réponses
  `full` sont tronquées et 2 des 10 non tronquées sont justes. Mais 8/10 entrées non tronquées sont
  fausses avec code inventé, et 13 des 20 tronquées le sont aussi : la troncature dégrade le prompt
  sans expliquer à elle seule les 5/30. Le chiffre `full` mesure un prompt dégradé, pas une lecture
  propre d'un document de 16 sections.

## 6. Contrôles

- **Contrôle négatif `closed_book`** : 0/30 exact, 30/30 refus (« (inconnu) (section 4) »), 0/30 code
  inventé. Le modèle sans document refuse de répondre ; il invente en revanche une section (4) sur
  30/30 sorties, sans étiquette de section dans le prompt.
- **Contrôle négatif `full`** : 21/30 codes inventés (70,0 %) pour 5/30 exacts ; 4/30 sorties
  supplémentaires sans code (« il n'y a pas de mention… ») ne sont pas comptées comme refus par le
  détecteur « inconnu ». Les 10 entrées non tronquées contiennent 8 codes inventés : le contexte long
  échoue aussi sans troncature.
- **Échecs de récupération/génération** : les 5 échecs de `filtre_section` finissent sur
  « (section 16) » sans code ; les 5 échecs de `filtre` (et `bm25`) sont des sorties alternatives sans
  code alors que l'instrument confirme 30/30 phrases exactes et bonnes (précision 1,0). Seul échec de
  `bm25_top3` : doc26 invente `KF-702` avec citations `section N`.
- **Contrôle d'instrument** : `filtre_instrument` = 30/30 `phrases_exactes`, 30/30 `bonne_phrase`,
  précision 1,0, identique à la graine 20261203 ; les échecs restants sont des échecs de génération,
  pas de sélection de phrase.
- **Cohérence JSON** : les agrégats `resume` recalculés depuis les 30 lignes de chaque `details`
  concordent exactement (bornes : 25/30, 25/30, 25/30, 29/30, 5/30, 0/30 ; 0,8333 / 0,4333 / 0,9667 /
  0,1667 / 1,0) ; les 6 bras portent les mêmes 30 identifiants `doc00`…`doc29`.

## 7. Ce qui pourrait le rendre faux

1. **Troncature non étiquetée** : 20/30 `full` au plafond, comptage par égalité à 6 144 seulement ;
   le JSON ne donne ni drapeau ni nombre de jetons coupés. Les 20 entrées au plafond n'ont aucune
   citation ; `full` mesure un prompt amputé (consigne et premières sections coupées), et la
   comparaison 12 → 16 est confondue par le plafond (3/30 → 20/30 entrées tronquées).
2. **Deux graines seulement, n = 30** : un cas vaut 3,3 points ; `filtre` passe de 93,3 % à 83,3 %
   (−3 cas) avec des échecs disjoints, `bm25_top3` de 100 % à 96,7 %. Aucun test statistique, aucun
   intervalle de confiance ; 88,3 % et 98,3 % sont des moyennes de deux runs, pas des estimations
   stables.
3. **Banc synthétique, entité et lexique écrits à la main** : 30 documents, une seule question, un
   seul modèle 3B bf16, greedy 64 jetons, une seule entité (« sceau de la maison »), 14 modificateurs
   avant + 8 après ; rien ne garantit la généralisation à des documents réels, d'autres entités,
   langues, modèles ou formats de codes.
4. **`filtre` et `bm25` indiscernables** : sorties, échecs et jetons identiques 30/30 dans les deux
   graines ; le gain ne peut pas être attribué à la règle de modificateur plutôt qu'au top-1 lexical.
5. **Métriques par sous-chaîne/regex** : `correct` cherche le vrai code en sous-chaîne, `code_invente`
   un autre code `[A-Z]{2}-\d{3}`, `refus` le mot « inconnu ». Ce dernier rate 4/30 abstentions de
   `full` (doc19, doc24, doc28, doc29), qui ne sont ni justes ni inventées ni comptées comme refus ;
   un `refus` réel de `full` est donc sous-estimé (0/30 affiché, au moins 4/30 de non-réponses).
6. **`citation_2` non interprétable** pour `filtre`, `bm25` et `bm25_top3` : le prompt ne porte aucune
   étiquette de section, le numéro est deviné. Les 43,3 % de `filtre`/`bm25` ne mesurent pas une
   localisation (et un échec, doc18, cite §2) ; `filtre_section` recopie 16 (28/30) ou 1 (2/30) selon
   l'étiquette fournie ; `closed_book` invente §4.
7. **Traçabilité** : le champ `date` du JSON est codé en dur à `2026-12-04` pour un run du
   2026-12-19 02:53 ; le JSON est non suivi par Git (`??`). La provenance repose sur le pré-enregistrement,
   le lanceur, le log, le `.done` et le `mtime`. Le JSON 12 sections de base est antérieur au correctif
   d'élision signalé dans `rapport-r21-filtre.md` § 7 ; le run 16 sections seed2 utilise `tools/r21_filtre.py`
   non modifié après ce correctif (`a5d94df3f`), sans rejeu supplémentaire.
8. **Références 12 sections reconstituée** : `rapport-r21-filtre.md` est une reconstitution
   postérieure au run 12 sections (sans pré-enregistrement propre aux 12 sections) ; les moyennes
   12 sections à deux graines viennent du gist (`rapport-r21-gist.md` § 3 quinquies). Elles sont citées
   ici sans être réécrites ni rejouées.

## 8. Limites (non testé)

- **32 sections** : non mesuré pour le filtre ; côté gist, les runs 32 sections ont échoué en OOM
  CUDA (`rc=1`, aucun JSON, d'après `rapport-r21-filtre-16sections.md`). Aucune extrapolation au-delà
  de 16 sections, aucun chiffre 32 sections produit.
- **Non testé** : autres modèles (le 0,5B n'est mesuré qu'à 12 sections), autres graines, autres
  corpus, autres questions, autres entités, autres langues, autres formats de codes, autres
  lexiques de modificateurs ; corpus plus grand que 30 documents ; tests statistiques.
- **Non mesuré** : nombre exact de jetons coupés par document, comportement à 16 sections sans
  troncature, précision de citation réelle des bras sans étiquette de section, qualité de la lecture
  du code au-delà de la présence en sous-chaîne.
- **Portée** : 30 documents synthétiques, 2 graines à 16 sections (60 documents par bras), un modèle
  3B bf16 greedy 64 jetons, filtre à entité et lexique fixés à la main.

## 9. Prochaine action

1. **Documenter la ligne R2.1** : acter à 16 sections deux graines mesurées (`filtre` 88,3 %,
   `bm25_top3` 98,3 %, `full` 16,7 % stable, 20/30 tronqués aux deux graines) et ne plus comparer un
   run unique à la moyenne 88,3 % ; conserver `rapport-r21-filtre-16sections.md` et
   `rapport-r21-filtre.md` comme références sans les réécrire.
2. **Corriger l'instrumentation avant le prochain run** : ajouter un drapeau `tronque` (ou le nombre
   de jetons coupés), un compteur d'abstentions distinct de « inconnu », et l'étiquette de section
   (ou retirer `citation_2`) pour les bras locaux ; séparer `filtre` de `bm25` (leur accord 30/30
   masque la part propre à la règle).
3. **32 sections** : si la question est reprise, lancer `--sections 32` avec un budget qui tient en
   VRAM (par exemple `--max-entree 6144` en déclarant la troncature) plutôt qu'un cap élevé qui a
   échoué en OOM côté gist ; ne pas extrapoler depuis cette fiche.
4. Aucun nouveau run n'est lancé dans cette fiche ; aucun fichier existant n'a été modifié, aucun
   commit.

## 10. Sources

- [`reports/r21-filtre-16sections-seed2.json`](r21-filtre-16sections-seed2.json) — schéma
  `drave.r21-filtre` v1, graine 20261204, 30 documents, 16 sections, six bras ; non suivi Git (`??`),
  `mtime` 2026-12-19 02:53:53.
- [`work/nuit-1218/prereg-r21-filtre-16s-seed2.md`](../work/nuit-1218/prereg-r21-filtre-16s-seed2.md)
  — pré-enregistrement de cette deuxième graine (2026-12-19 02:34 EST).
- `work/nuit-1218/lancer_r21_filtre16_seed2_apres_r22.sh`,
  `work/nuit-1218/r21/filtre-16sections-seed2.log`,
  `work/nuit-1218/r21/filtre-16sections-seed2.done` — lanceur, journal et fin de run (`rc=0`,
  2026-12-19 02:53:54), hors Git.
- [`reports/rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md) — fiche 16 sections
  graine 20261203 (référence et comparaison, non réécrite).
- [`reports/rapport-r21-filtre.md`](rapport-r21-filtre.md) — fiche 12 sections reconstituée
  (graine 20261203) et tableau § 5 citant la graine 20261204 (référence, non réécrite).
- [`reports/r21-filtre-seed2.json`](r21-filtre-seed2.json) — JSON 12 sections graine 20261204
  (comparaison appariée 12 → 16).
- [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) § 3 quinquies — moyennes 12 sections à deux
  graines (`filtre` 88,3 %, `bm25_top3` 98,3 %, `full` 10,0 %), cité via `rapport-r21-filtre.md`.
- [`tools/r21_filtre.py`](../tools/r21_filtre.py) — dispositif, bras, métriques, troncature.
