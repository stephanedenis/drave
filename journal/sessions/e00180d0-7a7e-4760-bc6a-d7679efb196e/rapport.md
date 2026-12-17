# Session e00180d0 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `e00180d0-7a7e-4760-bc6a-d7679efb196e` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 17:23 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 25 |
| Appels d'outils | 28 |
| Fichiers touchés | 1 |
| Commandes | 18 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **I-9 — audit/propriétés des modules Interlingua**, **écris vite (≤15 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/tests/interactions/test_interlingua_proprietes.py`, `reports/rapport-interlingua-audit.md`, `reports/interlingua-audit.json`. Ne modifie AU … [2584 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **I-9 — audit/p … [2864 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — List interaction modules and tests
- bash — Extract public APIs from target modules
- read
- bash — Inspect Socle methods, corpus_actions, contracts
- bash — Inspect action interpreter and commun helpers
- bash — Read Socle init and contrats validation
- bash — Probe capacities and corpus actions
- bash — Read hashing, contracts, json strict
- bash — Read semantic corpus and trace construction
- bash — Fuzz probe modules for crashes and leaks
- bash — Probe corpus, panini, contracts, boucle cycle
- bash — Inspect state helper for execution
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py`
- bash — Run property test suite verbosely
- … et 8 autres

**Synthèse produite :**

I-9 terminé : 16 tests OK (693 cas, 397 refus, ≈0,41 s), 3 faiblesses documentées sans correction, 3 fichiers créés, aucun fichier existant modifié.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** List interaction modules and tests
- **T1** Extract public APIs from target modules
- **T1** Inspect Socle methods, corpus_actions, contracts
- **T1** Inspect action interpreter and commun helpers
- **T1** Read Socle init and contrats validation
- **T1** Probe capacities and corpus actions
- **T1** Read hashing, contracts, json strict
- **T1** Read semantic corpus and trace construction
- **T1** Fuzz probe modules for crashes and leaks
- **T1** Probe corpus, panini, contracts, boucle cycle
- **T1** Inspect state helper for execution
- **T1** Run property test suite verbosely
- **T1** Probe Panini annotation export and invalid inputs
- **T1** Apply test fixes via scripted edits
- **T1** Rerun property tests after fixes
- **T1** Probe qualification tamper and measure test counters
- **T1** Write audit report files and check git status
- **T1** Run final test command and validate JSON

## 4. Mesures et résultats marquants

- **T1** `"""12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""`
- **T1** `"""Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""`
- **T1** `raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")`
- **T1** `ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : proposer errs 0 [] qualifier errs 0 [] executer errs 0 [] features_evenement label leak: {'label': 1, 'refus': 2, 'type': 1} refus Refus PORT_NON_ENTRAINE refus Refus PORT_NON_ENTRAINE refus Refus POR
- **T1** : def _requires(spec: dict) -> list[str]:     cap = next(c for c in A.charger_capacites()                if c["domaine"] == spec["domaine"])     return list(cap.get("permissions") or [])   def _etat_pou

