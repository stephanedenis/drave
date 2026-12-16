# Session ac3c78f0 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `ac3c78f0-dbe5-4827-8316-4f6337bce5dc` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 14:53 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 14 |
| Appels d'outils | 15 |
| Fichiers touchés | 1 |
| Commandes | 8 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A221 : créer UNIQUEMENT `tools/tests/interactions/test_api_socle_corrompu.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/serveur.py`, `tools/interfaces/com … [2312 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A221 : créer UNIQUEMENT `tools/tests/inter … [2592 caractères tronqués]

*15 appels d'outils.* Actions notables :

- bash — Vérifier branche et état git
- read
- bash — Repérer le sidecar et les codes d'erreur
- bash — Repérer validation dictionnaire et erreurs socle
- bash — Lire promotion.promouvoir
- bash — Inspecter la sortie du diagnostic
- bash — Lister les tests interactions existants
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_corrompu.py`
- bash — Lancer le test unitaire A221
- bash — Vérifier qu'aucun autre fichier n'a bougé
- send_message

**Synthèse produite :**

⏵ Clôture et compte rendu A221

Fichier créé uniquement : `tools/tests/interactions/test_api_socle_corrompu.py` (aucun commit, aucun autre fichier modifié).

**Cas testés**
- Sidecar valide D1 préparé via HTTP (3 textes `dragon` + `promotion.promouvoir`), objet D0 capturé.
- 3 corruptions : JSON cassé `{`, dictionnaire invalide `{"schema":"drave.dictionnaire"}`, fichier vide.
  - `socle.version`, `socle.decoder` (objet D0), `socle.enregistrer`, `promotion.promouvoir` → HTTP 422, statut `refus`, code `DICTIONNAIRE_ACTIF_INVALIDE`, message non vide.
  - Octets du sidecar corrompu et du JSONL strictement inchangés (aucune réparation/réécriture), aucune réponse 500 ni `Traceback`.
  - Routes non-socle vivantes : `GET /api/v1/sante` 200, `GET /api/v1/diagnostic` 200 (16/16), `POST /api/v1/commande` `sante` 200.
  - Restauration du sidecar valide → `socle.version` 200/D1.
- Contrôle négatif sidecar D0 absent → `socle.version` 200/D0, sans création de sidecar.
- Contrôle négatif JSONL socle corrompu → 422/refus/`SOCLE_CORROMPU`, sans 500.

**Sortie exacte**
```
test_controle_negatif_jsonl_socle_corrompu (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_controle_negatif_jsonl_socle_corrompu) ... ok
test_controle_negatif_sidecar_d0_absent (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_controle_negatif_sidecar_d0_absent) ... ok
test_sidecar_corrompu_refus_et_routes_vivantes (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_sidecar_corrompu_refus_et_routes_vivantes) ... ok

----------------------------------------------------------------------
Ran 3 tests in 1.734s

OK
```

**Temps** : 1,734 s (unittest) / 1,95 s (`/usr/bin/time`) — < 10 s.
**Écarts** : aucun bug produit observé. Résultat envoyé à l'agent parent.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_corrompu.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Vérifier branche et état git
- **T1** Repérer le sidecar et les codes d'erreur
- **T1** Repérer validation dictionnaire et erreurs socle
- **T1** Lire promotion.promouvoir
- **T1** Inspecter la sortie du diagnostic
- **T1** Lister les tests interactions existants
- **T1** Lancer le test unitaire A221
- **T1** Vérifier qu'aucun autre fichier n'a bougé

