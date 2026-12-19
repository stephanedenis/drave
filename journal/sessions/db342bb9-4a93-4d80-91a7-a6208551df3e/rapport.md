# Session db342bb9 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `db342bb9-4a93-4d80-91a7-a6208551df3e` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 15:29 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 30 |
| Appels d'outils | 45 |
| Fichiers touchés | 4 |
| Commandes | 38 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (`~/gpu-env/bin/python`, torch CPU) ; pas de GPU.  OBJECTIF (suite A6.2, prochaine action nommée : « politique réentraînée sur modèle quantifié / calibration conj … [2850 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [3130 caractères tronqués]

*45 appels d'outils.* Actions notables :

- bash — List A6.2 tools and reports
- bash — Read int4 calibration report
- bash — List functions in int4 calibration tool
- bash — List functions in flux_int6 and int4_alpha
- bash — Inspect existing A6.2 tests
- bash — Read header of int4 calibration tool
- bash — Read corpus measurement function part 1
- bash — Find policy-related code in calibration tool
- bash — List functions in routing tool
- bash — Locate key policy functions
- bash — Read tests part 1
- bash — Read collecter, slices, policy class
- bash — Read eval_perplexite and entrainer_jeu
- bash — Read tests part 2 and prior preregistration
- … et 31 autres

**Synthèse produite :**

⏵ Livrable terminé : rapport final en 10 lignes

1. Fait — politique top-1 k=1 réentraînée sur le modèle int4 G=32 naïf : PPL test EN 32,4704 (≤ 32,4768, gain 0,0197 %) et FR 3,9837 (≤ 3,9899, gain 0,1554 %) → `POSITIF_POLITIQUE_QUANTIFIEE_EN_ET_FR`, gain très faible (IC95 ΔNLL vs f32 inclut 0) ; secondaires `clipping_mse_pol_quant` 31,7960/4,0253 (échoue FR), `asymetrique_sans_zero_pol_quant` 32,6496/3,9676 (échoue EN) ; flux 727 920 o/jeton constant.
2. Fichiers — `tools/a62_politique_quantifiee.py`, `tools/tests/test_a62_politique_quantifiee.py`, `reports/rapport-a6.2-politique-quantifiee.md`, `reports/a6.2-politique-quantifiee.json`, `work/a62-politique-q/` (`preregistrement.md`, `mesure.log`, `resume.txt`, `test.log`).
3. Mesure — `~/gpu-env/bin/python tools/a62_politique_quantifiee.py --mesure --json reports/a6.2-politique-quantifiee.json` : 109,091 s CPU, JSON strict 49 648 o ; `~/gpu-env/bin/python -m unittest tools.tests.test_a62_politique_quantifiee -v` : 5 tests OK en 14,075 s ; références f32/naïf/clipping/asym reproduites à 1e-4, alpha=1 reproduit 32,4768/3,9899.
4. Contrôle négatif — poids d'experts aléatoires seed 424242 : EN 62,6681 (politique f32) / 62,8480 (politique réentraînée), FR 26,0807 / 26,1415, tous > 1,01 × f32 → chute confirmée ; déterminisme 2 passes vrai (écarts quantification/Ws/Bs/PPL 0,0).
5. Ce qui pourrait le rendre faux — gain de 0,006 PPL dans le bruit (IC95 ΔNLL vs f32 inclut 0 : EN [−0,01676 ; +0,02944], FR [−0,00266 ; +0,03483]) ; 1 024 jetons de test par corpus, un seul petit modèle/graine, corpus FR court ; écart déclaré : alpha=1 non bit-à-bit (2,98e-8) mais PPL reproduite.
6. Limites — pas de 30B, pas de QAT, pas de flux matériel (compte d'octets), politique linéaire d'état seulement, pas d'IC du delta vs naïf dans le JSON, repli calibration conjointe non nécessaire.
7. Prochaine action — multi-graines/corpus et modèle plus grand/30B, IC apparié vs naïf, puis QAT ou calibration conjointe EN+FR par groupe/tenseur.
8. Diff d'état — « A6.2 : politique top-1 réentraînée sur int4 G=32 naïf → PPL EN 32,4704 / FR 3,9837 (vs naïf 32,4768 / 3,9899), positif conjoint mais gain ~0,006 PPL dans le bruit ; clipping 31,7960/4,0253, asym 32,6496/3,9676 ; flux 727 920 constant, contrôles verts. Prochaine : multi-graines/30B + calibration conjointe. »
9. Commit — aucun (pas de `git add`, aucun fichier existant modifié).
10. Blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/a62-politique-q/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_politique_quantifiee.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_politique_quantifiee.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-politique-quantifiee.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List A6.2 tools and reports
- **T1** Read int4 calibration report
- **T1** List functions in int4 calibration tool
- **T1** List functions in flux_int6 and int4_alpha
- **T1** Inspect existing A6.2 tests
- **T1** Read header of int4 calibration tool
- **T1** Read corpus measurement function part 1
- **T1** Find policy-related code in calibration tool
- **T1** List functions in routing tool
- **T1** Locate key policy functions
- **T1** Read tests part 1
- **T1** Read collecter, slices, policy class
- **T1** Read eval_perplexite and entrainer_jeu
- **T1** Read tests part 2 and prior preregistration
- **T1** Read calibration group quantization
- **T1** Read tensor and model quantization
- **T1** Read mesurer function of calibration tool
- **T1** Inspect ModeleDRVM structure and forward
- **T1** Benchmark model loading and quantization
- **T1** Read result construction and controls in calibration
- **T1** Benchmark retraining pipeline on EN
- **T1** Read flux_groupe signature and fields
- **T1** Read fidelite and locate helpers
- **T1** Inspect flux_quant constants and random degradation
- **T1** Read calibration CLI and resume text
- **T1** Read JSON strict helpers and defaults
- **T1** Read refusal checks function
- **T1** Create work directory for A6.2 policy experiment
- **T1** Check alpha=1 equivalence and flux
- **T1** Check fidelity output structure and defaults
- **T1** Check _ic_delta and flux_info keys
- **T1** Compile and run new tests
- **T1** Rerun new test suite
- **T1** Run official A6.2 quantized policy measurement
- **T1** Inspect key controls and results from JSON
- **T1** Check git status and created files
- **T1** Extract refs, determinism, quant stats
- **T1** Validate report header, JSON strictness, and deliverables

## 4. Mesures et résultats marquants

- **T1** `- **Chiffre** : `clipping_mse` (grille alpha, MSE par groupe) PPL test **EN 31,8228** (réf f32 **32,2952**, naïf **32,4768** → gain **2,0137 %** vs naïf, **−1,46 %** vs f32, ≥0,1 % pré-enregistré) mai`
- **T1** `- **Chiffre (seconde calibration)** : `asymetrique_sans_zero` (min/max, niveaux −8..7, sans zéro-point) PPL **FR 3,9698** (gain **0,5038 %** vs naïf) mais PPL **EN 32,6215** (dégradée **+0,4455 %** vs`
- **T1** `- **Mesure** : commande `~/gpu-env/bin/python tools/a62_int4_calibration.py --mesure --json reports/a6.2-int4-calibration.json`, **29,61 s** CPU (1 thread), JSON strict 31 Ko ; références reproduites `
- **T1** `- **Contrôle négatif** : poids d'experts aléatoires → PPL EN **62,6681** (+94,05 % vs f32) et FR **26,0807** (+564,41 %) → chute confirmée ; déterminisme 2 passes vrai (écart quantification 0,0, PPL i`
- **T1** `ou gain ≥ 0,1 % documenté ; sinon négatif nommé. Flux constant attendu 727 920 o/jeton`
- **T1** `| EN | naïf | 32,4768 | +0,56 % | — | 727 920 | — |`
- **T1** `| EN | **clipping_mse** | **31,8228** | **−1,46 %** | **+2,0137 %** | 727 920 | 0,80:19 · 0,85:6639 · 0,90:69978 · 0,95:128802 · 1,00:85730 |`
- **T1** `| EN | asymetrique_sans_zero | 32,6215 | +1,01 % | −0,4455 % | 727 920 | — |`
- **T1** `| FR | naïf | 3,9899 | +1,64 % | — | 727 920 | — |`
- **T1** `| FR | clipping_mse | 4,0371 | +2,85 % | **−1,1830 %** | 727 920 | (mêmes α) |`
- **T1** `| FR | asymetrique_sans_zero | **3,9698** | +1,13 % | **+0,5038 %** | 727 920 | — |`
- **T1** `- **Lecture** : `clipping_mse` est positif sur la branche EN (31,8228 ≤ 32,4768 et gain 2,0137 % ≥ 0,1 %)`
- **T1** `- Refus nommés 13/13 (`METHODE_INVALIDE`, `ALPHAS_INVALIDE` ×4, `BITS_INVALIDE`,`
- **T1** ``GROUPE_INVALIDE`, `VALEUR_NON_FINIE` ×2, `TENSEUR_VIDE`, `NE_INVALIDE`,`
- **T1** `self.x[65:] = 0.0  # dernier groupe partiel (100 % 32 = 4) avec zéros`
- **T1** `la robustesse FR (PPL FR calibration ≤ 3,9899 si FR mesurée), ou gain ≥ 0,1 % documenté`
- **T1** `(PPL_EN ≤ 32,4768 × 0,999 = 32,4443 environ, arrondi strict sur la valeur mesurée).`
- **T1** `ou gain < 0,1 %).`
- **T1** `"compactées + 4 o par groupe, ×k=1, ×6 blocs"),`
- **T1** `f32_pol_f32                    PPL=32.2952 flux=4658688 ΔPPL_vs_f32= +0.00%`
- **T1** `naif_pol_f32                   PPL=32.4768 flux=727920 ΔPPL_vs_f32= +0.56%`
- **T1** `clipping_mse_pol_f32           PPL=31.8228 flux=727920 ΔPPL_vs_f32= -1.46%`
- **T1** `asymetrique_sans_zero_pol_f32  PPL=32.6215 flux=727920 ΔPPL_vs_f32= +1.01%`
- **T1** `alpha1_pol_f32                 PPL=32.4768 flux=727920 ΔPPL_vs_f32= +0.56%`
- **T1** `naif_pol_quant                 PPL=32.4704 flux=727920 ΔPPL_vs_f32= +0.54%`
- **T1** `clipping_mse_pol_quant         PPL=31.796 flux=727920 ΔPPL_vs_f32= -1.55%`
- **T1** `asymetrique_sans_zero_pol_quant PPL=32.6496 flux=727920 ΔPPL_vs_f32= +1.10%`
- **T1** `poids_aleatoires_pol_f32       PPL=62.6681 flux=4658688 ΔPPL_vs_f32=+94.05%`
- **T1** `poids_aleatoires_pol_quant     PPL=62.848 flux=4658688 ΔPPL_vs_f32=+94.60%`
- **T1** `f32_pol_f32                    PPL=3.9254 flux=4658688 ΔPPL_vs_f32= +0.00%`
- **T1** `naif_pol_f32                   PPL=3.9899 flux=727920 ΔPPL_vs_f32= +1.64%`
- **T1** `clipping_mse_pol_f32           PPL=4.0371 flux=727920 ΔPPL_vs_f32= +2.85%`
- **T1** `asymetrique_sans_zero_pol_f32  PPL=3.9698 flux=727920 ΔPPL_vs_f32= +1.13%`
- **T1** `alpha1_pol_f32                 PPL=3.9899 flux=727920 ΔPPL_vs_f32= +1.64%`
- **T1** `naif_pol_quant                 PPL=3.9837 flux=727920 ΔPPL_vs_f32= +1.49%`
- **T1** `clipping_mse_pol_quant         PPL=4.0253 flux=727920 ΔPPL_vs_f32= +2.54%`
- **T1** `asymetrique_sans_zero_pol_quant PPL=3.9676 flux=727920 ΔPPL_vs_f32= +1.07%`
- **T1** `poids_aleatoires_pol_f32       PPL=26.0807 flux=4658688 ΔPPL_vs_f32=+564.41%`
- **T1** `poids_aleatoires_pol_quant     PPL=26.1415 flux=4658688 ΔPPL_vs_f32=+565.96%`
- **T1** `2	- **Chiffre** : `naif_pol_quant` (politique réentraînée sur le modèle int4 G=32 naïf) PPL test **EN 32,4704** (≤ 32,4768 naïf, gain 0,0064 / 0,0197 % ; f32 32,2952) et **FR 3,9837** (≤ 3,9899 naïf, `

