# Session 53ba4aab — Tu travailles dans le dépôt

> **Journaux :** [le jour](../../2026-12-15/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `53ba4aab-1cdc-42ac-8187-3473d4807293` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-15 14:50 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 25 |
| Appels d'outils | 34 |
| Fichiers touchés | 2 |
| Commandes | 19 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Tâche : construire et mesurer le niveau N1 « surface » d'un modèle natif à 3 niveaux : encodeur surface→RSN et décodeur RSN→surface avec miroir, sur des phrases françaises/anglaises réelles, sans LLM/API/GPU. Respecte AGENTS.md : ne touche PAS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md,  … [4023 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Tâche : construire et mesure … [4303 caractères tronqués]

*34 appels d'outils.* Actions notables :

- bash — Check branch, status and directory listing
- read
- bash — Check sizes of key files and golds
- bash — Inspect restitution_v2 functions and gold structures
- bash — Locate analyser and refus logic in bloc_linguistique
- bash — Inspect analyser output on example sentences
- bash — Inspect RSN predication candidates on gold sentences
- bash — Survey gold corpora and refusals
- bash — Inspect role vocabularies and restitution helpers
- bash — Check test v3 contents and work dir ignore state
- bash — Count predication coverage on gold corpora
- bash — Test predication-sequence decoder roundtrip on golds
- bash — Check corpus overlap and surface reconstruction/leak stats
- bash — Measure mirror, permutation control, and paraphrase groups
- … et 13 autres

**Synthèse produite :**

1) Fait+chiffres : N1 surface construit ; banc 64 phrases (59 fr, 5 en) : déterminisme 64/64, décodeur 61/64 (0,9531), miroir corps canonique 28/64 (0,4375) et empreinte brute 27/64 (0,4219), invariance 5/11 corps / 8/11 décision, non-fuite langue brute 2438/2438 → 0/2438 normalisée mais reconstruction exacte par faits graphème 64/64 et 0,9000 tokens source dans le corps canonique.
2) Fichiers : `tools/n1_surface.py`, `tools/tests/test_n1_surface.py`, `work/n1_surface/resultats.json` (aucun fichier interdit touché).
3) Commandes+preuves : `python3 tools/n1_surface.py --bench` OK ; `test_n1_surface.py` 7/7 OK ; `test_rsn.py` 5/5 OK ; `test_restitution_v3.py` 29 tests OK ; `test_moteur.py` 7/7 OK.
4) Contrôle négatif : vide 4/4 refusé (0 candidat), RSN corrompue 7/7 détectée (décodeur lève `RSNInvalide`), rôles permutés → miroir 0/61 et invariance 0/11 (effondrement).
5) Ce qui pourrait le rendre faux : paraphrases construites à la main non gold, dépendance aux règles Heuristique/v3, décision = proxy cadre+rôles (8/11 dont 3 corps différents), 2 doublons goldS dédupliqués.
6) Limites : miroir exact échoue (RSN v1 quotient avec spans/forms/langue, décodeur lossy : jetons hors prédication, verbes sans attachement, ponctuation absents, 3/64 non rendues) ; la fuite de surface persiste après retrait de `langue`.
7) Prochaine action : réduire la fuite de surface (retirer langue/spans/faits de surface du corps canonique) ou enrichir le décodeur avec les GV sans attachement, puis passer à N2.
8) Diff d'état suggéré : marquer N1 mesuré dans `en-cours`/`roadmap` avec ces chiffres et créer la fiche `reports/` côté parent (hors périmètre).
9) Commit : aucun.
10) Blocage : aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py` | 1 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_surface.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check branch, status and directory listing
- **T1** Check sizes of key files and golds
- **T1** Inspect restitution_v2 functions and gold structures
- **T1** Locate analyser and refus logic in bloc_linguistique
- **T1** Inspect analyser output on example sentences
- **T1** Inspect RSN predication candidates on gold sentences
- **T1** Survey gold corpora and refusals
- **T1** Inspect role vocabularies and restitution helpers
- **T1** Check test v3 contents and work dir ignore state
- **T1** Count predication coverage on gold corpora
- **T1** Test predication-sequence decoder roundtrip on golds
- **T1** Check corpus overlap and surface reconstruction/leak stats
- **T1** Measure mirror, permutation control, and paraphrase groups
- **T1** Check role vocabulary validity over corpus
- **T1** Inspect restitution token normalization helpers
- **T1** Run the N1 surface benchmark
- **T1** Verify witness sentences for tests
- **T1** Run bench and all required test suites
- **T1** Check git status, results JSON, and CLI sample

## 4. Mesures et résultats marquants

- **T1** `OK non-fuite : langue brute (100 %), normalisation langue=0, surface encore fuitée`

