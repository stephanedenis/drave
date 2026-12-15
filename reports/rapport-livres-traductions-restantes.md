# Traductions restantes de D — 3 œuvres allemandes retrouvées, Dracula FR bloqué

> **Statut** : ✅ **3/4 trouvées et vérifiées** (La Métamorphose DE, Orgueil et Préjugés DE,
> Frankenstein DE) ; ⛔ **1/4 bloquée** (Dracula FR, aucune source autorisée disponible).
> **Date** : 2026-12-15 · **Ligne de roadmap** : **D** (les livres parallèles).
> **Dispositif** : `work/livres_paralleles/collecter_traductions_restantes.py` ;
> candidats dans `work/livres_paralleles/candidats/` ; cache HTML dans
> `work/livres_paralleles/cache_pgde/` ; mesures dans
> [`livres-traductions-restantes.json`](livres-traductions-restantes.json).
> **Interdits respectés** : `data/` non modifié, aucun commit, aucun fichier de pilotage
> (`en-cours`, `roadmap`, `AGENTS.md`, `journal/`) touché. Les originaux EN sont lus en
> lecture seule dans `../Panini/data/gutenberg_multilingual_verified/` (le dossier
> `gutenberg_multilingual_verified` n'existe pas sous `Qtrinet/data/` dans ce workspace).

## 1. Résultat

| œuvre | statut | source | édition | octets | caractères | mots | ratio mots / EN | ratio car. / EN | sha256 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| **La Métamorphose DE** | trouvée / vérifiée | Projekt Gutenberg-DE, 2 pages | Kafka, *Die Verwandlung*, 1915 | 123 737 | 121 089 | 19 158 | **0,7583** (hors plage, expliqué) | 0,8749 | `739c057cef351170a0fb8fdefc06c7e15f3c847545608af856c6dacadf389f7b` |
| **Orgueil et Préjugés DE** | trouvée / vérifiée | Projekt Gutenberg-DE, 62 pages | Louise Marezoll, 1830, 3 vol. | 662 639 | 647 891 | 98 951 | **0,7752** (hors plage, expliqué) | 0,8889 | `91694e206cbe9a654b3ce5c04237fc8b0c86f62633da19f65b231b0729a57251` |
| **Frankenstein DE** | trouvée / vérifiée | Projekt Gutenberg-DE, 30 pages | Heinz Widtmann, 1908 | 425 659 | 418 061 | 66 481 | **0,8845** (dans plage) | 0,9967 | `b3810026bea7b55acd31a5c780d6a7b5b33380bfca859899283787c0c4cb702d` |
| **Dracula FR** | **bloquée** | aucune source autorisée | — | — | — | — | — | — | — (original EN : 870 683 o, 161 624 mots, `8cf05c0f0ac5b282d84f2fb36dbccd744bdb5bce7b5612438a63b43cbe27b472`) |

**Lecture.** Les trois textes allemands sont dans la langue attendue (`de`), UTF-8 strict,
sans NUL, sans U+FFFD, sans mojibake ni caractère de contrôle. Le ratio **en mots** sort de
0,85–1,15 pour Kafka et Austen ; il est expliqué par l'édition et par la longueur moyenne
des mots allemands, et le **ratio en caractères** (CRLF→LF) reste dans la plage pour les trois
(0,8749 ; 0,8889 ; 0,9967). Le contrôle indépendant de **Die Verwandlung** contre Gutenberg
PG 22367 confirme la complétude (voir § 3.1).

## 2. Identité, langue et contrôles des candidats

| œuvre (fichier candidat) | premières lignes (titre / auteur) | langue détectée (scores en / fr / de / es) | UTF-8 strict | BOM | NUL | U+FFFD | mojibake | ctrl |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `metamorphosis_de.txt` | `Die Verwandlung` · `Franz Kafka` · `Die Verwandlung` · `Zuerst erschienen:` · `1915` | **de** (0,0153 / 0,0055 / **0,2064** / 0,0130) | oui | non | 0 | 0 | 0 | 0 |
| `pride_prejudice_de.txt` | `Stolz und Vorurtheil` · `Jane Austen` · `Stolz und Vorurtheil` · `Ein Roman` · `frei nach dem Englischen` | **de** (0,0164 / 0,0060 / **0,1738** / 0,0096) | oui | non | 0 | 0 | 0 | 0 |
| `frankenstein_de.txt` | `Frankenstein oder Der moderne Prometheus` · `Mary Shelley` · `Frankenstein` · `oder` · `Der moderne Prometheus` · `Deutsch von Heinz Widtmann` | **de** (0,0163 / 0,0094 / **0,1845** / 0,0123) | oui | non | 0 | 0 | 0 | 0 |
| `dracula_fr` (aucun candidat) | attendu : `Dracula` / `Bram Stoker` | — | — | — | — | — | — | — |

- **Titre et auteur** : présents dans les 5 000 premiers caractères pour les trois candidats
  (`titre_present_debut = true`, `auteur_present_debut = true`). Les signatures de contenu
  sont trouvées : Kafka `Gregor Samsa`, `Ungeziefer`, `Grete`, `Samsa` ; Austen `Bennet`,
  `Darcy`, `Bingley`, `Elisabeth` ; Shelley `Walton`, `Frankenstein`, `Clerval`, `Justine`,
  `Prometheus`.
- **Méthode** : mots = regex `[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*` ;
  langue = part des mots-outils en/fr/de/es sur `texte[2000:2 000 000]` ; UTF-8 = décodage
  strict des octets écrits ; sha256 = sur les octets écrits, sans normalisation ;
  ratio mots = mots traduction / mots original EN ; ratio caractères = après normalisation
  CRLF→LF (les sources n'ont pas les mêmes fins de ligne).

## 3. Détail par œuvre

### 3.1 La Métamorphose — DE (trouvée, vérifiée)

- **Source précise** : Projekt Gutenberg-DE, `https://projekt-gutenberg.org/authors/franz-kafka/books/die-verwandlung/`
  (pages `chapter/1` = page de titre, `chapter/2` = texte complet ; 117 paragraphes,
  120 900 caractères bruts dans le bloc chapitre). Édition : Franz Kafka, *Die Verwandlung*,
  1915 (« Zuerst erschienen: 1915 » sur la page de titre).
- **Fichier** : `work/livres_paralleles/candidats/metamorphosis_de.txt` —
  **123 737 octets**, **121 089 caractères**, **19 158 mots**.
- **Original EN de référence** : `Panini/data/gutenberg_multilingual_verified/metamorphosis/metamorphosis_en.txt`
  (142 017 o, 25 266 mots, sha256 `0cb5b982c99bf866cb61e10089acf1525b406f943f5b019a4a5e9832065aae77`).
- **Ratio** : 19 158 / 25 266 = **0,7583** (hors plage en mots), mais **0,8749 en caractères**
  (dans 0,85–1,15). Explication : l'original allemand de 1915 est confronté à une traduction
  anglaise plus verbale, et les mots allemands sont plus longs (même volume de caractères).
- **Contrôle secondaire de complétude** : téléchargement de **Gutenberg.org PG 22367**
  (`https://www.gutenberg.org/cache/epub/22367/pg22367.txt`, 145 983 o, sha256
  `359d3f5983c812393f4bd7ee49a350ffffc7d476015e58d6b84b6c848dd2b0e9`), utilisé
  **uniquement comme contrôle** (la source du candidat reste Projekt Gutenberg-DE). Corps
  PG 22367 : **19 235 mots** contre 19 158 au candidat (écart 0,4 %) ; contenance des
  10-grammes du candidat dans PG 22367 = **0,9597** ; Jaccard = 0,9190. **Verdict :
  complétude confirmée.**
- **Extraction** : 2/2 chapitres égaux au mode lecture ; 0 artefact HTML/navigation ;
  0 NUL, 0 U+FFFD, 0 mojibake.

### 3.2 Orgueil et Préjugés — DE (trouvée, vérifiée)

- **Source précise** : Projekt Gutenberg-DE,
  `https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/` ;
  62 pages = page de titre + **61 chapitres** (les 61 chapitres de *Pride and Prejudice*,
  répartis en 3 volumes : 23 + 19 + 19). Page de titre : *Stolz und Vorurtheil. Ein Roman
  frei nach dem Englischen von Louise Marezoll*, Leipzig, C. H. F. Hartmann, 1830, 3 Bde.,
  190, 178 & 227 S. ; « Die Errata (Bd. 3, S. 227) sind im Text eingearbeitet. »
- **Fichier** : `work/livres_paralleles/candidats/pride_prejudice_de.txt` —
  **662 639 octets**, **647 891 caractères**, **98 951 mots**.
- **Original EN de référence** : `Panini/data/gutenberg_multilingual_verified/pride_prejudice/pride_prejudice_en.txt`
  (752 583 o, 127 649 mots, sha256 `fca78c786a72407f88426e771b9a984f59a73314fd1b31acc39da5412532a96b`).
- **Ratio** : 98 951 / 127 649 = **0,7752** (hors plage en mots), **0,8889 en caractères**
  (dans 0,85–1,15). Explication : traduction **libre de 1830** (« frei nach dem Englischen »),
  en 3 volumes, avec 61 chapitres présents et une fin de roman complète ; l'écart en mots
  vient de l'adaptation libre et de la longueur moyenne des mots allemands.
- **Extraction** : 62/62 chapitres égaux au mode lecture ; 0 artefact HTML/navigation ;
  0 NUL, 0 U+FFFD, 0 mojibake.

### 3.3 Frankenstein — DE (trouvée, vérifiée)

- **Source précise** : Projekt Gutenberg-DE,
  `https://projekt-gutenberg.org/authors/mary-shelley/books/frankenstein-oder-der-moderne-prometheus/` ;
  30 pages = page de titre + **Einführung** (introduction de 1831) + **4 Briefe** +
  **24 Kapitel**. Page de titre : *Frankenstein oder Der moderne Prometheus*, Deutsch von
  Heinz Widtmann, 1908 (« Diese Übersetzung erschien zuerst 1908 »).
- **Fichier** : `work/livres_paralleles/candidats/frankenstein_de.txt` —
  **425 659 octets**, **418 061 caractères**, **66 481 mots**.
- **Original EN de référence** : `Panini/data/gutenberg_multilingual_verified/frankenstein/frankenstein_en.txt`
  (421 633 o, 75 158 mots, sha256 `06c37d2c52d208d3d81eb12c3b10b5edbd7728b73554325ddceadbe2fb427e77`).
- **Ratio** : 66 481 / 75 158 = **0,8845** (dans 0,85–1,15) ; **0,9967 en caractères**.
  L'*Einführung* de 1831, absente de l'original EN PG 84, s'ajoute au texte allemand sans
  faire sortir le ratio de la plage.
- **Extraction** : 30/30 chapitres égaux au mode lecture ; 0 artefact HTML/navigation ;
  0 NUL, 0 U+FFFD, 0 mojibake.

### 3.4 Dracula — FR (bloquée)

- **Attendu** : *Dracula*, Bram Stoker, français. Original EN de référence :
  `Panini/data/gutenberg_multilingual_verified/dracula/dracula_en.txt` (870 683 o,
  161 624 mots, sha256 `8cf05c0f0ac5b282d84f2fb36dbccd744bdb5bce7b5612438a63b43cbe27b472` ;
  premières lignes `DRACULA` / `_by_` / `Bram Stoker`). **Aucun fichier candidat n'est
  écrit** pour ne pas ajouter un faux texte.
- **Sources essayées dans l'ordre** :
  1. **(a) Bases Panini** : `backlog_gutenberg_fr.db` = 11 lignes / 11 titres, aucun Dracula
     (titres : Arsène Lupin, L'Île mystérieuse, Le Fantôme de l'Opéra, Jekyll, Monte-Cristo,
     Sade, Les enchantements de la forêt, Mille et une nuits, Trois mousquetaires, Roméo,
     Voyage au centre de la Terre). `full_texts` = **2 269 fichiers** (1 859 `pg_en`,
     305 `wp_en`, 29 `pg_de`, 7 `wp_de`, 69 `wp_fr` Wikipédia ; 0 autre) ; seules occurrences
     Dracula/Stoker = `pg345_en.txt` (890 348 o) et `pg19797_en.txt` (24 576 o), tous deux
     anglais. Aucun Dracula français.
  2. **(b) fr.wikisource.org** : API `action=query&list=search&srsearch=Dracula` → **0 hit** ;
     `allpages&apprefix=Dracula` → **liste vide** ; page `Dracula` → **missing = true** ;
     la page `Auteur:Bram Stoker` existe mais contient un **lien rouge** :
     `* [[Dracula]] (1897) (trad. E. et L. Paul-Margueritte, 1920), [cat BNF]`. La
     traduction n'est donc pas hébergée.
  3. **(c) Projekt Gutenberg-DE / zeno.org** : catalogue allemand, pas de traduction
     française ; `zeno.org` injoignable (`ConnectTimeout HTTPS`, testé le 2026-12-15).
  4. **(d) gutenberg.org** : HTTP 200 ; 25 résultats Stoker, dont **4 éditions anglaises du
     roman** (#345, #45839, #19797, #6534), *Dracula's Guest* (#10150) et une édition
     hongroise (#69347) ; **aucune édition française**.
- **Raison du blocage** : aucune traduction française exploitable dans les sources autorisées.
  La traduction de 1920 (E. et L. Paul-Margueritte) est un lien rouge sur Wikisource et
  n'apparaît pas sur Gutenberg.org. À traiter par le propriétaire avec une autre source
  libre de droits / autorisée.

## 4. Contrôles négatifs

### 4.1 Les fichiers faux actuels échouent la détection de langue

| fichier faux actuel | langue attendue | langue détectée (scores en / fr / de / es) | échec langue | identité | verdict |
|---|---:|---|---:|---|---|
| `Panini/data/gutenberg_multilingual_verified/dracula/dracula_fr.txt` | fr | **en** (0,2764 / 0,0007 / 0,0003 / 0,0007) | **oui** | autre œuvre (titre/auteur absents, 0 signature retenue) | faux : mauvaise langue + autre œuvre |
| `Panini/data/gutenberg_multilingual_verified/metamorphosis/metamorphosis_de.txt` | de | **en** (0,2932 / 0,0001 / 0,0000 / 0,0003) | **oui** | autre œuvre (0 signature) | faux : mauvaise langue + autre œuvre |
| `Panini/data/gutenberg_multilingual_verified/pride_prejudice/pride_prejudice_de.txt` | de | **en** (0,3035 / 0,0004 / 0,0000 / 0,0004) | **oui** | même œuvre, mauvaise langue (4 signatures : Bennet, Darcy, Bingley, Elizabeth) | faux : mauvaise langue |
| `Panini/data/gutenberg_multilingual_corpus/frankenstein/frankenstein_de.txt` | de | **en** (0,2960 / 0,0000 / 0,0000 / 0,0000) | **oui** | autre œuvre (0 signature) | faux : mauvaise langue + autre œuvre |

**Lecture.** Les 4/4 fichiers faux échouent la détection de langue attendue (tous détectés
`en`, score `en` 0,276–0,304 contre score `de` ou `fr` ≤ 0,0007). Le seul qui porte la bonne
œuvre est `pride_prejudice_de.txt` (anglais de *Pride and Prejudice*), ce que la détection
d'identité confirme ; il échoue quand même la langue.

### 4.2 Une œuvre différente est détectée par titre/contenance

La détection d'identité exige le titre ou l'auteur attendu en tête, **ou** au moins 2
signatures caractéristiques comme mots entiers ; un homonyme isolé ne suffit pas.

| texte testé | œuvre attendue simulée | titre/auteur en tête | signatures trouvées | verdict | échec attendu |
|---|---|---|---:|---|---:|
| `candidats/pride_prejudice_de.txt` | *Die Verwandlung* | non / non | 0 | **autre œuvre** | oui |
| `candidats/metamorphosis_de.txt` | *Frankenstein oder Der moderne Prometheus* | non / non | 0 | **autre œuvre** | oui |
| `candidats/frankenstein_de.txt` | *Stolz und Vorurtheil* | non / non | 1 (`Elisabeth`, homonyme isolé) | **autre œuvre** | oui |

**Contrôle.** Le test croisé Frankenstein→Austen contient un seul homonyme (`Elisabeth`),
mais la règle stricte exige titre/auteur ou ≥2 signatures : il est bien classé **autre
œuvre**. Les 3/3 contrôles croisés échouent donc l'identité simulée comme attendu.

### 4.3 Contrôles d'extraction (cache PG-DE)

- **94 chapitres** cachés et vérifiés (2 Kafka + 62 Austen + 30 Shelley) :
  **94/94** blocs `.book-reader__chapter-text` égaux au texte du mode lecture
  (`reading-mode-body`) ; **0 divergent**.
- **0 artefact** HTML/navigation dans les candidats (`Vorheriges Kapitel`, `Nächstes Kapitel`,
  `Lesemodus`, `Titelseite`, `book-reader`, `<p`, `</`, `&nbsp;`, `{{`, `}}`, `[[`, `]]`).
- **0 NUL**, **0 U+FFFD**, **0 mojibake** (y compris motifs allemands `Ã¼/Ã¶/Ã¤/ÃŸ`),
  **0 caractère de contrôle**, **UTF-8 strict** sur les 3/3 candidats.

## 5. Limites

1. **Dracula FR reste bloqué** : aucune des sources autorisées ne fournit de traduction
   française ; le corpus reste incomplet pour cette œuvre.
2. **Extraction HTML** : les 3 textes DE viennent de pages HTML de Projekt Gutenberg-DE
   (site WordPress récent), pas d'un fichier texte source ; les paragraphes sont reconstitués
   (une ligne vide entre paragraphes), les espaces internes normalisés, et un en-tête de
   2 lignes (titre, auteur) est ajouté. Les notes/séparateurs absents du bloc chapitre
   pourraient manquer.
3. **Pas de seconde source allemande** : zeno.org est injoignable (ConnectTimeout) ; seul
   Kafka a un contrôle secondaire indépendant (PG 22367). Austen et Shelley ne sont
   vérifiés que par structure (chapitres), langue, signatures et ratio.
4. **Contrôle de langue statistique** (mots-outils), pas un jugement humain ; un texte mixte
   pourrait passer.
5. **Le ratio n'est pas la fidélité** : il ne prouve pas l'alignement phrase à phrase ;
   la traduction d'Austen est une adaptation libre de 1830, celle de Kafka est comparée à
   une traduction anglaise plus verbale.
6. **Originaux EN** : lus dans `../Panini/data/gutenberg_multilingual_verified/` (lecture
   seule) ; `Qtrinet/data/gutenberg_multilingual_verified` n'existe pas dans ce workspace.
7. **Word count** : le regex de mots est celui des rapports D précédents ; il inclut les
   en-têtes Gutenberg et les 2 lignes de titre/ auteur ajoutées (effet négligeable).

## 6. Ce qui pourrait être faux

1. **Ratios en mots hors plage** pour Kafka (0,7583) et Austen (0,7752) : expliqués par la
   langue/édition et par des ratios en caractères dans la plage (0,8749 ; 0,8889), mais si
   le seuil 0,85–1,15 est appliqué strictement aux mots, ces deux traductions seraient
   signalées. Le contrôle PG 22367 confirme la complétude de Kafka ; pour Austen, les
   61 chapitres et la fin du roman sont présents, mais une adaptation libre de 1830 reste
   une édition non littérale.
2. **Frankenstein DE** contient l'*Einführung* de 1831 absente de l'original EN PG 84 :
   le ratio 0,8845 passe malgré cet ajout, mais un autre original EN (avec introduction)
   changerait le ratio.
3. **Transcription PG-DE** : une erreur de transcription du site, ou un paragraphe/une note
   hors du bloc `.book-reader__chapter-text`, ne serait pas détecté par les contrôles
   actuels (sauf pour Kafka via PG 22367, contenance 0,9597).
4. **Header synthétique** : les 2 premières lignes (titre, auteur) sont reprises du titre
   de la page PG-DE et ajoutées au candidat ; elles comptent pour quelques mots.
5. **Dracula FR** : aucun candidat ; le faux actuel (`dracula_fr.txt`, *Vocations
   Explained*, anglais) reste en place tant que le propriétaire ne le remplace pas.

**Falsification** : la fiche serait réfutée si un candidat était détecté dans une autre
langue que `de`, si un contrôle négatif ne détectait pas la mauvaise langue/autre œuvre,
si le sha256 ne correspondait pas aux octets écrits, ou si le texte Kafka s'écartait
nettement de PG 22367.

## 7. Ce qu'il reste à intégrer dans `data/` par le propriétaire

Cibles naturelles dans le corpus « vérifié » Panini (remplacer les faux fichiers) ; les
fichiers candidats sont prêts, avec leurs empreintes :

| candidat (Qtrinet) | cible propriétaire | remplace | octets | mots | sha256 |
|---|---|---|---:|---:|---:|---|
| `work/livres_paralleles/candidats/metamorphosis_de.txt` | `Panini/data/gutenberg_multilingual_verified/metamorphosis/metamorphosis_de.txt` | faux *Library Work with Children* (809 302 o) | 123 737 | 19 158 | `739c057cef351170a0fb8fdefc06c7e15f3c847545608af856c6dacadf389f7b` |
| `work/livres_paralleles/candidats/pride_prejudice_de.txt` | `Panini/data/gutenberg_multilingual_verified/pride_prejudice/pride_prejudice_de.txt` | faux anglais PG 42671 (705 378 o) | 662 639 | 98 951 | `91694e206cbe9a654b3ce5c04237fc8b0c86f62633da19f65b231b0729a57251` |
| `work/livres_paralleles/candidats/frankenstein_de.txt` | `Panini/data/gutenberg_multilingual_verified/frankenstein/frankenstein_de.txt` (à créer ; actuellement seul `frankenstein_en.txt` est dans `verified`, le faux est dans `multilingual_corpus`) | faux *Bessie and Her Friends* (340 534 o) | 425 659 | 66 481 | `b3810026bea7b55acd31a5c780d6a7b5b33380bfca859899283787c0c4cb702d` |
| — | `Panini/data/gutenberg_multilingual_verified/dracula/dracula_fr.txt` | faux *Vocations Explained* (87 871 o) | — | — | **en attente** : aucune source FR valide trouvée |

Après copie, le propriétaire devra mettre à jour les métadonnées de source/édition (et non
seulement `download_success`), remplacer les entrées fausses, puis mettre à jour
`reports/rapport-livres-traductions.md` (non modifié ici) et le corpus `data/` cible.

## 8. Commandes et preuves

```bash
python3 work/livres_paralleles/collecter_traductions_restantes.py
sha256sum work/livres_paralleles/candidats/*.txt
python3 -m json.tool reports/livres-traductions-restantes.json >/dev/null
```

- Le script réécrit `reports/livres-traductions-restantes.json` et imprime le résumé des
  3 œuvres + Dracula bloqué + contrôles négatifs ; le cache PG-DE permet un rerun sans
  réseau pour les 94 chapitres (les sondes Wikisource/Gutenberg restent réseau).
- Les sections § 4.1 et § 4.2 sont calculées par le script à partir des fichiers faux
  actuels et des candidats ; les résultats détaillés (scores, signatures, sha256, URLs des
  chapitres) sont dans le JSON.
