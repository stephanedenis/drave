# FR-RSN — le modèle linguistique français en logique floue (CPU) : analyse fr→RSN→fr de documents complets

> **Ligne de roadmap** : **F0** (nouvelle ligne **F — fr-RSN**) · **Date** : 2026-12-21
> **Verdict** : ✅ **le modèle tourne sur CPU et l'aller-retour complet est exact sur 4 documents
> entiers** (juridique, roman/vers, théâtre, technique Markdown) : **chrF 100,00**, texte exact
> **4/4**, structure **4/4**, miroir RSN (hash du corps) **4/4**, RSN valide **4/4**, déterminisme
> **4/4**, en **1,42 s d'analyse** et **0,13 s de réalisation** pour 105 429 jetons au total.
> **Ablations** : sans style, chrF macro **99,37** (UDHR 97,59 ; indentation perdue : lignes
> exactes 92,3–96,3 % sur 3 documents) ; sans structure, chrF **85,93** mais signature de
> structure **0/4** et hash **0/4** ; **sémantique sans formes lexicales** (table
> `atome|POS` apprise sur `germinal/fr.txt`, hors banc), chrF **18,63** (13,66–21,67) mais
> **accord d'atomes 1,000**, POS **99,2–100 %**, structure de lignes **4/4**. Les couches
> **structure et style universelles** (sans lexique français) séparent les 4 documents :
> sonde leave-one-out **81,25 %** (hasard 25 %, nul permuté 26,16 % ± 16,97 %, p = 0,005),
> et tournent telles quelles sur deux documents **anglais** (Alice EN, Roméo EN). Le contrôle
> « blocs mélangés » montre que **chrF seul ne voit pas l'ordre des blocs** (99,56–99,85) :
> ce sont les métriques de structure, de lignes exactes (2,7–6,7 %) et de miroir RSN qui le
> voient (hash différent 4/4, accord d'atomes 55,0–73,2 %). **Limites** : 4 documents, un par
> genre ; pas de gold humain structure/style ; le mode complet est réversible par construction
> (annotation hors hash, test de non-perte) ; le mode sémantique est un squelette
> `atome|POS` sans contexte ni ponctuation ; la couverture lexicale V14 est de **50,7–71,9 %**.
> **JSON** : [`fr-rsn.json`](fr-rsn.json) · **Outil** : [`../tools/fr_rsn.py`](../tools/fr_rsn.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) (14 tests) ·
> **Spécification** : [`../docs/implantation/fr-rsn.md`](../docs/implantation/fr-rsn.md) ·
> **Roadmap** : [`../docs/pilotage/roadmap-fr-rsn.md`](../docs/pilotage/roadmap-fr-rsn.md).

## 1. Le mandat et ce que le modèle n'est pas

Le mandat du 21/12 : *« travaille sur un modèle linguistique fr-rsn en logique floue pour cpu »*,
précisé par l'humain : **pas de n-grammes**, analyser des **documents complets** `fr → RSN`,
puis réaliser `RSN → fr` et mesurer l'**aller-retour** ; traiter aussi les aspects qui **ne sont
pas propres au français** (structure du document, style) en plus de la couche linguistique.

Le modèle est donc un **analyseur/réalisateur documentaire déterministe en logique floue**,
sans réseau de neurones, sans n-gramme, sans réseau ni GPU. Il ne prédit pas le mot suivant ;
il extrait et recompose des couches typées. La RSN v0 (`tools/rsn_codec.py`) reste
l'autorité du corps exact : ses **six clés** et son hash ne changent pas. Les couches
nouvelles sont dans l'**annotation**, donc hors du hash et du produit.

## 2. Architecture en trois couches

| couche | portée | contenu et logique floue |
|---|---|---|
| **structure** | **universelle** (aucune donnée française) | lignes et espaces exacts ; blocs séparés par lignes vides (ou une ligne par paragraphe quand toutes sont terminales et longues) ; huit types **flous** — titre, paragraphe, vers, dialogue, liste, tableau, code, citation — par trapèzes d'appartenance, conjonction par **produit** (`tn_produit`), alternative par **max** (`tc_max`), défuzzification par **maximum** avec ordre de départage |
| **style** | **universelle** (traits de mise en page, ponctuation, rythme) | sept degrés flous — vers, dialogue, technique, prose dense, exclamatif, interrogatif, narration — et traits **réversibles** : apostrophe majoritaire (`’`/`'`), paire de guillemets (`«»`, `“”`, `""`), tiret, unité d'indentation ; les variantes rares restent littérales (exceptions) pour que le mode complet soit exact |
| **linguistique française** | pack `fr` | tokenisation regex Unicode identique au bloc langue ; POS par `bloc_linguistique.Heuristique._pos` ; mots de contenu hors 71 mots vides ; degrés V14 du lexique consolidé (`lexique-v14-30k`, sha256 `aaa505f7…`, 22 999 mots, 14 atomes) ; couverture, `inconnu`, confiance, statut Ł3 (τ_haut = **0,01**) ; unités de réalisation (forme canonique, POS, atome dominant, marques de style) |

**Corps RSN v0** : `atomes` = comptes des atomes dominants des mots de contenu couverts ;
`ordre` = un symbole par jeton (`·` pour fonction, inconnu, nombre, ponctuation, URL, emoji) ;
`niveaux` = POS par jeton ; produit de premiers et SHA-256 calculés par `rsn_codec.encoder`
et revérifiés par `rsn_codec.verifier`. **Annotation** : champs standard (`degres`,
`confiance`, `inconnu`, `couverture`, `langue`, `statut_l3`) + extension versionnée
`modele: "fr-rsn/0"`, `structure`, `style`, `linguistique` (`unites`). La spécification est
dans [`docs/implantation/fr-rsn.md`](../docs/implantation/fr-rsn.md).

**Réalisation `RSN → fr`** : quatre modes — `complet` (toutes les couches), `sans_style`
(traits neutres, indentation supprimée), `sans_structure` (jetons réalisés en une ligne),
`semantique` (**sans** `linguistique.unites` : chaque `(atome, POS)` du corps est réalisé par
la forme la plus fréquente de la table apprise sur `germinal/fr.txt`, hors banc).

## 3. Le banc et le dispositif

Quatre **documents complets**, un par genre, lus sans découpage :

| id | genre | source | octets | lignes | jetons | sha256 (12) |
|---|---|---|---:|---:|---:|---|
| `udhr_fr` | juridique / prose dense | `data/udhr/_fra.txt` | 9 734 | 30 | 1 746 | `60afb568319a` |
| `alice_fr` | roman / vers / dialogue | `data/livres_paralleles/alice-au-pays-des-merveilles/fr.txt` | 180 075 | 4 142 | 38 475 | `74bb4f85e41c` |
| `romeo_fr` | théâtre / dialogue | `data/livres_paralleles/romeo-et-juliette/fr.txt` | 240 768 | 5 395 | 52 451 | `dd8daf987fe0` |
| `format_rsn_md` | technique / Markdown structuré | `docs/implantation/format-rsn.md` | 16 854 | 259 | 4 757 | `eff282aaba40` |

**Table de réalisation** : `data/livres_paralleles/germinal/fr.txt` (1 054 417 o, sha256
`12a90967…`), **49 entrées** `atome|POS` (formes auto-tokenisables et POS stable, complément
déterministe par mots du lexique V14), construite en 3,37 s. **Chevauchement** avec le banc :
**0 ligne longue** (≥ 40 caractères) partagée avec chacun des 4 documents. Le lexique et les
outils sont ceux du dépôt (`lexique-v14-30k`, `rsn_codec`, `bloc_linguistique`,
`calibration_v14`), chargés une fois avant le chronométrage par document. CPU seulement
(40 cœurs visibles, un seul utilisé), **aucune graine aléatoire** dans le modèle. Les textes
sont lus par `Path.read_text(encoding="utf-8")`, qui normalise les fins de ligne (`\r\n` →
`\n`) : les octets et sha256 du tableau sont ceux du **texte lu**, pas du fichier brut
(écart de 2–4 Ko sur les deux livres Gutenberg).

## 4. Analyse `fr → RSN` : validité, annotation floue, coût

| document | RSN valide | jetons corps | atomes corps | couverture | inconnu | confiance | Ł3 vrai/inconnu/faux | ms analyse | octets RSN | ratio RSN/source |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| `udhr_fr` | oui | 1 746 | 4 | 0,7185 | 0,2815 | 0,1943 | 11 / 3 / 0 | 26,2 | 139 990 | 14,4 |
| `alice_fr` | oui | 38 475 | 7 | 0,5336 | 0,4664 | 0,1543 | 11 / 3 / 0 | 590,7 | 3 437 239 | 19,1 |
| `romeo_fr` | oui | 52 451 | 11 | 0,5436 | 0,4564 | 0,1585 | 11 / 3 / 0 | 741,3 | 4 599 448 | 19,1 |
| `format_rsn_md` | oui | 4 757 | 3 | 0,5070 | 0,4930 | 0,1414 | 11 / 3 / 0 | 63,7 | 398 155 | 23,6 |
| **total / macro** | **4/4** | **97 429** | — | **0,5757** | **0,4243** | **0,1621** | **44 / 12 / 0** | **1 422,0** | **8 574 832** | — |

- **La RSN est valide sur les 4 documents** (`rsn_codec.verifier` vide, corps/ordre/niveaux
  cohérents, produit et hash vérifiés). Le ratio RSN/source est **14,4–23,6×** : le JSON
  indenté qui porte les formes et les espaces n'est **pas** un compresseur, c'est une
  représentation analysable (limite nommée).
- **La couverture lexicale V14** est de 50,7–71,9 % des mots de contenu ; l'`inconnu` est
  déclaré, jamais tu. Le profil Ł3 est stable (11 `vrai`, 3 `inconnu`, 0 `faux`) parce que
  les 4 documents ont des mots hors lexique : aucune absence n'est certifiée `faux`.
- **Degrés de style** (document entier ; 0–1) et traits :

| document | vers | dialogue | technique | prose dense | exclamatif | interrogatif | narration | traits (apostrophe / guillemets / tiret / indentation) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `udhr_fr` | 0,00 | 0,00 | 0,00 | **1,00** | 0,00 | 0,00 | **1,00** | `’` / `""` / `-` / `""` |
| `alice_fr` | 0,09 | 0,39 | 0,00 | 0,23 | 0,69 | 0,51 | 0,30 | `'` / `""` / `-` / 2 espaces |
| `romeo_fr` | 0,03 | **0,71** | 0,00 | 0,11 | 0,78 | 0,73 | 0,07 | `'` / `«»` / `-` / 2 espaces |
| `format_rsn_md` | 0,00 | 0,10 | **1,00** | 0,30 | 0,08 | 0,00 | 0,00 | `'` / `""` / `-` / 2 espaces |

- **Blocs flous** : `udhr_fr` 30 paragraphes ; `alice_fr` 956 blocs (324 paragraphes,
  534 dialogues, 30 vers, 55 titres, 10 listes, 3 codes) ; `romeo_fr` 1 284 blocs
  (867 dialogues, 339 paragraphes, 67 titres, 10 vers, 1 code) ; `format_rsn_md` 43 blocs
  (10 titres, 18 paragraphes, 6 tableaux, 4 codes, 2 listes, 1 citation, 2 dialogues).
  Les types sont des **annotations floues**, pas un gold humain (limite).

## 5. Aller-retour `fr → RSN → fr` : quatre modes

Métriques par mode, agrégées sur les 4 documents (valeurs par document entre parenthèses) :

| mode | chrF macro | texte exact | lignes exactes | signature lignes | signature blocs | hash miroir | accord atomes | accord POS | écart style max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **complet** | **100,00** | **4/4** | **1,000** | **4/4** | **4/4** | **4/4** | **1,000** | **1,000** | **0,000** |
| `sans_style` | 99,37 | 0/4 | 0,367–0,963 | 1/4 | 3/4 | 4/4 | 1,000 | 1,000 | 0,000–0,006 |
| `sans_structure` | 85,93 | 0/4 | 0,000 | 0/4 | 0/4 | 0/4 | 0,000 | 0,000 | 0,000–0,931 |
| `semantique` | 18,63 | 0/4 | 0,000–0,258 | **4/4** | 0/4 | 1/4 | **1,000** | 0,992–1,000 | 0,000–1,000 |

Par document, chrF des quatre modes :

| document | complet | sans style | sans structure | sémantique |
|---|---:|---:|---:|---:|
| `udhr_fr` | 100,00 | 97,59 | 93,92 | 21,67 |
| `alice_fr` | 100,00 | 100,00 | 88,10 | 20,49 |
| `romeo_fr` | 100,00 | 99,90 | 87,10 | 18,71 |
| `format_rsn_md` | 100,00 | 100,00 | 74,58 | 13,66 |

**Lecture.**

1. **Le mode complet est exact** sur les 4 documents, et le miroir RSN est identique
   (même hash, mêmes degrés, même structure, mêmes traits) : les couches sont réversibles
   sans perte. C'est un test de **non-perte**, pas une compréhension sémantique.
2. **Le style porte la typographie et l'indentation** : sans style, l'UDHR perd ses
   apostrophes (`’` → `'`, chrF 97,59) et 3 documents perdent leur indentation (lignes
   exactes 92,3–96,3 % ; signature de lignes 1/4). Le **corps RSN et son hash restent
   identiques (4/4)** : la typographie est bien hors du corps.
3. **La structure porte la mise en page** : sans structure, le texte reste lisible
   (chrF 85,93) mais la signature de lignes et de blocs est perdue (0/4), les lignes exactes
   sont 0, et le miroir RSN change (0/4) car la tokenisation des élisions se casse en une
   seule ligne. **chrF seul aurait laissé croire que la structure n'a pas d'importance.**
4. **Le squelette sémantique seul** (sans formes lexicales) conserve **les lignes 4/4**,
   **les atomes 1,000** et **99,2–100 % des POS**, mais pas les mots (chrF 18,63) ni les
   blocs (0/4 : la ponctuation réalisée est majoritairement `,`, donc les marqueurs Markdown
   disparaissent). Le mode sémantique mesure la **perte lexicale** de la RSN, pas une
   génération libre ; 1/4 conserve le hash exact (UDHR, où la table couvre tous les jetons).

## 6. Structure et style : ce qui n'est pas propre au français

- **Sonde de style universelle** : 4 documents × 8 chunks, validation croisée
  **leave-one-out** par centroïde (les 7 degrés flous seuls) : **81,25 %** de justesse
  (32 chunks), hasard 25 %, contrôle par **200 permutations** des étiquettes :
  nul **26,16 % ± 16,97 %** (max 71,88 %), **p = 0,005**. Les degrés moyens par document
  reproduisent les genres (UDHR prose dense/narration 1,00 ; Roméo dialogue 0,71 ;
  Alice dialogue 0,39, vers 0,09, exclamatif/interrogatif 0,69/0,51 ; Markdown technique
  1,00). Limite : sonde fermée sur les 4 documents, chunks issus des mêmes documents.
- **Portabilité des couches universelles** (structure+style, **aucun lexique ni POS
  français**) sur deux documents anglais complets :

| document EN | octets | lignes | jetons | blocs | types de blocs principaux | degrés de style (vers / dialogue / technique / prose dense / excl. / interr. / narr.) |
|---|---:|---:|---:|---:|---|---|
| `alice_en` | 151 191 | 3 384 | 33 951 | 819 | 582 dialogue, 206 paragraphe, 17 vers, 9 liste | 0,07 / 0,50 / 0,00 / 0,22 / 1,00 / 0,70 / 0,22 |
| `romeo_en` | 144 501 | 5 273 | 32 930 | 1 100 | 841 dialogue, 240 paragraphe, 13 titre, 6 vers | 0,13 / 0,87 / 0,00 / 0,00 / 0,58 / 1,00 / 0,01 |

  L'analyse universelle ne charge ni lexique français ni POS ; le pack linguistique français
  est la seule partie spécifique. Un pack `en` ou `de` est le prochain test de généralisation.

## 7. Contrôles négatifs

| contrôle | résultat |
|---|---|
| **copie source** (plafond trivial) | chrF 100,00, texte exact, lignes exactes 1,000 — ce n'est pas le modèle |
| **sortie vide** | chrF 0,00, lignes exactes 0,000, structure non identique |
| **blocs mélangés** source → analysé → réalisé | **auto-identique 4/4** et RSN valide 4/4 (le modèle reste fidèle à la source mélangée) ; comparé à la source **originale** : chrF 99,56–99,85 mais lignes exactes **2,7–6,7 %**, signature de lignes 0/4, **hash différent 4/4**, accord d'atomes **55,0–73,2 %** → l'ordre est vu par la structure et le miroir, **pas par chrF** |
| **ablation style** | traits changés (4/4), hash du corps conservé (4/4), indentation perdue sur 3 documents |
| **ablation structure** | signature de lignes 0/4, hash 0/4, tokenisation des élisions cassée |
| **mode sémantique sans formes** | fonctionne avec `linguistique` retiré ; ne lit pas les formes lexicales ; 4/4 lignes, 1,000 atomes, POS ≥ 0,992 |
| **déterminisme** | analyse et ré-analyse du complete : document RSN **identique 4/4**, JSON strict relu (`allow_nan=False`, sans NaN/Infinity) |
| **refus nommés** | `FR_RSN_DOC` (hash faux), `FR_RSN_MODE`, `FR_RSN_STRUCTURE`, `FR_RSN_LINGUISTIQUE`, `FR_RSN_TABLE`, `FR_RSN_TEXTE`, `FR_RSN_LANGUE` — testés (14 tests) |

## 8. Ce qui pourrait rendre ce résultat faux

1. **Quatre documents, un par genre** : le banc est volontairement hétérogène mais minuscule
   (4 documents, 105 429 jetons). Les chiffres décrivent ces documents, pas « le français ».
2. **Le mode complet est réversible par construction** : les formes lexicales sont dans
   l'annotation (hors hash), et les traits de style canonisent la majorité typographique.
   L'exactitude prouve que les couches sont **complètes et rejouables**, pas que le modèle
   comprend le sens ; le mode `semantique` est là pour mesurer la perte quand on retire
   ces formes.
3. **Pas de gold humain pour la structure et le style** : les huit types de blocs et les sept
   degrés de style sont des règles floues écrites par l'agent ; les degrés sont plausibles
   (et séparent les genres avec p = 0,005), mais ils ne sont pas validés contre une
   annotation humaine. Un type `vers` peut manquer (Roméo FR en prose traduite est classé
   dialogue, pas vers) et `dialogue` absorbe des paragraphes à citations.
4. **chrF est presque aveugle à l'ordre des blocs** : le contrôle « blocs mélangés » donne
   99,56–99,85 de chrF contre l'original tout en détruisant l'ordre. La métrique retenue
   est donc **un quintuplet** (chrF + lignes exactes + signature de structure + miroir RSN
   + style) ; chrF seul serait trompeur.
5. **Mode sémantique pauvre par construction** : la table `atome|POS → forme` (49 entrées)
   ignore le contexte, la morphologie et la ponctuation ; elle réalise tous les signes de
   ponctuation par le plus fréquent (`,`) et ne conserve donc pas les marqueurs Markdown ni
   les types de blocs (0/4). Les atomes restent à 1,000 parce que la forme choisie a le même
   atome dominant ; ce n'est pas une preuve de qualité linguistique.
6. **Couverture lexicale V14 de 50,7–71,9 %** : les mots hors lexique (souvent des formes
   fléchies ou rares) sont `·` dans le corps et `inconnu` dans l'annotation. Le modèle
   hérite du biais du lexique (sous-titres) et de la quantification float16.
7. **La table de réalisation vient d'un seul document** (`germinal/fr.txt`, 1,05 Mo) ; il
   n'y a **0 ligne longue partagée** avec le banc, mais le lexique V14 a vu OpenSubtitles
   (autre corpus). La table couvre les clés manquantes avec des mots du lexique V14, pas
   avec des formes vues dans le document de test.
8. **Sonde de style fermée** : 4 classes, 8 chunks par document, chunks issus des mêmes
   documents que leur centroïde ; la généralisation à un document/genre inconnu n'est pas
   testée. Le contrôle permuté est petit (200 tirages) et sa variance est large
   (écart-type 0,17).
9. **Coût et taille** : 1,42 s d'analyse + 0,13 s de réalisation pour 105 k jetons sur cette
   machine (un cœur), mais les documents RSN complets pèsent **8,6 Mo** (ratio 14–24× la
   source) ; ce n'est pas un format compressé. Les temps sont une mesure unique, sans
   répétition ni IC.
10. **Portabilité limitée aux couches universelles** : seules structure et style ont tourné
    sur l'anglais ; il n'existe pas encore de pack linguistique `en`/`de` ni de test de
    `fr → RSN → en` (c'est le T2/T3 de la traduction, hors de F0).

## 9. Décision et prochaine action

**F0 est mesuré, écrit et rejouable** : le modèle fr-RSN existe, avec une API CLI
(`--analyser`, `--realiser`, `--construire-table`, `--mesurer`), 14 tests, un JSON strict,
une spécification et une page roadmap. Il fixe le **contrat de couches** (structure/style
universels, pack linguistique français, annotation floue, corps RSN v0 inchangé) et un
**banc d'aller-retour** avec ses contrôles.

**Prochaine action (F1)** : ajouter un **gold humain ou semi-humain** de types de blocs et de
degrés de style sur les 4 documents (ou sur un échantillon stratifié) et améliorer le mode
`sémantique` (table conditionnée par rôle/contexte/morphologie, ponctuation par type de
bloc) ; en parallèle, tester la **portabilité linguistique** en ajoutant un pack `en` au
même moteur universel, puis seulement ensuite brancher le pack `fr-RSN` dans le chantier T
(modules langue de traduction). Candidat porte : `porte-fr-rsn.sh` (analyse/realisation CLI,
JSON strict, refus nommés, contrôles blocs mélangés/vide/copie).

## 10. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | modèle : couches universelles, pack français, réalisation, table, banc, CLI |
| [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) | 14 tests (flou, structure/style, RSN, aller-retour, ablations, refus, déterminisme, sonde) |
| [`fr-rsn.json`](fr-rsn.json) | résultat strict : documents, ablations, contrôles, sonde, portabilité |
| [`../docs/implantation/fr-rsn.md`](../docs/implantation/fr-rsn.md) | spécification des couches et de l'extension d'annotation |
| [`../docs/pilotage/roadmap-fr-rsn.md`](../docs/pilotage/roadmap-fr-rsn.md) | programme F (F0 fait, F1 suivante) |
| `work/fr-rsn/` (hors dépôt) | `udhr_fr.rsn.json`, `alice_fr.rsn.json`, `romeo_fr.rsn.json`, `format_rsn_md.rsn.json`, `table-realisation.json` |

Reproduction :

```bash
python3 tools/fr_rsn.py --mesurer --json reports/fr-rsn.json --work work/fr-rsn
python3 tools/tests/test_fr_rsn.py -v
python3 tools/fr_rsn.py --analyser data/udhr/_fra.txt --sortie /tmp/udhr.rsn.json
python3 tools/fr_rsn.py --realiser /tmp/udhr.rsn.json --mode complet --sortie /tmp/udhr.txt
cmp -s data/udhr/_fra.txt /tmp/udhr.txt && echo exact
```

## 11. Verdict

- **Le modèle fr-RSN tient sur CPU** : 4 documents complets, RSN v0 valide **4/4**, aller-retour
  complet exact **4/4** (chrF 100,00), déterminisme **4/4**, 14 tests verts.
- **Les couches universelles sont réelles** : structure et style séparent les 4 documents
  (sonde LOO **81,25 %**, p = 0,005) et fonctionnent sans pack français sur deux documents
  anglais ; elles sont distinctes de la couche linguistique (corps/hash préservé sous
  ablation de style).
- **La perte est mesurée** : sans structure, chrF reste 85,93 mais la structure et le hash
  tombent à 0/4 ; sans formes lexicales, le squelette garde les lignes 4/4 et les atomes
  1,000 pour un chrF de 18,63. **chrF seul ne suffit pas** : le contrôle « blocs mélangés »
  le montre (99,56–99,85 contre un ordre détruit).
- **Prochaine action** : F1 — gold humain structure/style et réalisation sémantique
  contextuelle, puis pack `en` pour la portabilité linguistique.
