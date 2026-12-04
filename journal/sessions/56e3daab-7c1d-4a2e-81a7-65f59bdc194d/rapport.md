# Session 56e3daab — Repo Git pour police web française

> **Journaux :** [le jour](../../2026-12-03/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `56e3daab-7c1d-4a2e-81a7-65f59bdc194d` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-03 08:34 |
| Durée | 13.8 h |
| Tours | 12 |
| Messages | 397 |
| Appels d'outils | 423 |
| Fichiers touchés | 39 |
| Commandes | 326 |
| Sous-agents | 1 |
| Commits | 15 |
| Compactages de contexte | 1 |

## 1. Ce qui a été demandé

**Tour 1** — transforme ce dossier en repo git, avec remote public sur github. C'est un projet de font web avec ligatures spécialisées pour le français avec le principe un symbole, un son. Ainsi les lettres comme ph qui sonnent comme f, les "eau" sui sonne comme o, les an, en, eu, in, .. qui correspondent à un son simple sont liés.

**Tour 2** — fais une page web de test dans le repo (web font)

**Tour 3** — le dédoublement de lettre est à travailler (remplacer le doublage par une diacritique, ou mettre la seconde lettre en exposant?). Pour les lettres collées, pourrait-on coller plus pour superposer les barres verticales et fusionner les vecteurs en quelque-chose de plus propre visuellement?

**Tour 4** — bien, maintenant mettre les lettres muettes en exposant ou indice afin de réduire leur importance. la barre de dédoublement est trop près de la lettre, elle ne devrait pas toucher (serait-il préférable de mettre deux points au lieu d'une ligne?)

**Tour 5** — Les deux points de gémination sont trop petits, presque invisibles. les lettres muettes en exposant ne semblent pas fonctionner.

**Tour 6** — ok, maintenant faisons une 2e fonte où la ligature est remplacée par une superposition verticale des lettres afin de garder une meilleure lisibilité des lettres distinctes pour un apprenant du français. Le bu étant de faciliter la lecture tout en maintenant l'aprentissage des lettres distinctes pour comprendre l'écriture source.

**Tour 7** — les caractères superposés doivent être un peu plus petit et ne pas se toucher en mod pile. Ils pourraient quand c'est possible suivre la ligne du haut des caractères et dépasser par le bas s'il n'y a que 2 lettres. Certaines lettres muettes ne le sont pas : "et" se prononce é, doit donc tre lié, de même pour le ez de "nez" certaines ligatures sont standardisée comme le oe de coeur, on doit s'en in … [7 caractères tronqués]

**Tour 8** — le dernier e est muet dans "année". en a-t-on oublié d'autres?

**Tour 9** — après-ça, fait un repo voisin "lig-en" pour l'anglais. Dans les deux langues, tu peux ajouter une variante avec graphie historique, comme le thorn pour les "th" anglais et tous symboles qui se sont transformés au contact de la typographie limitée.

**Tour 10** — Excellent! il reste des détails à travailler pour mieux distinguer les lettres ligaturées. e.g. chat le ch lié ressemble à un d. il faut ouvrir les lettres avec un léger espace (ici dan le haut) pour éviter les ambiguités.

**Tour 11** — bon! Maintenant, juste un petit commentairs dans les readme et sites publiques pour dire que certains trouveront ça hérétique, d'autres pratiques. Prenenz le temps d'apprivoisez ce que peut vous apporter cette font gratuite et libre. Si vous ne l'aimez pas, n'hésitez pas à y proposer des variantes avec vos améliorations.

**Tour 12** — est-ce qu'on peut passer facilement du français à l'anglais et vice-versa?

## 2. Déroulé, étape par étape

### Tour 1 — transforme ce dossier en repo git, avec remote public sur github. C'est un projet de font web avec ligatures spécialisée … [200 caractères tronqués]

*126 appels d'outils.* Actions notables :

- bash — List current directory contents
- bash — Check git status and GitHub CLI auth
- bash — Inspect git repo state and remotes
- bash — Inspect lig-fr, gitignore, sizes
- bash — Read README and pyproject headers
- bash — List sibling GitHub projects
- bash — Look for font-related project folders
- bash — Search for font source files
- bash — Check font tooling and system fonts
- bash — Check network and GitHub API access
- ask_user_question
- bash — Check target folder, repo name, rendering libs
- bash — Download Inter variable and check coverage
- bash — Check Raqm shaping in Pillow
- … et 108 autres

**Synthèse produite :**

⏵ Dépôt public, démo et release en ligne : récapitulatif

\## Le dépôt

- **Code + police + démo** : <https://github.com/stephanedenis/lig-fr> (public, branche `main`)
- **Démo interactive** : <https://stephanedenis.github.io/lig-fr/>
- **Release v0.1.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.1.0>
- **CI** : verte (construction + 96 tests de façonnage HarfBuzz)

Le projet est dans le dossier frère `GitHub/lig-fr`, comme choisi — le dépôt Drave de `Qtrinet` n'a pas été touché.

\## Ce qui a été construit

**Lig-FR**, une police web dérivée d'Inter (SIL OFL 1.1), avec 25 ligatures graphiques françaises : `ph`, `ch`, `gn`, `qu`, `eau`, `au`, `ai`, `ei`, `eu`, `œu`, `ou`, `oi`, `an`, `am`, `en`, `em`, `in`, `im`, `ain`, `ein`, `aim`, `on`, `om`, `un`, `um`.

- `dist/LigFR-Regular.woff2` — 40 Kio, `dist/LigFR-Regular.ttf` — 111 Kio.
- Chaque ligature est un glyphe composite : les lettres sont soudées par recouvrement (45 unités pour deux lettres, 40 pour trois).
- **Contexte nasal** : `anne`, `animal`, `banane`, `bonne`, `une`, `vinyle`, `femme`, `automne` ne se lient pas ; `grand`, `enfant`, `champ`, `temps`, `pain`, `plein`, `brun` se lient. La liaison est gérée aussi : `bon jour` se lie, `bon ami` non.
- Le crénage et les accents d'Inter sont conservés (GPOS/GDEF).
- Construction **reproductible** : un clone propre reconstruit exactement les mêmes empreintes SHA-256.
- README (principe, table, usage CSS, limites), `docs/phonologie.md`, démo modifiable, tests, CI et release.

\## Points à connaître

- C'est une **ligature graphique**, pas une transcription phonétique : les lettres restent des lettres, le texte sous-jacent est inchangé (copie, lecteurs d'écran, indexation).
- La soudure **ferme parfois une aperture** (`en`, `em`, `eu`, `œu`, `ch`) : c'est assumé et documenté ; `chat` peut se lire comme un `o` rapide.
- Les exceptions grecques (`chrétien`, `chœur`, `technique`), les majuscules et quelques cas morphologiques (`comte`, `bonheur`) ne sont pas traités en v0.1.
- Les ligatures se désactivent en CSS avec `font-feature-settings: "liga" 0`.

\## Reconstruire

```bash
cd /home/stephane/Data13TB/stephane/GitHub/lig-fr
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python tools/build.py   # dist/ + demo/ligatures.js
.venv/bin/python -m pytest
```

Les réglages de dessin (recouvrements, séquences) sont dans `src/ligfr/table.py` ; le moteur de composition et les règles contextuelles dans `src/ligfr/build.py`.

### Tour 2 — fais une page web de test dans le repo (web font)

*16 appels d'outils.* Actions notables :

- write `/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html`
- write `/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/test.css`
- write `/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/test.js`
- bash — Wire test page, update README/tests
- bash — Check for headless browser
- bash — Run test page in headless Chrome
- bash — Extract failing test rows
- bash — List smallest positive deltas
- bash — Adjust threshold and rerun headless test
- bash — Update README, run tests, commit test page
- bash — Push and wait for Pages rebuild
- bash — Run deployed test page in headless Chrome
- bash — Inspect Pages build history
- bash — Wait for Pages deployment to finish
- … et 2 autres

**Synthèse produite :**

⏵ Page de test déployée et validée : récapitulatif

\## La page

**<https://stephanedenis.github.io/lig-fr/test.html>**

Ajoutée au dépôt (`test.html`, `demo/test.css`, `demo/test.js`), liée depuis la démo et le README.

\## Ce qu'elle vérifie

La page teste la police **à l'exécution**, sans outil externe :

1. chargement réel : `document.fonts.load()` puis `document.fonts.check()` ;
2. pour chaque mot, mesure de la largeur avec `font-feature-settings: "liga" 1` et `"liga" 0` dans un élément hors écran ;
3. une ligature doit faire perdre **au moins 3 %** de largeur ; un blocage doit la laisser stable à **2 % près**.

Trois tableaux :

- **25 ligatures** — graphème, mot, son API, largeurs mesurées, écart, état ;
- **12 blocages** — `anne`, `année`, `animal`, `banane`, `bonne`, `pomme`, `une`, `vinyle`, `femme`, `ami`, `bon ami`, `PHARE` ;
- **comparateur libre** — on tape un texte, les deux rendus s'affichent côte à côte avec l'écart mesuré.

Plus un score, un bouton **« Copier le rapport »** et les détails techniques (famille effectivement appliquée, navigateur).

\## Validation

Chrome headless sur l'URL publique :

```
Police chargée : 25/25 ligatures, 12/12 blocages.
```

Le seuil est à 3 % et non 5 % parce que `em`/`om` ne font gagner que ~4,8 % sur un mot complet (`temps`, `ombre`) : la ligature est bien active, mais le `m` dilue le gain.

CI verte sur le commit `a0bcc7c`, Pages reconstruit, arbre de travail propre.

### Tour 3 — le dédoublement de lettre est à travailler (remplacer le doublage par une diacritique, ou mettre la seconde lettre en ex … [169 caractères tronqués]

*63 appels d'outils.* Actions notables :

- bash — Install skia-pathops and inspect API
- bash — Explore pathops and fontTools pens
- bash — Test pathops roundtrip and union
- bash — Test union and simplify
- bash — Test pathops with correct transform signature
- bash — Test union with composite glyphs
- bash — Inspect recording pen output format
- bash — Detect stems per glyph
- bash — Build fusion prototype with stem offsets and union
- bash — Fix recalcBounds and rerun fusion prototype
- bash — Remove stem overlap constraint and rebuild
- bash — ASCII preview of fused ligatures
- bash — Run counter/component QA on fusion prototype
- bash — Localize counters in fused ligatures
- … et 47 autres

**Synthèse produite :**

⏵ Les deux chantiers sont livrés en 0.2 : je récapitule les choix et les liens

\## 1. Le doublage

J'ai retenu **la diacritique** plutôt que l'exposant, parce qu'elle va dans le sens « un symbole, un son » : une lettre, une marque.

- `nn`, `mm`, `ll`, `ss`, `tt`, `pp`, `rr`, `bb`, `cc`, `dd`, `ff`, `gg`, `zz` deviennent **une lettre + une barre de gémination**.
- Barre **sous** la lettre ; **au-dessus** pour les descendantes `g`, `p`, `q`.
- C'est la fonction OpenType **`clig`**, active par défaut : `bonne` → un seul `n` marqué, `femme` → un seul `m`, `ville` → un seul `l`.
- `clig` passe **avant** `liga` : `nn` devient `n.gem`, donc `on` ne peut plus se lier dans `bonne` — ce qui est justement la prononciation correcte. Même chose pour `femme` (`em`), `pomme` (`om`), `année` (`an`).
- Désactivation : `font-feature-settings: "clig" 0` retrouve les deux lettres, sans toucher aux ligatures.

L'option **seconde lettre en exposant** n'est pas implémentée ; elle pourrait devenir un `ss01` alternatif si tu veux comparer les deux traitements.

\## 2. La fusion des lettres collées

Les ligatures ne sont plus des composites superposés :

- **Hampes superposées** pour `an`, `ai`, `am`, `au`, `gn`, `in`, `im`, `ain`, `aim`, `un`, `um` : la hampe de la seconde lettre est décalée sur l'axe de celle de la première — une seule barre verticale au lieu de deux. `in` devient un `n` dont la hampe porte le point du `i`.
- **Union booléenne** de tous les contours (skia-pathops) : plus de double trait, plus de composants qui se chevauchent, un seul contour propre.
- Les autres paires se recouvrent de 120 unités.
- Contrôle : les contre-formes fermées de `a`, `o`, `p`, `q`, `g`, `œ` sont conservées à 100 % quand les hampes sont soudées.
- Reste la fermeture d'aperture de `en`, `em`, `eu`, `œu`, `ch` : la soudure ferme le `e`/`c` et crée un creux supplémentaire. C'est documenté, et c'est la prochaine chose à travailler si tu veux pousser plus loin (une encoche booléenne pourrait rouvrir l'aperture).

\## En ligne

- **Dépôt** : <https://github.com/stephanedenis/lig-fr>
- **Démo** : <https://stephanedenis.github.io/lig-fr/> (bascule « Doublage » ajoutée)
- **Tests navigateur** : <https://stephanedenis.github.io/lig-fr/test.html> — **25/25 ligatures, 12/12 blocages, 13/13 doublages**
- **Release v0.2.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.2.0>

Vérifications : 114 tests Python, CI verte, clone propre reconstruit à l'identique (mêmes SHA-256), WOFF2 42 Kio / T
… [24 caractères tronqués]

### Tour 4 — bien, maintenant mettre les lettres muettes en exposant ou indice afin de réduire leur importance. la barre de dédoublem … [125 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — Add dot/silent constants and dot drawing
- bash — Locate build.py sections to update
- read
- bash — Implement two-dot gemination and superscript silent letters
- bash — Shape silent-letter tests with trailing space
- bash — Switch silent feature to ss09 and inspect lookup
- bash — Dump ss09 subtables and nested mapping
- bash — Test silent rules with ss09
- bash — Lower guard to two letters and rebuild
- bash — Add e.sup to nasal blocking contexts and test
- bash — Inspect gemination dots and superscript metrics
- bash — Render words with ss09 superscripts
- bash — Add silent-letter tests and run
- bash — Add silent-letter toggle to demo
- … et 14 autres

**Synthèse produite :**

⏵ Les deux ajustements sont livrés en 0.3 : récapitulatif et liens

\## 1. Les deux points de gémination

La barre est remplacée par **deux points**, et l'écart est augmenté :

- diamètre 110 unités, entraxe 210, **distance de 160 unités** sous la lettre (0,08 em) ;
- les points ne touchent plus la lettre ;
- ils passent **sous** la lettre, ou **au-dessus** pour les descendantes `p`, `q`, `g` ;
- même règle qu'avant : `nn`, `mm`, `ll`, `ss`, `tt`, `pp`, `rr`, `bb`, `cc`, `dd`, `ff`, `gg`, `zz` → une lettre + les deux points, dans `clig`.

C'est plus lisible qu'une ligne : le signe ne ressemble plus à un soulignement partiel, et il reste net à petite taille.

\## 2. Les lettres muettes en exposant

Nouvelle couche **`ss09`** : les lettres muettes finales passent en exposant (échelle 55 %, haut aligné sous la hauteur de capitale).

- `e` final après au moins deux lettres : `porte`, `bonne`, `elle` ;
- `s`, `t`, `d`, `x`, `p`, `z` finaux : `maisons`, `chat`, `grand`, `deux`, `beaucoup`, `nez` ;
- `c` final après `n`/`r` : `blanc`, `porc` — mais pas `avec`.

Deux points importants :

- **le `e` exposé reste bloquant pour les nasales** : `une` ne devient pas `un`, `jeune` ne devient pas `jeun` ;
- la règle est **heuristique**, pas lexicale. Exceptions documentées : `sens`, `fils`, `net`, `sept`, `but`, `sud`, `donc`, `cap`, `index`, `gaz`. `temps` et `enfants` ne marquent que le `s` (le `p`/`t` ne sont pas finaux). Enfin, la règle a besoin d’une espace ou d’une ponctuation après la lettre : le dernier mot d’un texte sans ponctuation n’est pas traité.

**Pourquoi optionnelle ?** Parce que la décision dépend du lexique, pas du seul contexte. La démo l’active par défaut pour que tu puisses juger ; dans une page, il suffit de :

```css
font-feature-settings: "liga" 1, "clig" 1, "ss09" 1;
```

et `"ss09" 0` coupe les exposants.

\## En ligne

- **Démo** : <https://stephanedenis.github.io/lig-fr/> — bascules Ligatures / Doublage / Muettes
- **Tests navigateur** : <https://stephanedenis.github.io/lig-fr/test.html> — **25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes**
- **Release v0.3.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.3.0>
- WOFF2 42 Kio, TTF 119 Kio, 1005 glyphes ; 131 tests Python ; clone propre reconstruit à l’identique ; CI verte.

Si tu veux pousser plus loin : soit une variante **indice** (sous la ligne) pour comparer avec l’exposant, soit un petit lexique d’exceptions pour `sens`/`net`/`donc`/`cap`/`index`/`gaz`.

### Tour 5 — Les deux points de gémination sont trop petits, presque invisibles. les lettres muettes en exposant ne semblent pas fonc … [8 caractères tronqués]

*17 appels d'outils.* Actions notables :

- bash — Increase gemination dots size and spacing
- bash — Read merge_features implementation
- bash — Read merge function body
- bash — Move silent rules into calt and rebuild
- bash — Verify silent letters apply by default via calt
- bash — Update tests for default calt silent letters
- bash — Switch demo/test to calt and cache-bust assets
- bash — Rebuild and inspect enlarged dots
- bash — Locate remaining doc references
- bash — Update README/docs for calt and bigger dots
- bash — Bump to 0.4, build, test, browser check
- bash — Check ss09 leftovers and reproducibility
- bash — Commit v0.4
- bash — Push and wait for Pages build 448657c
- … et 3 autres

**Synthèse produite :**

⏵ Les deux problèmes sont corrigés et déployés en 0.4 : récapitulatif

\## 1. Les points de gémination

Ils étaient à 110 unités de diamètre — effectivement presque invisibles. Ils passent à :

- **diamètre 200** unités (2,7 px à 28 px),
- **entraxe 300**,
- **distance 140** à la lettre (0,07 em) : aucun contact.

Sous la lettre, ou au-dessus pour `p`, `q`, `g`. Vérifié sur `bonne`, `femme`, `ville`, `appeler` : les deux points sont nets.

\## 2. Les lettres muettes

**La cause :** elles étaient dans la fonction `ss09`, une stylistic set **désactivée par défaut** ; il fallait donc un réglage CSS explicite, et les anciens `demo/app.js`/CSS pouvaient rester en cache.

**La correction :** leurs règles sont maintenant **fusionnées dans `calt`**, la fonction d’alternatives contextuelles d’Inter, **active par défaut**. Résultat : `chat`, `grand`, `maisons`, `deux`, `beaucoup`, `nez`, `blanc`, `porte` affichent leurs exposants sans aucun réglage.

- Le `e` exposé reste un contexte bloquant pour les nasales : `une` ne devient pas `un`.
- `font-feature-settings: "calt" 0` coupe la couche (et les alternatives contextuelles d’Inter, accessoirement).
- Les assets sont chargés en `?v=4` : CSS, JS et police ne devraient plus être servis depuis le cache précédent.

Les exceptions restent documentées : `sens`, `net`, `donc`, `cap`, `index`, `gaz` ; `temps`/`enfants` ne marquent que le `s` ; le dernier mot sans ponctuation finale n’est pas traité.

\## Vérification

- **Démo** : <https://stephanedenis.github.io/lig-fr/> — trois bascules : Ligatures, Doublage, Muettes (cochée par défaut)
- **Tests navigateur** : <https://stephanedenis.github.io/lig-fr/test.html> — **25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes**
- **Release v0.4.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.4.0>
- 131 tests Python, CI verte, clone propre reconstruit à l’identique (mêmes SHA-256), WOFF2 42 Kio / TTF 119 Kio, 1005 glyphes.

Si tu vois encore l’ancien rendu, un rechargement forcé (`Ctrl+Maj+R`) suffit ; les `?v=4` devraient de toute façon contourner le cache.

### Tour 6 — ok, maintenant faisons une 2e fonte où la ligature est remplacée par une superposition verticale des lettres afin de gar … [210 caractères tronqués]

*23 appels d'outils.* Actions notables :

- bash — Add stack constants
- bash — Read build.py sections for refactor
- bash — Add Variant config and parameterize rename
- bash — Locate functions to patch
- bash — Read exact sections
- bash — Implement stack variant and build both fonts
- bash — Inspect Pile metrics and stack ASCII
- bash — Add stack font tests and run
- bash — Fix version test and rerun
- bash — Add Pile font-face and family variable to CSS
- bash — Add family selector and update demo version
- bash — Wire family selector into demo JS
- bash — Add family selector to test page and reload logic
- bash — Headless test both font families
- … et 9 autres

**Synthèse produite :**

⏵ Seconde fonte livrée en 0.5 : pile verticale, mêmes règles, mêmes tests

\## Ce qui a été fait

**Lig-FR Pile** est une deuxième famille, construite sur la même base Inter et les mêmes fonctions OpenType (`liga`, `clig`, `calt`). Seul le dessin des 25 ligatures change :

- les lettres sont **empilées verticalement**, réduites à **72 %** ;
- la **première lettre est en haut**, la **dernière posée sur la ligne de base** : `ph` = `p` au-dessus de `h`, `eau` = `e` au-dessus de `a` au-dessus de `u` ;
- écart vertical de 40 unités, largeur = celle de la plus large lettre ;
- l’ascendante du fichier Pile passe à **2900 unités** pour que les piles de trois lettres (`eau`, `ain`, `ein`, `aim`, avec le `i` pointé) tiennent dans la ligne ;
- interlignage conseillé : **1,7 à 1,9**.

L’objectif est bien celui de l’apprenant : la grappe reste un seul signe — donc un seul son à apprendre — mais chaque lettre de l’écriture source reste visible et distincte.

\## Où l’essayer

- **Démo avec sélecteur « Fonte »** : <https://stephanedenis.github.io/lig-fr/>
- **Directement en Pile** : <https://stephanedenis.github.io/lig-fr/?fonte=pile>
- **Tests des deux fontes** : <https://stephanedenis.github.io/lig-fr/test.html> — le sélecteur de fonte relance les mesures ; `?fonte=pile` ouvre directement la Pile.
- **Release v0.5.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.5.0>

\## Vérifications

- **Lig-FR** et **Lig-FR Pile** passent toutes les deux : **25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes** dans Chrome headless, en local et sur l’URL publique.
- **185 tests Python** (dont les piles : familles, métriques, piles plus hautes et plus étroites, façonnage, intégration avec `clig`/`calt`).
- Construction **reproductible** : un clone propre reconstruit les quatre fichiers à l’identique (mêmes SHA-256).
- WOFF2 **42 Kio**, TTF **119 Kio** par fonte ; quatre fichiers dans `dist/`.

\## Usage

```css
@font-face {
  font-family: "Lig-FR Pile";
  src: url("dist/LigFRPile-Regular.woff2") format("woff2");
}

.apprentissage {
  font-family: "Lig-FR Pile", system-ui, sans-serif;
  line-height: 1.8;
  font-feature-settings: "liga" 1, "clig" 1;
}
```

Le générateur `tools/build.py` construit désormais les deux fontes en une passe. Si tu veux modifier l’ordre de la pile (par exemple première lettre en bas), c’est `_stack_offsets` dans `src/ligfr/build.py` ; l’échelle, l’écart et les métriques sont dans `table.py`.

### Tour 7 — les caractères superposés doivent être un peu plus petit et ne pas se toucher en mod pile. Ils pourraient quand c'est po … [287 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — Test contextual et/ez ligature rules
- bash — Test e.et context + ligature approach
- bash — Add et/ez ligatures and new pile constants
- bash — Integrate et/ez and new pile layout
- bash — Set stack descender to -900 and rebuild
- bash — Check et/ez and Pile metrics/shaping
- bash — Update tests for et/ez and top-aligned pile
- bash — Reorder lookups and rerun tests
- bash — Update counts and et/ez triggers in pages
- bash — Adjust pile line-height and bump asset queries
- bash — Locate README/doc references to update
- bash — Read README table and Pile sections
- bash — Read silent, build, test sections
- bash — Update README for 27 ligatures and pile layout
- … et 14 autres

**Synthèse produite :**

⏵ Les trois demandes sont livrées en 0.6 : piles ajustées, `et`/`ez` ligaturés

\## 1. La fonte Pile

- **Lettres plus petites** : échelle **62 %** (au lieu de 72 %).
- **Aucun contact** : écart vertical porté à **80 unités**.
- **Deux lettres** : la pile **suit la ligne du haut** (hauteur d’x) et **dépasse sous la ligne de base** — `ph`, `ch`, `ai`, `nez`, `et`…
- **Trois lettres** : la pile reste posée sur la ligne de base et monte (`eau`, `ain`, `ein`, `aim`).
- Métriques : ascendante **2900**, descendante **−900** ; interligne conseillé **1,9 à 2,1**.

\## 2. `et` et `ez` : de vraies ligatures /e/

Ce ne sont plus des lettres muettes en exposant, mais des **glyphes liés contextuels**, dans l’esprit du `œ` de `cœur` :

- `et` → une ligature /e/ (`et`, `jouet`, `projet`) ;
- `ez` → une ligature /e/ (`nez`, `chez`, `chantez`) ;
- la contextuelle `e → e.et` / `e → e.ez` n’agit que devant `t`/`z` **suivi d’une espace ou d’une ponctuation** ;
- `chouette` garde ses deux `t` (le `t` n’est pas final) ;
- exceptions assumées : `net`, `sept` (le `t` se prononce), `gaz` (le `z` se prononce).

L’ordre des lookups a été corrigé pour que `une` garde son `e` dans le contexte nasal et `blanc` son `c` après le `n` : `et`/`ez` → lettres muettes → blocage nasal → autres ligatures.

\## Vérification

- **27 ligatures** au total ; les deux fontes passent dans Chrome headless :
  **27/27 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes**.
- **195 tests Python**, CI verte, clone propre reconstruit à l’identique.
- WOFF2 **42 Kio**, TTF **120 Kio** par fonte.

\## Liens

- **Démo** : <https://stephanedenis.github.io/lig-fr/> — sélecteur de fonte
- **Direct en Pile** : <https://stephanedenis.github.io/lig-fr/?fonte=pile>
- **Tests** : <https://stephanedenis.github.io/lig-fr/test.html> (et `?fonte=pile`)
- **Release v0.6.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.6.0>

Les fichiers sont dans `dist/` : `LigFR-Regular.*` (soudée) et `LigFRPile-Regular.*` (empilée).

### Tour 8 — le dernier e est muet dans "année". en a-t-on oublié d'autres?

*1 appels d'outils.* Actions notables :

- bash — Audit année and missing silent patterns

**Synthèse produite :**

⏵ Audit : je vérifie d'abord `année` avec une fin de mot, puis les pluriels et les consonnes avant le `s`

### Tour 9 — après-ça, fait un repo voisin "lig-en" pour l'anglais. Dans les deux langues, tu peux ajouter une variante avec graphie  … [127 caractères tronqués]

*58 appels d'outils.* Actions notables :

- bash — Extend silent rules and rebuild
- bash — Audit shaping with extended rules
- bash — Add French 0.7 silent tests
- bash — Bump to 0.7 and rebuild/test
- bash — Add 18 silent cases and table trigger
- bash — Update README for extended silent rules
- bash — Read README silent and counts sections
- bash — Check counts and docs state
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md`
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md`
- … et 43 autres

**Synthèse produite :**

⏵ Les deux dépôts sont en ligne : audit français 0.8.1 et nouveau `lig-en` 0.1

\## 1. L'audit français — `année` et les autres

`année` **fonctionne** quand le mot est suivi d'une espace ou d'une ponctuation : `année ` ou `année,` donnent bien `anné` + `e` en exposant. Le cas qui échouait est le **mot en toute fin de flux** : OpenType n'a pas de primitive « fin de texte », donc le `e` final n'a pas de caractère après lui pour déclencher la règle. C'est documenté, et la table de démo ajoute maintenant une espace insécable après chaque exemple rendu.

J'ai complété les cas oubliés :

- **`e` avant le `s` final** : `années`, `portes`, `tables`, `elles`, `notes`, `vies`, `pères` (deux consonnes, voyelle+consonne, voyelle, ou `r`) ;
- **consonnes avant le `s`** : `grands`, `petits`, `temps`, `enfants`, `blancs`, `poids` ;
- **`g` muet** : `sang`, `long`, `vingt`, `doigt`, `doigts` ;
- les exceptions sont dites : `fêtes`, `complètes` (e prononcé), `chênes`/`tempêtes` (règle du e avant s), `sens`, `net`, `donc`, `cap`, `index`, `gaz`…

**18 cas de muettes** dans la page de test, **220 tests** Python, CI verte. Version **0.8.1**.

\## 2. Variante historique française

La fonction **`ss09`** (déplacée de `ss01` car Inter possède déjà `ss01`) remplace le `s` non final par le **s long `ſ`** : `maiſon`, `hiſtoire`, `sons`. Le `s` final reste court, le `ss` doublé n'est pas transformé. Disponible dans **Lig-FR** et **Lig-FR Pile**, avec la bascule « Histoire » dans la démo.

\## 3. Le dépôt voisin `lig-en`

**<https://github.com/stephanedenis/lig-en>** (public)

- **28 ligatures anglaises** : `th`, `sh`, `ch`, `ph`, `wh`, `ck`, `ng`, `qu`, `ea`, `ee`, `oo`, `ou`, `ow`, `oi`, `oy`, `ai`, `ay`, `oa`, `au`, `aw`, `ew`, `ie`, `igh`, `tch`, `dge`, `tion`, `sion`, `ture` — fusionnées par `liga` (union booléenne, base Inter).
- **Couche historique `ss09`** : **þ** (thorn) pour `th`, **ȝ** (yogh) pour `gh`, **ƿ** (wynn) pour `w`, **ſ** (long s) pour un `s` non final. Elle passe avant `liga` : `think` → *þink*, `night` → *niȝt*, `water` → *ƿater*, `see` → *ſee*.
- Démo avec bascules **Ligatures / Historical / Size** et table moderne + historique.
- **77 tests** Python, page navigateur **28/28**, WOFF2 42 Kio, TTF 116 Kio.

**Liens**

- Démo : <https://stephanedenis.github.io/lig-en/>
- Tests : <https://stephanedenis.github.io/lig-en/test.html>
- Release : <https://github.com/stephanedenis/lig-en/releases/tag/v0.1.0>

\## Limites assumées

- L'anglais est très irrégulier : `ea`, `o
… [773 caractères tronqués]

### Tour 10 — Excellent! il reste des détails à travailler pour mieux distinguer les lettres ligaturées. e.g. chat le ch lié ressemble … [102 caractères tronqués]

*24 appels d'outils.* Actions notables :

- bash — Read build imports and ligature function
- bash — Add aperture-open composition with foot bridge
- bash — ASCII of ch/chat etc after aperture fix
- bash — Run tests after aperture changes
- bash — Bump 0.9, test and browser validate
- bash — Locate docs sections for aperture note
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md`
- … et 7 autres

**Synthèse produite :**

⏵ Les deux fontes ont maintenant des apertures ouvertes ; `ch` ne se lit plus comme un `d`

\## Le diagnostic

Dans `ch`, la hampe du `h` venait fermer l’aperture du `c` : le bloc obtenu avait la silhouette d’un `d`. Le même phénomène touchait `en`, `eu`, `ei`, `eau`, `œu`, `et`, `ez`… et, côté anglais, `ch`, `ck`, `ea`, `ee`, `ew`.

\## La correction

Pour toute ligature dont la **première lettre est `c`, `e` ou `œ`** :

- la seconde lettre est décalée pour laisser **60 unités de jour en haut** de l’aperture (à 0,82 × hauteur d’x) ;
- un **pont de pied** de **90 unités** relie les deux lettres au niveau de la ligne de base ;
- l’ensemble reste un seul contour fusionné (union pathops), mais **le haut est ouvert** : `ch` se lit `c` + `h`, pas `d`.

En français : `ch`, `en`, `em`, `eu`, `ei`, `eau`, `ein`, `œu`, `et`, `ez`.  
En anglais : `ch`, `ck`, `ea`, `ee`, `ew`.

La **fonte Pile** n’est pas concernée : les lettres y sont déjà empilées et distinctes.

\## Livraisons

**Lig-FR 0.9.0**
- Démo : <https://stephanedenis.github.io/lig-fr/>
- Tests : <https://stephanedenis.github.io/lig-fr/test.html> — **27/27 ligatures, 12/12 blocages, 13/13 doublages, 18/18 muettes**
- Release : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.9.0>
- 220 tests Python.

**Lig-EN 0.2.0**
- Démo : <https://stephanedenis.github.io/lig-en/>
- Tests : <https://stephanedenis.github.io/lig-en/test.html> — **28/28 ligatures**
- Release : <https://github.com/stephanedenis/lig-en/releases/tag/v0.2.0>
- 77 tests Python.

Les constantes sont réglables dans `src/ligfr/build.py` et `src/ligen/build.py` : `APERTURE_GAP = 60`, `APERTURE_BRIDGE_THICKNESS = 90`, `APERTURE_BRIDGE_Y = 90`. Si le jour doit être plus franc à petite taille, il suffit d’augmenter `APERTURE_GAP` (par exemple 80) ; le pont de pied garde la ligature d’un seul bloc.

### Tour 11 — bon! Maintenant, juste un petit commentairs dans les readme et sites publiques pour dire que certains trouveront ça héré … [202 caractères tronqués]

*14 appels d'outils.* Actions notables :

- bash — Locate French README intro and index notes
- bash — Locate English README intro and index notes
- read
- bash — Check CSS variables for note styling
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-en/README.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html`
- bash — Style the note and bust CSS cache
- bash — Verify CSS cache-busting queries
- bash — Commit and push the note to both repos
- bash — Wait Pages and verify the note is public
- bash — Verify note styles and rendered section

**Synthèse produite :**

⏵ La note est en ligne dans les deux README et sur les deux démos

C’est ajouté, en français et en anglais, dans les README **et** sur les pages publiques :

> **Un parti pris.** Certains trouveront l’idée **hérétique** : toucher aux lettres, souder ce que l’orthographe sépare, remplacer des suites par des symboles. D’autres la trouveront **pratique** : un son, un signe, moins d’ambiguïté à la lecture.
>
> Prenez le temps d’apprivoiser ce que peut apporter cette police **gratuite et libre**. Si vous ne l’aimez pas, n’hésitez pas à proposer des variantes avec vos améliorations : le projet est ouvert, les fichiers sont là, et les désaccords font souvent les meilleures idées.

Et la version anglaise, **A matter of taste**, avec *heresy / practical*, *free and open*, et la même invitation à proposer des variantes.

**Liens**

- <https://stephanedenis.github.io/lig-fr/> — section « Un parti pris »
- <https://github.com/stephanedenis/lig-fr> — README
- <https://stephanedenis.github.io/lig-en/> — section « A matter of taste »
- <https://github.com/stephanedenis/lig-en> — README

C’est un changement de documentation uniquement : les fontes restent en **0.9.0** (français) et **0.2.0** (anglais), sans nouvelle release. Les deux Pages sont déployées et la note est bien rendue avec son encadré.

### Tour 12 — est-ce qu'on peut passer facilement du français à l'anglais et vice-versa?

*25 appels d'outils.* Actions notables :

- bash — Locate body/header anchors for language nav
- bash — Find French body tags
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html`
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html`
- edit `/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html`
- bash — Style language switch and bump CSS cache
- bash — Locate README usage sections for bilingual note
- … et 6 autres

**Synthèse produite :**

⏵ Oui, à deux niveaux : un clic sur les sites, un `font-family` par langue dans un texte

\## 1. Entre les sites : un clic

J’ai ajouté un **sélecteur FR / EN** fixe en haut à droite des quatre pages publiques :

- **Lig-FR** : [démo](https://stephanedenis.github.io/lig-fr/) · [tests](https://stephanedenis.github.io/lig-fr/test.html)
- **Lig-EN** : [démo](https://stephanedenis.github.io/lig-en/) · [tests](https://stephanedenis.github.io/lig-en/test.html)

Le lien `EN` de Lig-FR mène directement à Lig-EN, et réciproquement. Les READMEs se renvoient aussi entre eux, et j’ai ajouté une section **Bilingue / Bilingual**.

\## 2. Dans un texte : oui, mais par `font-family`

Les deux fontes sont deux **familles distinctes** : `Lig-FR` ne connaît que la table française, `Lig-EN` que la table anglaise. Pour un document mixte :

```css
:lang(fr) { font-family: "Lig-FR", system-ui, sans-serif; }
:lang(en) { font-family: "Lig-EN", system-ui, sans-serif; }
```

```html
<p lang="fr">Un texte en français.</p>
<p lang="en">An English text.</p>
<p>Un mot <span lang="en">English</span> dans une phrase française.</p>
```

Le `lang` sélectionne la règle CSS ; c’est le `font-family` qui décide de la table de ligatures. **Le `lang` seul ne suffit pas** : les fontes actuelles n’ont pas de systèmes de langue `FRA` / `ENG` avec des lookups différents. Il faut donc changer explicitement de famille, et utiliser des `<span lang="…">` pour les mots étrangers dans un paragraphe. Le navigateur ne détecte pas la langue tout seul.

\## 3. Pourquoi pas une seule fonte pour les deux ?

Parce que les tables se contredisent :

- `an`, `en`, `in`, `on`, `eu`… sont des ligatures nasales **françaises** ; dans *can*, *in*, *on*, elles seraient fausses ;
- `th`, `sh`, `ea`, `igh`, `tion`… sont des ligatures **anglaises** absentes de Lig-FR ;
- quelques graphèmes se ressemblent (`ph`, `ch`, `qu`) mais ne recouvrent pas les mêmes règles.

Utiliser Lig-FR pour de l’anglais produirait des nasales indues ; utiliser Lig-EN pour du français laisserait passer les ligatures françaises. La bascule par `font-family` est donc la bonne approche.

Une **fonte bilingue unique** serait possible avec des systèmes de langue OpenType (`latn` + `FRA`/`ENG`), des lookups `locl` ou des fonctionnalités conditionnées par la langue. C’est un projet de build à part, pas un simple réglage : je peux le tenter si tu veux une `Lig-Bilingue`.

\## 4. État

- Aucun changement de fonte : **Lig-FR 0.9.0**, **Lig-EN 0.2.0**.
- Les page
… [142 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/table.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/__init__.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/tools/build.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html` | 1 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/style.css` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/app.js` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/tests/test_font.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/pyproject.toml` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/requirements.txt` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/.gitignore` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/LICENSE` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/.github/workflows/build.yml` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/Makefile` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md` | 1 | 8 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md` | 1 | 7 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/test.css` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/test.js` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/geometry.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/src/ligen/__init__.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/src/ligen/table.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/src/ligen/build.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/tools/build.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/tests/test_font.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/pyproject.toml` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/requirements.txt` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/.gitignore` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/.github/workflows/build.yml` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/Makefile` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/demo/style.css` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/demo/app.js` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/demo/test.css` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/demo/test.js` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/README.md` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/LICENSE` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/lig-en/docs/historical.md` | 1 | 0 |

### Sous-agents lancés

- tour 1 — Vision check of font render

### Commandes exécutées (échantillon)

- **T1** List current directory contents
- **T1** Check git status and GitHub CLI auth
- **T1** Inspect git repo state and remotes
- **T1** Inspect lig-fr, gitignore, sizes
- **T1** Read README and pyproject headers
- **T1** List sibling GitHub projects
- **T1** Look for font-related project folders
- **T1** Search for font source files
- **T1** Check font tooling and system fonts
- **T1** Check network and GitHub API access
- **T1** Check target folder, repo name, rendering libs
- **T1** Download Inter variable and check coverage
- **T1** Check Raqm shaping in Pillow
- **T1** Scaffold project and install shaping tools
- **T1** Instantiate Inter static and inspect glyph metrics
- **T1** Build prototype font with two ligatures
- **T1** Fix glyph order and rebuild prototype
- **T1** Inspect glyph order handling
- **T1** Debug glyph order lengths
- **T1** Trace glyph order mutation
- **T1** Rebuild prototype without manual glyph order
- **T1** Invalidate reverse glyph map and rebuild
- **T1** Render prototype with HarfBuzz + FreeType
- **T1** Look for local vision models
- **T1** Render prototype as ASCII art
- **T1** Fix bitmap pitch and re-render ASCII
- **T1** Invert mask and re-render ASCII
- **T1** Debug single glyph bitmap
- **T1** Use raw coverage mask and re-render
- **T1** Debug raster image content row by row
- **T1** Scale HarfBuzz positions to pixels
- **T1** Test ignore-sub context semantics
- **T1** Test ignore with first glyph marked
- **T1** Inspect compiled GSUB for ignore rules
- **T1** Read feaLib ignore implementation
- **T1** Inspect Inter GSUB features and space glyph
- **T1** Test duplicate-glyph blocking approach
- **T1** Fetch OFL and inspect Inter name/metrics
- **T1** Create project directories
- **T1** Run font build
- … et 286 autres

## 4. Mesures et résultats marquants

- **T1** `b91813adc A5.4 — les 4 cartes deviennent programmables et le 40G arrive sur Hauru : priorités (bus matériel, M1, S4, noyaux V14), limites (licence Quartus, QSFP+ sans exemple, DDR3 9,7 Go/s) ; stratég`
- **T1** `**Mesuré au 20/11 (dépôt de développement)** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),`
- **T1** `syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.`
- **T1** `Sur les **452 phrases réelles** (hors synthétique) : POS 88,91 %, F1 79,06 %, attachement`
- **T1** `99,46 %. Les limites sont dites : **1 span inatteignable** (`g017`), la génération du modèle`
- **T1** `[still running after 60000ms; moved to background job bash-54]`
- **T1** `........................................................................ [ 77%]`
- **T1** `.....................                                                    [100%]`
- **T1** `........................................................................ [ 75%]`
- **T1** `........................                                                 [100%]`
- **T2** `['em', 'temps', 'ɑ̃', '177.8 px / 186.7 px', '+4.7 %', 'ÉCHEC']`
- **T2** `['om', 'ombre', 'ɔ̃', '184.4 px / 194.0 px', '+4.9 %', 'ÉCHEC']`
- **T2** `144:3. une ligature doit réduire la largeur d'au moins 3 %, un blocage doit la`
- **T2** `145:   laisser stable à 2 % près.`
- **T3** `........................................................................ [ 63%]`
- **T3** `..........................................                               [100%]`
- **T4** `........................................................................ [ 54%]`
- **T4** `...........................................................              [100%]`
- **T4** `sont conservées à 100 % de leur surface quand les hampes sont superposées ;`
- **T6** `.........................................                                [100%]`
- **T6** `38:| **Lig-FR Pile** | lettres empilées verticalement, réduites à 72 %, la dernière sur la ligne de base | apprentissage : chaque lettre reste distincte |`
- **T7** `........................................................................ [ 36%]`
- **T7** `........................................................................ [ 73%]`
- **T7** `...................................................                      [100%]`
- **T7** `README.md:38:| **Lig-FR Pile** | lettres empilées verticalement, réduites à 72 %, la dernière sur la ligne de base | apprentissage : chaque lettre reste distincte |`
- **T7** `README.md:209:sont réduites à 72 %, empilées de haut en bas (première lettre en haut, dernière`
- **T7** `README.md:241:- **La fonte Pile est une fonte d'apprentissage.** Les lettres y sont à 72 %,`
- **T7** `docs/phonologie.md:139:- échelle 72 %, écart vertical de 40 unités, padding horizontal de 20 ;`
- **T7** `docs/phonologie.md:185:exposant : échelle 55 %, haut aligné à 40 unités sous la hauteur des capitales.`
- **T7** `sont réduites à 72 %, empilées de haut en bas (première lettre en haut, dernière`
- **T7** `- **La fonte Pile est une fonte d'apprentissage.** Les lettres y sont à 72 %,`
- **T7** `55 % et remonté à hauteur de capitale.`
- **T7** `3. une ligature ou un doublage doit réduire la largeur d'au moins 3 %, un`
- **T7** `blocage doit la laisser stable à 2 % près ;`
- **T7** `38:| **Lig-FR Pile** | lettres empilées verticalement, réduites à 62 % ; deux lettres suivent la ligne du haut et dépassent en bas, trois restent sur la ligne de base | apprentissage : chaque lettre r`
- **T7** `139:- échelle **62 %**, écart vertical de **80** unités, padding horizontal de 20 ;`
- **T7** `docs/phonologie.md:204:exposant : échelle 55 %, haut aligné à 40 unités sous la hauteur des capitales.`
- **T9** `........................................................................ [ 66%]`
- **T9** `........................................................................ [ 99%]`
- **T9** `.                                                                        [100%]`
- **T9** `- **La fonte Pile est une fonte d'apprentissage.** Les lettres y sont à 62 %,`
- **T9** `exposant : échelle 55 %, haut aligné à 40 unités sous la hauteur des capitales.`
- **T9** `........................................................................ [ 65%]`
- **T9** `........................................................................ [ 98%]`
- **T9** `....                                                                     [100%]`
- **T9** `........................................................................ [ 93%]`
- **T9** `.....                                                                    [100%]`
- **T11** `[![démo](https://img.shields.io/badge/d%C3%A9mo-en%20ligne-8f3125)](https://stephanedenis.github.io/lig-fr/)`
- **T11** `| **Lig-FR Pile** | lettres empilées verticalement, réduites à 62 % ; deux lettres suivent la ligne du haut et dépassent en bas, trois restent sur la ligne de base | apprentissage : chaque lettre rest`
- **T11** `background: radial-gradient(1100px 550px at 80% -10%, #fffaf0, transparent 60%), var(--paper);`

## 5. Erreurs rencontrées

21 sorties en erreur ou divergentes. Les premières :

- **T1** : /home/stephane/Data13TB/stephane/GitHub/Qtrinet --- github.com   ✓ Logged in to github.com account stephanedenis (keyring)   - Active account: true   - Git operations protocol: ssh   - Token: gho_****
- **T1** : jeu 03 déc 2026 08:38:16 EST --- fonts /usr/share/fonts/truetype/Roboto-Light.ttf: Roboto,Roboto Light:style=Light,Regular /usr/share/fonts/truetype/OfficeCodeProD-BoldItalic.ttf: Office Code Pro D,Of
- **T1** : [stderr] Traceback (most recent call last):   File "/tmp/proto.py", line 51, in <module>     addOpenTypeFeaturesFromString(f, fea)     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^   File "/home/stephane/Data
- **T1** : [stderr] Traceback (most recent call last):   File "/tmp/proto.py", line 53, in <module>     f.save('/tmp/proto.ttf')     ~~~~~~^^^^^^^^^^^^^^^^^^   File "/home/stephane/Data13TB/stephane/GitHub/lig-f
- **T1** : [stderr] Traceback (most recent call last):   File "/tmp/proto.py", line 51, in <module>     addOpenTypeFeaturesFromString(f, fea)     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^   File "/home/stephane/Data
- **T1** : 18 type 1 SingleSubst subtables 1 19 type 1 SingleSubst subtables 1 20 type 4 LigatureSubst subtables 1 [stderr] Traceback (most recent call last):   File "<stdin>", line 9, in <module>   File "/home/
- **T1** : lookups 3 feat 0 liga [0, 2] 0 type 6 sub 3    chain fmt 3 in [['n']] 1 type 1 sub 1 2 type 4 sub 1 [stderr] Traceback (most recent call last):   File "<stdin>", line 16, in <module>   File "/home/ste
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/tools/build.py", line 15, in <module>     main()     ~~~~^^   File "/home/stephane/Data13TB/stephane/
- **T2** : exit=0 12942 /tmp/testdom.html id="score-pos">23/25 id="score-neg">12/12 id="status-text">Police chargée, mais 2 test(s) échouent. --- badges ---       2 badge fail">ÉCHEC      35 badge pass">OK --- c
- **T2** : ['em', 'temps', 'ɑ̃', '177.8 px / 186.7 px', '+4.7 %', 'ÉCHEC'] ['om', 'ombre', 'ɔ̃', '184.4 px / 194.0 px', '+4.9 %', 'ÉCHEC'] id="detail-check">oui — document.fonts.check(« Lig-FR ») id="detail-fami
- **T3** : [notice] A new release of pip is available: 26.2.2 -> 26.3 [notice] To update, run: /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python3 -m pip install --upgrade pip pathops 0.9.2 [stderr]
- **T3** : getPen sig (glyphSet=None, allow_open_paths=True) pen methods ['addComponent', 'closePath', 'curveTo', 'endPath', 'lineTo', 'moveTo', 'qCurveTo'] [stderr] Traceback (most recent call last):   File "<s
- **T3** : [stderr] Traceback (most recent call last):   File "<stdin>", line 7, in <module>   File "<stdin>", line 6, in mk   File "src/python/pathops/_pathops.pyx", line 676, in pathops._pathops.Path.transform
- **T3** : [stderr] Traceback (most recent call last):   File "<stdin>", line 7, in <module>   File "<stdin>", line 6, in mk   File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-pac
- **T3** : union contours 3 bounds (104.0, -24.0, 1124.0, 1539.0) area 624435 [stderr] Traceback (most recent call last):   File "<stdin>", line 11, in <module> AttributeError: 'Glyph' object has no attribute 'x

## 6. Commits

- Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son" -m "Police web dérivée d'Inter (SIL OFL 1.1), instanciée à 400/14 et renommée. Vingt-cinq graph
- Page de test navigateur — ligatures et blocages mesurés à l'exécution" -m "test.html charge la police, mesure chaque exemple avec font-feature-settings liga 1/0
- Lig-FR 0.2 — hampes superposées, contours fusionnés, doublage géminé" -m "Les ligatures ne sont plus des composites superposés : les hampes verticales sont supe
- Lig-FR 0.3 — deux points de gémination, lettres muettes en exposant" -m "Le doublage quitte la barre trop proche de la lettre pour deux points espacés (diamètre
- Lig-FR 0.4 — points de gémination lisibles, muettes actives par défaut" -m "Les deux points de gémination passent à un diamètre de 200 unités, un entraxe de 300
- Lig-FR 0.5 — seconde fonte Pile : ligatures empilées verticalement" -m "Nouvelle famille Lig-FR Pile, construite sur la même base Inter et les mêmes fonctions l
- Lig-FR 0.6 — et/ez contextuels et pile haut-alignée" -m "Ajout de deux ligatures /e/ : et et ez, formées seulement en fin de mot (devant espace ou ponctuation) 
- Lig-FR 0.7 — muettes avant le s, g muet, audit de année" -m "La couche calt couvre désormais le e avant le s final (années, portes, notes, vies, pères), les con
- Lig-FR 0.8 — variante historique : s long" -m "La fonction ss01 remplace le s non final par le s long ſ (maiſon, hiſtoire, sons) ; le s final reste court et le 
- Lig-FR 0.8.1 — variante historique sur ss09" -m "Inter possède déjà ss01 : la variante historique (s long) est déplacée sur ss09 pour ne pas activer les alterna
- Lig-EN 0.1 — twenty-eight English ligatures, with a historical layer" -m "English web font derived from Inter (SIL OFL 1.1). Twenty-eight spellings (th, sh, ch,
- Lig-FR 0.9 — apertures ouvertes : ch ne se lit plus comme un d" -m "Les ligatures qui commencent par c, e ou œ (ch, en, em, eu, ei, eau, ein, œu, et, ez) garden
- Lig-EN 0.2 — open apertures for ch, ck, ea, ee, ew" -m "The first letter of these ligatures (c or e) now keeps a 60-unit gap at 0.82 x-height and is joined by a
- Docs — a matter of taste: heresy or practical?" -m "Add the short note to the README and the public demo: some will find the idea heretical, others practical; t
- Site — sélecteur FR/EN et guide bilingue" -m "Ajout d'un sélecteur de langue fixe sur la démo et les tests, avec lien direct vers Lig-EN. Le README explique la 

