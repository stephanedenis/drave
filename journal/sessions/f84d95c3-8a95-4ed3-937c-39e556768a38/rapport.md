# Session f84d95c3 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f84d95c3-8a95-4ed3-937c-39e556768a38` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 12:41 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 36 |
| Appels d'outils | 42 |
| Fichiers touchés | 3 |
| Commandes | 31 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). CPU uniquement, pas de GPU.  OBJECTIF (suite A6.2 robustesse) : la robustesse A6.2 `int4 G=32` a montré que `--seed` n'influence pas la politique (initialisation zéro + Adam … [2648 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2928 caractères tronqués]

*42 appels d'outils.* Actions notables :

- bash — List A6.2 tools, reports, and corpus files
- grep
- read
- bash — Inspect prior A6.2 robustness script structure
- bash — Read prior robustness script and flux_int6 evaluation block
- bash — Inspect existing tests and report JSON keys
- bash — Extract baseline numbers and test conventions
- bash — Read policy oracle, fidelity, perplexity functions
- bash — Read CLI and grouped flux functions
- bash — Read constants, split helper, policy closure, report style
- bash — Check baseline fidelity and dispositif fields
- bash — Check strict JSON helper and current date
- bash — Check model attributes and existence
- bash — Verify refus attributes, expert suffixes, model attributes
- … et 23 autres

**Synthèse produite :**

⏵ 1. fait — POSITIF_GRAINE_3_SUR_3 : int4 G=32 tient sur les 3 seeds (0,1,2) avec politique à init aléatoire 0,01 ; PPL f32/int4 : 32,2777/32,3338 (+0,174 %), 32,3484/32,3643 (+0,049 %), 31,8656/31,9996 (+0,421 %) ; flux 727 920 ≤ 931 737,6 o/jeton.
2. fichiers — tools/a62_flux_int6_graine.py ; tools/tests/test_a62_flux_int6_graine.py ; reports/rapport-a6.2-int4-graine-reelle.md ; reports/a6.2-int4-graine-reelle.json ; work/a62-graine-reelle/ (pre_enregistrement.json, resume.txt).
3. mesure — ~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json → 29,614 s, JSON strict OK ; tests : ~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine -v → 5 tests OK en 7,251 s.
4. contrôle négatif — int2 G=32 : PPL 35,3948/35,5061/35,3325 (chute confirmée 3/3) ; étiquettes permutées : fidélité 0,1896, PPL f32 34,4075 (+6,598 % vs seuil 32,600477), échec confirmé ; déterminisme seed 0 : écart poids 0,0, PPL 32,2777 deux fois.
5. ce qui pourrait le rendre faux — 3 seeds seulement, init faible 0,01 (politiques proches), un corpus anglais, 1 024 jetons test, PTQ sans calibration, flux compté en octets.
6. limites — petit modèle local 11,8 M uniquement, pas de FR/wikitext2 ni 30B, pas de latence matérielle.
7. prochaine action — tester la robustesse de graine sur wikitext2/FR, avec calibration/QAT, puis transposer au 30B.
8. diff d'état — ligne pour en-cours (≤ 60 mots) : A6.2 int4 G=32 : graine réelle testée (init aléatoire 0,01, seeds 0/1/2) — porte tenue 3/3 (PPL int4 31,9996–32,3643 vs f32 31,8656–32,3484, écart ≤0,42 %, flux 727 920 ≤ 931 737,6) ; contrôles int2/étiquettes permutées et déterminisme OK ; JSON+rapport créés, aucun commit.
9. commit — aucun (aucun git add, aucun fichier existant modifié).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `tools/a62_flux_int6_graine.py` | 1 | 0 |
| `tools/tests/test_a62_flux_int6_graine.py` | 1 | 0 |
| `reports/rapport-a6.2-int4-graine-reelle.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List A6.2 tools, reports, and corpus files
- **T1** Inspect prior A6.2 robustness script structure
- **T1** Read prior robustness script and flux_int6 evaluation block
- **T1** Inspect existing tests and report JSON keys
- **T1** Extract baseline numbers and test conventions
- **T1** Read policy oracle, fidelity, perplexity functions
- **T1** Read CLI and grouped flux functions
- **T1** Read constants, split helper, policy closure, report style
- **T1** Check baseline fidelity and dispositif fields
- **T1** Check strict JSON helper and current date
- **T1** Check model attributes and existence
- **T1** Verify refus attributes, expert suffixes, model attributes
- **T1** Append validation and random-init trainer to script
- **T1** Append training and permuted-label helpers
- **T1** Append fidelity, fingerprints, flux and evaluation helpers
- **T1** Append negative controls and pre-registration helpers
- **T1** Append measurement setup loading model, splits and quantized copies
- **T1** Append per-seed training and evaluation loop
- **T1** Append determinism and seed variability checks
- **T1** Append permuted-label and int2 negative controls
- **T1** Append verdict synthesis and flux metadata
- **T1** Append final control measurements and device metadata
- **T1** Append report construction and return
- **T1** Append human-readable summary formatter
- **T1** Append CLI main and compile-check script
- **T1** Run full seed-variability measurement
- **T1** Extract detailed results from strict JSON report
- **T1** Append CLI test and compile-check test file
- **T1** Run the new unit and CLI tests
- **T1** Verify only authorized files changed
- **T1** Verify report header, strict JSON and test pass

## 4. Mesures et résultats marquants

- **T1** `- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**, `
- **T1** `- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 %, chute confirmée) ; poids d'experts aléatoires → PPL **62,6681** (+94,05 %) ; déterminisme quantification écart 0 ; référence f32 r`
- **T1** `- **Ce qui pourrait le rendre faux** : marge qualité de int4_g32 faible (32,4768 vs 32,618152, soit 0,43 % ; IC95 ΔNLL inclut 0) ; un seul corpus, une seule graine, 1 024 jetons de test ; PPL en boucl`
- **T1** `- **qualité** : PPL test ≤ **1,01 × 32,2952 = 32,618152** ;`
- **T1** `3	- **Chiffre par seed** : seed 0 PPL f32 **32,2777** / int4 **32,3338** (écart **+0,174 %**, seuil 32,600477) ; seed 1 **32,3484** / **32,3643** (+0,049 %, seuil 32,671884) ; seed 2 **31,8656** / **3`
- **T1** `6	- **Fidélité/stabilité** : fidélité top-1 test **0,9930 / 0,9928 / 0,9774** ; PPL f32 étendue **0,4828** (31,8656–32,3484), PPL int4 étendue **0,3647** (31,9996–32,3643), écart relatif int4/f32 **+0`
- **T1** `7	- **Contrôle négatif** : int2 G=32 par graine → PPL **35,3948 / 35,5061 / 35,3325** (chute confirmée 3/3) ; étiquettes permutées (seed 0, L2 1e-4) → fidélité top-1 **0,1896**, PPL f32 **34,4075** (+`

