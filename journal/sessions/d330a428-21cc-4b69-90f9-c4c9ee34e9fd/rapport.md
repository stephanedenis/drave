# Session d330a428 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `d330a428-21cc-4b69-90f9-c4c9ee34e9fd` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 18:57 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 10 |
| Appels d'outils | 19 |
| Fichiers touchés | 0 |
| Commandes | 14 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`) ; pas de gros JSON. **CPU uniquement** (pas de GPU : les deux cartes tournent des jobs de fond).  OBJECTIF (suite A6.2) : la prochaine action nommée après int4 G=32 est de mesu … [2513 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par b … [2793 caractères tronqués]

*19 appels d'outils.* Actions notables :

- bash — Check target files and environment
- grep
- bash — Read header and imports of a62_flux_quant.py
- bash — Read int6 header and flux_groupe function
- bash — Read quant flux and measurement setup
- bash — Read ModeleDRVM class first part
- bash — Read model forward and PolitiqueApprise
- bash — Read policies and eval_perplexite
- bash — Read quantization model builders
- bash — Read collecter, slices, features, training
- bash — List tests and existing a6.2 reports
- bash — Extract key figures from existing a62 JSONs
- bash — Read existing int6 test file
- bash — Read existing quant test file
- … et 1 autres

**Synthèse produite :**

⏵ Lecture du style des tests a62 existants

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Check target files and environment
- **T1** Read header and imports of a62_flux_quant.py
- **T1** Read int6 header and flux_groupe function
- **T1** Read quant flux and measurement setup
- **T1** Read ModeleDRVM class first part
- **T1** Read model forward and PolitiqueApprise
- **T1** Read policies and eval_perplexite
- **T1** Read quantization model builders
- **T1** Read collecter, slices, features, training
- **T1** List tests and existing a6.2 reports
- **T1** Extract key figures from existing a62 JSONs
- **T1** Read existing int6 test file
- **T1** Read existing quant test file
- **T1** Read JSON helper and existing report style

## 4. Mesures et résultats marquants

- **T1** `* modèle `work/n2h/base-propre.drvm` (47,28 Mo, f32, DRVM v0) ;`
- **T1** `échelles f32 = ceil(n_params / G) × 4 o, ×k=1, ×6 blocs ; comparaison aux`
- **T1** `- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**, `
- **T1** `- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 %, chute confirmée) ; poids d'experts aléatoires → PPL **62,6681** (+94,05 %) ; déterminisme quantification écart 0 ; référence f32 r`
- **T1** `- **Ce qui pourrait le rendre faux** : marge qualité de int4_g32 faible (32,4768 vs 32,618152, soit 0,43 % ; IC95 ΔNLL inclut 0) ; un seul corpus, une seule graine, 1 024 jetons de test ; PPL en boucl`
- **T1** `- **qualité** : PPL test ≤ **1,01 × 32,2952 = 32,618152** ;`
- **T1** ``donnees = ceil(n × b / 8)` et `echelles = ceil(n / G) × 4 o` (échelle f32). Par bloc et`
- **T1** `| controle_f32_appris_top1 | f32 | 1 | 4 658 688 | 2,0000 | 8,0000 | **32,2952** | 0,00 % | oui (réf.) | non |`

