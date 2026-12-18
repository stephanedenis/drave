# Session 9d9740ac — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `9d9740ac-b27e-4574-bb37-813b2e6f1ac8` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 08:21 |
| Durée | 0.5 h |
| Tours | 1 |
| Messages | 33 |
| Appels d'outils | 37 |
| Fichiers touchés | 3 |
| Commandes | 26 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission **A6.2 — routage appris avec le flux** (≤25 min, écris directement, pas de longue exploration). Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/a62_routage_appris.py` (ou nom voisin), `tools/tests/test_a62_routage_appris.py`, `reports/rapport-a6.2-routage-appris.md`, `reports/a6.2-routage-appris.json … [3471 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission **A6.2 — routage appris  … [3751 caractères tronqués]

*37 appels d'outils.* Actions notables :

- bash — List context files and traces
- read
- bash — Read experts reports and traces
- bash — Inspect local DRVM model and DRVF reader
- bash — Find existing tests and drvm reader API
- bash — Read DRVM API and find model loader usage
- bash — Inspect DRVM public functions
- bash — Inspect router/expert tensor names in base-propre
- bash — Scan tete_drvm_torch for model forward/router
- bash — Inspect model block tensors and trace files
- bash — Check FFN tensor layout and available corpus
- bash — Time model load and forward pass
- bash — Prototype routing data extraction and learned policy
- bash — Run prototype routing policy calibration
- … et 17 autres

**Synthèse produite :**

A6.2 livre : 4 nouveaux fichiers, aucun fichier existant modifie, pas de commit.
Dispositif : base-propre.drvm + corpus_en_val, splits disjoints 2048/512/1024 (fuite=0), features etat et surface, politiques lineaires apprises par bloc, flux derive du manifeste.
A/B : appris etat top-2 fidelite 0,993/0,996 ; top-1 flux divise par 2 vs top-2 et 8 vs dense, PPL 32,30 vs oracle top-2 35,99, dense 51,09 ; porte divise par 10 non atteinte ; aucun run 30B.
Controles : permute 0,1815, random 0,117, majorite 0,226, fixe 0,183, budgets, refus nommes, OOD fr, determinisme 0,0, JSON strict sans NaN.
Tests : 8 tests OK en 8,9 s (`python3 -m unittest tools.tests.test_a62_routage_appris -v`) ; CLI complete ~22,5 s.
Fichiers : `tools/a62_routage_appris.py`, `tools/tests/test_a62_routage_appris.py`, `reports/rapport-a6.2-routage-appris.md`, `reports/a6.2-routage-appris.json`.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_routage_appris.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-routage-appris.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List context files and traces
- **T1** Read experts reports and traces
- **T1** Inspect local DRVM model and DRVF reader
- **T1** Find existing tests and drvm reader API
- **T1** Read DRVM API and find model loader usage
- **T1** Inspect DRVM public functions
- **T1** Inspect router/expert tensor names in base-propre
- **T1** Scan tete_drvm_torch for model forward/router
- **T1** Inspect model block tensors and trace files
- **T1** Check FFN tensor layout and available corpus
- **T1** Time model load and forward pass
- **T1** Prototype routing data extraction and learned policy
- **T1** Run prototype routing policy calibration
- **T1** Prototype perplexity A/B across routing regimes
- **T1** Check imports and loader helper
- **T1** Check tensor dtypes and drvm_infere loader
- **T1** Check current date and existing A6.2 report names
- **T1** Run full A6.2 measurement to temp JSON
- **T1** Patch domain guard determinism and rerun measurement
- **T1** Fix random policy closure and rerun measurement
- **T1** Verify JSON content and controls
- **T1** Run A6.2 unit tests
- **T1** Fix test expectations and rerun tests
- **T1** Write final report JSON and check determinism
- **T1** Extract final metrics for report
- **T1** Final check of files, JSON, and tests

## 4. Mesures et résultats marquants

- **T1** ``[129 280 × 6]` que le moteur ne lisait pas). L'expert est une fonction de`
- **T1** `déplacé la porte Qwen3-30B de 799,8557 à 799,8152 (−0,005 %). Cause : la`
- **T1** `"verdict": "le lot 4 lit 1 082 experts au lieu de 1 536 (×1,42 moins) et 0,773 Go/jeton au lieu de 1,097 (−29,5 %)"`
- **T1** `[tête 4 bits] 151936 × 2048 → 6.56 b/poids, 0 Mo, 0.0 s`
- **T1** `7 tokens notés — perplexité cumulée 141107.890  (18.0 tok/s)`
- **T1** `[trace] 16 listes · 32543 neurones actifs · 0 Mo`
- **T1** `=== perplexité 141107.8899 sur 7 tokens (0 événements, 0.4 s) ===`
- **T1** `17.9 tok/s effectifs (avant + tête)`
- **T1** `occupation des poids : 100.0 % de non-nuls (12582912 sur 12582912) — attention 0.0 % · experts 0.0 %`
- **T1** `part de l'attention dans le flux total : 5.7 %`
- **T1** `tools/analyse_flux.py:94:    print(f"{'couche':>9} {'densité':>8} {'persistants':>12} {'top1%':>7} {'top10%':>7} {'recouvrement':>13}")`
- **T1** `tools/budget_execution_locale.py:21:3,39 Go/s quand on ouvre 4 flux.`
- **T1** `tools/census_routage.py:16:  3. le JEU CHAUD — combien d'experts couvrent 90 % des jetons. S'il en faut la`
- **T1** `pensée ; dimension 3 × 3 × d_model = 2016) sur des textes tronqués à 256 octets.`
- **T1** `"note": "8 jetons × 8 experts, couche 0 du 30B ; trop petit pour entraîner, aucune feature d'état disponible ici : non utilisé comme banc"`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr]   File "<stdin>", line 7     magic,ver,hdrsz? = None,None,None                    ^ SyntaxError: invalid syntax [exit code: 1]
- **T1** : corpus bytes 2032162 bytes uniques train 59 missing 255? False [stderr] Traceback (most recent call last):   File "<stdin>", line 51, in <module>   File "<stdin>", line 46, in collect   File "<stdin>"
- **T1** : REFUS HORS_DOMAINE_BYTE_INCONNU : octet(s) jamais vus en train : [74] exit=0 [exit code: 2]

