# Session cc104d78 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `cc104d78-594c-4c62-adb1-369b18435551` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 14:07 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 16 |
| Appels d'outils | 17 |
| Fichiers touchés | 1 |
| Commandes | 7 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A118 : créer UNIQUEMENT `tools/tests/interactions/test_api_socle_promotion.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/serveur.py`, `tools/interfaces/co … [2577 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A118 : créer UNIQUEMENT `tools/tests/inter … [2857 caractères tronqués]

*17 appels d'outils.* Actions notables :

- bash — List interactions tests and interfaces
- bash — List interactions modules and line counts
- read
- bash — Inspect dictionary tokens and name
- bash — Inspect promotion test style
- bash — Probe real HTTP command behavior
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py`
- bash — Run the new unittest module verbosely
- bash — Check working tree status and created file
- send_message

**Synthèse produite :**

⏵ Transmission du rapport final

A118 terminée.

**Fichier créé uniquement** : `tools/tests/interactions/test_api_socle_promotion.py` (aucun autre fichier touché, aucun commit).

**Séquence testée** : socle.version (SHA-256), enregistrement de 4 textes dont 3 `dragon` + 1 `à`, socle.lire, socle.candidats, promotion.detecter (`dragon` éligible, `à` non), promotion.promouvoir dragon (3 patchs résorbés, version changée), refus `CANDIDAT_UNIQUE` pour `à`, refus `FAIT_ABSENT`/`FAIT_INSUFFISANT`, socle.decoder de l'objet D0, socle.diff non vide, persistance JSONL (mode 0600, relecture fidèle, redémarrage serveur), contrôles négatifs (401 sans jeton, `OBJET_INCONNU`, `CIBLE_INVALIDE`, aucune 500/Traceback).

**Écarts observés vs contrat attendu** :
- Re-promouvoir `dragon` renvoie `ok` et non `DEJA_PRESENT` : le routeur reconstruit `Socle(socle-v1)` à chaque commande et le dictionnaire promu n'est ni persisté ni installé (socle.version reste D0).
- Corollaire : socle.decoder de l'objet D0 réussit (texte fidèle) au lieu de `VERSION_DICTIONNAIRE`.
- Clé `fait` omise → `PARAMS_INVALIDE` (400) ; `FAIT_ABSENT` obtenu avec `fait` explicitement `null`.
Le test asserte le comportement réel constaté, sans modifier le produit.

**Sortie exacte** :
```
test_controles_negatifs (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_controles_negatifs) ... ok
test_persistance_jsonl_et_redemarrage (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_persistance_jsonl_et_redemarrage) ... ok
test_sequence_socle_et_promotion (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_sequence_socle_et_promotion) ... ok

----------------------------------------------------------------------
Ran 3 tests in 2.306s

OK
```
Temps réel : 2,511 s. Résultat transmis à l'agent parent.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py` | 1 | 2 |

### Commandes exécutées (échantillon)

- **T1** List interactions tests and interfaces
- **T1** List interactions modules and line counts
- **T1** Inspect dictionary tokens and name
- **T1** Inspect promotion test style
- **T1** Probe real HTTP command behavior
- **T1** Run the new unittest module verbosely
- **T1** Check working tree status and created file

