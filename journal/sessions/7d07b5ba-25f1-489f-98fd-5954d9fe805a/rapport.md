# Session 7d07b5ba — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `7d07b5ba-25f1-489f-98fd-5954d9fe805a` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 15:00 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 13 |
| Appels d'outils | 13 |
| Fichiers touchés | 1 |
| Commandes | 5 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A226 : créer UNIQUEMENT `tools/tests/interactions/test_api_ttl_quota.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/serveur.py` (`creer_serveur`, `limite_r … [2414 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A226 : créer UNIQUEMENT `tools/tests/inter … [2694 caractères tronqués]

*13 appels d'outils.* Actions notables :

- read
- bash — Vérifier branche et état Git
- bash — Sonder expiration et persistance des sessions
- glob
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_ttl_quota.py`
- bash — Lancer le test TTL/quota en mode verbeux
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_ttl_quota.py`
- bash — Rejouer la suite TTL/quota et mesurer le temps
- bash — Vérifier le statut et la taille du fichier cible
- send_message

**Synthèse produite :**

⏵ Rapport final A226 : test créé et validé, aucun commit.

Fichier créé uniquement : `tools/tests/interactions/test_api_ttl_quota.py` (untracked, 481 lignes). Aucun autre fichier modifié, aucun commit.

\### Scénarios testés
1. **TTL interaction** : `session.creer` avec `ttl_s=0.15` → 200 + `session_id` ; audit immédiat → 200 ; attente 0,25 s ; audit → 422 `SESSION_EXPIREE` ; `session.lister` sans la session ; contrôle `ttl_s=3600` → audit 200 et session listée.
2. **TTL exécuteur** : 3 sessions `ttl_s=0.15`, attente 0,25 s ; `session.executer`, `session.annuler`, `session.audit` → 422 `SESSION_EXPIREE` ; aucune dans `session.lister`.
3. **TTL invalide** : `0`, `-0.1`, `10**400` → refus nommé `CONFIG_INVALIDE` (ou `PARAMS_INVALIDE`), HTTP 400/422, jamais 500.
4. **Quota** : `limite_requetes=2, fenetre_s=0.2` ; 2 GET santé → 200, 3ᵉ → 429 `QUOTA_DEPASSE` + `Retry-After` ; 4ᵉ immédiat (contrôle négatif) → 429 ; attente 0,25 s ; 2 GET → 200 puis 3ᵉ → 429. Sous-test avec deux jetons/identités : compteurs indépendants.
5. **Persistance** : session courte expirée + session longue ; audit expiré → 422 `SESSION_EXPIREE` et sauvegarde ; fichier sessions en `0600` sans la session expirée ; arrêt ; redémarrage sur le même fichier : audit court → 422 `SESSION_INCONNUE`, `session.lister` sans la session expirée, session longue toujours auditée 200.

\### Timings
- TTL court : 0,15 s ; attente expiration : 0,25 s.
- Fenêtre quota : 0,2 s ; attente reset : 0,25 s.
- Durée unittest : **1,580 s** ; temps réel mesuré : **1,81 s** (< 10 s).

\### Sortie exacte
```text
test_01_ttl_interaction_expiration_et_lister ... ok
test_02_ttl_executeur_executer_annuler_audit ... ok
test_03_ttl_invalide_refus_nomme_sans_500 ... ok
test_04_quota_reset_apres_fenetre_et_identites ... ok
test_05_persistance_purge_et_redemarrage ... ok

----------------------------------------------------------------------
Ran 5 tests in 1.580s

OK
```

\### Écarts
Aucun bug produit dans le périmètre testé : expiration respectée, quota réinitialisé, aucune réponse 500/Traceback, aucune session expirée ressuscitée. Nuance hors test : sans requête après expiration avant arrêt, le snapshot disque conserve l’entrée expirée (purge paresseuse) ; au redémarrage elle reste refusée (`SESSION_EXPIREE` puis `SESSION_INCONNUE`) et n’est jamais réactivée.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_ttl_quota.py` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** Vérifier branche et état Git
- **T1** Sonder expiration et persistance des sessions
- **T1** Lancer le test TTL/quota en mode verbeux
- **T1** Rejouer la suite TTL/quota et mesurer le temps
- **T1** Vérifier le statut et la taille du fichier cible

