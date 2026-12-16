# Session d8aef111 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `d8aef111-28a9-42bc-8433-8a9d90eade92` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 14:48 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 15 |
| Appels d'outils | 16 |
| Fichiers touchés | 1 |
| Commandes | 8 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A206 : créer UNIQUEMENT `tools/tests/interactions/test_artefacts_socle.py` (unittest stdlib, français, déterministe, <8 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/commandes.py` (`_verrou_processus_socl … [2146 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A206 : créer UNIQUEMENT `tools/tests/inter … [2426 caractères tronqués]

*16 appels d'outils.* Actions notables :

- bash — Vérifier la branche et l'état du dépôt
- grep
- read
- bash — Lister les tests interactions et version Python
- bash — Tester le comportement de refus de promotion
- bash — Observer artefacts, promotions, corruption et changement de répertoire
- bash — Vérifier changement de répertoire et cwd vide
- bash — Observer une erreur de permission en répertoire lecture seule
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_artefacts_socle.py`
- bash — Exécuter les nouveaux tests et mesurer le temps
- bash — Vérifier les fichiers modifiés et créés
- send_message

**Synthèse produite :**

⏵ Mission A206 terminée, fichier de tests validé et rapport transmis

Fichier créé : `tools/tests/interactions/test_artefacts_socle.py` (seul fichier touché, aucun commit, aucun autre fichier modifié).

\### Constats fichiers / modes
- **`socle.enregistrer`** : `socle.jsonl` en `0600` et `socle.jsonl.lock` en `0600` (créé par la mutation verrouillée `_verrou_processus_socle`), aucun sidecar, aucun `.tmp.*`. Une lecture seule `socle.version` ne crée rien.
- **`promotion.promouvoir`** (token `dragon`) : `socle.jsonl`, `socle.jsonl.dico.json` et `socle.jsonl.lock` tous en `0600`, aucun `.tmp.*`.
- **Seconde promotion** (token `renard`) : mêmes 3 fichiers en `0600`, aucun résidu, JSONL à 6 lignes, sidecar valide avec `dragon` et `renard`.
- **`C.configurer(socle_path=chemin2)`** : l'ancien répertoire reste strictement inchangé (noms/octets/modes), son sidecar n'est pas lu (version D0 et `dragon` produit 1 patch), seul le nouveau répertoire reçoit `socle.jsonl` + `.lock` en `0600`.
- **`C.configurer(socle_path="", reinitialiser_store=True)`** : aucun fichier créé dans le cwd ni dans l'ancien répertoire.
- **Refus sans fait valide** : `FAIT_INSUFFISANT`, instantané noms/octets/modes inchangé avant/après, aucun `.tmp.*`.
- **Contrôle négatif sidecar corrompu** : `DICTIONNAIRE_ACTIF_INVALIDE`, répertoire inchangé, aucun `.tmp.*`, tous les fichiers en `0600`.

\### Bugs / réserve
Aucun résidu `.tmp.*` ni fichier hors `0600` constaté. Réserve signalée à l'agent parent : sur un répertoire temporaire **vide**, `promotion.promouvoir` avec un fait invalide enregistre d'abord les textes fournis (`socle.jsonl` + `.lock` créés en `0600`) avant de refuser `FAIT_INSUFFISANT`. Si « aucune écriture » doit couvrir aussi ce cas, c'est un écart produit à traiter séparément.

\### Sortie exacte
Commande : `python3 -m unittest tools.tests.interactions.test_artefacts_socle -v`

```text
test_01_enregistrer_jsonl_et_verrou_0600 (tools.tests.interactions.test_artefacts_socle.TestArtefactsSocle.test_01_enregistrer_jsonl_et_verrou_0600)
Après enregistrer : JSONL et .lock en 0600, pas de sidecar ni de .tmp.*. ... ok
test_02_promotions_successives_artefacts_0600 (tools.tests.interactions.test_artefacts_socle.TestArtefactsSocle.test_02_promotions_successives_artefacts_0600)
Deux promotions : JSONL, sidecar et .lock en 0600, aucun .tmp.* résiduel. ... ok
test_03_autre_repertoire_sans_ecriture_ni_lecture_ancien_sidecar (tools.tests.interactions.test_artefacts_socle.TestArtefactsSocle.test_03_aut
… [1081 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_artefacts_socle.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Vérifier la branche et l'état du dépôt
- **T1** Lister les tests interactions et version Python
- **T1** Tester le comportement de refus de promotion
- **T1** Observer artefacts, promotions, corruption et changement de répertoire
- **T1** Vérifier changement de répertoire et cwd vide
- **T1** Observer une erreur de permission en répertoire lecture seule
- **T1** Exécuter les nouveaux tests et mesurer le temps
- **T1** Vérifier les fichiers modifiés et créés

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : apres enregistrer: {'socle.jsonl': ('0o600', 3020), 'socle.jsonl.lock': ('0o600', 0)} promo1: ok None {'socle.jsonl': ('0o600', 2713), 'socle.jsonl.dico.json': ('0o600', 348), 'socle.jsonl.lock': ('0o

