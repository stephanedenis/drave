# R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, full 16,7 % et 20/30 entrées tronquées
> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm25_top3` **100,0 % (30/30)** (citation §2 **3,3 %, 1/30**, et non 0/30), `full` **16,7 % (5/30)** avec **73,3 % (22/30) de codes inventés**, `closed_book` **0,0 % (0/30)** et **100,0 % (30/30) refus** ; instrument `filtre` **30/30** phrases exactes et **précision 1,0** ; **20/30 entrées `full` (66,7 %) au plafond de 6 144 jetons**.
> **Mesure** : JSON strict [`reports/r21-filtre-16sections.json`](r21-filtre-16sections.json) (schéma `drave.r21-filtre` v1, n = 30 par bras, 6 bras), run terminé le 2026-12-19 01:09:14 EST (`rc=0`, `work/nuit-1218/r21/filtre-16sections.done`).
> **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), bf16, greedy (`do_sample=False`), 64 jetons de sortie, `--sections 16`, `--max-entree 6144`, graine 20261203, 30 documents synthétiques français (`data/corpus_fr_litterature.txt`) à fait unique en section 2 ; `tools/r21_filtre.py` non modifié.
> **Contrôle négatif** : `closed_book` 0/30 exact et 30/30 refus (« inconnu »), citation inventée §4 sur 30/30 ; `full` 22/30 codes inventés (73,3 %) pour 5/30 exact ; `filtre_section` échoue 5/30 avec la seule sortie « (section 16) » sans code.
> **Ce qui pourrait le rendre faux** : troncature gauche à 6 144 non signalée dans le JSON (20/30 `full` au plafond, contre 3/30 à 12 sections ; 4 des 5 bons `full` sont tronqués), mais 1/10 non tronqués reste juste ; filtre à lexique de modificateurs (14 avant, 8 après) et entité « sceau de la maison » fixés à la main pour ce banc, sans oracle de code ni de position ; documents synthétiques, une seule question, un seul modèle 3B, une seule graine, n = 30 ; métriques par sous-chaîne/regex ; `citation_2` des bras `filtre`/`bm25`/`bm25_top3` non interprétable (prompt sans étiquette de section, chiffre deviné) ; fiche 12 sections `reports/rapport-r21-filtre.md` absente, références 12 sections prises dans `rapport-r21-gist.md` et les JSON à 12 sections.
> **Pré-enregistrement** : [`work/nuit-1218/prereg-r21-filtre-16sections.md`](../work/nuit-1218/prereg-r21-filtre-16sections.md) (écrit le 2026-12-18 23:38 EST, avant lancement ; critère descriptif, comparaison aux 12 sections et notation de la troncature à 6 144).
> **Référence 12 sections** : [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) § 3 quinquies (deux graines : `filtre` 88,3 %, `bm25_top3` 98,3 %, `full` 10,0 %) ; graine 20261203 seule ([`r21-filtre.json`](r21-filtre.json)) : `filtre` 93,3 %, `full` 13,3 %, 3/30 tronqués.
> **Référence 16 sections gist** : [`reports/rapport-r21-gist-16sections.md`](rapport-r21-gist-16sections.md) (`gist` 93,3 %, `full2` 16,7 %, 20/30 tronqués à 6 144 ; 32 sections OOM CUDA non mesuré, aucun chiffre inventé).
> **Statut** : fiche écrite à partir du JSON mesuré et des sources citées ; aucun fichier existant modifié, aucun commit ; ligne de roadmap R2.1 ; prochaine action ci-dessous.

## 1. Question et pré-enregistrement

Le pré-enregistrement (`work/nuit-1218/prereg-r21-filtre-16sections.md`, 2026-12-18 23:38 EST)
demande si le **filtre d'entités classique R2.1** — mesuré à 12 sections (filtre 88,3 % à 118 jetons,
full/closed_book) — tient à **16 sections** (~6 400 jetons attendus) avec `--max-entree 6144`.
C'est le pendant « filtre classique » de l'essai gist 16 sections.

Le dispositif pré-enregistré est `tools/r21_filtre.py` **non modifié**, 30 documents, `--sections 16`,
conditions `filtre,filtre_section,bm25,bm25_top3,full,closed_book`, `--jetons 64`,
`--max-entree 6144`, graine 20261203, JSON `reports/r21-filtre-16sections.json` sur GPU1.
Le critère est **descriptif** : comparer aux 12 sections, noter la troncature éventuelle à 6 144 et
les contrôles `closed_book` ~0 % ; en cas d'OOM ou d'échec, nommer le négatif sans chiffre inventé.
Limites déclarées d'avance : documents synthétiques, une graine, un modèle 3B, filtre oracle
d'entité, fenêtre 16 sections tronquée à 6 144, pas de 32 sections (OOM).

## 2. Dispositif mesuré

Le lanceur `work/nuit-1218/lancer_r21_filtre_16sections_apres_gist16.sh` attend la fin de l'essai
gist 16 sections puis exécute :

```text
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_filtre.py \
  --documents 30 --sections 16 \
  --conditions filtre,filtre_section,bm25,bm25_top3,full,closed_book \
  --jetons 64 --max-entree 6144 --graine 20261203 \
  --json reports/r21-filtre-16sections.json
```

- **Exécution** : GPU1, `rc=0`, fin 2026-12-19 01:09:14 EST (`work/nuit-1218/r21/filtre-16sections.done`),
  journal `work/nuit-1218/r21/filtre-16sections.log` ; JSON écrit à 01:09.
- **Modèle** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`),
  `dtype=torch.bfloat16`, `device_map="cuda:0"`, `do_sample=False` (greedy), `max_new_tokens=64`,
  gabarit de chat avec la consigne système `CONSIGNE` de `tools/r21_filtre.py`.
- **Documents** : 30 documents français synthétiques de 16 sections issus de
  `data/corpus_fr_litterature.txt` ; entité « sceau de la maison », fait unique en section 2
  (« Le sceau de la maison porte le code … ») et distracteurs (dont deux quasi-appariements).
- **Filtre** : résolution d'entité par lexique de modificateurs — 14 modificateurs **avant**
  (`ancien`, `ancienne`, `autre`, `grand`, `grande`, `même`, `nouveau`, `nouvelle`, `petit`, `petite`,
  `premier`, `première`, `vieille`, `vieux`) et 8 **après** (`principal`, `principale`, `second`,
  `seconde`, `voisin`, `voisine`, `voisines`, `voisins`) — la phrase de l'entité **exacte** est gardée.
  Il ne connaît ni le code ni sa position ; l'entité et le lexique sont toutefois fixés à la main
  pour ce banc (le pré-enregistrement parle de « filtre oracle d'entité »).
- **Bras** (`tools/r21_filtre.py`) : `filtre` = phrase de l'entité exacte + question (~118 jetons) ;
  `filtre_section` = phrase exacte + dernière section (`Section 16.`) + question (~545) ;
  `bm25` = phrase la mieux classée par BM25 + question (~118) ; `bm25_top3` = trois meilleures
  mentions BM25 adjacentes + question (~165) ; `full` = document entier (16 sections) + question
  (~5 938) ; `closed_book` = question seule (100).
- **Troncature** : `tools/r21_filtre.py` garde les `max_entree` **derniers** jetons du prompt
  (`enc["input_ids"][:, -a.max_entree:]`) ; au-delà de 6 144, le début du prompt (consigne système
  et premières sections) est coupé. Le JSON ne porte pas de drapeau `tronque` ; on compte les entrées
  dont `entree_jetons` atteint exactement 6 144.
- **Métriques** (`noter`) : `correct` = présence du vrai code dans la sortie (sous-chaîne) ;
  `citation` = numéro de la première regex `section\s*(\d+)`, `citation_2` = ce numéro vaut 2 ;
  `code_invente` = présence d'un code `\b[A-Z]{2}-\d{3}\b` différent du vrai ; `refus` = « inconnu »
  dans la sortie en minuscules ; `entree_jetons` = longueur du prompt **après** troncature.
  L'instrument `filtre` mesure `filtre_exact` (phrase exacte trouvée) et `filtre_bonne_phrase`
  (le vrai code est dans la phrase extraite), avec leur précision.
- **Provenance** : le champ `date` du JSON vaut `2026-12-04` parce que cette valeur est **codée en
  dur** dans `tools/r21_filtre.py` ; la date réelle du run est celle du journal et du fichier `.done`
  (2026-12-19 01:09). Le JSON est non suivi par Git (`??`).

## 3. Résultats mesurés — 16 sections, 30 documents par bras

Taux en % (effectif), jetons d'entrée en moyenne par document. Source :
`reports/r21-filtre-16sections.json`, `resume` et `details`.

| bras | correct | citation §2 (`citation_2`) | code inventé | refus | jetons d'entrée |
|---|---:|---:|---:|---:|---:|
| `filtre` | **93,3 % (28/30)** | 33,3 % (10/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) |
| `filtre_section` | 83,3 % (25/30) | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | 545,3 (334–1 419) |
| `bm25` | 93,3 % (28/30) | 33,3 % (10/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) |
| `bm25_top3` | **100,0 % (30/30)** | 3,3 % (1/30) | 0,0 % (0/30) | 0,0 % (0/30) | 165,0 (153–308) |
| `full` | 16,7 % (5/30) | 3,3 % (1/30) | **73,3 % (22/30)** | 0,0 % (0/30) | 5 937,7 (4 847–6 144) |
| `closed_book` | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | **100,0 % (30/30)** | 100,0 (100–100) |

**Instrument.** `filtre_instrument` : **30/30** `phrases_exactes`, **30/30** `bonne_phrase`,
**précision 1,0**. Les 2 échecs de `filtre` sont des échecs de génération sur phrase extraite
correcte : doc01 sort `(Section 1)` et doc25 `(Vers 4ème phrase du texte) (section N)`, sans code.
Les 5 échecs de `filtre_section` (doc00, doc06, doc13, doc14, doc15) sortent tous la seule
`(section 16)`, sans code.

**Troncature.** `full` : **20/30 (66,7 %) à 6 144 jetons** ; les 10 entrées non tronquées vont de
4 847 à 6 079 jetons. Les 5 bonnes réponses sont doc03 (4 847, non tronqué) et doc10, doc15, doc17,
doc21 (tous à 6 144, tronqués) : **4/5 bons sont tronqués** ; 4/20 tronqués sont justes contre 1/10
non tronqués. Aucune autre entrée n'atteint 6 144 (max 1 419 pour `filtre_section`, 308 pour
`bm25_top3`, 119 pour `filtre`/`bm25`, 100 pour `closed_book`).

**`bm25_top3`.** 30/30 exacts ; la régularité est réelle puisqu'il était déjà à 30/30 à 12 sections
(graine 20261203) et 29/30 à la graine 20261204. La citation §2 n'est que **1/30 (3,3 %)** : 29/30
sorties citent §1 et une seule (doc07) cite §2.

**Lecture de `citation_2`.** Le prompt de `filtre`, `bm25` et `bm25_top3` ne porte **aucune étiquette
de section** ; le modèle produit pourtant spontanément `(section 1)` ou `(section 2)` (pour `filtre` :
19 sorties §1, 10 §2, 1 sans citation). Les 33,3 % de `citation_2` sont donc un **numéro deviné**, pas
une citation de la source. `filtre_section` porte l'étiquette explicite `Section 16.` de la dernière
section : le modèle recopie 16 (25/30) ou cite 1 (5/30), jamais 2 — son `citation_2` = 0/30 est
structurel. `full`, seul bras qui étiquette toutes les sections, ne cite aucune section dans 20/30
sorties et cite §2 dans 1/30 (sorties restantes sur d'autres sections).

## 4. Comparaison 12 sections vs 16 sections

**Source 12 sections.** La fiche annoncée `reports/rapport-r21-filtre.md` **n'existe pas** dans le
dépôt à l'heure de la rédaction (absent du disque et de l'historique Git ; vérifié par `ls` et
`git log -- reports/rapport-r21-filtre.md`). Les chiffres 12 sections sont donc repris des sources
mesurées existantes : `reports/rapport-r21-gist.md` § 3 quinquies (**deux graines réunies**,
60 documents : `filtre` 88,3 %, `bm25_top3` 98,3 %, `full` 10,0 %) et `reports/r21-filtre.json`
(**graine 20261203**, 30 documents), complété par `reports/r21-filtre-seed2.json` (graine 20261204).
Le 88,3 % du pré-enregistrement est la moyenne de 93,3 % (graine 20261203) et 83,3 % (graine
20261204) ; ce n'est pas un run unique.

Comparaison **appariée sur la graine 20261203** (même modèle, mêmes 30 documents, même code) :

| mesure | 12 sections (graine 20261203) | 16 sections (graine 20261203) | écart |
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
| `closed_book` exact / refus | 0 % / 100 % (30/30) | 0 % / 100 % (30/30) | 0 |
| instrument `filtre` | 30/30, précision 1,0 | 30/30, précision 1,0 | 0 |

Le JSON à 12 sections donne aussi 30/30 phrases exactes et précision 1,0. Les sorties sont
**identiques 30/30** entre les deux JSON pour `filtre`, `bm25` et `closed_book` (prompts locaux
indépendants du nombre de sections) ; `filtre_section` n'a qu'1/30 sortie identique (la dernière
section change), `bm25_top3` 23/30, `full` 2/30. Autrement dit, à graine égale, **le passage de 12 à
16 sections ne change rien au filtre** (mêmes 28/30, mêmes jetons, sorties identiques) ; le 88,3 %
regroupe deux graines et ne doit pas être comparé directement au 93,3 % d'une seule graine.

**`full` à 12 sections.** 4/30 exacts, tous non tronqués (4/27 non tronqués justes, 0/3 tronqués) ;
à 16 sections, 5/30 exacts (1/10 non tronqués, 4/20 tronqués) et 20/30 entrées au plafond. La
dégradation de la citation (`citation_2` 3/30 → 1/30) et la multiplication des troncatures
accompagnent la fenêtre plus longue, mais `full` reste bas même sans troncature (1/10 à 16 sections,
4/27 à 12 sections) : la troncature n'explique pas tout.

## 5. Comparaison avec la fenêtre 16 sections gist

Le pendant `r21_gist.py` à 16 sections (`reports/rapport-r21-gist-16sections.md`, même modèle,
mêmes 30 documents, graine 20261203, `--max-entree 6144`) donne :

| mesure 16 sections | filtre (`r21_filtre.py`, ce JSON) | gist (`r21_gist.py`, rapport) |
|---|---:|---:|
| phrase / gist seule | `filtre` 93,3 % (28/30), 118,1 j | `gist` 93,3 % (28/30), 648,9 j, citation juste 80,0 % (24/30) |
| document entier | `full` 16,7 % (5/30), 5 937,7 j | `full2` 16,7 % (5/30), 5 937,7 j |
| code inventé, document entier | 73,3 % (22/30) | `full2` 73,3 % (22/30) ; `wrong_gist` 90,0 % |
| entrées à 6 144 | 20/30 (66,7 %, bras `full`) | 20/30 (66,7 %, `full2` et `full_last`) |
| contrôle négatif | `closed_book` 0/30, refus 30/30 | `closed_book` 0/30, refus 30/30 |

Le bras `full` de ce JSON et `full2` du rapport gist ont **exactement les mêmes agrégats** (mêmes
5/30, 20/30 au plafond, 22/30 codes inventés, 5 937,7 jetons), ce qui recoupe la mesure et confirme
que le prompt « document entier » est le même. Le `gist` est **extractif oracle** (il sait où est la
phrase du fait), le filtre ne l'est pas mais atteint le même 93,3 % pour **5,5× moins de jetons**
(118,1 contre 648,9). Aucun chiffre 32 sections n'est produit : les deux runs gist 32 sections ont
échoué en OOM CUDA (`rc=1`, aucun JSON) ; le filtre 32 sections n'est pas mesuré.

## 6. Lecture et verdict honnête

**À 16 sections bornées à 6 144 jetons, le filtre classique tient.** `filtre` reste à **93,3 %
(28/30)** pour **118,1 jetons**, avec les **mêmes sorties 30/30** qu'à 12 sections sur la même
graine ; son instrument retrouve 30/30 la phrase exacte (précision 1,0). `filtre_section` reste à
83,3 % (25/30), `bm25` à 93,3 % et `bm25_top3` à 100 % (30/30, mais citation §2 1/30 et sélection
lexicale de trois mentions adjacentes). La fenêtre 16 sections ne coûte donc rien au filtre : il ne
lit que la phrase de l'entité exacte, pas le document.

**`full` reste très bas.** 16,7 % (5/30), +1 cas seulement vs 12 sections (4/30, 13,3 %), avec
**20/30 entrées tronquées** à 6 144 et **73,3 % de codes inventés**. La baisse de citation et la
troncature rendent la comparaison 12 → 16 des bras pleins **confondue par le plafond** ; `full` bas
à 12 comme à 16 sections montre que le problème est aussi le contexte long lui-même (1/10 non
tronqué juste à 16 sections, 4/27 à 12 sections).

**Contrôles.** `closed_book` échoue proprement (0/30, 30/30 refus) ; les 5 échecs de `filtre_section`
sont des sorties « (section 16) » sans code, pas des erreurs de récupération ; `bm25_top3` à 100 %
n'a que 3,3 % de citations §2, ce qui rappelle que l'exactitude n'est pas la citation.

## 7. Ce qui pourrait le rendre faux

1. **Troncature gauche à 6 144** : le JSON ne dit ni combien de jetons sont coupés ni de drapeau
   `tronque` ; le comptage à `entree_jetons == 6144` est une inférence. La tranche garde les derniers
   jetons, coupe la consigne système et les premières sections ; 20/30 entrées `full` sont au
   plafond (contre 3/30 à 12 sections) et 20/30 sorties `full` ne citent aucune section. Les 4/5 bons
   `full` sont tronqués : la troncature ne bloque donc pas toujours la réponse, et 1/10 non tronqués
   reste juste. Les chiffres `full` mesurent un prompt dégradé, pas une lecture propre du document.
2. **Filtre sans oracle de code mais à lexique et entité écrits pour le banc** : l'entité
   « sceau de la maison » et les 14+8 modificateurs sont fixés à la main ; il ne connaît ni le code
   ni sa position (instrument 30/30), mais il n'a rien appris et son comportement hors de ces motifs
   n'est pas testé. Le pré-enregistrement l'appelle « filtre oracle d'entité ».
3. **Échantillon et graine uniques à 16 sections** : n = 30, un seul modèle 3B bf16, une seule
   graine 20261203, greedy, une seule question, corpus synthétique français. Un cas vaut 3,3 pts ;
   l'écart `full` 12 → 16 (+1 cas) est dans le bruit. La référence 88,3 % agrège deux graines alors
   que le run 16 sections n'en a qu'une : la comparaison valide est 93,3 % vs 93,3 % (graine 1).
4. **Métriques par motifs** : `correct` = sous-chaîne du code vrai (un code inventé peut coexister),
   `code_invente` = autre code au format `[A-Z]{2}-\d{3}`, `refus` = mot « inconnu », citation par
   regex `section\s*(\d+)`. `citation_2` est ininterprétable comme qualité de citation pour
   `filtre`, `bm25`, `bm25_top3` (prompt sans étiquette de section) et pour `filtre_section`
   (l'étiquette présente est `Section 16.`) ; les 33,3 % de `filtre` sont des numéros devinés.
5. **Références 12 sections lacunaires** : `reports/rapport-r21-filtre.md` est absent ; les chiffres
   12 sections viennent de deux sources distinctes (agrégat deux graines dans `rapport-r21-gist.md`
   et JSON graine 1). Une comparaison 16 sections à 88,3 % mélangerait agrégat et run unique.
6. **Traçabilité** : le champ `date` du JSON est codé en dur à `2026-12-04` dans
   `tools/r21_filtre.py`, alors que le run date du 2026-12-19 01:09 (journal `.done` et mtime). La
   provenance repose sur le lanceur, le journal et le `.done`, pas sur ce champ.

## 8. Limites et 32 sections non mesuré

- **Non testé** : 32 sections — aucun chiffre pour le filtre ; côté gist, les deux runs 32 sections
  ont échoué en OOM CUDA (`--max-entree 16384` puis `8192`, `rc=1`, aucun JSON, d'après
  `reports/rapport-r21-gist-16sections.md`). Aucune extrapolation au-delà de 16 sections.
- **Non testé** : autres modèles (le 0,5B n'a été mesuré qu'à 12 sections), autres graines à
  16 sections, autres corpus, autres questions, autres langues, autres formats de codes.
- **Non mesuré** : nombre exact de jetons coupés par document, comportement au-delà de 6 144 sans
  troncature, et qualité de citation des bras sans étiquette de section.
- **Portée** : 30 documents synthétiques, une question à fait unique en section 2, un seul modèle 3B
  bf16, une graine, greedy 64 jetons, filtre à lexique de modificateurs et entité fixés à la main.
- **Sources** : `reports/r21-filtre-16sections.json` (non suivi Git), `work/nuit-1218/r21/filtre-16sections.log`
  et `.done`, `work/nuit-1218/prereg-r21-filtre-16sections.md` ; la fiche 12 sections attendue
  `reports/rapport-r21-filtre.md` n'existe pas.

## 9. Prochaine action

1. **Acquitter ou reconstituer** `reports/rapport-r21-filtre.md` (absent) à partir de
   `reports/r21-filtre.json` et `r21-filtre-seed2.json`, ou acter que `rapport-r21-gist.md`
   § 3 quinquies en tient lieu ; y expliciter que 88,3 % est la moyenne de deux graines.
2. Rejouer `tools/r21_filtre.py` à 16 sections sur la graine **20261204** pour une comparaison
   12/16 appariée sur deux graines (le run actuel n'a qu'une graine).
3. Si la question 32 sections est reprise, tester le filtre à `--sections 32` avec un budget qui
   tient en VRAM (par exemple `--max-entree 6144` en déclarant la troncature) plutôt qu'un cap
   élevé qui a échoué en OOM côté gist ; ne pas extrapoler 32 sections depuis cette fiche.
4. Aucun nouveau run n'est lancé dans cette fiche ; aucun fichier existant n'a été modifié.
