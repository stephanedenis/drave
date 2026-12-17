# Session d4d213a4 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `d4d213a4-163a-4389-ad3a-331cbb2c99c3` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 17:23 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 27 |
| Appels d'outils | 35 |
| Fichiers touchés | 3 |
| Commandes | 29 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **I-7 — parcours intégral des 6 chantiers Interlingua**, **écris vite (≤15 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/parcours_interlingua.py`, `tools/tests/interactions/test_parcours_interlingua.py`, `reports/rapport-interlingua-parcours. … [3041 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **I-7 — parcour … [3321 caractères tronqués]

*35 appels d'outils.* Actions notables :

- bash — Check branch and list interaction modules
- bash — Grep module signatures
- bash — Read interlingua key functions
- bash — Read contrats_modules registre and neutral conversion
- bash — Read corpus functions
- bash — Read modele_interlingua key parts
- bash — Read socle and panini_hub key parts
- bash — Read panini annoter/projeter/exporter
- bash — Read boucle_verification proposer/qualifier
- bash — Read boucle_verification executer/replay/parcours
- bash — Read interlingua constants, annotation, socle conversion
- bash — Read panini/socle object validation and adapter
- bash — Inspect actions and contracts details
- bash — Find panini_hub tests and format ids
- … et 21 autres

**Synthèse produite :**

I-7 terminé, non commité.

- **API** : `parcours_integral()`, `mesurer()`, CLI `--mesure` dans `tools/interactions/parcours_interlingua.py`.
- **Étapes/chiffres** : 6 étapes OK ; 2 objets, 5 annotations, 6 formats, 12 projections fidélité 1.0 ; encodeur 1 seed + refus ; socle/index/requête/projection/export-import/OntoWave ; boucle 3 surfaces, audit 9 événements, rejeu identique.
- **Contrôles négatifs** : 13/13 refus nommés ; déterminisme 2 runs identiques ; ≈0,35 s.
- **Tests** : 3 tests OK en 1,06 s via `python3 -m unittest tools.tests.interactions.test_parcours_interlingua -v`.
- **Limites** : corpus jouet, pas de torch/B13-T15, décodeur symbolique.
- **Fichiers** : `tools/interactions/parcours_interlingua.py`, `tools/tests/interactions/test_parcours_interlingua.py`, `reports/rapport-interlingua-parcours.md`, `reports/interlingua-parcours.json`.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/parcours_interlingua.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_parcours_interlingua.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-parcours.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check branch and list interaction modules
- **T1** Grep module signatures
- **T1** Read interlingua key functions
- **T1** Read contrats_modules registre and neutral conversion
- **T1** Read corpus functions
- **T1** Read modele_interlingua key parts
- **T1** Read socle and panini_hub key parts
- **T1** Read panini annoter/projeter/exporter
- **T1** Read boucle_verification proposer/qualifier
- **T1** Read boucle_verification executer/replay/parcours
- **T1** Read interlingua constants, annotation, socle conversion
- **T1** Read panini/socle object validation and adapter
- **T1** Inspect actions and contracts details
- **T1** Find panini_hub tests and format ids
- **T1** Inspect panini_hub socle setup and conformite output
- **T1** Read panini_hub test setup
- **T1** Inspect model features and refusal helpers
- **T1** Probe API behavior end to end
- **T1** Inspect socle decoder and failure
- **T1** Verify panini, C2, C4, C6 flows
- **T1** Probe remaining API flows and timings
- **T1** Time corpus, model, loop, conformity
- **T1** Verify C6 execution and replay alteration
- **T1** Probe altered import refusal and traces timing
- **T1** Probe interpreter and policy models
- **T1** Run module CLI and inspect JSON
- **T1** Inspect global verdict and timings
- **T1** Run tests and write JSON report
- **T1** Check git status, line counts, rerun tests

## 4. Mesures et résultats marquants

- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `"""12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : def _predire_abstention(modele: ModeleLineaire, classes: list[str],                         features: dict[str, int], seuil: float,                         couverture_min: float) -> dict:     """Prédi
- **T1** : def _normalise_ajouts(annotation: Any, source: str | None = None) -> list[dict]:     if isinstance(annotation, str):         bruts = [annotation]     elif isinstance(annotation, dict):         bruts =
- **T1** : annot True idx True 1 proj True exp True vue True panini t 0.01 surfaces ['console-texte', 'html', 'json-rsn', 'markdown', 'xml', 'csv'] [stderr] Traceback (most recent call last):   File "<stdin>", l

