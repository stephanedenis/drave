# Session 4558394f — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4558394f-6c97-48e9-97cc-4f4b80fbfd92` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 14:14 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 15 |
| Appels d'outils | 13 |
| Fichiers touchés | 1 |
| Commandes | 7 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A124 : créer UNIQUEMENT `tools/tests/interactions/test_cli_promotion_sidecar.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/console.py`/`commandes.p … [2302 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A124 : créer UNIQUEMENT `tools/test … [2582 caractères tronqués]

*13 appels d'outils.* Actions notables :

- bash — Check branch, status, and list relevant files
- read
- grep
- bash — Probe CLI enroll, version, detect, promote behavior
- bash — Probe D1 persistence, refusals, decoder, invalid fact, unique token
- bash — Probe in-memory behavior, refusal ordering, sidecar immutability, timing
- bash — Clean probe of unique token refusal and in-memory scenario
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_promotion_sidecar.py`
- bash — Run new promotion sidecar CLI test verbosely
- bash — Verify only intended test file exists and no stray sidecar
- send_message

**Synthèse produite :**

⏵ Mission A124 terminée et rapport envoyé au parent.

Fichier créé uniquement : `tools/tests/interactions/test_cli_promotion_sidecar.py` (aucun autre fichier modifié, aucun commit).

**Scénario couvert**
1. Enregistrement de 3 textes `dragon` + 1 texte avec `à` via la CLI réelle ; JSONL socle en `0600` ; `socle version` = `nom="socle-v1"` + `version_dictionnaire=D0`.
2. `promotion detecter` puis `promotion promouvoir --ecart dragon --fait '{"porte":true,"controle_negatif":"temoin"}'` : `ok`, `patchs_resorbes=3` ; sidecar `socle.jsonl.dico.json` créé en `0600`, contient `dragon`, version `D1 != D0`.
3. Nouveau processus : `socle version` rend `D1` ; re-promotion `dragon` → `DEJA_PRESENT` (code 3) ; décodage objet D0 → `VERSION_DICTIONNAIRE` (code 3) ; nouvel enregistrement avec `dragon` sous D1 → `0` patch et version D1.
4. Sans `DRAVE_SOCLE` : enregistrement + promotion en mémoire, aucun sidecar/fichier écrit ; un processus neuf reste en D0.
5. Contrôles négatifs : fait incomplet → `FAIT_INSUFFISANT` (code 3), sidecar inchangé (octets + mtime), version D1 inchangée ; token unique `à` → `CANDIDAT_UNIQUE` (code 3).

**Vérification exacte**
```
$ python3 -m unittest tools.tests.interactions.test_cli_promotion_sidecar -v
test_chaine_cli_promotion_et_sidecar ... ok
test_sans_socle_promotion_en_memoire_sans_sidecar ... ok
Ran 2 tests in 2.890s
OK
```
Durée réelle : `2,987 s` (< 10 s).

**Observations rapportées**
- `socle version` expose `nom` et `version_dictionnaire` dans deux champs distincts plutôt qu’une chaîne `socle-v1@D0` ; le format `socle-v1@<12 car.>` apparaît dans les messages de refus.
- En mode in-memory, la promotion retourne `ok`/D1 éphémère sans rien persister.
- `FAIT_INSUFFISANT` est évalué avant `DEJA_PRESENT` sur un candidat déjà promu ; le test négatif utilise un candidat neuf `tigre`.
- `git status` : seul `?? tools/tests/interactions/test_cli_promotion_sidecar.py` ajouté, aucun résidu sidecar.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_promotion_sidecar.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check branch, status, and list relevant files
- **T1** Probe CLI enroll, version, detect, promote behavior
- **T1** Probe D1 persistence, refusals, decoder, invalid fact, unique token
- **T1** Probe in-memory behavior, refusal ordering, sidecar immutability, timing
- **T1** Clean probe of unique token refusal and in-memory scenario
- **T1** Run new promotion sidecar CLI test verbosely
- **T1** Verify only intended test file exists and no stray sidecar

