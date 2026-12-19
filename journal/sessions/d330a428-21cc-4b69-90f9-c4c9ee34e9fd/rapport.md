# Session d330a428 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `d330a428-21cc-4b69-90f9-c4c9ee34e9fd` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 18:57 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 39 |
| Appels d'outils | 47 |
| Fichiers touchés | 3 |
| Commandes | 35 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`) ; pas de gros JSON. **CPU uniquement** (pas de GPU : les deux cartes tournent des jobs de fond).  OBJECTIF (suite A6.2) : la prochaine action nommée après int4 G=32 est de mesu … [2513 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par b … [2793 caractères tronqués]

*47 appels d'outils.* Actions notables :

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
- … et 29 autres

**Synthèse produite :**

⏵ 1. fait — flux d'octets ×51,2 (727 920 o/j int4 G=32 → 37 269 504 dense f32) pour un temps médian ×1,0454 seulement (0,6765 s int8 → 0,7072 s f32 top-1), Pearson −0,06462 / Spearman −0,1 (n=5) : aucune corrélation flux↔temps ici.
2. fichiers — `tools/a62_latence.py`, `tools/tests/test_a62_latence.py`, `reports/rapport-a6.2-latence.md`, `reports/a62-latence.json`, `work/a62-latence/`.
3. mesure — `~/gpu-env/bin/python tools/a62_latence.py --mesure --json reports/a62-latence.json` → 37,634 s, JSON strict 21 779 o ; tests `~/gpu-env/bin/python -m unittest tools.tests.test_a62_latence -v` → 10 verts en 0,70 s.
4. contrôle négatif — poids aléatoires : PPL 62,6681 vs 32,2952 (+94,05 %), latence médiane 0,6953 vs 0,7072 s ; déterminisme PPL/NLL bit-à-bit sur les 6 régimes ; SHA-256 modèle inchangé.
5. ce qui pourrait le rendre faux — CPU partagé (charge ~6), bruit 0,006–0,031 s (étendue 0,014–0,077 s), corrélation n=5 fragile, classement fin dans le bruit, NLL inclus dans le chrono, autre ordonnancement/threads/batch/kernel.
6. limites — petit modèle 11,8 M, CPU seul, overhead Python/torch + NLL, aucun kernel matériel sparse/int4/int8 ni accès aux échelles, 1 corpus/split/graine, non transposable au 30B.
7. prochaine action — mesurer un chemin d'exécution réellement sparse/quantifié (experts routés + échelles, kernel éventuel) avant toute extrapolation au 30B.
8. diff d'état — A6.2 latence : flux ×51,2 (int4 G=32 → dense f32) mais temps médian ×1,0454 (0,6765–0,7072 s/passe ; Pearson −0,065, Spearman −0,1, n=5) ; contrôle poids aléatoires PPL 62,6681 vs 32,2952 ; 10 tests verts ; JSON strict ; prochaine action : mesurer un vrai chemin sparse/quantifié.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-a6.2-latence.md` | 1 | 0 |
| `tools/a62_latence.py` | 1 | 2 |
| `tools/tests/test_a62_latence.py` | 1 | 0 |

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
- **T1** Check python environment, load, and memory
- **T1** Archive pre-registration timestamp and hashes
- **T1** Append helpers block to latency tool
- **T1** Append correlation and flux helpers
- **T1** Append policy preparation function
- **T1** Append regime construction function
- **T1** Append single-regime timing function
- **T1** Append model integrity and measurement start
- **T1** Append checks, correlations, and pre-registered texts
- **T1** Append JSON composition first part
- **T1** Append JSON tail and text summary
- **T1** Append CLI main and compile check
- **T1** Smoke test imports, helpers, refusals
- **T1** Append regime and real measurement tests
- **T1** Append refusal tests and compile tests
- **T1** Run latency test suite
- **T1** Run full latency benchmark and write JSON
- **T1** Inspect benchmark JSON values and strictness
- **T1** Write report verdict header and pre-registration sections
- **T1** Append results, controls, and verdict sections
- **T1** Final test run, JSON validation, and git status check

## 4. Mesures et résultats marquants

- **T1** `* modèle `work/n2h/base-propre.drvm` (47,28 Mo, f32, DRVM v0) ;`
- **T1** `échelles f32 = ceil(n_params / G) × 4 o, ×k=1, ×6 blocs ; comparaison aux`
- **T1** `- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**, `
- **T1** `- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 %, chute confirmée) ; poids d'experts aléatoires → PPL **62,6681** (+94,05 %) ; déterminisme quantification écart 0 ; référence f32 r`
- **T1** `- **Ce qui pourrait le rendre faux** : marge qualité de int4_g32 faible (32,4768 vs 32,618152, soit 0,43 % ; IC95 ΔNLL inclut 0) ; un seul corpus, une seule graine, 1 024 jetons de test ; PPL en boucl`
- **T1** `- **qualité** : PPL test ≤ **1,01 × 32,2952 = 32,618152** ;`
- **T1** ``donnees = ceil(n × b / 8)` et `echelles = ceil(n / G) × 4 o` (échelle f32). Par bloc et`
- **T1** `| controle_f32_appris_top1 | f32 | 1 | 4 658 688 | 2,0000 | 8,0000 | **32,2952** | 0,00 % | oui (réf.) | non |`
- **T1** `corrélation descriptive n=5 : Pearson=-0.06462 · Spearman=-0.1 · flux ×51.2 · temps médian ×1.0454`

