# Inventaire Panini V14 — 26 signatures B1 et 21 langues du corpus commun

> **Date** : 2026-12-17 · **Lignes** : R0.7 (bloc L) / B1 (signatures externes) · **Dépôt lu** :
> `../Panini` en **lecture seule stricte** (aucune écriture, aucun `git add/commit/push`, aucun
> test Panini exécuté).
>
> **Livrables** : ce fichier · [`inventaire-panini-v14.json`](inventaire-panini-v14.json)
> (inventaire détaillé, SHA-256 de tous les fichiers candidats, questions, contrôles).
>
> **En trois minutes.** (1) La liste canonique des **26 textes B1** n'est pas dans Panini : elle
> vit côté Drave dans [`panini-manifeste.json`](panini-manifeste.json). Les 26 sources sont
> présentes dans Panini avec SHA-256 conforme (26/26), et **0/26** n'a de signature avec
> l'instrument de référence B1 (`analytic_sigs_v1.json` / `sign_analytic`). **26/26** ont
> cependant une signature V14 dans **d'autres** artefacts Panini : 23/26 dans
> `signed_corpus_v271_merged.json` (lexicon_version v14) et 3/26 dans le graphe v35 — mais ces
> instruments sont **différents** (cosinus 0,29–0,84 avec `analytic_sigs_v1` sur 30 œuvres
> communes) et ne doivent pas être mélangés sans calibration. (2) La liste canonique des
> **21 langues** vit côté Drave dans [`corpus-commun.json`](corpus-commun.json) ; Panini a le
> texte UDHR article 1 pour 21/21 langues dans `udhr_corpus.json`, mais **0/21** signature V14
> de langue (vecteur 14 atomes) et un lexique canonique réduit à l'anglais. (3) Décisions
> humaines : Q-P14-1 à Q-P14-7 (§6) ; recommandation : **déclarer les deux listes canoniques
> dans Panini (ou un manifeste partagé), puis produire des JSON immuables signés par Panini**,
> Drave ne référençant que ces artefacts.

## 1. Périmètre, méthode, lecture seule

- **Lus** : `../Panini/ECOSYSTEME.md`, `docs/`, `research/data/`, `research/spec/`,
  `research/src/nipada/`, `research/nipada/falsification/`, `research/nipada/corpus/`,
  `research/philosophy-theory/`, journaux récents.
- **Méthode** : lecture Python/JSON des artefacts, `grep` borné aux fichiers `md/json/py` de
  moins de 500 Ko (hors `.git`, `.venv`, caches, corpus de Wikipédia), recherche par noms de
  fichiers (`*v14*`, `*sig*`, `*lexic*`, `*lang*`) ; aucune lecture de fichiers énormes en
  grep. Les comptages et SHA-256 sont recalculés, pas repris d'un rapport antérieur.
- **État git lu (lecture seule)** : Panini hôte HEAD `2f9860f38489e4853688c52f4051507b9aaed1b5`
  (2026-12-11), research HEAD `f2f790de131c94bfc85d9113a163358674c59a3f` (2026-12-13).
  Aucune écriture n'a été faite dans Panini ; les SHA-256 des fichiers cités sont dans le JSON.
- **Recherche « 26 signatures / 21 langues »** : aucun fichier Panini ne porte ces deux demandes
  comme listes canoniques ; `26 signatures` n'y apparaît pas et `21 langues` n'y désigne pas le
  corpus commun Drave (les occurrences « 21 langues » des journaux Panini concernent un autre
  test historique §128/§146).

## 2. Le canon V14 (ce qui existe)

| élément | source Panini | format | remarque |
|---|---|---|---|
| **Liste canonique (ordre)** | `research/src/nipada/core/hardware_mapping.py`, `V14_ATOMS` | Python `list[str]` de 14 | `ÊTRE, DIFFÉRENCE, RAPPORT, ORIENTATION, SUJET, TEMPS, MODALITÉ, NOMBRE, ESPACE, OPÉRATION, FONCTION, STRUCTURE, SYMÉTRIE, ÉQUATION` |
| **Sémantique / symboles** | `research/philosophy-theory/GRILLE_ABLATION_V14_v0.1.md` | Markdown | rôle, nombre premier, prédiction d'ablation |
| **Extracteur de référence B1** | `research/src/nipada/signing/analytical_projection.py` (`sign_analytic`) | Python | WordNet/supersenses → V14 ; nécessite le venv Panini (NLTK/WordNet) |
| **Règle de validité** | `tools/panini_signatures_26.py` (côté Drave) / `reports/panini-manifeste.json` | JSON | 14 clés exactes, flottants ≥ 0, somme = 1 ± 1e-6 |

### Fichiers clés et empreintes

| fichier (relatif à `../Panini`) | octets | SHA-256 |
|---|---:|---|
| `research/src/nipada/core/hardware_mapping.py` | 27 304 | `89165fa33e5c5fd6ffcd419fed30e52d57a34ef46fa180bccc868a1bc3b3424f` |
| `research/src/nipada/signing/analytical_projection.py` | 4 040 | `30b22eb97a8c8648be2ca20935c73526ddcf101a7f7b16dfcb31444f0ef1777f` |
| `research/nipada/falsification/analytic_sigs_v1.json` | 22 381 | `8aa9c1d50d89e4dc13a8b9bdbf0ae77d4e5a6da4bed00ecd126284f0f7a5519e` |
| `research/nipada/corpus/signed_corpus_v271_merged.json` | 8 792 812 | `b51c3e7264719e6deb94c8dce4a40c501e6c2261d3a7fb5354f4520a439d50f1` |
| `research/nipada/falsification/nipada_v334_graph_v35.json` | 3 247 193 | `9ddf050aa1699a3c345c6b9e8ad973b8096d6003219b069dd6a6f51489793cfe` |
| `research/data/v14_lexicon_enriched.json` (≡ `research/spec/lexicon_enriched.json`) | 3 869 584 | `4cc1b9d9ebc8bc58e3182a5f0238053b49cba1cafd64dc3b3fbd5f2d6e8d5b21` |
| `research/src/nipada/compute/v14_lexicons_enriched.json` | 20 563 | `3a1e24d6cd002a82f431765a0a28e9220b1c218fecf1bd08b36fa6fa949a7fed` |
| `research/data/udhr_corpus.json` | 235 085 | `531bc75c4d926cabc477165a6c7cd1ea70869ee0aa82d203053f30676d9cf190` |
| `research/data/udhr_decomposed_v14.json` | 2 409 | `8f38ebea9fb97631d7e2f2d27726e16bc5900cf5903daba760ca34733205e04a` |
| `research/data/udhr_convergence_v14.json` | 6 045 | `2625911da45a9ac7811b9ec020ff0ba48b564b504d8be8d97248adf50bf28ee2` |
| `research/nipada/falsification/pairs334_axes_v1.json` | 203 783 | `8de7a6797d5316293bd29c3e5ac070d2ef5582acdeb96b286397237540528777` |

Le JSON donne les 30 fichiers candidats avec taille, SHA-256 et couverture.

## 3. Les 26 signatures B1

### 3.1 La demande

Source : [`rapport-protocole-date.md`](rapport-protocole-date.md),
[`panini-manifeste.json`](panini-manifeste.json) (W4, 2026-11-15) et
[`protocole-date.json`](protocole-date.json) (B1). Le protocole gèle **60 paires / 59 textes** ;
**33 textes** ont déjà une signature dans `analytic_sigs_v1.json`, **26** n'en ont pas. Le
manifeste demande à Panini de signer ces 26 textes avec le **même extracteur** `sign_analytic`
et de calibrer sur les 44 signatures de référence. L'outil Drave est
[`tools/panini_signatures_26.py`](../tools/panini_signatures_26.py) ; la commande prévue est
`cd ../Panini/research && .venv/bin/python ../../Qtrinet/tools/panini_signatures_26.py
--manifeste ../../Qtrinet/reports/panini-manifeste.json --sortie /tmp/panini-v14-26.json`.

### 3.2 Ce qui existe, ce qui manque

| question | constat | preuve |
|---|---|---|
| Les 26 sources existent-elles côté Panini ? | **26/26 oui**, SHA-256 conformes au manifeste | `research/nipada/corpus/_cache/sources/<id>.txt` (102 fichiers `.txt` au total) |
| Les 26 signatures sont-elles dans l'instrument B1 `analytic_sigs_v1.json` ? | **0/26** | `analytic_sigs_v1.json` = 44 œuvres, intersecté avec les 26 = ∅ ; fichier inchangé (mtime 2026-10-18) |
| Existent-elles dans d'autres artefacts Panini ? | **26/26** : **23/26** dans `signed_corpus_v271_merged.json` (2026-05-07, `lexicon_version=v14`) ; **3/26** (`miller_1956`, `plato_euthyphro_jowett`, `zadeh_1965`) dans `nipada_v334_graph_v35.json` | voir tableau §3.3 |
| Les instruments sont-ils interchangeables ? | **Non** : `v271 ∩ analytic_sigs_v1` = 30 œuvres, cosinus **0,290–0,837** (moyenne 0,632) ; `v271 ∩ graph_v35` = 8 œuvres, cosinus 1,0 ; `graph_v35 ∩ analytic_sigs_v1` = 11 œuvres, cosinus **0,420–0,825** (moyenne 0,721, chiffre W4) | calculs dans le JSON, `constat.difference_instruments` |
| Doublons / textes courts ? | **5 groupes** de sources byte-identiques (10 textes) ; `daodejing` et `zhuangzi` identiques à `qiwulun` (déjà dans `analytic_sigs_v1`) → **21 vecteurs distincts, 20 nouveaux** ; **3 textes < 300 mots** : `epicurus_letters` 84, `sextus_pyrrho` 42, `zadeh_1965` 278 | manifeste + SHA-256 recalculés |
| Calibration W4 | **42/44** seulement : échecs **`bengio_2003`** (cos 0,9678, L2 0,1053) et **`mengzi`** (cos 0,9891, L2 0,0500) ; seuil cos ≥ 0,99 ou L2 ≤ 0,01 | `panini-manifeste.json`, `calibration.mesure` |
| Fichier de sortie `/tmp/panini-v14-26.json` | **absent** | aucune livraison Panini trouvée |

**Manques pour « 26 signatures »** : (a) la liste canonique des 26 n'est pas dans Panini (elle
vit dans `reports/panini-manifeste.json` côté Drave) ; (b) 0/26 signature au format B1 avec
`sign_analytic` ; (c) calibration 44/44 non obtenue (2 échecs) ; (d) sortie absente.

### 3.3 Les 26 textes, un par un

`analytic44` = présence dans `analytic_sigs_v1.json` (instrument B1) ; `v271` = présence dans
`signed_corpus_v271_merged.json` (instrument lexicon_version v14) ; `graphe_v35` = présence de
`v14_signature` dans `nipada_v334_graph_v35.json` (instrument graphe). **Aucune colonne
« instrument B1 » n'est à oui** : la colonne `analytic44` est `non` pour les 26.

| # | texte | année | langue | famille | mots | source OK | analytic44 | v271 | graphe_v35 | note |
|---:|---|---:|---|---|---:|---|---|---|---|---|
| 01 | `apastamba_grhya_sutra` | -400 | san | INDIAN | 770 | oui | non | oui | non | doublon: hiranyakesi_grhya_sutra |
| 02 | `baudhayana_dharmasutra` | -400 | san | INDIAN | 626 | oui | non | oui | non | doublon: vasistha_dharmasutra |
| 03 | `brihadaranyaka_upanishad` | -700 | san | INDIAN | 596 | oui | non | oui | non |  |
| 04 | `burnet_early_greek_philosophy` | 1930 | en | GRECO | 79972 | oui | non | oui | non |  |
| 05 | `chandogya_upanishad` | -700 | san | INDIAN | 890 | oui | non | oui | non | doublon: isa_upanishad |
| 06 | `daodejing` | -350 | lzh | CHINESE | 788 | oui | non | oui | non | doublon: qiwulun, zhuangzi; dérivable via qiwulun |
| 07 | `epicurus_letters` | -300 | grc | GRECO | 84 | oui | non | oui | oui | <300 mots |
| 08 | `hiranyakesi_grhya_sutra` | -400 | san | INDIAN | 770 | oui | non | oui | non | doublon: apastamba_grhya_sutra |
| 09 | `holbach_systeme_en` | 1770 | eng | EUROPE_MODERN | 123805 | oui | non | oui | oui |  |
| 10 | `hume_dialogues_nhr` | 1779 | eng | EUROPE_MODERN | 39012 | oui | non | oui | oui |  |
| 11 | `ingersoll_works` | 1879 | eng | EUROPE_MODERN | 98782 | oui | non | oui | oui |  |
| 12 | `isa_upanishad` | -500 | san | INDIAN | 890 | oui | non | oui | non | doublon: chandogya_upanishad |
| 13 | `liji` | -300 | lzh | CHINESE | 680 | oui | non | oui | non |  |
| 14 | `lucretius_drn` | -55 | eng | GRECO | 1555 | oui | non | oui | oui |  |
| 15 | `mandukya_upanishad` | -300 | san | INDIAN | 1343 | oui | non | oui | non |  |
| 16 | `miller_1956` | 1956 | eng | COGNITIVE_SCIENCE | 8883 | oui | non | non | oui |  |
| 17 | `paraskara_grhya_sutra` | -400 | san | INDIAN | 848 | oui | non | oui | non | doublon: sankhayana_grhya_sutra |
| 18 | `plato_crito` | -399 | grc | GRECO | 5398 | oui | non | oui | non |  |
| 19 | `plato_euthyphro_jowett` | -399 | grc | GRECO | 12242 | oui | non | non | oui |  |
| 20 | `sankhayana_grhya_sutra` | -400 | san | INDIAN | 848 | oui | non | oui | non | doublon: paraskara_grhya_sutra |
| 21 | `sextus_pyrrho` | 190 | grc | GRECO | 42 | oui | non | oui | oui | <300 mots |
| 22 | `vasistha_dharmasutra` | -400 | san | INDIAN | 626 | oui | non | oui | non | doublon: baudhayana_dharmasutra |
| 23 | `xiaojing` | -300 | lzh | CHINESE | 908 | oui | non | oui | non |  |
| 24 | `yueji` | -200 | lzh | CHINESE | 1166 | oui | non | oui | non |  |
| 25 | `zadeh_1965` | 1965 | eng | FORMAL_LOGIC | 278 | oui | non | non | oui | <300 mots |
| 26 | `zhuangzi` | -300 | lzh | CHINESE | 788 | oui | non | oui | non | doublon: daodejing, qiwulun; dérivable via qiwulun |

Détail supplémentaire : dans `signed_corpus_v271_merged.json`, trois entrées (`liji`,
`lucretius_drn`, `yueji`) n'ont pas de `local_id` mais un `graph_node_id` (même identifiant) ;
elles ont bien une signature 14 atomes.

## 4. Les 21 langues du corpus commun (L)

### 4.1 Ce qui existe, ce qui manque

Source de la liste : [`corpus-commun.json`](corpus-commun.json) — 21 textes (20 langues
stratifiées dans 5 familles + le français pivot), 10 écritures, article 1 de la DUDH, 2 phrases
par texte, validé le 2026-11-07.

| ressource Panini | couverture des 21 langues | détail |
|---|---:|---|
| **Texte UDHR article 1** (`research/data/udhr_corpus.json`, 532 langues) | **21/21** | identiques après la normalisation du corpus commun (rapport J2.2) ; contrôle NFC+espaces simple : 19/21 (écarts de séparation de phrases sur `udhr_cmn_hant` et `udhr_amh`) |
| **Étiquettes famille/branche/tradition** | **15/21** | 6 « Other » : `ewe`, `fuf`, `mly_arab`, `cnh`, `ctd`, `arb` (les 6 sont hors indo-européen) |
| **`LANG_TREE` / `lang_distance`** (`language_genealogy.py`, 29 langues) | **5/21** | `eng`, `fra`, `ell`, `hin`, `heb` ; 200/210 paires à « inconnu » (chiffre J3.2) |
| **Signature V14 de langue (14 atomes)** | **0/21** | **aucun** artefact Panini ne fournit un vecteur 14 atomes par langue pour ces 21 |
| `udhr_decomposed_v14.json` (11 langues) | **3/21** | `eng` 21/30, `fra` 10/34, `ind` 3/26 ; **couverture de mots seulement**, pas de vecteur 14 |
| `udhr_convergence_v14.json` (4 langues, sigs par mot) | **1/21** | `eng` seulement (19 mots) ; `cat`, `dan`, `nld` hors des 21 ; pas d'agrégat langue |
| Lexique V14 canonique `v14_lexicon_enriched.json` (data ≡ spec) | **1/21** | **en seule** (14 atomes, 203 632 mots) |
| Lexique V14 réduit `v14_lexicons_enriched.json` (calcul) | **2/21** | `en`/`fr`/`de` (14 atomes, 420 mots/langue) |
| `multilingual_lexicon.py` (7 langues intégrées) | **1/21** en correspondance exacte | `FRA, DEU, LAT, GRC, SAN, PLI, LZH` ; seul `fra` est dans les 21 (les autres sont des codes/langues voisins) ; `eng` vient d'un autre lexique du pipeline |
| `expand_udhr_lexicon.py` (script, 8 langues cibles) | **2/21** | `eng`, `fra` (cible `eng/fra/deu/lat/ita/spa/nld/grc`) ; le graphe `ontowave_graph_udhr_v14.json` (33,2 Mo, 25 343 nœuds, 16 536 avec `v14`) n'a **aucun nœud de langue** ni signature de langue |
| `signed_corpus_v295_multilingual.json` + `v303` (37 docs) | **2/21** en langues présentes | `eng` 31, `fra` 4, `deu` 2 (documents hors DUDH ; pas de signature agrégée de langue) |

**Manques pour « 21 langues »** : **0/21** signature V14 de langue (manque 21/21) ;
**pas de protocole de signature de langue** déclaré (corpus exact, tokenisation, normalisation,
seuil, gestion de l'inconnu) ; **lexiques V14 pour 21 langues absents** (seule l'anglais a le
lexique canonique ; 19 langues sans lexique canonique) ; **6/21** étiquettes de famille absentes
et **16/21** absentes de `LANG_TREE` ; **liste canonique des 21 absente de Panini**.

### 4.2 Les 21 langues, une par une

`decomp. V14` = mots couverts dans `udhr_decomposed_v14.json` (pas une signature) ;
`conv. V14` = nombre de mots avec signature dans `udhr_convergence_v14.json` ;
`lexique réduit` = `v14_lexicons_enriched.json` (`en/fr/de`) ; `lexique canon.` =
`v14_lexicon_enriched.json` (data/spec, `en` seul). **La dernière colonne est `non` pour les 21.**

| id texte | iso3 | langue | script | famille Drave | clé Panini | famille Panini | LANG_TREE | decomp. V14 | conv. V14 | lexique réduit | lexique canon. | signature langue V14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `udhr_eng` | eng | English | Latn | Indo-European | `eng` | Indo-European | oui | 21/30 | 19 mots | oui | oui | non |
| `udhr_hin` | hin | Hindi | Deva | Indo-European | `hin` | Indo-European | oui | — | — | non | non | non |
| `udhr_bel` | bel | Belarusan | Cyrl | Indo-European | `bel` | Indo-European | non | — | — | non | non | non |
| `udhr_ell_monotonic` | ell | Greek (monotonic) | Grek | Indo-European | `ell_monotonic` | Indo-European | oui | — | — | non | non | non |
| `udhr_kin` | kin | Rwanda | Latn | Atlantic-Congo | `kin` | Niger-Congo | non | — | — | non | non | non |
| `udhr_ewe` | ewe | Éwé | Latn | Atlantic-Congo | `ewe` | Other | non | — | — | non | non | non |
| `udhr_ibo` | ibo | Igbo | Latn | Atlantic-Congo | `ibo` | Niger-Congo | non | — | — | non | non | non |
| `udhr_fuf_adlm` | fuf | Pular (Adlam) | Adlm | Atlantic-Congo | `fuf_adlm` | Other | non | — | — | non | non | non |
| `udhr_ind` | ind | Indonesian | Latn | Austronesian | `ind` | Austronesian | non | 3/26 | — | non | non | non |
| `udhr_tgl` | tgl | Tagalog | Latn | Austronesian | `tgl` | Austronesian | non | — | — | non | non | non |
| `udhr_mly_arab` | zlm | Malay (Arabic) | Arab | Austronesian | `mly_arab` | Other | non | — | — | non | non | non |
| `udhr_jav` | jav | Javanese (Latin) | Latn | Austronesian | `jav` | Austronesian | non | — | — | non | non | non |
| `udhr_mya` | mya | Burmese | Mymr | Sino-Tibetan | `mya` | Sino-Tibetan | non | — | — | non | non | non |
| `udhr_cmn_hant` | cmn | Chinese, Mandarin (Traditional) | Hant | Sino-Tibetan | `cmn_hant` | Sino-Tibetan | non | — | — | non | non | non |
| `udhr_cnh` | cnh | Chin, Haka | Latn | Sino-Tibetan | `cnh` | Other | non | — | — | non | non | non |
| `udhr_ctd` | ctd | Chin, Tedim | Latn | Sino-Tibetan | `ctd` | Other | non | — | — | non | non | non |
| `udhr_arb` | arb | Arabic, Standard | Arab | Afro-Asiatic | `arb` | Other | non | — | — | non | non | non |
| `udhr_amh` | amh | Amharic | Ethi | Afro-Asiatic | `amh` | Afro-Asiatic | non | — | — | non | non | non |
| `udhr_heb` | heb | Hebrew | Hebr | Afro-Asiatic | `heb` | Afro-Asiatic | oui | — | — | non | non | non |
| `udhr_hau_NE` | hau | Hausa (Niger) | Latn | Afro-Asiatic | `hau_NE` | Afro-Asiatic | non | — | — | non | non | non |
| `udhr_fra` | fra | French | Latn | Indo-European | `fra` | Indo-European | oui | 10/34 | — | oui | non | non |

## 5. Fichiers candidats Panini (vue d'ensemble)

Le JSON contient la liste complète (taille, SHA-256, format, contenu, langues). Les familles :

| famille | fichiers / répertoires | ce que c'est | couverture |
|---|---|---|---|
| **Signatures de référence B1** | `research/nipada/falsification/analytic_sigs_v1.json` | 44 œuvres × 14 atomes (somme 1) | 0/26 demandées ; 44 œuvres |
| **Corpus signés (autre instrument)** | `research/nipada/corpus/signed_corpus_v271_merged.json` ; `..._v270_merged.json` ; `..._v295_multilingual.json` ; `..._v303_multilingual.json` | 149 / 120 / 32 / 5 documents avec `v14_signature` | v271 : 23/26 ; v295+v303 : `eng`/`fra`/`deu` seulement |
| **Graphes avec signatures** | `nipada_v334_graph_v35.json` ; `nipada_v243_graph_v14.json` ; `nipada_v243c_graph_v14c.json` ; `ontowave_graph_udhr_v14.json` | 57 / 37 / 37 / 16 536 nœuds avec `v14` | v35 : 3/26 restants ; graphe UDHR : aucun nœud de langue |
| **Autres signatures par œuvre** | `structured_sigs_v1.json` (39, sig14+sig56), `modern_sigs_v1.json` (35), `modern_corpus_sigs_v2.json` (39) | signatures d'autres instruments | aucune des 26 |
| **Lexiques V14** | `research/data/v14_lexicon_enriched.json` ≡ `research/spec/lexicon_enriched.json` (`en`, 203 632 mots) ; `research/src/nipada/compute/v14_lexicons_enriched.json` (`en/fr/de`, 420 mots/langue) ; `v14_lexicons_wiki_distinctive.json` (`en`) | `{langue:{ATOME:[mots]}}` | 1 langue canonique ; 3 langues réduites |
| **UDHR** | `udhr_corpus.json` (532 langues) ; `udhr_decomposed_v14.json` (11, couverture) ; `udhr_convergence_v14.json` (4, par mot) ; `udhr_universal_graph.json` (liens `deu/eng/fra/lat`) | corpus et diagnostics | texte 21/21, famille 15/21, signature 0/21 |
| **Profils d'auteurs (à ne pas confondre)** | `research/data/author_profiles/profiles/` (58 JSON : 34 complets 14 atomes, 19 partiels 9 atomes, 5 vides ; `fr` 20, `en` 37, `None` 1 ; 3 731 519 mots) ; `author_v14_profiles.json` (5 auteurs, profils de mots) ; `research/spec/author_profiles/` (56 JSON + `derived`, profils grammaticaux) | signatures d'auteurs, pas les 26 textes ni les 21 langues | 34/58 en 14 atomes complets |
| **Protocole §334** | `pairs334_axes_v1.json` (655 paires) ; `nipada_v150_validation.json` | entrées de B1 et avertissement β époque/filiation | — |
| **Définitions / extracteurs** | `hardware_mapping.py`, `GRILLE_ABLATION_V14_v0.1.md`, `analytical_projection.py`, `language_genealogy.py`, `_cache/sources/` (102 `.txt`) | canon, sémantique, extraction, généalogie | 26/26 sources conformes |

## 6. Questions précises à trancher par l'humain

| id | question | options / recommandation |
|---|---|---|
| **Q-P14-1** | Où doit vivre la **liste canonique des 26 textes B1** (manifeste + SHA-256 + instrument attendu) ? | Recommandation : la publier dans `Panini/research/data/` (ou manifeste partagé) avant signature, et la référencer depuis Drave ; aujourd'hui elle n'existe que dans `reports/panini-manifeste.json`. |
| **Q-P14-2** | Pour les 26 signatures, accepte-t-on les artefacts existants (23 dans `v271`, 3 dans le graphe v35) ou exige-t-on une extraction **fraîche avec `sign_analytic`** (instrument B1) ? | Recommandation : extraire les 26 avec `sign_analytic` ; les instruments existants sont différents (cos 0,29–0,84 avec `analytic_sigs_v1` sur 30 œuvres communes). Un usage de v271/graph v35 exigerait une calibration préalable. |
| **Q-P14-3** | Que fait-on de la **calibration 42/44** (`bengio_2003`, `mengzi`) et des **3 textes < 300 mots** (`epicurus_letters` 84, `sextus_pyrrho` 42, `zadeh_1965` 278) ? | Recommandation : signer les 26 pour la traçabilité, marquer les 3 courts hors support, faire diagnostiquer les 2 échecs de calibration côté Panini avant de lancer le test B1. |
| **Q-P14-4** | Quel est l'**objet « signature V14 des 21 langues »** : vecteur agrégé sur l'article 1 UDHR (2 phrases) ou corpus parallèle plus long (30 articles Drave / autre) ? | Recommandation : définir un protocole unique avec le corpus commun 21 textes et exiger un contrôle de taille (2 phrases par langue = signature fragile) ; éventuellement article 1 + un corpus plus long en contrôle. |
| **Q-P14-5** | Quelle **méthode et quels lexiques** pour les 21 langues, alors que le lexique canonique n'a que `en`, le réduit `en/fr/de`, les lexiques intégrés 7 langues et `sign_analytic` WordNet anglais ? | Recommandation : Panini définit la méthode par langue et publie les lexiques manquants, avec couverture et `inconnu` déclarés ; ne pas fabriquer 21 vecteurs avec un lexique anglais unique. |
| **Q-P14-6** | Valide-t-on **Glottolog (21/21)** côté Drave comme référence de famille, Panini n'étiquetant que **15/21** langues et `LANG_TREE` **5/21** ? | Recommandation : Glottolog comme référence de famille ; demander à Panini de compléter ses métadonnées / `LANG_TREE` ou de déclarer l'écart. |
| **Q-P14-7** | Qui écrit dans Panini et sous quel format partagé (JSON immuable + SHA-256 + provenance) ? | Recommandation : un agent Panini dédié (ce sous-agent reste en lecture seule) ; Drave ne consomme que des JSON immuables avec SHA-256 et provenance. |

## 7. Recommandation

1. **Déclarer** dans Panini (ou un manifeste partagé versionné) : (a) la liste des **26 textes**
   avec SHA-256 des sources et instrument attendu ; (b) la liste des **21 langues** avec clé UDHR,
   famille, écriture, source et protocole de signature de langue.
2. **Produire côté Panini** : le JSON des 26 signatures avec l'extracteur `sign_analytic`
   (calibration 44/44 après diagnostic des 2 échecs ; 3 textes courts marqués hors support) ; un
   JSON `14 atomes × 21 langues` avec couverture/inconnu déclarés, ou un refus explicite motivé
   langue par langue.
3. **Ne pas mélanger** `analytic_sigs_v1`, `signed_corpus_v271_merged` et le graphe v35 sans
   calibration ; ne pas projeter un lexique anglais unique sur les 21 langues.
4. **Côté Drave** : archiver les JSON reçus (SHA-256), rejouer B1 et la confrontation L seulement
   sur ces artefacts, et mettre à jour la roadmap/les fiches dans un cycle séparé.

## 8. Contrôles et limites

- **Contrôle de lecture seule** : aucune écriture dans Panini ; HEADs et hachages de `git status`
  enregistrés dans le JSON (`lecture_seule`) ; SHA-256 des fichiers lus recalculés.
- **Contrôle des sources** : 26/26 fichiers `_cache/sources/<id>.txt` présents et SHA-256
  conformes au manifeste W4.
- **Contrôle des comptages** : 44 clés dans `analytic_sigs_v1.json` ; 149 entrées dans
  `signed_corpus_v271_merged.json` (23/26 textes) ; 57 `v14_signature` dans le graphe v35 (dont
  3/26 restants) ; 21 textes du corpus commun retrouvés dans `udhr_corpus.json` (532 langues).
- **Limites** : (a) l'inventaire est daté du 2026-12-17 et Panini/research bouge (noyau actif) ;
  (b) les « signatures » Panini proviennent de plusieurs instruments non équivalents, ce qui est
  le point central ; (c) la recherche de listes canoniques est bornée aux chemins et tailles
  indiqués — aucun fichier Panini ne contient la liste des 26 ni celle des 21 langues du corpus
  Drave ; (d) les chiffres `LANG_TREE` (5/21, 29 langues) et famille (15/21) confirment J3.2.

## 9. Fichiers livrés

- [`inventaire-panini-v14.md`](inventaire-panini-v14.md) — ce fichier.
- [`inventaire-panini-v14.json`](inventaire-panini-v14.json) — inventaire complet et questions.
- `work/decisions-2026-12-17/README.md` — index des deux paquets de décision.
- Sources côté Panini : chemins cités ci-dessus (lecture seule, non modifiés).
