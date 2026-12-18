# Session f761b095 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f761b095-8305-4f46-92a6-3a3a8dd27b2f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 12:27 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 32 |
| Appels d'outils | 45 |
| Fichiers touchés | 3 |
| Commandes | 32 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).  OBJECTIF (suite N1 rôles, `reports/rapport-n1-decodage-roles.md` 20 premières lignes) : le décodage par … [2518 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2798 caractères tronqués]

*45 appels d'outils.* Actions notables :

- bash — Read N1 roles report header and files summary
- bash — List functions in existing decode tools
- bash — Read standard greedy decoder and mask
- bash — Read constrained/standard generation functions
- bash — Read roles automaton and masked greedy
- bash — Read roles evaluation functions
- bash — Read rest of N1 roles report body
- bash — Inspect structure of N1 roles JSON
- bash — Read negative controls and CLI of roles tool
- bash — Read evaluation and main of standard decoder
- bash — Measure gold forme/cible substring rates under variants
- bash — Inspect RSN1 parser and existing test style
- bash — Read RSN1 compact parser and role validation
- bash — Read rest of existing roles test
- … et 28 autres

**Synthèse produite :**

⏵ 1. fait — négatif nommé : contrainte `forme`/`cible` en sous-chaînes exactes de l'entrée normalisée = 8/61 exact, F1 0,3718, parse 61/61, vs baseline standard 9/61 exact, F1 0,4308, parse 61/61 ; rôle libre = rôle connu (61/61 sorties identiques) ; brut 0/61, F1 0,1981.
2. fichiers — `tools/n1_decodage_souschaines.py` ; `tools/tests/test_n1_decodage_souschaines.py` ; `reports/rapport-n1-decodage-souschaines.md` ; `reports/n1-decodage-souschaines.json` ; `work/n1-souschaines/`.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines` → standard 9/61 F1 0,4308 (39,6 s) ; souschaines 8/61 F1 0,3718 (35,7 s) ; souschaines_roles 8/61 F1 0,3718 ; brut 0/61 F1 0,1981 ; tests `python3 tools/tests/test_n1_decodage_souschaines.py` exit 0.
4. contrôle négatif — `le chien`, `mange`, `le chat dort`, `chatdort`, casse hors convention, `caf\xc3>` refusés par le masque ; 8 chaînes malformées refusées ; 0 violation du masque sur 61 sorties contraintes ; JSON strict OK, contrôles tout_ok.
5. ce qui pourrait le rendre faux — une seule convention NFC + minuscules (344/344 champs d'or sous-chaînes en normalisé, 268/344 en brut) ; le trie accepte les sous-chaînes intra-mot ; `lire_compact` normalise après coup ; un seul checkpoint, 61 phrases, greedy déterministe.
6. limites — non testé : beam/reranking/réentraînement, autre checkpoint ou corpus, suppression de ponctuation, 22 rôles normalisés, jugement sémantique.
7. prochaine action — écarter ce masque par défaut ; essayer beam contraint, reclassement par score ou perte structurée.
8. diff d'état — en-cours : N1 neural — sous-chaînes exactes : négatif nommé (8/61 vs 9/61 standard, F1 0,3718 vs 0,4308 ; rôle libre = rôle connu ; brut 0/61) ; masque non retenu par défaut ; suite beam contraint/reclassement/perte structurée.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_souschaines.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-souschaines.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Read N1 roles report header and files summary
- **T1** List functions in existing decode tools
- **T1** Read standard greedy decoder and mask
- **T1** Read constrained/standard generation functions
- **T1** Read roles automaton and masked greedy
- **T1** Read roles evaluation functions
- **T1** Read rest of N1 roles report body
- **T1** Inspect structure of N1 roles JSON
- **T1** Read negative controls and CLI of roles tool
- **T1** Read evaluation and main of standard decoder
- **T1** Measure gold forme/cible substring rates under variants
- **T1** Inspect RSN1 parser and existing test style
- **T1** Read RSN1 compact parser and role validation
- **T1** Read rest of existing roles test
- **T1** Inspect normaliser function definition
- **T1** Locate normaliser implementation and imports
- **T1** Read imports and constants of roles tool
- **T1** Read end of existing roles test file
- **T1** Verify gold fields match NFC-lower case convention
- **T1** Run negative controls of new automaton
- **T1** Run substring-constrained decoding on GPU 1
- **T1** Run new substring decoder unit tests
- **T1** Check background GPU run progress
- **T1** Check definitions and tail of new decoder file
- **T1** Check GPU process status and log
- **T1** Check git status and GPU log output
- **T1** Inspect baseline outputs with fields outside input
- **T1** Read intermediate run log and process status
- **T1** Analyze predictions, exact differences, JSON strictness
- **T1** Finish prediction analysis and inspect JSON head
- **T1** Re-run tests and check report first ten lines
- **T1** Validate strict JSON and list deliverable files

## 4. Mesures et résultats marquants

- **T1** `standard retrouve **9/61 exact** (14,75 %) et **F1 0,4308** ; le greedy contraint aux`
- **T1** `**rôles connus** tombe à **8/61 exact** (13,11 %) et **F1 0,3730**. Ajouter la contrainte`
- **T1** `| greedy standard | **9/61 · 14,75 %** | 61/61 · 100 % | **0,4308** | 39,3 s |`
- **T1** `| greedy rôles connus | 8/61 · 13,11 % | 61/61 · 100 % | 0,3730 | 34,2 s |`
- **T1** `| rôles connus + octets entrée | 8/61 · 13,11 % | 61/61 · 100 % | 0,3730 | 34,3 s |`
- **T1** `**Ligne N** · **Chiffre** : le greedy standard retrouve **9/61 exact** (14,75 %), parse 61/61, **F1 0,4308** ; la contrainte par sous-chaînes exactes de l'entrée normalisée tombe à **8/61 exact** (13,`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : schema drave.n1-decodage-souschaines controles tout_ok True standard {'exact': 9, 'parse': 61, 'f1_faits': 0.4308, 'duree_s': 39.6, 'violations_masque': None, 'sorties_champs_hors_entree': 2, 'champs_

