# Session a770d9a9 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a770d9a9-a563-4375-a182-055959be2456` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 13:58 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 11 |
| Appels d'outils | 9 |
| Fichiers touchés | 1 |
| Commandes | 4 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A94 : créer UNIQUEMENT `tools/tests/interactions/test_chaines_promotion.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interactions/promotion.py`, `tools/inter … [2683 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A94 : créer UNIQUEMENT `tools/tests … [2963 caractères tronqués]

*9 appels d'outils.* Actions notables :

- read
- bash — Inspecter le dictionnaire par défaut via Socle
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_chaines_promotion.py`
- bash — Exécuter le nouveau test unittest avec chronométrage
- bash — Vérifier le statut git du dépôt
- bash — Exécuter la commande unittest exacte demandée
- send_message

**Synthèse produite :**

⏵ Mission A94 terminée, résultat transmis au parent.

Fichier créé uniquement : `tools/tests/interactions/test_chaines_promotion.py` — aucun autre fichier modifié, aucun commit.

- **Corpus** : 14 textes déterministes, tokens partagés `zorgon`, `plimbluk`, `vrakthar` (5 contenus / 5 patchs chacun) + token unique `soliphon` (1 contenu).
- **Chaîne de référence** : 3 promotions valides (`zorgon`→`nipada`, `plimbluk`→`noyau`, `vrakthar`→`nipada`), soit 4 dictionnaires/versions D0→D3 avec 4 SHA-256 distincts. Patchs : 16→11→6→1, `patchs_resorbes` = 5 à chaque étape.
- **Contrôles couverts** : versions uniques, préfixes conservateurs, extension par suffixe, ré-encodage fidèle sans croissance, résorption exacte, disparition du token promu, token unique conservé puis `CANDIDAT_UNIQUE`, `DEJA_PRESENT`, décodage fidèle D0..D3 avec `Socle(D_i)` rechargé, déterminisme de deux chaînes identiques, rejeu dans un autre ordre avec versions finales différentes mais fidélité/conservatisme maintenus, contrôles négatifs sans fait valide et sans altération du dictionnaire.
- **Temps** : 0.333–0.344 s pour les 3 tests (`real 0.43` avec `/usr/bin/time -p`), bien sous 10 s.
- **Bug produit** : aucun.
- **Sortie exacte** :
```
test_chaine_reference (tools.tests.interactions.test_chaines_promotion.TestChainesPromotion.test_chaine_reference) ... ok
test_controle_negatif_sans_fait_ni_alteration (tools.tests.interactions.test_chaines_promotion.TestChainesPromotion.test_controle_negatif_sans_fait_ni_alteration) ... ok
test_determinisme_et_autre_ordre (tools.tests.interactions.test_chaines_promotion.TestChainesPromotion.test_determinisme_et_autre_ordre) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.344s

OK
```

Résultat envoyé au parent `e860c41f-001c-405e-9c7f-5fa3ae4d492b`.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_chaines_promotion.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Inspecter le dictionnaire par défaut via Socle
- **T1** Exécuter le nouveau test unittest avec chronométrage
- **T1** Vérifier le statut git du dépôt
- **T1** Exécuter la commande unittest exacte demandée

