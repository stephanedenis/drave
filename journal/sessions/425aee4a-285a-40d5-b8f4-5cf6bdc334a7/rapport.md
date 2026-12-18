# Session 425aee4a — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `425aee4a-285a-40d5-b8f4-5cf6bdc334a7` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:24 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 29 |
| Appels d'outils | 59 |
| Fichiers touchés | 3 |
| Commandes | 52 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis jamais un fichier de plus de 100 lignes d'un coup ; utilise `sed -n 'a,bp'` et `grep -n 'def '` ; n'ouvre aucun gros JSON avec read. Écris l'outil tôt, puis itère.  OBJECTIF (pièce n°2 de N6.6f/v14) : écrire l'**adaptateur fins-de-mots natif → 14 degrés** manquant (voir `reports/rapport-r … [2881 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis jamais un … [3161 caractères tronqués]

*59 appels d'outils.* Actions notables :

- bash — Read section 5 of rsn preuve report
- bash — List classes and functions in native tool
- bash — List functions in rsn_atomes and etats_mots
- bash — Locate DUDH files and lexicon artifacts
- bash — Read Natif class implementation
- bash — Read rsn_atomes surface and helpers
- bash — Read etats_mots full script
- bash — Find French DUDH text corpus location
- bash — Read lexicon metadata JSON
- job_kill
- glob
- bash — Check model, corpus and Panini paths
- bash — Inspect test directory and v14_francais functions
- bash — Check drvm model and UDHR files
- … et 44 autres

**Synthèse produite :**

⏵ 1. fait — adaptateur fins-de-mots natif → 14 degrés mesuré (spans octets + états natifs 384 d + alignement décomposeur) sur 3 articles DUDH français : 150 mots vs 146 tokens, 146 appariés, 0 manquant, 4 en trop, désalignement 1,351 %, couverture lettres 97,77 %, caractères 79,19 % ; non intégré, aucune prétention chef > lexique.
2. fichiers — tools/adaptateur_v14_mots.py, tools/tests/test_adaptateur_v14_mots.py, reports/rapport-adaptateur-v14-mots.md, reports/adaptateur-v14-mots.json, work/adaptateur-v14/etats-fins-mots-dudh.npz (+ mesure-copie.json).
3. mesure — python3 tools/adaptateur_v14_mots.py --json reports/adaptateur-v14-mots.json --work work/adaptateur-v14 → art1 34/34 (0 %), art2 99 vs 95, 95 appariés, 4 en trop (2,062 %), art3 17/17 (0 %) ; SEPARATEURS 148 tokens, 146 appariés, 2 en trop (0,680 %), art2 97 vs 95 ; 18/18 tests verts ; JSON strict 37 381 octets.
4. contrôle négatif — texte vide 0 token/état, texte mélangé spans valides + rejeu identique, UTF-8 multi-octets é à café spans [[0,2],[3,5],[6,11]] indices [1,4,10] en octets, refus nommé DECOMPOSEUR_ABSENT (CLI code 3, aucun fichier écrit), déterminisme bit à bit art3 + texte court (sha256 identiques).
5. ce qui pourrait le rendre faux — corpus 3 articles DUDH seulement ; décomposeur filtre isalpha() et perd d’opinion/d’origine (adaptateur retrouve 4 mots lexicaux, dont opinion/origine couverts) ; taux symétrique pénalise l'adaptateur vs SEPARATEURS sur ce corpus propre ; fenêtre 1024 non découpée ; un seul modèle ; déterminisme complet des 3 articles non rejoué (coût CPU).
6. limites — non testé : autres corpus/domaines, autres .drvm, textes >1024 octets, modèles multi-langues ; projection état natif → 14 degrés indisponible (CHECKPOINT_CALIBRATION_ABSENTS : pas de tête 384→14 ni calibration dans cette pièce ; 150 états, 55 mots lexique, 53 paires alignées fournies ; projection lexicale de référence par article).
7. prochaine action — brancher un checkpoint 384→14 sérialisé + calibration (inconnu/couverture/confiance/statut_l3), tester la parité avec le décomposeur et un golden avant toute intégration ; ne pas modifier l'instrument tant que le chef ne bat pas le lexique.
8. diff d'état — N6.6f/v14 pièce n°2 : adaptateur fins-de-mots natif→14 degrés écrit et mesuré sur 3 articles DUDH fr (150 mots, 146 appariés, 4 en trop, 1,351 %) ; 18 tests verts ; projection native→14 reste checkpoint/calibration.
9. commit — aucun (pas de git add).
10. blocage — aucun ; pièce restante nommée : chec
… [61 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/adaptateur_v14_mots.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_adaptateur_v14_mots.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-adaptateur-v14-mots.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Read section 5 of rsn preuve report
- **T1** List classes and functions in native tool
- **T1** List functions in rsn_atomes and etats_mots
- **T1** Locate DUDH files and lexicon artifacts
- **T1** Read Natif class implementation
- **T1** Read rsn_atomes surface and helpers
- **T1** Read etats_mots full script
- **T1** Find French DUDH text corpus location
- **T1** Read lexicon metadata JSON
- **T1** Check model, corpus and Panini paths
- **T1** Inspect test directory and v14_francais functions
- **T1** Check drvm model and UDHR files
- **T1** Read mots_fr, lexicon loader and sonde decomposer
- **T1** Inspect UDHR article JSON structure (first lines)
- **T1** Inspect test conventions
- **T1** Read lexicon report header and lexicon JSON shape
- **T1** Locate exact mix1024-60k drvm file
- **T1** Extract French UDHR articles and inspect raw text
- **T1** Locate decomposer implementation and token fields
- **T1** Inspect lexicon npz keys and shapes without reading raw
- **T1** Find references to DUDH three articles
- **T1** List all drvm model files with sizes
- **T1** Check drvm references and 60k evaluation metadata
- **T1** Read decompose implementation tokenization
- **T1** Find tokenizer regex in decomposer
- **T1** Read header and first section of rsn preuve report
- **T1** Search missing 60k model and log evidence
- **T1** Read drvm_infere charger implementation
- **T1** Inspect lexicon artifact loader API
- **T1** Compare UDHR French files for articles 1-3
- **T1** Probe native 60k model config and state dimension
- **T1** Inspect lexicon transfer script for projection usage
- **T1** Check for serialized chef checkpoint artifacts
- **T1** Print French UDHR articles 1-3 with lengths
- **T1** Probe decomposer tokens on French UDHR articles
- **T1** Inspect chef_v14 functions and test config
- **T1** Read pyproject test configuration
- **T1** Check test style, empty checkpoint dir, pytest availability
- **T1** Inspect test execution pattern in existing tests
- **T1** Probe decomposer behavior on empty and mixed control texts
- … et 12 autres

## 4. Mesures et résultats marquants

- **T1** `**Ce qui existe** : le lexique français consolidé (`reports/lexique-v14-30k.npz`, 0,86 Mo,`
- **T1** `les corpus d'états du natif (`work/nuit-27-11/etats-mots.npz` : `X` mots×384, `offsets`, `Y` ;`
- **T1** `| N6.3 (chef 3B, FR→EN, 30 articles) | R² +0,390 / +0,293 (p 0,005) ; appariement mélangé −0,116 | transfert réel sur **3B**, pas sur le natif |`
- **T1** `SORTIE. `work/nuit-27-11/etats-mots.npz` : `X` (mots × 384), `offsets` (paires + 1), `Y` (paires × 14),`
- **T1** `[still running after 60000ms; moved to background job bash-2138]`
- **T1** `"""MRR vectorisé par blocs : la version O(n²) avec 2 000 tests × 100 permutations`
- **T1** `> et refusable (22 999 mots, **0,86 Mo**, float16, sha256, Ȳ), un **jeu de données caché** (30 000`
- **T1** `> mesuré (Verne : corr. **0,220** contre **0,067** pour la constante, couverture **68 %**), et un`
- **T1** `> verdict au `sha256` du document. **18/18 contrôles**. Coût moyen du bloc : **4,38 ms**.`
- **T1** `séparé `tools/bloc_preuve.py` (42/42, 36/36, 4,27 ms). Il fallait **brancher le bloc `preuve``
- **T1** `| coût moyen du bloc `preuve` dans le moteur (42 entrées) | **4,384 ms** (juge seul : 3,902 ms ; `eq(2,2)` : 0,09 ms) |`
- **T1** `| coût CLI `rsn_blocs.py --preuve` / `drvm_infere.py --rsn-preuve` | 83 ms / 159 ms (chargement noyau inclus) |`
- **T1** `| 1 | 30 | `4cfe5c1924e9406d` | oui | oui | `accepte`/`OK` | oui | 0,150 ms |`
- **T1** `| 2 | 77 | `47651c6ee79ca626` | oui | oui | `accepte`/`OK` | oui | 0,181 ms |`
- **T1** `| 3 | 12 | `c3b414545fb15a22` | oui | oui | `accepte`/`OK` | oui | 0,129 ms |`
- **T1** `Le coût CLI de la composition (1 160 ms) reste le **chargement du décomposeur** ; les trois`
- **T1** `blocs coûtent 0,18–0,24 ms. **18/18 contrôles** dans `reports/rsn-preuve.json`.`
- **T1** `POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait`
- **T1** `REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).`
- **T1** `4	> **Chiffre** : 3 articles DUDH français : **150** mots adaptateur pour **146** tokens décomposeur, **146 appariés, 0 manquant, 4 en trop** (désalignement symétrique **1,351 %**, couverture des lett`
- **T1** `5	> **Mesure** : art. 1 34/34 appariés (0 %) · art. 2 99 vs 95, 95 appariés, 4 en trop (2,062 %, lettres 96,85 %) · art. 3 17/17 (0 %) ; couverture caractères 81,18 % / 78,97 % / 76,00 % ; `SEPARATEUR`

