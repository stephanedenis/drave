# Session 33313e24 — Améliorer la police pour aller plus loin

> **Journaux :** [le jour](../../2026-12-03/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `33313e24-442c-46d5-acef-7a5b38ba57cc` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-03 22:33 |
| Durée | 17.7 h |
| Tours | 7 |
| Messages | 151 |
| Appels d'outils | 159 |
| Fichiers touchés | 10 |
| Commandes | 134 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 1 |

## Objectifs déclarés

- **create** — Construire et publier le dépôt `ziyin` : une fonte chinoise auto-annotée pour apprendre la prononciation — caractères simplifiés, pinyin sous chaque caractère avec ton en chiffre (1–5) et lettre de désambiguïsation des homophones, couverture HSK 1–6 (2 632 caractères), règles `calt` pour les caractè
… [114 caractères tronqués]
- **complete** — Construire et publier le dépôt `ziyin` : une fonte chinoise auto-annotée pour apprendre la prononciation — caractères simplifiés, pinyin sous chaque caractère avec ton en chiffre (1–5) et lettre de désambiguïsation des homophones, couverture HSK 1–6 (2 632 caractères), règles `calt` pour les caractè
… [114 caractères tronqués]

## 1. Ce qui a été demandé

**Tour 1** — que pourrait faire cette font pour aller encore plus loin?

**Tour 2** — maintenant, un 3e repo, pour m'apprendre le mandarin. caractères simplifiés, pin-yin en dessous avec annotation de tons en chiffres et désambiguisation en lettre après le chiffre

**Tour 3** — on en est où?

**Tour 4** — complète toute les tâches

**Tour 5** — continue

**Tour 6** — pour la font superposé, le phonétique doit être en plus petit que les lettres associées

**Tour 7** — pourrait-on mettre de la couleur pour distinguer?. Pour ce qui est des pages de démo et intro, mettre une charte des tons pour qu'on s'y retrouve (je ne me souviens pas de ce que 5 signifie)

## 2. Déroulé, étape par étape

### Tour 1 — que pourrait faire cette font pour aller encore plus loin?

*33 appels d'outils.* Actions notables :

- bash — List repo root and recent commits
- grep
- bash — Check submodule state and locate lig-fr repo
- bash — Read current state header
- bash — Inspect lig-fr repo structure and history
- bash — Inspect lig-en repo
- read
- bash — Inspect font source sizes and table
- bash — Probe font tables and shaping of edge cases
- bash — Read docs and test inventory
- bash — Probe shaping edge cases and kerning of ligature glyphs
- bash — Inspect kerning test and build feature handling
- bash — Check kern coverage, sidebearings, GDEF classes
- bash — Inspect build functions for glyph metrics
- … et 19 autres

**Synthèse produite :**

⏵ Audit Lexique de Lig-FR et pistes pour la suite

Elle a déjà fait le plus dur : elle tient debout, elle est reproductible, elle est testée, et son texte reste intact (les ligatures sont une substitution de rendu, pas une réécriture). Ce qui lui manque n'est plus du dessin : c'est de la **connaissance du français** — et un peu d'**usage réel**.

J'ai façonné les 125 653 formes de Lexique 3.83 avec HarfBuzz et comparé chaque ligature à la prononciation. Premier passage, à confirmer par un alignement lettre-phonème, mais les ordres de grandeur sont nets :

| Classe | Exemple | Sous-titres | Livres |
|---|---|---:|---:|
| `-ent` 3e personne | `parlent`, `étaient` | 0,46 % | 1,15 % |
| muette marquée à tort | `donc`, `fils`, `dix`, `six` | 0,38 % | 0,38 % |
| ambiguïtés | `tous`, `plus`, `os` | 0,15 % | 0,13 % |
| `et` + `t` prononcé | `cet`, `net` | 0,06 % | 0,06 % |
| `monsieur` | — | 0,06 % | 0,03 % |
| `ch` dur | `chrétien`, `technique` | 0,03 % | 0,04 % |
| `um` latin | `album`, `forum` | 0,01 % | 0,02 % |
| `gn` hiatus | `gnome`, `stagner` | 0,00 % | 0,00 % |
| **total dur** | | **~1,1 %** | **~1,8 %** |

À quoi s'ajoutent ~2,5 % d'**étiquettes approximatives** : `en` → /ɛ̃/ (`bien`, 0,48 % à lui seul), `ou` → /w/ (`oui`, 0,35 %), `oi` → /wɛ̃/ (`loin`), `ai` → /a/ + /j/ (`travail`), `et` → /ɛ/ (`jouet`). Au total, **3 à 4 % des tokens** portent une erreur ou une approximation. Le positif : 29,7 % des tokens ont une muette correctement en exposant — la couche `calt` marche la plupart du temps.

Le point méthodologique est plus important que les chiffres : **les tests sont verts parce qu'ils testent la table, pas la langue**. `gaz ` y est attendu en `z.sup`, `jouet ` en `et.liga` (or `jouet` est /ʒwɛ/), `chrétien` est laissé tel quel. Le README liste déjà ces exceptions ; ce qui manque, c'est de les **chiffrer, les prioriser et les corriger**. C'est exactement le geste « contrôle négatif » qui manque au projet.

\## Le levier : un micro-lexique embarqué

Une fonte ne peut pas contenir un dictionnaire, mais elle peut contenir **100 à 500 exceptions de mots entiers** : des règles contextuelles (`sub space s e p t' [breaks] by t.pron;`) et quelques doublons de glyphes (`t.pron`, `s.pron`, `e.exc`). Le build les génère depuis un TSV ; la fonte reste une fonte, sans JS, et le texte copié ne change pas.

La courbe de Pareto est excellente :

| Mots corrigés | Erreurs dures couvertes (sous-titres) | Livres |
|---:|---:|---:|
| 5 | 34 % | 23 % |
| 25 | 52 % | 38 %
… [5454 caractères tronqués]

### Tour 2 — maintenant, un 3e repo, pour m'apprendre le mandarin. caractères simplifiés, pin-yin en dessous avec annotation de tons  … [58 caractères tronqués]

*19 appels d'outils.* Actions notables :

- bash — Check environment, GitHub auth, Chinese fonts
- bash — Check font tooling and Inter asset
- web_search
- bash — Inspect French HSK 1 dataset structure
- bash — Find HSK 1 JSON path and license
- bash — Download and inspect HSK 1 word list
- bash — Download Noto Sans SC variable font
- bash — Probe frequency list and HSK sources
- bash — Inspect HSK 1 entries and character count
- bash — Create ziyin repo and check GitHub name
- bash — Check repo name and Python
- bash — Install Python deps and test pinyin
- bash — Test frequency and tone conversion
- bash — Check pinyin strings without spaces
- … et 5 autres

**Synthèse produite :**

⏵ Bascule sur une fonte auto-annotante : pinyin sous chaque caractère

### Tour 3 — on en est où?

*1 appels d'outils.* Actions notables :

- bash — Check repo state and HSK 1-6 counts

**Synthèse produite :**

⏵ Point d'étape : données HSK prêtes, fonte auto-annotante à construire

On est à la charnière **données → fonte**. Rien n'est encore committé, et je préfère te dire précisément où j'en suis.

**Ce qui est fait**

- Dépôt `ziyin` créé en local, environnement Python prêt.
- Sources HSK 1–6 récupérées : **5 000 mots**, **2 632 caractères simplifiés uniques** (4 296 mots de plusieurs caractères).
- Architecture choisie, conformément à ta précision : une **fonte auto-annotante**, pas une app ruby. Chaque caractère est remplacé par un glyphe composé « caractère + code pinyin sous la ligne de base ». Le texte reste du chinois : il se copie, se cherche, se lit par un lecteur d'écran ; la fonte ne change que le rendu.
- Format du code : `pinyin + ton + lettre`, par exemple `shi4a`. La lettre est l'indice d'homophonie, attribuée par fréquence à l'intérieur du groupe `pinyin + ton` et figée dans un fichier (`data/codes.tsv`) ; au-delà de 26 homophones, `aa`, `ab`.
- Polyphonie : lecture par défaut = la plus fréquente pour chaque caractère ; les mots HSK dont la lecture diffère (银行 *háng*, 长大 *zhǎng*, 音乐 *yuè*, 快乐 *lè*) reçoivent une règle `calt` qui remplace le glyphe par la variante annotée correcte. Hors lexique HSK, la lecture par défaut s'affiche — c'est la limite honnête de l'approche « fonte seule ».
- Couverture : HSK 1–6, soit 2 632 caractères. La fonte sera découpée en bandes avec `unicode-range` pour ne pas charger 3 Mo d'un coup ; un caractère hors couverture tombe sur la fonte système, sans pinyin.

**Ce qui n'est pas encore fait**

- La table des codes figée (`data/codes.tsv`).
- Le générateur de glyphes annotés (caractère + code sous la ligne de base) et les règles `calt` de polyphonie.
- La fonte elle-même (`dist/*.woff2`), les rendus de contrôle et les tests.
- La page de démonstration (lire un texte, coller un texte, tableau/quiz des codes), le README et le commit.

**La prochaine étape concrète**

Un prototype sur une cinquantaine de caractères — dont 是/事/试, 妈/吗, 长 et 银行 — pour valider les métriques : le pinyin tient-il sous le caractère sans élargir la ligne de façon absurde, la ligne de base et l'interlignage sont-ils bons, le code est-il lisible à 24–32 px. Si ce prototype tient, je passe à l'échelle des 2 632 caractères et je mesure la taille réelle de la WOFF2. Ensuite les règles `calt`, la démo et le commit.

**Le point à confirmer**

Je pars sur : la lettre après le chiffre est bien l'**indice d'homophonie** — deux caractères de même pinyin 
… [133 caractères tronqués]

### Tour 4 — complète toute les tâches

*5 appels d'outils.* Actions notables :

- create_goal
- todo_write
- bash — Analyze HSK 1-6 pinyin alignment and polyphony
- bash — Inspect fontTools composite component API
- bash — Check GlyphComponent transform and erhua pinyin

### Tour 5 — continue

*72 appels d'outils.* Actions notables :

- bash — Check Noto font metrics, glyph names and tooling
- write `/home/stephane/Data13TB/stephane/GitHub/ziyin/src/ziyin/syllables.py`
- write `/home/stephane/Data13TB/stephane/GitHub/ziyin/src/ziyin/data.py`
- bash — Rename repo to lig-zh, remove French data
- bash — Recreate venv with tools
- write `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/syllables.py`
- write `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/data.py`
- read
- write `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/syllables.py`
- write `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/data.py`
- write `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/codes.py`
- write `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/lexicon.py`
- write `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/__init__.py`
- write `/home/stephane/Data13TB/stephane/GitHub/lig-zh/tools/build_data.py`
- … et 57 autres

**Synthèse produite :**

⏵ Lig-ZH est en ligne : fonte, démo, tests et Pages

Tout est fait. Le dépôt s'appelle **`lig-zh`** (j'ai abandonné `ziyin`), le contenu est **chinois + anglais**, sans mélange de français — le README le dit explicitement.

- **Dépôt :** <https://github.com/stephanedenis/lig-zh>
- **Démo :** <https://stephanedenis.github.io/lig-zh/>
- **Test navigateur :** <https://stephanedenis.github.io/lig-zh/test.html>

\## Ce qui est livré

**La fonte.** Chaque caractère couvert est remplacé par un glyphe composite : le caractère, puis son code `pinyin + ton + lettre` sous la ligne de base. Le texte reste du chinois : il se copie, se cherche et se lit normalement.

| | |
|---|---:|
| Mots HSK 1–6 | 5 000 |
| Caractères simplifiés | 2 632 |
| Codes de lecture | 2 848 |
| Groupes d'homophones | 1 133 (le plus grand : 19, `shi4`) |
| Règles de polyphonie | 382, sur 368 mots |
| Suffixes d'érhua | 9 |
| Glyphes de la fonte | 5 540 |
| WOFF2 annotée | **0,42 Mo** (TTF 0,99 Mo) |
| WOFF2 simple | 0,37 Mo |

Le code : `shi4a` = 是, `shi4b` = 事, `shi4g` = 试. Les lettres sont attribuées par fréquence dans chaque groupe `pinyin + ton`, puis figées dans `data/codes.tsv` — ajouter un mot ajoute la lettre suivante au lieu de renuméroter les anciennes.

**La polyphonie.** Les 5 000 mots HSK pilotent une fonction `calt` : 学生 → 生 `sheng5a`, 银行 → 行 `hang2a`, 音乐 → 乐 `yue4c`, 便宜 → 便 `pian2a`, 头发 → 头 `tou2a` + 发 `fa5a`, 一会儿 → 儿 `r`. Hors de ces mots, le caractère affiche sa lecture par défaut — la limite honnête d'une fonte seule.

**La démo.** Quatre vues : *Read* (dix leçons, taille réglable, audio), *Table* (5 000 mots et 2 632 caractères, recherche par caractère, code, pinyin ou sens), *Quiz* (caractère → code, code → caractère, sens → mot), *Paste* (collez votre texte, le compteur dit combien de caractères sont couverts). La bascule « Hide the pinyin » utilise la fonte **Lig-ZH Plain** ; `ss01` fait la même chose dans la fonte annotée.

**Les tests.** 61 tests Python passent (`pytest`) : données, codes figés, lexique, façonnage HarfBuzz des mots polyphoniques, `calt`/`ss01`, métriques, rendu FreeType, site. Côté navigateur, le test live est à **4/4** : les deux fontes chargent, le code élargit bien le glyphe (窗 : 68,4 px contre 64,0 px), `ss01` le masque. La vérification Playwright de la démo ne remonte **aucune erreur console**.

**Les licences.** Fonte dérivée de Noto Sans SC, sous **SIL OFL 1.1** ; code **MIT** ; données générées **CC BY-SA 4.0**. Les sources HSK, wordfreq et Noto 
… [1336 caractères tronqués]

### Tour 6 — pour la font superposé, le phonétique doit être en plus petit que les lettres associées

*10 appels d'outils.* Actions notables :

- bash — Inspect Lig-FR Pile build and sounds
- bash — Inspect Lig-FR Superposé variant state
- bash — Inspect Superposé build, tests, README, demo
- bash — Read Superposé docs, tests and demo details
- bash — Make the Superposé phonetic smaller and rebuild
- bash — Run the Lig-FR test suite
- bash — Check version, diff, and Superposé glyph metrics
- bash — Commit, push and wait for Lig-FR Pages
- bash — Inspect Lig-FR test page elements
- bash — Live browser test of the Lig-FR Superposé

**Synthèse produite :**

⏵ Superposé : phonétique 30 %, lettres 46 % — corrigé et en ligne

C'est corrigé dans **Lig-FR Superposé**. Le rapport était inversé : le phonétique était à **64 %** et les lettres à **46 %** — le son dominait l'écriture. Maintenant :

- **phonétique (API) : 30 %** — c'est une annotation, plus petite que les lettres ;
- **lettres du graphème : 46 %** — côte à côte, elles mènent la lecture.

Le phonétique reste au-dessus, les lettres en dessous ; les deux étages ne se touchent pas, la ligne de base reste celle des lettres. Le glyphe `ph` mesure 1 568 unités de haut, `eau` 1 440, `an` 1 558 : le son est plus court et plus haut, les lettres tiennent dessous. L'ascendante reste à 2 200, la descendante à −500, `line-height: 1.5`.

\## Vérifié

- **285 tests** passent, dont le nouveau `test_overlay_sound_is_smaller_than_letters` et les tests des deux étages mis à jour.
- **Test navigateur live** : `Lig-FR Superposé chargée : 27/27 ligatures, 12/12 blocages, 13/13 doublages, 18/18 muettes` — `document.fonts.check` répond oui, les 27 ligatures passent.
- La police live fait **44 Ko** en WOFF2 (cache `?v=12`).

\## Liens

- **Démo Superposé :** <https://stephanedenis.github.io/lig-fr/?fonte=overlay>
- **Tests navigateur :** <https://stephanedenis.github.io/lig-fr/test.html?fonte=overlay>
- **Commit :** `9ccc6ea` — *Lig-FR 0.10.1 — Superposé : le phonétique (30 %) plus petit que les lettres (46 %)*

La description dans `index.html`, la section « Superposé » du README et les limites sont mises à jour (30 % / 46 %) ; le `?v=12` force le rechargement de la fonte. Un 404 de favicon traîne dans la console du site : sans effet sur la police, à corriger séparément si tu veux.

Le `lig-zh` reste tel quel : le pinyin y est déjà à 22 % contre un caractère à 100 %, donc plus petit que le caractère. Ici, c'était bien la fonte **superposée** de Lig-FR qui était en cause.

### Tour 7 — pourrait-on mettre de la couleur pour distinguer?. Pour ce qui est des pages de démo et intro, mettre une charte des ton … [70 caractères tronqués]

*19 appels d'outils.* Actions notables :

- bash — Add tone chart to Lig-ZH pages and rebuild
- bash — Publish the Lig-ZH tone chart
- bash — Inspect fontTools COLR/CPAL API
- bash — Read the overlay glyph builder before patching
- bash — Add COLR/CPAL colour to the Superposé and rebuild
- bash — Patch build only and verify COLR
- bash — Fix COLR test, docs and verify palette
- bash — Inspect failing version and es ligature tests
- bash — Inspect es contextual rule and context duplicates
- bash — Read the contextual feature code
- bash — Add es contextual rule, fix tests, rebuild
- bash — Remove the over-broad es ligature and rerun tests
- bash — Locate remaining es references
- bash — Restore es feature and fix contextual test
- … et 5 autres

**Synthèse produite :**

⏵ Couleur du phonétique et charte des tons : les deux sont en ligne

C'est fait, sur les deux fontes.

\## Lig-FR Superposé : le phonétique en vermillon

La couleur distingue maintenant les deux étages, sans toucher au texte :

- **lettres du graphème** : encre (`#1C1A19`) ;
- **transcription API** : vermillon (`#A63B2B`).

C'est une table **`COLR`/`CPAL`** : les moteurs qui la lisent peignent les deux couches ; les autres retombent sur le glyphe monochrome — la couleur est un bonus, pas une condition de lecture. Le glyphe de base garde la superposition complète, la version couleur a ses deux glyphes séparés (`*.letters`, `*.sound`).

Les tests passent (`28/28` ligatures, `12/12` blocages, `13/13` doublages, `18/18` muettes, `fit` et `COLR` vérifiés). Le `es` contextuel est conservé : il ne se forme que dans les monosyllabes (`les`, `des`, `mes`, `ses`, `ces`, `tes`) après une coupure de mot.

- **Démo :** <https://stephanedenis.github.io/lig-fr/?fonte=overlay>
- **Tests :** <https://stephanedenis.github.io/lig-fr/test.html?fonte=overlay>
- **Commit :** `4d77a26` — *Lig-FR 0.10.2 — Superposé : phonétique au vermillon, lettres à l'encre (COLR/CPAL)*

\## Lig-ZH : la charte des tons sur l'intro et la démo

La charte est maintenant **dans l'intro** (sous le spécimen) et **dans la démo** (`test.html`), avec la réponse à ta question :

| Chiffre | Contour | Exemple |
|---|---|---|
| **1** | haut, plat | 妈 `ma1a` mā |
| **2** | montant | 麻 `ma2a` má |
| **3** | descendant puis remontant | 马 `ma3a` mǎ |
| **4** | descendant | 骂 `ma4a` mà |
| **5** | **neutre** | 吗 `ma5a` ma |

Le **5 = ton neutre** : pas de contour, syllabe légère, non accentuée (的 `de5a`, 了 `le5a`, 吗 `ma5a`). La charte est aussi dans le README, et les chiffres restent colorés dans la table des codes (rouge, ambre, vert, bleu, gris).

- **Démo :** <https://stephanedenis.github.io/lig-zh/>
- **Tests :** <https://stephanedenis.github.io/lig-zh/test.html>
- **Commit :** `5f4e303` — *Site — charte des tons (5 = neutre) sur l'intro et la démo ; 0.1.1*

Les 61 tests Python de `lig-zh` passent, et la page de test navigateur affiche la charte. Il reste un 404 de favicon dans la console des deux sites : sans effet sur les fontes, à corriger séparément si tu veux.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/ziyin/src/ziyin/syllables.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/ziyin/src/ziyin/data.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/syllables.py` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/data.py` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/codes.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/lexicon.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/__init__.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-zh/tools/build_data.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-zh/data/lessons.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-zh/src/ligzh/font.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List repo root and recent commits
- **T1** Check submodule state and locate lig-fr repo
- **T1** Read current state header
- **T1** Inspect lig-fr repo structure and history
- **T1** Inspect lig-en repo
- **T1** Inspect font source sizes and table
- **T1** Probe font tables and shaping of edge cases
- **T1** Read docs and test inventory
- **T1** Probe shaping edge cases and kerning of ligature glyphs
- **T1** Inspect kerning test and build feature handling
- **T1** Check kern coverage, sidebearings, GDEF classes
- **T1** Inspect build functions for glyph metrics
- **T1** Test frequent and tricky French words
- **T1** Read the feature code generation
- **T1** Look for French lexicon and corpora in Drave data
- **T1** Inspect variant/weight plumbing in build
- **T1** Probe silent-letter and ending behavior with trailing space
- **T1** Check kern second-glyph coverage for ligature glyphs
- **T1** Check tests for known exceptions
- **T1** Try downloading Lexique 3.83
- **T1** Check corpus size and pandas
- **T1** Diagnose Lexique download URL
- **T1** Look for Lexique mirror on GitHub
- **T1** List Lexique database directory
- **T1** Download Lexique 3.83 TSV
- **T1** Inspect Lexique rows for key words
- **T1** Load Lexique and sanity-check shaping
- **T1** Run lexicon audit of ligature errors
- **T1** Refined audit with categories and Pareto
- **T2** Check environment, GitHub auth, Chinese fonts
- **T2** Check font tooling and Inter asset
- **T2** Inspect French HSK 1 dataset structure
- **T2** Find HSK 1 JSON path and license
- **T2** Download and inspect HSK 1 word list
- **T2** Download Noto Sans SC variable font
- **T2** Probe frequency list and HSK sources
- **T2** Inspect HSK 1 entries and character count
- **T2** Create ziyin repo and check GitHub name
- **T2** Check repo name and Python
- **T2** Install Python deps and test pinyin
- … et 94 autres

## 4. Mesures et résultats marquants

- **T1** `b91813adc A5.4 — les 4 cartes deviennent programmables et le 40G arrive sur Hauru : priorités (bus matériel, M1, S4, noyaux V14), limites (licence Quartus, QSFP+ sans exemple, DDR3 9,7 Go/s) ; stratég`
- **T1** `da8f9b66b Phase D — le RAG à gold de contenu : retrieval 100 % (fusion), réponses 84 %, citation 84 %, fidélité 96 %, 2/2 refus ; le maillon faible est le passage (preuve exacte 22/25)`
- **T1** `53d58ec30 A6.2 — le flux mesuré : 16,6 Mo d'activations par passe (3,12 % du fichier) et 502,7 Mio de chargement ; le joint experts du 30B est 210,6 Go/passe en RAM (12× les poids) — la correction d'A`
- **T1** `f70a8966d journal 01/12 — Phase D (fusion 100 %/86 %) et la relève ; index du journal et script Windows de la session fermée`
- **T1** `**Mis à jour : 2026-12-01, 16 h 30 HNE (N6.7 : table **gelée** (sha256 `737a72d6…`) et pont sur **7 textes OCR** — **0,511** contre 0,150, **p 0,0005** ; Phase D : RAG 60 % ; FR/DE négatif ; portes 94`
- **T1** `- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) ; non-FFN quantifié **3,61 Mo** ; sortie *`
- **T1** `**A6.2 — le flux (01/12).** Sur le 0,53 Go, une passe de 128 jetons **écrit 16,6 Mo**`
- **T1** `chemin), **3 répétitions** à 0 °C, le 3 B : **retrieval@3 70 %**, **réponse@1 60 %**, **citation@1`
- **T1** `58 %**, **fidélité@1 98 %** (le contrôle de citation attrape les noms/chiffres absents), Sur **25 questions de contenu** (gold dans le texte) : **retrieval 100 %** (fusion), **réponses 84 %**, **fidél`
- **T1** `**Le modèle local 3–7 B.** **Qwen2.5-3B-Instruct** : **23/24** et **10/10** au dur, **126 tok/s** ;`
- **T1** `**7B** : mêmes scores, 71 tok/s ; **0,5 B** : **17/24** (hallucinations) ; 1,5 B distill 10/24.`
- **T1** `0,95** sur 20 requêtes étiquetées, **0,3 ms** par requête ;`
- **T1** `# réduites à 62 % et écartées. Les piles de deux lettres suivent la ligne du`
- **T1** `chrétien     lig= 7359 brut= 7882 delta=  -6.6% ch.liga en.liga`
- **T1** `chœur        lig= 5887 brut= 6410 delta=  -8.2% ch.liga oeu.liga`
- **T1** `technique    lig= 8911 brut= 9590 delta=  -7.1% ch.liga qu.liga`
- **T1** `PHARE        lig= 6792 brut= 6792 delta=   0.0%`
- **T1** `BEAU         lig= 5468 brut= 5468 delta=   0.0%`
- **T1** `les amis     lig= 7407 brut= 7868 delta=  -5.9% s.sup`
- **T1** `comte        lig= 6036 brut= 6036 delta=   0.0%`
- **T1** `bonheur      lig= 7417 brut= 8079 delta=  -8.2% on.liga eu.liga`
- **T1** `enivrer      lig= 6753 brut= 6753 delta=   0.0%`
- **T1** `stagner      lig= 6849 brut= 7342 delta=  -6.7% gn.liga`
- **T1** `net          lig= 3074 brut= 3074 delta=   0.0%`
- **T1** `sept         lig= 4199 brut= 4199 delta=   0.0%`
- **T1** `fils         lig= 2831 brut= 2831 delta=   0.0%`
- **T1** `sens         lig= 4286 brut= 4566 delta=  -6.1% en.liga`
- **T1** `beau         lig= 4106 brut= 4829 delta= -15.0% eau.liga`
- **T1** `beauté       lig= 5950 brut= 6673 delta= -10.8% eau.liga`
- **T1** `parlent          -4.1% en.liga`
- **T1** `chantent        -11.8% ch.liga an.liga en.liga`
- **T1** `aiment          -11.9% ai.liga en.liga`
- **T1** `viennent        -17.9% n.gem en.liga`
- **T1** `prennent        -17.2% n.gem en.liga`
- **T1** `paient          -13.3% ai.liga en.liga`
- **T1** `monsieur         -7.4% on.liga eu.liga`
- **T1** `solennel        -14.9% n.gem`
- **T1** `paquet           -6.5% qu.liga`
- **T1** `filet             0.0%`
- **T1** `jouet            -8.0% ou.liga`
- **T1** `et                0.0%`
- **T1** `net               0.0%`
- **T1** `sept              0.0%`
- **T1** `femme           -26.9% m.gem`
- **T1** `examen           -3.7% en.liga`
- **T1** `pollen          -13.2% l.gem en.liga`
- **T1** `hiver             0.0%`
- **T1** `les héros        -5.2% s.sup`
- **T1** `les hommes      -19.4% s.sup m.gem`
- **T1** `un homme        -22.4% un.liga m.gem`
- **T1** `grand homme     -21.0% an.liga d.sup m.gem`
- **T1** `vous avez        -8.3% ou.liga s.sup`
- **T1** `ils ont         -14.6% s.sup on.liga`
- **T1** `dix ans         -14.1% x.sup an.liga`
- **T1** `beaux           -12.2% eau.liga`
- **T1** `beaux arts      -11.8% eau.liga x.sup`
- **T1** `sens             -6.1% en.liga`
- **T1** `temps            -4.4% em.liga`
- **T1** `printemps        -8.0% in.liga em.liga`
- **T1** `pays              0.0%`
- **T1** `payer             0.0%`
- **T1** `royal             0.0%`
- **T1** `loin            -10.1% oi.liga`
- **T1** `point            -7.2% oi.liga`
- **T1** `bien             -6.7% en.liga`
- **T1** `rien             -7.6% en.liga`
- **T1** `client           -5.3% en.liga`
- **T1** `huit              0.0%`
- **T1** `nuit              0.0%`
- **T1** `soleil           -5.6% ei.liga`
- **T1** `travail          -8.3% ai.liga`
- **T1** `fauteuil        -10.1% au.liga eu.liga`
- **T1** `grenouille       -9.2% ou.liga l.gem`
- **T1** `fille           -14.4% l.gem`
- **T1** `ville           -12.9% l.gem`
- **T1** `'parlent '         -7.5% en.liga t.sup`
- **T1** `'chantent '       -14.1% ch.liga an.liga en.liga t.sup`
- **T1** `'aiment '         -14.8% ai.liga en.liga t.sup`
- **T1** `'viennent '       -19.8% n.gem en.liga t.sup`
- **T1** `'prennent '       -19.1% n.gem en.liga t.sup`
- **T1** `'paient '         -16.3% ai.liga en.liga t.sup`
- **T1** `'monsieur '        -6.9% on.liga eu.liga`
- **T1** `'et '             -12.7% et.liga`
- **T1** `'net '             -8.5% et.liga`
- **T1** `'sept '            -5.8% t.sup`
- **T1** `'fils '           -13.5% s.sup`
- **T1** `'sens '           -14.4% en.liga s.sup`
- **T1** `'os '             -16.0% s.sup`
- **T1** `'bus '            -11.2% s.sup`
- **T1** `'gaz '            -11.8% z.sup`
- **T1** `'donc '           -16.2% on.liga c.sup`
- **T1** `'cap '            -12.9% p.sup`
- **T1** `'index '          -16.0% in.liga x.sup`
- **T1** `'mars '            -8.6% s.sup`
- **T1** `'ours '           -17.3% ou.liga s.sup`
- **T1** `'but '             -7.4% t.sup`
- **T1** `'sud '            -13.1% d.sup`
- **T1** `'temps '          -19.2% em.liga p.sup s.sup`
- **T1** `'enfants '        -18.7% en.liga an.liga t.sup s.sup`
- **T1** `'grands '         -20.5% an.liga d.sup s.sup`
- **T1** `'poids '          -22.9% oi.liga d.sup s.sup`
- **T1** `'longtemps '      -15.3% on.liga em.liga p.sup s.sup`
- **T1** `'aspect '          -3.9% t.sup`
- **T1** `'respect '         -3.5% t.sup`
- **T1** `'exact '           -4.7% t.sup`
- **T1** `'estomac '          0.0%`
- **T1** `'tabac '            0.0%`
- **T1** `'gentil '          -4.7% en.liga`
- **T1** `'outil '           -8.2% ou.liga`
- **T1** `'fusil '            0.0%`
- **T1** `'fruit '           -6.2% t.sup`
- **T1** `'bruit '           -5.5% t.sup`
- **T1** `lettre muette marquée mais prononcée               6,172   0.68%`
- **T1** `ent muet (verbe 3p)                                4,181   0.46%`
- **T1** `monsieur                                             583   0.06%`
- **T1** `et + t prononcé                                      558   0.06%`
- **T1** `ch dur /k/                                           286   0.03%`
- **T1** `um latin /ɔm/                                        111   0.01%`
- **T1** `gn hiatus /gn/                                        16   0.00%`
- **T1** `UNION dur                                         11,908   1.31%`
- … (tronqué)

## 5. Erreurs rencontrées

7 sorties en erreur ou divergentes. Les premières :

- **T1** : jeu 03 déc 2026 22:33:40 EST --- gitmodules [submodule "tools/docwatch"] 	path = tools/docwatch 	url = https://github.com/stephanedenis/docwatch.git [submodule "tools/structures"] 	path = tools/struct
- **T1** : tables: ['GDEF', 'GPOS', 'GSUB', 'GlyphOrder', 'OS/2', 'STAT', 'cmap', 'gasp', 'glyf', 'head', 'hhea', 'hmtx', 'loca', 'maxp', 'name', 'post', 'prep'] glyphes: 1010 GSUB features: ['calt', 'ccmp', 'cl
- **T2** : pypinyin 0.55.0 wordfreq ok 你好 [['ni3'], ['hao3']] 谢谢 [['xie4'], ['xie4']] 银行 [['yin2'], ['hang2']] 行走 [['xing2'], ['zou3']] 音乐 [['yin1'], ['yue4']] 快乐 [['kuai4'], ['le4']] 重要 [['zhong4'], ['yao4']] 重
- **T5** : node:internal/modules/package_json_reader:343   throw new ERR_MODULE_NOT_FOUND(packageName, fileURLToPath(base), null);         ^  Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'playwright' import
- **T7** : 70:VERSION = "0.911" dist/LigFRPile-Regular.woff2 (44 Kio) Lig-FR Pile : 1013 glyphes, 28 ligatures dist/LigFRSuperpose-Regular.ttf  (130 Kio) dist/LigFRSuperpose-Regular.woff2 (45 Kio) Lig-FR Superpo
- **T7** : build patched 70:VERSION = "0.912" dist/LigFRSuperpose-Regular.ttf  (141 Kio) dist/LigFRSuperpose-Regular.woff2 (46 Kio) Lig-FR Superposé : 1069 glyphes, 28 ligatures demo/ligatures.js tables True Tru
- **T7** : docs/tests patched FAILED tests/test_font.py::test_version - assert 0.9120025634765625 == 0.91 ±... FAILED tests/test_font.py::test_every_ligature_is_one_glyph_in_the_pile[es] FAILED tests/test_font.p

