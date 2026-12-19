# Session 36c828c7 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `36c828c7-4fca-43ef-aef5-70c43bd64fbd` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 20:59 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 45 |
| Appels d'outils | 47 |
| Fichiers touchés | 0 |
| Commandes | 46 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (les GPU tournent des jobs de fond ; `~/gpu-env/bin/python`, torch CPU).  OBJECTIF (suite A6.2) : la quantification **int4 groupé G=32** atteint la p … [2773 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [3053 caractères tronqués]

*47 appels d'outils.* Actions notables :

- bash — Inspecter script a62 et corpus
- bash — Vérifier work, tests, python
- bash — Lire en-tête et imports a62_flux_int6
- bash — Lire quantification groupée 1D
- bash — Lire quantification modèle et mesure
- bash — Lire calcul PPL et flux
- bash — Lister fonctions a62 et flux_quant
- bash — Vérifier modèle et rapports existants
- bash — Lire PPL, entraînement politique, copier modèle
- bash — Lire test existant a62
- bash — Lire flux_groupe
- bash — Vérifier SHA et format rapport existants
- bash — Écrire le pré-enregistrement
- bash — Lire JSON strict et suite tests existante
- … et 33 autres

**Synthèse produite :**

⏵ Rapport final A6.2 calibration int4 G=32.

1. **fait** — Calibration `clipping_mse` : PPL EN **31,8228** (naïf 32,4768, f32 32,2952 ; gain **+2,0137 %** vs naïf) mais FR **4,0371** (naïf 3,9899 ; **dégradée**) ; `asymetrique_sans_zero` : FR **3,9698** (gain 0,5038 %) mais EN **32,6215** (dégradé) ; flux constant **727 920 o/jeton** ; verdict croisé `POSITIF_EN_GAIN_0_1_PCT_NEGATIF_FR` (`NEGATIF_ROBUSTESSE_FR`).
2. **fichiers** — `tools/a62_int4_calibration.py`, `tools/tests/test_a62_int4_calibration.py`, `reports/rapport-a6.2-int4-calibration.md`, `reports/a6.2-int4-calibration.json`, `work/a62-calibration/{preregistrement.md,mesure.log,resume.txt,test.log}` ; aucun fichier existant modifié.
3. **mesure** — `~/gpu-env/bin/python tools/a62_int4_calibration.py --mesure --json reports/a6.2-int4-calibration.json` → 29,61 s CPU, JSON strict 31 Ko ; `python -m unittest tools.tests.test_a62_int4_calibration -v` → **6 tests OK en 9,15 s**.
4. **contrôle négatif** — Poids aléatoires : PPL EN **62,6681** / FR **26,0807** (chute confirmée) ; déterminisme 2 passes écart 0,0 ; SHA modèle `4577eb03…ffe880` intact avant/après/attendu ; script `a62_flux_int6.py` intact ; 13 refus nommés ; JSON strict NaN/Inf rejetés ; fuite 0.
5. **ce qui pourrait le rendre faux** — 1 024 jetons de test, un seul petit modèle 11,8 M et une seule graine ; politique apprise sur f32 non réentraînée ; MSE locale non corrélée à la PPL (IC95 EN vs f32 inclut 0, FR exclut 0 en dégradation) ; asymétrique simple non optimisé.
6. **limites** — Non testé : 30B, QAT/réentraînement, politique quantifiée, autres graines/corpus/découpages de groupes, mesure matérielle (flux = compte d'octets).
7. **prochaine action** — Calibration conjointe EN+FR ou politique réentraînée sur modèle quantifié pour tenir les deux corpus, puis robustesse multi-graines/corpus et transposition 30B.
8. **diff d'état** — Ligne en-cours : « A6.2 calibration int4 G=32 : clipping MSE gagne EN (31,8228 vs 32,4768, +2,01 %) mais dégrade FR (4,0371 vs 3,9899) ; asymétrique gagne FR (3,9698) mais perd EN (32,6215) ; flux constant 727 920 ; verdict croisé POSITIF_EN_GAIN/NEGATIF_ROBUSTESSE_FR. »
9. **commit** — aucun.
10. **blocage** — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Inspecter script a62 et corpus
- **T1** Vérifier work, tests, python
- **T1** Lire en-tête et imports a62_flux_int6
- **T1** Lire quantification groupée 1D
- **T1** Lire quantification modèle et mesure
- **T1** Lire calcul PPL et flux
- **T1** Lister fonctions a62 et flux_quant
- **T1** Vérifier modèle et rapports existants
- **T1** Lire PPL, entraînement politique, copier modèle
- **T1** Lire test existant a62
- **T1** Lire flux_groupe
- **T1** Vérifier SHA et format rapport existants
- **T1** Écrire le pré-enregistrement
- **T1** Lire JSON strict et suite tests existante
- **T1** Lire argparse et main de a62_flux_int6
- **T1** Lire suite main et argparse
- **T1** Lire contrôles de refus existants
- **T1** Créer le début de l'outil de calibration
- **T1** Ajouter quantification 1D calibrée
- **T1** Ajouter quantification tenseur/modèle calibrée
- **T1** Ajouter la batterie de refus nommés
- **T1** Ajouter préparation et modèles du corpus
- **T1** Ajouter évaluations PPL et déterminisme
- **T1** Ajouter synthèse et contrôles du corpus
- **T1** Ajouter entrée de mesure et SHA
- **T1** Ajouter dispositif, contrôles et assemblage final
- **T1** Ajouter construction du verdict
- **T1** Ajouter résumé texte et CLI
- **T1** Vérifier compilation et corriger boucle corpus
- **T1** Nettoyer vérification corpus et recompiler
- **T1** Tester quantification, MSE et refus
- **T1** Lancer la mesure complète EN et FR
- **T1** Vérifier les champs clés du JSON
- **T1** Lire la fonction de verdict à ajuster
- **T1** Ajuster le verdict mixte et recompiler
- **T1** Voir test CLI léger existant
- **T1** Écrire la première partie des tests
- **T1** Corriger test et ajouter tests modèle/CLI
- **T1** Lancer les tests de calibration
- **T1** Lire le test en échec
- … et 6 autres

## 4. Mesures et résultats marquants

- **T1** `échelles f32 = ceil(n_params / G) × 4 o, ×k=1, ×6 blocs ; comparaison aux`
- **T1** `reports/rapport-a6.2-int4-robustesse.md:2:- **Chiffre** : A (`--seed 7`, anglais) `int4_g32` PPL **32,4768** (réf f32 **32,2952**, +0,56 %, ≤ seuil 32,618152), flux **727 920 o/jeton** (÷12,8 vs top-2`
- **T1** `reports/rapport-a6.2-int4-robustesse.md:5:- **Contrôle négatif** : `int2_g32` PPL **35,4535** (+9,78 %) en A et **5,5495** (+41,37 %) en B, toutes deux > seuil du run → **chute confirmée** ; poids alé`
- **T1** `reports/rapport-a6.2-int4-robustesse.md:48:| A | `data/corpus_en_val.txt` | 7 | 32,2952 | 32,618152 | 32,4768 | +0,56 % | 727 920 | 12,8000 | 51,20 | oui | oui | **oui** | 35,4535 | oui |`
- **T1** `reports/rapport-a6.2-int4-robustesse.md:49:| B | `data/corpus_fr_val.txt` | 20261218 | 3,9254 | 3,964654 | 3,9899 | +1,64 % | 727 920 | 12,8000 | 51,20 | **non** | oui | **non** | 5,5495 | oui |`
- **T1** `reports/rapport-a6.2-int4-robustesse.md:101:- **Marge qualité en A** : 32,4768 vs 32,618152, soit 0,43 % de marge seulement ; IC95 ΔNLL inclut 0.`
- **T1** `reports/rapport-a6.2-flux-int6.md:2:- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référ`
- **T1** `reports/rapport-a6.2-flux-int6.md:6:- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 %, chute confirmée) ; poids d'experts aléatoires → PPL **62,6681** (+94,05 %) ; déterminisme quan`
- **T1** `reports/rapport-a6.2-flux-int6.md:7:- **Ce qui pourrait le rendre faux** : marge qualité de int4_g32 faible (32,4768 vs 32,618152, soit 0,43 % ; IC95 ΔNLL inclut 0) ; un seul corpus, une seule graine,`
- **T1** `reports/rapport-a6.2-flux-int6.md:85:| int4_g32_appris_top1 | int4/G32 | 1 | **727 920** | **12,8000** | **51,2000** | **32,4768** | +0,56 % | **oui** | **OUI** |`
- **T1** `reports/rapport-a6.2-flux-int6.md:100:  apprise top-1) : PPL test **32,4768 ≤ 32,618152** (marge 0,43 %) et flux`
- **T1** `reports/rapport-a6.2-flux-int6.md:138:- La marge qualité de `int4_g32` est faible : 32,4768 vs seuil 32,618152 (0,43 %) et`
- **T1** `- **Chiffre** : A (`--seed 7`, anglais) `int4_g32` PPL **32,4768** (réf f32 **32,2952**, +0,56 %, ≤ seuil 32,618152), flux **727 920 o/jeton** (÷12,8 vs top-2 9 317 376, ÷51,2 vs dense) → **porte ATTE`
- **T1** `- **Contrôle négatif** : `int2_g32` PPL **35,4535** (+9,78 %) en A et **5,5495** (+41,37 %) en B, toutes deux > seuil du run → **chute confirmée** ; poids aléatoires PPL 62,6681 (A) / 26,0807 (B) ; dé`
- **T1** `- **Ce qui pourrait le rendre faux** : marge A faible (0,43 % avant seuil) ; échec B fragile (ΔNLL +0,01631, IC95 [−0,00007 ; +0,03414] inclut 0) ; `--seed` n'a pas modifié la politique (initialisatio`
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
- **T1** `verdict {"code": "NEGATIF_CALIBRATION_INT4_SANS_GAIN", "positif": false, "candidats_positifs": [], "negatif_nomme": "NEGATIF_CALIBRATION_INT4_SANS_GAIN", "critere": "PPL int4_EN ≤ 32,4768 (réduction v`
- **T1** `"critere": ("PPL int4_EN ≤ 32,4768 (réduction vs naïf, ou gain ≥ 0,1 % "`
- **T1** `- **Contrôle négatif** : poids d'experts aléatoires → PPL EN **62,6681** (+94,05 % vs f32) et FR **26,0807** (+564,41 %)`

