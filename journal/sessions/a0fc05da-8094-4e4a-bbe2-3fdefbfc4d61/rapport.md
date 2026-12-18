# Session a0fc05da — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a0fc05da-8094-4e4a-bbe2-3fdefbfc4d61` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:52 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 33 |
| Appels d'outils | 39 |
| Fichiers touchés | 1 |
| Commandes | 37 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **CONTEXTE STRICT** : ne lis aucun fichier > 70 lignes d'un coup (`sed`/`grep`) ; n'ouvre pas les gros JSON avec read ; CPU uniquement, pas de GPU. Règle anti-débordement : écris par blocs ≤ 80 lignes.  OBJECTIF : tester la robustesse de la porte A6.2 `int4 groupé G=32` **déjà mesurée** à PPL 32,4768 / flux 727 920 o … [2665 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **CONTEXTE STRICT** : ne lis aucun fic … [2945 caractères tronqués]

*39 appels d'outils.* Actions notables :

- bash — List target files and CLI help
- bash — Read report header and CLI arguments
- bash — Check corpus sizes and loading logic
- bash — Inspect corpus validation and slice offsets
- bash — Inspect JSON output fields
- bash — Validate FR and EN corpus slices
- bash — Locate result and verdict keys in CLI
- bash — Show top-level JSON structure
- bash — Read CLI JSON writing tail
- bash — Inspect gate quality computation in CLI
- bash — Print reference JSON fields for schema
- bash — Check hardcoded thresholds and seed usage
- bash — Check CLI main and French corpus content
- bash — Inspect run threshold and verdict fields
- … et 25 autres

**Synthèse produite :**

⏵ 1. fait — A (`--seed 7`, EN) : int4_g32 PPL 32,4768 (réf f32 32,2952, seuil 32,618152), flux 727 920 o/jeton (÷12,8 vs top-2, ÷51,2 vs dense) → porte atteinte ; B (FR) : PPL 3,9899 > seuil 3,964654 (1,01×réf 3,9254), flux 727 920 (÷12,8) → négatif nommé `PORTE_NON_ATTEINTE_QUALITE` ; 1/2, porte non tenue sur les deux.
2. fichiers — `tools/a62_int4_robustesse.py`, `reports/rapport-a6.2-int4-robustesse.md`, `reports/a6.2-int4-robustesse.json`, `work/a6.2-int4-robustesse/{mesure_A_seed7_en.json,mesure_B_seed20261218_fr.json,test_leger.py}` ; aucun existant modifié.
3. mesure — `~/gpu-env/bin/python tools/a62_int4_robustesse.py --json reports/a6.2-int4-robustesse.json --work-dir work/a6.2-int4-robustesse` (appelle le CLI pour A et B) → A `PORTE_ATTEINTE`, B `PORTE_NON_ATTEINTE_QUALITE`, `porte_tient_sur_les_deux=false`, JSON strict sans NaN/Inf ; `test_leger.py` → `TEST_LEGER_OK`.
4. contrôle négatif — int2_g32 PPL 35,4535 (A, +9,78 %) et 5,5495 (B, +41,37 %), > seuil du run → chute confirmée dans les deux ; en B le CLI déclare à tort qualité/porte vraies et int2 non concluant (seuil 32,618152 en dur) → incohérences nommées `INCOHERENCE_SEUIL_QUALITE_CLI`, `INCOHERENCE_PORTE_CLI`, `INCOHERENCE_CONTROLE_INT2_CLI`.
5. ce qui pourrait le rendre faux — marge A faible (0,43 % avant seuil) ; échec B fragile (ΔNLL +0,01631, IC95 [−0,00007 ; +0,03414] inclut 0) ; `--seed` n'a pas modifié la politique (init zéro + Adam déterministe, métriques A identiques à la référence) donc vraie variabilité de graine non testée ; un seul corpus FR court/très prévisible (PPL réf 3,9254) ; PTQ sans calibration ; flux = compte d'octets non matériel.
6. limites — petit modèle 11,8 M, PTQ naïf, pas de 30B, 1 024 jetons de test par configuration, pas de latence, un seul autre corpus, graine A inopérante.
7. prochaine action — tester une graine réellement stochastique (init aléatoire) et des corpus plus variés, corriger le seuil relatif au run dans un futur outil, calibration/QAT, puis transposer au 30B.
8. diff d'état — A6.2 robustesse int4 G=32 : A (seed 7, EN) porte atteinte (PPL 32,4768 ; flux 727 920 o) ; B (FR) négatif nommé PORTE_NON_ATTEINTE_QUALITE (PPL 3,9899 > 3,964654 = 1,01×réf 3,9254 ; flux ÷12,8) ; int2 chute confirmée ; 1/2.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-robustesse.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List target files and CLI help
- **T1** Read report header and CLI arguments
- **T1** Check corpus sizes and loading logic
- **T1** Inspect corpus validation and slice offsets
- **T1** Inspect JSON output fields
- **T1** Validate FR and EN corpus slices
- **T1** Locate result and verdict keys in CLI
- **T1** Show top-level JSON structure
- **T1** Read CLI JSON writing tail
- **T1** Inspect gate quality computation in CLI
- **T1** Print reference JSON fields for schema
- **T1** Check hardcoded thresholds and seed usage
- **T1** Check CLI main and French corpus content
- **T1** Inspect run threshold and verdict fields
- **T1** Check target files absent and create work dir
- **T1** Run pre-registered measurement A (seed 7, English)
- **T1** Run pre-registered measurement B (French corpus)
- **T1** Compare A, B, and baseline JSON fields
- **T1** Inspect how seed is used by policy training
- **T1** Read policy training seed handling
- **T1** Write orchestrator chunk 1 (imports, precheck)
- **T1** Write orchestrator chunk 2 (CLI runner)
- **T1** Write orchestrator chunk 3 (analysis computations)
- **T1** Write orchestrator chunk 4 (result dict)
- **T1** Write orchestrator chunk 5 (strict JSON, orchestrer)
- **T1** Check orchestrator tail for syntax
- **T1** Write orchestrator chunk 6 (aggregate and verdict)
- **T1** Write orchestrator main and compile-check
- **T1** Write and run light orchestrator test
- **T1** Run orchestrator and generate aggregate JSON
- **T1** Inspect final aggregated JSON contents
- **T1** List deliverables and verify CLI untouched
- **T1** Write report block 1 (verdict and preregistration)
- **T1** Write report block 2 (results and exact commands)
- **T1** Write report block 3 (risks, limits, files)
- **T1** Final validation of JSON, report, and untouched CLI
- **T1** Confirm CLI mtime and size unchanged

## 4. Mesures et résultats marquants

- **T1** `- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**, `
- **T1** `- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 %, chute confirmée) ; poids d'experts aléatoires → PPL **62,6681** (+94,05 %) ; déterminisme quantification écart 0 ; référence f32 r`
- **T1** `- **Ce qui pourrait le rendre faux** : marge qualité de int4_g32 faible (32,4768 vs 32,618152, soit 0,43 % ; IC95 ΔNLL inclut 0) ; un seul corpus, une seule graine, 1 024 jetons de test ; PPL en boucl`
- **T1** `quantification_grossiere_int2 : {'perplexite_test': 35.4535, 'delta_nll_vs_controle_f32_appris_top1': {'delta_moyen': 0.0933, 'ic95_bas': 0.01508, 'ic95_haut': 0.16888}, 'chute_confirmee': True, 'crit`
- **T1** `poids_aleatoires : {'perplexite_test': 62.6681, 'delta_nll_vs_controle_f32_appris_top1': {'delta_moyen': 0.66293, 'ic95_bas': 0.54842, 'ic95_haut': 0.77195}, 'chute_confirmee': True, 'critere': 'PPL_p`
- **T1** `729:            "critere": f"PPL_int2 > {SEUIL_PPL} (1,01 × 32,2952)",`
- **T1** `736:            "critere": f"PPL_poids_aleatoires > {SEUIL_PPL} (1,01 × 32,2952)",`
- **T1** `A data/corpus_en_val.txt seed=7 : ref_f32=32.2952 seuil=32.618152 | int4_g32 PPL=32.4768 (+0.56%) flux=727920 ÷top2=12.8 | qualité=True flux=True porte=True | int2 PPL=35.4535 chute=True | PORTE_ATTEI`
- **T1** `B data/corpus_fr_val.txt seed=20261218 : ref_f32=3.9254 seuil=3.964654 | int4_g32 PPL=3.9899 (+1.64%) flux=727920 ÷top2=12.8 | qualité=False flux=True porte=False | int2 PPL=5.5495 chute=True | PORTE_`

