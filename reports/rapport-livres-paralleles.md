# D — Les livres parallèles Wikisource/Gutenberg : inventaire et extraction

> **Ligne de roadmap** : D (les données) · **Date** : 2026-12-01 · **Verdict** : **5 paires réelles**
> extraites — 10 volumes, **7 330 954 octets**, **1 226 225 mots**. Les **3 paires de la note
> d'ingestion sont retrouvées**, mais **Monte-Cristo est partiel** : le français n'est que le tome I,
> **31 chapitres sur 117**. Le corpus dit « vérifié » de Panini **ne l'est pas** : **3 de ses 11
> fichiers sont faux**. Gutenberg répond **503** (`retry-after: 21600`) : aucune traduction
> manquante n'a pu être téléchargée.

## 1. Le dispositif

| élément | valeur |
|---|---|
| bases | `Panini/research/data/mass_ingestion/backlog_gutenberg_{en,fr,es,de}.db` (SQLite, colonne `raw_text`) |
| corpus Panini | `data/gutenberg_multilingual_verified/` (11 fichiers, 6 œuvres) ; `data/gutenberg_multilingual_corpus/` (11 fichiers, 6 œuvres) |
| corpus Qtrinet | `data/wikisource/` (11 livres français, manifeste `reports/corpus-wikisource.json`) |
| scripts | `work/livres_paralleles/extraire_livres_paralleles.py`, `analyser_onze.py`, `controler_bases.py` |
| sortie texte | `data/livres_paralleles/<oeuvre>/<langue>.txt` — **octets bruts**, aucune normalisation |
| sortie mesure | `reports/livres-paralleles.json` |
| mot | regex `[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*` : « l'homme » = 1 mot, « dit-il » = 1 mot |
| langue | part des mots-outils (en/fr/de/es) sur 2 000 000 de caractères après 2 000 |
| UTF-8 | décodage **strict** des octets bruts (`text_factory=bytes` pour SQLite) |
| empreinte | SHA-256 des octets écrits, sans normalisation |

Budget : 75 min. Aucun commit, aucun fichier de pilotage touché. Aucun fichier écrit ne dépasse
**2,7 Mo** (le plus gros : `monte-cristo/en.txt`, 2 706 052 octets) — la limite de 100 Mo n'est pas
approchée.

## 2. Inventaire des 4 bases

| base | lignes | avec texte | échec | mots mesurés | octets de texte | fichier |
|---|---:|---:|---:|---:|---:|---:|
| en | 13 | 13 | 0 | 2 903 871 | 16 605 188 | 22 081 536 |
| fr | 11 | 10 | **1** | 941 147 | 6 024 725 | 7 024 640 |
| es | 10 | 10 | 0 | 1 563 349 | 9 484 359 | 11 751 424 |
| de | 10 | 10 | 0 | 1 187 948 | 8 207 820 | 9 842 688 |
| **total** | **44** | **43** | **1** | **6 596 315** | **40 322 092** | **50 700 288** |

- **Mots annoncés** par la colonne `word_count` : **6 594 525** ; mesurés : **6 596 315** — écart
  **+1 790 (+0,027 %)** au total, mais **de −2,1 % à +3,4 %** fichier par fichier (les deux
  tokeniseurs ne découpent pas les composés et les apostrophes de la même façon).
- **UTF-8** : **44/44 valides** en décodage strict ; **0** caractère de remplacement, **0** mojibake,
  **1** caractère de contrôle (de, `pg24746`, Humboldt) dans tout le corpus.
- **Statuts** : 43 `v14_decomposed`, **1 `download_failed`** —
  `pg26296`, « Les mille et une nuits, tome premier », **55 octets, 9 mots** : ce n'est pas un texte.
- **Langues** : les **43 textes réels** sont tous dans leur langue déclarée ; la 44e ligne
  (l'échec de 9 mots) est trop courte pour être détectée.
- **Auteurs présents dans ≥ 2 bases** : **Shakespeare**, **Dumas**, **Dostoyevsky** — exactement les
  trois paires attendues. Contrôle négatif utile : Sade n'apparaît pas, parce que le livre allemand
  est de **Iwan Bloch** *sur* Sade, pas une traduction — un appariement par auteur seul l'aurait
  compté à tort.

Les 44 lignes (titre, auteur, mots mesurés/annoncés) sont en **annexe A**.

## 3. Les 3 paires de la note d'ingestion — vérifiées

| œuvre | langues | octets | mots | ratio de mots | structure | verdict |
|---|---|---|---:|---:|---|---|
| Monte-Cristo | en/fr | 3 454 006 | 585 036 | fr/en **0,262** | **117** ch. (en) / **31** ch. (fr) ; le FR finit « FIN DU TOME PREMIER » | **partielle** : le FR couvre les ch. 1–31 |
| Roméo et Juliette | en/fr | 390 664 | 65 593 | fr/en **1,522** (1,28 hors préface) | 5 actes, **24 scènes** des deux côtés | complète ; préface FR de 3 871 mots à retirer |
| Crime et Châtiment | en/es | 2 304 669 | 385 136 | es/en **0,858** | **39** ch. (en) / **40** (es) | complète ; le découpage ES a un chapitre de plus |
| Alice au pays des merveilles | en/fr | 335 408 | 56 204 | fr/en **1,109** | 12 ch. / 12 | complète |
| Le Tour du monde en 80 jours | en/fr | 846 207 | 134 256 | fr/en **1,115** | 37 ch. / 37 | complète |
| **total** | | **7 330 954** | **1 226 225** | | | **5 paires** |

### 3.1 Monte-Cristo : la paire est partielle, et c'est mesuré

Le texte anglais compte **463 433 mots** et **117 chapitres** ; le français **121 603 mots** et
**31 chapitres**, et se termine par « **FIN DU TOME PREMIER** ». Le bloc anglais qui précède le
chapitre 32 pèse **119 845 mots** ; le rapport français / anglais sur ce sous-ensemble est
**1,0147** — un rapport de traduction plausible. Autrement dit : **le français couvre les 31
premiers chapitres**, et **86 chapitres n'ont pas de contrepartie française**. Un alignement proportionnel des textes
entiers serait faux : il comprimerait 463 000 mots anglais dans 121 000 mots français.

### 3.2 Roméo et Juliette : le ratio global est gonflé par la préface

Le fichier français contient **3 871 mots de préface** avant « PERSONNAGES ». La pièce seule fait
**32 712 mots** contre **25 561** en anglais, soit **1,28** — et non 1,52. Les deux textes ont
**5 actes et 24 scènes**. Il faut couper à la ligne 453 (`PERSONNAGES`) avant tout alignement.

### 3.3 Crime et Châtiment : 40 chapitres espagnols contre 39 anglais

Le rapport 046 avait retenu **24 chapitres** de moins de 30 000 caractères, donc il n'avait pas
rencontré le problème. Pour une paire complète, il faudra **localiser le chapitre ES en trop** avant
d'apparier le chapitre *i* au chapitre *i* : après le décalage, tous les appariements sont faux.

## 4. Le corpus « vérifié » de Panini : 8 vrais fichiers, 3 faux

| fichier | œuvre attendue | langue attendue | langue réelle | octets | verdict |
|---|---|---|---:|---:|---|
| `alice_wonderland/alice_wonderland_en.txt` | Alice | en | en | 151 191 | vrai |
| `alice_wonderland/alice_wonderland_fr.txt` | Alice | fr | fr | 184 217 | vrai |
| `around_world_80_days/around_world_80_days_en.txt` | Tour du monde | en | en | 383 991 | vrai |
| `around_world_80_days/around_world_80_days_fr.txt` | Tour du monde | fr | fr | 462 216 | vrai |
| `frankenstein/frankenstein_en.txt` | Frankenstein | en | en | 421 633 | vrai |
| `metamorphosis/metamorphosis_en.txt` | La Métamorphose | en | en | 142 017 | vrai |
| `dracula/dracula_en.txt` | Dracula | en | en | 870 683 | vrai |
| `pride_prejudice/pride_prejudice_en.txt` | Orgueil et Préjugés | en | en | 752 583 | vrai |
| `dracula/dracula_fr.txt` | Dracula | fr | **en** | 87 871 | **autre œuvre** |
| `metamorphosis/metamorphosis_de.txt` | La Métamorphose | de | **en** | 809 302 | **autre œuvre** |
| `pride_prejudice/pride_prejudice_de.txt` | Orgueil et Préjugés | de | **en** | 705 378 | **même œuvre, mauvaise langue** |

Les trois faux, nommés :

- `dracula_fr.txt` est **« Vocations Explained: Matrimony, Virginity, the Religious State and the
  Priesthood »** de Dennis J. Downing (14 646 mots, anglais) — rien à voir avec Stoker ;
- `metamorphosis_de.txt` est **« Library Work with Children »** d'Alice Isabel Hazeltine
  (137 595 mots, anglais) — rien à voir avec Kafka ;
- `pride_prejudice_de.txt` est **« Pride and Prejudice » en anglais** (PG 42671, 122 551 mots) : la
  contenance des 10-grammes contre l'anglais de la base est de **0,8717**, donc c'est bien le même
  roman, mais **pas en allemand**.

Le corpus **non vérifié** ajoute deux autres faux :

- `around_world_80_days_es.txt` est l'**anglais PG 103** (contenance **0,954** contre l'anglais) ;
- `frankenstein_de.txt` est **« Bessie and Her Friends »** de Joanna H. Mathews (340 534 octets,
  anglais).

**Conséquence** : les métadonnées portent `download_success: true` pour ces fichiers ; la langue n'a
jamais été mesurée. Il y a **5 textes faux distincts, 6 copies**. Les fichiers vrais pèsent
**3 368 531 octets** ; les faux **1 602 551**. Les paires complètes du corpus vérifié sont **Alice**
et **Le Tour du monde** ; Dracula, Frankenstein, La Métamorphose et Orgueil restent des
**célibataires anglais**.

## 5. Qualité des 10 fichiers extraits

| œuvre | langue | octets | mots | UTF-8 | BOM | CRLF | U+FFFD | mojibake | ctrl | début PG | fin PG |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| monte-cristo | en | 2 706 052 | 463 433 | oui | non | 0 | 0 | 0 | 0 | 0 | 2 627 313 |
| monte-cristo | fr | 747 954 | 121 603 | oui | non | 0 | 0 | 0 | 0 | 0 | 727 551 |
| romeo-et-juliette | en | 144 501 | 26 011 | oui | non | 0 | 0 | 0 | 0 | 0 | 142 522 |
| romeo-et-juliette | fr | 246 163 | 39 582 | oui | **oui** | 5 395 | 0 | 0 | 0 | 1 009 | 222 162 |
| crime-et-chatiment | en | 1 201 725 | 207 273 | oui | non | 22 448 | 0 | 0 | 0 | 856 | 1 158 108 |
| crime-et-chatiment | es | 1 102 944 | 177 863 | oui | non | 21 313 | 0 | 0 | 0 | 0 | 1 074 719 |
| alice | en | 151 191 | 26 646 | oui | non | 0 | 0 | 0 | 0 | 0 | 144 650 |
| alice | fr | 184 217 | 29 558 | oui | **oui** | 4 142 | 0 | 0 | 0 | 1 078 | 161 790 |
| tour-du-monde-80-jours | en | 383 991 | 63 492 | oui | non | 7 934 | 0 | 0 | 0 | 0 | 377 173 |
| tour-du-monde-80-jours | fr | 462 216 | 70 764 | oui | **oui** | 9 658 | 0 | 0 | 0 | 767 | 431 590 |

- **Encodage** : 10/10 UTF-8 valides ; aucun U+FFFD, aucun mojibake, aucun caractère de contrôle.
- **Marqueurs Project Gutenberg** : présents dans les **10** fichiers. Les offsets `début`/`fin` du
  JSON permettent de couper sans heuristique. Les pieds de licence pèsent **46 à 18 858 octets** —
  les fichiers au nouveau format (BOM, CRLF) en portent 18 800.
- **Aucun fichier > 100 Mo** ; le plus gros est Monte-Cristo EN (2,7 Mo).

### 5.1 Doublons mesurés — le volume nominal n'est pas du contenu unique

| comparaison | mesure | verdict |
|---|---|---|
| Alice EN, base vs corpus vérifié | SHA-256 identique (`a3a27f8e…`) | **copie exacte** |
| Orgueil EN, base vs corpus vérifié | Jaccard 10-grammes **1,0** | **copie exacte** |
| Roméo EN vs *Complete Works* (pg100) | contenance **0,9988** | la pièce est **dans** l'anthologie |
| Alice FR, les deux corpus Panini | contenance **0,9992** | même texte, formats différents |
| Les Trois Mousquetaires FR, base vs Wikisource | **220 491** vs **218 287** mots | deux éditions, **non dédupliquées** |
| Orgueil « DE » vs Orgueil EN | contenance **0,8717** | même roman anglais |

Le contrôle négatif des paires est propre : entre langues différentes, le Jaccard des 8-grammes est
**0,0** (attendu). Les doublons ci-dessus sont donc bien des recopies, pas des hasards de
tokenisation.

## 6. Les 11 livres Wikisource

| livre | pages | octets | mots | UTF-8 | sha256 |
|---|---:|---:|---:|---|---|
| Balzac — Le Père Goriot (1910) | 358 | 559 199 | 89 848 | oui | `39218270` |
| Dumas — Les Trois Mousquetaires (1849) | 554 | 1 381 699 | 218 287 | oui | `27658528` |
| Flaubert — Madame Bovary (Conard, 1910) | 656 | 1 094 023 | 170 940 | oui | `9736ff62` |
| Hugo — Les Misérables, tome IV (1890) | 622 | 754 310 | 118 595 | oui | `b4f92b62` |
| Hugo — Les Misérables, tome V (1890) | 535 | 656 575 | 103 935 | oui | `e51d5560` |
| Stendhal — Le Rouge et le Noir | 522 | 1 040 202 | 168 697 | oui | `d1f0afed` |
| Maupassant — Bel-Ami | 456 | 651 901 | 103 501 | oui | `153514f6` |
| Sand — La Mare au Diable | 218 | 221 179 | 37 000 | oui | `1d3ef2d9` |
| Verne — Le Tour du monde en 80 jours | 224 | 434 545 | 66 322 | oui | `64e28739` |
| Verne — Vingt mille lieues sous les mers | 452 | 908 648 | 137 869 | oui | `94ccadf4` |
| Zola — Germinal | 591 | 1 054 417 | 164 593 | oui | `12a90967` |
| **total** | **5 188** | **8 756 698** | **1 379 587** | **11/11** | |

> Les SHA-256 complets sont dans `reports/livres-paralleles.json`, clé
> `onze_wikisource.livres[].sha256` ; les 8 premiers caractères suffisent à identifier un fichier.

- **Concordance** : la somme mesurée (8 756 698 octets) égale **exactement** la somme du manifeste
  (`coherent: true`) — contrôle de la collecte.
- **Artefacts wikitexte** : **0** `{{`/`}}`, **0** `[[`/`]]`, **0** `Page:`, **0** `100px` ;
  **2** `center|` (Le Tour du monde). Les lignes courtes (moins de 20 caractères) font 1 à 9 % des
  lignes — normal pour des dialogues et des vers.
- **Langue** : les 11 sont détectés `fr` ; **0** BOM, **0** U+FFFD, **0** mojibake.
- **Limite** : ces 11 livres sont **français seulement**. Un seul a un jumeau anglais local :
  *Le Tour du monde* (paire n° 5). *Les Misérables* IV–V a un **candidat** espagnol partiel (voir
  § 8.3). Les 8 autres n'ont **aucune** contrepartie locale.

## 7. Ce qui pourrait rendre ces chiffres faux

- **Le comptage des mots** est le mien, pas celui de Panini : écart total +0,027 %, mais jusqu'à
  **+3,4 %** sur Roméo FR et **−2,1 %** sur Les Trois Mousquetaires. Aucun des deux n'est « le vrai »
  compte : le tokeniseur doit être déclaré dans toute comparaison.
- **La détection de langue** est un simple vote de mots-outils. Elle attrape les faux grossiers
  (anglais étiqueté allemand), pas un texte **bilingue** ni un texte avec un long appareil critique.
  Les 11 fichiers Wikisource sont détectés `fr` d'ensemble ; je n'ai pas vérifié page par page.
- **L'identité** est établie par titre/auteur dans les 50 000 premiers caractères, puis par
  contenance de n-grammes. Un texte sans page de titre, ou une édition très remaniée, pourrait
  échapper au test. Inversement, un texte qui **cite** longuement une œuvre pourrait passer pour
  elle.
- **Monte-Cristo** : toute mesure qui traite les deux fichiers comme la même œuvre entière est
  fausse. Le rapport 046 avait déjà écarté cette paire pour cette raison ; la note d'ingestion, elle,
  la présentait comme une paire — les deux ne disent pas la même chose.
- **Roméo** : le ratio 1,52 est celui des fichiers entiers ; 1,28 est celui des pièces. Un alignement
  qui inclut la préface créera un décalage initial.
- **Crime** : 40 chapitres ES contre 39 EN. L'appariement *i* ↔ *i* est faux après le chapitre en
  trop ; le rapport 046 avait noté 39/40 mais ne gardait que 24 chapitres, donc le décalage ne le
  touchait pas.
- **Les doublons** (Alice, Orgueil, Roméo, Les Trois Mousquetaires) font que le volume nominal
  **7 330 954 octets** n'est pas 7,33 Mo de contenu unique : Alice EN et Orgueil EN sont déjà dans la
  base ; Roméo EN est dans les œuvres complètes.
- **Gutenberg répond 503** (`retry-after: 21600`, soit 6 h) au moment de la mesure. Les identifiants
  enregistrés pour les traductions manquantes sont **faux** (voir § 8.2) : on ne peut pas conclure
  que ces traductions n'existent pas, seulement qu'elles **n'ont pas été obtenues**.
- **Les 11 livres Wikisource** sont post-nettoyés, mais je n'ai mesuré que des marqueurs de wikitexte.
  Les en-têtes de page, filets et coquilles de scan ne sont pas détectés par ces compteurs : un
  contrôle à l'œil reste nécessaire.
- **Aucun alignement paragraphe à paragraphe** n'est fait ici : les structures (chapitres, scènes)
  sont vérifiées, pas les unités fines. C'est la limite explicite de ce rapport.

## 8. Les « 11 livres » : deux listes, et une troisième lecture

Le dépôt emploie « les 11 livres » pour **deux ensembles différents**. Il faut les séparer, sinon la
question « lesquels manquent ? » n'a pas de réponse.

### 8.1 Si ce sont les 11 livres Wikisource — **0 manquant**

Les 11 fichiers sont présents, mesurés, cohérents avec le manifeste (§ 6). Ce qui manque n'est pas
le fichier, c'est la **contrepartie** : 1 paire existe (*Le Tour du monde*), 1 candidat
(*Les Misérables*), **8 traductions anglaises ne sont pas téléchargées** (Les Trois Mousquetaires,
Madame Bovary, Germinal, Le Rouge et le Noir, Vingt mille lieues, Bel-Ami, Le Père Goriot, La Mare au
Diable). Où les prendre : `gutenberg.org`, traduction anglaise du même titre ; identifiants à
confirmer au catalogue (le réseau est en 503).

### 8.2 Si ce sont les 11 fichiers Gutenberg « vérifiés » — **3 faux, 4 traductions manquent**

| manquant | ce qui est enregistré | ce que le fichier est réellement | où prendre |
|---|---|---|---|
| Dracula **FR** | PG 31311 | *Vocations Explained* (Downing), anglais | fr.wikisource.org ou Gutenberg, **à vérifier** (droits de la traduction) |
| La Métamorphose **DE** | PG 915 | *Library Work with Children* (Hazeltine) | Projekt Gutenberg-DE (`projekt-gutenberg.org`), zeno.org |
| Orgueil et Préjugés **DE** | PG 42671 | *Pride and Prejudice* **en anglais** | Projekt Gutenberg-DE (`projekt-gutenberg.org`), zeno.org |
| Frankenstein **DE** | PG 46762 (corpus non vérifié) | *Bessie and Her Friends* (Mathews) | Projekt Gutenberg-DE (`projekt-gutenberg.org`), zeno.org |

Aucune de ces quatre traductions n'a été obtenue : les fichiers enregistrés sont les faux
ci-dessus, et le réseau Gutenberg renvoie **503** et `retry-after: 21600`. Les identifiants notés dans les métadonnées **ne désignent pas** les œuvres attendues ; il faut
les retrouver au catalogue, puis **contrôler la langue** avant d'écrire `download_success`.

### 8.3 Si « 11 livres » veut dire **11 paires** — 5 présentes, 6 à faire

Le chemin le plus court, dans l'ordre :

1. **Corriger les 4 fausses traductions** (Dracula FR, Métamorphose DE, Orgueil DE, Frankenstein DE)
   → **9 paires** ;
2. **Ajouter 2 paires** parmi les candidates mesurées ci-dessous → **11 paires**.

| candidate | côté français | côté à prendre | état |
|---|---|---|---|
| Les Misérables | Wikisource IV+V, **222 530 mots** | ES PG 78068, **265 146 mots** (ratio **1,19**) | **candidat** : le découpage « 2 tomes ES / tomes IV–V FR » n'est pas vérifié |
| Vingt mille lieues | Wikisource, **137 869 mots** | EN PG 164 (à confirmer) | à télécharger |
| Les Trois Mousquetaires | Wikisource **218 287** / base **220 491** | EN PG 1257 (à confirmer) | à télécharger ; deux éditions FR à dédupliquer |
| Madame Bovary | Wikisource, **170 940 mots** | EN PG 2413 (à confirmer) | à télécharger |
| Le Rouge et le Noir | Wikisource, **168 697 mots** | EN PG 2454 (à confirmer) | à télécharger |
| Germinal | Wikisource, **164 593 mots** | EN (id à confirmer) | à télécharger |
| Bel-Ami | Wikisource, **103 501 mots** | EN (id à confirmer) | à télécharger |
| Le Père Goriot | Wikisource, **89 848 mots** | EN PG 1237 (à confirmer) | à télécharger |
| La Mare au Diable | Wikisource, **37 000 mots** | EN (id à confirmer) | à télécharger |

Les identifiants marqués « à confirmer » ne sont **pas** vérifiés dans cette session (catalogue
injoignable). Les volumes, eux, sont mesurés.

## 9. La suite, dans l'ordre

1. **Re-télécharger** les 4 traductions quand Gutenberg revient (503, 6 h), avec un **contrôle de
   langue obligatoire** avant écriture ; ne jamais faire confiance à `download_success`.
2. **Corriger les métadonnées** : titre, auteur, langue **mesurée**, SHA-256, taille — les faux
   fichiers (3 dans le corpus vérifié, 2 dans l'autre) portent aujourd'hui `download_success: true`.
3. **Nettoyer** les 10 fichiers extraits : couper aux marqueurs PG (offsets dans le JSON), retirer
   la préface de Roméo FR (3 871 mots).
4. **Aligner** : Monte-Cristo ch. 1–31 seulement ; Roméo à partir de `PERSONNAGES` ; Crime en
   localisant le chapitre ES en trop avant l'appariement.
5. **Mesurer Les Misérables** (FR IV+V contre ES tome 2) : si le découpage se vérifie, c'est la
   sixième paire ; sinon, prendre Vingt mille lieues.
6. **Dédupliquer** : Alice EN et Orgueil EN (copies exactes), Roméo EN dans les œuvres complètes,
   Les Trois Mousquetaires FR (deux éditions).

## 10. Commandes

```bash
# inventaire et schéma
sqlite3 Panini/research/data/mass_ingestion/backlog_gutenberg_en.db ".schema"
for f in Panini/research/data/mass_ingestion/backlog_gutenberg_*.db; do
  sqlite3 "$f" "SELECT count(*), count(raw_text), sum(word_count) FROM backlog;"
done

# extraction + mesures (écrit data/livres_paralleles/ et reports/livres-paralleles.json)
python3 work/livres_paralleles/extraire_livres_paralleles.py --ecrire

# identités des 11 fichiers « vérifiés », doublons, Wikisource, Misérables
python3 work/livres_paralleles/analyser_onze.py --ecrire

# contrôle des 44 lignes : langue réelle, UTF-8, auteurs, paires
python3 work/livres_paralleles/controler_bases.py --ecrire

# réseau
curl -sS -I --max-time 8 https://www.gutenberg.org/   # HTTP/2 503, retry-after: 21600
```

## 11. Fichiers écrits

| chemin | octets | quoi |
|---|---:|---|
| `data/livres_paralleles/monte-cristo/{en,fr}.txt` | 2 706 052 / 747 954 | 2 volumes |
| `data/livres_paralleles/romeo-et-juliette/{en,fr}.txt` | 144 501 / 246 163 | 2 volumes |
| `data/livres_paralleles/crime-et-chatiment/{en,es}.txt` | 1 201 725 / 1 102 944 | 2 volumes |
| `data/livres_paralleles/alice-au-pays-des-merveilles/{en,fr}.txt` | 151 191 / 184 217 | 2 volumes |
| `data/livres_paralleles/tour-du-monde-80-jours/{en,fr}.txt` | 383 991 / 462 216 | 2 volumes |
| `reports/livres-paralleles.json` | 114 457 | inventaire, mesures, verdicts, 11 Wikisource |
| `reports/rapport-livres-paralleles.md` | ce fichier | la fiche |
| `work/livres_paralleles/extraire_livres_paralleles.py` | — | extraction |
| `work/livres_paralleles/analyser_onze.py` | — | identités, doublons, Wikisource |
| `work/livres_paralleles/controler_bases.py` | — | contrôle des 44 lignes |
| `data/livres_paralleles/README.md` | — | provenance et avertissements |
| `work/livres_paralleles/tableaux.md` | — | tableaux générés |

Total `data/livres_paralleles/` : **7 330 954 octets** (7,0 Mio), 10 fichiers. **Aucun fichier > 100 Mo.**

## 12. Voir aussi

- [la note d'ingestion des corpus](../docs/archive/note-ingestion-corpus.md) (§ 3 : les trois paires) ;
- [la diversité Wikisource](rapport-diversite-wikisource.md) (les 11 livres français) ;
- [le protocole de date](rapport-protocole-date.md) (les 11 œuvres communes Panini — autre
  chose que les 11 livres) ;
- [la campagne toutes-langues](toutes-langues/046-46-deuxieme-uvre-parallele-et-deuxieme-coup.md)
  (Crime et Châtiment, 24 chapitres sous 30 000 caractères).

---

## Annexe A — les 44 lignes des 4 bases


**en** — 13 lignes, 2 903 871 mots, 16 605 188 octets

| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| The Complete Works of William Shakespeare | Shakespeare, William | 964 752 | 963 478 | v14_decomposed |
| The Count of Monte Cristo | Dumas, Alexandre | 463 433 | 460 989 | v14_decomposed |
| Middlemarch | Eliot, George | 321 646 | 319 407 | v14_decomposed |
| The City of God, Volume I | Augustine, of Hippo, Saint | 232 327 | 231 188 | v14_decomposed |
| Moby Dick; Or, The Whale | Melville, Herman | 214 425 | 212 814 | v14_decomposed |
| Crime and Punishment | Dostoyevsky, Fyodor | 207 273 | 206 549 | v14_decomposed |
| Pride and Prejudice | Austen, Jane | 127 649 | 127 377 | v14_decomposed |
| The Adventures of Sherlock Holmes | Doyle, Arthur Conan | 107 819 | 107 562 | v14_decomposed |
| Frankenstein; or, the modern prometheus | Shelley, Mary Wollstonecraft | 75 158 | 75 060 | v14_decomposed |
| The Blue Castle: a novel | Montgomery, L. M. (Lucy Maud) | 69 490 | 68 292 | v14_decomposed |
| A Room with a View | Forster, E. M. (Edward Morgan) | 67 242 | 66 617 | v14_decomposed |
| Alice's Adventures in Wonderland | Carroll, Lewis | 26 646 | 26 543 | v14_decomposed |
| Romeo and Juliet | Shakespeare, William | 26 011 | 25 976 | v14_decomposed |

**fr** — 11 lignes, 941 147 mots, 6 024 725 octets

| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| Les trois mousquetaires | Dumas, Alexandre | 220 491 | 225 175 | v14_decomposed |
| L'île mystérieuse | Verne, Jules | 194 473 | 196 365 | v14_decomposed |
| Le comte de Monte-Cristo, Tome I | Dumas, Alexandre | 121 603 | 121 597 | v14_decomposed |
| Le Fantôme de l'Opéra | Leroux, Gaston | 101 212 | 100 981 | v14_decomposed |
| Voyage au Centre de la Terre | Verne, Jules | 70 033 | 70 092 | v14_decomposed |
| Arsène Lupin, gentleman-cambrioleur | Leblanc, Maurice | 57 676 | 57 585 | v14_decomposed |
| Les crimes de l'amour: Précédé d'un avant-propos, suivi des idées sur les romans, de l'auteur des crimes de l'amour à Villeterque, d'une notice bio-bibliographique du marquis de Sade: l'homme et ses é | Sade, marquis de | 51 453 | 51 253 | v14_decomposed |
| Les enchantements de la forêt | Theuriet, André | 47 449 | 47 143 | v14_decomposed |
| Roméo et Juliette: Tragédie | Shakespeare, William | 39 582 | 38 298 | v14_decomposed |
| Le cas étrange du docteur Jekyll; Un logement pour la nuit | Stevenson, Robert Louis | 37 166 | 36 996 | v14_decomposed |
| Les mille et une nuits, tome premier | Unknown | 9 | 9 | download_failed |

**es** — 10 lignes, 1 563 349 mots, 9 484 359 octets

| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| Don Quijote | Cervantes Saavedra, Miguel de | 386 847 | 389 719 | v14_decomposed |
| Los miserables - Tomo 2 (de 2) | Hugo, Victor | 265 146 | 263 882 | v14_decomposed |
| Los argonautas | Blasco Ibáñez, Vicente | 208 054 | 207 405 | v14_decomposed |
| El crimen y el castigo | Dostoyevsky, Fyodor | 177 863 | 176 258 | v14_decomposed |
| Sangre y arena | Blasco Ibáñez, Vicente | 114 838 | 114 418 | v14_decomposed |
| Historia de la literatura y del arte dramático en España, tomo II | Schack, Adolf Friedrich von | 104 306 | 103 805 | v14_decomposed |
| Insolación y Morriña (Dos historias amorosas) | Pardo Bazán, Emilia, condesa de | 87 222 | 86 496 | v14_decomposed |
| La cuerda del ahorcado: Últimas aventuras de Rocambole: I El Loco de Bedlam | Ponson du Terrail | 77 432 | 77 324 | v14_decomposed |
| Andanzas y visiones españolas | Unamuno, Miguel de | 77 515 | 76 958 | v14_decomposed |
| Cuentos de amor | Pardo Bazán, Emilia, condesa de | 64 126 | 63 640 | v14_decomposed |

**de** — 10 lignes, 1 187 948 mots, 8 207 820 octets

| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| Buddenbrooks: Verfall einer Familie | Mann, Thomas | 233 243 | 237 626 | v14_decomposed |
| Die Traumdeutung | Freud, Sigmund | 216 887 | 217 622 | v14_decomposed |
| Der Zauberberg. Zweiter Band | Mann, Thomas | 162 431 | 164 270 | v14_decomposed |
| Der Zauberberg. Erster Band | Mann, Thomas | 149 889 | 151 380 | v14_decomposed |
| Der Marquis de Sade und seine Zeit. | Bloch, Iwan | 136 320 | 136 030 | v14_decomposed |
| Reise in die Aequinoctial-Gegenden des neuen Continents. Band 2. | Humboldt, Alexander von | 110 567 | 110 148 | v14_decomposed |
| Dr. Mabuse, der Spieler : $b Roman | Jacques, Norbert | 73 962 | 74 708 | v14_decomposed |
| Venus im Pelz | Sacher-Masoch, Leopold, Ritter von | 39 402 | 40 098 | v14_decomposed |
| Aus dem Leben eines Taugenichts: Novelle | Eichendorff, Joseph, Freiherr von | 34 545 | 34 716 | v14_decomposed |
| Faust: Der Tragödie erster Teil | Goethe, Johann Wolfgang von | 30 702 | 30 676 | v14_decomposed |
