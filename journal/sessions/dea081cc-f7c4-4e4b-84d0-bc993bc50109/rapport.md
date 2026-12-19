# Session dea081cc — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `dea081cc-f7c4-4e4b-84d0-bc993bc50109` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 15:29 |
| Durée | 0.5 h |
| Tours | 1 |
| Messages | 41 |
| Appels d'outils | 64 |
| Fichiers touchés | 3 |
| Commandes | 41 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **30 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 80 lignes d'un coup (`grep -n`, `sed -n`), pas de gros JSON en contexte. **CPU uniquement**, pas de GPU, aucun entraînement.  OBJECTIF (suite R31, prochaine action nommée « diagnostic des 2 contrôles restants et du format resumer/extraire avant rela … [3165 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **30 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [3445 caractères tronqués]

*64 appels d'outils.* Actions notables :

- bash — List R31 source files and sizes
- bash — Check target dirs and git status
- bash — Read R31 SFT pre-registrations
- bash — Inspect top-level JSON schemas
- bash — Print compact JSON report structure
- bash — Print per-task metrics and controls summary
- bash — Print all failure records compactly
- bash — Inspect JSONL schema and first record
- bash — Locate evaluation logic in r31_sft.py
- bash — Read prompt construction and scoring functions
- bash — Inspect failed negative control contexts
- bash — Compute task counts, byte lengths and truncation counts
- bash — Compute same stats for difficult datasets
- bash — Map all docs to split, code and house
- … et 49 autres

**Synthèse produite :**

⏵ Diagnostic R31 court terminé : faits vérifiés, hypothèses et relance pré-enregistrée

1. **Fait** — g1 : test 8/24, contrôles 62/72, 3 codes cibles ; g2 : test 8/24, contrôles 70/72, 1 code cible. Test : `resumer` 0/6 aux deux (cibles 36/36 > 96 octets, sorties tronquées à 96 sans `\n`), `extraire` 2/6→0/6 (contenu hors span), `repondre` 0/6→2/6 (contenu, format 10/10 vrai), `refuser` 6/6. Contrôles g2 : `doc012-neg-wrong-gist` sortie identique aux deux graines (Auvray/TG-967, doc train), `doc030-neg-wrong-gist` Montfau LA-306 (g1) vs LE-633 (g2), codes train, jamais le code du gist ; g1 échoue aussi ces 2 ids + 8 autres. `wrong_gist` 36/36 avec autre maison/code, 36/36 maison absente, 0/36 antécédent ; 4 formes de questions de contrôle inédites. `repondre` train → `inconnu` 0/24, `refuser` 24/24 ; troncatures 1024 : train 10/96, test 1/24 (préreg annonce 15).
2. **Fichiers** — `tools/r31_diagnostic.py`, `tools/tests/test_r31_diagnostic.py`, `reports/rapport-r31-diagnostic-sft.md`, `reports/r31-diagnostic-sft.json`, `work/r31-diagnostic/preregistrement.md`.
3. **Mesure** — `python3 tools/r31_diagnostic.py` → JSON strict `drave.r31-diagnostic` (205 658 octets), rapport 175 lignes ; `pytest tools/tests/test_r31_diagnostic.py -q` → 4 passed.
4. **Contrôle négatif** — base non entraînée 0/24 et 0/72 inconnu ; `closed_book` 35/36 et 36/36 contre `wrong_gist` 27/36 et 34/36 ; `refuser` 6/6 test et val ; 0/12 code émis depuis le gist ; 0 cible `resumer` ≤ 96.
5. **Ce qui pourrait le rendre faux** — une cible `resumer` ≤ 96 ou une sortie non tronquée, un code émis issu du gist, ou la non-reproductibilité des sorties ; mesuré : aucune de ces conditions ; doc012 identique mais doc030 diffère.
6. **Limites** — non testé : ré-exécution du modèle, checkpoints intermédiaires, logits/activations, éval train ; 2 graines/2 rapports, jeu synthétique ; écart 15 vs 11 troncatures signalé.
7. **Prochaine action** — pré-enregistrer l'éval-only des checkpoints à `max_octets ≥ 112`, puis variante gelée ajoutant `repondre → inconnu` avec gist présent (critères primaires inchangés, contrôles négatifs inclus).
8. **Diff d'état** — `en-cours` : R31 court : diagnostic terminé (g1 8/24, 62/72, 3 cibles ; g2 8/24, 70/72, 1 cible). Causes : plafond 96 sur resumer, refus conditionné à l'instruction repondre, recyclage codes train ; doc012/doc030 persistent. Relance à pré-enregistrer : max_octets 112 + exemples repondre→inconnu, critères gelés.
9. **Commit** — aucun.
10. **Blocage** — au
… [4 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-diagnostic/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py` | 1 | 17 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_diagnostic.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List R31 source files and sizes
- **T1** Check target dirs and git status
- **T1** Read R31 SFT pre-registrations
- **T1** Inspect top-level JSON schemas
- **T1** Print compact JSON report structure
- **T1** Print per-task metrics and controls summary
- **T1** Print all failure records compactly
- **T1** Inspect JSONL schema and first record
- **T1** Locate evaluation logic in r31_sft.py
- **T1** Read prompt construction and scoring functions
- **T1** Inspect failed negative control contexts
- **T1** Compute task counts, byte lengths and truncation counts
- **T1** Compute same stats for difficult datasets
- **T1** Map all docs to split, code and house
- **T1** Identify test successes, resumer lengths, code origins
- **T1** Compare task instructions and refusal examples
- **T1** Check gist presence and wrong-gist composition
- **T1** Audit truncations and failure output provenance
- **T1** Check truncation counts in preregistrations
- **T1** Find origin of truncation count 15 and check gist
- **T1** Read short-game preregistration details
- **T1** Check short-game report truncation counts and script header
- **T1** Read greedy generation termination logic
- **T1** Compare question templates across splits and tasks
- **T1** Classify test failures by truncation and format/content
- **T1** Quantify wrong_gist and refuser context composition
- **T1** Measure output surface-rule matches across seeds
- **T1** Check date, checkpoints and test environment
- **T1** Compute source file hashes for traceability
- **T1** Create diagnostic workspace directory
- **T1** Run diagnostic tool and inspect header
- **T1** Validate JSON strictness and inspect computed facts
- **T1** Locate MD lines to patch in diagnostic script
- **T1** Regenerate and inspect patched report sections
- **T1** Inspect final report sections
- **T1** Verify persistent control case facts in JSON
- **T1** Check persistent control bullets in report
- **T1** Run diagnostic tests and inspect git status
- **T1** Remove generated diagnostic pyc and verify allowed files
- **T1** Final generation, test run and file verification
- … et 1 autres

## 4. Mesures et résultats marquants

- **T1** `porte_r31 : "porte R31 >= 80 % tenue a l'ecart, non utilisee pour ce dispositif"`
- **T1** ``Q: <instruction>\n<entree>\nR:` (octets UTF-8) doit tenir sous **≤ 1 024 octets** (100 % des`
- **T1** `H 1 H1_refus_conditionne_instruction_et_surface | faits: ['train repondre -> inconnu : 0/24', 'train refuser -> inconnu : 24/24', "instructions uniques par tâche train : {'extraire': 8, 'refuser': 1, `
- **T1** `Faits : train repondre -> inconnu : 0/24 ; train refuser -> inconnu : 24/24 ; instructions uniques par tâche train : {'extraire': 8, 'refuser': 1, 'repondre': 1, 'resumer': 8} ; contrôles : 100 % tâch`
- **T1** `....                                                                     [100%]`
- **T1** `111:- **Conflit de consigne** : `repondre` en train = 24 exemples dont 0 `inconnu` ; `refuser` = 24 exemples dont 24 `inconnu`, tous avec gist présent et maison demandée absente (24/24), 11 avec antéc`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : JSON : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/r31-diagnostic-sft.json (205658 octets) Rapport : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-diagnostic-sft.md (

