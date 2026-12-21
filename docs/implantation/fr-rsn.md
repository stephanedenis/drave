# fr-RSN — le modèle linguistique français en logique floue (CPU)

> **Ce que cette page est.** La **spécification** du modèle `fr-rsn/1` : son contrat d'entrée/
> sortie, ses **trois couches** (structure et style universelles, linguistique française), son
> extension d'annotation de la RSN v0 et son API. Les **mesures** et les contrôles sont dans
> [`reports/rapport-modele-fr-rsn.md`](../../reports/rapport-modele-fr-rsn.md) ; le code est
> [`tools/fr_rsn.py`](../../tools/fr_rsn.py). **Aucun n-gramme, aucun réseau, aucun GPU** :
> CPU seulement, déterministe, sans réseau.

## 1. Le principe : trois couches, deux mondes

Le modèle répond à *« analyse des documents complets `fr → RSN`, puis `RSN → fr` comme
métrique »*. Il sépare ce qui est **propre au français** de ce qui est **réutilisable pour
une autre langue** :

| couche | spécifique au français ? | rôle |
|---|---|---|
| **structure** | **non** | lignes, espaces, blocs (titre, paragraphe, vers, dialogue, liste, tableau, code, citation), segmentation des lignes vides, typage **flou** des blocs |
| **style** | **non** (traits typographiques de la mise en page) | sept degrés flous (vers, dialogue, technique, prose dense, exclamatif, interrogatif, narration) + traits réversibles (apostrophe, guillemets, tiret, unité d'indentation) |
| **ponctuation** | **non** | jetons de ponctuation exacts (canoniques + marques de guillemets/tirets) pour la réalisation |
| **morphosyntaxe** | **oui** (`fr`) | mots grammaticaux fermés (déterminants, prépositions, pronoms, conjonctions, auxiliaires) et traits abstraits des mots de contenu (nombre/genre, mode verbal) |
| **linguistique** | **oui** (`fr`) | tokens et POS, mots de contenu, atomes V14 flous, couverture/`inconnu`/confiance/Ł3, unités de réalisation |

La RSN v0 (`docs/implantation/format-rsn.md`) est **inchangée** : ses six clés, son corps
exact (atomes, ordre, niveaux), son produit de premiers et son hash SHA-256 restent
l'autorité (`tools/rsn_codec.py`). Structure, style et linguistique sont **dans
l'annotation** : ils n'entrent ni dans le hash ni dans le produit.

## 2. La logique floue

- **Appartenance** : trapèze `[a, b, c, d]` : 0 avant `a`, montée linéaire jusqu'à `b`,
  plateau 1 sur `[b, c]`, descente linéaire jusqu'à `d`, 0 après. Un plateau ouvert utilise
  une borne haute très grande (`GRAND = 1e9`).
- **Conjonction** : t-norme du **produit** `a × b` (`tn_produit`).
- **Alternative** : t-conorme du **maximum** (`tc_max`).
- **Défuzzification** : maximum des degrés, avec ordre de départage fixe des types de blocs
  (`TYPES_BLOCS = code, tableau, liste, titre, citation, vers, dialogue, paragraphe`).
- **Statut Ł3** : le seuil `vrai` est **τ_haut = 0,01**, importé de la calibration mesurée
  ([`rapport-flou-calibration.md`](../../reports/rapport-flou-calibration.md)) ; `inconnu`
  dès qu'un mot de contenu hors lexique subsiste ou si le degré est entre 0 et τ ; `faux`
  seulement si la couverture est complète et le degré nul. Les degrés sont ceux du lexique
  V14 consolidé (`reports/lexique-v14-30k`, 22 999 mots, 14 atomes).

Les règles floues de structure et de style sont **définies dans le code**, pas apprises :
la sonde de style et les contrôles mesurent ce qu'elles valent (voir la fiche).

## 3. Le document RSN produit

Le document reste un **RSN v0** valide (`format`, `version`, `corps`, `annotation`,
`identites`, `sha256`) :

- **corps** : `atomes` (comptes des atomes dominants des mots de contenu couverts),
  `ordre` (un symbole par jeton, `·` pour fonction/inconnu/nombre/ponctuation/URL/emoji),
  `niveaux` (POS par jeton, `PONCT`, `NUM`, `SYM`, etc.) ; longueurs égales au nombre de jetons.
- **annotation standard** : `degres` (14 atomes, somme 1), `confiance` (concentration moyenne
  des distributions par mot, 0 pour un inconnu, `null` sans mot de contenu), `inconnu`,
  `couverture`, `langue` (`fra`), `statut_l3` (14 symboles).
- **extension `fr-rsn/1`** (clés ajoutées à l'annotation, hors hash) :
  - `modele`: `"fr-rsn/1"` ;
  - `structure`: `{version: 0, lignes: [{jetons, espaces, fin, indent}], blocs: [{id, debut,
    fin, type, degres}]}` — lignes avec indices de jetons, `espaces` (n+1 chaînes d'espaces
    entre/autour des jetons), terminaison `fin`, niveau d'indentation `indent` (unités de
    `style.traits.indentation_unite`) ; blocs en demi-ouverts `[debut, fin)` sur les lignes ;
  - `style`: `{degres: {7 dimensions}, traits: {apostrophe, guillemets: {ouvrant, fermant},
    tiret, indentation_unite}}` ;
  - `ponctuation`: `{version: 0, jetons: [{i, f, st?, or?}]}` — jetons de ponctuation exacts
    par indice ; `st` (`g` guillemets, `t` tiret) et `or` (`o`/`f`) portent la marque
    typographique à restaurer via `style.traits` ;
  - `morphosyntaxe`: `{version: 0, ferme: [{i, f, a?}], traits: [{i, n?, g?, m?}]}` — mots
    grammaticaux fermés (forme canonique + marque d'apostrophe `a`) et traits abstraits des
    mots de contenu (nombre/genre pour NOM/ADJ, mode verbal pour VERBE) ;
  - `linguistique`: `{version: 0, unites: [{forme, type, pos, atome, style_typ?, orient?,
    style_apos?}]}` — chaque unité porte sa forme canonique (apostrophe majoritaire mise sous
    `'`, guillemets majoritaires sous `"`, tiret sous `-`), son type (`mot`, `nombre`,
    `ponctuation`, `url`, `emoji`), son POS, son atome et, si nécessaire, la marque qui
    permet de restaurer la variante typographique via `style.traits`.

Les **variantes rares** (une apostrophe `’` dans un document majoritairement `'`, par
exemple) ne sont pas canonisées : elles restent littérales. C'est ce qui rend le mode
`complet` exact sans confondre les exceptions avec le style majoritaire.

## 4. Réalisation `RSN → fr`

`realiser_fr(doc, mode, table=None)` vérifie d'abord la RSN (`rsn_codec.verifier`) et refuse
nommément (`RefusFrRSN`, code) :

| mode | ce qu'il lit | ce qu'il rend |
|---|---|---|
| `complet` | structure + style + linguistique | le texte source exact (non-perte des couches) |
| `sans_style` | structure + linguistique, traits neutres | texte sans indentation, apostrophes `'`, guillemets `"`, tiret `-` |
| `sans_structure` | linguistique + style | les jetons réalisés en une seule ligne (sans mise en page) |
| `semantique` | corps (`ordre`, `niveaux`) + structure + style + **`ponctuation`** + **`morphosyntaxe` fermée** + **table à traits** | ponctuation et mots fermés restaurés depuis l'annotation ; chaque mot de contenu réalisé par la forme de la table `(atome, POS, traits)` ; **aucune** forme de mot de contenu lue dans `linguistique.unites` |
| `semantique_nu` | corps + structure + style + **table de base** | ablation : chaque `(atome, POS)` réalisé par la forme de base, sans ponctuation ni morphosyntaxe (squelette RSN seul) |

**Table de réalisation** : `construire_table_realisation(texte)` choisit, par `(atome, POS)`
et par clé à traits `(atome, POS, n=…;g=… ou m=…)`, la forme brute la plus fréquente parmi les
jetons **auto-tokenisables** dont le POS recalculé est stable ; elle complète les clés de base
manquantes par des mots du lexique V14 (même atome, même POS). Elle est sérialisable
(`table_serialisable` → clés `"atome|POS"` ou `"atome|POS|traits"`), rechargeable
(`charger_table`) et refusable (`FR_RSN_TABLE`). Dans le banc, elle est apprise sur
`data/livres_paralleles/germinal/fr.txt`, **hors banc**.

## 5. L'API et la CLI

```python
from tools.fr_rsn import analyser_fr, realiser_fr, analyser_structure_style

doc = analyser_fr(texte_fr)                 # dict RSN v0 étendu, validé par rsn_codec
sortie = realiser_fr(doc, "complet")        # texte exact
sortie = realiser_fr(doc, "semantique", table=table)
universel = analyser_structure_style(texte) # structure + style seuls, sans lexique français
```

```bash
python3 tools/fr_rsn.py --analyser TEXTE.txt --sortie DOC.rsn.json
python3 tools/fr_rsn.py --realiser DOC.rsn.json --mode complet --sortie TEXTE.txt
python3 tools/fr_rsn.py --construire-table TEXTE.txt --sortie TABLE.json
python3 tools/fr_rsn.py --realiser DOC.rsn.json --mode semantique --table TABLE.json
python3 tools/fr_rsn.py --mesurer --json reports/fr-rsn.json --work work/fr-rsn
```

Refus nommés (`RefusFrRSN.code`) : `FR_RSN_TEXTE`, `FR_RSN_LANGUE`, `FR_RSN_DOC` (RSN
invalide, hash faux), `FR_RSN_MODE`, `FR_RSN_STRUCTURE`, `FR_RSN_LINGUISTIQUE`,
`FR_RSN_TABLE`, `FR_RSN_CORPS`, `FR_RSN_CORPUS`, `FR_RSN_TRAIN`.

## 5 bis. Le codec compact

`encoder_compact(doc)` / `decoder_compact(blob)` enveloppent le JSON canonique dans
`FRRSNC1` : `magie "FRRSNC1" (7 o) || version 1 (1 o) || sha256(JSON canonique) (32 o) ||
LZMA(JSON canonique, preset 6)`. Le décodage vérifie magie, version, flux LZMA, empreinte,
JSON strict et `rsn_codec.verifier` ; il refuse nommément
`FR_RSN_COMPACT_MAGIC`, `FR_RSN_COMPACT_VERSION`, `FR_RSN_COMPACT_LZMA`,
`FR_RSN_COMPACT_SHA256`, `FR_RSN_COMPACT_JSON`, `FR_RSN_DOC`. CLI : `--compacter`,
`--decompacter`, `--mesurer-codec`. C'est un conteneur de stockage/transport exact, pas un
codec sémantique ; l'empreinte est une intégrité, pas une signature.

## 6. Frontières et extension à une autre langue

- **Universel** : `analyser_structure_style(texte)` n'importe ni lexique ni POS français ;
  il tourne tel quel sur l'anglais (voir la fiche).
- **Spécifique** : le pack français ajoute tokens/POS/atomes V14 et l'annotation standard.
  Un **pack** fournit les unités (forme, POS, atome/étiquette) ; la structure, le style et la
  réalisation typographique restent les mêmes.
- **`fr`** : POS `Heuristique._pos("fr")`, lexique V14 français consolidé (22 999 mots,
  `reports/lexique-v14-30k`), morphosyntaxe fermée française, table française (`germinal/fr.txt`).
- **`en`** : même moteur ; POS `Heuristique._pos("en")`, lexique V14 anglais du décomposeur
  Panini (`lexicon_en`, 7 542 mots, externe au dépôt), mots fermés anglais, traits anglais,
  table anglaise (`germinal/en.txt`). API : `analyser_en`, `construire_table_realisation_en`,
  `mesurer_en` ; CLI : `--analyser-en`, `--construire-table-en`, `--mesurer-en`. Le pack
  français n'est pas lu par le pack anglais.
- **Extension morphologique française (F7, opt-in)** : `extension_lexicale_fr="aucune"`
  par défaut (F1b/F1c/F2/T2 inchangés) ; `"morphologie"` essaie pluriel/féminin
  (`NOUN/ADJ`), adverbes `-ment`, conjugaisons (`VERB`), `-é/-ant` (`ADJ/VERB`) selon le
  POS heuristique et reprend le vecteur V14 exact de la base au lexique V14 (fermés
  exclus, base en `qu` refusée). CLI : `--extension-lex-fr {aucune,morphologie}`, banc :
  `tools/fr_rsn_lex_fr.py --evaluer`. Résultats : `reports/rapport-fr-rsn-lex-fr.md` et `reports/rapport-fr-rsn-lex-fr-bis.md`
  (T2 FR légèrement positif, F1b sémantique légèrement négatif et hash UDHR perdu → non
  activé par défaut ; F7-bis).
- **Extension lexicale anglaise (F4/F4-bis/F6)** : **`"morphologie"` est le défaut depuis
  F4-bis**, enrichi par la **dérivation F6 contrôlée par POS** : flexions (possessif,
  pluriel, passé, participe, adverbe) + dérivations noms (`-ness/-ity/-ment/-ation/-tion/-sion`)
  et adjectifs (`-ful/-less/-able/-ible/-ous/-ive/-al/-er/-est`) uniquement si le POS
  heuristique du mot observé correspond, puis vecteur V14 exact de la base au lexique
  (`aucune` désactive et redonne F2 48,75) ; `"morphologie+modele"` ajoute un ridge de
  n-grammes de caractères (dernier recours, signal faible, non retenu). CLI :
  `--extension-lex-en {aucune,morphologie,morphologie+modele}`, banc : `--mesurer-lex-en`.
  Résultats : `reports/rapport-fr-rsn-lex-en.md`, `reports/rapport-fr-rsn-lex-en-bis.md`
  et `reports/rapport-fr-rsn-lex-en-derivation.md`.
- **Ce que le modèle ne fait pas** : prédire le mot suivant, apprendre des poids, produire
  une traduction, ou reconstruire le lexique sans formes de contenu. Le mode `semantique`
  restaure la grammaire fermée et la ponctuation mais réalise les mots de contenu depuis une
  table `(atome, POS, traits)` de 103 entrées : c'est une **borne basse** mesurée, pas un
  générateur. `semantique_nu` isole le squelette `atome|POS`.
- **Limites de format** : l'extension `structure/style/linguistique` vit dans l'annotation
  (les lecteurs RSN v0 la tolèrent) ; le corps reste petit mais le JSON complet est plus
  gros que la source (ratio 14–24× sur le banc). Un codec binaire compact est un travail
  ultérieur.

## 7. Voir aussi

- [La fiche F0](../../reports/rapport-modele-fr-rsn.md) · [le JSON F0](../../reports/fr-rsn.json)
- [La fiche F1b](../../reports/rapport-modele-fr-rsn-v1.md) · [le JSON F1b](../../reports/fr-rsn-v1.json)
- [Le format RSN v0](format-rsn.md) · [les trois mondes](../theorie/trois-mondes.md)
- [Roadmap F](../pilotage/roadmap-fr-rsn.md) · [En-cours](../pilotage/en-cours.md)
- [`tools/fr_rsn.py`](../../tools/fr_rsn.py) · [`tools/tests/test_fr_rsn.py`](../../tools/tests/test_fr_rsn.py)
