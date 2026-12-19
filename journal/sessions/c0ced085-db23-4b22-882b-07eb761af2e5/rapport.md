# Session c0ced085 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c0ced085-db23-4b22-882b-07eb761af2e5` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 21:52 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 24 |
| Appels d'outils | 31 |
| Fichiers touchés | 4 |
| Commandes | 24 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (`~/gpu-env/bin/python`, torch CPU).  OBJECTIF (suite A6.2 calibration : `reports/rapport-a6.2-int4-calibration.md` a montré clipping_mse gagne EN 31 … [2510 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2790 caractères tronqués]

*31 appels d'outils.* Actions notables :

- bash — List key files and line counts
- bash — Show function definitions in A6.2 tools
- read
- bash — List a6.2 reports, work dirs, tests
- bash — Read constants and validators of calibration tool
- bash — Read quantization functions of calibration tool
- bash — Read corpus measurement function
- bash — Read main measurement orchestration
- bash — Read flux int6 quantization and flux functions
- bash — Read remaining corpus measurement controls
- bash — List helper functions in flux_quant and routage_appris
- bash — Read calibration test style
- bash — Read rest of calibration test file
- bash — Read preregistration, resume, verdict builder
- … et 17 autres

**Synthèse produite :**

⏵ Résultat A6.2 alpha fixe : négatif trade-off EN/FR

1. fait — aucun α ne gagne EN et FR ; meilleur compromis α=0,95 : EN 32,0500 (−1,31 % vs naïf), FR 4,0151 (+0,63 % dégradé) ; α=0,80 EN 31,3174 mais FR 4,2039 ; verdict NEGATIF_TRADE_OFF_ALPHA.
2. fichiers — `tools/a62_int4_alpha.py` ; `tools/tests/test_a62_int4_alpha.py` ; `reports/rapport-a6.2-int4-alpha.md` ; `reports/a6.2-int4-alpha.json` ; `work/a62-alpha/{preregistrement.md,mesure.log,resume.txt,test.log}`.
3. mesure — `~/gpu-env/bin/python tools/a62_int4_alpha.py --mesure --json reports/a6.2-int4-alpha.json` → 37,085 s, JSON strict 44,8 Ko ; test `python -m unittest tools.tests.test_a62_int4_alpha -v` → 7 tests OK (10,286 s).
4. contrôle négatif — poids aléatoires : EN 62,6681 / FR 26,0807 (chute confirmée) ; α=1,00 = naïf bit-à-bit 32,4768/3,9899 (écart 0) ; déterminisme 2 passes, flux 727 920, fuite 0, SHA intact.
5. ce qui pourrait le rendre faux — 1 024 jetons/corpus, petit modèle 11,8 M, une graine, politique apprise sur f32 non réentraînée, α global unique, saturation (1−α)·max_abs.
6. limites — non testé : 30B, QAT, réentraînement politique quantifiée, IC bootstrap, autres corpus/graines, latence matérielle.
7. prochaine action — tester une calibration conjointe EN+FR par groupe/tenseur ou une politique réentraînée sur modèle quantifié.
8. diff d'état — ligne en-cours (≤ 60 mots) : « A6.2 : alpha fixe de clipping int4 G=32 testé (0,80–1,00) ; aucun α n'améliore EN et FR à la fois (α=0,95 : EN 32,0500, FR 4,0151 vs naïf 32,4768/3,9899) ; verdict négatif nommé NEGATIF_TRADE_OFF_ALPHA, flux 727 920 constant. Prochaine action : calibration conjointe EN+FR. »
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/a62-alpha/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_alpha.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_int4_alpha.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-alpha.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List key files and line counts
- **T1** Show function definitions in A6.2 tools
- **T1** List a6.2 reports, work dirs, tests
- **T1** Read constants and validators of calibration tool
- **T1** Read quantization functions of calibration tool
- **T1** Read corpus measurement function
- **T1** Read main measurement orchestration
- **T1** Read flux int6 quantization and flux functions
- **T1** Read remaining corpus measurement controls
- **T1** List helper functions in flux_quant and routage_appris
- **T1** Read calibration test style
- **T1** Read rest of calibration test file
- **T1** Read preregistration, resume, verdict builder
- **T1** Read JSON strict, perplexity, training helpers
- **T1** Read CLI main and check python env
- **T1** Create work directory for alpha experiment
- **T1** Read expert axis and random degradation helper
- **T1** Run new alpha test suite
- **T1** Re-run alpha test suite
- **T1** Run full alpha measurement and save JSON
- **T1** Verify strict JSON and key controls
- **T1** Extract alpha scores and quantization stats
- **T1** Check report top lines and git changes
- **T1** Inspect work artifacts and JSON summary

## 4. Mesures et résultats marquants

- **T1** `"compactées + 4 o par groupe, ×k=1, ×6 blocs"),`
- **T1** `self.x[65:] = 0.0  # dernier groupe partiel (100 % 32 = 4) avec zéros`
- **T1** `la robustesse FR (PPL FR calibration ≤ 3,9899 si FR mesurée), ou gain ≥ 0,1 % documenté`
- **T1** `(PPL_EN ≤ 32,4768 × 0,999 = 32,4443 environ, arrondi strict sur la valeur mesurée).`
- **T1** `ou gain < 0,1 %).`
- **T1** `f32                      PPL=32.2952 flux=4658688 ΔPPL_vs_f32= +0.00%`
- **T1** `naif                     PPL=32.4768 flux=727920 ΔPPL_vs_f32= +0.56%`
- **T1** `clipping_mse             PPL=31.8228 flux=727920 ΔPPL_vs_f32= -1.46%`
- **T1** `asymetrique_sans_zero    PPL=32.6215 flux=727920 ΔPPL_vs_f32= +1.01%`
- **T1** `poids_aleatoires         PPL=62.6681 flux=4658688 ΔPPL_vs_f32=+94.05%`
- **T1** `f32                      PPL=3.9254 flux=4658688 ΔPPL_vs_f32= +0.00%`
- **T1** `naif                     PPL=3.9899 flux=727920 ΔPPL_vs_f32= +1.64%`
- **T1** `clipping_mse             PPL=4.0371 flux=727920 ΔPPL_vs_f32= +2.85%`
- **T1** `asymetrique_sans_zero    PPL=3.9698 flux=727920 ΔPPL_vs_f32= +1.13%`
- **T1** `poids_aleatoires         PPL=26.0807 flux=4658688 ΔPPL_vs_f32=+564.41%`
- **T1** `"≤ 3,9899), ou gain ≥ 0,1 % documenté ; flux constant 727 920 "`
- **T1** `"branche gain EN ≥ 0,1 % mais dégrade FR ; asymetrique_sans_zero "`
- **T1** `f32                  PPL=32.2952 flux=4658688 ΔPPL_vs_f32= +0.00% ΔPPL_vs_naif= -0.56%`
- **T1** `naif                 PPL=32.4768 flux=727920 ΔPPL_vs_f32= +0.56% ΔPPL_vs_naif= +0.00%`
- **T1** `alpha_0.80           PPL=31.3174 flux=727920 ΔPPL_vs_f32= -3.03% ΔPPL_vs_naif= -3.57%`
- **T1** `alpha_0.85           PPL=31.5781 flux=727920 ΔPPL_vs_f32= -2.22% ΔPPL_vs_naif= -2.77%`
- **T1** `alpha_0.90           PPL=31.8625 flux=727920 ΔPPL_vs_f32= -1.34% ΔPPL_vs_naif= -1.89%`
- **T1** `alpha_0.95           PPL=32.05 flux=727920 ΔPPL_vs_f32= -0.76% ΔPPL_vs_naif= -1.31%`
- **T1** `alpha_1.00           PPL=32.4768 flux=727920 ΔPPL_vs_f32= +0.56% ΔPPL_vs_naif= +0.00%`
- **T1** `poids_aleatoires     PPL=62.6681 flux=4658688 ΔPPL_vs_f32=+94.05% ΔPPL_vs_naif=+92.96%`
- **T1** `f32                  PPL=3.9254 flux=4658688 ΔPPL_vs_f32= +0.00% ΔPPL_vs_naif= -1.62%`
- **T1** `naif                 PPL=3.9899 flux=727920 ΔPPL_vs_f32= +1.64% ΔPPL_vs_naif= +0.00%`
- **T1** `alpha_0.80           PPL=4.2039 flux=727920 ΔPPL_vs_f32= +7.09% ΔPPL_vs_naif= +5.36%`
- **T1** `alpha_0.85           PPL=4.1296 flux=727920 ΔPPL_vs_f32= +5.20% ΔPPL_vs_naif= +3.50%`
- **T1** `alpha_0.90           PPL=4.0341 flux=727920 ΔPPL_vs_f32= +2.77% ΔPPL_vs_naif= +1.11%`
- **T1** `alpha_0.95           PPL=4.0151 flux=727920 ΔPPL_vs_f32= +2.29% ΔPPL_vs_naif= +0.63%`
- **T1** `alpha_1.00           PPL=3.9899 flux=727920 ΔPPL_vs_f32= +1.64% ΔPPL_vs_naif= +0.00%`
- **T1** `poids_aleatoires     PPL=26.0807 flux=4658688 ΔPPL_vs_f32=+564.41% ΔPPL_vs_naif=+553.67%`
- **T1** `2	- **Chiffre** : **aucun α fixe ne tient les deux bornes naïves** ; le meilleur compromis α=0,95 donne PPL test EN **32,0500** (gain **1,3137 %** vs naïf 32,4768, f32 32,2952) mais FR **4,0151** (dég`
- **T1** `5	- **Mesure** : commande `~/gpu-env/bin/python tools/a62_int4_alpha.py --mesure --json reports/a6.2-int4-alpha.json`, **37,085 s** CPU (1 thread), JSON strict **44,8 Ko** ; références reproduites (EN`
- **T1** `7	- **Contrôle négatif** : poids d'experts aléatoires → PPL EN **62,6681** (+94,05 % vs f32) et FR **26,0807** (+564,41 %) → chute confirmée ; α=1,00 reproduit bit-à-bit `a62_flux_int6` et les PPL naï`

