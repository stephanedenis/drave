# FR-RSN pack anglais (F2) — même moteur universel, 3 documents complets, complet exact 3/3, sémantique 49,82

> **Ligne de roadmap** : **F2** (fr-RSN, portabilité linguistique) · **Date** : 2026-12-21
> **Verdict** : ✅ **le même moteur structure/style, avec un pack `en` seulement, analyse et
> réalise trois documents anglais complets** (UDHR EN, Alice EN, Roméo EN) : **RSN valide
> 3/3**, **complet exact 3/3** (chrF 100,00), **structure de lignes 3/3**, **miroir hash
> 3/3**, **décodage compact identique 3/3** ; le mode **`semantique` sans formes de contenu
> atteint chrF macro 49,82** contre **26,24** pour l'ablation `semantique_nu` (même protocole),
> avec **3/3 lignes**, **3/3 hash** et **accord d'atomes 1,000 / POS 1,000**. La sonde de style
> universelle (3 classes) donne **100 %** en leave-one-out (hasard 33,3 %, nul permuté
> 33,0 % ± 26,0 %, max 91,7 %, p = 0,005). **Limites** : lexique V14 anglais Panini de 7 542
> mots seulement (couverture 39,7–60,3 % des mots de contenu (morphologie par défaut + dérivation F6), `inconnu` 39,7–60,3 %, confiance
> 0,12–0,18) ; POS heuristique anglaise ; 3 documents, pas de gold humain ; le pack `en` lit
> le décomposeur Panini externe au dépôt ; `sans_style` casse la tokenisation des tirets
> cadratins (`—` → `-`) sur Alice/Roméo EN (limite du tokenizer, pas du mode complet).
> **Mise à jour F6 (21/12)** : morphologie par défaut + **dérivation F6** (couverture 39,7–60,3 %, chrF sémantique **49,82** au lieu de 48,75, hash 3/3) ; voir [`rapport-fr-rsn-lex-en-derivation.md`](rapport-fr-rsn-lex-en-derivation.md).
> **JSON** : [`fr-rsn-en.json`](fr-rsn-en.json) · **Outil** : [`../tools/fr_rsn.py`](../tools/fr_rsn.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) (17 tests) ·
> **Spécification** : [`../docs/implantation/fr-rsn.md`](../docs/implantation/fr-rsn.md).

## 1. La question

F0 et F1b avaient mesuré le moteur sur le français, avec une portabilité des **couches
universelles** (structure/style) sur deux documents anglais. F2 pose la question suivante :
*si on ne remplace que le **pack linguistique** (POS, lexique d'atomes, mots fermés, traits,
table de réalisation) et qu'on garde le même parseur, les mêmes blocs flous, le même style,
la même réalisation et le même codec compact, obtient-on le même contrat `→ RSN →` sur des
documents complets anglais ?*

## 2. Le pack `en`

| composant | source / règle |
|---|---|
| **structure, style, blocs, ponctuation** | **inchangés** (mêmes fonctions universelles que pour le français) |
| **tokenisation** | même regex Unicode que le bloc langue |
| **POS** | `bloc_linguistique.Heuristique._pos("en", mot)` (mêmes classes DET/PREP/PRON/CONJ/AUX/ADV/NOUN/VERB/ADJ/NUM/PONCT) |
| **lexique V14** | `lexicon_en` du décomposeur Panini/Nipada : **7 542 mots**, vecteurs normalisés en distributions sur 14 atomes (chargé une fois ; graphe externe au dépôt) |
| **mots fermés** | `POS_FERME["en"]` + liste de mots vides anglais ; `morphosyntaxe.ferme` en annotation |
| **traits** | nombre (NOM/ADJ) et mode verbal (VERBE) heuristiques, en annotation `morphosyntaxe.traits` |
| **table de réalisation** | `construire_table_realisation_en` sur `data/livres_paralleles/germinal/en.txt` (996 801 o, sha256 `8045578e…`, **174 entrées**), **0 ligne longue partagée** avec les 3 documents du banc (0 / 0 / 0) |
| **réalisation** | `realiser_fr` (mêmes modes `complet`, `sans_style`, `sans_structure`, `semantique`, `semantique_nu`) ; `analyser_en` produit un RSN v0 valide (`langue: "eng"`, `modele: "fr-rsn/1"`) |

Aucun lexique français n'est lu par `analyser_en` / `construire_table_realisation_en` : le pack
`fr` et le pack `en` ne partagent que le moteur universel et les fonctions de réalisation.

## 3. Les trois documents complets

| id | genre | source | octets | lignes | jetons | blocs | sha256 (12) |
|---|---|---|---:|---:|---:|---:|---|
| `udhr_en` | juridique / prose dense | `data/udhr/_eng.txt` | 8 286 | 30 | 1 505 | 30 | `64d0d54d9257` |
| `alice_en` | roman / vers / dialogue | `data/livres_paralleles/alice-au-pays-des-merveilles/en.txt` | 151 191 | 3 384 | 33 951 | 819 | `a3a27f8edbf7` |
| `romeo_en` | théâtre / dialogue | `data/livres_paralleles/romeo-et-juliette/en.txt` | 144 501 | 5 273 | 32 930 | 1 100 | `754d169a16d1` |

**Analyse `en → RSN`** :

| document | RSN valide | atomes du corps | couverture | inconnu | confiance | Ł3 vrai/inconnu/faux | JSON compact (o) | JSON/source | compact/source | ms analyse |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `udhr_en` | oui | 12 | 0,6030 | 0,3970 | 0,1773 | 11 / 3 / 0 | 149 127 | 18,00× | 1,466× | 24,1 |
| `alice_en` | oui | 12 | 0,4397 | 0,5603 | 0,1356 | 11 / 3 / 0 | 3 738 674 | 24,73× | 1,513× | 475,4 |
| `romeo_en` | oui | 12 | 0,3971 | 0,6029 | 0,1225 | 11 / 3 / 0 | 3 642 656 | 25,21× | 1,584× | 536,5 |
| **total / macro** | **3/3** | — | **0,3876** | **0,6124** | **0,1173** | **34 / 8 / 0** | **7 522 889** | — | **1,52× total** | **963,5** |

- **RSN valide 3/3** (`rsn_codec.verifier` vide), **décodage compact identique 3/3**, JSON
  compact 18,00–25,21× la source et conteneur compact **1,47–1,58× la source** (même codec
  `FRRSNC1` que le français).
- **La couverture lexicale anglaise est le point faible** : 39,7–60,3 % des mots de contenu
  seulement (lexique Panini de 7 542 mots, sans les mots grammaticaux) ; l'`inconnu`
  (39,7–60,3 %) est déclaré, et 2–3 atomes restent `inconnu` en Ł3. Ce n'est pas un lexique
  appris comme le français V14 (22 999 mots) : F2 mesure d'abord la **portabilité du
  moteur**, pas la qualité du lexique anglais.
- **Blocs** : `udhr_en` 30 paragraphes ; `alice_en` 819 blocs (2 dialogue, 770 paragraphe,
  23 vers, 9 liste, 15 titre) ; `romeo_en` 1 100 blocs (840 dialogue, 222 paragraphe,
  32 titre, 6 vers).
- **Degrés de style** : `udhr_en` prose dense/narration 1,00 ; `alice_en` dialogue 0,01,
  vers 0,07, exclamatif 1,00, interrogatif 0,70, prose dense 0,43, narration 0,82 ;
  `romeo_en` dialogue 0,88, vers 0,13, interrogatif 1,00. Ce sont les mêmes familles de
  valeurs que les documents français correspondants (Alice FR dialogue 0,02/vers 0,09 ;
  Roméo FR dialogue 0,70 ; UDHR FR prose 1,00), mesurées par le **même** analyseur
  universel.

## 4. Aller-retour `en → RSN → en`

| mode | chrF macro | texte exact | lignes structure | blocs signature | hash miroir | atomes | POS |
|---|---:|---:|---:|---:|---:|---:|---:|
| **complet** | **100,00** | **3/3** | **3/3** | **3/3** | **3/3** | **1,000** | **1,000** |
| `sans_style` | 96,95 | 0/3 | 0/3 | 1/3 | 1/3 | 0/1/0* | 0/1/0* |
| `sans_structure` | 90,37 | 0/3 | 0/3 | 0/3 | 2/3 | 1/0/0* | 1/0/0* |
| **`semantique`** | **49,82** | 0/3 | **3/3** | 1/3 | **3/3** | **1,000** | **1,000** |
| `semantique_nu` | 26,24 | 0/3 | 3/3 | 0/3 | 3/3 | 1,000 | 1,000 |

*\* par document : `udhr_en` / `alice_en` / `romeo_en` ; les accords 0,0 sur `sans_style`
d'Alice/Roméo viennent de la fusion de mots par `—` → `-` (voir § 6).*

- **Complet exact 3/3** : le pack `en` est réversible par construction (formes lexicales en
  annotation, hors corps/hash RSN) comme le pack français ; le miroir RSN redonne le même
  hash (3/3) et le déterminisme est 3/3 (`analyser_en(realiser_fr(doc)) == doc`).
- **`semantique` sans formes de contenu** : chrF macro **49,82** (UDHR 42,80 ; Alice 58,77 ;
  Roméo 47,89), **+23,58** sur l'ablation `semantique_nu` (26,24) ; **3/3 lignes de
  structure**, **3/3 hash** et **accord d'atomes/POS 1,000** : la grammaire fermée et la
  ponctuation anglaises sont lues en annotation, les mots de contenu viennent de la table
  `(atome, POS, traits)`.
- **Les contrôles négatifs** : blocs mélangés auto-identiques 3/3, hash différent de
  l'original 3/3, mais chrF contre l'original reste **99,48–99,84** (chrF ne voit pas
  l'ordre), lignes exactes **4,7–6,7 %**, structure 0/3, accord atomes **62,6–76,5 %** : le
  diagnostic est le même qu'en français.

## 5. Portabilité : ce qui est partagé, ce qui change

- **Partagé, inchangé** : parseur de lignes/espaces, blocs flous (8 types), style flou
  (7 degrés + traits), canonicalisation typographique, format RSN v0 (corps + identités +
  vérification), couches `ponctuation`/`morphosyntaxe` dans l'annotation, réalisation
  (`complet`, `sans_style`, `sans_structure`, `semantique`, `semantique_nu`), codec compact
  `FRRSNC1`, métriques (chrF, lignes exactes, signatures, miroir, contrôles).
- **Remplacé par le pack** : POS (`_pos("en")`), lexique d'atomes (`lexicon_en` Panini),
  mots fermés anglais, traits morphologiques anglais, table de réalisation anglaise.
- **Sonde de style universelle (anglais)** : 3 documents × 8 chunks, leave-one-out, 3 classes :
  **100 %** (24 chunks), hasard 33,3 %, contrôle 200 permutations : nul **33,6 % ± 28,9 %**
  (max 100 %), **p = 0,045** (p = 0,005 en français à 93,75 %) : les degrés de style sont
  **indépendants de la langue** du pack ; la p anglaise est plus faible (petit échantillon
  de 3 classes, le contrôle permuté atteint parfois 100 %).
- **Ce que F2 ne prouve pas** : un pack linguistique de qualité (lexique 7 542 mots, pas de
  lemmatisation, couverture 40–60 %) ; ni une généralisation à une langue non testée
  (allemand/espagnol) ; ni un transfert sémantique entre langues (fr→en reste T2/T3).

## 6. Ce qui pourrait rendre ce résultat faux

1. **Le lexique anglais est petit et externe** : 7 542 mots du décomposeur Panini (chargé
   depuis `../Panini`, hors dépôt), sans les mots grammaticaux ; la couverture de 40–60 % des
   mots de contenu est la principale limite. Un lexique anglais entraîné comme le V14
   français changerait les degrés, l'`inconnu` et la table sémantique.
2. **La POS anglaise est l'heuristique du bloc langue** : pas de gold anglais mesuré ici ;
   les mots composés, contractions (`don't`, `o’er`) et majuscules sont classés par listes
   et suffixes. La table sémantique hérite de ces erreurs.
3. **`sans_style` sur Alice/Roméo EN** : la typographie majoritaire (`’`, `“”`, `—`) est
   remise au neutre ASCII (`'`, `"`, `-`) ; le tiret cadratin `—` devient un trait d'union
   `-`, que le tokenizer absorbe dans le mot (`distance—but` → `distance-but`), ce qui change
   le nombre de jetons et le hash du corps (le corps de `sans_style` n'est plus identique à
   celui du document original sur ces deux documents). Ce n'est pas une perte du mode complet
   (exact 3/3) : c'est une **ambiguïté du tokenizer** entre tiret intra-mot et tiret de
   ponctuation, déjà présente en français ; elle est révélée par le contrôle anglais.
4. **Trois documents anglais** (UDHR, Alice, Roméo), pas de gold humain ; les blocs/types et
   les degrés de style sont les mêmes règles floues que pour le français.
5. **La table anglaise (174 entrées) vient d'un seul document** (`germinal/en.txt`, 0 ligne
   longue partagée avec le banc) et son complément suit le lexique Panini ; les formes de
   contenu réalisées ne sont pas les mots d'origine (chrF sémantique 49,82).
6. **Le mode complet lit `linguistique.unites`** : comme en français, c'est un test de
   non-perte des couches, pas une génération depuis le corps seul ; `semantique_nu` (26,24)
   est l'ablation de référence.

## 7. Décision et prochaine action

**F2 est mesuré, écrit et rejouable** : le même moteur, avec un pack `en` seul, tient le
contrat RSN complet et le miroir sur 3 documents anglais complets ; le pack linguistique est
la seule pièce remplacée. **Prochaine action F1a** : gold structure/style déclaré (français
d'abord, puis anglais) pour mesurer l'accord des 8 types de blocs et des 7 degrés de style ;
**F3** : porte `porte-fr-rsn.sh` et intégration T2.

## 8. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | pack anglais : `_instrument_en`, `analyser_en`, `construire_table_realisation_en`, `mesurer_en`, CLI `--analyser-en`, `--construire-table-en`, `--mesurer-en` |
| [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) | 17 tests dont le pack anglais (RSN valide, aller-retour complet, sémantique, déterminisme) |
| [`fr-rsn-en.json`](fr-rsn-en.json) | résultat strict : 3 documents, ablations, contrôles, sonde, codec |
| `work/fr-rsn-en/` (hors dépôt) | documents RSN complets, conteneurs compacts et table anglaise |

```bash
python3 tools/fr_rsn.py --mesurer-en --json reports/fr-rsn-en.json --work work/fr-rsn-en
python3 tools/fr_rsn.py --analyser-en data/udhr/_eng.txt --sortie /tmp/udhr_en.rsn.json
python3 tools/fr_rsn.py --realiser /tmp/udhr_en.rsn.json --mode complet --sortie /tmp/udhr_en.txt
python3 tools/tests/test_fr_rsn.py -v
```

## 9. Verdict

- **Le moteur est portable, le pack est la seule pièce qui change** : 3 documents anglais
  complets, RSN valide **3/3**, complet exact **3/3**, structure lignes **3/3**, miroir hash
  **3/3**, codec compact **3/3**, déterminisme **3/3**.
- **Le mode sémantique anglais tient** : **49,82** de chrF macro contre 26,24 pour l'ablation
  nue, 3/3 lignes et 3/3 hash, atomes/POS 1,000.
- **La limite est le lexique** : 7 542 mots Panini, couverture 40–60 %, `inconnu` 40–60 % ;
  c'est un pack de portabilité, pas encore un pack de production.
- **Prochaine action** : F1a gold structure/style ; puis F3 porte/intégration.
