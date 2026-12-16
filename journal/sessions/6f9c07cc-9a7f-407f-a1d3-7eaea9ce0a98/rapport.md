# Session 6f9c07cc — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `6f9c07cc-9a7f-407f-a1d3-7eaea9ce0a98` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 13:41 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 18 |
| Appels d'outils | 19 |
| Fichiers touchés | 1 |
| Commandes | 9 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A40 : créer UNIQUEMENT `tools/tests/interactions/test_proprietes_promotion.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interactions/promotion.py`, `tools/interacti … [2298 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A40 : créer UNIQUEMENT `tools/tests/intera … [2578 caractères tronqués]

*19 appels d'outils.* Actions notables :

- read
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py`
- bash — Run property tests with timing
- bash — Count generated corpora and eligible promotions
- bash — Check git status for touched files
- bash — Inspect known vocabulary available in dictionary
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py`
- bash — Rerun property tests with timing
- bash — Recount eligible promotions and sample corpus
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py`
- bash — Run final property tests with timing
- … et 3 autres

**Synthèse produite :**

Mission A40 terminée.

- Fichier créé uniquement : `tools/tests/interactions/test_proprietes_promotion.py` (548 lignes)
- Seed : `20261216`
- Corpus : 20 corpus déterministes (8–15 phrases uniques, accents, 3 inconnus partagés + 2 inconnus uniques par corpus)
- Promotions de propriétés : 60 (tous les candidats éligibles), plus contrôles négatifs, promotions `noyau`, déterminisme et rejeu
- Temps : **2,444 s** (5 tests, 2,54 s au total)
- Bugs : aucun
- Aucun autre fichier modifié, aucun commit

Sortie exacte :

```text
test_controles_negatifs (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_controles_negatifs)
Refus nommés : fait, candidat unique, cible, version, déjà présent. ... ok
test_corpus_et_detection (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_corpus_et_detection)
20 corpus de 8–15 phrases : détection déterministe et attendus cohérents. ... ok
test_determinisme_et_rejeu (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_determinisme_et_rejeu)
Deux exécutions identiques, puis rejeu fidèle sur le nouveau Socle. ... ok
test_promotion_noyau (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotion_noyau)
Cible noyau : ajout dans noyau.structures, préfixes conservés. ... ok
test_promotions_eligibles (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotions_eligibles)
Chaque candidat éligible est promu de façon conservatrice et fidèle (>=10). ... ok

----------------------------------------------------------------------
Ran 5 tests in 2.444s

OK
```

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py` | 1 | 5 |

### Commandes exécutées (échantillon)

- **T1** Run property tests with timing
- **T1** Count generated corpora and eligible promotions
- **T1** Check git status for touched files
- **T1** Inspect known vocabulary available in dictionary
- **T1** Rerun property tests with timing
- **T1** Recount eligible promotions and sample corpus
- **T1** Run final property tests with timing
- **T1** Report final corpus and promotion counts
- **T1** Verify only target file is new

