# Session 3c7676a7 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3c7676a7-7e44-4f6e-a8e1-d1b667700b6d` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:28 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 40 |
| Appels d'outils | 73 |
| Fichiers touchés | 3 |
| Commandes | 63 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 80 lignes ; jamais de gros JSON/npz avec read (inspecte par `python3 -c`). Écris l'outil tôt.  OBJECTIF (pièce n°3 de N6.6f/v14) : écrire la **tête de calibration** manquante du port `v14` (voir `reports/rapport-rsn-preuve.md` §5, `sed -n '139,180p'` seul … [2998 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fi … [3278 caractères tronqués]

*73 appels d'outils.* Actions notables :

- bash — Read report excerpt lines 139-180
- bash — Read calibration report first 25 lines
- bash — Inspect rsn_atomes constants and annotation format
- bash — Check lexique files and lexique_v14 API
- bash — Inspect one UDHR JSONL line
- bash — Read rsn_atomes header and constants
- bash — Read rsn_atomes corps and statut_l3
- bash — Read lexique_v14 in two chunks
- bash — Inspect lexique meta and npz archive
- bash — Extract French UDHR articles 1-3
- bash — List test files and related ones
- bash — Read rsn_atomes main output format
- bash — Read lexique test style if present
- bash — Check existing work dirs and reports
- … et 59 autres

**Synthèse produite :**

⏵ 1. fait — tête de calibration V14 livrée : 3 articles DUDH fra, couverture moyenne 0,8053 (0,9412/0,6415/0,8333), inconnu moyen 0,1947, inconnu_déclaré 3/3, confiance moyenne par article 0,2193 (poolée 0,1887, médiane 0,2384), statut_l3 33 vrai / 9 inconnu / 0 faux à τ=0,01 ; 11 tests verts.
2. fichiers — tools/calibration_v14.py ; tools/tests/test_calibration_v14.py ; reports/rapport-calibration-v14.md ; reports/calibration-v14.json ; work/calibration-v14/ (articles/*, controles.json, instrument.json, empreintes.json, sortie.txt).
3. mesure — python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json --travail work/calibration-v14 → 3 articles fra lus, JSON strict relu, sha256 lexique aaa505f7…0dae vérifié, degrés somme 1 (14 atomes), déterminisme identique ; python3 tools/tests/test_calibration_v14.py → 11 tests OK (~1 s).
4. contrôle négatif — mots hors lexique : couverture 0,0, inconnu 1,0, confiance 0,0, 0 vrai/14 inconnu ; caractères mélangés graines 0/1 : couverture 0,0476/0,0, inconnu 0,9524/1,0 ; NaN/±∞ refusés CALIB_NAN/CALIB_INF ; sha256 lexique altéré refusé CALIB_LEX_SHA256 ; JSON strict allow_nan=False ; mélange de mots invariant (sac).
5. ce qui pourrait le rendre faux — calibration sur lexique/proxy (pas chef), tokenisation regex + STOPWORDS_FR proxy sans rôles du décomposeur, confiance = concentration normalisée non validée, seuil couverture 0,90 de garde non mesuré, vecteurs centrés float16 dépendants de Ȳ, corpus 3 articles/76 mots de contenu.
6. limites — non testé : rôles/ordre (identite), intégration moteur, golden des 3 articles, comparaison au chef (checkpoint reports/chef-v14-mlp-torch.npz présent mais non consommé) ; on ne prétend pas battre le lexique.
7. prochaine action — évaluer le chef (matrice+mots) avec la même tête sur les 3 articles et comparer au lexique sous protocole identique ; puis mesurer le seuil de couverture et étendre le corpus.
8. diff d'état — N6.6f pièce n°3 : tête de calibration livrée (calibration_v14.py, 11 tests verts, JSON strict) ; mesure DUDH fra 3 articles : couverture 0,8053, inconnu 0,1947, statut 33 vrai/9 inconnu/0 faux ; non intégrée, aucun golden.
9. commit — aucun (aucun git add, aucun fichier existant modifié).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-calibration-v14.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** Read report excerpt lines 139-180
- **T1** Read calibration report first 25 lines
- **T1** Inspect rsn_atomes constants and annotation format
- **T1** Check lexique files and lexique_v14 API
- **T1** Inspect one UDHR JSONL line
- **T1** Read rsn_atomes header and constants
- **T1** Read rsn_atomes corps and statut_l3
- **T1** Read lexique_v14 in two chunks
- **T1** Inspect lexique meta and npz archive
- **T1** Extract French UDHR articles 1-3
- **T1** List test files and related ones
- **T1** Read rsn_atomes main output format
- **T1** Read lexique test style if present
- **T1** Check existing work dirs and reports
- **T1** Inspect lexicon keys via charger
- **T1** Measure lexical coverage on French articles
- **T1** Inspect chef checkpoint metadata only
- **T1** Check function/content words in lexicon
- **T1** Read lexicon report opening lines
- **T1** Find existing lexicon usages
- **T1** Search RSN status contract references
- **T1** Search calibration contract across repo
- **T1** Inspect related RSN test conventions
- **T1** Read flou block output contract
- **T1** Read rsn_blocs header
- **T1** List rsn_blocs functions and refusals
- **T1** Read drave_quotidien lexicon usage
- **T1** Read drave_lot lexicon usage
- **T1** Inspect dhatu_v14_fr lexicon text handling
- **T1** Read v14_francais tokenizer
- **T1** Read dhatu_v14_fr tokenizer and content test
- **T1** Read dhatu token normalization and text measure
- **T1** Compare raw vs content-word lexical coverage
- **T1** Inspect lexicon matrix statistics
- **T1** Inspect sample word vectors
- **T1** Read v14_francais prediction normalization
- **T1** Check ybar sum and vector norms
- **T1** Compare document aggregation schemes on French articles
- **T1** Compare per-word normalized schemes E and F
- **T1** Find confidence definition in repo tools
- … et 23 autres

## 4. Mesures et résultats marquants

- **T1** `**Ce qui existe** : le lexique français consolidé (`reports/lexique-v14-30k.npz`, 0,86 Mo,`
- **T1** `les corpus d'états du natif (`work/nuit-27-11/etats-mots.npz` : `X` mots×384, `offsets`, `Y` ;`
- **T1** `| N6.3 (chef 3B, FR→EN, 30 articles) | R² +0,390 / +0,293 (p 0,005) ; appariement mélangé −0,116 | transfert réel sur **3B**, pas sur le natif |`
- **T1** `> **0,005**, elle bascule **5,8 %** du temps. Le seuil Ł3 `vrai` se **mesure** : **τ_haut = 0,01**`
- **T1** `> (la première tranche où le basculement passe sous 5 %). ⚠️ **L'absence ne se certifie pas** : aucune`
- **T1** `> tranche n'atteint 50 % de basculements, donc un degré nul ne prouve pas `faux` — il faut la`
- **T1** `10:  REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).`
- **T1** `POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait`
- **T1** `REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).`
- **T1** `> et refusable (22 999 mots, **0,86 Mo**, float16, sha256, Ȳ), un **jeu de données caché** (30 000`
- **T1** `> mesuré (Verne : corr. **0,220** contre **0,067** pour la constante, couverture **68 %**), et un`
- **T1** `"""MRR vectorisé par blocs : la version O(n²) avec 2 000 tests × 100 permutations`

