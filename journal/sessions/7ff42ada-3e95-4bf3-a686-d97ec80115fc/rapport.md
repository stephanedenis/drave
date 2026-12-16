# Session 7ff42ada — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `7ff42ada-3e95-4bf3-a686-d97ec80115fc` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 13:18 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 15 |
| Appels d'outils | 28 |
| Fichiers touchés | 1 |
| Commandes | 11 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A31 : créer UNIQUEMENT `tools/tests/interactions/test_invariants_registres.py` (unittest stdlib, français, rapide <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement le nécessaire (formats.py/formats.json, modules.py/ … [2126 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A31 : créer UNIQUEMENT `tools/tests … [2406 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — Check git status, branch, test dir
- glob
- read
- bash — List schemas and inspect existing test style
- grep
- bash — Inspect schema names and command references
- bash — Inspect interfaces and existing test excerpt
- bash — Find declared command lists in interfaces
- bash — Search schema names in schemas
- bash — Inspect expected command names and console mapping
- bash — Probe registry coherence quickly
- bash — Probe commandes AST and schema references
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_invariants_registres.py`
- bash — Run the new invariants test with timing
- … et 2 autres

**Synthèse produite :**

⏵ Mission A31 terminée et résultat transmis au parent.

**Fichier créé** : `tools/tests/interactions/test_invariants_registres.py` (seul fichier ajouté, aucun autre fichier modifié, aucun commit).

**Invariants vérifiés** (19 tests, `unittest` stdlib, français, ~0,2 s) :
1. Chaque format de `F.formats_ids()` a son module `format.<id>`, son domaine `presentation.<id>` contenant le format, et route via `M.route({"format": id})` sur `format.<id>` (route par domaine et `M.verifier_domaine` ok).
2. Chaque capacité de `A.capacites_ids()` a son module `action.<domaine>`, avec `domaine.id == domaine`, l'action dans `domaine.actions`, la route action ok, les permissions du module égales à celles de la capacité et la dépendance `capacite:<id>` présente.
3. Réciprocité : chaque module `format.*` référence un format existant, chaque module `action.*` référence une action existante, familles complètes, sans orphelin ni doublon.
4. `C.COMMANDES` : 34 commandes, handlers callables, noms uniques dans le littéral AST, source == runtime, chaque handler `_cmd_*` enregistré et réciproquement ; commande inconnue refusée (`COMMANDE_INCONNUE`) ; schémas référencés dans `formats.json`/`modules.json` présents dans `charger_schemas()` ou `tools/schemas/`.
5. Manifestes valides : `M.manifeste(id)["ok"]` pour les 7 modules, clés fermées (`CLES_MODULE`, `CLES_PORTS`, `CLES_COUT`, `CLES_DOMAINE`), `regime` dans `M.REGIMES`, domaine avec `id`/`formats`/`actions`.
6. 4 formats pilotes avec capacités `{lire, rendre, detecte, miroir}` toutes `true` ; `F.formats_ids()` non vide et sans doublon ; `A.capacites_ids()` non vide et cohérent avec `capacites.json`, clés fermées, id préfixé par le domaine ; `FORMATS_ACTION` non vide et sans doublon.
- Contrôles négatifs : module inconnu refusé (`MODULE_INCONNU`), clé de manifeste inconnue/manquante et régime inconnu refusés (`MODULE_INVALIDE`), clé de requête/régime inconnus refusés (`REQUETE_INVALIDE`), format inconnu refusé (`FORMAT_INCONNU`), action inconnue refusée (`ACTION_INCONNUE`), format d'action inconnu refusé (`FORMAT_ACTION_INCONNU`).

**Sortie exacte** :
```text
python3 -m unittest tools.tests.interactions.test_invariants_registres -v
...
Ran 19 tests in 0.021s

OK
```
(tous les 19 tests affichent `... ok`).

**Temps** : 0.021 s interne aux tests ; ~0.19 s processus complet (`/usr/bin/time`).

**Incohérences éventuelles** : aucune détectée ; aucun fichier produit modifié.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_invariants_registres.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check git status, branch, test dir
- **T1** List schemas and inspect existing test style
- **T1** Inspect schema names and command references
- **T1** Inspect interfaces and existing test excerpt
- **T1** Find declared command lists in interfaces
- **T1** Search schema names in schemas
- **T1** Inspect expected command names and console mapping
- **T1** Probe registry coherence quickly
- **T1** Probe commandes AST and schema references
- **T1** Run the new invariants test with timing
- **T1** Confirm only test file added and rerun exact command

